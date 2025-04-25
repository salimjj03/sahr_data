import React, {useContext, useState, useEffect} from "react"
import {Table} from "../../components/utility"
import {UpdatePlan, UpdatePlanIds} from "../../components/update"
import  {DataContext} from "../../apiRequest"
import apiUrl from "../../config"


function ViewData() {
    const {getData} = useContext(DataContext);
    const [onUpdate, setOnUpdate] = useState(false);
    const [value, setValue] = useState(null)
    const [data, setData] = useState([])
    const [active, setActive] = useState(null)

    const planIds = getData(`${apiUrl.url}/plan_ids`, onUpdate);
    const platformsData = getData(`${apiUrl.url}/platform`);

    const planIdsCol = [
        {Header: "Platform name", accessor: "platform_name"},
        {Header: "Network", accessor: "network_id"},
        {Header: "Plan Type", accessor: "plan_type"},
        {Header: "250 MB ID", accessor: "mb_250"},
        {Header: "500 MB ID", accessor: "mb_500"},
        {Header: "750 MB ID", accessor: "mb_750"},
        {Header: "1 GB ID", accessor: "gb_1"},
        {Header: "1.5 GB ID", accessor: "gb_1_5"},
        {Header: "2 GB ID", accessor: "gb_2"},
        {Header: "3 GB ID", accessor: "gb_3"},
        {Header: "5 GB ID", accessor: "gb_5"},
        {Header: "10 GB ID", accessor: "gb_10"},
        {Header: "12 GB ID", accessor: "gb_12"},
        {Header: "15 GB ID", accessor: "gb_15"},
        {Header: "20 GB ID", accessor: "gb_20"},
        {Header: "25 GB ID", accessor: "gb_25"},
        {Header: "30 GB ID", accessor: "gb_30"},
        {Header: "40 GB ID", accessor: "gb_40"},
        {Header: "50 GB ID", accessor: "gb_50"},
        {Header: "75 GB ID", accessor: "gb_75"},
        {Header: "100 GB ID", accessor: "gb_100"},
        ]

    useEffect( () => {
        if (planIds?.data ) {
        setValue( () => handleFilter(platformsData?.data[0]?.platform_id)  )
        setActive(() => platformsData?.data[0]?.platform_id)
        }
        }, [planIds?.data ] )

    useEffect( () => {
          setData(platformsData?.data)
        }, [platformsData?.data] )

    const handleFilter = (name) => {
        setValue( () => planIds?.data?.filter( (v) => v.platform_id == name ) )
        setActive( () => name )
        }

    return (<>
        <div className="m-4 d-flex justify-content-center flex-wrap"
        style={{ gap: 10 }}>
        { data?.map( (v, i) => (
            <button
            onClick={ () => handleFilter(v.platform_id) }
             className={`btn ${ active == v.platform_id ? "btn-success" : "btn-primary"} `} key={i}>
             {v.name}
             </button>
            )
            )}
        </div>

        <Table
        title={"Platforms Data Plan Ids"}
        arr={value || []}
        arrLoading={planIds?.loading}
        col={planIdsCol}
//         del={true}
        update={true}
        url= {`${apiUrl.url}/plan_ids/`}
        >
        <UpdatePlanIds update={setOnUpdate} updateData={platformsData}/>
        </Table>


        </>)
    }

export default ViewData