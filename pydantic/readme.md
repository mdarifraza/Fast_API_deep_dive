# Pydantic v2 Crash Course — Data Validation in Python

## 1. Why Pydantic Exists

Python is dynamically typed, and type hints (`age: int`) are informational—passing `"30"` still runs without raising. Manual checks work once, then rot as soon as `insert_patient`, `update_patient`, and new fields multiply.

| Approach | Type Enforcement | Domain Rules (`age > 0`, email) | Reuse Across Functions |
| :--- | :--- | :--- | :--- |
| Plain function | None | None | None |
| Type hints (`age: int`) | Advisory only | None | Documentation only |
| Manual `isinstance` / `if` | Works, noisy | Works, verbose | Copy-pasted per function |
| **Pydantic `BaseModel`** | Runtime validation + coercion | Types, `Field`, validators | One schema passed everywhere |

Use **Pydantic v2** (Rust-backed core) rather than legacy v1.

---

## 2. Three-Step Workflow

1. **Define a schema** by subclassing `BaseModel`.
2. **Instantiate from raw input** (`Patient(**raw_dict)`); invalid data raises `ValidationError`.
3. **Pass the validated object** into functions (`def insert_patient(patient: Patient)`).

```mermaid
flowchart LR
    Raw["Raw dict / JSON"] --> Model["Patient(**raw)"]
    Model --> Check["Coerce + Validate<br/>Types, Field, Validators"]
    Check -- "Fail" --> Err["ValidationError"]
    Check -- "Pass" --> Obj["Validated Patient"]
    Obj --> Fn["insert_patient / update_patient"]
```

---

## 3. Types, Container Validation, Optional & Defaults

Fields without defaults are **required**. Parameterized containers validate both the container and its elements (`list[str]` fails on `[123]`; `dict[str, str]` fails on `{"phone": 999}`).

```python
from typing import Annotated, Dict, List, Optional
from pydantic import AnyUrl, BaseModel, EmailStr, Field


class Patient(BaseModel):
    name: Annotated[
        str,
        Field(
            max_length=50,
            title="Name of the patient",
            description="Patient name under 50 characters",
            examples=["Nitish", "Amit"],
        ),
    ]
    email: EmailStr
    linkedin_url: AnyUrl
    age: int = Field(gt=0, lt=120)
    weight: Annotated[float, Field(gt=0, strict=True)]
    married: Annotated[bool, Field(default=False, description="Is the patient married?")]
    allergies: Annotated[Optional[List[str]], Field(default=None, max_length=5)]
    contact_details: Dict[str, str]
```

* `EmailStr` and `AnyUrl` handle common formats without hand-rolled regex (`"linkedin.com"` fails `AnyUrl` without a scheme like `https://`).
* `Optional[T]` allows `None`, **not** omission—give it `= None` if callers may omit the key.
* `Field(...)` adds range/length constraints (`gt`, `lt`, `max_length`), schema metadata (`title`, `description`, `examples` for FastAPI docs), and defaults.
* Pydantic coerces compatible inputs by default (`"75.2"` -> `75.2`); `strict=True` disables coercion.

---

## 4. `@field_validator` (Single Field)

Use `@field_validator` for domain rules or value normalization on one field.

```python
from pydantic import BaseModel, EmailStr, field_validator


class Patient(BaseModel):
    name: str
    email: EmailStr
    age: int

    @field_validator("email")
    @classmethod
    def check_partner_domain(cls, value: str) -> str:
        valid_domains = {"hdfc.com", "icici.com"}
        domain = value.split("@")[-1].lower()
        if domain not in valid_domains:
            raise ValueError("Not a valid domain")
        return value

    @field_validator("name")
    @classmethod
    def uppercase_name(cls, value: str) -> str:
        return value.upper()

    @field_validator("age", mode="after")
    @classmethod
    def validate_age(cls, value: int) -> int:
        if not (0 < value < 100):
            raise ValueError("Age should be between 0 and 100")
        return value
```

* `mode="after"` (default) receives the coerced value (`"30"` -> `30`).
* `mode="before"` receives raw input—comparing `"30"` against `0` and `100` raises `TypeError`.

---

## 5. `@model_validator` (Cross-Field Rules)

When a rule depends on multiple fields, validate the model instead of a single field.

```python
from typing import Dict
from pydantic import BaseModel, model_validator


class Patient(BaseModel):
    name: str
    age: int
    contact_details: Dict[str, str]

    @model_validator(mode="after")
    def validate_emergency_contact(self) -> "Patient":
        if self.age > 60 and "emergency" not in self.contact_details:
            raise ValueError("Patients older than 60 must have an emergency contact")
        return self
```

Always return `self` in `mode="after"` model validators.

---

## 6. `@computed_field` (Derived Attributes)

Derive values from validated fields instead of asking callers to supply them. The method name becomes the field name.

```python
from pydantic import BaseModel, computed_field


class Patient(BaseModel):
    weight: float  # kg
    height: float  # meters

    @computed_field
    @property
    def bmi(self) -> float:
        return round(self.weight / (self.height ** 2), 2)
```

---

## 7. Nested Models

Model structured sub-objects as their own `BaseModel` instead of flat strings so fields validate independently and stay reusable (`Employee`, `Student`).

```python
from pydantic import BaseModel


class Address(BaseModel):
    city: str
    state: str
    pin: str


class Patient(BaseModel):
    name: str
    gender: str
    age: int
    address: Address


patient = Patient(
    name="Nitish",
    gender="male",
    age=35,
    address={"city": "Gurgaon", "state": "Haryana", "pin": "122001"},
)
print(patient.address.city, patient.address.pin)
```

Passing a raw `dict` for `address` works too—Pydantic parses it into `Address`.

---

## 8. Serialization

Export models with `model_dump()` (`dict`) or `model_dump_json()` (`str`).

```python
as_dict = patient.model_dump()
as_json = patient.model_dump_json()

only_name = patient.model_dump(include={"name"})
hide_nested_state = patient.model_dump(exclude={"address": {"state"}})
explicit_only = patient.model_dump(exclude_unset=True)
```

| Option | Effect |
| :--- | :--- |
| `include=...` | Keep only listed fields |
| `exclude=...` | Drop fields (supports nested dicts like `{"address": {"state"}}`) |
| `exclude_unset=True` | Omit fields that fell back to defaults (useful for `PATCH` payloads) |

---

## 9. Quick Decision Guide

| Need | Tool |
| :--- | :--- |
| Standard format (email, URL) | `EmailStr`, `AnyUrl` |
| Bounds, length, metadata, `strict` | `Field(...)` (+ `Annotated`) |
| Custom rule or transform on 1 field | `@field_validator` |
| Rule across 2+ fields | `@model_validator` |
| Value derived from other fields | `@computed_field` + `@property` |
| Structured sub-object | Nested `BaseModel` |

---

## 10. Interview Questions & Answers (Simple Words)

1. **Why use Pydantic if Python already has type hints like `age: int`?**
   * **Answer:** Type hints are only notes—Python still runs if someone passes `"30"`. Pydantic checks the data when your program runs and stops bad data right away.

2. **What is the difference between type validation and data validation?**
   * **Answer:** Type validation checks *what kind* of value you got (like `int` vs `str`). Data validation checks *if the value makes sense* (like `age > 0` or a real email).

3. **Why write `list[str]` instead of just `list`?**
   * **Answer:** `list` only checks that you got a list. `list[str]` also checks every item inside it, so `[123]` gets caught.

4. **Does `Optional[str]` mean you can leave the field out?**
   * **Answer:** No. `Optional[str]` only means `None` is allowed. Add `= None` if the caller is allowed to skip the field completely.

5. **What is type coercion, and when do you turn it off?**
   * **Answer:** Coercion means Pydantic converts close values for you, like `"75.2"` into `75.2`. Turn it off with `strict=True` when `"75.2"` or `1` (for a `bool`) should fail instead of slipping through.

6. **What is the difference between `mode="before"` and `mode="after"` in `@field_validator`?**
   * **Answer:** `mode="before"` gives you the raw input before Pydantic converts it. `mode="after"` (the default) gives you the converted value, so `"30"` is already `30` before you do `0 < value < 100`.

7. **When should you pick `@model_validator` over `@field_validator`?**
   * **Answer:** Use `@field_validator` when one field is enough (like checking an email domain). Use `@model_validator` when two or more fields depend on each other (like requiring an emergency contact if `age > 60`).

8. **What is a `@computed_field`, and why not ask the user for it?**
   * **Answer:** It is a value calculated from other fields, like `bmi` from `weight` and `height`. Calculating it avoids wrong math and keeps stored data from going out of sync.

9. **Why use a nested `BaseModel` for `address` instead of one string?**
   * **Answer:** You can read `patient.address.pin` without splitting text, validate each part on its own, and reuse `Address` in other models like `Employee`.

10. **What is the difference between `model_dump()`, `model_dump_json()`, and `exclude_unset=True`?**
    * **Answer:** `model_dump()` gives a Python `dict`, while `model_dump_json()` gives a JSON string. `exclude_unset=True` leaves out fields the caller never sent, which is great for partial updates (`PATCH`).