from db import connect_to_dynamodb, create_users_table, add_users_table, read_users_table, create_commande_table, add_commande_table, read_commande_table, update_commandetable, delete_users_table, requette_cle_primaire, update_item_table

db = connect_to_dynamodb()
#etteds

if db:
    create_users_table(db)
    add_users_table(db)
    read_users_table(db)
    create_commande_table(db)
    add_commande_table(db)
    read_commande_table(db)
    update_commandetable(db)
    delete_users_table(db)
    requette_cle_primaire(db)
    update_item_table(db)