async function extractInfo(){

    const paragraph = document.getElementById("paragraph").value

    const response = await fetch("/extract",{
        method:"POST",
        headers:{
            "Content-Type":"application/json"
        },
        body:JSON.stringify({
            paragraph:paragraph
        })
    })

    const data = await response.json()

    document.getElementById("result").innerText = data.result
}