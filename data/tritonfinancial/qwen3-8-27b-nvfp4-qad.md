# Tritonfinancial/Qwen3.8-27B-NVFP4-QAD

## Resumen

Tritonfinancial/Qwen3.8-27B-NVFP4-QAD es una version cuantizada del modelo Qwen3.8-27B de Alibaba, preparada por el usuario Tritonfinancial mediante la herramienta NVIDIA Model Optimizer (ModelOpt). El proceso aplicado es una destilacion consciente de la cuantizacion (quantization-aware distillation, QAD), que recupera precision tras reducir los pesos a formato NVFP4 (punto flotante de 4 bits con escalas compartidas por bloque). El resultado es un checkpoint de 27.728.983.792 parametros con un peso en repositorio de 19,9 GB, pensado para inferencia de bajo coste en hardware NVIDIA Blackwell.

El modelo base es un transformer autorregresivo de la familia Qwen3.5 (`Qwen3_5ForConditionalGeneration`), con una ventana de contexto de hasta 262.144 tokens y capacidad multimodal de entrada (texto, imagen y video), aunque la salida es exclusivamente textual. La cuantizacion NVFP4 reduce a la mitad el espacio frente a FP8 y a una cuarta parte frente a BF16, lo que permite desplegar un modelo de 27B en una sola GPU Blackwell manteniendo un rendimiento cercano al original gracias al proceso QAD.

Es relevante ahora porque combina tres factores poco frecuentes en un mismo artefacto: cuantizacion de 4 bits de NVIDIA lista para produccion, contexto extremo de 256K tokens y soporte de motores de inferencia modernos como vLLM y SGLang. La model card declara uso comercial y no comercial bajo la NVIDIA Open Model Agreement, con el modelo base sujeto a Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (`Qwen3_5ForConditionalGeneration`) |
| Parametros totales | 27.728.983.792 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (entrada y salida configurable) |
| Tipos de cuantizacion | NVFP4 (4 bits) con QAD; checkpoint etiquetado tambien como 8-bit en metadatos |
| Idiomas soportados | no disponible en la model card (datos de entrenamiento en ingles) |
| Licencia | nvidia-open-model-license (modelo base Qwen3.8-27B bajo Apache 2.0) |
| Formato de pesos | safetensors |
| Version del modelo | NVFP4 QAD 1.0, cuantizado con NVIDIA-ModelOpt v0.48.0 |
| Modalidad de entrada | Texto, imagen (RGB), video (MP4/WebM) |
| Modalidad de salida | Texto |
| Hardware soportado | NVIDIA Blackwell (probado en GB300) |
| Motores de inferencia | vLLM, SGLang |
| Sistema operativo | Linux |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.8-27B original: un transformer autorregresivo de tipo `Qwen3_5ForConditionalGeneration` con 27B parametros. No se especifica en la informacion disponible si emplea mezcla de expertos, atencion lineal u otras variantes; la model card solo confirma la familia arquitectonica y el numero de parametros. La ventana de contexto alcanza los 262.144 tokens tanto en entrada como en salida configurable, lo que situa al modelo en la gama de contexto largo.

El entrenamiento adicional respecto al modelo base consiste en la destilacion consciente de la cuantizacion (QAD) aplicada por NVIDIA ModelOpt v0.48.0. El dataset de calibracion es Nemotron-Post-Training-Dataset-v3 (conversaciones multiturno de tematica diversa, recopiladas y etiquetadas de forma automatica). El dataset de entrenamiento declarado es Nemotron-Cascade-2-SFT-Data, con 1.260 millones de tokens de texto en ingles que cubren matematicas, ciencia, chat, seguimiento de instrucciones, seguridad, agente conversacional, ingenieria de software y tareas de agente de terminal; la recopilacion y el etiquetado son hibridos (automatico, manual y sintetico). No se detalla si hubo RLHF o DPO adicionales sobre este checkpoint cuantizado.

## Capacidades

- Generacion de texto y conversacion multiturno con contexto de hasta 262.144 tokens.
- Razonamiento de nivel avanzado (evaluado en GPQA Diamond) y seguimiento de instrucciones complejas (IFBench).
- Codigo y tareas cientificas de programacion (evaluado en SciCode).
- Capacidades agenticas en entornos de terminal (evaluado en Terminal-Bench 2.1).
- Recuperacion en contexto largo (evaluado en AA-LCR).
- Entrada multimodal: texto, imagen y video; salida solo textual.
- Soporte de tool calling y function calling: no confirmado explicitamente en la model card, aunque el uso previsto incluye sistemas de agentes.
- Despliegue en vLLM y SGLang sobre NVIDIA Blackwell.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Sistemas de agentes autonomos: el modelo esta disenado para integrarse en pipelines de agentes que encadenan llamadas a herramientas y razonamiento multi-paso, con contexto de 256K tokens para mantener el estado de la tarea.
- Atencion al cliente automatizada: conversaciones multiturno de larga duracion gracias a la ventana de 262.144 tokens, con historial completo sin truncar.
- RAG sobre documentacion extensa: la ventana de contexto permite inyectar grandes volumenes de fragmentos recuperados sin recortes agresivos.
- Generacion de codigo en produccion: el modelo se evalua en SciCode y puede integrarse en pipelines de CI/CD para generacion y revision de codigo, con despliegue en vLLM o SGLang.
- Analisis de documentos con imagenes y video: la entrada multimodal permite procesar capturas, diagramas o fotogramas junto al texto para tareas de extraccion y resumen.
- Agentes de terminal y automatizacion de operaciones: Terminal-Bench 2.1 evalua la resolucion de tareas en entornos de linea de comandos, adecuado para asistentes de DevOps.
- Despliegue en una sola GPU Blackwell: al ocupar unos 19,9 GB en NVFP4, cabe en una GB300 o en GPUs Blackwell de gama alta, reduciendo el coste de servir un modelo de 27B.

## Benchmarks y rendimiento

La model card menciona los conjuntos de evaluacion (GPQA Diamond, IFBench, MMMU Pro, SciCode, Terminal-Bench 2.1, AA-LCR) pero no publica los resultados numericos en la informacion disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 19,9 GB de pesos en NVFP4; con overhead de activaciones y cache KV para contexto largo, se recomienda al menos 24-40 GB segun la longitud de contexto.
- GPU recomendadas: NVIDIA Blackwell (probado en GB300); el formato NVFP4 requiere soporte de arquitectura Blackwell.
- Cabe en GPU consumer: no confirmado; las GPUs consumer Blackwell (serie RTX 50) podrian soportar NVFP4, pero la model card solo declara compatibilidad con Blackwell de centro de datos.
- Opciones de despliegue: vLLM y SGLang (motores declarados); llama.cpp y Ollama no estan indicados como soportados para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tritonfinancial/Qwen3.8-27B-NVFP4-QAD | ~27B | 262.144 | NVFP4 (QAD) | nvidia-open-model-license | Hugging Face |
| Qwen/Qwen3.8-27B (base) | ~27B | 262.144 | BF16/FP8 (segun checkpoint) | Apache 2.0 | Hugging Face |
| nvidia/Qwen3.8-27B-NVFP4-QAD (original NVIDIA) | ~27B | 262.144 | NVFP4 (QAD) | nvidia-open-model-license | Hugging Face |

La comparativa se limita al modelo base y a la version oficial de NVIDIA, ya que no se dispone de datos de rendimiento de alternativas de la misma categoria en la informacion proporcionada. No se dispone de benchmarks comparativos numericos.

## Limitaciones y advertencias

- La cuantizacion NVFP4 puede introducir perdida de precision frente al modelo en BF16, aunque el proceso QAD mitiga parte de esa degradacion; no se publican metricas de la diferencia.
- El formato NVFP4 esta atado a hardware NVIDIA Blackwell; no es portable a GPUs Ampere, Hopper ni a CPUs.
- Los datos de entrenamiento declarados son exclusivamente en ingles, por lo que el rendimiento multilingue no esta garantizado ni documentado.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan tasas de error.
- La licencia NVIDIA Open Model Agreement impone condiciones de uso comercial distintas a Apache 2.0; hay que revisar sus terminos antes de desplegar en produccion.
- El checkpoint tiene 0 descargas y 0 likes, y el autor no es NVIDIA sino un usuario independiente; conviene validar la integridad de los pesos y la reproducibilidad de la cuantizacion.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad especificas.
- El contexto de 262.144 tokens incrementa el consumo de cache KV y puede requerir GPUs con mas memoria de la estimada solo para los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tritonfinancial/Qwen3.8-27B-NVFP4-QAD
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Version oficial NVIDIA: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4-QAD
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- Blog sobre quantization-aware training: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Dataset de calibracion Nemotron-Post-Training-Dataset-v3: https://huggingface.co/collections/nvidia/nemotron-post-training-v3
- Dataset de entrenamiento Nemotron-Cascade-2-SFT-Data: https://huggingface.co/datasets/nvidia/Nemotron-Cascade-2-SFT-Data
