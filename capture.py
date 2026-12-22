import subprocess, time, urllib.request
from playwright.sync_api import sync_playwright
p = subprocess.Popen("streamlit run app.py --server.headless true --server.port 8501".split(), stdout=open("/tmp/st.log","w"), stderr=subprocess.STDOUT)
for _ in range(40):
    try: urllib.request.urlopen("http://localhost:8501"); break
    except Exception: time.sleep(1)
with sync_playwright() as s:
    b = s.chromium.launch(); pg = b.new_page(viewport={"width":1280,"height":900})
    def shot(name):
        time.sleep(4)
        assert pg.locator('[data-testid="stException"]').count() == 0, name
        h = pg.evaluate("document.querySelector('[data-testid=stMain]').scrollHeight")
        pg.set_viewport_size({"width":1280,"height":max(700,h)}); time.sleep(2)
        pg.screenshot(path=f"screenshots/{name}.png")
    pg.goto("http://localhost:8501"); pg.wait_for_selector("h1"); shot("1_home")
    pg.get_by_test_id("stRadioGroup").get_by_text("Predict", exact=True).click(); pg.get_by_text("Predict Final Marks").wait_for(); shot("2_form")
    pg.get_by_role("button", name="Predict Performance").click(); pg.get_by_text("Improvement suggestions").wait_for(); shot("3_prediction")
    print(pg.locator('[data-testid="stMetricValue"]').all_inner_texts())
    pg.get_by_test_id("stRadioGroup").get_by_text("Data Insights", exact=True).click(); pg.get_by_text("Data Insights").nth(1).wait_for(); shot("4_insights")
    pg.get_by_test_id("stRadioGroup").get_by_text("About", exact=True).click(); pg.get_by_text("About the Project").wait_for(); shot("5_about")
    b.close()
p.terminate()
