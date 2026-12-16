# Xylolabs/Qwen3-VL-2B-Thinking-QC

## Resumen

Xylolabs/Qwen3-VL-2B-Thinking-QC es una cuantizacion del modelo multimodal Qwen/Qwen3-VL-2B-Thinking de Qwen, empaquetada como binarios de contexto QNN (Qualcomm Neural Network) para ejecutarse sobre la NPU Hexagon de Qualcomm. El modelo original es un vision-language model de 2.000 millones de parametros con modo de razonamiento ("thinking"), capaz de recibir imagenes y texto y generar respuestas de texto.

El paquete incluye dos componentes separados: un codificador de vision a resolucion 384x384 en precision W8A16 y un decodificador de texto en W4A16 con cache KV en UINT8 y longitud de contexto de 1024 tokens. El repositorio ocupa 3,0 GB e incluye un script de inferencia (`run_qwen3_vl_qc.py`) que usa `onnxruntime-qnn` para ejecutar los binarios sobre el acelerador.

Su relevancia radica en que permite llevar un modelo multimodal con razonamiento a hardware de borde con NPU Hexagon (por ejemplo, el SoC QCS6490 DragonWing), un escenario donde la inferencia en CPU seria demasiado lenta. Esta cuantizacion concreta esta orientada a despliegues en dispositivo, no a servidores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (transformer multimodal) del modelo base Qwen3-VL-2B-Thinking; empaquetado como binarios QNN |
| Parametros totales | 2.000 millones (modelo base, 2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len del decodificador de texto en esta cuantizacion) |
| Tipos de cuantizacion | Vision encoder W8A16; text decoder W4A16 con cache KV UINT8 |
| Idiomas soportados | en, zh, ko, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (ONNX/QNN, libreria onnxruntime) |
| Resolucion de vision | 384x384 |
| Tamano del repositorio | 3,0 GB |
| Pipeline | image-text-to-text |
| Hardware objetivo | Qualcomm Hexagon NPU (HTP v68 en QCS6490) |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-2B-Thinking es un transformer multimodal de Qwen que combina un codificador de vision con un decodificador de lenguaje y soporta un modo de razonamiento (etiquetas think). Esta version QC no reentrena el modelo: cuantiza los pesos del modelo base y los compila a binarios de contexto QNN para la NPU Hexagon.

La cuantizacion aplicada es mixta: el vision tower usa W8A16 (pesos de 8 bits, activaciones de 16 bits) con un binario de 551,7 MB, y el text decoder usa W4A16 (pesos de 4 bits, activaciones de 16 bits) con cache KV en UINT8 y un binario de 1076 MB con `AR=1`. El decodificador se limita a `ctx_len=1024`. No hay informacion en la model card sobre datos de entrenamiento, tokens vistos ni fases de RLHF/DPO; esos datos corresponden al modelo base Qwen3-VL-2B-Thinking y no se detallan en esta ficha.

## Capacidades

- Generacion de texto a partir de imagenes y texto (image-text-to-text).
- Razonamiento multimodal en modo thinking (etiquetas think del modelo base).
- Comprension de imagenes a resolucion 384x384.
- Generacion de texto multilingue (en, zh, ko y otros idiomas del modelo base).
- Capacidades de vision-lenguaje del modelo base Qwen3-VL-2B-Thinking (descripcion de imagenes, preguntas visuales, OCR y similares), sujetas a la cuantizacion y a la resolucion de 384x384.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada para esta cuantizacion.

## Casos de uso

- Asistente visual en dispositivo de borde: ejecucion local de preguntas sobre imagenes en un SoC con NPU Hexagon (QCS6490 DragonWing), sin conexion a la nube, aprovechando los binarios QNN y el bajo consumo de la NPU.
- Descripcion de imagenes en camaras o sensores industriales: el vision tower a 384x384 y 715,8 ms por inferencia permite describir capturas en un dispositivo empotrado con presupuesto de latencia de subsegundo.
- Accesibilidad en dispositivo: generacion de descripciones de escenas o lectura de texto en imagenes para usuarios con discapacidad visual, ejecutada localmente por privacidad.
- Clasificacion y verificacion visual en linea de produccion: inspeccion de imagenes con un modelo multimodal pequeno (2B) que cabe en memoria del dispositivo (RSS de 265 MB para vision y 245 MB para texto).
- Prototipado de aplicaciones multimodales en hardware Qualcomm: el script `run_qwen3_vl_qc.py` y la dependencia `onnxruntime-qnn` facilitan validar un flujo image-text-to-text sobre NPU antes de portar a produccion.
- Demos offline y entornos sin conectividad: el paquete completo (3,0 GB) se descarga una vez y se ejecuta localmente con `hf download`.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, vision 384x384 y texto con `ctx_len=1024`):

| Componente | Hardware | Precision | Binario | Velocidad / Latencia | RSS / Temp |
|---|---|---|---|---|---|
| Vision tower | QCS6490 DragonWing | W8A16 | 551,7 MB | 715,8 ms | 265 MB / 54,3 °C |
| Text decoder | QCS6490 DragonWing | W4A16 + KV UINT8 | 1076 MB (`AR=1`) | `pp128` 197,35 tokens/s; `tg32` 8,06 tokens/s | 245 MB / 54,3 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon, probado en QCS6490 DragonWing con HTP v68 en modo `burst`.
- Memoria: RSS de 265 MB para el vision tower y 245 MB para el text decoder durante la inferencia.
- Tamano en disco: repositorio de 3,0 GB; binarios de 551,7 MB (vision) y 1076 MB (texto, `AR=1`).
- GPU dedicadas (A100, H100, RTX 4090): no aplica; esta cuantizacion esta compilada para QNN/Hexagon, no para CUDA.
- Despliegue: `onnxruntime` + `onnxruntime-qnn`, con `numpy`, `tokenizers`, `pillow` y `huggingface-hub`; script `run_qwen3_vl_qc.py`.
- Latencia y throughput: vision tower 715,8 ms por imagen; text decoder 197,35 tokens/s en prefill (`pp128`) y 8,06 tokens/s en generacion (`tg32`).
- Temperatura registrada durante la medida: 54,3 °C.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-2B-Thinking-QC | 2B | 1024 tokens | NPU Hexagon (QNN) | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-VL-2B-Thinking (base) | 2B | no disponible en esta ficha | GPU/CPU generica | Apache-2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (GGUF, etc.) | 2B | depende de la cuantizacion | CPU/GPU | Apache-2.0 | no disponible |

No se dispone de datos de rendimiento de calidad para comparar con alternativas; la comparativa se limita a parametros, contexto, hardware y licencia.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens en esta cuantizacion, muy por debajo del modelo base; no apta para conversaciones largas ni documentos extensos.
- Resolucion de vision fijada en 384x384; imagenes de mayor resolucion requieren reescalado y pierden detalle.
- Cuantizacion agresiva (W4A16 en texto, W8A16 en vision) con posible degradacion de calidad frente al modelo base; no se han publicado evaluaciones de calidad.
- Rendimiento de generacion bajo: 8,06 tokens/s en `tg32`, lo que limita respuestas largas en tiempo real.
- Dependencia de hardware Qualcomm Hexagon (QNN); no es portable a GPU NVIDIA/AMD ni a CPU sin reconvertir.
- Riesgo de alucinacion inherente a modelos de 2B, especialmente en tareas visuales con imagenes complejas.
- Sesgos del modelo base Qwen3-VL-2B-Thinking no documentados en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria no afiliada a Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son de Qualcomm Incorporated.
- Repositorio sin descargas ni likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Thinking-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Thinking
- Revision del modelo base referenciada: https://huggingface.co/Qwen/Qwen3-VL-2B-Thinking/tree/33e0ad94c327808ebc7d3bbc97e78e600f1eeecd
- Repositorio de assets del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, sin URL directa disponible)
- Aviso de licencia: NOTICE (referenciado en la model card, sin URL directa disponible)
