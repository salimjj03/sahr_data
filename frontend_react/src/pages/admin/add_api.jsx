import React, {useContext, useState} from "react"
import {Table} from "../../components/utility"
import {UpdateApi} from "../../components/update"
import  {DataContext} from "../../apiRequest"
import apiUrl from "../../config"
import AddApi from "../../components/addApi"
import DataProvider from "../../apiRequest"


function ViewData() {
    const {getData} = useContext(DataContext);
    const [onUpdate, setOnUpdate] = useState(false)
    const platformsData = getData(`${apiUrl.url}/platform`, onUpdate);


    const platformCol = [
        {Header: "Platform", accessor: "name"},
        {Header: "Platform Url", accessor: "api_url"},
        {Header: "Api type", accessor: "api_type_name"}
        ]



    return (<>


{/*          <DataProvider> */}
            <div className="mx-4">
                <AddApi />
            </div>
{/*         </DataProvider> */}

        <Table
        title={"Available Platforms"}
        arr={platformsData?.data || []}
        arrLoading={platformsData?.loading}
        col={platformCol}
        del={true}
        update={true}
        url= {`${apiUrl.url}/platform/`}
        setRefresh={setOnUpdate}
        >
        <UpdateApi update={setOnUpdate}/>
        </Table>


        </>)
    }

export default ViewData