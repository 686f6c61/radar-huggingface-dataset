# Xylolabs/Molmo3-4B-QC

## Resumen

Molmo3-4B-QC es un paquete de binarios de contexto QNN precompilados para el Hexagon HTP v68 (`soc_model=93`, `vtcm_mb=2`) que permite ejecutar el modelo vision-lenguaje allenai/Molmo3-4B sobre el SoC Qualcomm QCS6490 DragonWing. Lo publica Xylolabs como proyecto comunitario independiente, sin afiliación con Qualcomm, y deriva directamente de los pesos de Ai2 bajo licencia Apache 2.0.

El modelo base, Molmo3-4B, pertenece a la familia Molmo3 del Allen Institute for AI (Ai2), orientada a comprensión espacial y 3D: estimación de propiedades geométricas de bajo nivel (campo de visión, profundidad métrica, normales de superficie, correspondencias entre vistas), grounding 2D y 3D a partir de expresiones libres, razonamiento sobre acciones y affordances, y comprensión de imágenes, vídeos y múltiples imágenes. Existe también una variante de 8B.

La relevancia de este paquete concreto es que lleva un VLM de 4B parámetros a hardware edge de Qualcomm mediante cuantización W8A16 para el encoder visual y W4A16 para el decoder, con un runner autónomo en Python sobre ONNX Runtime con el execution provider QNN. Es una referencia práctica para despliegue en dispositivos embebidos con NPU Hexagon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM transformer: encoder visual de 378x378 y decoder de 36 capas; detalles internos del modelo base no disponibles en la informacion proporcionada |
| Parametros totales | 4B (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 1024 tokens en la configuracion del paquete QNN (`ctx=1024`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | W8A16 (encoder visual y LM head), W4A16 (decoder, 4 shards, `AR=64`/`AR=1`) |
| Idiomas soportados | no disponible; la quality check menciona EN/KO/math |
| Licencia | Apache 2.0 (heredada de allenai/Molmo3-4B) |
| Formato de pesos | Binarios de contexto QNN para Hexagon HTP v68, consumidos via `onnxruntime-qnn`; tamano del repo 6.0 GB |

## Arquitectura y entrenamiento

El paquete no reentrena el modelo: exporta y cuantiza allenai/Molmo3-4B para el backend QNN de Qualcomm. El encoder visual procesa 2 crops de 378x378 (392 tokens) en precision W8A16 con un binario de 762,8 MB. El decoder de 36 capas se reparte en 4 shards W4A16 (`AR=64`/`AR=1`) con un binario total de 2.006,8 MB, y el LM head se divide en 2 partes W8A16 (2.384,8 MB junto al decoder) distribuidas en 2 FastRPC PDs. La configuracion de contexto es de 1024 tokens.

Del modelo base Molmo3-4B se indica que esta entrenado con datasets publicos de terceros y con nuevos datasets que Ai2 liberará, y que mantiene las capacidades generales de imagen, vídeo y multi-imagen de Molmo2 junto con percepción geométrica y grounding 2D/3D. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO. El paquete QC incluye scripts de exportacion y un runner independiente (`run_molmo3_qcs6490.py`), con copyright de Jiyong Youn (hletrd) y Xylolabs Inc.

## Capacidades

- Comprensión de imágenes, vídeos y múltiples imágenes: QA, captioning, conteo, pointing y tracking en vídeo.
- Estimación de propiedades 3D de bajo nivel: campo de visión de cámara, profundidad métrica en un punto, normales de superficie y puntos correspondientes entre vistas.
- Grounding 2D y 3D desde expresiones libres: puntos, máscaras de segmentación, puntos con profundidad o normal, y cajas 3D.
- Razonamiento espacial y sobre acciones: pointing de affordances, instrucciones paso a paso ancladas en puntos y direcciones de movimiento (DoPoints), trayectorias y QA espacial y encarnado.
- Conversación multi-turno en pipeline `image-text-to-text`.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; las pruebas de calidad mencionan respuestas exactas en EN/KO/math.
- Capacidades especiales (modo thinking, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Inspección visual en dispositivos edge: ejecutar el VLM sobre un QCS6490 DragonWing con NPU Hexagon para clasificar o describir imágenes capturadas por una cámara local, sin depender de la nube, usando el encoder W8A16 de 762,8 MB y el decoder W4A16.
- Robótica y sistemas encarnados de bajo consumo: usar grounding 2D/3D y affordance pointing para que un agente identifique objetos y puntos de agarre en la escena a partir de una instrucción en lenguaje natural.
- Asistencia en tareas de mantenimiento con vídeo: aprovechar el soporte de vídeo y multi-imagen para localizar componentes y describir secuencias de pasos anclados en puntos (DoPoints) en una interfaz de campo.
- Analítica de escena con profundidad: estimar profundidad métrica y normales de superficie en cámaras de bajo coste para tareas de navegación o inventario espacial.
- Prototipado de VQA multilingüe en edge: validar respuestas de pregunta-respuesta visual en inglés, coreano y matemáticas, que son los casos verificados en la quality check del paquete.
- Integración en pipelines ONNX Runtime: desplegar el paquete con `onnxruntime-qnn` 2.9.0 y QNN 2.53.0 dentro de aplicaciones Python existentes en el dispositivo, con un runner autónomo incluido.

## Benchmarks y rendimiento

Datos medidos en vivo sobre QCS6490 DragonWing (`burst`, ONNX Runtime 1.32.0, `onnxruntime-qnn` 2.9.0, QNN 2.53.0, pico de 48,1 C):

| Etapa | Precision | Tamano binario | QCS6490 DragonWing | Quality check |
|---|---|---:|---:|---|
| Vision encoder (2 crops 378x378) | W8A16 | 762,8 MB | 2.536,4 ms mediana (carga 1.669,5 ms) | cos 0,9009 vs FP32 |
| Text decoder prefill (`pp128`) | W4A16 (4 shards) | 2.006,8 MB | 91,56 tok/s | VQA + EN/KO/math exact |
| Text decoder decode (`tg32`) | W4A16 + head W8A16 | 2.384,8 MB | 4,63 tok/s (VQA 4,68 tok/s) | 4/4 prompts exact |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: SoC Qualcomm QCS6490 DragonWing con NPU Hexagon HTP v68 (`soc_model=93`, `vtcm_mb=2`); los binarios QNN son especificos de esa configuracion.
- VRAM/RAM: no disponible; el repo ocupa 6,0 GB y los binarios suman aproximadamente 762,8 MB (encoder), 2.006,8 MB (decoder) y 2.384,8 MB (decoder + LM head).
- GPU recomendadas: no aplica al paquete QNN; para el modelo base no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no disponible para el paquete QNN; para el modelo base no disponible.
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn` con el runner `run_molmo3_qcs6490.py`; el modelo base tiene soporte nativo en Transformers >= 5.26 y un fork de vLLM (`allenai/molmo3-vllm`).
- Latencia y throughput: encoder 2.536,4 ms mediana (carga 1.669,5 ms); prefill 91,56 tok/s; decode 4,63 tok/s (VQA 4,68 tok/s) en QCS6490 DragonWing.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/backend | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Molmo3-4B-QC (este) | 4B | 1024 (config QNN) | QNN Hexagon HTP v68 | Apache 2.0 | Hugging Face, 21 descargas |
| allenai/Molmo3-4B | 4B | no disponible | Transformers nativo (>=5.26), vLLM | Apache 2.0 | Hugging Face |
| allenai/Molmo3-8B | 8B | no disponible | Transformers, vLLM | Apache 2.0 | Hugging Face, demo en Ai2 Playground |

No se dispone de datos de rendimiento comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Los binarios QNN estan compilados para una configuracion concreta de SoC (`soc_model=93`, `vtcm_mb=2`, HTP v68); no son portables a otros chips Qualcomm sin recompilacion.
- La ventana de contexto del paquete esta limitada a 1024 tokens, lo que restringe conversaciones largas y documentos extensos.
- La cuantizacion W4A16/W8A16 introduce perdida de precision: el encoder reporta similitud coseno de 0,9009 frente a FP32.
- El throughput de decode es bajo (4,63 tok/s), adecuado para respuestas cortas pero no para generacion extensa en tiempo real.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; son riesgos habituales de VLMs y deben evaluarse en el caso de uso concreto.
- Idiomas soportados no documentados formalmente; solo se verifican EN/KO/math en la quality check.
- Licencia Apache 2.0 permite uso comercial, pero el proyecto es comunitario e independiente: no hay soporte ni endoso de Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son de Qualcomm Incorporated.
- Dependencias sensibles a versiones: ONNX Runtime 1.32.0, `onnxruntime-qnn` 2.9.0, QNN 2.53.0, `tokenizers<1` y Python con `numpy`.

## Enlaces

- Paquete QC: https://huggingface.co/Xylolabs/Molmo3-4B-QC
- Modelo base: https://huggingface.co/allenai/Molmo3-4B
- Variante 8B: https://huggingface.co/allenai/Molmo3-8B
- Coleccion Molmo3: https://huggingface.co/collections/allenai/molmo3
- Paper: https://allenai.org/papers/molmo3
- Blog: https://allenai.org/blog/molmo3
- Codigo: https://github.com/allenai/molmo3
- vLLM: https://github.com/allenai/molmo3-vllm
- Demo: https://playground.allenai.org/?model=molmo3-8b
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
