# OneScience-Group/UMA

## Resumen

UMA (Universal Materials Interaction Model) es un potencial interatómico universal basado en aprendizaje automático, desarrollado por OneScience-Group, que predice energías y fuerzas de estructuras atómicas para materiales y sistemas catalíticos. Se apoya en una red neuronal de grafos equivariante entrenada sobre múltiples conjuntos de datos del dominio de la ciencia de materiales, incluyendo OC20, OC22, OC25, OMat, OMOL, ODAC y OMC.

El modelo aborda el problema de la simulación atomística de alta fidelidad a un coste computacional muy inferior al de los métodos de primeros principios (DFT), permitiendo relajación de estructuras, dinámica molecular y modelado de adsorción catalítica. Es relevante para flujos de trabajo AI4S (inteligencia artificial para la ciencia) que requieren explorar grandes espacios configuracionales de catalizadores, materiales inorgánicos, moléculas, polímeros, MOFs y cristales moleculares.

El repositorio de Hugging Face es fundamentalmente un paquete de entrenamiento y ajuste fino: no incluye los pesos preentrenados de forma directa (la carga está pendiente), sino los scripts de conversión de datos, configuración y entrenamiento para adaptar checkpoints de UMA (por ejemplo, `uma-s-1p1_converted.pt` procedente del repositorio oficial fairchem de Meta) a las distintas tareas. La licencia es MIT y el idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de grafos equivariante (equivariant graph neural network) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre estructuras atómicas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch); fichero de base rotacional `weight/Jd.pt`; checkpoints UMA convertidos (p. ej. `uma-s-1p1_converted.pt`) |

## Arquitectura y entrenamiento

UMA emplea una arquitectura de red neuronal de grafos equivariante, adecuada para representar sistemas atómicos respetando las simetrías de rotación y traslación propias de la física molecular. El modelo predice energías y fuerzas de forma consistente (potencial conservativo, según el nombre del fichero de configuración `uma_conserving_data_task_energy_force.yaml`), lo que permite su uso en relajación estructural y dinámica molecular.

El entrenamiento se realiza sobre múltiples conjuntos de datos del ecosistema Open Molecules, entre ellos OC20 (catálisis), OC22 (catálisis de óxidos), OC25 ((electro)catálisis), OMat (materiales inorgánicos), OMOL (moléculas y polímeros), ODAC (MOFs) y OMC (cristales moleculares). El flujo de trabajo incluye la conversión de datos `.extxyz` a formato ASE-LMDB mediante `scripts/create_uma_finetune_dataset.py`, que además calcula `elem_refs` y `normalizer_rmsd`. No se especifican en la información disponible el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF/DPO (no aplicables a este tipo de modelo).

## Capacidades

- Predicción de energías y fuerzas de estructuras atómicas.
- Relajación y optimización de estructuras cristalinas y de sistemas de adsorción.
- Dinámica molecular de sistemas moleculares.
- Ajuste fino específico por tarea: OC20, OC22 (solo 1P2), OC25 (solo 1P2), OMat, OMOL, ODAC y OMC.
- Modelado de adsorción catalítica y superficies catalíticas.
- Manejo de materiales inorgánicos, moléculas, polímeros, MOFs y cristales moleculares.
- Conversión de estructuras legibles por ASE a datos de ajuste fino de UMA.
- Comprobación previa de entrenamiento (preflight): validación de configuraciones, rutas de datos, scripts de ejecución y ubicaciones de checkpoints.
- No dispone de tool calling, capacidades de agente ni razonamiento multi-paso en el sentido de los modelos de lenguaje; su ámbito es la simulación atomística.

## Casos de uso

- Ajuste fino en catálisis OC20: se descargan los datos con `hf download OneScience-Group/oc20 --repo-type dataset`, se convierten a ASE-LMDB y se entrena con la configuración estándar para reproducir o adaptar el potencial a un subconjunto de sistemas de adsorción.
- Ajuste fino en catálisis de óxidos OC22: se reutiliza el mismo flujo cambiando `--uma-task oc22` (solo 1P2), útil para estudiar superficies de óxidos en reacciones catalíticas.
- Ajuste fino en (electro)catálisis OC25: permite adaptar el potencial a entornos electroquímicos (solo 1P2), relevante para reacciones de transferencia de carga en superficies.
- Modelado de materiales inorgánicos con OMat: entrenamiento sobre estructuras inorgánicas para predecir energías y fuerzas en fases cristalinas y defectos.
- Simulación de moléculas y polímeros con OMOL: ajuste fino para dinámica molecular de sistemas orgánicos, útil en el estudio de conformaciones y estabilidad.
- Modelado de MOFs con ODAC: adaptación del potencial a estructuras metal-orgánicas porosas, relevantes en captura de gases y catálisis heterogénea.
- Estudio de cristales moleculares con OMC: ajuste fino para predecir propiedades de empaquetamiento y estabilidad de cristales orgánicos.
- Migración de datos personalizados: conversión de estructuras legibles por ASE a datos de ajuste fino de UMA y sustitución de rutas de entrenamiento y validación para dominios propios.
- Referencia para inferencia: adaptación de los ejemplos de `inference/` para relajación de cristales, relajación de sistemas de adsorción o dinámica molecular de moléculas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Se recomienda GPU o DCU para el ajuste fino; la CPU solo es adecuada para comprobar configuraciones y rutas de datos, no para entrenamiento de producción.
- Usuarios de DCU deben instalar DTK previamente (se recomienda DTK 25.04.2 o superior, o la versión recomendada por OneScience para el clúster actual).
- Entorno GPU: Python 3.11 con `libstdcxx-ng=12`, `libgcc-ng=12`, `gcc_linux-64=12` y `gxx_linux-64=12`; instalación mediante `pip install onescience[matchem-gpu]`.
- Entorno DCU: `pip install onescience[matchem-dcu]`.
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible (la documentación no especifica modelos concretos como A100, H100 o RTX 4090).
- Latencia y throughput estimados: no disponible.
- Opciones de despliegue: scripts de entrenamiento e inferencia incluidos en el paquete (`demo/run.sh`, `inference/`), con detección automática de `weight/Jd.pt` y la variable `ONESCIENCE_UMA_JD_PATH`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. UMA se enmarca en la familia de potenciales interatómicos universales del ecosistema fairchem (Meta), pero no se ofrecen cifras comparativas verificables.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UMA (OneScience-Group) | no disponible | no aplica | no disponible | MIT | Hugging Face (paquete de entrenamiento; pesos pendientes de subida) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no incluye los pesos preentrenados de forma directa: es necesario descargar un checkpoint de UMA (por ejemplo, `uma-s-1p1_converted.pt`) desde el repositorio oficial fairchem y convertirlo; la subida de pesos está pendiente.
- Las tareas OC22 y OC25 solo admiten la configuración 1P2.
- Los datos de entrenamiento no se incluyen en el repositorio; deben descargarse por separado y convertirse a ASE-LMDB.
- El modelo está orientado a simulación atomística, no a generación de texto ni a tareas de lenguaje natural; el idioma declarado (inglés) se refiere a la documentación.
- No se dispone de información sobre sesgos, tasas de alucinación o limitaciones de contexto en el sentido habitual de los modelos de lenguaje; en su dominio, el riesgo principal es la extrapolación fuera de la distribución de los datos de entrenamiento (composiciones, elementos o configuraciones no representadas).
- La licencia MIT permite uso comercial, pero debe verificarse la licencia de los checkpoints de fairchem que se utilicen como base.
- El uso en producción requiere GPU o DCU; la CPU no se recomienda para entrenamiento.
- El repositorio tiene un tamaño de 0.0 GB y pocas descargas (45), lo que sugiere un proyecto reciente y con poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OneScience-Group/UMA
- Dataset OC20: https://huggingface.co/datasets/OneScience-Group/oc20
- Repositorio oficial fairchem: https://github.com/facebookresearch/fairchem
- Entorno OneCode (programación AI4S): https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
