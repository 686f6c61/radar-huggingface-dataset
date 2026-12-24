# Xylolabs/MiniCPM5-1B-QCS6490

## Resumen

MiniCPM5-1B-QCS6490 es una cuantizacion de openbmb/MiniCPM5-1B empaquetada como binarios de contexto QNN para ejecutarse en la NPU Hexagon de Qualcomm. La publica Xylolabs, un proyecto comunitario independiente no afiliado a Qualcomm, y su objetivo es llevar el modelo base al chip QCS6490 (Hexagon HTP v68) usando onnxruntime-qnn.

El paquete aplica cuantizacion W4A16 en los pesos, con cabecera LM en 8 bits y cache KV en 8 bits con `ctx_len=1024`. Ocupa 1,3 GB en el repositorio y los binarios medidos son de 549,6 MB (AR=1) y 350,4 MB (AR=64), con un consumo de RSS de 176 MB sobre QCS6490 en modo burst.

Su relevancia practica es concreta: demuestra que un modelo de 1B puede ejecutarse en NPU de gama baja con 22 tokens/s de generacion y 611 tokens/s de prefill, aunque el autor documenta un fallo conocido de multiplicacion (23 * 17 devuelto como 371) y bucles de repeticion en respuestas coreanas largas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LLM del modelo base MiniCPM5-1B) |
| Parametros totales | aproximadamente 1B (segun nombre y modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens en el paquete QNN (cache KV de 8 bits) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), cabecera LM UINT8, cache KV UINT8 |
| Idiomas soportados | ingles, chino, coreano |
| Licencia | Apache-2.0 (heredada de openbmb/MiniCPM5-1B) |
| Formato de pesos | ONNX y binarios de contexto QNN (onnxruntime-qnn) |

## Arquitectura y entrenamiento

El modelo base es openbmb/MiniCPM5-1B, un LLM transformer de aproximadamente 1B de parametros. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

El trabajo de Xylolabs es de cuantizacion y compilacion para el backend QNN: pesos en 4 bits con activaciones de 16 bits, cabecera de proyeccion en 8 bits y cache KV tambien en 8 bits, con una ventana fija de 1024 tokens. Los binarios se generan para Hexagon HTP v68 en modo burst, ejecutandose a traves de onnxruntime-qnn. Se ofrece un guion `run_qnn_llm.py` que carga el paquete y ejecuta generacion de texto.

## Capacidades

- Generacion de texto autoregresiva en ingles, chino y coreano.
- Ejecucion de inferencia en NPU Qualcomm Hexagon (HTP v68) con onnxruntime-qnn.
- Prefill y decodificacion optimizados para ARM y NPU: ambos se soportan segun los binarios AR=1 y AR=64.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Inferencia en dispositivo IoT con NPU Qualcomm: el paquete esta preparado para QCS6490 y se ejecuta con onnxruntime-qnn sin GPU dedicada, con un consumo de 176 MB de RSS.
- Asistentes de voz y texto embebidos: la ventana de 1024 tokens es suficiente para respuestas cortas y comandos en dispositivos de gama baja.
- Clasificacion y resumen de texto en edge: prefill de 611 tokens/s permite procesar entradas cortas con latencia de subsegundo en NPU.
- Generacion offline en ingles, chino o coreano: el paquete no requiere conectividad externa y se descarga como repositorio unico de 1,3 GB.
- Evaluacion de cuantizacion W4A16 sobre modelos 1B: los benchmarks de prefill/generacion y el aviso de regresion en aritmetica sirven como referencia para calibrar cuantizaciones similares.
- Prototipos de demos en sistemas Qualcomm DragonWing: se puede usar el paquete para validar el flujo completo (descarga, compilacion OK, ejecucion via `run_qnn_llm.py`) antes de desplegar en NPU mas potentes.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tok/s) | tg32 (tok/s) | RSS / Temperatura |
|---|---|---|---:|---:|---|
| QCS6490 DragonWing | W4A16 + KV UINT8 + cabecera W8 | 549,6 MB / 350,4 MB | 611,27 | 22,04 | 176 MB / 59,8 °C |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU Qualcomm Hexagon HTP v68 (QCS6490), modo burst recomendado.
- Binarios de contexto de 549,6 MB (AR=1) o 350,4 MB (AR=64); repositorio completo de 1,3 GB.
- Memoria RSS medida de 176 MB durante la ejecucion.
- Requiere onnxruntime y onnxruntime-qnn, mas numpy, `tokenizers<1` y huggingface-hub.
- No hay datos publicados sobre rendimiento en GPUs consumer (RTX 4090, etc.) ni sobre despliegue en vLLM, llama.cpp o TGI: el paquete esta orientado a onnxruntime-qnn.
- Throughput medido: 611,27 tok/s de prefill sobre 128 tokens y 22,04 tok/s de generacion sobre 32 tokens; temperatura de 59,8 °C.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / backend | Licencia |
|---|---|---|---|---|
| Xylolabs/MiniCPM5-1B-QCS6490 | ~1B | 1024 | ONNX + QNN (Hexagon) | Apache-2.0 |
| openbmb/MiniCPM5-1B | ~1B | no disponible | safetensors / PyTorch | Apache-2.0 |
| Otros paquetes QNN de 1B | no disponible | no disponible | ONNX + QNN | no disponible |

No hay datos de rendimiento comparado con otros paquetes QNN en la informacion disponible.

## Limitaciones y advertencias

- Fallo aritmetico documentado: en la comprobacion del autor del 24 de diciembre de 2026, el paquete respondio 23 * 17 con 371 cuando el modelo original da 391.
- Bucle de repeticion en coreano: en una respuesta larga el modelo repitio una misma palabra hasta alcanzar el limite de tokens.
- La cuantizacion W4A16 y la cache KV en 8 bits degradan la fidelidad frente al modelo base; ambos fallos son sintoma de ello.
- Contexto fijo de 1024 tokens: no apto para entradas largas ni conversaciones multi-turno extensas.
- Idiomas limitados a ingles, chino y coreano; no se documenta soporte de espanol.
- Licencia Apache-2.0 heredada del modelo base; los binarios QNN deben tratarse como derivados del modelo base.
- Proyecto comunitario no afiliado ni respaldado por Qualcomm; las marcas Qualcomm y Hexagon son de Qualcomm Incorporated.
- El estado del repositorio es reciente (creado el 14 de diciembre de 2026) con los fallos anteriores aun abiertos.
- No se documentan mecanismos de seguridad ni alineamiento adicionales; el riesgo de alucinacion es el del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-1B-QCS6490
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/minicpm5-1b-qc/
- Benchmarks del autor: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio del metodo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
