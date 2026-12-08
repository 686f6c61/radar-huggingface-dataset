# OneScience-Group/MACE

## Resumen

MACE es un potencial interatómico de aprendizaje automático (machine-learning interatomic potential, MLIP) desarrollado originalmente por el grupo ACEsuit y empaquetado en el repositorio OneScience-Group/MACE como ejemplo de la categoría MatChem de la plataforma OneScience. Se basa en una red neuronal de grafos E(3)-equivariante con message passing de orden superior, y su función es predecir la energía y las fuerzas de estructuras atómicas para simulaciones de dinámica molecular y cálculo de materiales con precisión cercana a la de métodos de primeros principios (DFT) pero a un coste computacional mucho menor.

El repositorio publicado en Hugging Face no contiene pesos entrenados: es un paquete de formación (training package) con scripts, configuraciones YAML y utilidades para entrenar modelos MACE sobre datos en formato HDF5/XYZ. Incluye configuraciones de ejemplo para los conjuntos de datos DMC, ANI1x, water y nanotube, y soporta entrenamiento en GPU y en aceleradores DCU (arquitectura china) mediante el stack DTK.

Es relevante para investigadores en ciencia de materiales computacional que quieran reproducir el pipeline de entrenamiento de MACE dentro del ecosistema OneScience, incluyendo entrenamiento distribuido multi-GPU/multi-nodo, validación durante el entrenamiento y comprobaciones de conectividad del entorno. No es un modelo de lenguaje: no genera texto, no tiene ventana de contexto en el sentido de los LLM y no soporta tool calling ni razonamiento multi-paso.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de grafos E(3)-equivariante con message passing de orden superior (MACE) |
| Parametros totales | no disponible (depende de la configuración de entrenamiento; el repositorio no incluye pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; el equivalente es el radio de corte de los grafos atómicos, no especificado en la información disponible) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones para MLIP en este repositorio) |
| Idiomas soportados | en (documentación y configuración en inglés; el modelo en sí opera sobre estructuras atómicas, no sobre texto) |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio no incluye pesos; los datos de entrenamiento se leen en HDF5/XYZ) |

## Arquitectura y entrenamiento

MACE emplea una arquitectura de red neuronal de grafos equivariante al grupo E(3) (rotaciones, traslaciones e inversión en el espacio 3D), con capas de message passing de orden superior que incorporan características de muchos cuerpos. Esta construcción permite alcanzar errores de energía y fuerza comparables a los de potenciales de referencia DFT con un coste de inferencia muy inferior al de la simulación ab initio. El repositorio OneScience proporciona la infraestructura de entrenamiento: lectura de datos HDF5/XYZ, configuraciones YAML, cálculo de estadísticas del dataset, validación con métricas de error de energía y fuerza, y soporte de entrenamiento distribuido con `torchrun` y SLURM.

Los datos de entrenamiento no se incluyen en el repositorio; el usuario debe descargarlos por separado. Las configuraciones de ejemplo cubren los conjuntos DMC, ANI1x, water y nanotube, alojados en la organización OneScience-Group de Hugging Face. No se especifican en la información disponible el número de tokens (no aplica), la composición exacta de los datasets ni si se emplearon técnicas de refinamiento tipo RLHF/DPO (no aplicables a MLIP). Tampoco se documentan innovaciones como decodificación especulativa o atención lineal, que no tienen sentido en este dominio.

## Capacidades

- Predicción de energía y fuerzas de estructuras atómicas de moléculas y materiales.
- Optimización de estructuras (structure optimization) a partir del potencial aprendido.
- Entrenamiento de potenciales interatómicos a partir de datos HDF5/XYZ con configuración estándar.
- Comprobación previa (preflight) de entrenamiento distribuido multi-GPU y multi-nodo, verificando rutas de datos y coherencia de estadísticas.
- Evaluación en conjunto de validación con métricas de error de energía y fuerza durante el entrenamiento.
- Migración de configuraciones existentes a datos HDF5/XYZ propios y a ficheros de estadísticas personalizados.
- Comprobación de conectividad del entorno OneScience MatChem, incluyendo PyYAML, h5py y legibilidad de los datos.
- Soporte de ejecución en GPU y en aceleradores DCU con DTK 25.04.2 o superior.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües en el sentido de los modelos de lenguaje.

## Casos de uso

- Entrenamiento de potenciales interatómicos para un sistema concreto: partiendo de datos HDF5/XYZ propios, se ajusta una configuración YAML y se lanza el entrenamiento con `scripts/demo/run.sh`, obteniendo un potencial específico para ese material o molécula.
- Simulación de dinámica molecular acelerada: el potencial entrenado sustituye a la evaluación DFT en cada paso de integración, reduciendo el coste de simulaciones de agua, nanotubos o moléculas orgánicas en varios órdenes de magnitud.
- Cribado de materiales: se entrena un potencial sobre un dataset representativo y se usa para relajar y evaluar energías de muchas estructuras candidatas antes de validar las más prometedoras con DFT.
- Puesta a punto de entrenamiento distribuido: el script de preflight verifica rutas de datos, estadísticas y ajustes multi-GPU/multi-nodo antes de lanzar trabajos largos en clúster, evitando fallos costosos.
- Reproducción de resultados de la literatura MACE: las configuraciones de ejemplo para DMC, ANI1x, water y nanotube permiten reproducir pipelines de referencia y comparar métricas de error de energía y fuerza.
- Integración en flujos de trabajo de ciencia de materiales con SLURM: el soporte de `--submit` permite encolar entrenamientos en clústeres HPC con gestión de trabajos estándar.
- Evaluación comparativa de datasets: la migración de configuraciones a datos propios facilita comparar el rendimiento de un mismo esquema MACE sobre distintos conjuntos de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye pesos entrenados ni tablas de métricas; solo describe que durante el entrenamiento se reportan métricas de error de energía y fuerza sobre el conjunto de validación, sin valores concretos.

## Requisitos de hardware

- Se recomienda GPU o DCU para el entrenamiento; la CPU solo es adecuada para comprobaciones de importación y tests de conectividad con configuraciones pequeñas.
- Los usuarios de DCU deben instalar DTK 25.04.2 o superior (o la versión recomendada por OneScience para su clúster).
- El repositorio documenta ejemplos de entrenamiento con una GPU y con ocho GPUs/DCU (`ani1x_8dcu.yaml`).
- No se especifican en la información disponible modelos concretos de GPU (A100, H100, RTX 4090) ni requisitos de VRAM.
- Despliegue: el flujo documentado es mediante el paquete `onescience[matchem-gpu]` o `onescience[matchem-dcu]`, con lanzamiento vía `scripts/demo/run.sh`, `torchrun` o SLURM. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- No se dispone de datos de latencia ni throughput.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros potenciales interatómicos de aprendizaje automático (por ejemplo, NequIP, SchNet o Allegro) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El repositorio no incluye pesos entrenados; es necesario entrenar el modelo siguiendo el procedimiento documentado para obtener un potencial utilizable.
- Los datos de entrenamiento no se distribuyen con el repositorio y deben descargarse por separado; las rutas de los YAML deben ajustarse a los datasets propios.
- El modelo opera sobre estructuras atómicas, no sobre texto: no es un modelo de lenguaje y no debe evaluarse con métricas de NLP.
- La calidad del potencial depende críticamente del dataset de entrenamiento; un potencial entrenado sobre un sistema (por ejemplo, agua) no es necesariamente transferible a otro.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas en el sentido de los LLM; el riesgo relevante es la extrapolación fuera de la distribución de entrenamiento del potencial.
- La licencia MIT del código permite uso comercial, pero se recomienda citar el paper original de MACE, los proyectos OneScience y los datasets utilizados en publicaciones derivadas.
- El soporte de DCU requiere DTK y versiones específicas del stack; la compatibilidad con otras configuraciones de hardware no está documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OneScience-Group/MACE
- Implementación de referencia de MACE: https://github.com/ACEsuit/mace
- Licencia del código MACE upstream: https://github.com/ACEsuit/mace/blob/main/LICENSE
- Repositorio principal de OneScience en GitHub: https://github.com/onescience-ai/OneScience
- Repositorio de skills de OneScience en GitHub: https://github.com/onescience-ai/oneskills
- Repositorio principal de OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- Repositorio de skills de OneScience en Gitee: https://gitee.com/onescience-ai/oneskills
- Entorno online OneCode (AI4S): https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
- Dataset DMC: https://huggingface.co/datasets/OneScience-Group/DMC
- Dataset ANI1x: https://huggingface.co/datasets/OneScience-Group/ANI1x
- Dataset water: https://huggingface.co/datasets/OneScience-Group/water
- Dataset nanotube: https://huggingface.co/datasets/OneScience-Group/nanotube
