import pytest
import runpy
from pathlib import Path

from email_validator import EmailValidator


@pytest.fixture
def validator():
	return EmailValidator()


@pytest.mark.parametrize(
	"email",
	[
		"user@example.com",
		"user@example.org",
		"user@example.net",
		"user@example.edu",
		"user@example.gov",
	],
)
def test_validate_email_accepts_allowed_tlds(validator, email):
	assert validator.validate_email(email) is True


def test_validate_email_rejects_invalid_tld(validator):
	assert validator.validate_email("user@example.info") is False


@pytest.mark.parametrize(
	"email",
	[
		"userexample.com",
		"user@",
		"@example.com",
		"user@example",
	],
)
def test_validate_email_rejects_invalid_formats(validator, email):
	assert validator.validate_email(email) is False


@pytest.mark.parametrize("tld", [".com", ".org", ".net", ".edu", ".gov"])
def test_has_allowed_tld_accepts_allowed_tlds(validator, tld):
	assert validator.has_allowed_tld(f"user@example{tld}") is True


def test_has_allowed_tld_rejects_disallowed_tld(validator):
	assert validator.has_allowed_tld("user@example.info") is False


def test_detect_duplicates_returns_repeated_emails(validator):
	emails = [
		"user@example.com",
		"user@example.com",
		"user@example.org",
		"user@example.org",
	]

	assert validator.detect_duplicates(emails) == [
		"user@example.com",
		"user@example.org",
	]


def test_detect_duplicates_returns_empty_list_when_none_exist(validator):
	emails = ["user@example.com", "user@example.org"]

	assert validator.detect_duplicates(emails) == []


def test_main_example_prints_results(capsys):
	runpy.run_path(Path(__file__).with_name("email_validator.py"), run_name="__main__")

	output = capsys.readouterr().out
	assert "Email: user@example.com" in output
	assert "Valid: True" in output
	assert "Duplicate emails: ['user@example.com']" in output
