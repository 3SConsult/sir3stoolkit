Object Types, Properties, and Result Value Types
------------------------------------------------

.. note:: The German descriptions always take precedence - the English ones are translations; those corrected by hand are marked (unsure translation).
   Aggregated global view across configured network types.
   The below sections lists all table names from self.ObjectTypes_TableNames, along with their properties, result properties, and respective object type from self.ObjectTypes (needed for toolkit operations like self.InsertElement(), self.GetPropertiesOfElementType()).
   Result properties additionally list a German and English Description and the Standard Physical Unit where known, from SIR 3S's data point catalog (Common/SirDB-90-15.xml of the SIR 3S installation; wrong English titles corrected by hand, see result_props_descriptions.ipynb). Units marked (model setting) follow the model's input units (GeneralSection properties Idqm for flow, Idph for pressure) - the unit given there is only an example, from SIR 3S's test models.
   Use :meth:`sir3stoolkit.mantle.dataframes.SIR3S_Model_Dataframes.get_result_file_properties` to check what physical units were actually used in your local calculation, which can deviate from the standard physical units here.
   Each object type lists its Object Category - determined via the Toolkit API where possible, by hand otherwise, Unknown where neither was certain - and the toolkit method to create it, where one was shown to create a real instance of it (see object_types_categories.ipynb).

AGSN
^^^^
Object Type: ``AGSN_HydraulicProfile``

Object Category: Unknown


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Aktiv``
     - ``int32``
   * - ``AllNodesAndLinks``
     - ``dictionary`2``
   * - ``InVariant``
     - ``boolean``
   * - ``Lfdnr``
     - ``int32``
   * - ``MainWay``
     - ``iagsnway``
   * - ``Name``
     - ``string``
   * - ``ObjsString``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Tk``
     - ``string``

Result Properties
"""""""""""""""""

No result properties found.

ALLG
^^^^
Object Type: ``GeneralSection``

Object Category: Model-wide settings


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Forc``
     - ``int32``
   * - ``Idph``
     - ``int32``
   * - ``Idqm``
     - ``int32``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Netztyp``
     - ``int32``
   * - ``Pfadol1``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``bz.ArtTh``
     - ``int32``
   * - ``bz.CalcNetwork``
     - ``int32``
   * - ``bz.Cdat``
     - ``string``
   * - ``bz.CheckMod``
     - ``int32``
   * - ``bz.CheckRes``
     - ``int32``
   * - ``bz.Cuhr``
     - ``string``
   * - ``bz.Czon``
     - ``string``
   * - ``bz.Fk``
     - ``string``
   * - ``bz.Iart``
     - ``int32``
   * - ``bz.Idra``
     - ``int32``
   * - ``bz.Itrenn``
     - ``int32``
   * - ``bz.Jwarn``
     - ``int32``
   * - ``bz.Knuvtyp``
     - ``int32``
   * - ``bz.Lfqsv``
     - ``single``
   * - ``bz.Schwellqsig``
     - ``single``
   * - ``bz.ThInst``
     - ``int32``
   * - ``bz.ThStat``
     - ``int32``
   * - ``bz.Thfakt``
     - ``int32``
   * - ``bz.ValidAggr``
     - ``int32``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``CPUTIME``
     - ``CPU-Zeit seit Start``
     - ``CPU time since start``
     - ``[s]``
   * - ``CVERSO``
     - ``Versionskennung``
     - ``Version identifier``
     - ``[text]``
   * - ``EXSTAT``
     - ``Exit-Status der Berechnung``
     - ``Exit status of the calculation``
     - ``[]``
   * - ``FWVB_DPHMIN``
     - ``Min. Differenzdruck aller Verbraucher``
     - ``Min. differential pressure of all consumers``
     - ``[bar]`` (model setting)
   * - ``FWVB_TVLMIN``
     - ``Min. VL-Temperatur aller Verbraucher``
     - ``Min. supply temperature of all consumers (unsure translation)``
     - ``[°C]``
   * - ``INTERAKTRG``
     - ``Anzahl benötigter Sign.-Durchläufe``
     - ``Number of required signal model runs``
     - ``[]``
   * - ``INTERAKTTH``
     - ``Anzahl benötigter therm. Durchläufe``
     - ``Number of required therm. runs``
     - ``[]``
   * - ``ITERHY``
     - ``Anzahl benötigter hydr. Iterationen``
     - ``Number of required hydr. iterations``
     - ``[]``
   * - ``ITERTH``
     - ``Anzahl benötigter therm. Iterationen``
     - ``Number of required therm. iterations``
     - ``[]``
   * - ``JWARN``
     - ``Warnstufe``
     - ``Warning level``
     - ``[]``
   * - ``KNOT_PHMAX``
     - ``Max. Knotendruck im Netz``
     - ``Max. Node pressure in the network``
     - ``[bar]`` (model setting)
   * - ``KNOT_PHMAX_R``
     - ``Max. Knotendruck im Netz RL``
     - ``Max. node pressure in the return network (unsure translation)``
     - ``[bar]`` (model setting)
   * - ``KNOT_PHMAX_U``
     - ``Max. Knotendruck im Netz undef.``
     - ``Max. Node pressure in the network undef.``
     - ``[bar]`` (model setting)
   * - ``KNOT_PHMAX_V``
     - ``Max. Knotendruck im Netz VL``
     - ``Max. node pressure in the supply network (unsure translation)``
     - ``[bar]`` (model setting)
   * - ``KNOT_PHMIN``
     - ``Min. Knotendruck im Netz``
     - ``Min. node pressure in the net``
     - ``[bar]`` (model setting)
   * - ``KNOT_PHMIN_R``
     - ``Min. Knotendruck im Netz RL``
     - ``Min. node pressure in the return network (unsure translation)``
     - ``[bar]`` (model setting)
   * - ``KNOT_PHMIN_U``
     - ``Min. Knotendruck im Netz undef.``
     - ``Min. node pressure in the net undef.``
     - ``[bar]`` (model setting)
   * - ``KNOT_PHMIN_V``
     - ``Min. Knotendruck im Netz VL``
     - ``Min. node pressure in the supply network (unsure translation)``
     - ``[bar]`` (model setting)
   * - ``LFQSV``
     - ``Lastfaktor für Strangentnahmen``
     - ``Load factor for line withdrawals (unsure translation)``
     - ``[]``
   * - ``LINEPACKGEOM``
     - ``Gesamt-Linepack Rohrinhalt``
     - ``Total linepack pipe content (unsure translation)``
     - ``[(N)m3]``
   * - ``LINEPACKGES``
     - ``Gesamt-Linepack``
     - ``Total Linepack``
     - ``[(N)m3]``
   * - ``LINEPACKRATE``
     - ``Gesamt-Linepack-Rate``
     - ``Total linepack rate``
     - ``[(N)m3/h]``
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``MFVHYUV``
     - ``Fehlmenge FWVB aus hydr. Unterversorgung``
     - ``Shortfall FWVB from hydr. undersupply``
     - ``[m3/h|t/h]`` (model setting)
   * - ``MFVTHUV``
     - ``Fehlmenge FWVB aus ther. Unterversorgung``
     - ``Shortfall FWVB from ther. Undersupply``
     - ``[m3/h|t/h]`` (model setting)
   * - ``MKNUV``
     - ``Fehlmenge KNOT aus Unterversorgung``
     - ``Shortfall KNOT from undersupply``
     - ``[m3/h|t/h]`` (model setting)
   * - ``NETZABN``
     - ``Netzabnahme``
     - ``Network withdrawal (unsure translation)``
     - ``[m3/h|t/h]`` (model setting)
   * - ``NETZABNEXITS``
     - ``Netzabnahme ohne Druckränder``
     - ``Network withdrawal without pressure boundaries (unsure translation)``
     - ``[m3/h|t/h]`` (model setting)
   * - ``NETZBEZ``
     - ``Netzbezug``
     - ``Network supply (unsure translation)``
     - ``[m3/h|t/h]`` (model setting)
   * - ``NFEHL``
     - ``Anzahl Fehler im Berechnungsabschnitt``
     - ``Number of errors in the calculation section``
     - ``[]``
   * - ``NFVHYUV``
     - ``Anzahl FWVB mit hydr. Unterversorgung``
     - ``Number of FWVB with hydr. undersupply``
     - ``[]``
   * - ``NFVTHUV``
     - ``Anzahl FWVB mit ther. Unterversorgung``
     - ``Number of FWVB with ther. Undersupply``
     - ``[]``
   * - ``NKNUV``
     - ``Anzahl KNOT mit Unterversorgung``
     - ``Number of KNOTs with undersupply``
     - ``[]``
   * - ``NMELD``
     - ``Anzahl Meldungen im Berechnungsabschnitt``
     - ``Number of messages in the calculation section``
     - ``[]``
   * - ``NPGREST``
     - ``Anzahl aktiver PGRP in Restriktion``
     - ``Number of active PGRP in restriction``
     - ``[]``
   * - ``NWARN``
     - ``Anzahl Warnungen im Berechnungsabschnitt``
     - ``Number of warnings in the calculation section``
     - ``[]``
   * - ``PAV``
     - ``Mittlerer Druck``
     - ``Mean pressure (unsure translation)``
     - ``[bar,a]``
   * - ``RHOAV``
     - ``Mittlere Dichte``
     - ``Mean density (unsure translation)``
     - ``[kg/m3]``
   * - ``SNAPSHOTTYPE``
     - ``Typ des Zeitpunktes/Ausgabedatensatzes``
     - ``Type of time/output data set``
     - ``[text]``
   * - ``TAV``
     - ``Mittlere Temperatur``
     - ``Average temperature``
     - ``[°C]``
   * - ``TIMESTAMP``
     - ``Zeitstempel nach ISO 8601``
     - ``Time stamp according to ISO 8601``
     - ``[text]``
   * - ``TVMINMAX``
     - ``Maximum der erf. min. VL-Temperatur``
     - ``Maximum of the required min. supply temperature (unsure translation)``
     - ``[°C]``
   * - ``USRTIME``
     - ``USR-Zeit seit Start``
     - ``USR time since start``
     - ``[s]``

ANTP
^^^^
Object Type: ``DrivePowerTable``

Object Category: Table (rows: ``ANTP_ROWS``) - create with :meth:`SIR3S_Model.InsertElement <sir3stoolkit.core.wrapper.SIR3S_Model.InsertElement>`, add rows with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Beschreibung``
     - ``string``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Tk``
     - ``string``
   * - ``Zeitoption``
     - ``int32``

Result Properties
"""""""""""""""""

No result properties found.

ANTP_ROWS
^^^^^^^^^
Object Type: ``DrivePowerTable_Row``

Object Category: Table row of ``ANTP`` - create with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Fk``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Pamax``
     - ``single``
   * - ``Pk``
     - ``string``
   * - ``Tumg``
     - ``single``

Result Properties
"""""""""""""""""

No result properties found.

ARRW
^^^^
Object Type: ``Arrow``

Object Category: Graphical object


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Angle``
     - ``double``
   * - ``Beschreibung``
     - ``string``
   * - ``Fkcont``
     - ``string``
   * - ``GeometriesDiffer``
     - ``boolean``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``SymbolFactor``
     - ``double``
   * - ``Tk``
     - ``string``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``bz.Fk``
     - ``string``

Result Properties
"""""""""""""""""

No result properties found.

ATMO
^^^^
Object Type: ``Atmosphere``

Object Category: Model-wide settings


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``InVariant``
     - ``boolean``
   * - ``Indbarf``
     - ``int32``
   * - ``Name``
     - ``string``
   * - ``Patmos``
     - ``single``
   * - ``Pk``
     - ``string``
   * - ``Rgas``
     - ``single``
   * - ``Rpoly``
     - ``single``
   * - ``Tatmos``
     - ``single``

Result Properties
"""""""""""""""""

No result properties found.

AVOS
^^^^
Object Type: ``CrossSectionTable``

Object Category: Table (rows: ``AVOS_ROWS``) - create with :meth:`SIR3S_Model.InsertElement <sir3stoolkit.core.wrapper.SIR3S_Model.InsertElement>`, add rows with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Beschreibung``
     - ``string``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Tk``
     - ``string``
   * - ``Zeitoption``
     - ``int32``

Result Properties
"""""""""""""""""

No result properties found.

AVOS_ROWS
^^^^^^^^^
Object Type: ``CrossSectionTable_Row``

Object Category: Table row of ``AVOS`` - create with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Fk``
     - ``string``
   * - ``Flaeche``
     - ``single``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Ordinate``
     - ``single``
   * - ``Pk``
     - ``string``

Result Properties
"""""""""""""""""

No result properties found.

BEVE
^^^^
Object Type: ``VentValve``

Object Category: Bypass element (one end node) - create with :meth:`SIR3S_Model.AddNewBypassElement <sir3stoolkit.core.wrapper.SIR3S_Model.AddNewBypassElement>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Alpha``
     - ``single``
   * - ``Angle``
     - ``double``
   * - ``Beschreibung``
     - ``string``
   * - ``Dgr``
     - ``single``
   * - ``Dkl``
     - ``single``
   * - ``Fkcont``
     - ``string``
   * - ``Fkfstf``
     - ``string``
   * - ``GeometriesDiffer``
     - ``boolean``
   * - ``Ibedef``
     - ``int32``
   * - ``Ibetyp``
     - ``int32``
   * - ``Idreferenz``
     - ``string``
   * - ``Iekl``
     - ``int32``
   * - ``InVariant``
     - ``boolean``
   * - ``Iplanung``
     - ``int32``
   * - ``Knotk``
     - ``string``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Poeff``
     - ``single``
   * - ``Qlbmax``
     - ``single``
   * - ``Qlekl``
     - ``single``
   * - ``Rgbeve``
     - ``single``
   * - ``SymbolFactor``
     - ``double``
   * - ``SymbolGraf``
     - ``symbol1c_graf``
   * - ``Tk``
     - ``string``
   * - ``Trohr``
     - ``single``
   * - ``Vgrest``
     - ``single``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``Zkor``
     - ``single``
   * - ``bz.Fk``
     - ``string``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``IAKTIV``
     - ``Netztrennstatus``
     - ``Network separation status (unsure translation)``
     - ``[]``
   * - ``IND``
     - ``Betriebszustand``
     - ``Operating status``
     - ``[]``
   * - ``M``
     - ``Fluidmassenstrom``
     - ``Fluid mass flow``
     - ``[kg/s]``
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``MLUFT``
     - ``Luftmassenstrom``
     - ``Air mass flow``
     - ``[kg/s]``
   * - ``PHI``
     - ``Querschnitt Be- und Entlüftung``
     - ``Cross-section ventilation and exhaust``
     - ``[%]``
   * - ``PLUFT``
     - ``Druck im Luftvolumen``
     - ``Air volume pressure``
     - ``[bar,a]``
   * - ``QLUFT``
     - ``Luftvolumenstrom``
     - ``Air volume flow``
     - ``[m3/s]``
   * - ``QM``
     - ``Durchfluss``
     - ``Flow rate``
     - ``[m3/h|t/h]`` (model setting)
   * - ``QMLUFT``
     - ``Luftstrom``
     - ``Air flow``
     - ``[m3/h|t/h]`` (model setting)
   * - ``RHO``
     - ``Dichte``
     - ``Density``
     - ``[kg/m3]``
   * - ``TLUFT``
     - ``Lufttemperatur``
     - ``Air temperature``
     - ``[°C]``
   * - ``VLUFT``
     - ``Strömungsgeschwindigkeit Luft``
     - ``Air flow velocity``
     - ``[m/s]``
   * - ``VOLLUFT``
     - ``Luftvolumen``
     - ``Air volume``
     - ``[m3]``

BEWI
^^^^
Object Type: ``VentilatedPressureAirVessel``

Object Category: Bypass element (one end node) - create with :meth:`SIR3S_Model.AddNewBypassElement <sir3stoolkit.core.wrapper.SIR3S_Model.AddNewBypassElement>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``A``
     - ``single``
   * - ``Angle``
     - ``double``
   * - ``Beschreibung``
     - ``string``
   * - ``Dn``
     - ``single``
   * - ``Fkatab``
     - ``string``
   * - ``Fkcont``
     - ``string``
   * - ``Fkfstf``
     - ``string``
   * - ``GeometriesDiffer``
     - ``boolean``
   * - ``Hb``
     - ``single``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Indatab``
     - ``int32``
   * - ``Iplanung``
     - ``int32``
   * - ``Knotk``
     - ``string``
   * - ``Lta``
     - ``single``
   * - ``Name``
     - ``string``
   * - ``Pg0``
     - ``single``
   * - ``Pk``
     - ``string``
   * - ``Rgas``
     - ``single``
   * - ``Rpoly``
     - ``single``
   * - ``SymbolFactor``
     - ``double``
   * - ``SymbolGraf``
     - ``symbol1c_graf``
   * - ``Tgas``
     - ``single``
   * - ``Tk``
     - ``string``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``Zetaneg``
     - ``single``
   * - ``Zetapos``
     - ``single``
   * - ``Zkor``
     - ``single``
   * - ``bz.Fk``
     - ``string``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``HLUFT``
     - ``Druckhöhe im Luftvolumen``
     - ``Pressure head in the air volume``
     - ``[mNN]`` (model setting)
   * - ``IAKTIV``
     - ``Netztrennstatus``
     - ``Network separation status (unsure translation)``
     - ``[]``
   * - ``IND``
     - ``Betriebszustand``
     - ``Operating status``
     - ``[]``
   * - ``M``
     - ``Massenstrom``
     - ``Mass flow``
     - ``[kg/s]``
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``PLUFT``
     - ``Druck im Luftvolumen``
     - ``Air volume pressure``
     - ``[bar,a]``
   * - ``QM``
     - ``Durchfluss``
     - ``Flow rate``
     - ``[m3/h|t/h]`` (model setting)
   * - ``RHO``
     - ``Dichte``
     - ``Density``
     - ``[kg/m3]``
   * - ``T``
     - ``Fluidtemperatur``
     - ``Fluid temperature``
     - ``[°C]``
   * - ``TLUFT``
     - ``Temperatur im Luftvolumen``
     - ``Air volume temperature``
     - ``[°C]``
   * - ``V``
     - ``Strömungsgeschwindigkeit Anschluss``
     - ``Flow velocity connection``
     - ``[m/s]``
   * - ``VOL``
     - ``Wasservolumen``
     - ``Water volume``
     - ``[m3]``
   * - ``VOLLUFT``
     - ``Luftvolumen``
     - ``Air volume``
     - ``[m3]``
   * - ``VOLLUFT1``
     - ``Luftvolumen unter Tauchrohr``
     - ``Air volume under immersion tube``
     - ``[m3]``
   * - ``WALTER``
     - ``Wasseralter``
     - ``Water age``
     - ``[h]``
   * - ``WST``
     - ``Wasserstand``
     - ``Water level``
     - ``[m]``

BREF
^^^^
Object Type: ``SwitchInBlock``

Object Category: Container or block element


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Beschreibung``
     - ``string``
   * - ``BoundingRectangle``
     - ``irectangle``
   * - ``ElementFont``
     - ``c3sfont``
   * - ``Fkblock``
     - ``string``
   * - ``Fkcont``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``TextColor``
     - ``color``
   * - ``Tk``
     - ``string``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``

Result Properties
"""""""""""""""""

No result properties found.

CIRC
^^^^
Object Type: ``Circle``

Object Category: Graphical object


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Beschreibung``
     - ``string``
   * - ``FillColor``
     - ``color``
   * - ``Fkcont``
     - ``string``
   * - ``GeometriesDiffer``
     - ``boolean``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``LineColor``
     - ``color``
   * - ``LineWidthMM``
     - ``double``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Tk``
     - ``string``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``bz.Fk``
     - ``string``

Result Properties
"""""""""""""""""

No result properties found.

CONT
^^^^
Object Type: ``ObjectContainerSymbol``

Object Category: Container or block element


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``BoundingRectangle``
     - ``irectangle``
   * - ``GeometriesDiffer``
     - ``boolean``
   * - ``Id``
     - ``int32``
   * - ``Idparent``
     - ``int32``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Lfdnr``
     - ``int32``
   * - ``MaximalNodeWidth``
     - ``double``
   * - ``MaximalPipeWidth``
     - ``double``
   * - ``MaximalVbelNselWidth``
     - ``double``
   * - ``MeterPerPixel``
     - ``double``
   * - ``Name``
     - ``string``
   * - ``PickingTolerance``
     - ``double``
   * - ``Pk``
     - ``string``
   * - ``SymbolFont``
     - ``c3sfont``
   * - ``SymbolType``
     - ``ccontsymboltype``
   * - ``Tk``
     - ``string``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``bz.Fk``
     - ``string``

Result Properties
"""""""""""""""""

No result properties found.

CRGL
^^^^
Object Type: ``ControlEngineeringNexus``

Object Category: Signal model connection line


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Fkcont``
     - ``string``
   * - ``Idxke``
     - ``int32``
   * - ``InVariant``
     - ``boolean``
   * - ``LineWidthMM``
     - ``double``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Tk``
     - ``string``

Result Properties
"""""""""""""""""

No result properties found.

DPGR
^^^^
Object Type: ``DPGR_DataPointGroup``

Object Category: Reference data (referenced by other elements)


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Description``
     - ``string``
   * - ``Dtfak``
     - ``int32``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``OpcgroupName``
     - ``string``
   * - ``OpcserverPath``
     - ``string``
   * - ``PermissionFlags``
     - ``int32``
   * - ``Pk``
     - ``string``
   * - ``Tk``
     - ``string``
   * - ``Typ``
     - ``int32``
   * - ``bz.ExternalUse``
     - ``int32``
   * - ``bz.Fk``
     - ``string``
   * - ``bz.LocalUse``
     - ``int32``

Result Properties
"""""""""""""""""

No result properties found.

DPGR_DPKT
^^^^^^^^^
Object Type: ``DPGR_DPKT_DatapointDpgrConnection``

Object Category: Sub-record of another element


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Fkdpgr``
     - ``string``
   * - ``Fkdpkt``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Tk``
     - ``string``

Result Properties
"""""""""""""""""

No result properties found.

DPKT
^^^^
Object Type: ``DPKT_Datapoint``

Object Category: Reference data (referenced by other elements)


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Addend``
     - ``single``
   * - ``Attrtype``
     - ``string``
   * - ``ClientFlags``
     - ``int32``
   * - ``ClientId``
     - ``string``
   * - ``Datalength``
     - ``int32``
   * - ``Datatype``
     - ``string``
   * - ``Description``
     - ``string``
   * - ``Deviation``
     - ``single``
   * - ``Epkz``
     - ``int32``
   * - ``Factor``
     - ``single``
   * - ``Fkobjtype``
     - ``string``
   * - ``Flags``
     - ``int32``
   * - ``InVariant``
     - ``boolean``
   * - ``LowerLimit``
     - ``single``
   * - ``Name``
     - ``string``
   * - ``Name1``
     - ``string``
   * - ``Name2``
     - ``string``
   * - ``Name3``
     - ``string``
   * - ``Objtype``
     - ``string``
   * - ``Ol3command``
     - ``string``
   * - ``OpcitemId``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Title``
     - ``string``
   * - ``Tk``
     - ``string``
   * - ``Unit``
     - ``string``
   * - ``UpperLimit``
     - ``single``
   * - ``bz.Addend``
     - ``single``
   * - ``bz.CheckAbs``
     - ``int32``
   * - ``bz.CheckAll``
     - ``int32``
   * - ``bz.CheckMsg``
     - ``int32``
   * - ``bz.ClientFlags``
     - ``int32``
   * - ``bz.ClientId``
     - ``string``
   * - ``bz.Deviation``
     - ``single``
   * - ``bz.Factor``
     - ``single``
   * - ``bz.Fk``
     - ``string``
   * - ``bz.Fkobjtype``
     - ``string``
   * - ``bz.LimitToler``
     - ``single``
   * - ``bz.LowerLimit``
     - ``single``
   * - ``bz.Name1``
     - ``string``
   * - ``bz.Name2``
     - ``string``
   * - ``bz.Name3``
     - ``string``
   * - ``bz.OpcitemId``
     - ``string``
   * - ``bz.UpperLimit``
     - ``single``

Result Properties
"""""""""""""""""

No result properties found.

DPRG
^^^^
Object Type: ``DifferentialRegulator``

Object Category: Connecting element (two end nodes) - create with :meth:`SIR3S_Model.AddNewConnectingElement <sir3stoolkit.core.wrapper.SIR3S_Model.AddNewConnectingElement>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Angle``
     - ``double``
   * - ``Beschreibung``
     - ``string``
   * - ``Dn``
     - ``single``
   * - ``Fkcont``
     - ``string``
   * - ``Fkkref1``
     - ``string``
   * - ``Fkkref2``
     - ``string``
   * - ``Fkzep1``
     - ``string``
   * - ``GeometriesDiffer``
     - ``boolean``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Iplanung``
     - ``int32``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``PositionOfDescription``
     - ``int32``
   * - ``ShowDescription``
     - ``boolean``
   * - ``SymbolFactor``
     - ``double``
   * - ``Tk``
     - ``string``
   * - ``Ts``
     - ``single``
   * - ``Typ``
     - ``int32``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``bz.Dphsoll``
     - ``single``
   * - ``bz.Fk``
     - ``string``
   * - ``bz.Fkswvt``
     - ``string``
   * - ``bz.Indsoll``
     - ``int32``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``DH``
     - ``Differenzdruckhöhe``
     - ``Differential pressure head``
     - ``[m]`` (model setting)
   * - ``DP``
     - ``Differenzdruck``
     - ``Differential pressure``
     - ``[bar]``
   * - ``DPH``
     - ``Reibungsdruckverlust/-druckverlusthöhe``
     - ``Friction pressure loss/head loss (unsure translation)``
     - ``[bar]`` (model setting)
   * - ``DPHSOLL``
     - ``Sollwert Differenzdruck/-druckhöhe``
     - ``Setpoint differential pressure/pressure head``
     - ``[bar]`` (model setting)
   * - ``DPSOLL``
     - ``Sollwert Differenzdruck``
     - ``Differential pressure setpoint``
     - ``[bar]``
   * - ``DSI``
     - ``dynamische Stützkraft Knoten I``
     - ``Dynamic support force Node I``
     - ``[N|kN|MN]``
   * - ``DSK``
     - ``dynamische Stützkraft Knoten K``
     - ``Dynamic support force Node K``
     - ``[N|kN|MN]``
   * - ``FS``
     - ``dynamische axiale Last``
     - ``Dynamic axial load``
     - ``[N|kN|MN]``
   * - ``HR``
     - ``Reibungsdruckverlusthöhe``
     - ``Friction head loss (unsure translation)``
     - ``[m]`` (model setting)
   * - ``IAKTIV``
     - ``Netztrennstatus``
     - ``Network separation status (unsure translation)``
     - ``[]``
   * - ``KV``
     - ``KV-Wert``
     - ``KV value``
     - ``[m3/h]``
   * - ``M``
     - ``Massenstrom``
     - ``Mass flow``
     - ``[kg/s]``
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``PHI``
     - ``Reglerstellung``
     - ``Controller position``
     - ``[%]``
   * - ``PR``
     - ``Reibungsdruckverlust``
     - ``Friction pressure loss``
     - ``[bar]``
   * - ``QM``
     - ``Durchfluss``
     - ``Flow rate``
     - ``[m3/h|t/h]`` (model setting)
   * - ``RHO``
     - ``Dichte``
     - ``Density``
     - ``[kg/m3]``
   * - ``SWVT``
     - ``Name Sollwerttabelle``
     - ``Name setpoint table``
     - ``[3Sname]``
   * - ``V``
     - ``Strömungsgeschwindigkeit``
     - ``Flow velocity``
     - ``[m/s]``
   * - ``ZETA``
     - ``Verlustbeiwert, berechnet``
     - ``Loss coefficient, calculated``
     - ``[]``

DTRO
^^^^
Object Type: ``PipeTable``

Object Category: Table (rows: ``DTRO_ROWD``) - create with :meth:`SIR3S_Model.InsertElement <sir3stoolkit.core.wrapper.SIR3S_Model.InsertElement>`, add rows with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Beschreibung``
     - ``string``
   * - ``E``
     - ``single``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Tk``
     - ``string``
   * - ``Typ``
     - ``string``
   * - ``Zeitoption``
     - ``int32``

Result Properties
"""""""""""""""""

No result properties found.

DTRO_ROWD
^^^^^^^^^
Object Type: ``PipeTable_Row``

Object Category: Table row of ``DTRO`` - create with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Ausfallzeit``
     - ``single``
   * - ``Da``
     - ``single``
   * - ``Di``
     - ``single``
   * - ``Dn``
     - ``string``
   * - ``Fk``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Kt``
     - ``single``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Pn``
     - ``single``
   * - ``Rehabilitation``
     - ``single``
   * - ``Reparatur``
     - ``single``
   * - ``S``
     - ``single``
   * - ``Tk``
     - ``string``
   * - ``Wsteig``
     - ``single``
   * - ``Wtiefe``
     - ``single``

Result Properties
"""""""""""""""""

No result properties found.

EBES
^^^^
Object Type: ``EBES_FeederGroups``

Object Category: Unknown


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Lfdnr``
     - ``int32``
   * - ``Name``
     - ``string``
   * - ``ObjsString``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Tk``
     - ``string``
   * - ``bz.Aktiv``
     - ``int32``
   * - ``bz.Aktivqs``
     - ``int32``
   * - ``bz.Fk``
     - ``string``
   * - ``bz.Versagensw``
     - ``single``

Result Properties
"""""""""""""""""

No result properties found.

ELEMENTQUERY
^^^^^^^^^^^^
Object Type: ``ElementQuery``

Object Category: Unknown


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Aktiv``
     - ``int32``
   * - ``Elementtype``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Lfdnr``
     - ``int32``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``QueryStringAsString``
     - ``string``

Result Properties
"""""""""""""""""

No result properties found.

ERROR_NO_MAPPING__RART_ControlMode
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Object Type: ``RART_ControlMode``

Object Category: Not insertable (no SIR 3S table behind this object type)


Properties
""""""""""

No properties found.

Result Properties
"""""""""""""""""

No result properties found.

ERROR_NO_MAPPING__SIRGRAF
^^^^^^^^^^^^^^^^^^^^^^^^^
Object Type: ``SIRGRAF``

Object Category: Model-wide settings


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``BlockBkgndColor``
     - ``int32``
   * - ``CacheDirectory``
     - ``string``
   * - ``CacheInUserProfile``
     - ``int32``
   * - ``DrawTileOutlines``
     - ``int32``
   * - ``HighlightElement``
     - ``int32``
   * - ``ImageQuality``
     - ``int32``
   * - ``InVariant``
     - ``boolean``
   * - ``LegFix``
     - ``int32``
   * - ``LegHeight``
     - ``single``
   * - ``LegMaxEntries``
     - ``int32``
   * - ``LegXkor``
     - ``double``
   * - ``LegYkor``
     - ``double``
   * - ``ListConfigString``
     - ``string``
   * - ``MaxLineSize``
     - ``int32``
   * - ``MaxNodeSize``
     - ``int32``
   * - ``MaxVbelSize``
     - ``int32``
   * - ``Name``
     - ``string``
   * - ``Nbnr``
     - ``int32``
   * - ``Nknr``
     - ``int32``
   * - ``OsmPasswd``
     - ``string``
   * - ``OsmTimeout``
     - ``int32``
   * - ``OsmUser``
     - ``string``
   * - ``PickingRadius``
     - ``int32``
   * - ``Pickingmode``
     - ``int32``
   * - ``Pk``
     - ``string``
   * - ``ProxyAuthMethod``
     - ``int32``
   * - ``ProxyPasswd``
     - ``string``
   * - ``ProxyServer``
     - ``string``
   * - ``ProxyUser``
     - ``string``
   * - ``Sccnln``
     - ``int32``
   * - ``Scelt``
     - ``int32``
   * - ``Scknot``
     - ``int32``
   * - ``Scrohr``
     - ``int32``
   * - ``Sfvbels``
     - ``double``
   * - ``Srid``
     - ``int32``
   * - ``Srid2``
     - ``int32``
   * - ``SridString``
     - ``string``
   * - ``StructuredViewsString``
     - ``string``
   * - ``Sylw``
     - ``single``
   * - ``TileDownloadServer``
     - ``string``
   * - ``Tooltip``
     - ``int32``
   * - ``Uimode``
     - ``int32``
   * - ``Upkc``
     - ``int32``
   * - ``UseHttpProxy``
     - ``int32``

Result Properties
"""""""""""""""""

No result properties found.

ERROR_NO_MAPPING__Unknown
^^^^^^^^^^^^^^^^^^^^^^^^^
Object Type: ``Unknown``

Object Category: Not insertable (no SIR 3S table behind this object type)


Properties
""""""""""

No properties found.

Result Properties
"""""""""""""""""

No result properties found.

ETAM
^^^^
Object Type: ``DriveEfficiencyTable``

Object Category: Table (rows: ``ETAM_ROWS``) - create with :meth:`SIR3S_Model.InsertElement <sir3stoolkit.core.wrapper.SIR3S_Model.InsertElement>`, add rows with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Beschreibung``
     - ``string``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Tk``
     - ``string``
   * - ``Zeitoption``
     - ``int32``

Result Properties
"""""""""""""""""

No result properties found.

ETAM_ROWS
^^^^^^^^^
Object Type: ``DriveEfficiencyTable_Row``

Object Category: Table row of ``ETAM`` - create with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Etam``
     - ``single``
   * - ``Fk``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Nzun0``
     - ``single``
   * - ``Pk``
     - ``string``

Result Properties
"""""""""""""""""

No result properties found.

ETAR
^^^^
Object Type: ``EnergyRecoveryTable``

Object Category: Table (rows: ``ETAR_ROWS``) - create with :meth:`SIR3S_Model.InsertElement <sir3stoolkit.core.wrapper.SIR3S_Model.InsertElement>`, add rows with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Beschreibung``
     - ``string``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Tk``
     - ``string``
   * - ``Zeitoption``
     - ``int32``

Result Properties
"""""""""""""""""

No result properties found.

ETAR_ROWS
^^^^^^^^^
Object Type: ``EnergyRecoveryTable_Row``

Object Category: Table row of ``ETAR`` - create with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Etadt``
     - ``single``
   * - ``Fk``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Nzun0``
     - ``single``
   * - ``Pk``
     - ``string``

Result Properties
"""""""""""""""""

No result properties found.

ETAU
^^^^
Object Type: ``EfficiencyConverterTable``

Object Category: Table (rows: ``ETAU_ROWS``) - create with :meth:`SIR3S_Model.InsertElement <sir3stoolkit.core.wrapper.SIR3S_Model.InsertElement>`, add rows with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Beschreibung``
     - ``string``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Tk``
     - ``string``
   * - ``Zeitoption``
     - ``int32``

Result Properties
"""""""""""""""""

No result properties found.

ETAU_ROWS
^^^^^^^^^
Object Type: ``EfficiencyConverterTable_Row``

Object Category: Table row of ``ETAU`` - create with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Etafu``
     - ``single``
   * - ``Fk``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Nzun0``
     - ``single``
   * - ``Pk``
     - ``string``

Result Properties
"""""""""""""""""

No result properties found.

FKNL
^^^^
Object Type: ``FreeDuct``

Object Category: Unknown


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Beschreibung``
     - ``string``
   * - ``BoundingRectangle``
     - ``irectangle``
   * - ``Cdim``
     - ``string``
   * - ``ElementFont``
     - ``c3sfont``
   * - ``Fkcont``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Oalm``
     - ``single``
   * - ``Owarn``
     - ``single``
   * - ``Pk``
     - ``string``
   * - ``Showname``
     - ``int32``
   * - ``Showrect``
     - ``int32``
   * - ``T``
     - ``single``
   * - ``Tk``
     - ``string``
   * - ``Ualm``
     - ``single``
   * - ``Uwarn``
     - ``single``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``bz.Afakt``
     - ``single``
   * - ``bz.Dt``
     - ``single``
   * - ``bz.Dy``
     - ``single``
   * - ``bz.Fk``
     - ``string``
   * - ``bz.Fkwtab``
     - ``string``
   * - ``bz.Ityp``
     - ``int32``
   * - ``bz.Wert``
     - ``single``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``OA``
     - ``Obere Alarmgrenze überschritten``
     - ``Upper alarm limit exceeded``
     - ``[]``
   * - ``OW``
     - ``Obere Warngrenze überschritten``
     - ``Upper warning limit exceeded``
     - ``[]``
   * - ``UA``
     - ``Untere Alarmgrenze unterschritten``
     - ``Lower alarm limit undershot``
     - ``[]``
   * - ``UW``
     - ``Untere Warngrenze unterschritten``
     - ``Lower warning limit undershot``
     - ``[]``
   * - ``WERT``
     - ``Sollwert``
     - ``Set point``
     - ``[unitX]``

FQPS
^^^^
Object Type: ``FluidQualityParamSet``

Object Category: Reference data (referenced by other elements)


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Chlorid``
     - ``single``
   * - ``Eisenfilt``
     - ``single``
   * - ``Eisenges``
     - ``single``
   * - ``Hi``
     - ``single``
   * - ``Hs``
     - ``single``
   * - ``InVariant``
     - ``boolean``
   * - ``Indchlorid``
     - ``int32``
   * - ``Indeisenfilt``
     - ``int32``
   * - ``Indeisenges``
     - ``int32``
   * - ``Indhi``
     - ``int32``
   * - ``Indhs``
     - ``int32``
   * - ``Indleitfaeh``
     - ``int32``
   * - ``Indmn``
     - ``int32``
   * - ``Indphwert``
     - ``int32``
   * - ``Indrhon``
     - ``int32``
   * - ``Indsulfat``
     - ``int32``
   * - ``Indtemp``
     - ``int32``
   * - ``Leitfaeh``
     - ``single``
   * - ``Lfdnr``
     - ``int32``
   * - ``Mn``
     - ``int32``
   * - ``Name``
     - ``string``
   * - ``Phwert``
     - ``single``
   * - ``Pk``
     - ``string``
   * - ``Rhon``
     - ``single``
   * - ``Sulfat``
     - ``single``
   * - ``Temp``
     - ``single``
   * - ``Tk``
     - ``string``
   * - ``Walter``
     - ``single``
   * - ``bz.Fk``
     - ``string``
   * - ``bz.Fkswvtchlorid``
     - ``string``
   * - ``bz.Fkswvteisenfilt``
     - ``string``
   * - ``bz.Fkswvteisenges``
     - ``string``
   * - ``bz.Fkswvthi``
     - ``string``
   * - ``bz.Fkswvths``
     - ``string``
   * - ``bz.Fkswvtleitfaeh``
     - ``string``
   * - ``bz.Fkswvtmn``
     - ``string``
   * - ``bz.Fkswvtphwert``
     - ``string``
   * - ``bz.Fkswvtrhon``
     - ``string``
   * - ``bz.Fkswvtsulfat``
     - ``string``
   * - ``bz.Fkswvttemp``
     - ``string``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``SWVTCHLORID``
     - ``Name Sollwerttabelle Chlorid``
     - ``Name Setpoint table chloride``
     - ``[3Sname]``
   * - ``SWVTEISENFILT``
     - ``Name Sollw.-Tabelle Eisengehalt Filtrat``
     - ``Name Target value table Iron content in filtrate``
     - ``[3Sname]``
   * - ``SWVTEISENGES``
     - ``Name Sollwerttabelle Eisengehalt gesamt``
     - ``Name Target value table Total iron content``
     - ``[3Sname]``
   * - ``SWVTHI``
     - ``Name Sollwerttabelle Heizwert``
     - ``Name Setpoint table Calorific value``
     - ``[3Sname]``
   * - ``SWVTHS``
     - ``Name Sollwerttabelle Brennwert``
     - ``Name Setpoint table Calorific value``
     - ``[3Sname]``
   * - ``SWVTLEITFAEH``
     - ``Name Sollwerttabelle Leitfähigkeit``
     - ``Name Setpoint table conductivity``
     - ``[3Sname]``
   * - ``SWVTMN``
     - ``Name Sollwerttabelle Methanzahl``
     - ``Name Setpoint table Methane number``
     - ``[3Sname]``
   * - ``SWVTPHWERT``
     - ``Name Sollwerttabelle PH-Wert``
     - ``Name Setpoint table PH value``
     - ``[3Sname]``
   * - ``SWVTRHON``
     - ``Name Sollwerttabelle Normdichte``
     - ``Name Setpoint table standard density``
     - ``[3Sname]``
   * - ``SWVTSULFAT``
     - ``Name Sollwerttabelle Sulfat``
     - ``Name Setpoint table sulphate``
     - ``[3Sname]``
   * - ``SWVTTEMP``
     - ``Name Sollwerttabelle Temperatur``
     - ``Name Setpoint table temperature``
     - ``[3Sname]``

FQPS_BZ
^^^^^^^
Object Type: ``FluidQualityParamSet_OS``

Object Category: Sub-record of another element


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Fk``
     - ``string``
   * - ``Fkswvtchlorid``
     - ``string``
   * - ``Fkswvteisenfilt``
     - ``string``
   * - ``Fkswvteisenges``
     - ``string``
   * - ``Fkswvthi``
     - ``string``
   * - ``Fkswvths``
     - ``string``
   * - ``Fkswvtleitfaeh``
     - ``string``
   * - ``Fkswvtmn``
     - ``string``
   * - ``Fkswvtphwert``
     - ``string``
   * - ``Fkswvtrhon``
     - ``string``
   * - ``Fkswvtsulfat``
     - ``string``
   * - ``Fkswvttemp``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``

Result Properties
"""""""""""""""""

No result properties found.

FSTF
^^^^
Object Type: ``FluidThermalPropertyGroup``

Object Category: Reference data (referenced by other elements)


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Cp``
     - ``single``
   * - ``Dracoeffa``
     - ``single``
   * - ``Dracoeffb``
     - ``single``
   * - ``Dracoeffc``
     - ``single``
   * - ``Dynvisko``
     - ``single``
   * - ``Eps``
     - ``single``
   * - ``Fkgmix``
     - ``string``
   * - ``Fkstof``
     - ``string``
   * - ``Gkomp1``
     - ``single``
   * - ``Gkomp2``
     - ``single``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Indstf``
     - ``int32``
   * - ``Isotherm``
     - ``single``
   * - ``K``
     - ``single``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Pref``
     - ``single``
   * - ``Rhonorm``
     - ``single``
   * - ``Tabdnam``
     - ``string``
   * - ``Tk``
     - ``string``
   * - ``Tref``
     - ``single``

Result Properties
"""""""""""""""""

No result properties found.

FWBZ
^^^^
Object Type: ``FWBZ_DistrictHeatingReferenceValues``

Object Category: Unknown


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Ahausg``
     - ``single``
   * - ``Arohr``
     - ``single``
   * - ``Flfwvb``
     - ``single``
   * - ``Hgebzg``
     - ``single``
   * - ``Ikotyp``
     - ``int32``
   * - ``InVariant``
     - ``boolean``
   * - ``Lambdabzg``
     - ``single``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Rhobzg``
     - ``single``
   * - ``Vhausg``
     - ``single``
   * - ``Zerohr``
     - ``single``

Result Properties
"""""""""""""""""

No result properties found.

FWEA
^^^^
Object Type: ``HeatFeederConsumerStation``

Object Category: Connecting element (two end nodes) - create with :meth:`SIR3S_Model.AddNewConnectingElement <sir3stoolkit.core.wrapper.SIR3S_Model.AddNewConnectingElement>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Abrutto``
     - ``single``
   * - ``Angle``
     - ``double``
   * - ``Beschreibung``
     - ``string``
   * - ``Deta0bLost``
     - ``single``
   * - ``Dhbasis``
     - ``single``
   * - ``Di``
     - ``single``
   * - ``Dn``
     - ``single``
   * - ``Dpes0``
     - ``single``
   * - ``Dpvb0min``
     - ``single``
   * - ``Dtsett``
     - ``single``
   * - ``Dtwt``
     - ``single``
   * - ``Fkcont``
     - ``string``
   * - ``Fkfwes``
     - ``string``
   * - ``Fkfwvb``
     - ``string``
   * - ``Fkklap``
     - ``string``
   * - ``Fkpreg``
     - ``string``
   * - ``Fkpump``
     - ``string``
   * - ``Fksoko``
     - ``string``
   * - ``Fktrft``
     - ``string``
   * - ``Fkzep1Pr``
     - ``string``
   * - ``GeometriesDiffer``
     - ``boolean``
   * - ``Gtmaxtset``
     - ``single``
   * - ``HBUkDif``
     - ``single``
   * - ``HDif``
     - ``single``
   * - ``HMantel``
     - ``single``
   * - ``HWsMax``
     - ``single``
   * - ``HWsOkDif``
     - ``single``
   * - ``He``
     - ``single``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Indrohr``
     - ``int32``
   * - ``Indrumg``
     - ``int32``
   * - ``Indtr``
     - ``int32``
   * - ``Indtrack``
     - ``int32``
   * - ``Indtset``
     - ``int32``
   * - ``Indusing``
     - ``int32``
   * - ``Indwt``
     - ``int32``
   * - ``Iplanung``
     - ``int32``
   * - ``Kr``
     - ``single``
   * - ``KrKt``
     - ``single``
   * - ``L``
     - ``single``
   * - ``Lambdad``
     - ``single``
   * - ``Lambdae``
     - ``single``
   * - ``Medium``
     - ``int32``
   * - ``Name``
     - ``string``
   * - ``NodeNameI``
     - ``string``
   * - ``NodeNameK``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``PositionOfDescription``
     - ``int32``
   * - ``PrDn``
     - ``single``
   * - ``PuHref``
     - ``single``
   * - ``PuNref``
     - ``single``
   * - ``PuPref``
     - ``single``
   * - ``PuQmref``
     - ``single``
   * - ``Qfs``
     - ``single``
   * - ``RDif``
     - ``single``
   * - ``RInnen``
     - ``single``
   * - ``Rd``
     - ``single``
   * - ``ShowDescription``
     - ``boolean``
   * - ``StorageType``
     - ``int32``
   * - ``SymbolFactor``
     - ``double``
   * - ``Tdr``
     - ``single``
   * - ``Tgrenz``
     - ``single``
   * - ``Tk``
     - ``string``
   * - ``Tob``
     - ``single``
   * - ``TrefMin``
     - ``single``
   * - ``Trl0``
     - ``single``
   * - ``Trs0``
     - ``single``
   * - ``Tru``
     - ``single``
   * - ``Tsp0``
     - ``single``
   * - ``TtolEs``
     - ``single``
   * - ``TtolVb``
     - ``single``
   * - ``Tu``
     - ``single``
   * - ``Tvl0``
     - ``single``
   * - ``UBoden``
     - ``single``
   * - ``UMantel``
     - ``single``
   * - ``Volsp``
     - ``single``
   * - ``Vrv``
     - ``single``
   * - ``W0Es``
     - ``single``
   * - ``W0Sp``
     - ``single``
   * - ``W0Vb``
     - ``single``
   * - ``Wcorr``
     - ``single``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``bz.Azimut``
     - ``single``
   * - ``bz.Einaus``
     - ``int32``
   * - ``bz.Fk``
     - ``string``
   * - ``bz.Fklfkt``
     - ``string``
   * - ``bz.FkqvarSp``
     - ``string``
   * - ``bz.FktevtEs``
     - ``string``
   * - ``bz.FktevtRs``
     - ``string``
   * - ``bz.FkwevtEs``
     - ``string``
   * - ``bz.FkwevtSp``
     - ``string``
   * - ``bz.FkwevtVb``
     - ``string``
   * - ``bz.Fkwttr``
     - ``string``
   * - ``bz.HWsStart``
     - ``single``
   * - ``bz.Indlast``
     - ``int32``
   * - ``bz.IndsSp``
     - ``int32``
   * - ``bz.Indstagn``
     - ``int32``
   * - ``bz.Ithtyp``
     - ``int32``
   * - ``bz.ModeSp``
     - ``int32``
   * - ``bz.Neigung``
     - ``single``
   * - ``bz.Ppumax``
     - ``single``
   * - ``bz.Pvlmax``
     - ``single``
   * - ``bz.Qsprel0``
     - ``single``
   * - ``bz.TobStart``
     - ``single``
   * - ``bz.TrsMax``
     - ``single``
   * - ``bz.TspMin``
     - ``single``
   * - ``bz.TtolEval``
     - ``single``
   * - ``bz.TuStart``
     - ``single``
   * - ``bz.TzuMax``
     - ``single``
   * - ``bz.TzuMin``
     - ``single``
   * - ``bz.W0SpMin``
     - ``single``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``DH_KALT``
     - 
     - 
     - 
   * - ``DH_MIX``
     - 
     - 
     - 
   * - ``DH_WARM``
     - 
     - 
     - 
   * - ``DPH_ES``
     - ``Differenzdruck Einspeiser``
     - ``Differential pressure feeder``
     - ``[bar]`` (model setting)
   * - ``DPH_VB``
     - ``Differenzdruck Abnehmer``
     - ``Differential pressure consumer (unsure translation)``
     - ``[bar]`` (model setting)
   * - ``DTLEER``
     - 
     - 
     - 
   * - ``ETA_PU``
     - ``Wirkungsgrad Einspeisepumpe``
     - ``Feed pump efficiency``
     - ``[]``
   * - ``GGLOB``
     - ``Globalstrahlung``
     - ``Global radiation``
     - ``[W/m²]``
   * - ``GKOLL``
     - ``Strahlung auf Kollektorebene``
     - ``Radiation on the collector plane (unsure translation)``
     - ``[W/m²]``
   * - ``H_MIX``
     - 
     - 
     - 
   * - ``H_PU``
     - ``Förderhöhe Einspeisepumpe``
     - ``Delivery head feed pump``
     - ``[m]``
   * - ``H_WS``
     - ``FreeTTES: Wasserstand``
     - ``FreeTTES: water level (unsure translation)``
     - ``[m]``
   * - ``IAKTIV``
     - ``Netztrennstatus``
     - ``Network separation status (unsure translation)``
     - ``[]``
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``MMAXBL``
     - 
     - 
     - 
   * - ``MMAXEL``
     - 
     - 
     - 
   * - ``MMIN``
     - 
     - 
     - 
   * - ``N_PU``
     - ``Drehzahl Einspeisepumpe``
     - ``Feed pump speed``
     - ``[1/min]``
   * - ``P_PU``
     - ``Hydraulische Leistung Einspeisepumpe``
     - ``Hydraulic power feed pump``
     - ``[kW]``
   * - ``QM``
     - ``Durchfluss zum Netz``
     - ``Flow to the network (unsure translation)``
     - ``[m3/h|t/h]`` (model setting)
   * - ``QM_ES``
     - ``Durchfluss Einspeiser/Pumpe``
     - ``Flow rate feeder/pump``
     - ``[m3/h|t/h]`` (model setting)
   * - ``QM_PR``
     - ``Durchfluss Überströmer``
     - ``Flow overflow``
     - ``[m3/h|t/h]`` (model setting)
   * - ``QM_VB``
     - ``Durchfluss Abnehmer``
     - ``Flow rate consumer``
     - ``[m3/h|t/h]`` (model setting)
   * - ``QSP``
     - ``Wärmeinhalt``
     - ``Heat content``
     - ``[kWh]``
   * - ``QSPREL``
     - ``Relativer Wärmeinhalt``
     - ``Relative heat content``
     - ``[%]``
   * - ``QV_BODEN``
     - 
     - 
     - 
   * - ``QV_DR``
     - ``FreeTTES: Wärmegewinn Dampfraum``
     - ``FreeTTES: heat gain steam space (unsure translation)``
     - ``[kW]``
   * - ``QV_MANTEL``
     - 
     - 
     - 
   * - ``QV_TOTAL``
     - 
     - 
     - 
   * - ``Q_PU``
     - ``Volumenstrom Einspeisepumpe``
     - ``Volume flow feed pump``
     - ``[m³/h]``
   * - ``TDIFFO``
     - 
     - 
     - 
   * - ``TDIFFU``
     - 
     - 
     - 
   * - ``TRL``
     - ``Rücklauftemperatur``
     - ``Return temperature``
     - ``[°C]``
   * - ``TRS``
     - ``Rückspeisetemperatur``
     - ``Return temperature``
     - ``[°C]``
   * - ``TSP``
     - ``Speisetemperatur``
     - ``Feed temperature (unsure translation)``
     - ``[°C]``
   * - ``TVEC``
     - ``FreeTTES Speichergitter: Temp.-Profil``
     - ``FreeTTES storage grid: temperature profile (unsure translation)``
     - ``[°C]``
   * - ``TVL``
     - ``Vorlauftemperatur``
     - ``Flow temperature``
     - ``[°C]``
   * - ``T_KALT``
     - 
     - 
     - 
   * - ``T_MIX``
     - 
     - 
     - 
   * - ``T_WARM``
     - 
     - 
     - 
   * - ``W``
     - ``Wärmeleistung zum Netz``
     - ``Heat output to the network (unsure translation)``
     - ``[kW]``
   * - ``WKOLL``
     - ``Strahlungsleistung auf Kollektorfläche``
     - ``Radiant power on collector surface``
     - ``[kW]``
   * - ``W_ES``
     - ``Wärmeleistung Einspeiser``
     - ``Heat output feeder``
     - ``[kW]``
   * - ``W_FS``
     - ``Wärmeleistung Frostschutz``
     - ``Heat output frost protection``
     - ``[kW]``
   * - ``W_PR``
     - ``Überschüssige Wärmeleistung``
     - ``Excess heat output``
     - ``[kW]``
   * - ``W_RO``
     - ``Wärmeverlustleistung Rohrleitungen``
     - ``Heat dissipation of pipelines``
     - ``[kW]``
   * - ``W_VB``
     - ``Wärmeleistung Abnehmer``
     - ``Heat output consumer``
     - ``[kW]``

FWES
^^^^
Object Type: ``DistrictHeatingFeeder``

Object Category: Connecting element (two end nodes) - create with :meth:`SIR3S_Model.AddNewConnectingElement <sir3stoolkit.core.wrapper.SIR3S_Model.AddNewConnectingElement>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Angle``
     - ``double``
   * - ``Beschreibung``
     - ``string``
   * - ``Dn``
     - ``single``
   * - ``Fkcont``
     - ``string``
   * - ``GeometriesDiffer``
     - ``boolean``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Iplanung``
     - ``int32``
   * - ``Irueck``
     - ``int32``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``PositionOfDescription``
     - ``int32``
   * - ``ShowDescription``
     - ``boolean``
   * - ``SymbolFactor``
     - ``double``
   * - ``Taus``
     - ``single``
   * - ``Tk``
     - ``string``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``Zeta``
     - ``single``
   * - ``bz.Fk``
     - ``string``
   * - ``bz.Fktevt``
     - ``string``
   * - ``bz.Fkwevt``
     - ``string``
   * - ``bz.Ihytyp``
     - ``int32``
   * - ``bz.IhytypKlartext``
     - ``string``
   * - ``bz.Ithtyp``
     - ``int32``
   * - ``bz.IthtypKlartext``
     - ``string``
   * - ``bz.Tkon``
     - ``single``
   * - ``bz.Wkon``
     - ``single``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``DH``
     - ``Differenzdruckhöhe``
     - ``Differential pressure head``
     - ``[m]`` (model setting)
   * - ``DP``
     - ``Differenzdruck``
     - ``Differential pressure``
     - ``[bar]``
   * - ``DPH``
     - ``Reibungsdruckverlust/-druckverlusthöhe``
     - ``Friction pressure loss/head loss (unsure translation)``
     - ``[bar]`` (model setting)
   * - ``IAKTIV``
     - ``Netztrennstatus``
     - ``Network separation status (unsure translation)``
     - ``[]``
   * - ``IHYTYP``
     - ``Hydraulische Fahrweise``
     - ``Hydraulic operating mode (unsure translation)``
     - ``[]``
   * - ``ITHTYP``
     - ``Thermische Fahrweise``
     - ``Thermal operating mode (unsure translation)``
     - ``[]``
   * - ``M``
     - ``Massenstrom``
     - ``Mass flow``
     - ``[kg/s]``
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``QM``
     - ``Durchfluss``
     - ``Flow rate``
     - ``[m3/h|t/h]`` (model setting)
   * - ``RHOI``
     - ``Zulaufdichte``
     - ``Feed density``
     - ``[kg/m3]``
   * - ``RHOK``
     - ``Speisedichte``
     - ``Feed density``
     - ``[kg/m3]``
   * - ``TEVT``
     - ``Name Zeittabelle Speisetemperatur``
     - ``Name time table feed temperature (unsure translation)``
     - ``[3Sname]``
   * - ``TI``
     - ``Zulauftemperatur``
     - ``Inlet temperature``
     - ``[°C]``
   * - ``TK``
     - ``Speisetemperatur``
     - ``Feed temperature (unsure translation)``
     - ``[°C]``
   * - ``TKON``
     - ``Konstante Speisetemperatur``
     - ``Constant feed temperature``
     - ``[°C]``
   * - ``V``
     - ``Strömungsgeschwindigkeit``
     - ``Flow velocity``
     - ``[m/s]``
   * - ``W``
     - ``Wärmeleistung``
     - ``Heat output``
     - ``[kW]``
   * - ``W0``
     - ``Wärmeleistung konstant``
     - ``Heat output constant``
     - ``[kW]``
   * - ``WEVT``
     - ``Name Zeittabelle Wärmeleistung``
     - ``Name Time table Heat output``
     - ``[3Sname]``
   * - ``WSOLL``
     - ``Sollwert Wärmeleistung``
     - ``Setpoint heat output``
     - ``[kW]``

FWVB
^^^^
Object Type: ``DistrictHeatingConsumer``

Object Category: Connecting element (two end nodes) - create with :meth:`SIR3S_Model.AddNewConnectingElement <sir3stoolkit.core.wrapper.SIR3S_Model.AddNewConnectingElement>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``A``
     - ``single``
   * - ``Angle``
     - ``double``
   * - ``B``
     - ``single``
   * - ``Beschreibung``
     - ``string``
   * - ``C``
     - ``single``
   * - ``CPM``
     - ``double``
   * - ``Dphaus``
     - ``single``
   * - ``Dprlmin``
     - ``single``
   * - ``Dpvlmin``
     - ``single``
   * - ``Dtmin``
     - ``single``
   * - ``Fkcont``
     - ``string``
   * - ``Fktrft``
     - ``string``
   * - ``Fkzep1rl``
     - ``string``
   * - ``Fkzep1vl``
     - ``string``
   * - ``GeometriesDiffer``
     - ``boolean``
   * - ``Idreferenz``
     - ``string``
   * - ``Imbg``
     - ``int32``
   * - ``InVariant``
     - ``boolean``
   * - ``Ind0``
     - ``int32``
   * - ``Indtr``
     - ``int32``
   * - ``IndtrKlartext``
     - ``string``
   * - ``Iplanung``
     - ``int32``
   * - ``Irfv``
     - ``int32``
   * - ``Lfk``
     - ``single``
   * - ``M0Estimated``
     - ``single``
   * - ``Name``
     - ``string``
   * - ``NumberOfVERB``
     - ``int32``
   * - ``P1soll``
     - ``single``
   * - ``Pk``
     - ``string``
   * - ``PositionOfDescription``
     - ``int32``
   * - ``Qm0``
     - ``single``
   * - ``Rho0``
     - ``single``
   * - ``ShowDescription``
     - ``boolean``
   * - ``SymbolFactor``
     - ``double``
   * - ``Tk``
     - ``string``
   * - ``Trs0``
     - ``single``
   * - ``Trsk``
     - ``single``
   * - ``Tsrl``
     - ``single``
   * - ``Tsvl``
     - ``single``
   * - ``Tvl0``
     - ``single``
   * - ``V0``
     - ``single``
   * - ``Vtyp``
     - ``int32``
   * - ``W0``
     - ``single``
   * - ``W0Estimated``
     - ``single``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``Zevk``
     - ``single``
   * - ``bz.Fk``
     - ``string``
   * - ``bz.Fklfkt``
     - ``string``
   * - ``bz.Fklfkt2``
     - ``string``
   * - ``bz.Fkqvar``
     - ``string``
   * - ``bz.Fktevt``
     - ``string``
   * - ``bz.Indlast``
     - ``int32``
   * - ``bz.IndlastKlartext``
     - ``string``
   * - ``bz.Indlfkt2``
     - ``int32``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``DH``
     - ``Differenzdruckhöhe``
     - ``Differential pressure head``
     - ``[m]`` (model setting)
   * - ``DP``
     - ``Differenzdruck``
     - ``Differential pressure``
     - ``[bar]``
   * - ``DPH``
     - ``Reibungsdruckverlust/-druckverlusthöhe``
     - ``Friction pressure loss/head loss (unsure translation)``
     - ``[bar]`` (model setting)
   * - ``IAKTIV``
     - ``Netztrennstatus``
     - ``Network separation status (unsure translation)``
     - ``[]``
   * - ``INDUV``
     - ``Indikator Unterversorgung``
     - ``Indicator undersupply``
     - ``[]``
   * - ``LFH``
     - ``Hydraulischer Lastfaktor``
     - ``Hydraulic load factor``
     - ``[]``
   * - ``LFKT``
     - ``Name Lastgangtabelle``
     - ``Name load profile table``
     - ``[3Sname]``
   * - ``LFT``
     - ``Thermischer Lastfaktor``
     - ``Thermal load factor``
     - ``[]``
   * - ``M``
     - ``Massenstrom``
     - ``Mass flow``
     - ``[kg/s]``
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``MHYUV``
     - ``Mengendefizit aus hydr. Unterversorgung``
     - ``Quantity deficit from hydr. Undersupply``
     - ``[m3/h|t/h]`` (model setting)
   * - ``MSOLL``
     - ``Sollmassenstrom``
     - ``Target mass flow``
     - ``[kg/s]``
   * - ``MTHUV``
     - ``Mengendefizit aus therm. Unterversorgung``
     - ``Quantity deficit due to thermal undersupply``
     - ``[m3/h|t/h]`` (model setting)
   * - ``P1``
     - ``Druck hinter VL Armatur``
     - ``Pressure behind supply valve (unsure translation)``
     - ``[bar]``
   * - ``P2``
     - ``Druck vor RL Armatur``
     - ``Pressure before return valve (unsure translation)``
     - ``[bar]``
   * - ``P3``
     - ``Druck am kompressiblen Volumen``
     - ``Pressure at compressible volume``
     - ``[bar]``
   * - ``PH1``
     - ``Druck hinter VL Armatur``
     - ``Pressure behind supply valve (unsure translation)``
     - ``[bar]`` (model setting)
   * - ``PH2``
     - ``Druck vor RL Armatur``
     - ``Pressure before return valve (unsure translation)``
     - ``[bar]`` (model setting)
   * - ``PH3``
     - ``Druck am kompressiblen Volumen``
     - ``Pressure at compressible volume``
     - ``[bar]`` (model setting)
   * - ``PHIRL``
     - ``Stellung RL Armatur``
     - ``Position return valve (unsure translation)``
     - ``[%]``
   * - ``PHIVL``
     - ``Stellung VL Armatur``
     - ``Position supply valve (unsure translation)``
     - ``[%]``
   * - ``QM``
     - ``Durchfluss``
     - ``Flow rate``
     - ``[m3/h|t/h]`` (model setting)
   * - ``QM13``
     - ``Abzw. Durchfl. in Richtung kompress. Vol``
     - ``Branching flow in the direction of compressible volume``
     - ``[m3/h|t/h]`` (model setting)
   * - ``QM31``
     - ``Zulaufdurchfluss kompressibles Volumen``
     - ``Inlet flow compressible volume``
     - ``[m3/h|t/h]`` (model setting)
   * - ``QMI``
     - ``Durchfluss Vorlauf``
     - ``Flow rate supply (unsure translation)``
     - ``[m3/h|t/h]`` (model setting)
   * - ``QMK``
     - ``Durchfluss Rücklauf``
     - ``Flow rate return``
     - ``[m3/h|t/h]`` (model setting)
   * - ``QVAR``
     - ``Name Zeittabelle Durchfluss``
     - ``Name Time table Flow rate``
     - ``[3Sname]``
   * - ``RHOI``
     - ``Dichte Vorlauf``
     - ``Density supply (unsure translation)``
     - ``[kg/m3]``
   * - ``RHOK``
     - ``Dichte Rücklauf``
     - ``Density return``
     - ``[kg/m3]``
   * - ``TI``
     - ``Vorlauftemperatur``
     - ``Flow temperature``
     - ``[°C]``
   * - ``TK``
     - ``Rückspeisetemperatur``
     - ``Return temperature``
     - ``[°C]``
   * - ``TVMIN``
     - ``Minimale Vorlauftemperatur``
     - ``Minimum flow temperature``
     - ``[]``
   * - ``W``
     - ``Wärmeleistung``
     - ``Heat output``
     - ``[kW]``
   * - ``WHYUV``
     - ``Wärmedefizit aus hydr. Unterversorgung``
     - ``Heat deficit from hydr. Undersupply``
     - ``[kW]``
   * - ``WSOLL``
     - ``Sollwert Wärmeleistung``
     - ``Setpoint heat output``
     - ``[kW]``
   * - ``WTHUV``
     - ``Wärmedefizit aus therm. Unterversorgung``
     - ``Heat deficit from thermal undersupply``
     - ``[kW]``

FWWU
^^^^
Object Type: ``HeatExchanger``

Object Category: Connecting element with four end nodes - create with :meth:`SIR3S_Model.InsertElement <sir3stoolkit.core.wrapper.SIR3S_Model.InsertElement>`, read its end nodes with :meth:`SIR3S_Model.GetEndNodes <sir3stoolkit.core.wrapper.SIR3S_Model.GetEndNodes>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``A``
     - ``single``
   * - ``Alpha1``
     - ``single``
   * - ``Alpha2``
     - ``single``
   * - ``Angle``
     - ``double``
   * - ``Beschreibung``
     - ``string``
   * - ``Dn``
     - ``single``
   * - ``Dp10min``
     - ``single``
   * - ``Dp20``
     - ``single``
   * - ``Expert``
     - ``int32``
   * - ``Fkcont``
     - ``string``
   * - ``Fkfwes``
     - ``string``
   * - ``Fkfwvb``
     - ``string``
   * - ``Fkzep1rl``
     - ``single``
   * - ``GeometriesDiffer``
     - ``boolean``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Inddprl``
     - ``int32``
   * - ``Indwue``
     - ``int32``
   * - ``Iplanung``
     - ``int32``
   * - ``K``
     - ``single``
   * - ``Kstrant``
     - ``single``
   * - ``L1``
     - ``single``
   * - ``L2``
     - ``single``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``PositionOfDescription``
     - ``int32``
   * - ``Re0``
     - ``single``
   * - ``ShowDescription``
     - ``boolean``
   * - ``SymbolFactor``
     - ``double``
   * - ``T1aus0``
     - ``single``
   * - ``T1ein0``
     - ``single``
   * - ``T2aus0``
     - ``single``
   * - ``T2ein0``
     - ``single``
   * - ``Tk``
     - ``string``
   * - ``Tsrl``
     - ``single``
   * - ``W0``
     - ``single``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``bz.Einaus``
     - ``int32``
   * - ``bz.Fk``
     - ``string``
   * - ``bz.Fktevt``
     - ``string``
   * - ``bz.Ithtyp``
     - ``int32``
   * - ``bz.T2aus``
     - ``single``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``AKTIV``
     - ``Aktivitätszustand``
     - ``Activity state``
     - ``[]``
   * - ``C1``
     - ``Verhältnis Wärmekapazitätsströme W1/W2``
     - ``Ratio heat capacity flows W1/W2``
     - ``[]``
   * - ``C2``
     - ``Verhältnis Wärmekapazitätsströme W2/W1``
     - ``Ratio heat capacity flows W2/W1``
     - ``[]``
   * - ``EPS1``
     - ``Temperaturänderung primär``
     - ``Temperature change primary``
     - ``[]``
   * - ``EPS2``
     - ``Temperaturänderung sekundär``
     - ``Temperature change secondary``
     - ``[]``
   * - ``IAKTIV``
     - ``Netztrennstatus``
     - ``Network separation status (unsure translation)``
     - ``[]``
   * - ``INDUV``
     - ``Indikator Unterversorgung``
     - ``Indicator undersupply``
     - ``[]``
   * - ``KA``
     - ``Übertragungsfähigkeit``
     - ``Transfer capability``
     - ``[kW/K]``
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``NTU1``
     - ``Übertragungsfähigkeit (NTU) primär``
     - ``Transfer capability (NTU) primary``
     - ``[]``
   * - ``NTU2``
     - ``Übertragungsfähigkeit (NTU) sekundär``
     - ``Transfer capability (NTU) secondary``
     - ``[]``
   * - ``NU1``
     - ``Nußelt-Zahl primär``
     - ``Nusselt number primary``
     - ``[]``
   * - ``NU2``
     - ``Nußelt-Zahl sekundär``
     - ``Nusselt number secondary``
     - ``[]``
   * - ``PR1``
     - ``Prandtl-Zahl primär``
     - ``Prandtl number primary``
     - ``[]``
   * - ``PR2``
     - ``Prandtl-Zahl sekundär``
     - ``Prandtl number secondary``
     - ``[]``
   * - ``Q``
     - ``Übertragungsleistung``
     - ``Transmission power``
     - ``[kW]``
   * - ``RE1``
     - ``Reynolds-Zahl primär``
     - ``Reynolds number primary``
     - ``[]``
   * - ``RE2``
     - ``Reynolds-Zahl sekundär``
     - ``Reynolds number secondary``
     - ``[]``
   * - ``T1AUS``
     - ``Austrittstemperatur primär``
     - ``Primary outlet temperature``
     - ``[°C]``
   * - ``T1EIN``
     - ``Eintrittstemperatur primär``
     - ``Primary inlet temperature``
     - ``[°C]``
   * - ``T2AUS``
     - ``Austrittstemperatur sekundär``
     - ``Outlet temperature secondary``
     - ``[°C]``
   * - ``T2EIN``
     - ``Eintrittstemperatur sekundär``
     - ``Inlet temperature secondary``
     - ``[°C]``
   * - ``THETA``
     - ``Dimensionslose mittlere Temperaturdiff.``
     - ``Dimensionless mean temperature diff.``
     - ``[]``
   * - ``TMLOG``
     - ``Mittlere Temperaturdifferenz``
     - ``Mean temperature difference``
     - ``[K]``
   * - ``W1``
     - ``Wärmekapazitätsstrom primär``
     - ``Heat capacity flow primary``
     - ``[kJ/(s K)]``
   * - ``W2``
     - ``Wärmekapazitätsstrom sekundär``
     - ``Heat capacity flow secondary``
     - ``[kJ/(s K)]``

GKMP
^^^^
Object Type: ``GasComponent``

Object Category: Reference data (referenced by other elements)


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``BwrA``
     - ``single``
   * - ``BwrA0``
     - ``single``
   * - ``BwrAlpha``
     - ``single``
   * - ``BwrB``
     - ``single``
   * - ``BwrB0``
     - ``single``
   * - ``BwrC``
     - ``single``
   * - ``BwrC0``
     - ``single``
   * - ``BwrGamma``
     - ``single``
   * - ``CpicoefA``
     - ``single``
   * - ``CpicoefB``
     - ``single``
   * - ``CpicoefC``
     - ``single``
   * - ``CpicoefD``
     - ``single``
   * - ``CpicoefE``
     - ``single``
   * - ``Formula``
     - ``string``
   * - ``Hi``
     - ``single``
   * - ``Hs``
     - ``single``
   * - ``InVariant``
     - ``boolean``
   * - ``Lfdnr``
     - ``int32``
   * - ``Molarmass``
     - ``single``
   * - ``Name``
     - ``string``
   * - ``Pc``
     - ``single``
   * - ``Pk``
     - ``string``
   * - ``Tb``
     - ``single``
   * - ``Tc``
     - ``single``
   * - ``Tk``
     - ``string``
   * - ``Zisocoef``
     - ``single``

Result Properties
"""""""""""""""""

No result properties found.

GMIX
^^^^
Object Type: ``GasMixture``

Object Category: Reference data (referenced by other elements)


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Beschreibung``
     - ``string``
   * - ``Fkgkmp1``
     - ``string``
   * - ``Fkgkmp10``
     - ``string``
   * - ``Fkgkmp11``
     - ``string``
   * - ``Fkgkmp12``
     - ``string``
   * - ``Fkgkmp13``
     - ``string``
   * - ``Fkgkmp14``
     - ``string``
   * - ``Fkgkmp15``
     - ``string``
   * - ``Fkgkmp16``
     - ``string``
   * - ``Fkgkmp17``
     - ``string``
   * - ``Fkgkmp18``
     - ``string``
   * - ``Fkgkmp19``
     - ``string``
   * - ``Fkgkmp2``
     - ``string``
   * - ``Fkgkmp20``
     - ``string``
   * - ``Fkgkmp21``
     - ``string``
   * - ``Fkgkmp22``
     - ``string``
   * - ``Fkgkmp3``
     - ``string``
   * - ``Fkgkmp4``
     - ``string``
   * - ``Fkgkmp5``
     - ``string``
   * - ``Fkgkmp6``
     - ``string``
   * - ``Fkgkmp7``
     - ``string``
   * - ``Fkgkmp8``
     - ``string``
   * - ``Fkgkmp9``
     - ``string``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Lfdnr``
     - ``int32``
   * - ``Molfrac1``
     - ``single``
   * - ``Molfrac10``
     - ``single``
   * - ``Molfrac11``
     - ``single``
   * - ``Molfrac12``
     - ``single``
   * - ``Molfrac13``
     - ``single``
   * - ``Molfrac14``
     - ``single``
   * - ``Molfrac15``
     - ``single``
   * - ``Molfrac16``
     - ``single``
   * - ``Molfrac17``
     - ``single``
   * - ``Molfrac18``
     - ``single``
   * - ``Molfrac19``
     - ``single``
   * - ``Molfrac2``
     - ``single``
   * - ``Molfrac20``
     - ``single``
   * - ``Molfrac21``
     - ``single``
   * - ``Molfrac22``
     - ``single``
   * - ``Molfrac3``
     - ``single``
   * - ``Molfrac4``
     - ``single``
   * - ``Molfrac5``
     - ``single``
   * - ``Molfrac6``
     - ``single``
   * - ``Molfrac7``
     - ``single``
   * - ``Molfrac8``
     - ``single``
   * - ``Molfrac9``
     - ``single``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Tk``
     - ``string``

Result Properties
"""""""""""""""""

No result properties found.

GRAV
^^^^
Object Type: ``Gravitation``

Object Category: Model-wide settings


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Beschx``
     - ``single``
   * - ``Beschy``
     - ``single``
   * - ``Beschz``
     - ``single``
   * - ``InVariant``
     - ``boolean``
   * - ``Jgrav``
     - ``int32``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``

Result Properties
"""""""""""""""""

No result properties found.

GTXT
^^^^
Object Type: ``Text``

Object Category: Graphical object - create with :meth:`SIR3S_View.AddNewText <sir3stoolkit.core.wrapper.SIR3S_View.AddNewText>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Angle``
     - ``double``
   * - ``Beschreibung``
     - ``string``
   * - ``ElementColor``
     - ``color``
   * - ``ElementFont``
     - ``c3sfont``
   * - ``Fkcont``
     - ``string``
   * - ``GeometriesDiffer``
     - ``boolean``
   * - ``Graftext``
     - ``string``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Tk``
     - ``string``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``bz.Fk``
     - ``string``

Result Properties
"""""""""""""""""

No result properties found.

GVWK
^^^^
Object Type: ``HeaterCooler``

Object Category: Connecting element (two end nodes) - create with :meth:`SIR3S_Model.AddNewConnectingElement <sir3stoolkit.core.wrapper.SIR3S_Model.AddNewConnectingElement>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Angle``
     - ``double``
   * - ``Beschreibung``
     - ``string``
   * - ``Dpnum``
     - ``single``
   * - ``Eta``
     - ``single``
   * - ``Fkcont``
     - ``string``
   * - ``GeometriesDiffer``
     - ``boolean``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Iplanung``
     - ``int32``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``PositionOfDescription``
     - ``int32``
   * - ``ShowDescription``
     - ``boolean``
   * - ``SymbolFactor``
     - ``double``
   * - ``Tk``
     - ``string``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``bz.Fk``
     - ``string``
   * - ``bz.Inds``
     - ``int32``
   * - ``bz.Sw``
     - ``single``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``EINAUS``
     - ``Heizer/Kühler ein/aus``
     - ``Heater/cooler on/off``
     - ``[]``
   * - ``IAKTIV``
     - ``Netztrennstatus``
     - ``Network separation status (unsure translation)``
     - ``[]``
   * - ``M``
     - ``Massenstrom``
     - ``Mass flow``
     - ``[kg/s]``
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``P``
     - ``Leistung``
     - ``Power``
     - ``[kW]``
   * - ``PE``
     - ``Energieverbrauch``
     - ``Energy consumption``
     - ``[kW]``
   * - ``PI``
     - ``Eingangsdruck``
     - ``Inlet pressure``
     - ``[bar]``
   * - ``PK``
     - ``Ausgangsdruck``
     - ``Outlet pressure``
     - ``[bar]``
   * - ``QN``
     - ``Durchfluss``
     - ``Flow rate``
     - ``[Nm3/h]``
   * - ``TI``
     - ``Eingangstemperatur``
     - ``Inlet temperature (unsure translation)``
     - ``[°C]``
   * - ``TK``
     - ``Ausgangstemperatur``
     - ``Outlet temperature (unsure translation)``
     - ``[°C]``

HAUS
^^^^
Object Type: ``House``

Object Category: Element attached to another network element - create with :meth:`SIR3S_View.AddNewHouse <sir3stoolkit.core.wrapper.SIR3S_View.AddNewHouse>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``DsnBundesweit``
     - ``string``
   * - ``Fkfwvb``
     - ``string``
   * - ``Fkknot``
     - ``string``
   * - ``Fkstrasse``
     - ``string``
   * - ``GeometriesDiffer``
     - ``boolean``
   * - ``Graphics``
     - ``hausverbgraf``
   * - ``Hausnr``
     - ``int32``
   * - ``HausnrZus``
     - ``string``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Plz``
     - ``int32``
   * - ``SymbolFactor``
     - ``double``
   * - ``Tk``
     - ``string``
   * - ``TotalDemand``
     - ``double``
   * - ``ViewX``
     - ``double``
   * - ``ViewY``
     - ``double``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``bz.Fk``
     - ``string``

Result Properties
"""""""""""""""""

No result properties found.

HYDR
^^^^
Object Type: ``Hydrant``

Object Category: Element attached to another network element - create with :meth:`SIR3S_View.AddNewHydrant <sir3stoolkit.core.wrapper.SIR3S_View.AddNewHydrant>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Angle``
     - ``double``
   * - ``Beschreibung``
     - ``string``
   * - ``Dn``
     - ``single``
   * - ``FkdtroRowd``
     - ``string``
   * - ``Fkknot``
     - ``string``
   * - ``Fkrohr``
     - ``string``
   * - ``GeometriesDiffer``
     - ``boolean``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``L``
     - ``single``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Poskm``
     - ``single``
   * - ``Rau``
     - ``single``
   * - ``SymbolFactor``
     - ``double``
   * - ``Tk``
     - ``string``
   * - ``Typ``
     - ``int32``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``Zeta``
     - ``single``
   * - ``Zkor``
     - ``single``
   * - ``bz.Fk``
     - ``string``
   * - ``bz.Fkswvt``
     - ``string``
   * - ``bz.Iaktiv``
     - ``int32``
   * - ``bz.Indi``
     - ``int32``
   * - ``bz.PhMin``
     - ``single``
   * - ``bz.Phsoll``
     - ``single``
   * - ``bz.Qmsoll``
     - ``single``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``BCTYP``
     - ``Verhalten, Funktion, Bedingung``
     - ``Behaviour, function, condition``
     - ``[]``
   * - ``IAKTIV``
     - ``Aktivität``
     - ``Activity``
     - ``[]``
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``PHR``
     - ``Reibungsdruckverlust Hydrant``
     - ``Friction pressure loss hydrant``
     - ``[bar]``
   * - ``PHR_ROHR``
     - ``Reibungsdruckverlust Anschlussleitung``
     - ``Friction pressure loss connecting line``
     - ``[bar]``
   * - ``PHSOLL``
     - ``Solldruck am Einbindepunkt``
     - ``Setpoint pressure at the connection point (unsure translation)``
     - ``[bar]``
   * - ``PH_EINB``
     - ``Druck am Einbindepunkt``
     - ``Pressure at the connection point (unsure translation)``
     - ``[bar]``
   * - ``PH_ENTN``
     - ``Druck am Entnahmepunkt``
     - ``Pressure at the tapping point``
     - ``[bar]``
   * - ``PH_MIN``
     - ``Mindest- oder Solldruck am Entnahmepunkt``
     - ``Minimum or set pressure at the tapping point``
     - ``[bar]``
   * - ``QM``
     - ``Entnahmemenge``
     - ``Withdrawal quantity``
     - ``[m3/h]``
   * - ``QSOLL``
     - ``Sollentnahmemenge``
     - ``Target withdrawal quantity``
     - ``[m3/h]``
   * - ``UV``
     - ``Entnahmeleistung``
     - ``Withdrawal capacity``
     - ``[%]``

KLAP
^^^^
Object Type: ``FlapValve``

Object Category: Connecting element (two end nodes) - create with :meth:`SIR3S_Model.AddNewConnectingElement <sir3stoolkit.core.wrapper.SIR3S_Model.AddNewConnectingElement>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Angle``
     - ``double``
   * - ``Beschreibung``
     - ``string``
   * - ``Dn``
     - ``single``
   * - ``Fkcont``
     - ``string``
   * - ``Fkphiv``
     - ``string``
   * - ``Fkzep2``
     - ``string``
   * - ``GeometriesDiffer``
     - ``boolean``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Iplanung``
     - ``int32``
   * - ``Name``
     - ``string``
   * - ``Phie``
     - ``single``
   * - ``Pk``
     - ``string``
   * - ``PositionOfDescription``
     - ``int32``
   * - ``ShowDescription``
     - ``boolean``
   * - ``SymbolFactor``
     - ``double``
   * - ``Te``
     - ``single``
   * - ``Tk``
     - ``string``
   * - ``Ts``
     - ``single``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``bz.Fk``
     - ``string``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``DH``
     - ``Differenzdruckhöhe``
     - ``Differential pressure head``
     - ``[m]`` (model setting)
   * - ``DP``
     - ``Differenzdruck``
     - ``Differential pressure``
     - ``[bar]``
   * - ``DSI``
     - ``dynamische Stützkraft Knoten I``
     - ``Dynamic support force Node I``
     - ``[N|kN|MN]``
   * - ``DSK``
     - ``dynamische Stützkraft Knoten K``
     - ``Dynamic support force Node K``
     - ``[N|kN|MN]``
   * - ``FS``
     - ``dynamische axiale Last``
     - ``Dynamic axial load``
     - ``[N|kN|MN]``
   * - ``HR``
     - ``Reibungsdruckverlusthöhe``
     - ``Friction head loss (unsure translation)``
     - ``[m]`` (model setting)
   * - ``IAKTIV``
     - ``Netztrennstatus``
     - ``Network separation status (unsure translation)``
     - ``[]``
   * - ``KV``
     - ``KV-Wert``
     - ``KV value``
     - ``[m3/h]``
   * - ``M``
     - ``Massenstrom``
     - ``Mass flow``
     - ``[kg/s]``
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``PHI``
     - ``Stellung``
     - ``Position``
     - ``[%]``
   * - ``PHR``
     - ``Reibungsdruckverlust/-druckverlusthöhe``
     - ``Friction pressure loss/head loss (unsure translation)``
     - ``[bar]`` (model setting)
   * - ``PR``
     - ``Reibungsdruckverlust``
     - ``Friction pressure loss``
     - ``[bar]``
   * - ``QM``
     - ``Durchfluss``
     - ``Flow rate``
     - ``[m3/h|t/h]`` (model setting)
   * - ``RHO``
     - ``Dichte``
     - ``Density``
     - ``[kg/m3]``
   * - ``V``
     - ``Strömungsgeschwindigkeit``
     - ``Flow velocity``
     - ``[m/s]``
   * - ``ZETA``
     - ``Verlustbeiwert``
     - ``Loss coefficient``
     - ``[]``

KNOT
^^^^
Object Type: ``Node``

Object Category: Node - create with :meth:`SIR3S_Model.AddNewNode <sir3stoolkit.core.wrapper.SIR3S_Model.AddNewNode>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Beschreibung``
     - ``string``
   * - ``Fk2lknot``
     - ``string``
   * - ``Fkcont``
     - ``string``
   * - ``Fkfqps``
     - ``string``
   * - ``Fkfstf``
     - ``string``
   * - ``Fkpzon``
     - ``string``
   * - ``Fkutmp``
     - ``string``
   * - ``GeometriesDiffer``
     - ``boolean``
   * - ``HasBlockConnection``
     - ``boolean``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Iplanung``
     - ``int32``
   * - ``Ktyp``
     - ``string``
   * - ``Kvr``
     - ``int32``
   * - ``KvrKlartext``
     - ``string``
   * - ``Lfakt``
     - ``single``
   * - ``Name``
     - ``string``
   * - ``NodeNamePosition``
     - ``int32``
   * - ``NumberOfVERB``
     - ``int32``
   * - ``Pk``
     - ``string``
   * - ``Qakt``
     - ``double``
   * - ``QmEin``
     - ``single``
   * - ``ShowNodeName``
     - ``boolean``
   * - ``SymbolFactor``
     - ``double``
   * - ``Tk``
     - ``string``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``Zkor``
     - ``single``
   * - ``bz.Drakonz``
     - ``single``
   * - ``bz.Fk``
     - ``string``
   * - ``bz.Fklfkt``
     - ``string``
   * - ``bz.Fkpvar``
     - ``string``
   * - ``bz.Fkqvar``
     - ``string``
   * - ``bz.PhEin``
     - ``single``
   * - ``bz.PhMin``
     - ``single``
   * - ``bz.Te``
     - ``single``
   * - ``bz.Tm``
     - ``single``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``BCIND``
     - ``Indikator Rand (Summencode)``
     - ``Boundary indicator (sum code) (unsure translation)``
     - ``[]``
   * - ``BCIND_CALC``
     - ``Indikator Rand Berechnet``
     - ``Boundary indicator calculated (unsure translation)``
     - ``[]``
   * - ``BCIND_FLOW``
     - ``Indikator Rand Durchfluss``
     - ``Boundary indicator flow (unsure translation)``
     - ``[]``
   * - ``BCIND_MODEL``
     - ``Indikator Rand Modelliert``
     - ``Boundary indicator modelled (unsure translation)``
     - ``[]``
   * - ``BCIND_SOURCE``
     - ``Indikator Rand Herkunft``
     - ``Boundary indicator origin (unsure translation)``
     - ``[]``
   * - ``BCIND_TYPE``
     - ``Indikator Rand Typ``
     - ``Boundary indicator type (unsure translation)``
     - ``[]``
   * - ``CHLORID``
     - ``Chlorid``
     - ``Chloride``
     - ``[mg/l]``
   * - ``CP``
     - ``Spezifische Wärmekapazität``
     - ``Specific heat capacity``
     - ``[kJ/kg/K]``
   * - ``DP``
     - ``Differenzdruck zwischen VL und RL``
     - ``Differential pressure between supply and return (unsure translation)``
     - ``[bar]`` (model setting)
   * - ``DPH``
     - ``Differenzdruck zwischen VL und RL``
     - ``Differential pressure between supply and return (unsure translation)``
     - ``[bar]`` (model setting)
   * - ``DYNVISKO``
     - ``Dynamische Viskosität``
     - ``Dynamic viscosity``
     - ``[kg/m/s]``
   * - ``EH``
     - ``Energiehöhe``
     - ``Energy head (unsure translation)``
     - ``[mNN]``
   * - ``EISENFILT``
     - ``Eisengehalt im Filtrat``
     - ``Iron content in the filtrate``
     - ``[mg/l]``
   * - ``EISENGES``
     - ``Eisengehalt gesamt``
     - ``Total iron content``
     - ``[mg/l]``
   * - ``ESQUELLSP``
     - ``Einspeiserquellspektrum``
     - ``Feed source spectrum``
     - ``[%]``
   * - ``FITT_ANGLE``
     - ``Formstück: Winkel``
     - ``Fitting: angle (unsure translation)``
     - ``[°]``
   * - ``FITT_BASTYPE``
     - ``Formstück: Typ``
     - ``Fitting: Type``
     - ``[]``
   * - ``FITT_DP1``
     - ``Formstück: Druckverlust am VBEL1``
     - ``Fitting: Pressure loss at connecting element 1``
     - ``[bar]`` (model setting)
   * - ``FITT_DP2``
     - ``Formstück: Druckverlust am VBEL 2``
     - ``Fitting: Pressure loss at the connecting element 2``
     - ``[bar]`` (model setting)
   * - ``FITT_DP3``
     - ``Formstück: Druckverlust am VBEL 3``
     - ``Fitting: Pressure loss at the connecting element 3``
     - ``[bar]`` (model setting)
   * - ``FITT_STATE``
     - ``Formstück: Indikator Fließzustand``
     - ``Fitting: flow state indicator (unsure translation)``
     - ``[]``
   * - ``FITT_SUBTYPE``
     - ``Formstück: Details``
     - ``Fitting: details (unsure translation)``
     - ``[3Sname]``
   * - ``FITT_VBTYPE1``
     - ``Formstück: Typ Verbindungselement 1``
     - ``Fitting: Type Connecting element 1``
     - ``[3Sname]``
   * - ``FITT_VBTYPE2``
     - ``Formstück: Typ Verbindungselement 2``
     - ``Fitting: Type Connecting element 2``
     - ``[3Sname]``
   * - ``FITT_VBTYPE3``
     - ``Formstück: Typ Verbindungselement 3``
     - ``Fitting: Type Connecting element 3``
     - ``[3Sname]``
   * - ``FITT_ZETA1``
     - ``Formstück: Einzelverlustbeiw. am VBEL 1``
     - ``Fitting: minor loss coefficient at connecting element 1 (unsure translation)``
     - ``[]``
   * - ``FITT_ZETA2``
     - ``Formstück: Einzelverlustbeiw. am VBEL 2``
     - ``Fitting: minor loss coefficient at connecting element 2 (unsure translation)``
     - ``[]``
   * - ``FITT_ZETA3``
     - ``Formstück: Einzelverlustbeiw. am VBEL 3``
     - ``Fitting: minor loss coefficient at connecting element 3 (unsure translation)``
     - ``[]``
   * - ``FSTF_NAME``
     - ``Name der Stoffwertegruppe``
     - ``Name of the fluid property group (unsure translation)``
     - ``[3Sname]``
   * - ``GMIX_NAME``
     - ``Name des Gasgemisches``
     - ``Name of the gas mixture``
     - ``[3Sname]``
   * - ``H``
     - ``Druckhöhe``
     - ``Pressure head``
     - ``[mNN]`` (model setting)
   * - ``HI``
     - ``Heizwert``
     - ``Calorific value``
     - ``[kWh/Nm3]``
   * - ``HMAX_INST``
     - ``Druckhöhenmaximum instationär``
     - ``Pressure head maximum transient``
     - ``[mNN]`` (model setting)
   * - ``HMIN_INST``
     - ``Druckhöhenminimum instationär``
     - ``Pressure head minimum transient``
     - ``[mNN]`` (model setting)
   * - ``HS``
     - ``Brennwert``
     - ``Calorific value``
     - ``[kWh/Nm3]``
   * - ``IAKTIV``
     - ``Netztrennstatus``
     - ``Network separation status (unsure translation)``
     - ``[]``
   * - ``INDUV``
     - ``Indikator Unterversorgung``
     - ``Indicator undersupply``
     - ``[]``
   * - ``K``
     - ``Kompressibilitätszahl K``
     - ``Compressibility number K``
     - ``[]``
   * - ``KP``
     - ``Kompressibilitätszahl Kp``
     - ``Compressibility number Kp``
     - ``[]``
   * - ``KT``
     - ``Kompressibilitätszahl KT``
     - ``Compressibility number KT``
     - ``[]``
   * - ``LEITFAEH``
     - ``Leitfähigkeit``
     - ``Conductivity``
     - ``[muS/cm]``
   * - ``LFAKTAKT``
     - ``Aktueller Lastfaktor``
     - ``Current load factor``
     - ``[]``
   * - ``LFKT``
     - ``Name Lastgangtabelle``
     - ``Name load profile table``
     - ``[3Sname]``
   * - ``M``
     - ``Externer Massenstrom``
     - ``External mass flow``
     - ``[kg/s]``
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``MN``
     - ``Methanzahl``
     - ``Methane number``
     - ``[]``
   * - ``P``
     - ``Druck``
     - ``Pressure (unsure translation)``
     - ``[bar,a]``
   * - ``PDAMPF``
     - ``Dampfdruck``
     - ``Vapour pressure``
     - ``[bar,a]``
   * - ``PH``
     - ``Druck``
     - ``Pressure (unsure translation)``
     - ``[bar]`` (model setting)
   * - ``PHMINMAXDIF``
     - ``Druckabweichung zum Mindestdruck``
     - ``Pressure deviation from the minimum pressure``
     - ``[bar]`` (model setting)
   * - ``PHWERT``
     - ``pH-Wert``
     - ``pH value``
     - ``[]``
   * - ``PH_EIN``
     - ``Druck in Eingabeeinheiten``
     - ``Pressure in input units``
     - ``[bar]`` (model setting)
   * - ``PH_MIN``
     - ``Mindestknotendruck bei Entnahme``
     - ``Minimum node pressure at withdrawal (unsure translation)``
     - ``[bar]`` (model setting)
   * - ``PMAX_INST``
     - ``Druckmaximum instationär``
     - ``Pressure maximum transient``
     - ``[bar,a]``
   * - ``PMIN_INST``
     - ``Druckminimum instationär``
     - ``Pressure minimum transient``
     - ``[bar,a]``
   * - ``PVAR``
     - ``Name Zeittabelle Druck-/Druckhöhe``
     - ``Name Time table Pressure/pressure head``
     - ``[3Sname]``
   * - ``Q2``
     - ``Externer Volumenstrom (altern. Einheit)``
     - ``External volume flow (altern. unit)``
     - (model setting)
   * - ``QM``
     - ``Externer Durchfluss``
     - ``External flow``
     - ``[m3/h|t/h]`` (model setting)
   * - ``QMABS``
     - ``Externer Durchfluss Absolutbetrag``
     - ``External flow Absolute amount``
     - ``[m3/h|t/h]`` (model setting)
   * - ``QVAR``
     - ``Name Zeittabelle Durchfluss``
     - ``Name Time table Flow rate``
     - ``[3Sname]``
   * - ``RHO``
     - ``Dichte``
     - ``Density``
     - ``[kg/m3]``
   * - ``RHON``
     - ``Normdichte``
     - ``Standard density``
     - ``[kg/m3]``
   * - ``RHONQUAL``
     - ``Normdichte (Qualitätsparameter)``
     - ``Standard density (quality parameter)``
     - ``[kg/m3]``
   * - ``SULFAT``
     - ``Sulfat``
     - ``Sulphate``
     - ``[mg/l]``
   * - ``T``
     - ``Temperatur``
     - ``Temperature``
     - ``[°C]``
   * - ``TE``
     - ``Einspeisetemperatur bei Zufluss``
     - ``Inlet temperature at inflow``
     - ``[°C]``
   * - ``TEMP``
     - ``Temperatur (Wasserqualität)``
     - ``Temperature (water quality)``
     - ``[°C]``
   * - ``TMAX_INST``
     - ``Temperaturmaximum instationär``
     - ``Temperature maximum transient``
     - ``[°C]``
   * - ``TMIN_INST``
     - ``Temperaturminimum instationär``
     - ``Temperature minimum transient``
     - ``[°C]``
   * - ``TTR``
     - ``Fluidalter``
     - ``Fluid age``
     - ``[h]``
   * - ``VOLD``
     - ``Dampfvolumen``
     - ``Steam volume``
     - ``[m3]``
   * - ``WALTER``
     - ``Wasseralter``
     - ``Water age``
     - ``[h]``
   * - ``ZHKNR``
     - ``Nummer Zusammenhangskomponente``
     - ``Connected component number (unsure translation)``
     - ``[]``

KOMK
^^^^
Object Type: ``CompressorTable``

Object Category: Table (rows: ``KOMK_ROWS``) - create with :meth:`SIR3S_Model.InsertElement <sir3stoolkit.core.wrapper.SIR3S_Model.InsertElement>`, add rows with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Beschreibung``
     - ``string``
   * - ``Etaps``
     - ``single``
   * - ``Fkfstf``
     - ``string``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Nmax``
     - ``single``
   * - ``Nmin``
     - ``single``
   * - ``Pansaug``
     - ``single``
   * - ``Pk``
     - ``string``
   * - ``Tansaug``
     - ``single``
   * - ``Tk``
     - ``string``
   * - ``Typ``
     - ``int32``
   * - ``Zeitoption``
     - ``int32``

Result Properties
"""""""""""""""""

No result properties found.

KOMK_ROWS
^^^^^^^^^
Object Type: ``CompressorTable_Row``

Object Category: Table row of ``KOMK`` - create with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Etap``
     - ``single``
   * - ``Fk``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``N``
     - ``single``
   * - ``Name``
     - ``string``
   * - ``P``
     - ``single``
   * - ``Pk``
     - ``string``
   * - ``Q``
     - ``single``
   * - ``Yp``
     - ``single``

Result Properties
"""""""""""""""""

No result properties found.

KOMP
^^^^
Object Type: ``Compressor``

Object Category: Connecting element (two end nodes) - create with :meth:`SIR3S_Model.AddNewConnectingElement <sir3stoolkit.core.wrapper.SIR3S_Model.AddNewConnectingElement>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Angle``
     - ``double``
   * - ``Beschreibung``
     - ``string``
   * - ``Dndt``
     - ``single``
   * - ``Dpdt``
     - ``single``
   * - ``Dqndt``
     - ``single``
   * - ``Etam``
     - ``single``
   * - ``Etat``
     - ``single``
   * - ``Fkantp``
     - ``string``
   * - ``Fkcont``
     - ``string``
   * - ``Fkkomk``
     - ``string``
   * - ``GeometriesDiffer``
     - ``boolean``
   * - ``Ibrenng``
     - ``int32``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Inda``
     - ``int32``
   * - ``Iplanung``
     - ``int32``
   * - ``Iprst``
     - ``int32``
   * - ``Ipverh``
     - ``int32``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``PositionOfDescription``
     - ``int32``
   * - ``Pverhdp``
     - ``single``
   * - ``Pverhqn``
     - ``single``
   * - ``ShowDescription``
     - ``boolean``
   * - ``SymbolFactor``
     - ``double``
   * - ``Tfahraus``
     - ``single``
   * - ``Tfahrein``
     - ``single``
   * - ``Tk``
     - ``string``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``bz.Fk``
     - ``string``
   * - ``bz.Inds``
     - ``int32``
   * - ``bz.Sw``
     - ``single``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``DP``
     - ``Druckerhöhung``
     - ``Pressure increase``
     - ``[bar]``
   * - ``DT``
     - ``Temperaturerhöhung``
     - ``Temperature increase``
     - ``[K]``
   * - ``EINAUS``
     - ``Verdichter ein/aus``
     - ``Compressor on/off``
     - ``[]``
   * - ``ETAP``
     - ``Prozess-Wirkungsgrad``
     - ``Process efficiency``
     - ``[]``
   * - ``IAKTIV``
     - ``Netztrennstatus``
     - ``Network separation status (unsure translation)``
     - ``[]``
   * - ``IND``
     - ``Betriebsstatus``
     - ``Operating status``
     - ``[]``
   * - ``INDANT``
     - ``Antriebsstatus``
     - ``Drive status``
     - ``[]``
   * - ``M``
     - ``Massenstrom``
     - ``Mass flow``
     - ``[kg/s]``
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``N``
     - ``Drehzahl``
     - ``Speed``
     - ``[1/min]``
   * - ``P``
     - ``Leistung``
     - ``Power``
     - ``[kW]``
   * - ``PE``
     - ``Energieverbrauch``
     - ``Energy consumption``
     - ``[kW]``
   * - ``PI``
     - ``Ansaugdruck``
     - ``Intake pressure``
     - ``[bar]``
   * - ``PK``
     - ``Ausgangsdruck``
     - ``Outlet pressure``
     - ``[bar]``
   * - ``PMAX``
     - ``Maximal verfügbare Antriebsleistung``
     - ``Maximum available drive power``
     - ``[kW]``
   * - ``PRATIO``
     - ``Verdichtungsverhältnis``
     - ``Compression ratio``
     - ``[]``
   * - ``QN``
     - ``Durchfluss``
     - ``Flow rate``
     - ``[(N)m3/h]``
   * - ``QNBG``
     - ``Brenngasverbrauch``
     - ``Fuel gas consumption``
     - ``[(N)m3/h]``
   * - ``QNGES``
     - ``Durchfluss Kompressor Gesamtsystem``
     - ``Flow rate compressor total system``
     - ``[(N)m3/h]``
   * - ``TI``
     - ``Ansaugtemperatur``
     - ``Intake temperature``
     - ``[°C]``
   * - ``TK``
     - ``Ausgangstemperatur``
     - ``Outlet temperature (unsure translation)``
     - ``[°C]``
   * - ``YP``
     - ``Prozess-Referenzarbeit``
     - ``Process Reference Work``
     - ``[kJ/kg]``

LAYR
^^^^
Object Type: ``LAYR_Layer``

Object Category: Unknown


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Lfdnr``
     - ``int32``
   * - ``Name``
     - ``string``
   * - ``ObjsString``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Setzen``
     - ``int32``
   * - ``Tk``
     - ``string``
   * - ``Zeigen``
     - ``int32``

Result Properties
"""""""""""""""""

No result properties found.

LFKT
^^^^
Object Type: ``LoadFactorTable``

Object Category: Table (rows: ``LFKT_ROWT``) - create with :meth:`SIR3S_Model.InsertElement <sir3stoolkit.core.wrapper.SIR3S_Model.InsertElement>`, add rows with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Beschreibung``
     - ``string``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Intpol``
     - ``int32``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Zeitoption``
     - ``int32``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``FWVB_DPHMIN``
     - ``Min. Differenzdruck Verbrauchergruppe``
     - ``Min. differential pressure consumer group``
     - ``[bar]`` (model setting)
   * - ``FWVB_TVLMIN``
     - ``Min. VL-Temperatur Verbrauchergruppe``
     - ``Min. supply temperature consumer group (unsure translation)``
     - ``[°C]``
   * - ``LF``
     - ``Tabellensollwert Lastfaktor``
     - ``Table setpoint Load factor``
     - ``[]``
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``MFVHYUV``
     - ``Fehlmenge aus hydr. UV in VERB-Gruppe``
     - ``Shortfall due to hydr. undersupply in the consumer group``
     - ``[m3/h|t/h]`` (model setting)
   * - ``MFVTHUV``
     - ``Fehlmenge aus therm. UV in VERB-Gruppe``
     - ``Shortfall from ther. Undersupply in the consumer group``
     - ``[m3/h|t/h]`` (model setting)
   * - ``NFVHYUV``
     - ``Anzahl FWVB mit hydr. UV in VERB-Gruppe``
     - ``Number of FWVB with hydr. undersupply in the consumer group``
     - ``[]``
   * - ``NFVTHUV``
     - ``Anzahl FWVB mit ther. UV in VERB-Gruppe``
     - ``Number of FWVB with ther. Undersupply in the consumer group``
     - ``[]``
   * - ``TVMINMAX``
     - ``Max der erf. min. VL-Temp in VERB-Gruppe``
     - ``Maximum of the required min. supply temperature in the consumer group (unsure translation)``
     - ``[°C]``

LFKT_ROWT
^^^^^^^^^
Object Type: ``LoadFactorTable_Row``

Object Category: Table row of ``LFKT`` - create with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Fk``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Lf``
     - ``single``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Zeit``
     - ``single``
   * - ``Zeitstempel``
     - ``string``

Result Properties
"""""""""""""""""

No result properties found.

LTGR
^^^^
Object Type: ``PipeGroup``

Object Category: Reference data (referenced by other elements)


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Beschreibung``
     - ``string``
   * - ``Fksrat``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Sichtbarkeit``
     - ``int32``
   * - ``Tk``
     - ``string``
   * - ``Verlegeart``
     - ``int32``

Result Properties
"""""""""""""""""

No result properties found.

MREG
^^^^
Object Type: ``FlowControlUnit``

Object Category: Connecting element (two end nodes) - create with :meth:`SIR3S_Model.AddNewConnectingElement <sir3stoolkit.core.wrapper.SIR3S_Model.AddNewConnectingElement>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Angle``
     - ``double``
   * - ``Beschreibung``
     - ``string``
   * - ``Dn``
     - ``single``
   * - ``Dqdt``
     - ``single``
   * - ``Fkcont``
     - ``string``
   * - ``Fkzep1``
     - ``string``
   * - ``GeometriesDiffer``
     - ``boolean``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Iplanung``
     - ``int32``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``PositionOfDescription``
     - ``int32``
   * - ``ShowDescription``
     - ``boolean``
   * - ``SymbolFactor``
     - ``double``
   * - ``Tk``
     - ``string``
   * - ``Tsig``
     - ``single``
   * - ``Tvoll``
     - ``single``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``bz.Fk``
     - ``string``
   * - ``bz.Fkswvtphi``
     - ``string``
   * - ``bz.Fkswvtqm``
     - ``string``
   * - ``bz.Indsoll``
     - ``int32``
   * - ``bz.Phisoll``
     - ``single``
   * - ``bz.Qmsoll``
     - ``single``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``DH``
     - ``Differenzdruckhöhe``
     - ``Differential pressure head``
     - ``[m]`` (model setting)
   * - ``DP``
     - ``Differenzdruck``
     - ``Differential pressure``
     - ``[bar]``
   * - ``DPH``
     - ``Reibungsdruckverlust/-druckverlusthöhe``
     - ``Friction pressure loss/head loss (unsure translation)``
     - ``[bar]`` (model setting)
   * - ``DSI``
     - ``dynamische Stützkraft Knoten I``
     - ``Dynamic support force Node I``
     - ``[N|kN|MN]``
   * - ``DSK``
     - ``dynamische Stützkraft Knoten K``
     - ``Dynamic support force Node K``
     - ``[N|kN|MN]``
   * - ``FS``
     - ``dynamische axiale Last``
     - ``Dynamic axial load``
     - ``[N|kN|MN]``
   * - ``HR``
     - ``Reibungsdruckverlusthöhe``
     - ``Friction head loss (unsure translation)``
     - ``[m]`` (model setting)
   * - ``IAKTIV``
     - ``Netztrennstatus``
     - ``Network separation status (unsure translation)``
     - ``[]``
   * - ``IND``
     - ``Betriebsart``
     - ``Operating mode``
     - ``[]``
   * - ``KV``
     - ``KV-Wert``
     - ``KV value``
     - ``[m3/h]``
   * - ``M``
     - ``Massenstrom``
     - ``Mass flow``
     - ``[kg/s]``
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``PHI``
     - ``Reglerstellung``
     - ``Controller position``
     - ``[%]``
   * - ``PHISOLL``
     - ``Sollwert Reglerstellung``
     - ``Setpoint controller position``
     - ``[%]``
   * - ``PR``
     - ``Reibungsdruckverlust``
     - ``Friction pressure loss``
     - ``[bar]``
   * - ``Q``
     - ``Volumenstrom``
     - ``Volume flow``
     - ``[m3/s]``
   * - ``QM``
     - ``Durchfluss``
     - ``Flow rate``
     - ``[m3/h|t/h]`` (model setting)
   * - ``QMSOLL``
     - ``Konstanter Sollwert Menge``
     - ``Constant setpoint quantity``
     - ``[m3/h|t/h]`` (model setting)
   * - ``RHO``
     - ``Dichte``
     - ``Density``
     - ``[kg/m3]``
   * - ``SWVTPHI``
     - ``Name Sollwerttabelle Stellung``
     - ``Name Setpoint table Position``
     - ``[3Sname]``
   * - ``SWVTQM``
     - ``Name Sollwerttabelle Durchfluss``
     - ``Name Flow rate setpoint table``
     - ``[3Sname]``
   * - ``V``
     - ``Strömungsgeschwindigkeit``
     - ``Flow velocity``
     - ``[m/s]``
   * - ``ZETA``
     - ``Verlustbeiwert``
     - ``Loss coefficient``
     - ``[]``

NRCV
^^^^
Object Type: ``NumericalDisplay``

Object Category: Graphical object - create with :meth:`SIR3S_View.AddNewNumericalDisplay <sir3stoolkit.core.wrapper.SIR3S_View.AddNewNumericalDisplay>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Abswert``
     - ``int32``
   * - ``Alarmcolor``
     - ``int32``
   * - ``Angle``
     - ``double``
   * - ``Attrtype``
     - ``string``
   * - ``Beschreibung``
     - ``string``
   * - ``BoundingRectangle``
     - ``irectangle``
   * - ``Checkcolor``
     - ``int32``
   * - ``Decpoint``
     - ``int32``
   * - ``ElementAlarmColor``
     - ``color``
   * - ``ElementFont``
     - ``c3sfont``
   * - ``ElementNoticeColor``
     - ``color``
   * - ``ElementWarnColor``
     - ``color``
   * - ``Fkcont``
     - ``string``
   * - ``FkdpgrDpkt``
     - ``string``
   * - ``Fkobjtype``
     - ``string``
   * - ``GeometriesDiffer``
     - ``boolean``
   * - ``InVariant``
     - ``boolean``
   * - ``Indval``
     - ``int32``
   * - ``Name``
     - ``string``
   * - ``Noticecolor``
     - ``int32``
   * - ``Objtype``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``PrefixWidth``
     - ``double``
   * - ``Prftxt``
     - ``string``
   * - ``ResultValue``
     - ``string``
   * - ``Thousandsep``
     - ``int32``
   * - ``Tk``
     - ``string``
   * - ``Unit``
     - ``string``
   * - ``Warncolor``
     - ``int32``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``bz.Fk``
     - ``string``

Result Properties
"""""""""""""""""

No result properties found.

NSCH
^^^^
Object Type: ``NetValve``

Object Category: Element attached to another network element - create with :meth:`SIR3S_View.AddNewValveOnPipe <sir3stoolkit.core.wrapper.SIR3S_View.AddNewValveOnPipe>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Beschreibung``
     - ``string``
   * - ``Fkrohr``
     - ``string``
   * - ``GeometriesDiffer``
     - ``boolean``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Poskm``
     - ``single``
   * - ``SymbolFactor``
     - ``double``
   * - ``Tk``
     - ``string``
   * - ``Typ``
     - ``int32``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``bz.Fk``
     - ``string``
   * - ``bz.Fkswvt``
     - ``string``
   * - ``bz.Indi``
     - ``int32``
   * - ``bz.Stellung``
     - ``int32``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``STELLUNG``
     - ``Stellung Auf/Zu``
     - ``Open/Close position``
     - ``[]``

OBEH
^^^^
Object Type: ``OpenContainer``

Object Category: Bypass element (one end node) - create with :meth:`SIR3S_Model.AddNewBypassElement <sir3stoolkit.core.wrapper.SIR3S_Model.AddNewBypassElement>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``A``
     - ``single``
   * - ``Angle``
     - ``double``
   * - ``Beschreibung``
     - ``string``
   * - ``Dn``
     - ``single``
   * - ``Filling``
     - ``int32``
   * - ``Fkatab``
     - ``string``
   * - ``Fkcont``
     - ``string``
   * - ``Fkfstf``
     - ``string``
   * - ``Fkknotfilling``
     - ``string``
   * - ``GeometriesDiffer``
     - ``boolean``
   * - ``Hb``
     - ``single``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Indatab``
     - ``int32``
   * - ``Iplanung``
     - ``int32``
   * - ``Knotk``
     - ``string``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``SymbolFactor``
     - ``double``
   * - ``SymbolGraf``
     - ``symbol1c_graf``
   * - ``Tk``
     - ``string``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``Zetaneg``
     - ``single``
   * - ``Zetapos``
     - ``single``
   * - ``Zkor``
     - ``single``
   * - ``bz.Fk``
     - ``string``
   * - ``bz.Tm0``
     - ``single``
   * - ``bz.Walter0``
     - ``single``
   * - ``bz.Wsp``
     - ``single``
   * - ``bz.WspNN``
     - ``double``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``DWST_DT``
     - ``Wasserstandsänderung``
     - ``Water level change``
     - ``[m/h]``
   * - ``IAKTIV``
     - ``Netztrennstatus``
     - ``Network separation status (unsure translation)``
     - ``[]``
   * - ``M``
     - ``Massenstrom``
     - ``Mass flow``
     - ``[kg/s]``
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``MEXT``
     - ``Massenstrom aus Behälterbefüllung``
     - ``Mass flow from tank filling``
     - ``[kg/s]``
   * - ``QM``
     - ``Durchfluss``
     - ``Flow rate``
     - ``[m3/h|t/h]`` (model setting)
   * - ``QMEXT``
     - ``Durchfluss aus Behälterbefüllung``
     - ``Flow from tank filling``
     - ``[m3/h|t/h]`` (model setting)
   * - ``RHO``
     - ``Dichte``
     - ``Density``
     - ``[kg/m3]``
   * - ``T``
     - ``Fluidtemperatur``
     - ``Fluid temperature``
     - ``[°C]``
   * - ``T0``
     - ``Anfangsfluidtemperatur``
     - ``Initial fluid temperature``
     - ``[°C]``
   * - ``V``
     - ``Strömungsgeschwindigkeit Anschluss``
     - ``Flow velocity connection``
     - ``[m/s]``
   * - ``VOL``
     - ``Wasservolumen``
     - ``Water volume``
     - ``[m3]``
   * - ``WALTER``
     - ``Wasseralter``
     - ``Water age``
     - ``[h]``
   * - ``WALTER0``
     - ``Anfangswasseralter``
     - ``Initial water age``
     - ``[h]``
   * - ``WST``
     - ``Wasserstand``
     - ``Water level``
     - ``[m]``
   * - ``WST0``
     - ``Anfangswasserstand``
     - ``Initial water level``
     - ``[m]``

OVAL
^^^^
Object Type: ``Oval``

Object Category: Graphical object


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Beschreibung``
     - ``string``
   * - ``Fkcont``
     - ``string``
   * - ``GeometriesDiffer``
     - ``boolean``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Tk``
     - ``string``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``bz.Fk``
     - ``string``

Result Properties
"""""""""""""""""

No result properties found.

PARI
^^^^
Object Type: ``CalcPari``

Object Category: Unknown


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Nglopt``
     - ``int32``
   * - ``Pk``
     - ``string``
   * - ``bz.Epsp``
     - ``single``
   * - ``bz.Epspreg``
     - ``single``
   * - ``bz.Epsqm``
     - ``single``
   * - ``bz.Epsqmreg``
     - ``single``
   * - ``bz.Epst``
     - ``single``
   * - ``bz.Epstrsp``
     - ``single``
   * - ``bz.Fk``
     - ``string``
   * - ``bz.Ntiter``
     - ``int32``
   * - ``bz.Ntrspiter``
     - ``int32``
   * - ``bz.Nziter``
     - ``int32``

Result Properties
"""""""""""""""""

No result properties found.

PARZ
^^^^
Object Type: ``PARZ_TransientCalculationParameters``

Object Category: Model-wide settings


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``InVariant``
     - ``boolean``
   * - ``Jdampf``
     - ``int32``
   * - ``Jrst``
     - ``int32``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Thepdk``
     - ``single``
   * - ``Thepdr``
     - ``single``
   * - ``bz.Dt``
     - ``single``
   * - ``bz.Dttrsp``
     - ``single``
   * - ``bz.Fk``
     - ``string``
   * - ``bz.Tmax``
     - ``single``

Result Properties
"""""""""""""""""

No result properties found.

PGRP
^^^^
Object Type: ``PumpGroup``

Object Category: Unknown


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``ActAsa``
     - ``int32``
   * - ``AusAsa``
     - ``int32``
   * - ``Beschreibung``
     - ``string``
   * - ``BoundingRectangle``
     - ``irectangle``
   * - ``Dphaus``
     - ``single``
   * - ``Fkcont``
     - ``string``
   * - ``Fkkdmax``
     - ``string``
   * - ``Fkkibyp``
     - ``string``
   * - ``Fkkkbyp``
     - ``string``
   * - ``Fkksmin``
     - ``string``
   * - ``Ibyp``
     - ``int32``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Indrst``
     - ``int32``
   * - ``Iplanung``
     - ``int32``
   * - ``Ischalt``
     - ``int32``
   * - ``Name``
     - ``string``
   * - ``Nmax``
     - ``single``
   * - ``Pdmax``
     - ``single``
   * - ``Pk``
     - ``string``
   * - ``Psmin``
     - ``single``
   * - ``Qmaus``
     - ``single``
   * - ``Tk``
     - ``string``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``bz.Fk``
     - ``string``
   * - ``bz.Fkrart``
     - ``string``
   * - ``bz.Iaktiv``
     - ``int32``
   * - ``bz.Indpg``
     - ``int32``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``BK``
     - ``Betriebskosten``
     - ``Operating costs``
     - ``[EUR/h]``
   * - ``DH``
     - ``Förderhöhe``
     - ``Pump head (unsure translation)``
     - ``[m]``
   * - ``DP``
     - ``Druckerhöhung``
     - ``Pressure increase``
     - ``[bar]``
   * - ``DPH``
     - ``Druckerhöhung/Förderhöhe``
     - ``Pressure increase/head``
     - ``[bar]`` (model setting)
   * - ``ETA``
     - ``Wirkungsgrad``
     - ``Efficiency``
     - ``[]``
   * - ``IAKTIV``
     - ``Aktivität``
     - ``Activity``
     - ``[]``
   * - ``INDPG``
     - ``Betriebsart``
     - ``Operating mode``
     - ``[]``
   * - ``INDSTD``
     - ``Indikator Regelungsart``
     - ``Indicator Control type``
     - ``[]``
   * - ``IZSTPG``
     - ``Zustand Restriktion``
     - ``State Restriction``
     - ``[]``
   * - ``M``
     - ``Gesamtmassenstrom``
     - ``Total mass flow``
     - ``[kg/s]``
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``NPUMPIST``
     - ``Anzahl eingesetzter Pumpen``
     - ``Number of pumps used``
     - ``[]``
   * - ``NPUMPSOLL``
     - ``Anzahl aktiver Pumpen``
     - ``Number of active pumps``
     - ``[]``
   * - ``PE``
     - ``Gesamtklemmleistung``
     - ``Total electrical input power (unsure translation)``
     - ``[kW]``
   * - ``QM``
     - ``Gesamtdurchfluss``
     - ``Total flow``
     - ``[m3/h|t/h]`` (model setting)
   * - ``RART``
     - ``Name Regelungsart``
     - ``Name Control type``
     - ``[3Sname]``
   * - ``RHO``
     - ``Dichte``
     - ``Density``
     - ``[kg/m3]``
   * - ``W``
     - ``Sollwert zur Regelungsart``
     - ``Setpoint for control mode``
     - ``[unitX]``
   * - ``X``
     - ``Istwert zur Regelungsart``
     - ``Actual value for control mode``
     - ``[unitX]``

PGRP_PUMP
^^^^^^^^^
Object Type: ``PumpOfPumpGroup``

Object Category: Sub-record of another element


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Fkpgrp``
     - ``string``
   * - ``Fkpump``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Iplanung``
     - ``int32``
   * - ``Lfdnr``
     - ``int32``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``bz.Fk``
     - ``string``
   * - ``bz.Iaktiv``
     - ``int32``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``IAKTIV``
     - ``Aktivität``
     - ``Activity``
     - ``[]``
   * - ``MAINELEMENT``
     - 
     - 
     - 

PHI1
^^^^
Object Type: ``ValveLiftTable``

Object Category: Table (rows: ``PHI1_ROWT``) - create with :meth:`SIR3S_Model.InsertElement <sir3stoolkit.core.wrapper.SIR3S_Model.InsertElement>`, add rows with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Beschreibung``
     - ``string``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Intpol``
     - ``int32``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Zeitoption``
     - ``int32``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``PHI``
     - ``Tabellensollwert Stellung``
     - ``Table setpoint position``
     - ``[%]``

PHI1_ROWT
^^^^^^^^^
Object Type: ``ValveLiftTable_Row``

Object Category: Table row of ``PHI1`` - create with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Fk``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Phi``
     - ``single``
   * - ``Pk``
     - ``string``
   * - ``Zeit``
     - ``single``
   * - ``Zeitstempel``
     - ``string``

Result Properties
"""""""""""""""""

No result properties found.

PHI2
^^^^
Object Type: ``VentOpenCloseTable``

Object Category: Table (rows: ``PHI2_ROWS``) - create with :meth:`SIR3S_Model.InsertElement <sir3stoolkit.core.wrapper.SIR3S_Model.InsertElement>`, add rows with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Beschreibung``
     - ``string``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Tk``
     - ``string``
   * - ``Zeitoption``
     - ``int32``

Result Properties
"""""""""""""""""

No result properties found.

PHI2_ROWS
^^^^^^^^^
Object Type: ``VentOpenCloseTable_Row``

Object Category: Table row of ``PHI2`` - create with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Fk``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Phio``
     - ``single``
   * - ``Phis``
     - ``single``
   * - ``Pk``
     - ``string``
   * - ``Zeit``
     - ``single``

Result Properties
"""""""""""""""""

No result properties found.

PHIV
^^^^
Object Type: ``NonReturnValvesTable``

Object Category: Table (rows: ``PHIV_ROWS``) - create with :meth:`SIR3S_Model.InsertElement <sir3stoolkit.core.wrapper.SIR3S_Model.InsertElement>`, add rows with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Beschreibung``
     - ``string``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Tk``
     - ``string``

Result Properties
"""""""""""""""""

No result properties found.

PHIV_ROWS
^^^^^^^^^
Object Type: ``NonReturnValvesTable_Row``

Object Category: Table row of ``PHIV`` - create with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Fk``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Phi``
     - ``single``
   * - ``Pk``
     - ``string``
   * - ``V``
     - ``single``

Result Properties
"""""""""""""""""

No result properties found.

PHTR
^^^^
Object Type: ``PhaseSeparation``

Object Category: Connecting element (two end nodes) - create with :meth:`SIR3S_Model.AddNewConnectingElement <sir3stoolkit.core.wrapper.SIR3S_Model.AddNewConnectingElement>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Angle``
     - ``double``
   * - ``Beschreibung``
     - ``string``
   * - ``Dn``
     - ``single``
   * - ``Fkcont``
     - ``string``
   * - ``GeometriesDiffer``
     - ``boolean``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Iplanung``
     - ``int32``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``PositionOfDescription``
     - ``int32``
   * - ``ShowDescription``
     - ``boolean``
   * - ``SymbolFactor``
     - ``double``
   * - ``Tk``
     - ``string``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``Zeta``
     - ``single``
   * - ``bz.Fk``
     - ``string``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``DH``
     - ``Differenzdruckhöhe``
     - ``Differential pressure head``
     - ``[m]`` (model setting)
   * - ``DP``
     - ``Differenzdruck``
     - ``Differential pressure``
     - ``[bar]``
   * - ``IAKTIV``
     - ``Netztrennstatus``
     - ``Network separation status (unsure translation)``
     - ``[]``
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``MI``
     - ``Massenstrom Knoten I``
     - ``Mass flow node I``
     - ``[kg/s]``
   * - ``MK``
     - ``Massenstrom Knoten K``
     - ``Mass flow node K``
     - ``[kg/s]``
   * - ``Q``
     - ``Volumenstrom``
     - ``Volume flow``
     - ``[m3/s]``
   * - ``QM``
     - ``Durchfluss Knoten I``
     - ``Flow rate node I``
     - ``[m3/h|t/h]`` (model setting)
   * - ``RHOI``
     - ``Dichte Knoten I``
     - ``Density node I``
     - ``[kg/m3]``
   * - ``RHOK``
     - ``Dichte Knoten K``
     - ``Density node K (unsure translation)``
     - ``[kg/m3]``
   * - ``V``
     - ``Strömungsgeschwindigkeit``
     - ``Flow velocity``
     - ``[m/s]``

PLYG
^^^^
Object Type: ``Polygon``

Object Category: Graphical object


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Beschreibung``
     - ``string``
   * - ``FillColor``
     - ``color``
   * - ``Fkcont``
     - ``string``
   * - ``GeometriesDiffer``
     - ``boolean``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``LineColor``
     - ``color``
   * - ``LineWidthMM``
     - ``double``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Tk``
     - ``string``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``bz.Fk``
     - ``string``

Result Properties
"""""""""""""""""

No result properties found.

POLY
^^^^
Object Type: ``Polyline``

Object Category: Graphical object


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Beschreibung``
     - ``string``
   * - ``DottedLine``
     - ``int32``
   * - ``Fkcont``
     - ``string``
   * - ``GeometriesDiffer``
     - ``boolean``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``LineWidthMM``
     - ``double``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Tk``
     - ``string``
   * - ``bz.Fk``
     - ``string``

Result Properties
"""""""""""""""""

No result properties found.

PREG
^^^^
Object Type: ``PressureRegulator``

Object Category: Connecting element (two end nodes) - create with :meth:`SIR3S_Model.AddNewConnectingElement <sir3stoolkit.core.wrapper.SIR3S_Model.AddNewConnectingElement>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Angle``
     - ``double``
   * - ``Beschreibung``
     - ``string``
   * - ``Dn``
     - ``single``
   * - ``Fkcont``
     - ``string``
   * - ``Fkzep1``
     - ``string``
   * - ``GeometriesDiffer``
     - ``boolean``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Indprg``
     - ``int32``
   * - ``Iplanung``
     - ``int32``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``PositionOfDescription``
     - ``int32``
   * - ``ShowDescription``
     - ``boolean``
   * - ``SymbolFactor``
     - ``double``
   * - ``Tk``
     - ``string``
   * - ``Ts``
     - ``single``
   * - ``Typ``
     - ``int32``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``bz.Fk``
     - ``string``
   * - ``bz.Fkswvt``
     - ``string``
   * - ``bz.Indsoll``
     - ``int32``
   * - ``bz.Phsoll``
     - ``single``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``DH``
     - ``Differenzdruckhöhe``
     - ``Differential pressure head``
     - ``[m]`` (model setting)
   * - ``DP``
     - ``Differenzdruck``
     - ``Differential pressure``
     - ``[bar]``
   * - ``DPH``
     - ``Reibungsdruckverlust/-druckverlusthöhe``
     - ``Friction pressure loss/head loss (unsure translation)``
     - ``[bar]`` (model setting)
   * - ``DSI``
     - ``dynamische Stützkraft Knoten I``
     - ``Dynamic support force Node I``
     - ``[N|kN|MN]``
   * - ``DSK``
     - ``dynamische Stützkraft Knoten K``
     - ``Dynamic support force Node K``
     - ``[N|kN|MN]``
   * - ``FS``
     - ``dynamische axiale Last``
     - ``Dynamic axial load``
     - ``[N|kN|MN]``
   * - ``HR``
     - ``Reibungsdruckverlusthöhe``
     - ``Friction head loss (unsure translation)``
     - ``[m]`` (model setting)
   * - ``IAKTIV``
     - ``Netztrennstatus``
     - ``Network separation status (unsure translation)``
     - ``[]``
   * - ``KV``
     - ``KV-Wert``
     - ``KV value``
     - ``[m3/h]``
   * - ``M``
     - ``Massenstrom``
     - ``Mass flow``
     - ``[kg/s]``
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``PH``
     - ``Istwert Druck/Druckhöhe``
     - ``Actual value pressure/pressure head``
     - ``[bar]`` (model setting)
   * - ``PHI``
     - ``Reglerstellung``
     - ``Controller position``
     - ``[%]``
   * - ``PHSOLL``
     - ``Sollwert Druck/Druckhöhe``
     - ``Setpoint pressure/pressure head``
     - ``[bar]`` (model setting)
   * - ``PR``
     - ``Reibungsdruckverlust``
     - ``Friction pressure loss``
     - ``[bar]``
   * - ``PSOLL``
     - ``Sollwert Druck``
     - ``Set point pressure``
     - ``[bar,a]``
   * - ``QM``
     - ``Durchfluss``
     - ``Flow rate``
     - ``[m3/h|t/h]`` (model setting)
   * - ``RHO``
     - ``Dichte``
     - ``Density``
     - ``[kg/m3]``
   * - ``SWVT``
     - ``Name Sollwerttabelle Druck``
     - ``Name Setpoint table pressure``
     - ``[3Sname]``
   * - ``V``
     - ``Strömungsgeschwindigkeit``
     - ``Flow velocity``
     - ``[m/s]``
   * - ``ZETA``
     - ``Verlustbeiwert``
     - ``Loss coefficient``
     - ``[]``

PUMD
^^^^
Object Type: ``PumpSpeedTable``

Object Category: Table (rows: ``PUMD_ROWT``) - create with :meth:`SIR3S_Model.InsertElement <sir3stoolkit.core.wrapper.SIR3S_Model.InsertElement>`, add rows with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Beschreibung``
     - ``string``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Intpol``
     - ``int32``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Zeitoption``
     - ``int32``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``N``
     - ``Tabellensollwert Drehzahl``
     - ``Table setpoint speed``
     - ``[1/min]``

PUMD_ROWT
^^^^^^^^^
Object Type: ``PumpSpeedTable_Row``

Object Category: Table row of ``PUMD`` - create with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Fk``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``N``
     - ``single``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Zeit``
     - ``single``
   * - ``Zeitstempel``
     - ``string``

Result Properties
"""""""""""""""""

No result properties found.

PUMK
^^^^
Object Type: ``PumpCharTable``

Object Category: Table (rows: ``PUMK_ROWS``) - create with :meth:`SIR3S_Model.InsertElement <sir3stoolkit.core.wrapper.SIR3S_Model.InsertElement>`, add rows with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Beschreibung``
     - ``string``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``N``
     - ``single``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Rhobzg``
     - ``single``
   * - ``Tk``
     - ``string``
   * - ``Typ``
     - ``int32``
   * - ``Zeitoption``
     - ``int32``

Result Properties
"""""""""""""""""

No result properties found.

PUMK_ROWS
^^^^^^^^^
Object Type: ``PumpCharTable_Row``

Object Category: Table row of ``PUMK`` - create with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Eta``
     - ``single``
   * - ``Fk``
     - ``string``
   * - ``H``
     - ``single``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Npsh``
     - ``single``
   * - ``P``
     - ``single``
   * - ``Pk``
     - ``string``
   * - ``Q``
     - ``single``

Result Properties
"""""""""""""""""

No result properties found.

PUMP
^^^^
Object Type: ``Pump``

Object Category: Connecting element (two end nodes) - create with :meth:`SIR3S_Model.AddNewConnectingElement <sir3stoolkit.core.wrapper.SIR3S_Model.AddNewConnectingElement>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Angle``
     - ``double``
   * - ``BKFaktTubine``
     - ``single``
   * - ``Beschreibung``
     - ``string``
   * - ``Bkfak``
     - ``single``
   * - ``Dndt``
     - ``single``
   * - ``Dndtma``
     - ``single``
   * - ``Dngross``
     - ``single``
   * - ``Dnklein``
     - ``single``
   * - ``Dt0aus``
     - ``single``
   * - ``Dt0sch``
     - ``single``
   * - ``Dt0std``
     - ``single``
   * - ``EtaRef``
     - ``nullable`1``
   * - ``EtaRefTurb``
     - ``nullable`1``
   * - ``Etamot``
     - ``single``
   * - ``Fkcont``
     - ``string``
   * - ``Fketam``
     - ``string``
   * - ``Fketar``
     - ``string``
   * - ``Fketau``
     - ``string``
   * - ``Fkkiapd``
     - ``string``
   * - ``Fkkiaps``
     - ``string``
   * - ``Fkkiasf``
     - ``string``
   * - ``Fkkr1stf``
     - ``string``
   * - ``Fkkr3std``
     - ``string``
   * - ``Fkkr4std``
     - ``string``
   * - ``Fkkref1``
     - ``string``
   * - ``Fkkref2``
     - ``string``
   * - ``Fkkrsspd``
     - ``string``
   * - ``Fkkrssps``
     - ``string``
   * - ``Fkpumk``
     - ``string``
   * - ``Fkpumkturb``
     - ``string``
   * - ``GeometriesDiffer``
     - ``boolean``
   * - ``Href``
     - ``single``
   * - ``Hrefturb``
     - ``single``
   * - ``Idreferenz``
     - ``string``
   * - ``Ifgsw``
     - ``int32``
   * - ``InVariant``
     - ``boolean``
   * - ``IndLTurb``
     - ``int32``
   * - ``Indapd``
     - ``int32``
   * - ``Indaps``
     - ``int32``
   * - ``Indasf``
     - ``int32``
   * - ``Indds``
     - ``int32``
   * - ``Indl``
     - ``int32``
   * - ``Indss``
     - ``int32``
   * - ``Indstd``
     - ``int32``
   * - ``Indstf``
     - ``int32``
   * - ``Iplanung``
     - ``int32``
   * - ``Jrlsp``
     - ``int32``
   * - ``Jwirk``
     - ``int32``
   * - ``Kdds``
     - ``single``
   * - ``Kdss``
     - ``single``
   * - ``Kdstd``
     - ``single``
   * - ``Kdstf``
     - ``single``
   * - ``Kids``
     - ``single``
   * - ``Kiss``
     - ``single``
   * - ``Kistd``
     - ``single``
   * - ``Kistf``
     - ``single``
   * - ``Kpds``
     - ``single``
   * - ``Kpss``
     - ``single``
   * - ``Kpstd``
     - ``single``
   * - ``Kpstf``
     - ``single``
   * - ``NMaxTurb``
     - ``single``
   * - ``NMinTurb``
     - ``single``
   * - ``Name``
     - ``string``
   * - ``Nemot``
     - ``single``
   * - ``Nmax``
     - ``single``
   * - ``Nmin``
     - ``single``
   * - ``Nref``
     - ``single``
   * - ``Nrefturb``
     - ``single``
   * - ``Ntrudel``
     - ``single``
   * - ``Papd``
     - ``single``
   * - ``Pdsein``
     - ``single``
   * - ``PerformanceMapParameters``
     - ``ipukennparams``
   * - ``Pk``
     - ``string``
   * - ``PositionOfDescription``
     - ``int32``
   * - ``Pref``
     - ``single``
   * - ``Prefturb``
     - ``single``
   * - ``Psa``
     - ``single``
   * - ``Pssein``
     - ``single``
   * - ``PukfString``
     - ``string``
   * - ``Q0MaxTurb``
     - ``single``
   * - ``Q0MinTurb``
     - ``single``
   * - ``Q0max``
     - ``single``
   * - ``Q0min``
     - ``single``
   * - ``Qmref``
     - ``single``
   * - ``Qmrefturb``
     - ``single``
   * - ``Schlupf``
     - ``single``
   * - ``ShowDescription``
     - ``boolean``
   * - ``SymbolFactor``
     - ``double``
   * - ``Tk``
     - ``string``
   * - ``Totapd``
     - ``single``
   * - ``Totaps``
     - ``single``
   * - ``Totasf``
     - ``single``
   * - ``Traeg``
     - ``single``
   * - ``Tsig``
     - ``single``
   * - ``Wirasf``
     - ``int32``
   * - ``Wirstd``
     - ``int32``
   * - ``Wirstf``
     - ``int32``
   * - ``Wscasf``
     - ``single``
   * - ``Wscstf``
     - ``single``
   * - ``Wsostd``
     - ``single``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``bz.Fk``
     - ``string``
   * - ``bz.Fkpumd``
     - ``string``
   * - ``bz.Fkrcpl``
     - ``string``
   * - ``bz.Fkswvt``
     - ``string``
   * - ``bz.IndATurb``
     - ``int32``
   * - ``bz.IndSTurb``
     - ``int32``
   * - ``bz.Inda``
     - ``int32``
   * - ``bz.IndaKlartext``
     - ``string``
   * - ``bz.Inds``
     - ``int32``
   * - ``bz.IndsKlartext``
     - ``string``
   * - ``bz.Indturb``
     - ``int32``
   * - ``bz.Ispu``
     - ``int32``
   * - ``bz.IspuKlartext``
     - ``string``
   * - ``bz.Isputurb``
     - ``int32``
   * - ``bz.Nsoll``
     - ``single``
   * - ``bz.Nsollturb``
     - ``single``
   * - ``bz.Phsoll``
     - ``single``
   * - ``bz.Qmsoll``
     - ``single``
   * - ``bz.Qmsollturb``
     - ``single``
   * - ``bz.Tipu``
     - ``single``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``BK``
     - ``Betriebskosten``
     - ``Operating costs``
     - ``[EUR/h]``
   * - ``DH``
     - ``Förderhöhe``
     - ``Pump head (unsure translation)``
     - ``[m]``
   * - ``DP``
     - ``Druckerhöhung``
     - ``Pressure increase``
     - ``[bar]``
   * - ``DPH``
     - ``Druckerhöhung/Förderhöhe``
     - ``Pressure increase/head``
     - ``[bar]`` (model setting)
   * - ``EINAUS``
     - ``Pumpe ein/aus``
     - ``Pump on/off``
     - ``[]``
   * - ``ETA``
     - ``Wirkungsgrad``
     - ``Efficiency``
     - ``[]``
   * - ``ETAW``
     - ``Wellenwirkungsgrad``
     - ``Shaft efficiency``
     - ``[]``
   * - ``IAKTIV``
     - ``Netztrennstatus``
     - ``Network separation status (unsure translation)``
     - ``[]``
   * - ``IND``
     - ``Betriebsstatus``
     - ``Operating status``
     - ``[]``
   * - ``M``
     - ``Massenstrom``
     - ``Mass flow``
     - ``[kg/s]``
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``MOM``
     - ``Drehmoment``
     - ``Torque``
     - ``[Nm]``
   * - ``N``
     - ``Drehzahl``
     - ``Speed``
     - ``[1/min]``
   * - ``NMINMAXDIF``
     - ``Drehzahlabweichung zum Arbeitsbereich``
     - ``Speed deviation from the working range``
     - ``[1/min]``
   * - ``NPSH``
     - ``NPSH aktuell``
     - ``NPSH available (unsure translation)``
     - ``[m]``
   * - ``NPSHDIF``
     - ``NPSH Abstand``
     - ``NPSH margin (unsure translation)``
     - ``[m]``
   * - ``NPSHMIN``
     - ``NPSH erforderlich``
     - ``NPSH required``
     - ``[m]``
   * - ``NSOLLTURB``
     - ``Sollwert Turbinendrehzahl``
     - ``Setpoint turbine speed``
     - ``[1/min]``
   * - ``PA``
     - ``Pumpenantriebsleistung``
     - ``Pump drive power``
     - ``[kW]``
   * - ``PE``
     - ``Klemmleistung``
     - ``Electrical input power (unsure translation)``
     - ``[kW]``
   * - ``PE_RUECK``
     - ``Leistung aus Energie-Rückgewinnung``
     - ``Power from energy recovery``
     - ``[kW]``
   * - ``PHSOLL``
     - ``Sollwert Druck/Druckhöhe``
     - ``Setpoint pressure/pressure head``
     - ``[bar]`` (model setting)
   * - ``PP``
     - ``Pumpenleistung, Wellenleistung``
     - ``Pump output, shaft output``
     - ``[kW]``
   * - ``PUMD``
     - ``Name Drehzahltabelle``
     - ``Name Speed table``
     - ``[3Sname]``
   * - ``QM``
     - ``Durchfluss``
     - ``Flow rate``
     - ``[m3/h|t/h]`` (model setting)
   * - ``QMSOLL``
     - ``Solldurchfluss Pumpe``
     - ``Set flow rate pump``
     - ``[m3/h|t/h]`` (model setting)
   * - ``QMSOLLTURB``
     - ``Solldurchfluss Turbine``
     - ``Set flow rate turbine``
     - ``[m3/h|t/h]`` (model setting)
   * - ``QN0``
     - ``Durchfluss bei Nenndrehzahl``
     - ``Flow rate at nominal speed``
     - ``[m3/h|t/h]`` (model setting)
   * - ``RCPU_IND``
     - ``Betriebsstatus RCPU-Zugriff``
     - ``Operating status RCPU access``
     - ``[]``
   * - ``RCPU_W``
     - ``Sollwert aus Regelung``
     - ``Setpoint from control``
     - ``[unitX]``
   * - ``RCPU_X``
     - ``Istwert aus Regelung``
     - ``Actual value from control``
     - ``[unitX]``
   * - ``RCPU_XD``
     - ``Regeldifferenz aus Regelung``
     - ``Control difference from control``
     - ``[unitX]``
   * - ``RHO``
     - ``Dichte``
     - ``Density``
     - ``[kg/m3]``
   * - ``STOERUNG``
     - ``Pumpenstörung``
     - ``Pump malfunction``
     - ``[]``
   * - ``SWVT``
     - ``Name Sollwerttabelle``
     - ``Name setpoint table``
     - ``[3Sname]``

PVAR
^^^^
Object Type: ``VarPressureTable``

Object Category: Table (rows: ``PVAR_ROWT``) - create with :meth:`SIR3S_Model.InsertElement <sir3stoolkit.core.wrapper.SIR3S_Model.InsertElement>`, add rows with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Beschreibung``
     - ``string``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Intpol``
     - ``int32``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Zeitoption``
     - ``int32``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``PH``
     - ``Tabellensollwert Druck``
     - ``Table setpoint pressure``
     - ``[bar]`` (model setting)

PVAR_ROWT
^^^^^^^^^
Object Type: ``VarPressureTable_Row``

Object Category: Table row of ``PVAR`` - create with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Fk``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Ph``
     - ``single``
   * - ``Pk``
     - ``string``
   * - ``Zeit``
     - ``single``
   * - ``Zeitstempel``
     - ``string``

Result Properties
"""""""""""""""""

No result properties found.

PZON
^^^^
Object Type: ``PressureZone``

Object Category: Reference data (referenced by other elements)


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Idimbh``
     - ``int32``
   * - ``Idimra``
     - ``int32``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Klpmin``
     - ``single``
   * - ``Lfdnr``
     - ``int32``
   * - ``Modus``
     - ``int32``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Pkmaxbh``
     - ``single``
   * - ``Pkmaxra``
     - ``single``
   * - ``Pkminbh``
     - ``single``
   * - ``Pkminra``
     - ``single``
   * - ``Tk``
     - ``string``

Result Properties
"""""""""""""""""

No result properties found.

QVAR
^^^^
Object Type: ``VarFlowTable``

Object Category: Table (rows: ``QVAR_ROWT``) - create with :meth:`SIR3S_Model.InsertElement <sir3stoolkit.core.wrapper.SIR3S_Model.InsertElement>`, add rows with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Beschreibung``
     - ``string``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Intpol``
     - ``int32``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Zeitoption``
     - ``int32``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``FWVB_DPHMIN``
     - ``Min. Differenzdruck Verbrauchergruppe``
     - ``Min. differential pressure consumer group``
     - ``[bar]`` (model setting)
   * - ``FWVB_TVLMIN``
     - ``Min. VL-Temperatur Verbrauchergruppe``
     - ``Min. supply temperature consumer group (unsure translation)``
     - ``[°C]``
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``MFVHYUV``
     - ``Fehlmenge aus hydr. UV Verbrauchergruppe``
     - ``Shortfall due to hydr. undersupply Consumer group``
     - ``[m3/h|t/h]`` (model setting)
   * - ``MFVTHUV``
     - ``Fehlmenge aus therm. UV. VERB-Gruppe``
     - ``Shortfall from ther. Undersupply Consumer group``
     - ``[m3/h|t/h]`` (model setting)
   * - ``NFVHYUV``
     - ``Anzahl FWVB mit hydr. UV. VERB-Gruppe``
     - ``Number of FWVB with hydr. undersupply Consumer group``
     - ``[]``
   * - ``NFVTHUV``
     - ``Anzahl FWVB mit therm. UV. VERB-Gruppe``
     - ``Number of FWVB with ther. Undersupply Consumer group``
     - ``[]``
   * - ``QM``
     - ``Tabellensollwert Durchfluss``
     - ``Table setpoint flow rate``
     - ``[m3/h|t/h]`` (model setting)
   * - ``TVMINMAX``
     - ``Max der erf. min. VL-Temp VERB-Gruppe``
     - ``Maximum of the required min. supply temperature, consumer group (unsure translation)``
     - ``[°C]``

QVAR_ROWT
^^^^^^^^^
Object Type: ``VarFlowTable_Row``

Object Category: Table row of ``QVAR`` - create with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Fk``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Qm``
     - ``single``
   * - ``Zeit``
     - ``single``
   * - ``Zeitstempel``
     - ``string``

Result Properties
"""""""""""""""""

No result properties found.

RADD
^^^^
Object Type: ``SummingPoint``

Object Category: Signal model element


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Angle``
     - ``double``
   * - ``Beschreibung``
     - ``string``
   * - ``E1``
     - ``string``
   * - ``E2``
     - ``string``
   * - ``Fkcont``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Indadd``
     - ``int32``
   * - ``Ka``
     - ``string``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``RglSymbolTyp``
     - ``rglsymboltype``
   * - ``SymbolFactor``
     - ``double``
   * - ``Tk``
     - ``string``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``bz.Fk``
     - ``string``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``XA``
     - ``Signalwert am Ausgang``
     - ``Signal value at the output``
     - ``[signal]``
   * - ``XE1``
     - ``Signalwert am Eingang 1``
     - ``Signal value at input 1``
     - ``[signal]``
   * - ``XE2``
     - ``Signalwert am Eingang 2``
     - ``Signal value at input 2``
     - ``[signal]``

RART
^^^^
Object Type: ``ControlMode``

Object Category: Unknown


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Beschreibung``
     - ``string``
   * - ``Dwdt``
     - ``single``
   * - ``Fkkref1``
     - ``string``
   * - ``Fkkref2``
     - ``string``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Indstd``
     - ``int32``
   * - ``Lfdnr``
     - ``int32``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Tk``
     - ``string``
   * - ``Tsig``
     - ``single``
   * - ``TypeDescription``
     - ``string``
   * - ``Xdein``
     - ``single``
   * - ``bz.Fk``
     - ``string``
   * - ``bz.Fkrcpl``
     - ``string``
   * - ``bz.Fkswvt``
     - ``string``
   * - ``bz.Wsostd``
     - ``single``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``RCPL``
     - ``Name Regelpunktliste``
     - ``Name control point list (unsure translation)``
     - ``[3Sname]``
   * - ``SWVT``
     - ``Name Sollwerttabelle``
     - ``Name setpoint table``
     - ``[3Sname]``
   * - ``W``
     - ``Sollwert zur Regelungsart``
     - ``Setpoint for control mode``
     - ``[unitX]``

RCPL
^^^^
Object Type: ``ControlPointTable``

Object Category: Table (rows: ``RCPL_ROWT``) - create with :meth:`SIR3S_Model.InsertElement <sir3stoolkit.core.wrapper.SIR3S_Model.InsertElement>`, add rows with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Aktiv``
     - ``int32``
   * - ``Beschreibung``
     - ``string``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Typ``
     - ``int32``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``KNOT``
     - ``Name Schlechtpunkt``
     - ``Name critical point (unsure translation)``
     - ``[3Sname]``
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``W``
     - ``Sollwert Druck/Druckhöhe Schlechtpunkt``
     - ``Setpoint pressure/pressure head critical point (unsure translation)``
     - ``[bar]`` (model setting)
   * - ``X``
     - ``Istwert Druck/Druckhöhe Schlechtpunkt``
     - ``Actual value pressure/pressure head critical point (unsure translation)``
     - ``[bar]`` (model setting)
   * - ``XD``
     - ``Regeldiff. Druck/Druckhöhe Schlechtpunkt``
     - ``Control difference pressure/pressure head critical point (unsure translation)``
     - ``[bar]`` (model setting)

RCPL_ROWT
^^^^^^^^^
Object Type: ``ControlPointTable_Row``

Object Category: Table row of ``RCPL`` - create with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Aktiv``
     - ``int32``
   * - ``Fk``
     - ``string``
   * - ``Fkkref1``
     - ``string``
   * - ``Fkkref2``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``W``
     - ``single``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``W``
     - ``Sollwert``
     - ``Set point``
     - ``[bar]`` (model setting)
   * - ``X``
     - ``Istwert``
     - ``Actual value``
     - ``[bar]`` (model setting)
   * - ``XD``
     - ``Regelabweichung``
     - ``Control deviation``
     - ``[bar]`` (model setting)

RDIV
^^^^
Object Type: ``Divider``

Object Category: Signal model element


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Angle``
     - ``double``
   * - ``Beschreibung``
     - ``string``
   * - ``E1``
     - ``string``
   * - ``E2``
     - ``string``
   * - ``Fkcont``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Inddiv``
     - ``int32``
   * - ``Ka``
     - ``string``
   * - ``Mindiv``
     - ``single``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``RglSymbolTyp``
     - ``rglsymboltype``
   * - ``SymbolFactor``
     - ``double``
   * - ``Tk``
     - ``string``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``bz.Fk``
     - ``string``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``XA``
     - ``Signalwert am Ausgang``
     - ``Signal value at the output``
     - ``[signal]``
   * - ``XE1``
     - ``Signalwert am Eingang 1``
     - ``Signal value at input 1``
     - ``[signal]``
   * - ``XE2``
     - ``Signalwert am Eingang 2``
     - ``Signal value at input 2``
     - ``[signal]``

RECT
^^^^
Object Type: ``Rectangle``

Object Category: Graphical object


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Beschreibung``
     - ``string``
   * - ``FillColor``
     - ``color``
   * - ``Fkcont``
     - ``string``
   * - ``GeometriesDiffer``
     - ``boolean``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``LineColor``
     - ``color``
   * - ``LineWidthMM``
     - ``double``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Tk``
     - ``string``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``bz.Fk``
     - ``string``

Result Properties
"""""""""""""""""

No result properties found.

REGP
^^^^
Object Type: ``REGP_ControlParameters``

Object Category: Model-wide settings


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Dt0reg``
     - ``single``
   * - ``FlagsUser``
     - ``int32``
   * - ``InVariant``
     - ``boolean``
   * - ``Indreg``
     - ``int32``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``

Result Properties
"""""""""""""""""

No result properties found.

REGV
^^^^
Object Type: ``ControlValve``

Object Category: Connecting element (two end nodes) - create with :meth:`SIR3S_Model.AddNewConnectingElement <sir3stoolkit.core.wrapper.SIR3S_Model.AddNewConnectingElement>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Angle``
     - ``double``
   * - ``Beschreibung``
     - ``string``
   * - ``Dn``
     - ``single``
   * - ``Fkcont``
     - ``string``
   * - ``Fkzep1``
     - ``string``
   * - ``GeometriesDiffer``
     - ``boolean``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Iplanung``
     - ``int32``
   * - ``Name``
     - ``string``
   * - ``OnlStrgString``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``PositionOfDescription``
     - ``int32``
   * - ``ShowDescription``
     - ``boolean``
   * - ``SymbolFactor``
     - ``double``
   * - ``Thub``
     - ``single``
   * - ``Tk``
     - ``string``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``bz.Fk``
     - ``string``
   * - ``bz.Fkrart``
     - ``string``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``DH``
     - ``Differenzdruckhöhe``
     - ``Differential pressure head``
     - ``[m]`` (model setting)
   * - ``DP``
     - ``Differenzdruck``
     - ``Differential pressure``
     - ``[bar]``
   * - ``DPH``
     - ``Reibungsdruckverlust/-druckverlusthöhe``
     - ``Friction pressure loss/head loss (unsure translation)``
     - ``[bar]`` (model setting)
   * - ``DSI``
     - ``dynamische Stützkraft Knoten I``
     - ``Dynamic support force Node I``
     - ``[N|kN|MN]``
   * - ``DSK``
     - ``dynamische Stützkraft Knoten K``
     - ``Dynamic support force Node K``
     - ``[N|kN|MN]``
   * - ``FS``
     - ``dynamische axiale Last``
     - ``Dynamic axial load``
     - ``[N|kN|MN]``
   * - ``HR``
     - ``Reibungsdruckverlusthöhe``
     - ``Friction head loss (unsure translation)``
     - ``[m]`` (model setting)
   * - ``IAKTIV``
     - ``Netztrennstatus``
     - ``Network separation status (unsure translation)``
     - ``[]``
   * - ``INDSTD``
     - ``Indikator aus Regelungsart``
     - ``Indicator from control type``
     - ``[]``
   * - ``KV``
     - ``KV-Wert``
     - ``KV value``
     - ``[m3/h]``
   * - ``M``
     - ``Massenstrom``
     - ``Mass flow``
     - ``[kg/s]``
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``PHI``
     - ``Reglerstellung``
     - ``Controller position``
     - ``[%]``
   * - ``PR``
     - ``Reibungsdruckverlust``
     - ``Friction pressure loss``
     - ``[bar]``
   * - ``Q2``
     - ``Volumenstrom (altern. Einheit)``
     - ``Volume flow (altern. unit)``
     - (model setting)
   * - ``QM``
     - ``Durchfluss``
     - ``Flow rate``
     - ``[m3/h|t/h]`` (model setting)
   * - ``RART``
     - ``Name Regelungsart``
     - ``Name Control type``
     - ``[3Sname]``
   * - ``RHO``
     - ``Dichte``
     - ``Density``
     - ``[kg/m3]``
   * - ``V``
     - ``Strömungsgeschwindigkeit``
     - ``Flow velocity``
     - ``[m/s]``
   * - ``W``
     - ``Sollwert zur Regelungsart``
     - ``Setpoint for control mode``
     - ``[unitX]``
   * - ``X``
     - ``Istwert zur Regelungsart``
     - ``Actual value for control mode``
     - ``[unitX]``
   * - ``ZETA``
     - ``Verlustbeiwert``
     - ``Loss coefficient``
     - ``[]``

RFKT
^^^^
Object Type: ``FunctionGenerator``

Object Category: Signal model element


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Angle``
     - ``double``
   * - ``Beschreibung``
     - ``string``
   * - ``E1``
     - ``string``
   * - ``Fkcont``
     - ``string``
   * - ``Fktfkt``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Indfkt``
     - ``int32``
   * - ``Ka``
     - ``string``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``RglSymbolTyp``
     - ``rglsymboltype``
   * - ``SymbolFactor``
     - ``double``
   * - ``Tk``
     - ``string``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``bz.Fk``
     - ``string``
   * - ``bz.Fklfkt``
     - ``string``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``LFKT``
     - ``Name der verwendeten Tabelle``
     - ``Name of the table used``
     - ``[3Sname]``
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``XA``
     - ``Signalwert am Ausgang``
     - ``Signal value at the output``
     - ``[signal]``
   * - ``XE``
     - ``Signalwert am Eingang``
     - ``Signal value at input``
     - ``[signal]``

RHYS
^^^^
Object Type: ``Histeresis``

Object Category: Signal model element


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Angle``
     - ``double``
   * - ``Beschreibung``
     - ``string``
   * - ``E1``
     - ``string``
   * - ``Fkcont``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Indhys``
     - ``int32``
   * - ``Ka``
     - ``string``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``RglSymbolTyp``
     - ``rglsymboltype``
   * - ``SymbolFactor``
     - ``double``
   * - ``Tk``
     - ``string``
   * - ``Xkor``
     - ``double``
   * - ``Xo``
     - ``single``
   * - ``Xstart``
     - ``single``
   * - ``Xu``
     - ``single``
   * - ``Ykor``
     - ``double``
   * - ``bz.Fk``
     - ``string``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``XA``
     - ``Signalwert am Ausgang``
     - ``Signal value at the output``
     - ``[signal]``
   * - ``XE``
     - ``Signalwert am Eingang``
     - ``Signal value at input``
     - ``[signal]``
   * - ``XO``
     - ``Wert oberer Schaltpunkt``
     - ``Value upper switching point``
     - ``[signal]``
   * - ``XU``
     - ``Wert unterer Schaltpunkt``
     - ``Value lower switching point``
     - ``[signal]``

RINT
^^^^
Object Type: ``Integrator``

Object Category: Signal model element


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Angle``
     - ``double``
   * - ``Beschreibung``
     - ``string``
   * - ``E1``
     - ``string``
   * - ``Fkcont``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Ka``
     - ``string``
   * - ``Name``
     - ``string``
   * - ``Ogr``
     - ``single``
   * - ``Pk``
     - ``string``
   * - ``RglSymbolTyp``
     - ``rglsymboltype``
   * - ``SymbolFactor``
     - ``double``
   * - ``Tk``
     - ``string``
   * - ``Ugr``
     - ``single``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``bz.Fk``
     - ``string``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``XA``
     - ``Signalwert am Ausgang``
     - ``Signal value at the output``
     - ``[signal]``
   * - ``XE``
     - ``Signalwert am Eingang``
     - ``Signal value at input``
     - ``[signal]``

RLSR
^^^^
Object Type: ``LogicalStorage``

Object Category: Signal model element


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Angle``
     - ``double``
   * - ``Beschreibung``
     - ``string``
   * - ``E1``
     - ``string``
   * - ``E2``
     - ``string``
   * - ``Fkcont``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Ka``
     - ``string``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``RglSymbolTyp``
     - ``rglsymboltype``
   * - ``SymbolFactor``
     - ``double``
   * - ``Tk``
     - ``string``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``bz.Fk``
     - ``string``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``XA``
     - ``Signalwert am Ausgang``
     - ``Signal value at the output``
     - ``[signal]``
   * - ``XE1``
     - ``Signalwert am Eingang 1``
     - ``Signal value at input 1``
     - ``[signal]``
   * - ``XE2``
     - ``Signalwert am Eingang 2``
     - ``Signal value at input 2``
     - ``[signal]``

RLVG
^^^^
Object Type: ``LogicalComparison``

Object Category: Signal model element


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Angle``
     - ``double``
   * - ``Beschreibung``
     - ``string``
   * - ``E1``
     - ``string``
   * - ``E2``
     - ``string``
   * - ``Fkcont``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Indtyp``
     - ``int32``
   * - ``Ka``
     - ``string``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``RglSymbolTyp``
     - ``rglsymboltype``
   * - ``SymbolFactor``
     - ``double``
   * - ``Tk``
     - ``string``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``bz.Fk``
     - ``string``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``XA``
     - ``Signalwert am Ausgang``
     - ``Signal value at the output``
     - ``[signal]``
   * - ``XE1``
     - ``Signalwert am Eingang 1``
     - ``Signal value at input 1``
     - ``[signal]``
   * - ``XE2``
     - ``Signalwert am Eingang 2``
     - ``Signal value at input 2``
     - ``[signal]``

RMES
^^^^
Object Type: ``Transmitter``

Object Category: Signal model element


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Angle``
     - ``double``
   * - ``Beschreibung``
     - ``string``
   * - ``Fkcont``
     - ``string``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Indaggreg``
     - ``int32``
   * - ``Indxbg``
     - ``int32``
   * - ``Indxno``
     - ``int32``
   * - ``Indxum``
     - ``int32``
   * - ``Ka``
     - ``string``
   * - ``Mesdt0``
     - ``single``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``RglSymbolTyp``
     - ``rglsymboltype``
   * - ``SymbolFactor``
     - ``double``
   * - ``Tk``
     - ``string``
   * - ``Xkor``
     - ``double``
   * - ``Xmax``
     - ``single``
   * - ``Xmin``
     - ``single``
   * - ``Xumb``
     - ``single``
   * - ``Xumm``
     - ``single``
   * - ``Ykor``
     - ``double``
   * - ``bz.Fk``
     - ``string``
   * - ``bz.X0``
     - ``single``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``XA``
     - ``Signalwert am Ausgang``
     - ``Signal value at the output``
     - ``[signal]``
   * - ``XM``
     - ``Physikalischer Messwert``
     - ``Physical measured value``
     - ``[unitX]``
   * - ``XU``
     - ``Messwert nach Funktionsgeber``
     - ``Measured value after function generator``
     - ``[signal]``

RMES_DPTS
^^^^^^^^^
Object Type: ``RMES_DPTS_RmesInternalDataPoint``

Object Category: Sub-record of another element


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Addend``
     - ``single``
   * - ``AttributeDescription``
     - ``string``
   * - ``Factor``
     - ``single``
   * - ``Fkrmes``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Indfunc``
     - ``int32``
   * - ``Lfdnr``
     - ``int32``
   * - ``Name``
     - ``string``
   * - ``ObjectTypeDescription``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``bz.Attrtype``
     - ``string``
   * - ``bz.Fk``
     - ``string``
   * - ``bz.Fkobjtype``
     - ``string``
   * - ``bz.Objtype``
     - ``string``

Result Properties
"""""""""""""""""

No result properties found.

RMMA
^^^^
Object Type: ``MinMaxSelection``

Object Category: Signal model element


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Angle``
     - ``double``
   * - ``Beschreibung``
     - ``string``
   * - ``E1``
     - ``string``
   * - ``E2``
     - ``string``
   * - ``Fkcont``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Indmma``
     - ``int32``
   * - ``Ka``
     - ``string``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``RglSymbolTyp``
     - ``rglsymboltype``
   * - ``SymbolFactor``
     - ``double``
   * - ``Tk``
     - ``string``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``bz.Fk``
     - ``string``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``XA``
     - ``Signalwert am Ausgang``
     - ``Signal value at the output``
     - ``[signal]``
   * - ``XE1``
     - ``Signalwert am Eingang 1``
     - ``Signal value at input 1``
     - ``[signal]``
   * - ``XE2``
     - ``Signalwert am Eingang 2``
     - ``Signal value at input 2``
     - ``[signal]``

RMUL
^^^^
Object Type: ``Multiplier``

Object Category: Signal model element


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Angle``
     - ``double``
   * - ``Beschreibung``
     - ``string``
   * - ``E1``
     - ``string``
   * - ``E2``
     - ``string``
   * - ``Fkcont``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Indmul``
     - ``int32``
   * - ``Ka``
     - ``string``
   * - ``Konst``
     - ``single``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``RglSymbolTyp``
     - ``rglsymboltype``
   * - ``SymbolFactor``
     - ``double``
   * - ``Tk``
     - ``string``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``bz.Fk``
     - ``string``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``MULT``
     - ``Multiplikator``
     - ``Multiplier``
     - ``[]``
   * - ``XA``
     - ``Signalwert am Ausgang``
     - ``Signal value at the output``
     - ``[signal]``
   * - ``XE1``
     - ``Signalwert am Eingang 1``
     - ``Signal value at input 1``
     - ``[signal]``
   * - ``XE2``
     - ``Signalwert am Eingang 2``
     - ``Signal value at input 2``
     - ``[signal]``

ROHR
^^^^
Object Type: ``Pipe``

Object Category: Connecting element (two end nodes) - create with :meth:`SIR3S_Model.AddNewPipe <sir3stoolkit.core.wrapper.SIR3S_Model.AddNewPipe>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Asoll``
     - ``single``
   * - ``Baujahr``
     - ``string``
   * - ``Beschreibung``
     - ``string``
   * - ``DN``
     - ``string``
   * - ``Di``
     - ``single``
   * - ``DottedLine``
     - ``int32``
   * - ``Fk2lrohr``
     - ``string``
   * - ``Fkcont``
     - ``string``
   * - ``FkdtroRowd``
     - ``string``
   * - ``Fkltgr``
     - ``string``
   * - ``Fkstrasse``
     - ``string``
   * - ``GeometriesDiffer``
     - ``boolean``
   * - ``Hal``
     - ``int32``
   * - ``HasClosedNSCHs``
     - ``nullable`1``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Indschall``
     - ``int32``
   * - ``Iplanung``
     - ``int32``
   * - ``Jlambs``
     - ``int32``
   * - ``Kvr``
     - ``int32``
   * - ``KvrKlartext``
     - ``string``
   * - ``L``
     - ``single``
   * - ``Lambda0``
     - ``single``
   * - ``LineWidthMM``
     - ``double``
   * - ``Lzu``
     - ``single``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Rau``
     - ``single``
   * - ``Tk``
     - ``string``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``Zaus``
     - ``single``
   * - ``Zein``
     - ``single``
   * - ``Zuml``
     - ``single``
   * - ``bz.Fk``
     - ``string``
   * - ``bz.ITrennWithNSCH``
     - ``int32``
   * - ``bz.Imptnz``
     - ``single``
   * - ``bz.Irtrenn``
     - ``int32``
   * - ``bz.Kantenzv``
     - ``double``
   * - ``bz.Leckend``
     - ``single``
   * - ``bz.Leckmenge``
     - ``single``
   * - ``bz.Leckort``
     - ``single``
   * - ``bz.Leckstart``
     - ``single``
   * - ``bz.Leckstatus``
     - ``int32``
   * - ``bz.Qsvb``
     - ``single``
   * - ``bz.Zvlimptnz``
     - ``double``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``A``
     - ``Schallgeschwindigkeit verwendet``
     - ``Speed of sound used``
     - ``[m/s]``
   * - ``ACALC``
     - ``Schallgeschwindigkeit berechnet``
     - ``Speed of sound calculated``
     - ``[m/s]``
   * - ``CPI``
     - ``Spezifische Wärmekapazität Rohranfang``
     - ``Specific heat capacity Start of pipe``
     - ``[kJ/kg/K]``
   * - ``CPK``
     - ``Spezifische Wärmekapazität Rohrende``
     - ``Specific heat capacity pipe end``
     - ``[kJ/kg/K]``
   * - ``DH``
     - ``Differenzdruckhöhe``
     - ``Differential pressure head``
     - ``[m]`` (model setting)
   * - ``DP``
     - ``Differenzdruck``
     - ``Differential pressure``
     - ``[bar]``
   * - ``DRAGRED``
     - ``Widerstands-Reduzierung (DRA)``
     - ``Resistance Reduction (DRA)``
     - ``[%]``
   * - ``DRAKONZ``
     - ``Fließverbesserer-Konzentration``
     - ``Flow improver concentration``
     - ``[ppm]``
   * - ``DSI``
     - ``dynamische Stützkraft Knoten I``
     - ``Dynamic support force Node I``
     - ``[N|kN|MN]``
   * - ``DSK``
     - ``dynamische Stützkraft Knoten K``
     - ``Dynamic support force Node K``
     - ``[N|kN|MN]``
   * - ``DTTR``
     - ``Fließdauer durch das Rohr``
     - ``Flow time through the pipe``
     - ``[h]``
   * - ``DWVERL``
     - ``Spezifischer Wärmeverlust``
     - ``Specific heat loss``
     - ``[W/m]``
   * - ``DWVERLABS``
     - ``Wärmeverlust``
     - ``Heat loss``
     - ``[kW]``
   * - ``ETAAV``
     - ``Mittlere dynamische Viskosität``
     - ``Average dynamic viscosity``
     - ``[kg/(m*s)]``
   * - ``FS``
     - ``dynamische axiale Last``
     - ``Dynamic axial load``
     - ``[N|kN|MN]``
   * - ``HR``
     - ``Reibungsdruckverlusthöhe``
     - ``Friction head loss (unsure translation)``
     - ``[m]`` (model setting)
   * - ``HVEC``
     - ``Druckhöhen Rohrgitter``
     - ``Pressure heads Pipe grids``
     - ``[mNN]`` (model setting)
   * - ``IAKTIV``
     - ``Netztrennstatus``
     - ``Network separation status (unsure translation)``
     - ``[]``
   * - ``IRTRENN``
     - ``Rohrtrennung``
     - ``Pipe separation``
     - ``[]``
   * - ``JV``
     - ``Spezifischer Reibungsdruckverlust``
     - ``Specific friction pressure loss``
     - ``[bar/km]``
   * - ``JV2``
     - ``Spezifischer Reibungsdruckverlust``
     - ``Specific friction pressure loss``
     - ``[Pa/m]``
   * - ``LAMBDA``
     - ``Reibungsbeiwert``
     - ``Coefficient of friction``
     - ``[]``
   * - ``LECKEINAUS``
     - ``Rohrleck aktivieren/deaktivieren``
     - ``Activate/deactivate pipe leak``
     - ``[]``
   * - ``LECKMENGE``
     - ``Leckmenge``
     - ``Leakage volume``
     - ``[m3/h|t/h]`` (model setting)
   * - ``LECKORT``
     - ``Leckort``
     - ``Leak location``
     - ``[m]``
   * - ``LINEPACK``
     - ``Linepack``
     - ``Linepack``
     - ``[(N)m3]``
   * - ``LINEPACKGEOM``
     - ``Linepack Rohrinhalt``
     - ``Linepack pipe content (unsure translation)``
     - ``[(N)m3]``
   * - ``LINEPACKRATE``
     - ``Linepack-Rate``
     - ``Linepack rate``
     - ``[(N)m3/h]``
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``MAV``
     - ``Mittlerer Massenstrom``
     - ``Average mass flow``
     - ``[kg/s]``
   * - ``MI``
     - ``Massenstrom Knoten I``
     - ``Mass flow node I``
     - ``[kg/s]``
   * - ``MK``
     - ``Massenstrom Knoten K``
     - ``Mass flow node K``
     - ``[kg/s]``
   * - ``MKOND``
     - ``Kondensatmenge aus Dampf``
     - ``Condensate quantity from steam``
     - ``[kg/h]``
   * - ``MMAX_INST``
     - ``Massenstrommaximum instationär``
     - ``Mass flow maximum transient``
     - ``[kg/s]``
   * - ``MMIN_INST``
     - ``Massenstromminimum instationär``
     - ``Mass flow minimum transient``
     - ``[kg/s]``
   * - ``MVEC``
     - ``Massenströme Rohrgitter``
     - ``Mass flows pipe grid``
     - ``[kg/s]``
   * - ``MVECMAX_INST``
     - ``Massenstrommaxima Rohrgitter instationär``
     - ``Mass flow maxima pipe grid transient``
     - ``[kg/s]``
   * - ``MVECMIN_INST``
     - ``Massenstromminima Rohrgitter instationär``
     - ``Mass flow minima pipe grid transient``
     - ``[kg/s]``
   * - ``PAV``
     - ``Mittlerer Druck``
     - ``Mean pressure (unsure translation)``
     - ``[bar,a]``
   * - ``PDAMPF``
     - ``Mittleres Dampfdruckniveau``
     - ``Average vapour pressure level``
     - ``[bar,a]``
   * - ``PHR``
     - ``Reibungsdruckverlust/-druckverlusthöhe``
     - ``Friction pressure loss/head loss (unsure translation)``
     - ``[bar]`` (model setting)
   * - ``PHVEC``
     - ``Drücke Rohrgitter``
     - ``Pressures pipe grid (unsure translation)``
     - ``[bar]`` (model setting)
   * - ``PMAX``
     - ``Größter Druck``
     - ``Greatest pressure``
     - ``[bar,a]``
   * - ``PMIN``
     - ``Kleinster Druck``
     - ``Smallest pressure``
     - ``[bar,a]``
   * - ``PR``
     - ``Reibungsdruckverlust``
     - ``Friction pressure loss``
     - ``[bar]``
   * - ``PVEC``
     - ``Drücke Rohrgitter``
     - ``Pressures pipe grid (unsure translation)``
     - ``[bar,a]``
   * - ``PVECMAX_INST``
     - ``Druckmaxima Rohrgitter instationär``
     - ``Pressure maxima pipe grid transient``
     - ``[bar,a]``
   * - ``PVECMIN_INST``
     - ``Druckminima Rohrgitter instationär``
     - ``Pressure minima pipe grid transient``
     - ``[bar,a]``
   * - ``QI2``
     - ``Volumenstrom Knoten I (altern. Einheit)``
     - ``Volume flow node I (altern. unit)``
     - (model setting)
   * - ``QK2``
     - ``Volumenstrom Knoten K (altern. Einheit)``
     - ``Volume flow node K (altern. unit)``
     - (model setting)
   * - ``QMAV``
     - ``Mittlerer Volumenstrom``
     - ``Average volume flow``
     - ``[m3/h|t/h]`` (model setting)
   * - ``QMI``
     - ``Durchfluss Knoten I``
     - ``Flow rate node I``
     - ``[m3/h|t/h]`` (model setting)
   * - ``QMK``
     - ``Durchfluss Knoten K``
     - ``Flow rate node K``
     - ``[m3/h|t/h]`` (model setting)
   * - ``QMMAX_INST``
     - ``Durchflussmaximum instationär``
     - ``Flow maximum transient``
     - ``[m3/h|t/h]`` (model setting)
   * - ``QMMIN_INST``
     - ``Durchflussminimum instationär``
     - ``Flow minimum transient``
     - ``[m3/h|t/h]`` (model setting)
   * - ``QMVEC``
     - ``Durchfluss Rohrgitter``
     - ``Flow rate pipe grid``
     - ``[m3/h|t/h]`` (model setting)
   * - ``QSVB``
     - ``Strangabnahme``
     - ``Line withdrawal (unsure translation)``
     - ``[m3/h/m|t/h/m]`` (model setting)
   * - ``RHOAV``
     - ``Mittlere Dichte``
     - ``Mean density (unsure translation)``
     - ``[kg/m3]``
   * - ``RHOI``
     - ``Dichte Rohranfang``
     - ``Density pipe start (unsure translation)``
     - ``[kg/m3]``
   * - ``RHOK``
     - ``Dichte Rohrende``
     - ``Density pipe end (unsure translation)``
     - ``[kg/m3]``
   * - ``RHOVEC``
     - ``Dichten Rohrgitter``
     - ``Densities pipe grid (unsure translation)``
     - ``[kg/m3]``
   * - ``SVEC``
     - ``Weglängen Rohrgitter``
     - ``Path lengths pipe grids``
     - ``[m]``
   * - ``TAV``
     - ``Mittlere Temperatur``
     - ``Average temperature``
     - ``[°C]``
   * - ``TI``
     - ``Temperatur Rohranfang``
     - ``Temperature at start of pipe``
     - ``[°C]``
   * - ``TK``
     - ``Temperatur Rohrende``
     - ``Temperature pipe end``
     - ``[°C]``
   * - ``TTRVEC``
     - ``Fluidalter Rohrgitter``
     - ``Fluid age pipe grid (unsure translation)``
     - ``[h]``
   * - ``TVEC``
     - ``Temperaturen Rohrgitter``
     - ``Temperatures pipe grid``
     - ``[°C]``
   * - ``TVECMAX_INST``
     - ``Temperaturmaxima Rohrgitter instationär``
     - ``Temperature maxima pipe grid transient``
     - ``[°C]``
   * - ``TVECMIN_INST``
     - ``Temperaturminima Rohrgitter instationär``
     - ``Temperature minima pipe grid transient``
     - ``[°C]``
   * - ``VAV``
     - ``Mittlere Strömungsgeschwindigkeit``
     - ``Mean flow velocity``
     - ``[m/s]``
   * - ``VI``
     - ``Strömungsgeschwindigkeit Knoten I``
     - ``Flow velocity node I``
     - ``[m/s]``
   * - ``VK``
     - ``Strömungsgeschwindigkeit Knoten K``
     - ``Flow velocity Node K``
     - ``[m/s]``
   * - ``VMAX_INST``
     - ``Geschwindigkeitsmaximum instationär``
     - ``Velocity maximum transient``
     - ``[m/s]``
   * - ``VMIN_INST``
     - ``Geschwindigkeitsminimum instationär``
     - ``Velocity minimum transient``
     - ``[m/s]``
   * - ``VOLDA``
     - ``Dampfvolumen``
     - ``Steam volume``
     - ``[m3]``
   * - ``WALTERI``
     - ``Wasseralter am Rohranfang``
     - ``Water age at the beginning of the pipe``
     - ``[h]``
   * - ``WALTERK``
     - ``Wasseralter am Rohrende``
     - ``Water age at the end of the pipe``
     - ``[h]``
   * - ``WVL``
     - ``Wärmestrom Vorlauf``
     - ``Heat flow supply (unsure translation)``
     - ``[kW]``
   * - ``ZAUS``
     - ``Einzelverlustbeiwert am Ausstromrand``
     - ``Minor loss coefficient at the outflow boundary (unsure translation)``
     - ``[]``
   * - ``ZEIN``
     - ``Einzelverlustbeiwert am Einstromrand``
     - ``Minor loss coefficient at the inflow boundary (unsure translation)``
     - ``[]``
   * - ``ZHKNR``
     - ``Teilgebietsnummer``
     - ``Sub-area number``
     - ``[]``
   * - ``ZVEC``
     - ``Geodätische Höhen Rohrgitter``
     - ``Geodetic heights Pipe grids``
     - ``[m]``

ROHR_VRTX
^^^^^^^^^
Object Type: ``PipeVertex``

Object Category: Sub-record of another element


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Fk``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Lfdnr``
     - ``int32``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``Zkor``
     - ``single``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``H``
     - ``Druckhöhe``
     - ``Pressure head``
     - ``[mNN]`` (model setting)
   * - ``M``
     - ``Massenstrom``
     - ``Mass flow``
     - ``[kg/s]``
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``MMAX_INST``
     - ``Massenstrommaximum instationär``
     - ``Mass flow maximum transient``
     - ``[kg/s]``
   * - ``MMIN_INST``
     - ``Massenstromminimum instationär``
     - ``Mass flow minimum transient``
     - ``[kg/s]``
   * - ``P``
     - ``Druck``
     - ``Pressure (unsure translation)``
     - ``[bar,a]``
   * - ``PH``
     - ``Druck``
     - ``Pressure (unsure translation)``
     - ``[bar]`` (model setting)
   * - ``PMAX_INST``
     - ``Druckmaximum instationär``
     - ``Pressure maximum transient``
     - ``[bar,a]``
   * - ``PMIN_INST``
     - ``Druckminimum instationär``
     - ``Pressure minimum transient``
     - ``[bar,a]``
   * - ``RHO``
     - ``Dichte``
     - ``Density``
     - ``[kg/m3]``
   * - ``T``
     - ``Temperatur``
     - ``Temperature``
     - ``[°C]``
   * - ``TMAX_INST``
     - ``Temperaturmaximum instationär``
     - ``Temperature maximum transient``
     - ``[°C]``
   * - ``TMIN_INST``
     - ``Temperaturminimum instationär``
     - ``Temperature minimum transient``
     - ``[°C]``

RPFL
^^^^
Object Type: ``DirectionalArrow``

Object Category: Graphical object - create with :meth:`SIR3S_View.AddNewDirectionalArrow <sir3stoolkit.core.wrapper.SIR3S_View.AddNewDirectionalArrow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Angle``
     - ``double``
   * - ``Beschreibung``
     - ``string``
   * - ``FillColor``
     - ``color``
   * - ``Fkcont``
     - ``string``
   * - ``FkdpgrDpkt``
     - ``string``
   * - ``GeometriesDiffer``
     - ``boolean``
   * - ``InVariant``
     - ``boolean``
   * - ``Inddir``
     - ``int32``
   * - ``LineColor``
     - ``color``
   * - ``LineWidthMM``
     - ``double``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``SymbolFactor``
     - ``double``
   * - ``Tk``
     - ``string``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``bz.Eps``
     - ``single``
   * - ``bz.Fk``
     - ``string``

Result Properties
"""""""""""""""""

No result properties found.

RPID
^^^^
Object Type: ``PidController``

Object Category: Signal model element


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Angle``
     - ``double``
   * - ``Beschreibung``
     - ``string``
   * - ``E1``
     - ``string``
   * - ``E2``
     - ``string``
   * - ``Fkcont``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Inddif``
     - ``int32``
   * - ``Indein``
     - ``int32``
   * - ``Indint``
     - ``int32``
   * - ``Ka``
     - ``string``
   * - ``Kd``
     - ``single``
   * - ``Kp``
     - ``single``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``RglSymbolTyp``
     - ``rglsymboltype``
   * - ``SymbolFactor``
     - ``double``
   * - ``Td``
     - ``single``
   * - ``Tk``
     - ``string``
   * - ``Wirk``
     - ``int32``
   * - ``Xdzul``
     - ``single``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``bz.Fk``
     - ``string``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``DYDT``
     - ``Verstellgeschwindigkeit gesamt``
     - ``Total adjustment speed``
     - ``[unitY/s]``
   * - ``DYDTD``
     - ``Verstellgeschwindigkeit differentiell``
     - ``Differential adjustment speed``
     - ``[unitY/s]``
   * - ``DYDTI``
     - ``Verstellgeschwindigkeit integral``
     - ``Adjustment speed integral``
     - ``[unitY/s]``
   * - ``DYDTP``
     - ``Verstellgeschwindigkeit proportional``
     - ``Adjustment speed proportional``
     - ``[unitY/s]``
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``XA``
     - ``Signalwert am Ausgang``
     - ``Signal value at the output``
     - ``[signal]``
   * - ``XE1``
     - ``Signalwert am Eingang 1``
     - ``Signal value at input 1``
     - ``[signal]``
   * - ``XE2``
     - ``Signalwert am Eingang 2``
     - ``Signal value at input 2``
     - ``[signal]``

RPT1
^^^^
Object Type: ``Pt1Controller``

Object Category: Signal model element


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Angle``
     - ``double``
   * - ``Beschreibung``
     - ``string``
   * - ``E1``
     - ``string``
   * - ``Fkcont``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Ka``
     - ``string``
   * - ``Kp``
     - ``single``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``RglSymbolTyp``
     - ``rglsymboltype``
   * - ``SymbolFactor``
     - ``double``
   * - ``T1``
     - ``single``
   * - ``Tk``
     - ``string``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``bz.Fk``
     - ``string``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``XA``
     - ``Signalwert am Ausgang``
     - ``Signal value at the output``
     - ``[signal]``
   * - ``XE``
     - ``Signalwert am Eingang``
     - ``Signal value at input``
     - ``[signal]``

RRCT
^^^^
Object Type: ``RoundRectangle``

Object Category: Graphical object


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Beschreibung``
     - ``string``
   * - ``FillColor``
     - ``color``
   * - ``Fkcont``
     - ``string``
   * - ``GeometriesDiffer``
     - ``boolean``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``LineColor``
     - ``color``
   * - ``LineWidthMM``
     - ``double``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Tk``
     - ``string``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``bz.Fk``
     - ``string``

Result Properties
"""""""""""""""""

No result properties found.

RSLW
^^^^
Object Type: ``SetpointDevice``

Object Category: Signal model element


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Angle``
     - ``double``
   * - ``Beschreibung``
     - ``string``
   * - ``Fkcont``
     - ``string``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Indwbg``
     - ``int32``
   * - ``Indwno``
     - ``int32``
   * - ``Ka``
     - ``string``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``RglSymbolTyp``
     - ``rglsymboltype``
   * - ``SymbolFactor``
     - ``double``
   * - ``Tk``
     - ``string``
   * - ``Wmax``
     - ``single``
   * - ``Wmin``
     - ``single``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``bz.Fk``
     - ``string``
   * - ``bz.Fklfkt``
     - ``string``
   * - ``bz.Fkswvt``
     - ``string``
   * - ``bz.Indslw``
     - ``int32``
   * - ``bz.Slwkon``
     - ``single``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``LFKT``
     - ``Name Lastgangtabelle``
     - ``Name load profile table``
     - ``[3Sname]``
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``SLWKON``
     - ``Sollwert konstant``
     - ``Setpoint constant``
     - ``[unitX]``
   * - ``SWVT``
     - ``Name Sollwerttabelle``
     - ``Name setpoint table``
     - ``[3Sname]``
   * - ``W``
     - ``Vorgegebener Sollwert``
     - ``Preset set point``
     - ``[unitX]``
   * - ``WAKT``
     - ``Aktueller Sollwert``
     - ``Current setpoint``
     - ``[unitX]``
   * - ``WE``
     - ``Normierter vorgegebener Sollwert``
     - ``Standardised preset setpoint``
     - ``[]``
   * - ``WEAKT``
     - ``Normierter aktueller Sollwert``
     - ``Normalised current setpoint``
     - ``[]``
   * - ``WERCK``
     - ``Normierter rückgemeldeter Sollwert``
     - ``Standardised feedback setpoint``
     - ``[]``
   * - ``WRCK``
     - ``Rückgemeldeter Sollwert``
     - ``Feedback setpoint``
     - ``[unitX]``
   * - ``XA``
     - ``Signalwert am Ausgang``
     - ``Signal value at the output``
     - ``[signal]``

RSTE
^^^^
Object Type: ``ControlVariableConverterRSTE``

Object Category: Signal model element


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Angle``
     - ``double``
   * - ``Beschreibung``
     - ``string``
   * - ``Dsdt1``
     - ``single``
   * - ``Dsdt2``
     - ``single``
   * - ``Dsdt3``
     - ``single``
   * - ``Dsdt4``
     - ``single``
   * - ``Dsdt5``
     - ``single``
   * - ``Fkcont``
     - ``string``
   * - ``Fkvbel1``
     - ``string``
   * - ``Fkvbel2``
     - ``string``
   * - ``Fkvbel3``
     - ``string``
   * - ``Fkvbel4``
     - ``string``
   * - ``Fkvbel5``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Indyno1``
     - ``int32``
   * - ``Indyno2``
     - ``int32``
   * - ``Indyno3``
     - ``int32``
   * - ``Indyno4``
     - ``int32``
   * - ``Indyno5``
     - ``int32``
   * - ``Ka``
     - ``string``
   * - ``Kmes1i``
     - ``string``
   * - ``Kmes1k``
     - ``string``
   * - ``Kmes2i``
     - ``string``
   * - ``Kmes2k``
     - ``string``
   * - ``Kmes3i``
     - ``string``
   * - ``Kmes3k``
     - ``string``
   * - ``Kmes4i``
     - ``string``
   * - ``Kmes4k``
     - ``string``
   * - ``Kmes5i``
     - ``string``
   * - ``Kmes5k``
     - ``string``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``RglSymbolTyp``
     - ``rglsymboltype``
   * - ``SymbolFactor``
     - ``double``
   * - ``Tk``
     - ``string``
   * - ``Typ1``
     - ``string``
   * - ``Typ2``
     - ``string``
   * - ``Typ3``
     - ``string``
   * - ``Typ4``
     - ``string``
   * - ``Typ5``
     - ``string``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``Ymax1``
     - ``single``
   * - ``Ymax2``
     - ``single``
   * - ``Ymax3``
     - ``single``
   * - ``Ymax4``
     - ``single``
   * - ``Ymax5``
     - ``single``
   * - ``Ymin1``
     - ``single``
   * - ``Ymin2``
     - ``single``
   * - ``Ymin3``
     - ``single``
   * - ``Ymin4``
     - ``single``
   * - ``Ymin5``
     - ``single``
   * - ``Ys11``
     - ``single``
   * - ``Ys12``
     - ``single``
   * - ``Ys13``
     - ``single``
   * - ``Ys14``
     - ``single``
   * - ``Ys15``
     - ``single``
   * - ``Ys21``
     - ``single``
   * - ``Ys22``
     - ``single``
   * - ``Ys23``
     - ``single``
   * - ``Ys24``
     - ``single``
   * - ``Ys25``
     - ``single``
   * - ``bz.Fk``
     - ``string``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``DYDT1``
     - ``Stellgrößenänderung Element 1``
     - ``Change of manipulated variable Element 1``
     - ``[unitY/s]``
   * - ``DYDT2``
     - ``Stellgrößenänderung Element 2``
     - ``Change of manipulated variable Element 2``
     - ``[unitY/s]``
   * - ``DYDT3``
     - ``Stellgrößenänderung Element 3``
     - ``Change of manipulated variable Element 3``
     - ``[unitY/s]``
   * - ``DYDT4``
     - ``Stellgrößenänderung Element 4``
     - ``Change of manipulated variable Element 4``
     - ``[unitY/s]``
   * - ``DYDT5``
     - ``Stellgrößenänderung Element 5``
     - ``Change of manipulated variable Element 5``
     - ``[unitY/s]``
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``XE1``
     - ``Signalwert am Eingang 1``
     - ``Signal value at input 1``
     - ``[signal]``
   * - ``YS1``
     - ``Stellgröße Element 1``
     - ``Manipulated variable element 1 (unsure translation)``
     - ``[unitY]``
   * - ``YS2``
     - ``Stellgröße Element 2``
     - ``Manipulated variable element 2 (unsure translation)``
     - ``[unitY]``
   * - ``YS3``
     - ``Stellgröße Element 3``
     - ``Manipulated variable element 3 (unsure translation)``
     - ``[unitY]``
   * - ``YS4``
     - ``Stellgröße Element 4``
     - ``Manipulated variable element 4 (unsure translation)``
     - ``[unitY]``
   * - ``YS5``
     - ``Stellgröße Element 5``
     - ``Manipulated variable element 5 (unsure translation)``
     - ``[unitY]``

RSTN
^^^^
Object Type: ``ControlVariableConverter``

Object Category: Signal model element


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``AnalogInputE1``
     - ``string``
   * - ``Angle``
     - ``double``
   * - ``Beschreibung``
     - ``string``
   * - ``Dsdt``
     - ``single``
   * - ``Fkcont``
     - ``string``
   * - ``Fkdprg``
     - ``string``
   * - ``Fkfwes``
     - ``string``
   * - ``Fkfwwu``
     - ``string``
   * - ``Fkgvwk``
     - ``string``
   * - ``Fkknot``
     - ``string``
   * - ``Fkkomp``
     - ``string``
   * - ``Fkmreg``
     - ``string``
   * - ``Fkobeh``
     - ``string``
   * - ``Fkpgrp``
     - ``string``
   * - ``Fkpreg``
     - ``string``
   * - ``Fkpump``
     - ``string``
   * - ``Fkpumppg``
     - ``string``
   * - ``Fkrart``
     - ``string``
   * - ``Fkrartpg``
     - ``string``
   * - ``Fkregv``
     - ``string``
   * - ``Fkrohr``
     - ``string``
   * - ``Fkvent``
     - ``string``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Indyno``
     - ``int32``
   * - ``Ityp``
     - ``int32``
   * - ``Ka``
     - ``string``
   * - ``LogicalInputE2``
     - ``string``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``RglSymbolTyp``
     - ``rglsymboltype``
   * - ``SymbolFactor``
     - ``double``
   * - ``Tk``
     - ``string``
   * - ``Typ``
     - ``string``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``Ymax``
     - ``single``
   * - ``Ymin``
     - ``single``
   * - ``Ys1``
     - ``single``
   * - ``Ys2``
     - ``single``
   * - ``bz.Fk``
     - ``string``
   * - ``bz.Fklfkt``
     - ``string``
   * - ``bz.Fkphi1``
     - ``string``
   * - ``bz.Fkpumd``
     - ``string``
   * - ``bz.Fkpvar``
     - ``string``
   * - ``bz.Fkqvar``
     - ``string``
   * - ``bz.Fkrcpl``
     - ``string``
   * - ``bz.FkrcplRowt``
     - ``string``
   * - ``bz.Fkswvt``
     - ``string``
   * - ``bz.Fktevt``
     - ``string``
   * - ``bz.Fkwevt``
     - ``string``
   * - ``bz.Iaktiv``
     - ``int32``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``LFKT``
     - ``Name Lastgangtabelle``
     - ``Name load profile table``
     - ``[3Sname]``
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``PHI1``
     - ``Name Zeittabelle Stellung``
     - ``Name Time Table Position``
     - ``[3Sname]``
   * - ``PUMD``
     - ``Name Drehzahltabelle``
     - ``Name Speed table``
     - ``[3Sname]``
   * - ``PVAR``
     - ``Name Zeittabelle Druck-/Druckhöhe``
     - ``Name Time table Pressure/pressure head``
     - ``[3Sname]``
   * - ``QVAR``
     - ``Name Sollwerttabelle Durchfluss``
     - ``Name Flow rate setpoint table``
     - ``[3Sname]``
   * - ``SWVT``
     - ``Name Sollwerttabelle``
     - ``Name setpoint table``
     - ``[3Sname]``
   * - ``TEVT``
     - ``Name Zeittabelle Speisetemperatur``
     - ``Name time table feed temperature (unsure translation)``
     - ``[3Sname]``
   * - ``TRGCOUNT``
     - ``Trigger Stellbefehl``
     - ``Trigger control command``
     - ``[]``
   * - ``WEVT``
     - ``Name Zeittabelle Wärmeleistung``
     - ``Name Time table Heat output``
     - ``[3Sname]``
   * - ``XE1``
     - ``Signalwert am Eingang 1``
     - ``Signal value at input 1``
     - ``[signal]``
   * - ``XE2``
     - ``Signalwert am Eingang 2``
     - ``Signal value at input 2``
     - ``[signal]``

RTOT
^^^^
Object Type: ``DeadTimeElement``

Object Category: Signal model element


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Angle``
     - ``double``
   * - ``Beschreibung``
     - ``string``
   * - ``E1``
     - ``string``
   * - ``Fkcont``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Ka``
     - ``string``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``RglSymbolTyp``
     - ``rglsymboltype``
   * - ``SymbolFactor``
     - ``double``
   * - ``Tk``
     - ``string``
   * - ``Ttot``
     - ``single``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``bz.Fk``
     - ``string``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``XA``
     - ``Signalwert am Ausgang``
     - ``Signal value at the output``
     - ``[signal]``
   * - ``XE``
     - ``Signalwert am Eingang``
     - ``Signal value at input``
     - ``[signal]``

RUES
^^^^
Object Type: ``TransitionSymbol``

Object Category: Signal model element


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Angle``
     - ``double``
   * - ``Beschreibung``
     - ``string``
   * - ``Fkcont``
     - ``string``
   * - ``Idue``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``InputRues``
     - ``string``
   * - ``Iotyp``
     - ``int32``
   * - ``Ka``
     - ``string``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``RglSymbolTyp``
     - ``rglsymboltype``
   * - ``SymbolFactor``
     - ``double``
   * - ``Tk``
     - ``string``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``bz.Fk``
     - ``string``

Result Properties
"""""""""""""""""

No result properties found.

SIVE
^^^^
Object Type: ``SafetyValve``

Object Category: Connecting element (two end nodes) - create with :meth:`SIR3S_Model.AddNewConnectingElement <sir3stoolkit.core.wrapper.SIR3S_Model.AddNewConnectingElement>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Angle``
     - ``double``
   * - ``Beschreibung``
     - ``string``
   * - ``Dn``
     - ``single``
   * - ``Fkcont``
     - ``string``
   * - ``Fkkref``
     - ``string``
   * - ``Fkphi2``
     - ``string``
   * - ``Fkzep2``
     - ``string``
   * - ``GeometriesDiffer``
     - ``boolean``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Iplanung``
     - ``int32``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``PositionOfDescription``
     - ``int32``
   * - ``ShowDescription``
     - ``boolean``
   * - ``SymbolFactor``
     - ``double``
   * - ``Tk``
     - ``string``
   * - ``Typ``
     - ``int32``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``bz.Fk``
     - ``string``
   * - ``bz.Phis``
     - ``single``
   * - ``bz.Psch``
     - ``single``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``DH``
     - ``Differenzdruckhöhe``
     - ``Differential pressure head``
     - ``[m]`` (model setting)
   * - ``DP``
     - ``Differenzdruck``
     - ``Differential pressure``
     - ``[bar]``
   * - ``DPH``
     - ``Reibungsdruckverlust/-druckverlusthöhe``
     - ``Friction pressure loss/head loss (unsure translation)``
     - ``[bar]`` (model setting)
   * - ``DSI``
     - ``dynamische Stützkraft Knoten I``
     - ``Dynamic support force Node I``
     - ``[N|kN|MN]``
   * - ``DSK``
     - ``dynamische Stützkraft Knoten K``
     - ``Dynamic support force Node K``
     - ``[N|kN|MN]``
   * - ``FS``
     - ``dynamische axiale Last``
     - ``Dynamic axial load``
     - ``[N|kN|MN]``
   * - ``HR``
     - ``Reibungsdruckverlusthöhe``
     - ``Friction head loss (unsure translation)``
     - ``[m]`` (model setting)
   * - ``IAKTIV``
     - ``Netztrennstatus``
     - ``Network separation status (unsure translation)``
     - ``[]``
   * - ``M``
     - ``Massenstrom``
     - ``Mass flow``
     - ``[kg/s]``
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``PHI``
     - ``Stellung``
     - ``Position``
     - ``[%]``
   * - ``PHSCH``
     - ``Schaltdruck``
     - ``Switching pressure``
     - ``[bar]`` (model setting)
   * - ``PR``
     - ``Reibungsdruckverlust``
     - ``Friction pressure loss``
     - ``[bar]``
   * - ``QM``
     - ``Durchfluss``
     - ``Flow rate``
     - ``[m3/h|t/h]`` (model setting)
   * - ``RHO``
     - ``Dichte``
     - ``Density``
     - ``[kg/m3]``
   * - ``V``
     - ``Strömungsgeschwindigkeit``
     - ``Flow velocity``
     - ``[m/s]``
   * - ``ZETA``
     - ``Verlustbeiwert``
     - ``Loss coefficient``
     - ``[]``

SOKO
^^^^
Object Type: ``SolarCollector``

Object Category: Reference data (referenced by other elements)


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``A1``
     - ``single``
   * - ``A2``
     - ``single``
   * - ``Apertfl``
     - ``single``
   * - ``Beschreibung``
     - ``string``
   * - ``Bruttfl``
     - ``single``
   * - ``C1``
     - ``single``
   * - ``C2``
     - ``single``
   * - ``C3``
     - ``single``
   * - ``Ceff``
     - ``single``
   * - ``Eta0b``
     - ``single``
   * - ``Eta0hem``
     - ``single``
   * - ``Iamew00``
     - ``single``
   * - ``Iamew10``
     - ``single``
   * - ``Iamew20``
     - ``single``
   * - ``Iamew30``
     - ``single``
   * - ``Iamew40``
     - ``single``
   * - ``Iamew50``
     - ``single``
   * - ``Iamew60``
     - ``single``
   * - ``Iamew70``
     - ``single``
   * - ``Iamew80``
     - ``single``
   * - ``Iamew90``
     - ``single``
   * - ``Iamns00``
     - ``single``
   * - ``Iamns10``
     - ``single``
   * - ``Iamns20``
     - ``single``
   * - ``Iamns30``
     - ``single``
   * - ``Iamns40``
     - ``single``
   * - ``Iamns50``
     - ``single``
   * - ``Iamns60``
     - ``single``
   * - ``Iamns70``
     - ``single``
   * - ``Iamns80``
     - ``single``
   * - ``Iamns90``
     - ``single``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Indfl``
     - ``int32``
   * - ``Indiam``
     - ``int32``
   * - ``Kthetad``
     - ``single``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Tk``
     - ``string``
   * - ``Typ``
     - ``int32``

Result Properties
"""""""""""""""""

No result properties found.

SPLZ
^^^^
Object Type: ``SPLZ_TimeSeries``

Object Category: Unknown


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Aktiv``
     - ``int32``
   * - ``InVariant``
     - ``boolean``
   * - ``Lfdnr``
     - ``int32``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``

Result Properties
"""""""""""""""""

No result properties found.

SRAT
^^^^
Object Type: ``DamageRatesTable``

Object Category: Table (rows: ``SRAT_ROWS``) - create with :meth:`SIR3S_Model.InsertElement <sir3stoolkit.core.wrapper.SIR3S_Model.InsertElement>`, add rows with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Beschreibung``
     - ``string``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Tk``
     - ``string``
   * - ``Zeitoption``
     - ``int32``

Result Properties
"""""""""""""""""

No result properties found.

SRAT_ROWS
^^^^^^^^^
Object Type: ``DamageRatesTable_Row``

Object Category: Table row of ``SRAT`` - create with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Erate``
     - ``single``
   * - ``Fk``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Ralter``
     - ``int32``
   * - ``Srate``
     - ``single``

Result Properties
"""""""""""""""""

No result properties found.

STOF
^^^^
Object Type: ``ThermophysPropTable``

Object Category: Table (rows: ``STOF_ROWS``) - create with :meth:`SIR3S_Model.InsertElement <sir3stoolkit.core.wrapper.SIR3S_Model.InsertElement>`, add rows with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Beschreibung``
     - ``string``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Tk``
     - ``string``
   * - ``Zeitoption``
     - ``int32``

Result Properties
"""""""""""""""""

No result properties found.

STOF_ROWS
^^^^^^^^^
Object Type: ``ThermophysPropTable_Row``

Object Category: Table row of ``STOF`` - create with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Cp``
     - ``single``
   * - ``Fk``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Lambda``
     - ``single``
   * - ``Name``
     - ``string``
   * - ``Nue``
     - ``single``
   * - ``Pd``
     - ``single``
   * - ``Pk``
     - ``string``
   * - ``Rho``
     - ``single``
   * - ``T``
     - ``single``

Result Properties
"""""""""""""""""

No result properties found.

STRASSE
^^^^^^^
Object Type: ``Street``

Object Category: Reference data (referenced by other elements) - create with :meth:`SIR3S_View.AddNewStreet <sir3stoolkit.core.wrapper.SIR3S_View.AddNewStreet>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``GeometriesDiffer``
     - ``boolean``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Nummer``
     - ``string``
   * - ``Ort``
     - ``string``
   * - ``Ortsteil``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Tk``
     - ``string``

Result Properties
"""""""""""""""""

No result properties found.

STRO
^^^^
Object Type: ``StandPipe``

Object Category: Bypass element (one end node) - create with :meth:`SIR3S_Model.AddNewBypassElement <sir3stoolkit.core.wrapper.SIR3S_Model.AddNewBypassElement>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``A``
     - ``single``
   * - ``Angle``
     - ``double``
   * - ``Beschreibung``
     - ``string``
   * - ``Dn``
     - ``single``
   * - ``Fkatab``
     - ``string``
   * - ``Fkcont``
     - ``string``
   * - ``Fkfstf``
     - ``string``
   * - ``GeometriesDiffer``
     - ``boolean``
   * - ``Hb``
     - ``single``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Indatab``
     - ``int32``
   * - ``Iplanung``
     - ``int32``
   * - ``Knotk``
     - ``string``
   * - ``Mue``
     - ``single``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``SymbolFactor``
     - ``double``
   * - ``SymbolGraf``
     - ``symbol1c_graf``
   * - ``Tk``
     - ``string``
   * - ``U``
     - ``single``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``Zetaneg``
     - ``single``
   * - ``Zetapos``
     - ``single``
   * - ``Zkor``
     - ``single``
   * - ``bz.Fk``
     - ``string``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``IAKTIV``
     - ``Netztrennstatus``
     - ``Network separation status (unsure translation)``
     - ``[]``
   * - ``M``
     - ``Massenstrom``
     - ``Mass flow``
     - ``[kg/s]``
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``MUEB``
     - ``Massenstrom Überfall``
     - ``Mass flow overflow (unsure translation)``
     - ``[kg/s]``
   * - ``QM``
     - ``Durchfluss``
     - ``Flow rate``
     - ``[m3/h|t/h]`` (model setting)
   * - ``QMUEB``
     - ``Durchfluss Überfall``
     - ``Flow rate overflow (unsure translation)``
     - ``[m3/h|t/h]`` (model setting)
   * - ``RHO``
     - ``Dichte``
     - ``Density``
     - ``[kg/m3]``
   * - ``T``
     - ``Fluidtemperatur``
     - ``Fluid temperature``
     - ``[°C]``
   * - ``V``
     - ``Strömungsgeschwindigkeit Anschluss``
     - ``Flow velocity connection``
     - ``[m/s]``
   * - ``VOL``
     - ``Wasservolumen``
     - ``Water volume``
     - ``[m3]``
   * - ``WALTER``
     - ``Wasseralter``
     - ``Water age``
     - ``[h]``
   * - ``WST``
     - ``Wasserstand``
     - ``Water level``
     - ``[m]``

SWVT
^^^^
Object Type: ``MeasuredVariableTable``

Object Category: Table (rows: ``SWVT_ROWT``) - create with :meth:`SIR3S_Model.InsertElement <sir3stoolkit.core.wrapper.SIR3S_Model.InsertElement>`, add rows with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Beschreibung``
     - ``string``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Intpol``
     - ``int32``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Zeitoption``
     - ``int32``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``W``
     - ``Tabellensollwert generisch``
     - ``Table setpoint generic``
     - ``[unitX]``

SWVT_ROWT
^^^^^^^^^
Object Type: ``MeasuredVariableTable_Row``

Object Category: Table row of ``SWVT`` - create with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Fk``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``W``
     - ``single``
   * - ``Zeit``
     - ``single``
   * - ``Zeitstempel``
     - ``string``

Result Properties
"""""""""""""""""

No result properties found.

TEVT
^^^^
Object Type: ``TemperatureTable``

Object Category: Table (rows: ``TEVT_ROWT``) - create with :meth:`SIR3S_Model.InsertElement <sir3stoolkit.core.wrapper.SIR3S_Model.InsertElement>`, add rows with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Beschreibung``
     - ``string``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Intpol``
     - ``int32``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Zeitoption``
     - ``int32``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``T``
     - ``Tabellensollwert Temperatur``
     - ``Table setpoint temperature``
     - ``[°C]``

TEVT_ROWT
^^^^^^^^^
Object Type: ``TemperatureTable_Row``

Object Category: Table row of ``TEVT`` - create with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Fk``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``T``
     - ``single``
   * - ``Zeit``
     - ``single``
   * - ``Zeitstempel``
     - ``string``

Result Properties
"""""""""""""""""

No result properties found.

TFKT
^^^^
Object Type: ``FunctionTable``

Object Category: Table (rows: ``TFKT_ROWS``) - create with :meth:`SIR3S_Model.InsertElement <sir3stoolkit.core.wrapper.SIR3S_Model.InsertElement>`, add rows with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Beschreibung``
     - ``string``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Tk``
     - ``string``
   * - ``Zeitoption``
     - ``int32``

Result Properties
"""""""""""""""""

No result properties found.

TFKT_ROWS
^^^^^^^^^
Object Type: ``FunctionTable_Row``

Object Category: Table row of ``TFKT`` - create with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Fk``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``X``
     - ``single``
   * - ``Y``
     - ``single``

Result Properties
"""""""""""""""""

No result properties found.

TRFT
^^^^
Object Type: ``ReturnTemperaturTable``

Object Category: Table (rows: ``TRFT_ROWS``) - create with :meth:`SIR3S_Model.InsertElement <sir3stoolkit.core.wrapper.SIR3S_Model.InsertElement>`, add rows with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Beschreibung``
     - ``string``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Tk``
     - ``string``
   * - ``Zeitoption``
     - ``int32``

Result Properties
"""""""""""""""""

No result properties found.

TRFT_ROWS
^^^^^^^^^
Object Type: ``ReturnTemperaturTable_Row``

Object Category: Table row of ``TRFT`` - create with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Fk``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Lfth``
     - ``single``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Trs``
     - ``single``

Result Properties
"""""""""""""""""

No result properties found.

TRVA
^^^^
Object Type: ``TransportVariable``

Object Category: Unknown


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``InVariant``
     - ``boolean``
   * - ``Jchlorid``
     - ``int32``
   * - ``Jeisenfilt``
     - ``int32``
   * - ``Jeisenges``
     - ``int32``
   * - ``Jhi``
     - ``int32``
   * - ``Jhs``
     - ``int32``
   * - ``Jleitfaeh``
     - ``int32``
   * - ``Jmn``
     - ``int32``
   * - ``Jphwert``
     - ``int32``
   * - ``Jqualpar``
     - ``int32``
   * - ``Jrhon``
     - ``int32``
   * - ``Jsulfat``
     - ``int32``
   * - ``Jtemp``
     - ``int32``
   * - ``Jtrsptyp``
     - ``int32``
   * - ``Jwalter``
     - ``int32``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``

Result Properties
"""""""""""""""""

No result properties found.

USCH
^^^^
Object Type: ``USCH_UserDefinedProperties``

Object Category: Unknown


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Description``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Objtype``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Tk``
     - ``string``
   * - ``Valtype``
     - ``int32``

Result Properties
"""""""""""""""""

No result properties found.

UTMP
^^^^
Object Type: ``EnvironmentTemp``

Object Category: Reference data (referenced by other elements)


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Tk``
     - ``string``
   * - ``bz.Fk``
     - ``string``
   * - ``bz.Fktevt``
     - ``string``
   * - ``bz.Fkwttr``
     - ``string``
   * - ``bz.Indi``
     - ``int32``
   * - ``bz.Tu``
     - ``single``

Result Properties
"""""""""""""""""

No result properties found.

VARA
^^^^
Object Type: ``VARA_ColorScale``

Object Category: Table (rows: ``VARA_ROWS``) - create with :meth:`SIR3S_Model.InsertElement <sir3stoolkit.core.wrapper.SIR3S_Model.InsertElement>`, add rows with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``InVariant``
     - ``boolean``
   * - ``Lfdnr``
     - ``int32``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Showarrow``
     - ``int32``
   * - ``Tk``
     - ``string``

Result Properties
"""""""""""""""""

No result properties found.

VARA_ROWS
^^^^^^^^^
Object Type: ``VARA_ROWS_WidthOrScale``

Object Category: Table row of ``VARA`` - create with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Attype``
     - ``string``
   * - ``Colormid``
     - ``int32``
   * - ``Csvpfad``
     - ``string``
   * - ``Cwend``
     - ``single``
   * - ``Cwmode``
     - ``int32``
   * - ``Cwstart``
     - ``single``
   * - ``Cwtype``
     - ``int32``
   * - ``Fk``
     - ``string``
   * - ``Iabsvalue``
     - ``int32``
   * - ``Icsvcolid``
     - ``int32``
   * - ``Icsvcolval``
     - ``int32``
   * - ``Icsvidprop``
     - ``string``
   * - ``Iinvert``
     - ``int32``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Numcolor``
     - ``int32``
   * - ``Pk``
     - ``string``
   * - ``Prop``
     - ``string``
   * - ``Proptype``
     - ``int32``
   * - ``Reseletype``
     - ``string``
   * - ``Tk``
     - ``string``
   * - ``Valueconst``
     - ``single``
   * - ``Valueend``
     - ``single``
   * - ``Valuelb``
     - ``single``
   * - ``Valuestart``
     - ``single``
   * - ``Valueub``
     - ``single``

Result Properties
"""""""""""""""""

No result properties found.

VENT
^^^^
Object Type: ``Valve``

Object Category: Connecting element (two end nodes) - create with :meth:`SIR3S_Model.AddNewConnectingElement <sir3stoolkit.core.wrapper.SIR3S_Model.AddNewConnectingElement>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Angle``
     - ``double``
   * - ``Beschreibung``
     - ``string``
   * - ``Dn``
     - ``single``
   * - ``Fkcont``
     - ``string``
   * - ``Fkzep2``
     - ``string``
   * - ``GeometriesDiffer``
     - ``boolean``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Indhub``
     - ``int32``
   * - ``Indzeta``
     - ``int32``
   * - ``IndzetaKlartext``
     - ``string``
   * - ``Iplanung``
     - ``int32``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``PositionOfDescription``
     - ``int32``
   * - ``ShowDescription``
     - ``boolean``
   * - ``SymbolFactor``
     - ``double``
   * - ``Thub``
     - ``single``
   * - ``Thub1``
     - ``single``
   * - ``Thub2``
     - ``single``
   * - ``Tk``
     - ``string``
   * - ``Tpaus``
     - ``single``
   * - ``Tsig``
     - ``single``
   * - ``Typ``
     - ``int32``
   * - ``TypKlartext``
     - ``string``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``Zetag``
     - ``single``
   * - ``Zetaneg``
     - ``single``
   * - ``Zetapos``
     - ``single``
   * - ``bz.Fk``
     - ``string``
   * - ``bz.Fkphi1``
     - ``string``
   * - ``bz.IndPhiKonst``
     - ``int32``
   * - ``bz.Indphi``
     - ``int32``
   * - ``bz.IndphiKlartext``
     - ``string``
   * - ``bz.Phig``
     - ``single``
   * - ``bz.Phio``
     - ``single``
   * - ``bz.Phisoll``
     - ``single``
   * - ``bz.Tiv``
     - ``single``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``AUF``
     - ``Auffahren/Endlage Auf``
     - ``Opening/end position open (unsure translation)``
     - ``[]``
   * - ``AUFZU``
     - ``Ventil auf/zu``
     - ``Valve open/closed``
     - ``[]``
   * - ``DH``
     - ``Differenzdruckhöhe``
     - ``Differential pressure head``
     - ``[m]`` (model setting)
   * - ``DP``
     - ``Differenzdruck``
     - ``Differential pressure``
     - ``[bar]``
   * - ``DSI``
     - ``dynamische Stützkraft Knoten I``
     - ``Dynamic support force Node I``
     - ``[N|kN|MN]``
   * - ``DSK``
     - ``dynamische Stützkraft Knoten K``
     - ``Dynamic support force Node K``
     - ``[N|kN|MN]``
   * - ``FREIGABE``
     - ``Status Freigabe``
     - ``Enable status (unsure translation)``
     - ``[]``
   * - ``FS``
     - ``dynamische axiale Last``
     - ``Dynamic axial load``
     - ``[N|kN|MN]``
   * - ``HR``
     - ``Reibungsdruckverlusthöhe``
     - ``Friction head loss (unsure translation)``
     - ``[m]`` (model setting)
   * - ``IAKTIV``
     - ``Netztrennstatus``
     - ``Network separation status (unsure translation)``
     - ``[]``
   * - ``KV``
     - ``KV-Wert``
     - ``KV value``
     - ``[m3/h]``
   * - ``LAEUFT``
     - ``Öffnet oder schließt``
     - ``Opens or closes``
     - ``[]``
   * - ``M``
     - ``Massenstrom``
     - ``Mass flow``
     - ``[kg/s]``
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``OEFFNET``
     - ``Öffnet``
     - ``Opens``
     - ``[]``
   * - ``PHI``
     - ``Stellung``
     - ``Position``
     - ``[%]``
   * - ``PHI1``
     - ``Name Zeittabelle Stellung``
     - ``Name Time Table Position``
     - ``[3Sname]``
   * - ``PHR``
     - ``Reibungsdruckverlust/-druckverlusthöhe``
     - ``Friction pressure loss/head loss (unsure translation)``
     - ``[bar]`` (model setting)
   * - ``PR``
     - ``Reibungsdruckverlust``
     - ``Friction pressure loss``
     - ``[bar]``
   * - ``Q2``
     - ``Volumenstrom (altern. Einheit)``
     - ``Volume flow (altern. unit)``
     - (model setting)
   * - ``QM``
     - ``Durchfluss``
     - ``Flow rate``
     - ``[m3/h|t/h]`` (model setting)
   * - ``RHO``
     - ``Dichte``
     - ``Density``
     - ``[kg/m3]``
   * - ``SCHLIESST``
     - ``Schließt``
     - ``Closes``
     - ``[]``
   * - ``STOERUNG``
     - ``Ventilstörung``
     - ``Valve malfunction``
     - ``[]``
   * - ``V``
     - ``Strömungsgeschwindigkeit``
     - ``Flow velocity``
     - ``[m/s]``
   * - ``ZETA``
     - ``Verlustbeiwert``
     - ``Loss coefficient``
     - ``[]``
   * - ``ZU``
     - ``Zufahren/Endlage Zu``
     - ``Closing/end position closed (unsure translation)``
     - ``[]``

VERB
^^^^
Object Type: ``Demand``

Object Category: Element attached to another network element - create with :meth:`SIR3S_View.AddNewCustomer <sir3stoolkit.core.wrapper.SIR3S_View.AddNewCustomer>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``AenderungArt``
     - ``int32``
   * - ``AenderungDatum``
     - ``string``
   * - ``AenderungInfo``
     - ``string``
   * - ``Betriebsstatus``
     - ``int32``
   * - ``Betriebsstunden``
     - ``single``
   * - ``Dimension``
     - ``string``
   * - ``ErzeugungArt``
     - ``int32``
   * - ``ErzeugungInfo``
     - ``string``
   * - ``Fkhaus``
     - ``string``
   * - ``GeometriesDiffer``
     - ``boolean``
   * - ``Graphics``
     - ``hausverbgraf``
   * - ``Hausanlagenbauart``
     - ``string``
   * - ``Hausanlagentyp``
     - ``string``
   * - ``Hausnr``
     - ``int32``
   * - ``HausnrZus``
     - ``string``
   * - ``Heizleistung``
     - ``single``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Jahresarbeit``
     - ``single``
   * - ``Kuehlleistung``
     - ``single``
   * - ``KundenId``
     - ``string``
   * - ``Kundengruppe``
     - ``string``
   * - ``LaengeHal``
     - ``single``
   * - ``LaengeHauseinfuehrung``
     - ``single``
   * - ``MengenbegrHwd``
     - ``single``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Plz``
     - ``int32``
   * - ``Prl``
     - ``single``
   * - ``Pvl``
     - ``single``
   * - ``Qhm``
     - ``single``
   * - ``QhmaxFd``
     - ``single``
   * - ``QhmaxFh``
     - ``single``
   * - ``Rau``
     - ``single``
   * - ``Sonstige``
     - ``single``
   * - ``Spartentyp``
     - ``string``
   * - ``Tariftyp``
     - ``string``
   * - ``Tk``
     - ``string``
   * - ``Trs0``
     - ``single``
   * - ``Tvl0``
     - ``single``
   * - ``Verbrauch``
     - ``double``
   * - ``VerbrauchDatum``
     - ``string``
   * - ``ViewX``
     - ``double``
   * - ``ViewY``
     - ``double``
   * - ``Warmwasserleistung``
     - ``single``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``ZaehlerId``
     - ``string``
   * - ``Zeta``
     - ``single``
   * - ``Zkor``
     - ``single``
   * - ``bz.Fk``
     - ``string``

Result Properties
"""""""""""""""""

No result properties found.

VKNO
^^^^
Object Type: ``BlockConnectionNode``

Object Category: Container or block element


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Displaymode``
     - ``int32``
   * - ``Fkcont``
     - ``string``
   * - ``Fkknot``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Pointinsertx``
     - ``double``
   * - ``Pointinserty``
     - ``double``
   * - ``Posname``
     - ``int32``
   * - ``Showname``
     - ``int32``
   * - ``Symbolfact``
     - ``single``

Result Properties
"""""""""""""""""

No result properties found.

VRCT
^^^^
Object Type: ``VRCT_ViewRectangle``

Object Category: Unknown


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``InVariant``
     - ``boolean``
   * - ``Lfdnr``
     - ``int32``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``XLinks``
     - ``single``
   * - ``XRechts``
     - ``single``
   * - ``YOben``
     - ``single``
   * - ``YUnten``
     - ``single``

Result Properties
"""""""""""""""""

No result properties found.

WBLZ
^^^^
Object Type: ``WBLZ_ThermalBalance``

Object Category: Unknown


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Aktiv``
     - ``int32``
   * - ``Beschreibung``
     - ``string``
   * - ``Idim``
     - ``int32``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``ObjsString``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Tk``
     - ``string``
   * - ``Typ``
     - ``string``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``WES``
     - ``Einspeiseleistung``
     - ``Feed-in power``
     - ``[KW|MW]``
   * - ``WRAND``
     - ``Wärmestrom Gebietsrand``
     - ``Heat flow at the area boundary (unsure translation)``
     - ``[KW|MW]``
   * - ``WSPEI``
     - ``Gespeicherte Leistung Rohrnetz``
     - ``Stored power pipe network``
     - ``[KW|MW]``
   * - ``WSPEI_SP``
     - ``Gespeicherte Leistung Wärmespeicher``
     - ``Stored power heat storage``
     - ``[KW|MW]``
   * - ``WVB``
     - ``Verbrauchsleistung Istwert``
     - ``Consumption power actual value``
     - ``[KW|MW]``
   * - ``WVB_0``
     - ``Verbrauchsleistung Auslegung``
     - ``Consumption power design``
     - ``[KW|MW]``
   * - ``WVB_W``
     - ``Verbrauchsleistung Sollwert``
     - ``Consumption power target value``
     - ``[KW|MW]``
   * - ``WVB_XD``
     - ``Verbrauchsleistung Defizit``
     - ``Consumption power deficit``
     - ``[KW|MW]``
   * - ``WVERL``
     - ``Verlustleistung Rohrnetz``
     - ``Power loss pipe network``
     - ``[KW|MW]``
   * - ``WWU``
     - ``Wärmestrom Wärmeübertrager``
     - ``Heat flow heat exchanger``
     - ``[KW|MW]``

WEVT
^^^^
Object Type: ``ThermalOutputTable``

Object Category: Table (rows: ``WEVT_ROWT``) - create with :meth:`SIR3S_Model.InsertElement <sir3stoolkit.core.wrapper.SIR3S_Model.InsertElement>`, add rows with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Beschreibung``
     - ``string``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Intpol``
     - ``int32``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Zeitoption``
     - ``int32``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``W``
     - ``Tabellensollwert Wärmeleistung``
     - ``Table setpoint heat output``
     - ``[kW]``

WEVT_ROWT
^^^^^^^^^
Object Type: ``ThermalOutputTable_Row``

Object Category: Table row of ``WEVT`` - create with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Fk``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``W``
     - ``single``
   * - ``Zeit``
     - ``single``
   * - ``Zeitstempel``
     - ``string``

Result Properties
"""""""""""""""""

No result properties found.

WIND
^^^^
Object Type: ``AirVessel``

Object Category: Bypass element (one end node) - create with :meth:`SIR3S_Model.AddNewBypassElement <sir3stoolkit.core.wrapper.SIR3S_Model.AddNewBypassElement>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``A``
     - ``single``
   * - ``Angle``
     - ``double``
   * - ``Beschreibung``
     - ``string``
   * - ``Dn``
     - ``single``
   * - ``Fkatab``
     - ``string``
   * - ``Fkcont``
     - ``string``
   * - ``Fkfstf``
     - ``string``
   * - ``GeometriesDiffer``
     - ``boolean``
   * - ``Hb``
     - ``single``
   * - ``Ibla``
     - ``int32``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Indatab``
     - ``int32``
   * - ``Iplanung``
     - ``int32``
   * - ``Knotk``
     - ``string``
   * - ``Name``
     - ``string``
   * - ``Pg0``
     - ``single``
   * - ``Pk``
     - ``string``
   * - ``Rgas``
     - ``single``
   * - ``Rpoly``
     - ``single``
   * - ``SymbolFactor``
     - ``double``
   * - ``SymbolGraf``
     - ``symbol1c_graf``
   * - ``Tgas``
     - ``single``
   * - ``Tk``
     - ``string``
   * - ``Vg0``
     - ``single``
   * - ``Xkor``
     - ``double``
   * - ``Ykor``
     - ``double``
   * - ``Zetaneg``
     - ``single``
   * - ``Zetapos``
     - ``single``
   * - ``Zkor``
     - ``single``
   * - ``bz.Fk``
     - ``string``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``HLUFT``
     - ``Druckhöhe im Gasvolumen``
     - ``Pressure head in the gas volume``
     - ``[mNN]`` (model setting)
   * - ``IAKTIV``
     - ``Netztrennstatus``
     - ``Network separation status (unsure translation)``
     - ``[]``
   * - ``M``
     - ``Massenstrom``
     - ``Mass flow``
     - ``[kg/s]``
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``PLUFT``
     - ``Druck im Gasvolumen``
     - ``Pressure in the gas volume``
     - ``[bar,a]``
   * - ``QM``
     - ``Durchfluss``
     - ``Flow rate``
     - ``[m3/h|t/h]`` (model setting)
   * - ``RHO``
     - ``Dichte``
     - ``Density``
     - ``[kg/m3]``
   * - ``T``
     - ``Fluidtemperatur``
     - ``Fluid temperature``
     - ``[°C]``
   * - ``V``
     - ``Strömungsgeschwindigkeit``
     - ``Flow velocity``
     - ``[m/s]``
   * - ``VOL``
     - ``Wasservolumen``
     - ``Water volume``
     - ``[m3]``
   * - ``VOLDA``
     - ``Dampfvolumen``
     - ``Steam volume``
     - ``[m3]``
   * - ``VOLGAS``
     - ``Gasvolumen``
     - ``Gas volume``
     - ``[m3]``
   * - ``WALTER``
     - ``Wasseralter``
     - ``Water age``
     - ``[h]``
   * - ``WST``
     - ``Wasserstand``
     - ``Water level``
     - ``[m]``

WTTR
^^^^
Object Type: ``WeatherDataTable``

Object Category: Table (rows: ``WTTR_ROWT``) - create with :meth:`SIR3S_Model.InsertElement <sir3stoolkit.core.wrapper.SIR3S_Model.InsertElement>`, add rows with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Albedo``
     - ``single``
   * - ``Beschreibung``
     - ``string``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Intpol``
     - ``int32``
   * - ``Lat``
     - ``single``
   * - ``Lon``
     - ``single``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Stdlon``
     - ``single``
   * - ``Zeitoption``
     - ``int32``

Result Properties
"""""""""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Description
     - Description (English)
     - Standard Physical Unit
   * - ``GDIFF``
     - ``Diffusstrahlung``
     - ``Diffuse radiation``
     - ``[W/m²]``
   * - ``GGLOB``
     - ``Globalstrahlung``
     - ``Global radiation``
     - ``[W/m²]``
   * - ``MAINELEMENT``
     - 
     - 
     - 
   * - ``TEMP``
     - ``Lufttemperatur``
     - ``Air temperature``
     - ``[°C]``
   * - ``WIND``
     - ``Windgeschwindigkeit``
     - ``Wind speed``
     - ``[m/s]``

WTTR_ROWT
^^^^^^^^^
Object Type: ``WeatherDataTable_Row``

Object Category: Table row of ``WTTR`` - create with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Fk``
     - ``string``
   * - ``Gdiff``
     - ``single``
   * - ``Gglob``
     - ``single``
   * - ``InVariant``
     - ``boolean``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Temp``
     - ``single``
   * - ``Wind``
     - ``single``
   * - ``Zeit``
     - ``single``
   * - ``Zeitstempel``
     - ``string``

Result Properties
"""""""""""""""""

No result properties found.

ZEP1
^^^^
Object Type: ``RegulatorsTable``

Object Category: Table (rows: ``ZEP1_ROWS``) - create with :meth:`SIR3S_Model.InsertElement <sir3stoolkit.core.wrapper.SIR3S_Model.InsertElement>`, add rows with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Beschreibung``
     - ``string``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Kvbzg``
     - ``single``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Tk``
     - ``string``
   * - ``Typ``
     - ``int32``
   * - ``Zeitoption``
     - ``int32``

Result Properties
"""""""""""""""""

No result properties found.

ZEP1_ROWS
^^^^^^^^^
Object Type: ``RegulatorsTable_Row``

Object Category: Table row of ``ZEP1`` - create with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Fk``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Kvrel``
     - ``single``
   * - ``Name``
     - ``string``
   * - ``Phi``
     - ``single``
   * - ``Pk``
     - ``string``
   * - ``Zeta``
     - ``single``

Result Properties
"""""""""""""""""

No result properties found.

ZEP2
^^^^
Object Type: ``CharacteristicLossTable``

Object Category: Table (rows: ``ZEP2_ROWS``) - create with :meth:`SIR3S_Model.InsertElement <sir3stoolkit.core.wrapper.SIR3S_Model.InsertElement>`, add rows with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Beschreibung``
     - ``string``
   * - ``Idreferenz``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Kvbzg``
     - ``single``
   * - ``Name``
     - ``string``
   * - ``Pk``
     - ``string``
   * - ``Tk``
     - ``string``
   * - ``Typ``
     - ``int32``
   * - ``Zeitoption``
     - ``int32``

Result Properties
"""""""""""""""""

No result properties found.

ZEP2_ROWS
^^^^^^^^^
Object Type: ``CharacteristicLossTable_Row``

Object Category: Table row of ``ZEP2`` - create with :meth:`SIR3S_Model.AddTableRow <sir3stoolkit.core.wrapper.SIR3S_Model.AddTableRow>`


Properties
""""""""""

.. list-table::
   :header-rows: 1

   * - Name
     - Value Types
   * - ``Fk``
     - ``string``
   * - ``InVariant``
     - ``boolean``
   * - ``Kvrelneg``
     - ``single``
   * - ``Kvrelpos``
     - ``single``
   * - ``Name``
     - ``string``
   * - ``Phi``
     - ``single``
   * - ``Pk``
     - ``string``
   * - ``Zetaneg``
     - ``single``
   * - ``Zetapos``
     - ``single``

Result Properties
"""""""""""""""""

No result properties found.

