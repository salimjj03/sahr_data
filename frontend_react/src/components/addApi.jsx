import React, {useState, useContext} from "react";
import {Form, Alert, SubmitButton, ConfirmAlert} from "./utility";
import {DataContext} from "../apiRequest";
import axios from "axios";
import {useNavigate} from "react-router-dom";
import apiUrl from "../config"
import {toast} from "react-toastify"

export default function AddApi(){

    const {getData} = useContext(DataContext);
    const navigate = useNavigate();

    const [loading, setLoading] = useState(false);
    const [response, setResponse] = useState(null);
    const [name, setName] = useState("");
    const [platform_id, setPlatform_id] = useState("");
    const [api_type, setApiType] = useState("");
    const [api_token, setApi_token] = useState("");
    const [api_url, setApi_url] = useState("");


    const apis = getData(`${apiUrl.url}/api`);
    const [isConfirm, setIsConfirm] = useState(false);

    function submitPlan(e){
        e.preventDefault();
        setIsConfirm(true);
    }

    function handleClose() {
        setIsConfirm(false);
    }

    function handleConfirm() {

        setIsConfirm(false);
        setLoading(true);
        setResponse(null);
        const data = {
            name, api_type, api_url, api_token
        };

        axios.post(`${apiUrl.url}/platform`, data, {
            headers: {
                "Authorization": `Bearer ${JSON.parse(localStorage.getItem("data")).token}`
                }
            })
        .then((res) => {
            setResponse(res?.data);
            setLoading(false);
            toast.success(res?.data?.message);
            })
        .catch((err) => {
            setResponse(err?.response?.data);
            setLoading(false);
            toast.error(err?.response?.data?.message);
            if (err?.response?.status === 401) {
                localStorage.removeItem("data");
                toast.error("Error: Session Expired");
                navigate("/403_admn_auth25_login", {replace: true})
                }

            })

    }
    return(<>
        {isConfirm && (
          <ConfirmAlert
          isConfirm={setIsConfirm}
          confirm={handleConfirm}
          cancel={handleClose}
          message={`You want to add Plan`}
          />
          )}
        <Form title={"Add Platform"}
            element={
                <form onSubmit={submitPlan} id="addPlan" className="mt-3">
                        { response && (
                        <Alert status = {response?.status || "error"} message={response?.message || "Server Error"} />
                        )}
                        <div className="form-row mb-2">

{/*                            <div className="col-sm-4"> */}
{/*                                 <label htmlFor="validity_days">Platform Id:</label> */}
{/*                                 <input */}
{/*                                 onChange={e => setValidity_days(e.target.value)} */}
{/*                                 className="form-control" */}
{/*                                 type="number" */}
{/*                                 id="validity_days" */}
{/*                                 required */}
{/*                                 placeholder="validity Days" /> */}
{/*                             </div> */}


                            <div className="col-sm-6">
                                <label htmlFor="commission">Platform Name:</label>
                                <input
                                onChange={e => setName(e.target.value)}
                                className="form-control"
                                type="text" id="commission"
                                required
                                placeholder="Enter Platform name" />
                            </div>

                            <div className="col-sm-6">
                                <label htmlFor="commission">Api Token:</label>
                                <input
                                onChange={e => setApi_token(e.target.value)}
                                className="form-control"
                                type="text" id="commission"
                                required
                                placeholder="Api token" />
                            </div>
                        </div>


                        <div className="form-row mb-2">
                            <div className="col-sm-6">
                                <label htmlFor="user1price">API url:</label>
                                <input
                                onChange={e => setApi_url(e.target.value)}
                                className="form-control"
                                type="text"
                                id="Free User"
                                required
                                placeholder="Set api url" />
                            </div>

                            <div className="col-sm-6">
                                <label htmlFor="network_id">Platform type:</label>
                            	<select
                            	id="network_id"
                            	onChange={e => setApiType(e.target.value)}
                            	value={api_type}
                            	className="custom-select">
                                    <option value="">Select Platform type:</option>
                                    {
                                        apis?.data?.map((v, i) =>
                            	        <option key={v.api_id} value={v.api_id}>{v.name}</option>
                            	        )
                                    }
                            	</select>
                            </div>


                        </div>

                        
                        <div className="form-row mb-2">
                        </div>

                        <SubmitButton loading={loading}/>
                    </form>
                }
        />
        </>)
}

