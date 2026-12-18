from nomad.config.models.plugins import AppEntryPoint
from nomad.config.models.ui import (
    App,
    Axis,
    Column,
    Dashboard,
    Layout,
    Menu,
    MenuItemHistogram,
    MenuItemNestedObject,
    MenuItemTerms,
    SearchQuantities,
    WidgetPeriodicTable,
)

NMR_SITES_PATH = 'results.properties.spectroscopic.nmr_sites'


def create_nmr_parameter_menus():
    """Generate correlated per-site NMR search filters using a nested object."""
    return [
        MenuItemNestedObject(
            path=NMR_SITES_PATH,
            title='NMR Site',
            items=[
                MenuItemTerms(
                    search_quantity=f'{NMR_SITES_PATH}.element',
                    title='Element',
                    show_input=True,
                    options=12,
                    width=12,
                ),
                MenuItemTerms(
                    search_quantity=f'{NMR_SITES_PATH}.chemical_group',
                    title='Chemical Group',
                    show_input=True,
                    options=12,
                    width=12,
                ),
                MenuItemTerms(
                    search_quantity=f'{NMR_SITES_PATH}.atom_types',
                    title='Atom Types',
                    show_input=True,
                    options=10,
                    width=12,
                ),
                MenuItemHistogram(
                    x=Axis(
                        search_quantity=f'{NMR_SITES_PATH}.magnetic_shielding_isotropy',
                        unit='ppm',
                    ),
                    title='Magnetic Shielding Isotropy (ppm)',
                    autorange=True,
                    width=12,
                ),
                MenuItemHistogram(
                    x=Axis(
                        search_quantity=f'{NMR_SITES_PATH}.magnetic_shielding_anisotropy',
                        unit='ppm',
                    ),
                    title='Magnetic Shielding Anisotropy (ppm)',
                    autorange=True,
                    width=12,
                ),
                MenuItemHistogram(
                    x=Axis(
                        search_quantity=f'{NMR_SITES_PATH}.magnetic_shielding_asymmetry',
                    ),
                    title='Magnetic Shielding Asymmetry',
                    autorange=True,
                    width=12,
                ),
                MenuItemHistogram(
                    x=Axis(
                        search_quantity=f'{NMR_SITES_PATH}.magnetic_shielding_span',
                        unit='ppm',
                    ),
                    title='Magnetic Shielding Span (ppm)',
                    autorange=True,
                    width=12,
                ),
                MenuItemHistogram(
                    x=Axis(
                        search_quantity=f'{NMR_SITES_PATH}.magnetic_shielding_skew',
                    ),
                    title='Magnetic Shielding Skew',
                    autorange=True,
                    width=12,
                ),
                MenuItemHistogram(
                    x=Axis(
                        search_quantity=f'{NMR_SITES_PATH}.efg_vzz',
                        unit='a_u_efg',
                    ),
                    title='EFG Vzz (a.u.)',
                    autorange=True,
                    width=12,
                ),
                MenuItemHistogram(
                    x=Axis(
                        search_quantity=f'{NMR_SITES_PATH}.efg_cq',
                        unit='MHz',
                    ),
                    title='EFG Cq (MHz, default isotope)',
                    autorange=True,
                    width=12,
                ),
                MenuItemHistogram(
                    x=Axis(
                        search_quantity=f'{NMR_SITES_PATH}.efg_asymmetry',
                    ),
                    title='EFG Asymmetry (ηQ)',
                    autorange=True,
                    width=12,
                ),
            ],
        ),
    ]

app_entry_point = AppEntryPoint(
    name='NewApp',
    description='NMR app entry point configuration.',
    app=App(
        label='CCP-NC NMR APP',
        path='app',
        category='simulation',
        # Load search quantities from custom schema first
        search_quantities=SearchQuantities(
            include=[
                '*#nomad_oasis_schema_parser_plugin.schema_packages.schema_package.CCPNCSimulation',
                '*#nomad_simulations.schema_packages.model_system.ModelSystem',
                '*#nomad_simulations.schema_packages.particle_state.AtomState',
                '*#nomad_simulations.schema_packages.general.Program',
            ]
        ),
        # Add filters to ensure only entries with custom schema are shown
        filters_locked={
            'section_defs.definition_qualified_name': [
                'nomad_oasis_schema_parser_plugin.schema_packages.schema_package.CCPNCSimulation'
            ]
        },
        columns=[
            # Default visible columns
            Column(
                search_quantity='data.ccpnc_metadata.material_properties.chemical_name#nomad_oasis_schema_parser_plugin.schema_packages.schema_package.CCPNCSimulation',
                label='Chemical Name',
                selected=True,
            ),
            Column(
                search_quantity='results.material.chemical_formula_hill',
                label='Unit Cell Formula',
                selected=True,
            ),
            Column(
                search_quantity='results.properties.spectroscopic.chemical_groups',
                label='Chemical Groups',
                selected=True,
            ),
            Column(
                search_quantity='upload_create_time',
                label='Upload Time',
                selected=True,
            ),
            Column(
                search_quantity='main_author.name',
                label='Main Author',
                selected=True,
            ),
            # Available but unchecked by default
            Column(
                search_quantity='data.ccpnc_metadata.ccpnc_record.immutable_id#nomad_oasis_schema_parser_plugin.schema_packages.schema_package.CCPNCSimulation',
                label='Magres Immutable ID',
                selected=False,
            ),
            Column(
                search_quantity='data.program.name#nomad_oasis_schema_parser_plugin.schema_packages.schema_package.CCPNCSimulation',
                label='DFT Code',
                selected=False,
            ),
            Column(
                search_quantity='data.program.version#nomad_oasis_schema_parser_plugin.schema_packages.schema_package.CCPNCSimulation',
                label='DFT Code Version',
                selected=False,
            ),
            Column(
                search_quantity='data.ccpnc_metadata.ccpnc_record.license#nomad_oasis_schema_parser_plugin.schema_packages.schema_package.CCPNCSimulation',
                label='License',
                selected=True,
            ),
            Column(
                search_quantity='data.ccpnc_metadata.external_database_reference.external_database_name#nomad_oasis_schema_parser_plugin.schema_packages.schema_package.CCPNCSimulation',
                label='External Database',
                selected=False,
            ),
            Column(
                search_quantity='data.ccpnc_metadata.external_database_reference.external_database_reference_code#nomad_oasis_schema_parser_plugin.schema_packages.schema_package.CCPNCSimulation',
                label='External DB reference code',
                selected=False,
            ),
            Column(
                search_quantity='data.ccpnc_metadata.publication_record.doi#nomad_oasis_schema_parser_plugin.schema_packages.schema_package.CCPNCSimulation',
                label='Publication DOI',
                selected=False,
            ),
            Column(
                search_quantity='datasets.dataset_name',
                label='Dataset',
                selected=False,
            ),
        ],
        menu=Menu(
            title='NMR Filters',
            size='sm',
            items=[
                # Material properties submenu
                Menu(
                    title='Material Properties',
                    size='md',
                    items=[
                        MenuItemTerms(
                            search_quantity='data.ccpnc_metadata.material_properties.chemical_name#nomad_oasis_schema_parser_plugin.schema_packages.schema_package.CCPNCSimulation',
                            show_input=False,
                            options=10,
                            width=12,
                        ),
                        MenuItemTerms(
                            search_quantity='results.properties.spectroscopic.chemical_groups',
                            title='Chemical Groups',
                            show_input=True,
                            options=12,
                            width=12,
                        ),
                    ],
                ),
                Menu(
                    title='DFT Code',
                    size='md',
                    items=[
                        MenuItemTerms(
                            search_quantity='data.program.name#nomad_oasis_schema_parser_plugin.schema_packages.schema_package.CCPNCSimulation',
                            show_input=False,
                            options=10,
                            width=12,
                        ),
                        MenuItemTerms(
                            search_quantity='data.program.version#nomad_oasis_schema_parser_plugin.schema_packages.schema_package.CCPNCSimulation',
                            show_input=False,
                            options=10,
                            width=12,
                        ),
                    ],
                ),
                Menu(
                    title='Elements / Formula',
                    size='md',
                    items=[
                        MenuItemTerms(
                            search_quantity='results.material.chemical_formula_iupac',
                            title='Chemical Formula IUPAC',
                            show_input=True,
                            options=0,  # Don't show formula options
                            width=12,
                        ),
                        MenuItemTerms(
                            search_quantity='results.material.chemical_formula_hill',
                            title='Chemical Formula Hill',
                            show_input=True,
                            options=0,  # Don't show formula options
                            width=12,
                        ),
                        MenuItemHistogram(
                            x='results.material.n_elements',
                        ),

                    ],
                ),
                Menu(
                    title='Author/Origin/Dataset',
                    size='md',
                    items=[
                        MenuItemTerms(
                            search_quantity='authors.name',
                            title='Author name',
                            show_input=True,  # checkboxes only; no suggestion data 
                            # indexed for fields inside repeating subsections in this 
                            # nomad-FAIR version
                            options=10,  # No. of display options
                            width=12,
                        ),
                        MenuItemTerms(
                            search_quantity='data.ccpnc_metadata.ccpnc_record.immutable_id#nomad_oasis_schema_parser_plugin.schema_packages.schema_package.CCPNCSimulation',
                            title='Magres Immutable ID',
                            show_input=True,
                            options=0,  # No. of display options
                            width=12,
                        ),
                        MenuItemHistogram(
                            x='upload_create_time',
                            autorange=False,
                        ),
                        MenuItemTerms(
                            search_quantity='datasets.dataset_name',
                            title='Dataset name',
                            show_input=True,
                            options=10,  # No. of display options
                            width=12,
                        ),
                        MenuItemTerms(
                            search_quantity='data.ccpnc_metadata.external_database_reference.external_database_name#nomad_oasis_schema_parser_plugin.schema_packages.schema_package.CCPNCSimulation',
                            title='External Database',
                            show_input=False,
                            options=5,  # No. of display options
                            width=12,
                        ),
                        MenuItemTerms(
                            search_quantity='data.ccpnc_metadata.external_database_reference.external_database_reference_code#nomad_oasis_schema_parser_plugin.schema_packages.schema_package.CCPNCSimulation',
                            title='Database Reference Code',
                            show_input=True,
                            options=0,
                            width=12,
                        ),
                        MenuItemTerms(
                            search_quantity='data.ccpnc_metadata.publication_record.doi#nomad_oasis_schema_parser_plugin.schema_packages.schema_package.CCPNCSimulation',
                            title='Publication DOI',
                            show_input=True,
                            options=0,
                            width=12,
                        ),
                        MenuItemTerms(
                            search_quantity='data.ccpnc_metadata.ccpnc_record.license#nomad_oasis_schema_parser_plugin.schema_packages.schema_package.CCPNCSimulation',
                            title='License',
                            show_input=False,
                            options=5,  # No. of display options
                            width=12,
                        ),
                    ],
                ),
                Menu(
                    title='Functionals',
                    size='md',
                    items=[
                        MenuItemTerms(
                            search_quantity='data.model_method.jacobs_ladder#nomad_oasis_schema_parser_plugin.schema_packages.schema_package.CCPNCSimulation',
                            title='Jacob\'s Ladder',
                            show_input=False,
                            options=10,
                            width=12,
                        ),
                        MenuItemTerms(
                            search_quantity='data.model_method.xc.functional_key#nomad_oasis_schema_parser_plugin.schema_packages.schema_package.CCPNCSimulation',
                            title='XC Functional Names',
                            show_input=False,
                            options=10,  # No. of display options
                            width=12,
                        ),
                    ],
                ),
                Menu(
                    title='NMR Parameters',
                    size='md',
                    items=create_nmr_parameter_menus(),
                ),
            ],
        ),
        dashboard=Dashboard(
            widgets=[
                WidgetPeriodicTable(
                    title = 'Elements of the material',
                    layout={
                        'lg': Layout(h=8, minH=8, minW=12, w=12, x=0, y=0),
                    },
                    search_quantity='results.material.elements',
                    scale='linear',
                )
            ]
        ),
    )
)
