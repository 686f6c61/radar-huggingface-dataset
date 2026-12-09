# OneScience-Group/MatterGen

## Resumen

MatterGen es un modelo generativo para el diseno de materiales inorganicos desarrollado por Microsoft Research, distribuido en este repositorio por OneScience-Group como una adaptacion del modelo original. A diferencia de los modelos de lenguaje, MatterGen genera directamente estructuras cristalinas: compone especies atomicas, celdas unidad y coordenadas atomicas periodicas de forma conjunta, lo que permite proponer candidatos de cristales nuevos con propiedades fisicas objetivo.

Tecnicamente es un modelo de difusion sobre grafos atomicos (graph neural network) que aprende distribuciones sobre especies, coordenadas fraccionales y redes cristalinas. Soporta generacion incondicional y generacion condicionada por propiedades como sistema quimico, grupo espacial, densidad magnetica, band gap y modulo volumetrico (bulk modulus).

Este repositorio concreto (4,6 GB) incluye los checkpoints preentrenados, el codigo de difusion y muestreo, y los puntos de entrada para entrenamiento, fine-tuning por propiedades, generacion de cristales y conversion de datos. Es relevante para investigadores en ciencia de materiales que necesitan acelerar el cribado de candidatos cristalinos mediante generacion condicionada, y para equipos que quieran reentrenar o adaptar el modelo a sus propios datasets.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion sobre graph neural network (GNN) para estructuras cristalinas periodicas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (generacion de estructuras, no texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (documentacion y prompts de propiedades) |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch (`.ckpt`) con `config.yaml` asociado; salidas en `.extxyz` y `.cif` |

## Arquitectura y entrenamiento

MatterGen emplea un proceso de difusion que opera sobre tres modalidades acopladas: las especies atomicas (categoricas), las coordenadas fraccionales (continuas, con periodicidad) y los parametros de la red cristalina. El backbone es una red neuronal de grafos que procesa la estructura atomica como un grafo con conectividad periodica, y el proceso de difusion anade y elimina ruido de forma iterativa para muestrear estructuras nuevas. La generacion condicionada se implementa mediante adaptadores de propiedad que se anaden a un modelo preentrenado y se ajustan finamente para cada propiedad objetivo.

El modelo base se entrena con el dataset MP-20 (Materials Project), disponible como dataset separado en `OneScience-Group/mp20` y en formato de cache compatible con MatterGen (`train/`, `val/`, `test/`). El repositorio incluye checkpoints condicionados para `chemical_system`, `dft_band_gap`, `dft_mag_density`, `ml_bulk_modulus` y `space_group`. El numero exacto de tokens o muestras de entrenamiento, la composicion detallada del dataset y si hubo etapas de RLHF/DPO no se especifican en la informacion disponible.

Una innovacion destacable es la integracion con OneScience MatChem, que aporta el procesamiento de datos, las capas de red de proposito general y los embeddings de propiedades, permitiendo entrenamiento desde cero sobre MP-20 o datos compatibles, y fine-tuning de propiedades sobre el modelo preentrenado.

## Capacidades

- Generacion incondicional de estructuras cristalinas candidatas a partir del checkpoint base.
- Generacion condicionada por propiedades fisicas: sistema quimico, grupo espacial, densidad magnetica, band gap y bulk modulus.
- Prediccion de estructura con composicion fija: busqueda de posibles estructuras cristalinas para una composicion especificada.
- Entrenamiento desde cero sobre MP-20 o datos convertidos al formato de cache de MatterGen.
- Fine-tuning por propiedades mediante adaptadores anadidos a un modelo preentrenado.
- Conversion de datos CSV personalizados al formato de dataset de MatterGen (`csv_to_dataset.py`).
- Exportacion de resultados en `.extxyz` y `.cif` para su uso en pipelines de simulacion.
- Verificacion de conectividad del entorno (OneScience, checkpoint y disponibilidad de GPU/DCU) generando una muestra.
- Soporte de GPU y DCU (ROCm/DTK), con verificacion en DTK 25.04.2 y `torch 2.5.1+das.opt1.dtk25042`.

## Casos de uso

- Cribado de materiales para baterias: generar cristales condicionados por band gap y composicion para identificar candidatos con estabilidad electronica adecuada antes de simulaciones DFT costosas.
- Descubrimiento de imanes permanentes: usar la generacion condicionada por densidad magnetica (`dft_mag_density`) para proponer estructuras con magnetizacion objetivo y reducir el espacio de busqueda experimental.
- Prediccion de estructura con composicion fija: dada una composicion quimica de interes, generar y filtrar estructuras cristalinas plausibles para alimentar bases de datos o simulaciones posteriores.
- Diseno de materiales con modulo volumetrico especifico: condicionar por `ml_bulk_modulus` para explorar aleaciones o ceramicas con rigidez controlada en aplicaciones estructurales.
- Generacion por grupo espacial: producir estructuras con simetria cristalina concreta para estudios de fase o validacion de tecnicas de difraccion.
- Entrenamiento y adaptacion a datasets propios: convertir CSV de estructuras a cache de MatterGen y reentrenar o hacer fine-tuning para dominios especificos (p. ej., materiales experimentales de un laboratorio).
- Generacion masiva de candidatos para pipelines de alto rendimiento: ejecutar `generate.py` con lotes y volcados a `.cif` para alimentar cribados automaticos con criterios de estabilidad.
- Verificacion de infraestructura AI4S: usar la generacion de una muestra como smoke test de entorno OneScience, checkpoints y aceleradores GPU/DCU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 4,6 GB e incluye varios checkpoints.
- GPU recomendadas: GPU o DCU recomendada; no se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Cabe en GPU consumer: no confirmado; la documentacion solo indica que GPU o DCU es recomendable y que CPU funciona para comprobaciones de importacion y configuracion, pero la generacion y el entrenamiento completos seran lentos.
- Opciones de despliegue: ejecucion mediante scripts del repositorio (`generate.py`, `csv_to_dataset.py`) y ficheros YAML de demo (`generate_base.yaml`, `generate_dft_mag_density.yaml`, `train_8dcu.yaml`, `finetune_dft_mag_density_smoke.yaml`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MatterGen (este repo) | Difusion GNN para cristales | no disponible | no aplica | MIT | Hugging Face (OneScience-Group) |
| CDVAE | VAE para generacion de cristales | no disponible | no aplica | no disponible | no disponible |
| DiffCSP | Difusion para prediccion de estructura cristalina | no disponible | no aplica | no disponible | no disponible |

La comparativa detallada de rendimiento, parametros y contexto entre estos modelos no esta disponible en la informacion proporcionada; solo se confirma la existencia de alternativas de la misma categoria (generacion/prediccion de estructuras cristalinas) sin datos numericos verificables en este contexto.

## Limitaciones y advertencias

- El modelo esta orientado a materiales inorganicos; no cubre moleculas organicas ni proteinas.
- La generacion condicionada requiere el checkpoint especifico de la propiedad; usar un checkpoint no coincidente con la propiedad solicitada producira resultados incorrectos.
- Las estructuras generadas son candidatos; no se garantiza su estabilidad termodinamica ni sintetizabilidad, por lo que requieren validacion con DFT o experimentos.
- Riesgo de alucinacion estructural: el modelo puede producir geometrias fisicamente implausibles o composiciones no realistas.
- La documentacion y los prompts de propiedades estan en ingles (`en`); no se declaran capacidades multilingues.
- La licencia es MIT, lo que permite uso comercial, pero se debe verificar la licencia y atribucion del modelo original de Microsoft Research y del dataset MP-20 por separado.
- El entrenamiento y la generacion completos requieren GPU o DCU; en CPU son muy lentos.
- El soporte de DCU depende de que DTK coincida con la build de PyTorch (verificado con DTK 25.04.2 y `torch 2.5.1+das.opt1.dtk25042`); otras combinaciones pueden fallar.
- El YAML de entrenamiento por defecto no apunta a la ruta real de los datos descargados; es necesario ajustar `data_module.root_dir` bajo `args`.
- El repositorio tiene pocas descargas (55) y ningun like, lo que sugiere una adopcion limitada y menor validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OneScience-Group/MatterGen
- Repositorio de referencia (Microsoft Research): https://github.com/microsoft/mattergen
- Dataset MP-20 en Hugging Face: https://huggingface.co/datasets/OneScience-Group/mp20
- Entorno OneCode (AI4S): https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
- Paper: *MatterGen: a generative model for inorganic materials design* (referenciado en la model card; enlace directo no disponible)
