# Xylolabs/Qwen3-VL-2B-Instruct-QCS6490

## Resumen

Xylolabs/Qwen3-VL-2B-Instruct-QCS6490 es una cuantizacion de Qwen/Qwen3-VL-2B-Instruct (vision-language de 2B parametros) compilada como binarios de contexto QNN para la NPU Hexagon HTP v68 de Qualcomm, apuntando a la plataforma DragonWing QCS6490. Se distribuye en formato ONNX para onnxruntime-qnn y se ejecuta sobre la NPU del SoC en lugar de la CPU o GPU.

El objetivo del paquete es habilitar inferencia multimodal imagen-texto en hardware de borde con presupuesto de memoria y thermico reducido. La vision tower se cuantiza en W8A16 (384x384, 552,5 MB) y el decoder de texto en W4A16 con KV en UINT8 y longitud de contexto de 1024 tokens (1082,7 MB). El autor reporta 85/96 aciertos en preguntas cortas frente a 89/96 del modelo original, y 119/132 numeros leidos correctamente en fotos de tablas y facturas.

Es relevante porque demuestra que un VLM de 2B puede correr integro en la NPU de un SoC movil/embebido (QCS6490), a 7,22 tokens/s generados y 188,45 tokens/s de prefill, con 244 MB de RSS en el decoder.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision tower + decoder autoregresivo tipo transformer, cuantizado para QNN (Hexagon HTP v68) |
| Parametros totales | 2B (modelo base Qwen3-VL-2B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | Vision W8A16; texto W4A16 con KV en UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / binarios de contexto QNN (onnxruntime-qnn), repo de 3,1 GB |

## Arquitectura y entrenamiento

El paquete es una cuantizacion post-entrenamiento del modelo base Qwen/Qwen3-VL-2B-Instruct (revision `89644892e4d8`), sin entrenamiento adicional reportado. Se compila a binarios de contexto QNN para ejecucion en la NPU Hexagon mediante onnxruntime-qnn. La vision tower se compara a nivel de W8A16 y procesa entradas de 384x384; el decoder de texto usa W4A16 con cache KV en UINT8 y contexto fijo de 1024.

El ajuste de cuantizacion se rehizo en la version del 2026-12-30 calibrando con mas texto y con respuestas generadas por el propio modelo; segun el autor, los aciertos en el conjunto de 96 preguntas pasan de 53 a 85. La vision tower se parte en tres ficheros y la capa de salida en dos, y el runner requiere `qnn_multipd.py`.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre imagenes (pipeline image-text-to-text).
- Comprension de imagenes de tablas y facturas con extraccion numerica (el autor reporta 119/132 numeros correctos).
- Conversacion multimodal de un turno o multi-turno dentro de 1024 tokens de contexto.
- Descripcion de imagenes mediante prompt de texto + fichero de imagen.
- Soporte multilingue limitado a ingles, chino y coreano.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico.
- No se documenta modo thinking, audio ni video.

## Casos de uso

- **Lectura de facturas y albaranes en punto de venta**: envio de una foto de factura y devolucion de los campos numericos; el paquete reporta 119/132 numeros correctos en 24 imagenes de tablas y facturas, suficiente para captura asistida con revision humana.
- **Descripcion de imagenes en dispositivos empotrados**: ejecucion local en una placa QCS6490 (DragonWing) con 244 MB de RSS en el decoder y 268 MB en la vision tower, sin depender de nube y con temperatura medida de 56-57 grados.
- **Accesibilidad en portatil o terminal self-service**: generacion de descripciones breves de imagenes capturadas por camara, con latencia de vision de 701,7 ms y 7,22 tokens/s de generacion.
- **Control de calidad visual en linea de produccion**: verificacion de textos o numeros en etiquetas dentro de 1024 tokens de contexto, usando la NPU para no competir con el proceso principal por la CPU.
- **Preguntas y respuestas sobre capturas de pantalla o documentos escaneados**: consultas cortas tipo VQA sobre la imagen subida, con el limite de contexto de 1024 tokens y respuestas acotadas a 160 tokens.
- **Clasificacion y etiquetado asistido de imagenes de catalogo**: uso de descripciones generadas para poblar metadatos en ingles o chino; encaja en hardware de borde con presupuesto de memoria inferior a 1 GB.

## Benchmarks y rendimiento

Medidos por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, vision 384x384 + texto con `ctx_len=1024`):

| Componente | Hardware | Precision | Binario | Latencia / throughput | RSS / Temp |
|---|---|---|---|---|---|
| Vision tower | QCS6490 DragonWing | W8A16 | 552,5 MB | 701,7 ms | 268 MB / 57,1 grados |
| Text decoder | QCS6490 DragonWing | W4A16 + KV UINT8 | 1082,7 MB (AR=1) | pp128 188,45 tok/s / tg32 7,22 tok/s | 244 MB / 56,7 grados |

Calidad reportada por el autor:

| Metrica | Cuantizado | Modelo original |
|---|---|---|
| Aciertos en 96 preguntas cortas | 85/96 | 89/96 |
| Numeros correctos en 24 imagenes de tablas y facturas | 119/132 | 121/132 |
| Respuestas que alcanzan el limite de 160 tokens | 8/96 | 2/96 |

No se publican resultados de benchmarks estandar (MMLU, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: SoC Qualcomm QCS6490 (placa DragonWing) con NPU Hexagon HTP v68; requiere la pila onnxruntime-qnn y, con fastrpc 1.0.7, el paquete `fastrpc-dev`.
- Memoria de los binarios: 552,5 MB (vision) + 1082,7 MB (decoder), repo total de 3,1 GB.
- RSS observado en dispositivo: 268 MB (vision) y 244 MB (text decoder).
- No se documenta ejecucion en GPU de escritorio (A100, H100, RTX 4090) ni en CPU convencional; los binarios QNN estan compilados para Hexagon.
- Despliegue: onnxruntime + onnxruntime-qnn, con el runner `run_qwen3_vl_qc.py` y `qnn_multipd.py` incluidos en el paquete; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento estimado en el dispositivo objetivo: prefill 188,45 tok/s (`pp128`) y generacion 7,22 tok/s (`tg32`), vision tower 701,7 ms por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Hardware objetivo | Licencia |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-2B-Instruct-QCS6490 | 2B | 1024 | W8A16 vision, W4A16 texto, QNN/ONNX | NPU Hexagon QCS6490 | Apache-2.0 |
| Qwen/Qwen3-VL-2B-Instruct | 2B | no disponible | pesos originales | generico | Apache-2.0 |
| Otros VLMs de 2B-3B (p. ej. familias Qwen-VL/PaliGemma) | no disponible | no disponible | no disponible | no disponible | no disponible |

Las unicas alternativas con datos verificables aqui son el propio modelo original Qwen3-VL-2B-Instruct, que supera al cuantizado en calidad (89/96 frente a 85/96) pero no esta compilado para NPU; el resto de comparaciones no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad frente al original: 85/96 frente a 89/96 en preguntas cortas y 119/132 frente a 121/132 en numeros.
- Mayor tendencia a divagar: 8 de 96 respuestas chocan con el limite de 160 tokens, frente a 2 del modelo original; el autor advierte explicitamente de repeticiones en respuestas largas.
- Contexto limitado a 1024 tokens, insuficiente para documentos extensos o conversaciones largas.
- Idiomas: solo ingles, chino y coreano declarados; el castellano no figura entre los idiomas soportados.
- Resolucion de vision fija a 384x384, con perdida de detalle en imagenes densas.
- Binarios especificos de QNN/Hexagon HTP v68: no son portables a GPU ni a otras arquitecturas sin recompilar.
- Requiere `tokenizers<1` y la pila onnxruntime-qnn; cambios de version de fastrpc pueden romper la ejecucion.
- Licencia Apache-2.0 heredada del modelo base; el proyecto es comunitario, no esta afiliado ni respaldado por Qualcomm.
- No se documentan evaluaciones de sesgos, seguridad ni tasas de alucinacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-QCS6490
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-vl-2b-instruct-qc/
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
