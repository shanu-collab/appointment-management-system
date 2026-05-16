from django.http import HttpResponse


def home(request):

    return HttpResponse("""

    <html>

    <head>

        <title>Appointment Management System</title>

        <style>

            body{
                margin:0;
                padding:0;
                background:#f4f6f9;
                font-family:Arial;
            }

            .navbar{
                background:#2c3e50;
                color:white;
                padding:20px;
                text-align:center;
                font-size:28px;
                font-weight:bold;
            }

            .container{
                width:80%;
                margin:auto;
                margin-top:60px;
                text-align:center;
            }

            .box{
                background:white;
                padding:50px;
                border-radius:15px;
                box-shadow:0px 0px 15px lightgray;
            }

            h1{
                color:#2c3e50;
                font-size:45px;
            }

            p{
                font-size:22px;
                color:gray;
            }

            button{
                background:#3498db;
                color:white;
                border:none;
                padding:15px 35px;
                font-size:20px;
                border-radius:8px;
                cursor:pointer;
                margin-top:20px;
            }

        </style>

    </head>

    <body>

        <div class="navbar">
            Appointment Management System
        </div>

        <div class="container">

            <div class="box">

                <h1>Welcome</h1>

                <p>
                    Book and manage appointments easily using Django.
                </p>

                <a href="/appointment/">

                    <button>
                        Book Appointment
                    </button>

                </a>

            </div>

        </div>

    </body>

    </html>

    """)



def appointment(request):

    return HttpResponse("""

    <html>

    <head>

        <title>Book Appointment</title>

        <style>

            body{
                font-family:Arial;
                background:#f4f4f4;
            }

            .form-box{
                width:40%;
                margin:auto;
                margin-top:50px;
                background:white;
                padding:40px;
                border-radius:10px;
                box-shadow:0px 0px 10px lightgray;
            }

            h1{
                text-align:center;
                color:#2c3e50;
            }

            input{
                width:100%;
                padding:12px;
                margin-top:10px;
                margin-bottom:20px;
            }

            button{
                width:100%;
                padding:12px;
                background:#3498db;
                color:white;
                border:none;
                font-size:18px;
                border-radius:5px;
            }

        </style>

    </head>

    <body>

        <div class="form-box">

            <h1>Book Appointment</h1>

            <form>

                <input type="text" placeholder="Enter Name">

                <input type="email" placeholder="Enter Email">

                <input type="text" placeholder="Enter Phone Number">

                <input type="date">

                <input type="time">

                <button>
                    Submit
                </button>

            </form>

        </div>

    </body>

    </html>

    """)
    