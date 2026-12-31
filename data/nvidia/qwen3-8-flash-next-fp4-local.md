# nvidia/Qwen3.8-Flash-Next-FP4-Local

## Resumen

NVIDIA Qwen3.8-Flash-Next-FP4-Local es la version cuantizada a FP4 del modelo multimodal Qwen3.8-Flash-Next de Alibaba, publicada por NVIDIA a traves de su herramienta Model Optimizer. El modelo base combina un codificador de vision con una arquitectura transformer hibrida que integra atencion Gated DeltaNet, atencion dispersa (Qwen Sparse Attention), Mixture-of-Experts, residual streams con compuertas y embeddings de n-gramas. Cuenta con 125.000 millones de parametros totales y 6.000 millones activos por token, mas una tabla de embeddings de n-gramas de 51.000 millones y 4.000 millones adicionales para multi-token prediction.

La cuantizacion se realizo mediante destilacion consciente de cuantizacion (QAD) con nvidia-modelopt v0.47.0, lo que permite reducir el checkpoint a aproximadamente 96 GiB en disco frente a los cientos de gigabytes del modelo en precision completa. El modelo acepta texto, imagen y video como entrada, y genera texto, con una ventana de contexto nativa de 262.000 tokens extensible hasta 1.000.000. Esta orientado al despliegue local en hardware Blackwell (RTX PRO 6000 y DGX Spark) dentro de sistemas de agentes, chatbots y pipelines RAG, lo que lo convierte en una opcion relevante para desarrolladores que necesitan una alternativa multimodal de gran escala sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: Gated DeltaNet + Qwen Sparse Attention, Mixture-of-Experts, residual streams con compuertas, n-gram embeddings (`Qwen4ExpForConditionalGeneration`) |
| Parametros totales | 125.000 millones, mas 51.000 millones de n-gram embedding y 4.000 millones de MTP |
| Parametros activos | 6.000 millones |
| Longitud de contexto | 262.000 tokens nativos, extensible hasta 1.000.000 |
| Tipos de cuantizacion | FP4 (formato NVFP4 con factores de escala comprimidos sin perdida), KV Cache en FP8 |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model Agreement (modelo base bajo Qwen Community License 1.0) |
| Formato de pesos | safetensors |
| Tamano del checkpoint | ~96 GiB en disco |
| Entradas | Texto (string), imagen (RGB), video (MP4/WebM) |
| Salidas | Texto (string) |
| Runtime soportado | vLLM (solo en contenedores oficiales por falta de soporte upstream del formato de escala) |
| Hardware validado | NVIDIA RTX PRO 6000 Blackwell (1 GPU, PLE offload, 850K tokens de FP8 KV Cache), NVIDIA DGX Spark (1M tokens de FP8 KV Cache con PLE offload) |
| Sistema operativo | Linux |
| Fecha de publicacion | 5 de octubre de 2026 |

## Arquitectura y entrenamiento

El modelo base es un transformer causal multimodal con codificador de vision. La innovacion principal en la parte de atencion es la combinacion de Gated DeltaNet (una capa lineal recurrente que reduce el coste cuadratico de la atencion) con Qwen Sparse Attention, una variante de atencion dispersa que selecciona que tokens son relevantes para cada posicion. Sobre esa base se anade un Mixture-of-Experts con 125.000 millones de parametros totales y solo 6.000 millones activos, lo que mantiene un coste computacional propio de un modelo mucho mas pequeno. Ademas, el modelo utiliza residual streams con compuertas que controlan el flujo de informacion entre capas y una tabla de embeddings de n-gramas (PLE) de 51.000 millones de parametros que puede descargarse a CPU o memoria auxiliar. El entrenamiento incluye tambien multi-token prediction (MTP), una tecnica que amortiza el coste de decodificacion prediciendo varios tokens por paso.

La cuantizacion a FP4 se llevo a cabo con Model Optimizer usando quantization-aware distillation (QAD): en lugar de cuantizar de forma post-proceso, se destila el modelo de alta precision hacia el modelo cuantizado para recuperar la precision perdida. El conjunto de calibracion proviene de subconjuntos de Nemotron-Post-Training-Dataset-v3, Nemotron-Post-Training-Dataset-v2 y Nemotron-Pretraining-Datasets, todos ellos colecciones gestionadas por NVIDIA; la model card indica que la recoleccion y el etiquetado fueron automatizados. No se especifica el numero de tokens de entrenamiento del modelo base ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva con razonamiento y conversacion multi-turno.
- Comprension multimodal: procesa texto, imagen y video (MP4/WebM) como entrada.
- Razonamiento mixto a traves de attention lineal (Gated DeltaNet) y atencion dispersa.
- Ventana de contexto nativa de 262.000 tokens, extensible a 1.000.000, valida para documentos largos y conversaciones extensas.
- Despliegue en aplicaciones de agentes y sistemas de informacion recuperada (RAG), segun la model card.
- Decodificacion acelerada mediante multi-token prediction (MTP).
- No se documentan en la informacion disponible capacidades especificas de tool calling, function calling, thinking mode, audio, ni los idiomas exactos soportados.

## Casos de uso

- Atencion al cliente automatizada: con 262.000 tokens de contexto nativo, el modelo puede mantener conversaciones largas y recuperar informacion de historiales extensos sin truncar el contexto.
- Sistemas RAG sobre documentacion corporativa: la ventana extensible a 1.000.000 tokens permite insertar grandes conjuntos de documentos y citas recuperadas directamente en el prompt.
- Analisis de video para supervision industrial: al aceptar video MP4/WebM como entrada y texto como salida, sirve para extraer descripciones o alertas de grabaciones de camaras.
- Asistentes locales con privacidad: el checkpoint de 96 GiB disenado para RTX PRO 6000 y DGX Spark permite ejecutar el modelo en hardware propio sin enviar datos a terceros.
- Generacion de codigo asistida: el modelo base Qwen3.8 esta orientado a razonamiento y codigo segun la documentacion de Qwen; la version cuantizada conserva la funcionalidad del modelo base sin datos de benchmarks que lo cuantifiquen.
- Evaluacion multimodal de productos: con soporte de imagen y video, el modelo puede describir, clasificar o resumir contenido visual dentro de una pipeline integrada con vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamano del checkpoint: aproximadamente 96 GiB en disco; la VRAM efectiva en inferencia no esta cuantificada en la informacion disponible.
- GPU validadas por el fabricante:
  - NVIDIA RTX PRO 6000 Blackwell: una sola GPU, con offload de la tabla de embeddings de n-gramas (PLE); permite 850.000 tokens de FP8 KV Cache.
  - NVIDIA DGX Spark: funciona con o sin offload de PLE; permite 1.000.000 tokens de FP8 KV Cache con offload.
- Hardware microarquitectonico: solo NVIDIA Blackwell. No se documenta compatibilidad con A100, H100 ni GPUs de consumo (RTX 4090 y similares).
- Framework de despliegue: exclusivamente vLLM, y obligatoriamente dentro de los contenedores oficiales que proporciona NVIDIA, ya que el soporte upstream del formato de compresion de factores de escala NVFP4 aun no existe.
- Sistema operativo: Linux.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NVIDIA Qwen3.8-Flash-Next-FP4-Local | 125B totales, 6B activos (+51B PLE, 4B MTP) | 262K nativos, hasta 1M | NVIDIA Open Model Agreement + Qwen Community License 1.0 | Hugging Face, 28.052 descargas, 477 likes |
| Qwen/Qwen3.8-Flash-Next (modelo base) | 125B totales, 6B activos (+51B PLE, 4B MTP) | 262K nativos, hasta 1M | Qwen Community License 1.0 | Hugging Face |
| Otros modelos cuantizados FP4 de NVIDIA | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas exactas de la misma categoria (modelos FP4 locales de NVIDIA o cuantizaciones equivalentes de otros modelos) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpooint usa un formato de compresion de factores de escala NVFP4 sin soporte upstream en vLLM; debe desplegarse exclusivamente con los contenedores oficiales de NVIDIA. Esta restriccion puede complicar la integracion en pipelines ya existentes.
- Solo se ha validado en NVIDIA Blackwell (RTX PRO 6000 y DGX Spark). No hay datos de compatibilidad con Ampere, Hopper ni GPUs de consumo.
- Los idiomas exactamente soportados no estan documentados; la model card del modelo base podria aclararlo, pero no se incluye en la informacion disponible.
- No se documentan capacidades de tool calling o function calling en la informacion disponible; los desarrolladores no deben asumirlas sin validarlas contra el modelo base.
- Al tratarse de una cuantizacion a FP4, es razonable esperar perdidas de precision frente al modelo base, aunque NVIDIA indica que QAD compensa esa perdida; no hay benchmarks publicados que cuantifiquen la diferencia.
- Riesgo de alucinacion inherente a los modelos de lenguaje de gran escala; no se documentan evaluaciones de seguridad especificas para la version cuantizada.
- La licencia es dual: NVIDIA Open Model Agreement para este checkpoint y Qwen Community License 1.0 para el modelo base. Hay que revisar las restricciones de uso comercial de ambos documentos antes del despliegue en produccion.
- La fecha de publicacion indicada en la model card (5 de octubre de 2026) no coincide con la fecha de creacion del repositorio en Hugging Face (8 de octubre de 2026); se transcribe tal cual se encuentra en la informacion.
- El conteo de parametros no ha sido verificado por el fabricante; se recomienda comprobar la memoria real en el entorno de despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-FP4-Local
- Modelo base Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- Blog de quantization-aware training de NVIDIA: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Coleccion Nemotron-Post-Training-v3: https://huggingface.co/collections/nvidia/nemotron-post-training-v3
- Dataset Nemotron-Post-Training-Dataset-v2: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- Colecciones Nemotron-Pre-Training-Datasets: https://huggingface.co/collections/nvidia/nemotron-pre-training-datasets
