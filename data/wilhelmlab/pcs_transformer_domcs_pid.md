# Wilhelmlab/pcs_transformer_domCS_PID

## Resumen

pcs_transformer_domCS_PID es un modelo de transformer encoder en PyTorch desarrollado por el Wilhelm lab (Computational Mass Spectrometry, Universidad Tecnica de Munich) para proteomica por espectrometria de masas. Su tarea es predecir, a partir de la secuencia de un peptido modificado y de metadatos del experimento, la distribucion de probabilidad sobre el estado de carga precursor dominante (CS 1+ a 6+) a nivel MS1. Es un modelo muy pequeno, de 305.830 parametros, disenado para ser ligero y rapido en inferencia.

El modelo forma parte de la coleccion "Precursor charge state heterogeneity" y acompana a una publicacion en preparacion. Su relevancia practica radica en que permite estimar la heterogeneidad de estados de carga de peptidos en experimentos de proteomica, algo util para mejorar la asignacion de espectros y el diseno de busquedas. Incluye un mecanismo de calibracion de metadatos (project ID, PID) para datasets no vistos: se selecciona el PID conocido que mejor ajusta usando unos pocos peptidos etiquetados, sin reentrenamiento.

La entrada es una secuencia de peptido en notacion ProForma con modificaciones UNIMOD (hasta 40 residuos) mas un identificador categorico de proyecto (PID) entre los 40 datasets de entrenamiento. La salida son 6 logits que se normalizan con softmax para obtener probabilidades por estado de carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (PyTorch), variante `dominant` |
| Parametros totales | 305.830 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada limitada a peptidos de hasta 40 residuos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada no textual natural: secuencias de peptidos) |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (`trained_pcs_model_state_dict.pt`) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder con dimension de embedding 64, 6 capas de transformer, 4 cabezas de atencion, dimension feed-forward 256 y dropout 0.1. Los metadatos categoricos (PID) se codifican con un embedding de dimension 6 por caracteristica y se fusionan en un unico token que se concatena a la secuencia antes del transformer (`pre_transf_concat`). La salida son 6 logits correspondientes a los estados de carga 1+ a 6+, normalizados mediante softmax con `model.to_probabilities()`.

El entrenamiento se realizo sobre el dataset `Wilhelmlab/collection40_MS1_per_raw`, que contiene distribuciones de estado de carga a nivel MS1 de 40 datasets publicos de PRIDE, con split train/validation/test libre de fuga a nivel de fichero raw. La etiqueta es `dominant_cs_vector`. Se excluyeron peptidos de mas de 40 residuos. La funcion de perdida es cross entropy, con early stopping y schedule de learning rate basados en el MCC de validacion del estado de carga dominante. La optimizacion uso Adam (lr 0.001, betas (0.9, 0.98)), batch size 2048, warm-up de 3 epocas, ReduceLROnPlateau, early stopping con paciencia 12 y semilla 42; la mejor epoca fue la 21. No se menciona uso de RLHF ni DPO.

## Capacidades

- Prediccion de la distribucion de probabilidad del estado de carga precursor dominante (CS 1+ a 6+) para peptidos modificados.
- Procesamiento de secuencias en notacion ProForma con modificaciones UNIMOD (conjunto cerrado de residuos y modificaciones del entrenamiento).
- Incorporacion de metadatos experimentales mediante embedding categorico de project ID (PID).
- Calibracion de metadatos para datasets no vistos: seleccion del PID conocido que mejor ajusta a partir de unos pocos peptidos etiquetados, sin fine-tuning.
- Inferencia por lotes sobre ficheros parquet con agrupacion por proyecto y fichero raw.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso, vision, audio ni generacion de texto libre.

## Casos de uso

- Anotacion de estados de carga en experimentos de proteomica: dado un conjunto de peptidos identificados en una primera busqueda, el modelo predice el estado de carga dominante esperado en MS1, lo que ayuda a validar o priorizar identificaciones.
- Calibracion rapida de nuevos datasets: para un experimento nuevo (PXD no visto), se selecciona el PID conocido que mejor ajusta usando unos pocos peptidos con CSD etiquetada (en la publicacion, 1 PID por fichero raw sobre 500 peptidos aleatorios) y se predice el resto sin reentrenar.
- Analisis de heterogeneidad de estados de carga: permite estudiar como varian las distribuciones de carga entre proyectos, condiciones experimentales y secuencias, gracias a la salida probabilistica de 6 clases.
- Integracion en pipelines de busqueda de espectros: la prediccion del estado de carga dominante puede usarse como caracteristica adicional en el re-ranking de candidatos peptido-espectro.
- Control de calidad de adquisicion MS1: comparar la distribucion de carga predicha frente a la observada para detectar desviaciones en protocolos de ionizacion o preparacion de muestras.
- Seleccion de peptidos para experimentos dirigidos: priorizar peptidos con mayor probabilidad de un estado de carga concreto en funcion del proyecto de referencia.
- Investigacion metodologica en proteomica computacional: el modelo es ligero (305.830 parametros) y de codigo abierto (MIT), adecuado como linea base reproducible en estudios de prediccion de estados de carga.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| MCC del estado de carga dominante (validacion, mejor modelo) | 0.8962 |

No se han publicado resultados de benchmarks en la informacion disponible para datasets holdout; la model card remite a la publicacion en preparacion para esos resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo tiene 305.830 parametros y se ejecuta en CPU sin problemas.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es mas que suficiente y no aporta ventajas significativas frente a CPU para este tamano.
- Cabe en cualquier GPU consumer y en CPU.
- Opciones de despliegue: inferencia directa en PyTorch mediante la libreria `pcs_transformer` (instalable con `pip install "git+https://github.com/wilhelm-lab/pcs_transformer.git"`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera inferencia muy rapida en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (prediccion de estado de carga precursor en proteomica) ni sus metricas.

## Limitaciones y advertencias

- Solo acepta peptidos de hasta 40 residuos; los peptidos mas largos se excluyen.
- El alfabeto de entrada esta restringido a los residuos y modificaciones presentes en el entrenamiento: `-[]`, `A`, `C[UNIMOD:4]`, `D`, `E`, `F`, `G`, `H`, `I`, `K`, `L`, `M`, `M[UNIMOD:35]`, `N`, `N[UNIMOD:7]`, `P`, `Q`, `Q[UNIMOD:7]`, `R`, `S`, `S[UNIMOD:21]`, `T`, `T[UNIMOD:21]`, `V`, `W`, `W[UNIMOD:425]`, `Y`, `Y[UNIMOD:21]`, `[UNIMOD:1]-`, `[UNIMOD:27]-`, `[]-`. Cualquier otra modificacion o residuo no esta soportado.
- Para datasets no vistos, la prediccion depende de la calibracion del PID sobre peptidos etiquetados; sin esa calibracion, la seleccion de metadatos no es valida.
- El modelo solo predice el estado de carga dominante como distribucion sobre 6 clases; no modela estados de carga superiores a 6+ ni la distribucion completa de intensidades.
- No hay informacion sobre sesgos especificos ni sobre comportamiento fuera de la distribucion de los 40 datasets de PRIDE usados en entrenamiento.
- La licencia MIT permite uso comercial sin restricciones, pero no se documentan garantias de rendimiento en produccion.
- La publicacion asociada esta en preparacion; los resultados en datasets holdout no estan disponibles en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Wilhelmlab/pcs_transformer_domCS_PID
- Dataset de entrenamiento: https://huggingface.co/datasets/Wilhelmlab/collection40_MS1_per_raw
- Coleccion "Precursor charge state heterogeneity": https://huggingface.co/collections/Wilhelmlab/precursor-charge-state-heterogeneity-6af4734e72a0eb2c4a6b9bad
- Repositorio del modelo, entrenamiento e inferencia: https://github.com/wilhelm-lab/pcs_transformer
- Repositorio de extraccion de CSD: https://github.com/wilhelm-lab/biosaur2_CSD_extraction
- Repositorio de utilidades (splitting, codificacion de metadatos, analisis): https://github.com/wilhelm-lab/pcs_toolkit
- Notebook de inferencia en datos no vistos: https://github.com/wilhelm-lab/pcs_transformer/blob/main/pcs_transformer/inference_unseen_data.ipynb
- Dataset holdout de ejemplo: https://huggingface.co/datasets/Wilhelmlab/holdout_PXD075129_MS1_per_raw
