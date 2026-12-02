
Tutorials
=========

Here, you will find a variety of tutorials.

Before proceeding, ensure that the SIR 3S Toolkit is properly installed (see :ref:`Installation <installing-toolkit-label>`). 

These tutorials are designed to introduce new users to the basic functionalities of the SIR 3S Toolkit. 

.. _tutorials-download-label:

Getting the tutorials
~~~~~~~~~~~~~~~~~~~~~

Each tutorial is a Jupyter notebook that comes with the SIR 3S models it uses. To run them, download them into a folder of your choice:

.. code-block:: bash

   python -m sir3stoolkit tutorials C:\Users\me\sir3stoolkit_tutorials

This downloads the tutorials of your installed sir3stoolkit version from its GitHub release and unpacks them into ``SIR3S_Model\TutorialNNN_Assets`` (tutorials 0 - 49) and ``SIR3S_Model_Mantle\TutorialNNN_Assets`` (tutorials 50 - 99); ``--only core`` or ``--only mantle`` downloads one group. Run the notebooks from there - they change their models and write calculation results next to them. If you have stored your SirGraf folder with ``wrapper.Write_SirGraf_Config_Path()`` (see Tutorial 0), it is set in the notebooks (``SIR3S_SIRGRAF_DIR``); otherwise pass it with ``--sirgraf-dir`` or set it in each notebook. Files that already exist are kept unless you add ``--overwrite``. Available from version 90.15.27 on.

.. _Ttu1-49:

SIR3S_Model()
~~~~~~~~~~~~~

The SIR3S_Model() class implements basic functionalities regarding interactions between Python and a SIR 3S model.

.. _Ttu000:

.. rubric:: :doc:`tutorials/SIR3S_Model/Tutorial000_Assets/ToolkitTutorial000`

This tutorial demonstrates how to import the SIR 3S Toolkit and initialize instances of its classes.

.. _Ttu001:

.. rubric:: :doc:`tutorials/SIR3S_Model/Tutorial001_Assets/ToolkitTutorial001`

This tutorial demonstrates how to create new SIR 3S models or open already existing ones.

.. _Ttu002:

.. rubric:: :doc:`tutorials/SIR3S_Model/Tutorial002_Assets/ToolkitTutorial002`

This tutorial demonstrates how to get and set values of objects based on their topological key (tk).

.. _Ttu003:

.. rubric:: :doc:`tutorials/SIR3S_Model/Tutorial003_Assets/ToolkitTutorial003`

This tutorial demonstrates how to execute calculations and access their results.

.. _Ttu004:

.. rubric:: :doc:`tutorials/SIR3S_Model/Tutorial004_Assets/ToolkitTutorial004`

This Tutorial demonstrates how to change SIR 3S models by grouping changes into Transactions/EditSessions.

.. _Ttu005:

.. rubric:: :doc:`tutorials/SIR3S_Model/Tutorial005_Assets/ToolkitTutorial005`

This Tutorial demonstrates how new elements such as nodes, pipes, tanks, valves, etc. can be inserted into a SIR 3S model and connected.

.. _Ttu006:

.. rubric:: :doc:`tutorials/SIR3S_Model/Tutorial006_Assets/ToolkitTutorial006`

This Tutorial demonstrates how to view SIR 3S tables in python and add rows to them. For time tables some more advanced features are available: :doc:`Tutorial 54 <tutorials/SIR3S_Model_Mantle/Tutorial054_Assets/ToolkitTutorial054>`

.. _Ttu007:

.. rubric:: :doc:`tutorials/SIR3S_Model/Tutorial007_Assets/ToolkitTutorial007`

This Tutorial demonstrates how to obtain the tks of objects that are part of a Group (Layer) and to change which objects are part of which groups.

.. _Ttu008:

.. rubric:: :doc:`tutorials/SIR3S_Model/Tutorial008_Assets/ToolkitTutorial008`

This Tutorial demonstrates miscellaneous functions of the SIR3S_Model() class that cannot be assigned to one of the previous Tutorial topics. Including: GetHydraulicProfileObjectString(), GetCourseOfHydraulicProfile(), SetLogFilePath(), Set_Raise_On_Error(), EnableOrDisableOutputComments(), AllowSirMessageBox()

.. _Ttu009:

.. rubric:: :doc:`tutorials/SIR3S_Model/Tutorial009_Assets/ToolkitTutorial009`

This Tutorial demonstrates how to perform a model validation, checking a model for irregularities in modeling such as missing references of connecting elements to nodes.

.. _Ttu010:

.. rubric:: :doc:`tutorials/SIR3S_Model/Tutorial010_Assets/ToolkitTutorial010`

This tutorial demonstrates how to change the calculation type, time frame, thermal settings, and working directory. In addition the manual editing of the XML-Calculation file will be demonstrated. This allows to configure different calculations for one model and seperate them into different directories.

.. toctree::
   :hidden:

   tutorials/SIR3S_Model/Tutorial000_Assets/ToolkitTutorial000
   tutorials/SIR3S_Model/Tutorial001_Assets/ToolkitTutorial001
   tutorials/SIR3S_Model/Tutorial002_Assets/ToolkitTutorial002
   tutorials/SIR3S_Model/Tutorial003_Assets/ToolkitTutorial003
   tutorials/SIR3S_Model/Tutorial004_Assets/ToolkitTutorial004
   tutorials/SIR3S_Model/Tutorial005_Assets/ToolkitTutorial005
   tutorials/SIR3S_Model/Tutorial006_Assets/ToolkitTutorial006
   tutorials/SIR3S_Model/Tutorial007_Assets/ToolkitTutorial007
   tutorials/SIR3S_Model/Tutorial008_Assets/ToolkitTutorial008
   tutorials/SIR3S_Model/Tutorial009_Assets/ToolkitTutorial009
   tutorials/SIR3S_Model/Tutorial010_Assets/ToolkitTutorial010

.. _Ttu50-99:

.. image:: _static/images/Toolkit_structure_core_mantle.png
   :alt: Toolkit Structure
   :align: right
   :width: 150px

SIR3S_Model_Mantle()
~~~~~~~~~~~~~~~~~~~~

SIR3S_Model_Mantle() is a collector class that extends the SIR3S_Model() class.

Most of these tutorials use *Network 3*, a fictional district heating network built from scratch with the SIR 3S Toolkit by `Network3.py <https://github.com/3SConsult/sir3stoolkit/blob/main/docs/source/networks/Network3.py>`_; it comes with the tutorials (see :ref:`Getting the tutorials <tutorials-download-label>`).

.. _Ttu050:

.. rubric:: :doc:`tutorials/SIR3S_Model_Mantle/Tutorial050_Assets/ToolkitTutorial050`

This Example demonstrates how to instantiate the SIR3S_Model_Mantle() class and its subclasses.

.. _Ttu051:

.. rubric:: :doc:`tutorials/SIR3S_Model_Mantle/Tutorial051_Assets/ToolkitTutorial051`

This Example demonstrates the capabilities of the class SIR3S_Model_Dataframes that extends SIR3S_Model be abilities to work directley with pandas dataframes. It is shown how to create dataframes containing information about elements such as Nodes, Pipes, etc. existing in a SIR 3S Model. The methods presented are manual, user-defined and detailed. It also shows how to look up an element type - its properties, result properties with standard units, category and how to create it. For creating more general dataframes with less input necessary, see :doc:`Tutorial 52 <tutorials/SIR3S_Model_Mantle/Tutorial052_Assets/ToolkitTutorial052>`.

.. _Ttu052:

.. rubric:: :doc:`tutorials/SIR3S_Model_Mantle/Tutorial052_Assets/ToolkitTutorial052`

This Example demonstrates the capabilities of the class SIR3S_Model_Dataframes that extends SIR3S_Model be abilities to work directley with pandas dataframes. It is shown how to create dataframes containing information about elements such as Nodes, Pipes, etc. existing in a SIR 3S Model. The methods presented are not user-defined and neither efficient, but get you the most important information quickly. For more detailed methods of creating dataframes, see :doc:`Tutorial 51 <tutorials/SIR3S_Model_Mantle/Tutorial051_Assets/ToolkitTutorial051>`.

.. _Ttu053:

.. rubric:: :doc:`tutorials/SIR3S_Model_Mantle/Tutorial053_Assets/ToolkitTutorial053`

This Example demonstrates the capabilities of the class SIR3S_Model_Dataframes that extends SIR3S_Model be abilities to work directley with pandas dataframes. It is shown how to create dataframes containing information that does not concern individual elements types such as Nodes, Pipes, etc. but instead concerning more abstract SIR 3S data such as longitudinal sections or concatenations of multiple element types like edges.

.. _Ttu054:

.. rubric:: :doc:`tutorials/SIR3S_Model_Mantle/Tutorial054_Assets/ToolkitTutorial054`

This example demonstrates how view, create, delete and edit measured variable tables (Sollwerttabellen) with pandas dataframes as python representation. The shown operations work for other time table types (["VarPressureTable", "VarFlowTable", "ValveLiftTable", "PumpSpeedTable", "MeasuredVariableTable", "LoadFactorTable", "ThermalOutputTable", "TemperatureTable"].) as well.

.. _Ttu055:

.. rubric:: :doc:`tutorials/SIR3S_Model_Mantle/Tutorial055_Assets/ToolkitTutorial055`

The Tutorial demonstrates how to execute calculations for the same model in adjusted valve states and view the individual results.

.. _Ttu056:

.. rubric:: :doc:`tutorials/SIR3S_Model_Mantle/Tutorial056_Assets/ToolkitTutorial056`

The Tutorial demonstrates how to view nominal diameter tables (Nennweitentabellen) and include their data in df_pipes.

.. _Ttu057:

.. rubric:: :doc:`tutorials/SIR3S_Model_Mantle/Tutorial057_Assets/ToolkitTutorial057`

This example demonstrates how to read calculation results quickly with generate_element_results_dataframe(bulk=True): instead of one Toolkit API call per value, the values are read directly from the result files (.MX1/.MX2/.MXS). It covers the bulk read and its memory limits, the two formats for interior-point results (str and multiindex) and how to merge them with model data, and output factors: which result file is read, how to check its contents with get_result_file_properties(), and how to read the time-curve data of the small output factor directly.

.. _Ttu061:

.. rubric:: :doc:`tutorials/SIR3S_Model_Mantle/Tutorial061_Assets/ToolkitTutorial061`

This Tutorial demonstrates how to create a nx-Graph from a SIR 3S model.

.. _Ttu062:

.. rubric:: :doc:`tutorials/SIR3S_Model_Mantle/Tutorial062_Assets/ToolkitTutorial062`

This Tutorial demonstrates how to create a pandapipes model from a SIR 3S model.

.. _Ttu071:

.. rubric:: :doc:`tutorials/SIR3S_Model_Mantle/Tutorial071_Assets/ToolkitTutorial071`

This Tutorial demonstrates how to plot time curves.

.. _Ttu072:

.. rubric:: :doc:`tutorials/SIR3S_Model_Mantle/Tutorial072_Assets/ToolkitTutorial072`

This Tutorial demonstrates how to plot time curves. WORK IN PROGRESS

.. _Ttu073:

.. rubric:: :doc:`tutorials/SIR3S_Model_Mantle/Tutorial073_Assets/ToolkitTutorial073`

This example demonstrates how to plot network color depictions (ncd).

.. _Ttu081:

.. rubric:: :doc:`tutorials/SIR3S_Model_Mantle/Tutorial081_Assets/ToolkitTutorial081`

This example demonstrates how add, remove, set elements to groups.

.. toctree::
   :hidden:

   tutorials/SIR3S_Model_Mantle/Tutorial050_Assets/ToolkitTutorial050
   tutorials/SIR3S_Model_Mantle/Tutorial051_Assets/ToolkitTutorial051
   tutorials/SIR3S_Model_Mantle/Tutorial052_Assets/ToolkitTutorial052
   tutorials/SIR3S_Model_Mantle/Tutorial053_Assets/ToolkitTutorial053
   tutorials/SIR3S_Model_Mantle/Tutorial054_Assets/ToolkitTutorial054
   tutorials/SIR3S_Model_Mantle/Tutorial055_Assets/ToolkitTutorial055
   tutorials/SIR3S_Model_Mantle/Tutorial056_Assets/ToolkitTutorial056
   tutorials/SIR3S_Model_Mantle/Tutorial057_Assets/ToolkitTutorial057
   tutorials/SIR3S_Model_Mantle/Tutorial061_Assets/ToolkitTutorial061
   tutorials/SIR3S_Model_Mantle/Tutorial062_Assets/ToolkitTutorial062
   tutorials/SIR3S_Model_Mantle/Tutorial071_Assets/ToolkitTutorial071
   tutorials/SIR3S_Model_Mantle/Tutorial072_Assets/ToolkitTutorial072
   tutorials/SIR3S_Model_Mantle/Tutorial073_Assets/ToolkitTutorial073
   tutorials/SIR3S_Model_Mantle/Tutorial081_Assets/ToolkitTutorial081

..
   Examples
   --------

   These examples are intended for users who are already familiar with the basic functionality of the SIR 3S Toolkit and demonstrate how to apply it to real-world scenarios.

   Each example is available for both **viewing** and **downloading** as an `.ipynb` file. 

   .. _Tex1:

   Example 1: Shape Import
   ~~~~~~~~~~~~~~~~~~~~~~~

   This Example demonstrates how to create a connected topological network of nodes and pipes in SIR 3S via the SIR 3S Toolkit based on shapefile data. The data used comes from 'SIR 3S\Modelle\Beispiele\Wasser\Manual\Projektdaten\01 Shape-Dateien'.

   View: `Notebook <examples/Toolkit_Example001.html>`_ | Download: :download:`Notebook <examples/Toolkit_Example001.ipynb>`.

   .. _Tex2:

   .. Example 2: Iterate over SIR 3S calculations

   .. _TexX:

   Example X: Template
   ~~~~~~~~~~~~~~~~~~~

   .. admonition:: Contributor Template

      This is not a user-facing example but a template intended for contributors to create their own example.

   View: `Notebook <examples/Toolkit_ExampleX.html>`_ | Download: :download:`Notebook <examples/Toolkit_ExampleX.ipynb>`.

..
   Networks
   --------

   The networks are examples of SIR 3S model topologies.

   Each network is available for **previewing** and **downloading** as an `.py` file. You can open and run it using the Python Console in SIR 3S.

   .. _Tnw1:

   Network 1
   ^^^^^^^^^

   You can view the code below

   .. toggle::

      .. literalinclude:: Networks/Network1.py
         :language: python
         :linenos:

   You can download the Network file :download:`here <Networks/Network1.py>`.
