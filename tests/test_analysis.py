from pathlib import Path
import sys
import pandas as pd
import pytest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
from analysis import load_data

def test_load_data_adds_season_and_date_parts(tmp_path):
    source=tmp_path/"sample.csv"
    pd.DataFrame({"City":["A","B"],"Date":["2020-01-01","2020-07-01"],"AQI":[50,100]}).to_csv(source,index=False)
    result=load_data(source)
    assert result["Season"].tolist()==["Winter","Monsoon"]
    assert result["Year"].tolist()==[2020,2020]

def test_load_data_rejects_missing_required_columns(tmp_path):
    source=tmp_path/"bad.csv"
    pd.DataFrame({"City":["A"],"Date":["2020-01-01"]}).to_csv(source,index=False)
    with pytest.raises(ValueError):
        load_data(source)
