import pytest
from pages.home_page import HomePage
from pages.careers_page import CareersPage
from pages.qa_jobs_page import QAJobsPage
from pages.lever_page import LeverPage


@pytest.mark.ui
def test_insider_qa_jobs_flow(browser):
    """
    UI Test:
    - Insider home page
    - Company -> Careers
    - Careers main blocks
    - QA jobs -> See all QA jobs
    - Filter by Istanbul, Turkey + Quality Assurance
    - Verify job list
    - Click View Role -> Lever application page
    """

    home = HomePage(browser)
    careers = CareersPage(browser)
    qa_jobs = QAJobsPage(browser)
    lever = LeverPage(browser)

    home.open()
    assert home.is_home_page_opened(), "Insider home page is not opened."

    home.go_to_careers()
    assert careers.is_opened(), "Careers page is not opened."
    assert careers.are_main_blocks_visible(), "One or more career blocks not visible."

    careers.go_to_qa_jobs()

    qa_jobs.click_see_all_qa_jobs()

    qa_jobs.filter_jobs(location_text="Istanbul, Turkey",
                        department_text="Quality Assurance")

    jobs = qa_jobs.get_job_elements()
    assert len(jobs) > 0, "Filtered job list is empty."

    for job in jobs:
        text = job.text
        assert "Quality Assurance" in text, "Job does not contain 'Quality Assurance'."
        assert "Istanbul" in text, "Job is not in Istanbul."

    qa_jobs.click_view_role_of_first_job()
    assert lever.is_opened(), "Lever application page is not opened after clicking 'View Role'."
