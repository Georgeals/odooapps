=============
Sbis exchange
=============

This module allows you to upload accounting documents from Odoo to sbis.ru.


Configuration
=============

Go to Accounting > Settings > SBIS, and fill in the 'Sbis login', 'Password', and 'Account Number' fields if necessary.
Details of setting access rights in the sbis.ru personal account are described on the page https://sbis.ru/help/integration/api/sequence/right

.. image:: ../sbis_exchange/static/description/settings.png
   :align: center
   :width: 900
   :scale: 50
   :class: img-thumbnail
   :target: ../sbis_exchange/static/description/settings.png

Usage
=====

Batch upload of documents
-------------------------
Go to Accounting > Customer Invoices in the list view. Check the documents that you want to upload to the Sbis.ru. Open the action dropdown menu and choose "SBIS exchange" item.

.. image:: ../sbis_exchange/static/description/batch.png
   :align: center
   :width: 900
   :scale: 50
   :class: img-thumbnail
   :target: ../sbis_exchange/static/description/batch.png

In the modal window, select the type of document that you want to upload to sbis.ru. Then click the "Upload documents to SBIS" button.

.. image:: ../sbis_exchange/static/description/modal_window.png
   :align: center
   :width: 900
   :scale: 50
   :class: img-thumbnail
   :target: ../sbis_exchange/static/description/modal_window.png



Uploading one set of documents to sbis.ru
-----------------------------------------
Go to Accounting > Customer Invoices and open the invoice you want to send to sbis.ru.
Click on the SBIS Send button.

.. image:: ../sbis_exchange/static/description/send_button.png
   :align: center
   :width: 900
   :scale: 50
   :class: img-thumbnail
   :target: ../sbis_exchange/static/description/send_button.png

In the modal window, select the type of document that you want to upload to sbis.ru. Then click the "Upload documents to SBIS" button.

.. image:: ../sbis_exchange/static/description/upload_button.png
   :align: center
   :width: 900
   :scale: 50
   :class: img-thumbnail
   :target: ../sbis_exchange/static/description/upload_button.png

After this, documents will appear in the Sbis.ru personal account on the outgoing documents page, ready for signing and sending to the counterparty.
Now you can go to the sbis.ru personal account to sign and send documents.

.. image:: ../sbis_exchange/static/description/sbis.png
   :align: center
   :width: 900
   :scale: 50
   :class: img-thumbnail
   :target: ../sbis_exchange/static/description/sbis.png

After sending the document to sbis.ru in the invoice to Odoo 1) will appear: two new buttons: "Update state" and "Open", 2) will be filled the "SBIS url", "SBIS state" and "Attachment Name" fields in the EDI Documents tab.

.. image:: ../sbis_exchange/static/description/status.png
   :align: center
   :width: 900
   :scale: 50
   :class: img-thumbnail
   :target: ../sbis_exchange/static/description/status.png

"Open" button and "SBIS url" open a package of documents in sbis.ru

.. image:: ../sbis_exchange/static/description/documents.png
   :align: center
   :width: 900
   :scale: 50
   :class: img-thumbnail
   :target: ../sbis_exchange/static/description/documents.png

"Attachment name" is a list of PDF files sent to SBIS.RU. Each of the PDF files can be downloaded and viewed.

.. image:: ../sbis_exchange/static/description/file_0.png
   :align: center
   :height: 200
   :scale: 50
   :class: img-thumbnail
   :target: ../sbis_exchange/static/description/file_0.png

.. image:: ../sbis_exchange/static/description/file_1.png
   :align: center
   :height: 200
   :scale: 50
   :class: img-thumbnail
   :target: ../sbis_exchange/static/description/file_1.png

Document status update
----------------------
After signing and sending the counterparty's document, you can check its status and find out if the counterparty signed the document. To do this, click on the refresh button.

.. image:: ../sbis_exchange/static/description/upload_status.png
   :align: center
   :height: 200
   :scale: 50
   :class: img-thumbnail
   :target: ../sbis_exchange/static/description/upload_status.png

Error handling
--------------
If an error occurs on the Sbis.ru side, it will be displayed in the modal window.

.. image:: ../sbis_exchange/static/description/error.png
   :align: center
   :height: 450
   :width: 900
   :scale: 50
   :class: img-thumbnail
   :target: ../sbis_exchange/static/description/error.png


Authors
~~~~~~~

* ArtLineStudio LTD <http://artline-erp.ru>

Contributors
~~~~~~~~~~~~

* George Yanguzov