# Xylolabs/Qwen3-VL-8B-Thinking-QC

## Resumen

Qwen3-VL-8B-Thinking-QC es una cuantización del modelo multimodal Qwen3-VL-8B-Thinking de Qwen, publicada por Xylolabs y empaquetada como binarios de contexto QNN para la NPU Hexagon de Qualcomm. El modelo original es un modelo de vision-lenguaje de 8.000 millones de parámetros con pipeline de image-text-to-text, orientado a tareas que requieren razonamiento sobre imágenes mediante un modo de pensamiento (etiquetas think).

La particularidad de esta variante es su formato de despliegue: no distribuye pesos en safetensors ni GGUF, sino en binarios ONNX/QNN ejecutables con onnxruntime-qnn en aceleradores Hexagon HTP. El codificador de visión se exporta en precisión W8A16 con resolución 384x384 y el decodificador de texto en W4A16 con caché KV en UINT8 y una longitud de contexto de 1024 tokens.

Es relevante porque permite ejecutar un modelo de razonamiento visual de 8B en hardware embebido con NPU dedicada, como la plataforma QCS6490 DragonWing, algo que con pesos en punto flotante resultaría inviable por memoria y consumo. El repositorio ocupa aproximadamente 10 GB y se publica bajo licencia Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision encoder + text decoder) con modo de razonamiento; detalles internos del modelo base no disponible |
| Parametros totales | Aproximadamente 8.000 millones (según nombre del modelo base) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | 1024 tokens en el decodificador de texto cuantizado (ctx_len=1024); resolución de visión 384x384 |
| Tipos de cuantizacion | Vision encoder W8A16; text decoder W4A16; caché KV en UINT8; exportación QNN para Hexagon HTP |
| Idiomas soportados | Inglés (en), chino (zh), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN / ONNX para onnxruntime-qnn (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-8B-Thinking es un modelo de vision-lenguaje de la familia Qwen3-VL, que combina un codificador visual con un decodificador de texto transformer y soporta un modo de pensamiento explícito (etiquetas think) para tareas de razonamiento complejo. Los detalles concretos sobre número de tokens de entrenamiento, composición del dataset y métodos de alineación (RLHF, DPO) del modelo base no están disponibles en la información proporcionada.

Esta versión de Xylolabs es una cuantización posentrenamiento con destino específico: el codificador de visión se comprime con activaciones de 16 bits y pesos de 8 bits (W8A16), mientras que el decodificador de texto usa pesos de 4 bits y activaciones de 16 bits (W4A16), con la caché KV almacenada en UINT8. El artefacto se compila como binarios de contexto QNN que se ejecutan sobre el Hexagon Tensor Processor (HTP v68) en modo burst, mediante onnxruntime-qnn. Según el autor, el repositorio incluye un runner en Python (`run_qwen3_vl_qc.py` y `qnn_multipd.py` actualizados el 29 de diciembre de 2026) que gestiona la carga de pesos y el particionado entre el codificador de visión y el decodificador de texto.

## Capacidades

- Generación de texto a partir de imágenes y prompts (pipeline image-text-to-text).
- Razonamiento multimodal con etiquetas think, heredado del modelo base Thinking.
- Comprensión visual a resolución 384x384 en el codificador cuantizado.
- Generación de descripciones, respuestas a preguntas sobre imágenes y análisis de contenido visual.
- Multilingüe limitado a inglés, chino y coreano.
- Soporte de tool calling y agentes: no disponible en la información proporcionada para esta cuantización.
- Capacidades de audio: no disponibles.

## Casos de uso

- Inspección visual en dispositivos embebidos: el modelo puede ejecutarse íntegramente en la NPU Hexagon de una placa QCS6490 para describir o clasificar imágenes capturadas por cámara, con 924,3 ms de latencia en el codificador de visión y unos 2,61 tokens/s en generación, adecuado para tareas no interactivas.
- Asistencia offline en kioscos o terminales industriales: al no requerir conexión a la nube, permite generar respuestas sobre imágenes de producto o de estado de máquinas en entornos con conectividad limitada.
- Moderación de contenido visual en el borde: el modelo puede analizar imágenes localmente antes de enviarlas a un servidor, reduciendo ancho de banda y preservando privacidad.
- Prototipado de pipelines de visión-lenguaje en NPU: con `onnxruntime-qnn` y los binarios QNN listos, un equipo puede validar flujos de razonamiento visual sobre hardware Qualcomm antes de portar a producción.
- Documentación de accesibilidad: generación automática de descripciones de imágenes en dispositivos de bajo consumo para sistemas de lectura de pantalla o etiquetado.
- Investigación en cuantización y compresión: el formato W8A16/W4A16 con KV en UINT8 y la comparativa publicada en npu-benchmarks sirven como referencia reproducible para estudiar el impacto de la cuantización en modelos multimodales de 8B.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo burst, visión 384x384 y ctx_len=1024):

| Componente | Hardware | Precisión | Binario | Velocidad / latencia | RSS / temperatura |
|---|---|---|---|---|---|
| Vision tower | QCS6490 DragonWing | W8A16 | 760,7 MB | 924,3 ms | 639 MB / 52,0 °C |
| Text decoder | QCS6490 DragonWing | W4A16 + KV UINT8 | 4.293,5 MB (AR=1) | pp128 61,41 t/s; tg32 2,61 t/s | 604 MB / 52,0 °C |

No se han publicado resultados comparativos de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos anteriores miden únicamente rendimiento de ejecución en la NPU.

## Requisitos de hardware

- VRAM equivalente en NPU: el decodificador ocupa un binario de 4.293,5 MB y el codificador de visión 760,7 MB, con un consumo de memoria del proceso (RSS) de aproximadamente 604–639 MB en las mediciones del autor.
- Hardware objetivo: NPU Hexagon HTP v68, probado en la plataforma QCS6490 DragonWing de Qualcomm; el formato QNN no es ejecutable en GPU NVIDIA ni en CPU genérica sin una reexportación.
- No cabe en GPU consumer (RTX 4090 y similares) en este formato: la distribución es específica para Hexagon y no publica pesos safetensors ni GGUF.
- Despliegue: onnxruntime con el paquete onnxruntime-qnn, además de numpy, tokenizers (<1), pillow y huggingface-hub para descargar los pesos.
- Latencia: 924,3 ms para la torre de visión por imagen; 61,41 tokens/s en prefilling de 128 tokens; 2,61 tokens/s en generación de 32 tokens.
- No disponible: requisitos para GPU discreta o CPU, pues el autor no distribuye variantes para esos destinos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-8B-Thinking-QC (esta versión) | ~8B | 1024 tokens (cuantizado) | QNN / ONNX (Hexagon) | Apache-2.0 | Hugging Face, requiere NPU Qualcomm |
| Qwen/Qwen3-VL-8B-Thinking (base) | ~8B | Contexto original del modelo base (no disponible aquí) | Safetensors (no confirmado aquí) | Apache-2.0 | Hugging Face, ejecutable en GPU/CPU mediante frameworks estándar |
| Otros modelos VL de ~7-8B (p. ej. Llama 3.2 Vision 11B, Qwen2.5-VL-7B) | ~7-11B | No disponible en esta ficha | Safetensors, GGUF | Licencias variables (Llama Community para 3.2; Apache-2.0 para Qwen2.5) | Hugging Face |

La diferencia clave frente al modelo base es el compromiso memoria-desempeño: la cuantización reduce el peso del decodificador a 4 bits y limita el contexto a 1024 tokens, con lo que se pierde profundidad conversacional frente a la versión de punto flotante, pero se gana compatibilidad con NPUs de baja potencia.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens en el decodificador cuantizado: insuficiente para conversaciones multi-turno largas o documentos extensos.
- Vocabulario restringido a inglés, chino y coreano; no se declara soporte de español.
- La cuantización W4A16 del decodificador y W8A16 del codificador puede degradar la calidad de las respuestas frente al modelo base en punto flotante; no se han publicado evaluaciones de calidad asociadas.
- Requiere hardware Qualcomm Hexagon HTP; no es ejecutable directamente en GPU NVIDIA, AMD o CPU sin reexportación.
- Es un proyecto comunitario de Xylolabs y no está afiliado ni respaldado por Qualcomm Incorporated; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm.
- Riesgo de alucinación inherente a modelos de lenguaje de 8B con razonamiento; el modo thinking puede aumentar la longitud de la respuesta y el tiempo de generación (2,61 tokens/s en NPU).
- No se ofrecen garantías de precisión en tareas críticas ni evaluaciones de sesgos publicadas.
- La licencia Apache-2.0 permite uso comercial, pero los binarios se distribuyen sin garantía; revisar el NOTICE para atribuciones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Thinking-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Thinking
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-8b-thinking-qc/
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio Tensix BFP GPTQ (referenciado en el README): https://github.com/XylolabsInc/tensix-bfp-gptq
