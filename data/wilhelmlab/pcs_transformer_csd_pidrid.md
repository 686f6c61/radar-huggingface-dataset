# Wilhelmlab/pcs_transformer_CSD_PIDRID

## Resumen

pcs_transformer (variante CSD con PID y RID como metadatos) es un modelo de transformer encoder desarrollado por el Wilhelm lab (Computational Mass Spectrometry, Universidad Tecnica de Munich) que predice la distribucion de estados de carga de precursor (CSD, *precursor charge state distribution*) de peptidos modificados en experimentos de espectrometria de masas. A partir de la secuencia del peptido en notacion ProForma con modificaciones UNIMOD (hasta 40 residuos) y de metadatos del experimento (project ID y raw file ID), el modelo devuelve un vector de probabilidad sobre los estados de carga 1+ a 6+.

Con solo 313.720 parametros, es un modelo muy compacto pensado para integrarse en flujos proteomicos reales: permite estimar la heterogeneidad de estados de carga sin necesidad de etiquetas MS1 para cada peptido, algo relevante para mejorar la asignacion de espectros y la cuantificacion en estudios de proteomica a gran escala. Su interes actual radica en que aborda un problema poco cubierto por los modelos genericos: la prediccion de propiedades fisico-quimicas especificas de peptidos en contextos experimentales concretos, con calibracion ligera para datasets no vistos.

El modelo se distribuye bajo licencia MIT, con pesos en PyTorch (state dict) y codigo de entrenamiento e inferencia disponible en GitHub. Forma parte de la coleccion "Precursor charge state heterogeneity" y acompana a una publicacion en preparacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (PyTorch), variante `relative` |
| Parametros totales | 313.720 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Secuencias de peptidos de hasta 40 residuos (no es un contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch; no se documentan cuantizaciones GGUF/ONNX) |
| Idiomas soportados | no disponible (entrada basada en notacion ProForma y UNIMOD, no texto natural) |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (`trained_pcs_model_state_dict.pt`) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder con dimension de embedding 64, 6 capas, 4 cabezas de atencion, dimension feed-forward 256 y dropout 0,1. Los metadatos categoricos (`PXD_id_int_categ` y `raw_file_int_categ`) se codifican mediante un embedding de dimension 6 por caracteristica y se fusionan en un unico token que se concatena a la secuencia de entrada (`pre_transf_concat`). La salida son 6 logits correspondientes a los estados de carga 1+ a 6+, normalizados con entmax15 mediante `model.to_probabilities()`.

El entrenamiento utiliza el dataset `Wilhelmlab/collection40_MS1_per_raw`, compuesto por CSD a nivel MS1 de 40 datasets publicos de PRIDE a nivel de raw file, con particion train/validation/test sin fuga de datos. Se excluyen peptidos de mas de 40 residuos. La funcion de perdida es `cosine_loss` sobre la salida normalizada con entmax15, con un reescalado gradual de peptidos con etiqueta multi-CS (peso 2,0 x (numero de CSs - 1)). La optimizacion usa Adam (lr 0,001, betas (0,9, 0,98)), batch size 2048, warm-up de 3 epocas, ReduceLROnPlateau y early stopping con paciencia 12; la mejor epoca fue la 22. El criterio de early stopping es el RPS macro de validacion (media de RPS en peptidos single-CS y multi-CS).

## Capacidades

- Prediccion de la distribucion de estados de carga (1+ a 6+) de peptidos modificados a partir de su secuencia en notacion ProForma con modificaciones UNIMOD.
- Condicionamiento por metadatos experimentales: project ID (uno de los 40 datasets de entrenamiento) y raw file ID (uno de los 1.308 raw files).
- Calibracion para datasets no vistos: seleccion del PID y RID mas adecuados sobre un conjunto pequeno de peptidos etiquetados, sin fine-tuning.
- Salida probabilistica normalizada (entmax15) utilizable directamente en pipelines posteriores.
- Inferencia por lotes sobre ficheros parquet mediante utilidades del repositorio (`predict_parquet`, `run_inference`).
- No soporta tool calling, agentes, vision ni audio: es un modelo especializado en una tarea unica de proteomica.

## Casos de uso

- Prediccion de CSD en datasets nuevos: calibrar el PID y el RID sobre 500 peptidos aleatorios con CSD conocida (por ejemplo, identificados en una primera busqueda) y predecir la distribucion de estados de carga para el resto de peptidos del dataset, sin reentrenar.
- Mejora de la asignacion de espectros en proteomica: usar las probabilidades de estado de carga para priorizar o filtrar hipotesis de peptidos en busquedas MS1/MS2, reduciendo el espacio de busqueda en funcion de la carga esperada.
- Analisis de heterogeneidad de estados de carga: estudiar como varia la distribucion de cargas entre proyectos y raw files, por ejemplo para detectar condiciones experimentales anomalas o comparar protocolos de preparacion de muestras.
- Control de calidad de adquisiciones: aplicar el modelo a los peptidos identificados de un raw file y comparar la CSD predicha con la observada para detectar desviaciones en la calibracion del espectrometro o en el protocolo.
- Integracion en pipelines de cuantificacion: incorporar la CSD predicha como caracteristica adicional en modelos de cuantificacion o de scoring de identificaciones, aprovechando que la salida es un vector de probabilidad de 6 componentes.
- Reproduccion y evaluacion de experimentos: ejecutar la inferencia sobre la particion de test de `collection40_MS1_per_raw` con los PID y RID conocidos para validar el comportamiento del modelo antes de desplegarlo en datos propios.
- Seleccion de metadatos para estudios multi-proyecto: cuando un dataset no coincide con ninguno de los 40 proyectos de entrenamiento, el modelo permite identificar el PID y RID mas proximos mediante calibracion, lo que facilita reutilizar el modelo en cohortes nuevas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de validacion (mejor estado del modelo):

| Metrica | Valor |
|---|---|
| RPS macro (criterio de early stopping) | 0,0252 |
| MCC del estado de carga dominante | 0,8999 |
| Distancia de Wasserstein, peptidos single-CS / multi-CS | 0,0783 / 0,0918 |
| Distancia de Hellinger, peptidos single-CS / multi-CS | 0,1208 / 0,0963 |
| Masa de etiqueta no cubierta, peptidos multi-CS | 0,0044 |

No se han publicado resultados de benchmarks en la informacion disponible para datasets holdout desconocidos; la model card remite a la publicacion en preparacion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB. Con 313.720 parametros, los pesos ocupan aproximadamente 1,3 MB en fp32, por lo que el cuello de botella es el tamano de lote y la longitud de las secuencias, no la memoria de pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; el modelo puede ejecutarse en CPU sin problemas para lotes pequenos o medianos.
- Cabe en cualquier consumer GPU (RTX 3060, RTX 4090, etc.) e incluso en portatiles sin GPU dedicada.
- Opciones de despliegue: inferencia directa con PyTorch a traves del paquete `pcs_transformer` (instalado desde GitHub); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dado el tamano del modelo, se espera que la inferencia sea muy rapida, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de prediccion de distribucion de estados de carga de peptidos con metadatos experimentales. El modelo forma parte de la coleccion "Precursor charge state heterogeneity" del mismo laboratorio, pero no se detallan otras variantes ni alternativas de terceros.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo esta entrenado exclusivamente con 40 datasets publicos de PRIDE y 1.308 raw files; su comportamiento en proyectos con protocolos, instrumentos o tipos de muestra fuera de esa distribucion puede degradarse.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de predicciones poco fiables cuando la secuencia o los metadatos se alejan de los datos de entrenamiento.
- Limitaciones de contexto o idioma: solo acepta peptidos de hasta 40 residuos en notacion ProForma con modificaciones UNIMOD; peptidos mas largos se excluyen. No procesa texto natural ni otros formatos.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificacion y redistribucion con atribucion. No obstante, el dataset de entrenamiento (`collection40_MS1_per_raw`) tiene sus propias condiciones que deben revisarse por separado.
- Caveats para produccion: para datasets no vistos es necesario un paso de calibracion con peptidos etiquetados (en la publicacion, 500 peptidos aleatorios por PID y por raw file); sin esa calibracion, la seleccion de metadatos puede ser incorrecta. La publicacion asociada esta en preparacion, por lo que la evaluacion en holdout no esta disponible publicamente. El repositorio de Hugging Face figura con 0 descargas y 0 likes, lo que indica que el modelo es muy reciente y carece de validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Wilhelmlab/pcs_transformer_CSD_PIDRID
- Dataset de entrenamiento: https://huggingface.co/datasets/Wilhelmlab/collection40_MS1_per_raw
- Dataset holdout de ejemplo: https://huggingface.co/datasets/Wilhelmlab/holdout_PXD075129_MS1_per_raw
- Coleccion "Precursor charge state heterogeneity": https://huggingface.co/collections/Wilhelmlab/precursor-charge-state-heterogeneity-6af4734e72a0eb2c4a6b9bad
- Codigo del modelo, entrenamiento e inferencia: https://github.com/wilhelm-lab/pcs_transformer
- Codigo de extraccion de CSD: https://github.com/wilhelm-lab/biosaur2_CSD_extraction
- Toolkit de datos y analisis: https://github.com/wilhelm-lab/pcs_toolkit
- Notebook de inferencia en datos no vistos: https://github.com/wilhelm-lab/pcs_transformer/blob/main/pcs_transformer/inference_unseen_data.ipynb
