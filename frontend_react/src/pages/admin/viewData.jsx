import React, {useContext, useState} from "react"
import {Table} from "../../components/utility"
import {UpdatePlan} from "../../components/update"
import  {DataContext} from "../../apiRequest"
import apiUrl from "../../config"


function ViewData() {
    const {getData} = useContext(DataContext);
    const [onUpdate, setOnUpdate] = useState(false);
    const plans = getData(`${apiUrl.url}/add_plan`, onUpdate);
//     const planIds = getData(`${apiUrl.url}/plan_ids`, onUpdate);
    const platformsData = getData(`${apiUrl.url}/platform`);
//     const planName = getData("https://jjvtu.com/jj/api/v1/add_plan_name");
//     const planSize = getData("https://jjvtu.com/jj/api/v1/add_plan_size");
//     const planType = getData("https://jjvtu.com/jj/api/v1/add_plan_type");


    const plansCol = [
        {Header: "API Id", accessor: "id"},
        {Header: "Platform", accessor: "platform_name"},
        {Header: "Plan Id", accessor: "plan_id"},
        {Header: "Network", accessor: "network_id"},
        {Header: "Plan Type", accessor: "plan_type"},
        {Header: "Plan Name", accessor: "plan_name"},
        {Header: "Status", accessor: "status"},
        {Header: "Free User", accessor: "user1_price"},
        {Header: "Mega Agent", accessor: "user6_price"},
        {Header: "API", accessor: "user3_price"},
        {Header: "API special", accessor: "user4_price"},
        {Header: "Agent", accessor: "user5_price"},
        {Header: "Dev commission", accessor: "user2_price"},
        {Header: "Validity Days", accessor: "validity_days"},
        {Header: "Commission", accessor: "commission"}
        ]


//     const planNameCol = [
//         {Header: "Name", accessor: "name"}
//         ]
//
//     const planSizeCol = [
//         {Header: "Name", accessor: "name"}
//         ]
//
//     const planTypeCol = [
//         {Header: "Name", accessor: "name"}
//         ]

    return (<>

        <Table
        title={"Available Data Plan"}
        arr={plans?.data || []}
        arrLoading={plans?.loading}
        col={plansCol}
//         del={true}
        update={true}
        activate={true}
        url= {`${apiUrl.url}/add_plan/`}
        setRefresh={setOnUpdate}
        >
        <UpdatePlan update={setOnUpdate} updateData={platformsData}/>
        </Table>


{/*         <Table */}
{/*         title={"Available Plan Name"} */}
{/*         arr={planName?.data || []} */}
{/*         arrLoading={planName?.loading} */}
{/*         col={planNameCol} */}
{/*         del={true} */}
{/*         url="https://jjvtu.com/jj/api/v1/add_plan_name/" */}
{/*         /> */}

{/*         <Table */}
{/*         title={"Available Plan Size"} */}
{/*         arr={planSize?.data || []} */}
{/*         arrLoading={planSize?.loading} */}
{/*         col={planSizeCol} */}
{/*         del={true} */}
{/*         url={"https://jjvtu.com/jj/api/v1/add_plan_size/"} */}
{/*         /> */}

{/*         <Table */}
{/*         title={"Available Plan Type"} */}
{/*         arr={planType?.data || []} */}
{/*         arrLoading={planType?.loading} */}
{/*         col={planTypeCol} */}
{/*         del={true} */}
{/*         url={"https://jjvtu.com/jj/api/v1/add_plan_type/"} */}
{/*         /> */}

        </>)
    }

export default ViewData