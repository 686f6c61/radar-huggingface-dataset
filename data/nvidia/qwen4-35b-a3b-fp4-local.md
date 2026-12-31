# nvidia/Qwen4-35B-A3B-FP4-Local

## Resumen

NVIDIA Qwen4-35B-A3B-FP4-Local es la version cuantizada en FP4 del modelo multimodal Qwen4-35B-A3B de Alibaba (Qwen). Lo desarrolla NVIDIA mediante su herramienta Model Optimizer, aplicando destilacion con conciencia de cuantizacion (QAD, quantization-aware distillation) para recuperar la precision perdida al reducir los pesos a 4 bits. El resultado es un checkpoint de 34,3 GB en disco, aproximadamente 0,30 veces el tamano del checkpoint en BF16 (113,7 GB), pensado para inferencia local en sistemas NVIDIA Blackwell (DGX Spark, RTX PRO 6000 Blackwell y GPUs GeForce RTX 50).

El modelo conserva la arquitectura original: un Mixture of Experts multimodal de 35B parametros totales con 3B activos, atencion hibrida (Gated DeltaNet de atencion lineal combinada con self-attention clasica), hyper-connections, embeddings de n-gram, cabeza de prediccion multi-token (MTP) y una torre de vision, con una ventana de contexto de hasta 1.048.576 tokens. Su relevancia es practica: permite desplegar un MoE multimodal de contexto millonario en hardware local Blackwell con licencia Apache 2.0 y uso comercial permitido.

La ficha se basa en la model card publicada por NVIDIA y en los metadatos de Hugging Face; los datos no suministrados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con atencion hibrida (Gated DeltaNet lineal + self-attention), hyper-connections, n-gram embedding, cabeza MTP y torre de vision |
| Parametros totales | 35B en total (56,82B en el indice de safetensors, incluyendo n-gram embedding, cabeza MTP y torre de vision) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens |
| Tipos de cuantizacion | FP4 (cuantizacion NVFP4 via ModelOpt v0.49 con QAD); etiqueta 8-bit en los tags de HF, no aclarada en la model card |
| Idiomas soportados | No disponible explicitamente; la model card menciona tareas multilingues en el corpus de post-entrenamiento |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria Model Optimizer) |
| Tamano en disco | 34,3 GB (0,30x respecto a BF16 de 113,7 GB); repo de 152,4 GB en HF |
| Pipeline | image-text-to-text (entrada texto + imagen, salida texto) |
| Version | FP4-Local 1.0, cuantizada con nvidia-modelopt v0.49 |
| Motores de ejecucion | NVIDIA HyperFlare, vLLM |
| Hardware soportado | NVIDIA Blackwell (DGX/RTX Spark, RTX PRO 6000 Blackwell, GeForce RTX 5090/5080/5070); solo Linux |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen4-35B-A3B: un MoE autoregresivo multimodal con 35B parametros totales y 3B activos por token. Combina capas de atencion lineal Gated DeltaNet con capas de self-attention clasica, lo que le permite manejar contextos de hasta 1.048.576 tokens con un coste de atencion reducido en buena parte de la red. Incorpora hyper-connections, embeddings de n-gram para mejorar la prediccion local de tokens, una cabeza de prediccion multi-token (MTP) que habilita decodificacion especulativa y una torre de vision para procesar imagenes junto con texto.

Sobre el modelo base, NVIDIA aplica cuantizacion a FP4 con Model Optimizer v0.49 mediante destilacion con conciencia de cuantizacion (QAD), un proceso que ajusta los pesos cuantizados para recuperar la calidad del modelo original. El entrenamiento de recuperacion se realizo exclusivamente sobre corpus de post-entrenamiento: un subconjunto de Nemotron-Post-Training-Dataset-v2 y v3 y de Nemotron-Pretraining-Dataset, con 500 millones de tokens repetidos durante 3 epocas. El corpus incluye datos sinteticos para razonamiento, codigo, ciencia, uso de herramientas, seguimiento de instrucciones, salidas estructuradas y tareas multilingues. No se detalla en la informacion disponible si hubo RLHF o DPO adicionales durante la cuantizacion.

## Capacidades

- Generacion de texto autoregresiva con razonamiento (evaluado en GPQA Diamond), codigo (SciCode) y seguimiento de instrucciones (IFBench).
- Entrada multimodal imagen-texto: la torre de vision permite tareas image-text-to-text (pipeline declarado).
- Contexto largo de hasta 1.048.576 tokens, evaluado en AA-LCR (long-context reasoning).
- Uso de agentes y flujos multi-paso: evaluado en Terminal-Bench 2.1, orientado a tareas de terminal y agentes de codigo.
- Uso de herramientas y salidas estructuradas: el corpus de post-entrenamiento incluye datos de tool use y structured outputs; Function calling se infiere como capacidad de Qwen4-35B-A3B, no detallado en la model card de NVIDIA.
- Capacidades multilingues incluidas en el entrenamiento de post-adaptacion, sin lista de idiomas publicada.
- Cabeza MTP para decodificacion especulativa acelerada.
- Pensamiento extendido (thinking): no disponible si la version FP4 conserva el modo de razonamiento extendido de Qwen4-35B-A3B; la model card no lo detalla.

## Casos de uso

- Agentes de codigo en local: el modelo esta evaluado en Terminal-Bench 2.1 y SciCode, por lo que puede integrarse en flujos de agente que ejecutan comandos, editan repositorios y resuelven tareas de programacion en una estacion de trabajo Blackwell sin enviar codigo a la nube.
- Chatbots con RAG de contexto muy largo: la ventana de 1.048.576 tokens permite ingerir bases documentales extensas o historiales completos para respuestas basadas en documentos sin trocear en exceso.
- Asistentes multimodales de escritorio: la torre de vision y la entrada image-text-to-text habilitan analisis de capturas, diagramas o documentos escaneados en aplicaciones locales de accesibilidad o productividad.
- Razonamiento cientifico y tecnico: el rendimiento declarado en GPQA Diamond (preguntas de nivel de posgrado en biologia, fisica, quimica) lo hace adecuado para asistentes de investigacion con busqueda y verificacion posterior.
- Sistemas de soporte offline para desarrolladores: un modelo FP4 de 34,3 GB cabe en una RTX PRO 6000 Blackwell o un DGX Spark, permitiendo inferencia sin conexion con requisitos de confidencialidad estrictos.
- Automatizacion de terminales y operaciones: la evaluacion en Terminal-Bench 2.1 indica capacidad para interpretar comandos, diagnosticar errores y proponer remediaciones en entornos Linux.
- Generacion estructurada en pipelines: el entrenamiento incluye structured outputs, util para extraccion de entidades o generacion de JSON validado en backends de datos.
- Experiencias multimodales interactivas: procesamiento local de imagenes con contexto largo para aplicaciones de juego, educacion o analisis de video (frame a frame como imagen).

## Benchmarks y rendimiento

La model card menciona que el modelo fue evaluado en GPQA Diamond, IFBench, MMMU-Pro, SciCode, AA-LCR y Terminal-Bench 2.1 para razonamiento, multimodal, codigo, contexto largo y agentes, pero el texto proporcionado se corta antes de listar los valores numericos. No se han publicado resultados de benchmarks en la informacion disponible.

| Benchmark | Qwen4-35B-A3B-FP4-Local | Modelo base BF16 | Alternativas |
|---|---|---|---|
| GPQA Diamond | No disponible | No disponible | No disponible |
| IFBench | No disponible | No disponible | No disponible |
| MMMU-Pro | No disponible | No disponible | No disponible |
| SciCode | No disponible | No disponible | No disponible |
| AA-LCR | No disponible | No disponible | No disponible |
| Terminal-Bench 2.1 | No disponible | No disponible | No disponible |

## Requisitos de hardware

- VRAM para inferencia: el checkpoint FP4 ocupa 34,3 GB en disco; con overhead de KV cache y activaciones se estima un uso cercano a 40-50 GB en contexto corto, y muy superior en contextos cercanos a 1M tokens (el KV cache escala con el contexto y el numero de cabezas; no se detalla la arquitectura exacta de KV en la informacion disponible).
- GPUs recomendadas: NVIDIA DGX Spark, RTX PRO 6000 Blackwell, GeForce RTX 5090, RTX 5080 y RTX 5070, segun los test hardware declarados. Solo arquitectura Blackwell esta oficialmente soportada.
- Compatibilidad consumer: si cabe en GeForce RTX 5090 (32 GB GDDR7) segun NVIDIA la lista como hardware de test; el modelo de 34,3 GB excede los 32 GB de la 5090, por lo que el despliegue completo probablemente requiera la RTX PRO 6000 Blackwell (96 GB) o DGX Spark para margen; la model card no detalla configuraciones de descarga por capas.
- Despliegue: vLLM y NVIDIA HyperFlare son los motores soportados oficialmente. No se menciona llama.cpp, Ollama ni TGI en la model card.
- Latencia y throughput: no disponible.
- Sistema operativo: Linux.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Cuantizacion | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA Qwen4-35B-A3B-FP4-Local | 35B totales / 3B activos (MoE) | 1.048.576 tokens | Apache 2.0 | FP4 (QAD, ModelOpt v0.49) | Hugging Face (nvidia) |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos (MoE) | 1.048.576 tokens | no disponible en la informacion suministrada (modelo base) | BF16 | Hugging Face (Qwen) |
| Otras alternativas MoE cuantizadas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable claro es el modelo base Qwen4-35B-A3B en BF16: misma arquitectura, contexto y licencia, pero con 113,7 GB de pesos frente a 34,3 GB en FP4. No se han encontrado en la informacion proporcionada otros modelos MoE FP4 de la misma categoria para comparar.

## Limitaciones y advertencias

- La cuantizacion FP4 puede degradar ligeramente la calidad respecto al modelo BF16; NVIDIA aplica QAD para mitigarlo, pero no publica la degradacion numerica en la informacion disponible.
- La model card indica que el modelo fue desarrollado para requisitos de terceros (Qwen) y no es propiedad de NVIDIA; el uso se rige por la licencia Apache 2.0 del modelo base.
- Solo hardware Blackwell y Linux estan oficialmente soportados; su uso en Ampere, Ada u otras plataformas no esta garantizado y puede no funcionar con los motores recomendados (vLLM con kernels FP4, HyperFlare).
- El repo pesa 152,4 GB aunque el checkpoint FP4 sea de 34,3 GB, lo que puede implicar ficheros adicionales (scales, calibracion u otros formatos); no se detalla su contenido.
- No se publica la lista de idiomas soportados ni evaluaciones especificas de sesgos, toxicidad o seguridad.
- Riesgo de alucinacion presente como en cualquier LLM de 35B; los benchmarks de evaluacion estan anunciados pero no cuantificados en la informacion disponible.
- La etiqueta "8-bit" en los tags de Hugging Face no coincide con la cuantizacion FP4 indicada en la model card; conviene verificar la precision real de cada tensor antes de dimensionar el despliegue.
- La capacidad de contexto de 1M tokens implica un KV cache muy grande en produccion; no hay datos de memoria o latencia a esa longitud.
- No se detalla si el modo de razonamiento extendido (thinking) se conserva tras la cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/Qwen4-35B-A3B-FP4-Local
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- NVIDIA HyperFlare: https://github.com/NVIDIA/hyperflare-inference
- Blog QAD (recuperacion de precision en baja precision): https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Nemotron-Post-Training-Dataset-v2: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- Coleccion Nemotron-Post-Training-v3: https://huggingface.co/collections/nvidia/nemotron-post-training-v3
- Coleccion Nemotron-Pretraining: https://huggingface.co/collections/nvidia/nemotron-pre-training-datasets
