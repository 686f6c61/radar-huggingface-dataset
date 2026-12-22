# Wilhelmlab/pcs_transformer_CSD_PID

## Resumen

`pcs_transformer_CSD_PID` es un modelo de transformer encoder desarrollado por el Wilhelm lab (Computational Mass Spectrometry, Universidad Tecnica de Munich) que predice, a partir de la secuencia de un peptido modificado y del experimento en el que se midio, la distribucion de estados de carga del precursor (CSD, *charge state distribution*): un vector de probabilidades sobre los estados de carga 1+ a 6+. El modelo tiene 305.830 parametros, una arquitectura muy compacta orientada a un problema concreto de proteomica por espectrometria de masas.

La entrada combina la secuencia del peptido en notacion ProForma con modificaciones UNIMOD (hasta 40 residuos) y una variable categorica de metadatos, el identificador de proyecto (`PXD_id_int_categ`), que actua como representacion del experimento. Para conjuntos de datos no vistos durante el entrenamiento, el modelo calibra el metadato seleccionando el PID conocido que mejor ajusta sobre unos pocos peptidos etiquetados, sin reentrenamiento.

Su relevancia radica en que la heterogeneidad de estados de carga del precursor es una fuente de variabilidad importante en flujos de adquisicion dependientes de datos (DDA) y en la prediccion de espectros teoricos; disponer de una estimacion de la CSD por peptido y experimento permite mejorar la seleccion de precursores y la asignacion de senales. El modelo se publica bajo licencia MIT junto con el codigo de entrenamiento, inferencia y calibracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (PyTorch), variante `relative` |
| Parametros totales | 305.830 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Secuencias de peptido de hasta 40 residuos (restriccion de entrada, no ventana de contexto de LLM) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio cientifico, no linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (`trained_pcs_model_state_dict.pt`), acompanado de `config_updated.yaml` |

## Arquitectura y entrenamiento

El modelo es un transformer encoder con dimension de embedding 64, 6 capas de transformer, 4 cabezas de atencion, dimension feed-forward 256 y dropout 0,1. Los metadatos se codifican mediante un embedding de dimension 6 por caracteristica categorica, que se fusiona en un unico token anadido a la secuencia (`pre_transf_concat`). La salida son 6 logits correspondientes a los estados de carga 1+ a 6+, normalizados con entmax15 mediante `model.to_probabilities()`.

El entrenamiento utiliza el conjunto `Wilhelmlab/collection40_MS1_per_raw`, con CSD a nivel MS1 de 40 conjuntos de datos publicos de PRIDE, con particion train/validation/test a nivel de fichero raw para evitar fuga de datos. Se excluyen peptidos de mas de 40 residuos. La funcion de perdida es una `cosine_loss` sobre la salida normalizada con entmax15, con ponderacion gradual de los peptidos con etiqueta multi-CS (peso 2,0 x (numero de CS - 1)). La optimizacion usa Adam (lr 0,001, betas (0,9, 0,98)), tamano de lote 2048, warm-up de 3 epocas, ReduceLROnPlateau y early stopping con paciencia 12 y semilla 42; la mejor epoca fue la 25. El criterio de parada temprana es el RPS macro de validacion, definido como la media de RPS para peptidos de CS unico y multi-CS.

## Capacidades

- Prediccion de la distribucion de estados de carga del precursor (CSD) como vector de probabilidad sobre los estados 1+ a 6+.
- Procesamiento de secuencias de peptidos modificados en notacion ProForma con modificaciones UNIMOD.
- Condicionamiento por experimento mediante metadatos categoricos (PID de proyecto).
- Calibracion sobre conjuntos de datos no vistos: seleccion del PID conocido que mejor ajusta usando unos pocos peptidos etiquetados, sin fine-tuning.
- Inferencia por peptido y por fichero raw, con agrupacion configurable (`group_cols`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo de dominio especifico de proteomica.

## Casos de uso

- Prediccion de CSD en conjuntos de datos nuevos: para un experimento no visto, se calibra el PID sobre unos 500 peptidos aleatorios con CSD conocida (por ejemplo, identificados en una primera busqueda) y se predice la CSD de todos los peptidos del conjunto.
- Prediccion en conjuntos de datos de entrenamiento: si el experimento corresponde a uno de los 40 PID de entrenamiento, se usa directamente su PID de `known_pids.csv` sin calibracion.
- Mejora de flujos DDA: la CSD predicha por peptido permite priorizar o filtrar estados de carga en la seleccion de precursores y reducir la adquisicion redundante.
- Generacion de espectros teoricos: la CSD estimada alimenta modelos de prediccion de intensidades MS1/MS2 que necesitan la distribucion de carga como entrada.
- Analisis de heterogeneidad de estados de carga: el modelo cuantifica como varia la CSD entre experimentos y tipos de peptido, util en estudios de reproducibilidad y control de calidad.
- Integracion en pipelines de proteomica: el codigo de inferencia (`run_inference`, `predict_parquet`) se integra en flujos existentes basados en parquet y en el ecosistema dlomix con backend PyTorch.
- Calibracion rapida de metadatos: en entornos donde no se dispone de etiquetas CSD para todo el conjunto, la seleccion del PID mas cercano sobre un subconjunto etiquetado evita reentrenar el modelo.

## Benchmarks y rendimiento

Metricas sobre el conjunto de validacion de los datos de entrenamiento, con el mejor estado del modelo:

| Metrica | Valor |
|---|---|
| RPS macro (criterio de early stopping) | 0,0259 |
| MCC del CS dominante | 0,8963 |
| Distancia de Wasserstein, peptidos de CS unico / multi-CS | 0,0797 / 0,0962 |
| Distancia de Hellinger, peptidos de CS unico / multi-CS | 0,1215 / 0,0999 |
| Masa de etiqueta no capturada, peptidos multi-CS | 0,0035 |

No se han publicado resultados de benchmarks en la informacion disponible para conjuntos de datos holdout desconocidos; la model card remite a la publicacion en preparacion.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de decenas de MB, dado que el modelo tiene 305.830 parametros y el tamano del repositorio es de 0,0 GB.
- GPU recomendadas: cualquier GPU con soporte CUDA, incluidas GTX/RTX de gama baja; el modelo tambien puede ejecutarse en CPU.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: inferencia directa con PyTorch mediante el paquete `pcs_transformer` (instalado desde GitHub), con backend dlomix configurado como `DLOMIX_BACKEND=pytorch`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible; el cuello de botella practico sera la carga y el preprocesado de los ficheros parquet de entrada, no el calculo del modelo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (prediccion de distribucion de estados de carga de precursores en proteomica por espectrometria de masas).

## Limitaciones y advertencias

- Restriccion de longitud: los peptidos de mas de 40 residuos se excluyen del entrenamiento y no estan soportados como entrada.
- Dependencia de metadatos: el modelo requiere un PID categorico; para experimentos desconocidos es obligatoria una fase de calibracion con peptidos etiquetados (en la publicacion, 500 peptidos aleatorios por conjunto).
- Cobertura limitada a 40 conjuntos de datos de PRIDE; el comportamiento fuera de esa distribucion de experimentos no esta garantizado.
- El modelo predice CSD a nivel MS1 por peptido y fichero raw; no modela intensidades MS2 ni fragmentacion.
- Riesgo de alucinacion en el sentido estadistico habitual: no aplica como modelo generativo de texto, pero las predicciones son probabilisticas y pueden ser incorrectas en peptidos o experimentos atipicos.
- Sesgos conocidos: no disponible; no se documentan analisis de sesgo por tipo de modificacion, longitud o carga.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribucion y sin garantia.
- Caveat de produccion: la publicacion asociada esta en preparacion y los resultados en conjuntos holdout no estan disponibles en la model card; conviene validar el rendimiento en el dominio concreto antes de desplegar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un modelo recien publicado y sin validacion externa documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Wilhelmlab/pcs_transformer_CSD_PID
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/Wilhelmlab/collection40_MS1_per_raw
- Coleccion "Precursor charge state heterogeneity": https://huggingface.co/collections/Wilhelmlab/precursor-charge-state-heterogeneity-6af4734e72a0eb2c4a6b9bad
- Repositorio del modelo, entrenamiento e inferencia: https://github.com/wilhelm-lab/pcs_transformer
- Repositorio de extraccion de CSD: https://github.com/wilhelm-lab/biosaur2_CSD_extraction
- Repositorio de utilidades (particionado, codificacion de metadatos, analisis): https://github.com/wilhelm-lab/pcs_toolkit
- Notebook de inferencia en datos no vistos: https://github.com/wilhelm-lab/pcs_transformer/blob/main/pcs_transformer/inference_unseen_data.ipynb
- Publicacion: en preparacion (titulo y enlace pendientes de publicacion)
