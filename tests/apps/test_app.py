def test_importing_app():
    # this will raise an exception if pydantic model validation fails for the app
    from ccpnc_oasis_app.apps import NMR_SITES_PATH, app_entry_point

    assert app_entry_point.app.label == 'CCP-NC NMR APP'
    col_quantities = {c.search_quantity for c in app_entry_point.app.columns}
    assert 'results.properties.spectroscopic.chemical_groups' in col_quantities

    mat_menu = next(
        m for m in app_entry_point.app.menu.items if m.title == 'Material Properties'
    )
    mat_quantities = {
        getattr(item, 'search_quantity', None) for item in mat_menu.items
    }
    assert 'results.properties.spectroscopic.chemical_groups' in mat_quantities

    nmr_menu = next(
        m for m in app_entry_point.app.menu.items if m.title == 'NMR Parameters'
    )
    nested = nmr_menu.items[0]
    nested_quantities = {
        getattr(item, 'search_quantity', None) for item in nested.items
    }
    assert f'{NMR_SITES_PATH}.chemical_group' in nested_quantities
    assert f'{NMR_SITES_PATH}.atom_types' in nested_quantities
