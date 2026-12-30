# Xylolabs/NVIDIA-Nemotron-3-Nano-4B-QC

## Resumen

NVIDIA-Nemotron-3-Nano-4B-QC es un paquete de binarios QNN cuantizados del modelo nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16, preparado por Xylolabs para su ejecución sobre la NPU Qualcomm Hexagon mediante ONNX Runtime QNN. Se trata de un proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm, que adapta el modelo de lenguaje de 4B parámetros de NVIDIA a hardware móvil y de borde con cerca de 3.693,6 MB de binarios totales.

El modelo base es un transformer híbrido Mamba-2 de 42 capas con atención GQA sin codificación posicional (NoPE) y MLP con activación ReLU al cuadrado, diseñado por NVIDIA como modelo pequeño unificado para tareas con y sin razonamiento. La cuantización usa formatos de 8 bits (W8A16) con estados Mamba-2 en UINT16 y caché KV en UINT8, dividida en 16 partes más una LM head en dos ficheros, repartidas en tres dominios de protección FastRPC con longitud de contexto de 1024 tokens.

Es relevante porque demuestra la ejecución de un modelo de lenguaje de 4B parámetros en una NPU de gama media (QCS6490 DragonWing, Hexagon HTP v68) con consumo reducido y sin GPU discreta, a costa de un throughput limitado (2,50 tok/s en prefill y 2,35 tok/s en decodificación). La versión de pesos del 30 de diciembre de 2026 mejora la precisión de 53 a 90 aciertos sobre 96 preguntas de prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Mamba-2, GQA sin posición (NoPE), MLP ReLU al cuadrado, 42 capas |
| Parametros totales | 4B (modelo base BF16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en los binarios QNN) |
| Tipos de cuantizacion | W8A16; estados Mamba-2 en UINT16, caché KV de atención en UINT8 |
| Idiomas soportados | inglés, coreano y multilingüe (según etiquetas del modelo base) |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | Binarios QNN (ONNX Runtime QNN), 16 partes W8A16 + LM head W8A16 en 2 ficheros |
| Tamaño del repositorio | 4,5 GB (binarios desplegados: 3.693,6 MB) |
| Librería de ejecución | onnxruntime / onnxruntime-qnn |
| Dominios FastRPC | 3 |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido que combina capas de atención con Mamba-2 en un total de 42 capas. La atención emplea GQA sin codificación posicional (NoPE), lo que elimina los embeddings rotatorios y depende del modelado de secuencia de Mamba-2 para la información posicional. El MLP utiliza activación ReLU al cuadrado (ReLU²). El modelo se entrenó desde cero por NVIDIA con fecha de corte de datos en septiembre de 2024, y está diseñado como un modelo unificado para razonamiento y no razonamiento, con control del trazado de razonamiento mediante prompt de sistema.

La cuantización de Xylolabs produce binarios para el compilador QNN de Qualcomm, con estado Mamba-2 almacenado en UINT16 y caché KV en UINT8, y pesos y activaciones en formato W8A16. La versión publicada el 30 de diciembre de 2026 se calibró con más texto y con las respuestas propias del modelo, elevando la precisión de 53 a 90 respuestas correctas de 96 preguntas, y se dividió en partes más pequeñas para facilitar la descarga. No se especifican detalles sobre RLHF, DPO ni la composición del dataset de entrenamiento en la información disponible.

## Capacidades

- Generación de texto con modelo unificado para tareas de razonamiento y no razonamiento.
- Control del modo de razonamiento mediante prompt de sistema (trazado de razonamiento opcional).
- Capacidad multilingüe orientada a inglés, coreano y otros idiomas.
- Aplicable a tareas de preguntas y respuestas, generación y clasificación de texto.
- No se documentan tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.
- Ejecución específica en NPU Qualcomm Hexagon mediante ONNX Runtime QNN y FastRPC.

## Casos de uso

- Asistentes de voz o texto en dispositivos móviles y de borde: ejecución local en la NPU QCS6490 sin conexión a la nube, con contexto de 1024 tokens suficiente para conversaciones cortas y comandos.
- Preguntas y respuestas en dispositivos industriales o de campo: el modelo responde a consultas técnicas con razonamiento opcional, sin depender de red, útil en entornos con conectividad limitada.
- Procesamiento de texto en tiempo real en hardware embebido: tareas como resumen de notas cortas, extracción de entidades o clasificación de mensajes en aplicaciones embebidas con presupuesto energético estricto.
- Automatización de documentación breve en coreano e inglés: generación de respuestas, plantillas o descripciones a partir de entradas cortas, aprovechando el soporte multilingüe.
- Evaluación de prototipos en NPU: integración en bancos de pruebas de Xylolabs (repositorio npu-benchmarks) para medir rendimiento y precisión en hardware DragonWing antes de desplegar en producción.
- Aplicaciones de privacidad local: inferencia totalmente en dispositivo, sin tráfico de datos fuera del terminal, adecuada para datos personales o confidenciales en teléfonos y equipos de borde.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, pp128 / tg32, ctx_len=1024, 3-PD AR=1):

| Hardware | Precision | Binarios (shards+cabeza) | Prefill (pp128) | Decodificacion (tg32) | RSS / Temp | Respuestas correctas / original |
| --- | --- | ---: | ---: | ---: | --- | ---: |
| QCS6490 DragonWing | W8A16 | 3.693,6 MB | 2,50 tok/s | 2,35 tok/s | 510 MB / 55,1 °C | 90 de 96 / 89 de 96 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los detalles completos de verificación están en BENCHMARKS.md del repositorio.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (QCS6490 DragonWing), con 3 dominios de protección FastRPC.
- Tamaño de binarios desplegados: 3.693,6 MB (16 partes W8A16 + LM head en 2 ficheros).
- Memoria RSS medida: 510 MB; temperatura medida: 55,1 °C.
- GPU dedicada: no aplica; el paquete está compilado para QNN/Hexagon, no para CUDA ni ROCm.
- Despliegue: ONNX Runtime QNN (`onnxruntime-qnn`, `numpy`, `tokenizers<1`, `huggingface-hub`), con FastRPC 1.0.7 y `fastrpc-dev` en la placa.
- Script de ejecución: `run_nemotron_h_qcs6490.py` dentro del repositorio.
- Latencia y throughput: 2,50 tok/s en prefill (pp128) y 2,35 tok/s en decodificación (tg32).
- No es ejecutable en GPU de consumo ni en x86 estándar sin adaptación, al ser binarios QNN específicos de Hexagon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3-Nano-4B-QC (este) | 4B | 1024 (QNN) | NVIDIA Nemotron Open Model License | Hugging Face, ONNX Runtime QNN | Binarios cuantizados para Hexagon NPU; 2,35 tok/s decode en QCS6490 |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | 4B | no disponible en la información | NVIDIA Nemotron Open Model License | Hugging Face, BF16 | Modelo base sin cuantizar; no ejecutable en NPU Hexagon sin compilación |
| Modelos QNN/Hexagon similares (Llama, Gemma pequeños) | 3B-8B | variable | variable | variable | No disponible en la información proporcionada |

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens en los binarios QNN, insuficiente para documentos largos o conversaciones extensas.
- Throughput bajo (2,50 tok/s prefill, 2,35 tok/s decode en QCS6490), no apto para aplicaciones interactivas de baja latencia.
- Específico de hardware: solo funciona en NPU Qualcomm Hexagon con soporte FastRPC; no es portable a GPU ni CPU estándar.
- Riesgo de alucinación inherente a modelos de 4B parámetros, agravado por la cuantización W8A16 y el contexto reducido.
- Sesgos desconocidos: no se documenta análisis de sesgo en la información disponible; el dataset de entrenamiento tiene corte en septiembre de 2024.
- Licencia NVIDIA Nemotron Open Model License con condiciones específicas de uso; revisar el enlace antes de uso comercial.
- Proyecto comunitario no afiliado a Qualcomm ni a NVIDIA; sin garantía de soporte ni actualizaciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; validación externa limitada.
- Los binarios se actualizaron el 30 de diciembre de 2026 y están divididos en partes más pequeñas; hay que redescargar el paquete completo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-4B-QC
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3-nano-4b-qc/
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq (activos del autor): https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Nemotron Developer Page: https://developer.nvidia.com/nemotron
- Colección de datasets de preentrenamiento: https://huggingface.co/collections/nvidia/nemotron-pre-training-datasets
- Colección de datasets de postentrenamiento v3: https://huggingface.co/collections/nvidia/nemotron-post-training-v3
- Papers referenciados: arxiv:2511.16664, arxiv:2504.03624, arxiv:2512.20856, arxiv:2512.20848, arxiv:2412.02595
