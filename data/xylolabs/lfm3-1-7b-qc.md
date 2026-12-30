# Xylolabs/LFM3-1.7B-QC

## Resumen

LFM3-1.7B-QC es una cuantizacion en formato QNN (Qualcomm Neural Network) del modelo LiquidAI/LFM3-1.7B, desarrollada por Xylolabs para su ejecucion sobre la NPU Hexagon de SoCs Qualcomm. El paquete contiene binarios de contexto QNN listos para consumir desde ONNX Runtime con el ejecutor QNN, sin necesidad de recompilar el grafo en el dispositivo. Los pesos se almacenan en W4A16, con puertas de atencion, LM head y cache KV en 8 bits y una longitud de contexto fijada en 1024 tokens.

El modelo base es un LFM3 de 1,7 B parametros con soporte nativo de ingles, coreano, chino y japones, distribuido bajo la licencia LFM Open License v1.0. La aportacion de Xylolabs no es el modelo en si, sino el flujo de despliegue en hardware Qualcomm de gama baja, con un plugin de ejecucion (`run_lfm3_qc.py`) y metricas medidas sobre una placa QCS6490 DragonWing. Los pesos se recalibraron el 29 de diciembre de 2026 con mas texto de calibracion y respuestas del propio modelo, elevando la tasa de acierto de 68 a 88 sobre 92 preguntas de prueba.

Es relevante porque demuestra inferencia de un LLM de 1,7 B en un SoC de borde con consumo y memoria reducidos: 257 MB de RSS, 54,3 °C y 10,8 tokens/s de generacion en el modo `burst` de HTP v68, con una ventana practica de 1024 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base LFM3; empaquetado como binarios de contexto QNN sobre ONNX Runtime |
| Parametros totales | 1,7 B (segun nombre y modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 (pesos en 4 bits, activaciones en 16 bits); puertas de atencion, LM head y cache KV en UINT8/W8 |
| Idiomas soportados | ingles, coreano, chino, japones |
| Licencia | LFM Open License v1.0 (campo `license: other`, `license_name: lfm1.0`) |
| Formato de pesos | Binarios de contexto QNN (`.bin`) y grafo ONNX con custom op `qnn`; repositorio de 2,3 GB |
| Libreria | onnxruntime / onnxruntime-qnn |
| Hardware objetivo | NPU Qualcomm Hexagon (HTP v68 en QCS6490 DragonWing) |
| Tamano de los binarios | 1.005,5 MB (`AR=1`) / 747,7 MB (`AR=64`) |

## Arquitectura y entrenamiento

El modelo base, LiquidAI/LFM3-1.7B, se distribuye como un transformer de 1,7 B parametros; la model card no detalla la arquitectura interna ni los datos de entrenamiento, por lo que no se dispone de informacion sobre numero de tokens, composicion del dataset o etapas de RLHF/DPO.

La cuantizacion de Xylolabs se realizo en dos pasos: primero se genero el grafo ONNX y despues se compilaron binarios de contexto QNN dirigidos a Hexagon HTP v68. Los pesos se cuantizaron a 4 bits con activaciones en 16 bits, mientras que se mantuvieron en 8 bits las puertas de atencion, la LM head y la cache KV, con el objetivo de preservar la fidelidad numerica en las operaciones mas sensibles. El contexto quedo fijado en 1024 tokens. Los pesos se recalibraron el 29 de diciembre de 2026 con mas texto y con respuestas generadas por el propio modelo, de modo que el modelo acierta 88 de 92 preguntas de prueba con un maximo de 600 tokens por respuesta, frente a 68 antes de la recalibracion. La capa de salida se divide ahora en dos ficheros.

## Capacidades

- Generacion de texto autoregresiva en ingles, coreano, chino y japones.
- Razonamiento y respuesta a preguntas cortas, con respuestas autocontenidas de hasta 600 tokens segun los datos de calibracion.
- Ejecucion sobre NPU Hexagon mediante ONNX Runtime y el plugin QNN, con decode en modo `burst`.
- Dos variantes de binario segun el factor de autoregresion (`AR=1` y `AR=64`), ligadas al rendimiento de prefill y decode.
- Ejecucion de multiples prompts en una sola carga del modelo mediante el argumento `--prompt` repetido.
- No hay evidencia en la informacion disponible de soporte de tool calling, agentes, vision, audio ni modo de pensamiento.

## Casos de uso

- Asistentes embebidos en dispositivos con SoC Qualcomm: el paquete se ejecuta en la NPU Hexagon sin GPU y con 257 MB de RSS, adecuado para terminales de mano, paneles industriales o equipos de punto de venta.
- Clasificacion y resumen de documentos cortos en el borde: con 1024 tokens de contexto y respuestas de hasta 600 tokens, sirve para resumir ordenes de trabajo, tickets o notas de campo en el propio dispositivo.
- Generacion de respuestas en ingles, coreano, chino y japones para interfaces de usuario multilingues en hardware de bajo consumo.
- Pruebas y validacion de pipelines QNN: los binarios permiten medir throughput (`pp128` = 240,07 tokens/s, `tg32` = 10,80 tokens/s) y latencia antes de integrar un modelo en produccion.
- Prototipado de asistentes offline: el flujo de descarga y ejecucion con `run_lfm3_qc.py` permite demos sin conexion a red ni servicios externos.
- Investigacion en despliegue cuantizado W4A16 sobre NPUs: los datos de acierto (88 de 92) permiten comparar degradacion por cuantizacion frente al modelo base de 1,7 B.

## Benchmarks y rendimiento

Mediciones publicadas por el autor sobre QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (`AR=1` / `AR=64`) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp | Respuestas correctas / originales |
|---|---|---:|---:|---:|---|---:|
| QCS6490 DragonWing | W4A16 + UINT8 KV + W8 head | 1.005,5 MB / 747,7 MB | 240,07 | 10,80 | 257 MB / 54,3 °C | 88 de 92 / 85 de 92 |

Cuatro de las 96 preguntas se excluyeron porque sus contenidos aparecian en los prompts de calibracion. El benchmark completo y el desglose de precision estan en `BENCHMARKS.md`.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (medido en QCS6490 DragonWing). No se ha publicado ejecucion en GPU o CPU.
- Memoria: 257 MB de RSS durante la prueba; huella del paquete de binarios entre 747,7 MB (`AR=64`) y 1.005,5 MB (`AR=1`).
- GPU recomendadas: no aplica; el modelo esta compilado para NPU, no para CUDA o ROCm.
- Opciones de despliegue: ONNX Runtime con `onnxruntime-qnn`; el repositorio incluye `run_lfm3_qc.py`. Requiere `fastrpc` 1.0.7 en la placa y, en ese caso, `sudo apt install fastrpc-dev`.
- Throughput observado: 240,07 tokens/s de prefill (`pp128`) y 10,80 tokens/s de generacion (`tg32`) en modo `burst`.
- Consumo termico observado: 54,3 °C durante la ejecucion.
- No hay datos publicados de ejecucion en vLLM, llama.cpp, Ollama o TGI; el formato QNN no es portable a esos motores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Liquidado/NPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LFM3-1.7B-QC (Xylolabs) | 1,7 B | 1024 | W4A16, KV UINT8 | Hexagon HTP v68 | LFM 1.0 | Hugging Face, 413 descargas |
| LiquidAI/LFM3-1.7B | 1,7 B | no disponible | pesos originales | no | LFM 1.0 | Hugging Face |
| Otros 1,7 B cuantizados (p. ej. Gemma 2B, Qwen2.5-1.5B) | ~1,5-2 B | variable | GGUF / AWQ / GPTQ | principalmente GPU/CPU | segun modelo | Hugging Face |

No hay resultados de benchmarks comparativos entre LFM3-1.7B-QC y los modelos alternativos en la informacion disponible; las unicas cifras publicadas son las del propio autor sobre QCS6490.

## Limitaciones y advertencias

- Ventana de contexto fijada en 1024 tokens: no apta para conversaciones largas, RAG con documentos extensos ni tareas que requieran contexto amplio.
- Dirigido exclusivamente a NPU Qualcomm Hexagon; en hardware sin NPU compatible no puede ejecutarse. Los binarios QNN estan compilados para HTP v68 y pueden no ser compatibles con otras generaciones de HTP.
- Cuantizacion agresiva (W4A16 con KV y LM head en 8 bits): la evaluacion del autor muestra 88 de 92 aciertos frente a 85 del modelo original en el mismo conjunto, lo que indica una ligera perdida de fidelidad.
- Riesgo de alucinacion propio de un modelo de 1,7 B, especialmente en tareas de conocimiento factual y razonamiento de multiples pasos.
- Idiomas limitados a ingles, coreano, chino y japones; no hay soporte declarado de castellano.
- Licencia LFM Open License v1.0: es necesario revisar terminos, condiciones de uso comercial y obligaciones de atribucion antes de desplegar en produccion.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Qualcomm; las marcas Dragonwing y Hexagon son propiedades de Qualcomm Incorporated.
- Dependencia de `fastrpc` 1.0.7 y de versiones especificas de `tokenizers` (inferiores a 1) y `onnxruntime-qnn`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LFM3-1.7B-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B (revision `f382538cba9c99c6706a608e91c567c7b530b751`)
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/lfm3-1.7b-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: https://huggingface.co/Xylolabs/LFM3-1.7B-QC/blob/main/LICENSE
- Aviso legal y atribucion: https://huggingface.co/Xylolabs/LFM3-1.7B-QC/blob/main/NOTICE
