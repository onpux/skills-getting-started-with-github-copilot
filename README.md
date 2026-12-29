# Getting Started with GitHub Copilot

<img src="https://octodex.github.com/images/Professortocat_v2.png" align="right" height="200px" />

Hey @onpux!

Mona here. I'm done preparing your exercise. Hope you enjoy! 💚

Remember, it's self-paced so feel free to take a break! ☕️

[![](https://img.shields.io/badge/Go%20to%20Exercise-%E2%86%92-1f883d?style=for-the-badge&logo=github&labelColor=197935)](https://github.com/onpux/skills-getting-started-with-github-copilot/issues/1)

---

&copy; 2025 GitHub &bull; [Code of Conduct](https://www.contributor-covenant.org/version/2/1/code_of_conduct/code_of_conduct.md) &bull; [MIT License](https://gh.io/mit)

## Demo safety and verification

This repository is a self-paced educational exercise. The FastAPI sample
demonstrates listing activities and accepting signups; it uses Pydantic email
validation and in-memory state. A database and improvised credentials were
deliberately not added because authentication and persistence require a
separate production design.

The API rejects invalid email addresses, duplicate signups, and registrations
that exceed an activity's capacity. It still has no authentication or email
ownership verification, and the participant list is public. Do not deploy it
for real registrations or use real personal data. See
[`src/README.md`](src/README.md) for the complete threat model and API details.

Verify locally from the repository root:

```bash
python -m pip install -r requirements.txt -r requirements-dev.txt
python -m pytest
python -m uvicorn src.app:app --reload
```

