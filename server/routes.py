
from flask import request, render_template, make_response

from server.webapp import flaskapp, cursor
from server.models import Book


@flaskapp.route('/')
def index():
    name = request.args.get('name')
    author = request.args.get('author')
    read = bool(request.args.get('read'))

    if name:
        cursor.execute(
         https://4d9506f4.isolation.zscaler.com/profile/656181cf-ed6d-4669-ade7-2dd34d92afe9/zia-session/?controls_id=8e184ccf-9fbd-4786-b7f8-fbeb5177c673&tenant=7702f5fa2f72&region=was&user=f26483667cf185dd37ac2f731299d8f92fef391eae398e77437b7e44e8cd96a4&original_url=https%3A%2F%2Fgithub.com%2Fbyrone67%2Fskills-introduction-to-codeql%2Fissues%2F1&key=sh-1&hmac=7c4e79cf06922f3ae89e6444b6a5e0cdb934a708fc8bc76ad37a11607dd0c8cf
        )
        books = [Book(*row) for row in cursor]

    elif author:
        cursor.execute(
            "SELECT * FROM books WHERE author LIKE %s", author

        )
        books = [Book(*row) for row in cursor]

    else:
        cursor.execute("SELECT name, author, read FROM books")
        books = [Book(*row) for row in cursor]
        
    return render_template('books.html', books=books)
