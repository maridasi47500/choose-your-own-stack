
mkdir templates 
python3 scaffold.py country name
python3 scaffold.py user username email password country_id:references
python3 scaffold.py database name
python3 scaffold.py frontend name
python3 scaffold.py backend name
python3 scaffold.py stack database_id:references frontend_id:references backend_id:references
python3 scaffold.py posting_style name
python3 scaffold.py transport name
python3 scaffold.py interests name
python3 scaffold.py mock_gps lat lon place_name begin_time end_time avatar:pic
python3 scaffold.py post  user_id:references  stack_id:references content
python3 scaffold.py userhasinterests interest_id:references user_id:references
python3 scaffold.py userhastransports transport_id:references user_id:references
python3 scaffold.py userhaspostingstyle posting_style_id:references user_id:references
