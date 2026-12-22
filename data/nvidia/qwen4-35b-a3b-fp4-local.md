# nvidia/Qwen4-35B-A3B-FP4-Local

## Resumen

NVIDIA Qwen4-35B-A3B-FP4-Local es la version cuantizada en FP4 del modelo multimodal Qwen4-35B-A3B de Alibaba, un transformer autorregresivo de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos. NVIDIA lo ha optimizado con Model Optimizer (nvidia-modelopt v0.49) mediante destilacion con conciencia de cuantizacion (QAD) para inferencia local en sistemas NVIDIA Blackwell, como DGX Spark y RTX PRO 6000 Blackwell.

El checkpoint ocupa 34,3 GB en disco, aproximadamente 0,30x el tamano del BF16 (113,7 GB), lo que permite ejecutar un modelo MoE de 35B con ventana de contexto de hasta 1.048.576 tokens en hardware de escritorio o estaciones de trabajo. La arquitectura combina atencion hibrida (Gated DeltaNet de atencion lineal y self-attention), hyper-connections, n-gram embedding, cabeza de prediccion multi-token (MTP) y una torre de vision, lo que habilita entradas de texto e imagen.

Es relevante porque demuestra que la cuantizacion FP4 con QAD puede reducir el peso a un tercio sin cambiar la arquitectura base, y porque llega con soporte de motores de inferencia de NVIDIA (HyperFlare) y vLLM, orientado a agentes de codigo, chatbots y sistemas RAG desplegados localmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (Gated DeltaNet + self-attention), hyper-connections, n-gram embedding, cabeza MTP y torre de vision |
| Parametros totales | 35B (56,82B en el indice de safetensors, incluyendo n-gram embedding, cabeza MTP y torre de vision) |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | FP4 (formato principal); tag adicional "8-bit" en metadatos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano en disco | 34,3 GB (0,30x del BF16 de 113,7 GB) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Fecha de publicacion | 21/12/2026 |
| Libreria | Model Optimizer (nvidia-modelopt v0.49) |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo Mixture-of-Experts con 35B de parametros totales y 3B activos por token. Incorpora atencion hibrida que combina Gated DeltaNet (atencion lineal) con self-attention clasica, lo que reduce el coste de atencion en contextos muy largos de hasta 1.048.576 tokens. Ademas incluye hyper-connections, un n-gram embedding, una cabeza de multi-token prediction (MTP) y una torre de vision que permite procesar imagenes junto con texto.

El proceso de cuantizacion se realizo con NVIDIA Model Optimizer mediante quantization-aware distillation (QAD), una tecnica que recupera precision tras reducir los pesos a FP4. El entrenamiento de ajuste se hizo exclusivamente sobre un corpus de post-entrenamiento con datos sinteticos para razonamiento, codigo, ciencia, uso de herramientas, seguimiento de instrucciones, salidas estructuradas y tareas multilingues. El volumen de datos de texto indicado es de 500 millones de tokens repetidos durante 3 epocas, con subconjuntos de Nemotron-Post-Training-Dataset-v2, v3 y Nemotron-Pretraining-Dataset. No se especifica el uso de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto multimodal: acepta entradas de texto e imagen (pipeline image-text-to-text) y produce texto.
- Razonamiento de nivel avanzado: evaluado en GPQA Diamond, con preguntas de posgrado en biologia, fisica y quimica.
- Generacion de codigo: evaluado en SciCode y Terminal-Bench 2.1, orientado a tareas de programacion y agentes de terminal.
- Seguimiento de instrucciones: evaluado en IFBench.
- Razonamiento multimodal: evaluado en MMMU-Pro.
- Contexto largo: ventana de hasta 1.048.576 tokens, evaluada en AA-LCR.
- Uso de herramientas y agentes: el modelo esta pensado para sistemas de agentes, incluyendo agentes de codigo y flujos multi-paso.
- Salidas estructuradas: el corpus de post-entrenamiento incluye datos de structured outputs.
- Capacidades multilingues: el corpus de entrenamiento incluye tareas multilingues, aunque no se detallan los idiomas soportados.
- Modo de prediccion multi-token (MTP) para acelerar la decodificacion.

## Casos de uso

- Agentes de codigo locales: el modelo puede integrarse en un IDE o terminal para generar, revisar y corregir codigo con tool calling, aprovechando su evaluacion en Terminal-Bench 2.1 y SciCode y su ventana de 1M tokens para mantener el contexto de un repositorio completo.
- Sistemas RAG de contexto largo: con 1.048.576 tokens de contexto, puede ingerir documentos extensos, contratos o bases de conocimiento completas y responder preguntas con citas, reduciendo la necesidad de fragmentar en chunks.
- Chatbots de atencion al cliente: la combinacion de MoE con 3B activos y cuantizacion FP4 permite desplegar conversaciones multi-turno en hardware local con latencia baja y coste de memoria reducido.
- Analisis de documentos con imagenes: la torre de vision permite procesar capturas de pantalla, formularios, graficos o PDFs escaneados junto con texto, util en extraccion de datos y auditoria documental.
- Asistentes de investigacion cientifica: su rendimiento en GPQA Diamond y MMMU-Pro lo hace adecuado para responder preguntas tecnicas de posgrado y analizar figuras cientificas.
- Automatizacion de flujos con agentes multi-paso: el soporte de tool calling y salidas estructuradas permite orquestar llamadas a APIs, ejecutar comandos y encadenar pasos en pipelines de automatizacion.
- Despliegue en estaciones de trabajo Blackwell: al caber en 34,3 GB, puede ejecutarse en DGX Spark o RTX PRO 6000 Blackwell para prototipado y produccion local sin depender de la nube.

## Benchmarks y rendimiento

La model card menciona los conjuntos de evaluacion empleados (GPQA Diamond, IFBench, MMMU-Pro, SciCode, AA-LCR y Terminal-Bench 2.1), pero no se han publicado los resultados numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP4 ocupa 34,3 GB en disco; se necesita al menos esa cantidad de memoria de GPU mas overhead de activaciones y cache KV, por lo que se recomienda un minimo de 40-48 GB de VRAM. No se ha publicado una cifra oficial de VRAM.
- GPU recomendadas: NVIDIA Blackwell, incluyendo DGX Spark, RTX PRO 6000 Blackwell y GeForce RTX 5090/5080/5070 (estas ultimas segun la model card, aunque las variantes de 16 GB no podrian cargar el checkpoint completo sin offloading).
- Cabe en consumer GPU: si, en RTX 5090 (32 GB) solo con cuantizacion adicional u offloading; en RTX PRO 6000 Blackwell (96 GB) cabe con holgura.
- Opciones de despliegue: NVIDIA HyperFlare y vLLM. No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Sistema operativo soportado: Linux.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NVIDIA Qwen4-35B-A3B-FP4-Local | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | safetensors FP4 | Cuantizado con QAD, optimizado para Blackwell |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | safetensors BF16 | Modelo base sin cuantizar, 113,7 GB |
| Alternativas MoE de ~30-40B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion FP4 puede introducir perdida de precision frente al checkpoint BF16, aunque QAD esta disenada para mitigarla; no se han publicado metricas comparativas.
- El modelo no es propiedad de NVIDIA: es una version cuantizada de Qwen4-35B-A3B, por lo que hereda las limitaciones y sesgos del modelo base.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en contextos muy largos donde la atencion lineal puede degradar la recuperacion de informacion.
- No se detallan los idiomas soportados ni el rendimiento por idioma.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue requiere validacion adicional con datos especificos del caso de uso segun la model card.
- Compatibilidad de hardware restringida a NVIDIA Blackwell; no se garantiza funcionamiento en generaciones anteriores.
- El soporte de motores se limita a HyperFlare y vLLM; no hay integracion documentada con llama.cpp u Ollama.
- El recuento de parametros del indice de safetensors (56,82B) difiere de los 35B declarados, por lo que las estimaciones de VRAM deben basarse en el tamano en disco (34,3 GB) y no en el numero de parametros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/Qwen4-35B-A3B-FP4-Local
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- NVIDIA HyperFlare: https://github.com/NVIDIA/hyperflare-inference
- Blog sobre quantization-aware training: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Nemotron-Post-Training-Dataset-v2: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- Coleccion Nemotron-Post-Training-v3: https://huggingface.co/collections/nvidia/nemotron-post-training-v3
- Coleccion Nemotron-Pretraining-Datasets: https://huggingface.co/collections/nvidia/nemotron-pre-training-datasets
- Licencia Apache 2.0: https://huggingface.co/datasets/choosealicense/licenses/blob/main/markdown/apache-2.0.md
