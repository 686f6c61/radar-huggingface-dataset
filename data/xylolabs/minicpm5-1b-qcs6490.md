# Xylolabs/MiniCPM5-1B-QCS6490

## Resumen

MiniCPM5-1B-QCS6490 es una distribucion cuantizada de openbmb/MiniCPM5-1B publicada por Xylolabs, empaquetada como binarios de contexto QNN de ONNX Runtime para ejecutarse sobre la NPU Hexagon de Qualcomm. El modelo base es un transformer de 1B de parametros orientado a generacion de texto en ingles, chino y coreano, y esta version lo adapta especificamente al SoC QCS6490 (Hexagon HTP v68), un chip habitual en dispositivos embebidos, placas industriales y plataformas DragonWing.

El paquete pesa 1,3 GB e incluye pesos en W4A16 con LM head de 8 bits y cache KV de 8 bits, con una longitud de contexto fijada en 1024 tokens. La relevancia de este lanzamiento reside en que demuestra inferencia de un LLM de 1B completamente en NPU de bajo consumo: en QCS6490 alcanza 611,27 tokens/s de prefill (pp128) y 22,04 tokens/s de generacion (tg32) con unos 176 MB de RSS y 59,8 °C de temperatura.

La licencia es Apache-2.0, heredada del modelo base. La model card advierte de dos incidencias conocidas a fecha 24 de diciembre de 2026: errores en operaciones aritmeticas (responder 371 a "23 * 17" en lugar de 391) y repeticiones en respuestas largas en coreano. El proyecto es independiente y no esta afiliado a Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base MiniCPM5-1B), ejecutado via ONNX Runtime QNN |
| Parametros totales | 1B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len fijado en el binario QNN) |
| Tipos de cuantizacion | W4A16 en pesos, LM head en 8 bits (W8), cache KV UINT8 |
| Idiomas soportados | Ingles (en), chino (zh), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (ONNX Runtime QNN), repo de 1,3 GB |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del MiniCPM5-1B de OpenBMB, que emplea arquitectura transformer con 1B de parametros totales. Esta distribucion no incluye informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, etapas de RLHF o DPO), por lo que esos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica de este paquete es el pipeline de cuantizacion y compilacion hacia la NPU Hexagon: pesos W4A16 con LM head cuantizado a 8 bits y cache KV tambien a 8 bits, compilados como binarios de contexto QNN para Hexagon HTP v68 en modo `burst`. Existen dos variantes de binario segun el factor de autoregresion: `AR=1` (549,6 MB) y `AR=64` (350,4 MB), disenadas para distintos compromisos de memoria y rendimiento.

## Capacidades

- Generacion de texto autoregresiva en ingles, chino y coreano.
- Razonamiento general y respuesta a preguntas de cultura y conocimiento.
- Soporte limitado de capacidades aritmeticas: la model card reporta errores en multiplicaciones.
- Ejecucion en NPU Qualcomm Hexagon mediante ONNX Runtime QNN, sin requerir GPU dedicada.
- Inferencia en memoria muy reducida (RSS de 176 MB en QCS6490).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente de voz o chat en dispositivos embebidos: con 22 tokens/s de generacion y 176 MB de RSS, el modelo cabe en el presupuesto de memoria de un SoC QCS6490 y permite respuesta conversacional en tiempo real en ingles, chino o coreano.
- Traduccion breve y resumen de textos cortos: el contexto de 1024 tokens limita el uso a parrafos, mensajes o notas; el prefill a 611 tokens/s permite procesar el texto de entrada con baja latencia en un dispositivo portatil.
- Clasificacion y etiquetado de mensajes en produccion industrial: con despliegue QNN en la NPU, se puede integrar un prompt de clasificacion en un pipeline de control de calidad o logistica sin anadir consumo de CPU significativo.
- PLN offline en aplicaciones moviles: el modelo se ejecuta sin conexion y sin GPUs, por lo que sirve para autocompletado, sugerencias y proceso de texto en apps Android o Linux embebido.
- Prototipado de agentes sencillos con salida estructurada: aunque la card no documenta tool calling, la generacion de respuestas en un formato fijo (JSON, etiquetas) puede enrutarse con prompts simples en tareas de extraccion de informacion.
- Pruebas de concepto de inferencia en dispositivo para investigacion: el paquete QNN es un escenario real y reproducible para evaluar la NPU Hexagon con un LLM de 1B, comparando precisiones y modos AR=1 frente a AR=64.

## Benchmarks y rendimiento

Mediciones realizadas por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV + W8 head | 549,6 MB / 350,4 MB | 611,27 | 22,04 | 176 MB / 59,8 °C |

Los valores de calidad en benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) no estan disponibles en la informacion proporcionada para esta cuantizacion. La unica referencia de calidad cualitativa es la incidencia documentada: de 10 preguntas de prueba, el modelo respondio 371 a "23 * 17" cuando la salida esperada era 391.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 176 MB de RSS medida durante la generacion en QCS6490 con el binario `AR=1` de 549,6 MB (en disco y en mapa de memoria).
- GPU/NPU recomendadas: NPU Qualcomm Hexagon HTP v68 (SoC QCS6490). Para otros aceleradores de Qualcomm la ejecucion no esta garantizada por el autor, que ha compilado especificamente para QCS6490.
- En GPU consumer (RTX 4090 y similares): no esta soportado por este paquete, que es ONNX Runtime QNN para NPU Hexagon; para GPU convendria usar el modelo base MiniCPM5-1B en ONNX o GGUF.
- Opciones de despliegue: ONNX Runtime con el proveedor `onnxruntime-qnn`, mediante el script `run_qnn_llm.py` incluido. La guia "Slowstart for humans" instala `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1` y `huggingface-hub`.
- Latencia y throughput medidos: 611,27 tokens/s de prefill en `pp128` y 22,04 tokens/s de generacion en `tg32`, con 176 MB de RSS y 59,8 °C en QCS6490.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Plataforma | Licencia |
|---|---|---|---|---|---|
| MiniCPM5-1B-QCS6490 (este) | 1B | 1024 | W4A16, W8 head, KV UINT8 | ONNX Runtime QNN, NPU Hexagon | Apache-2.0 |
| openbmb/MiniCPM5-1B (base) | 1B | no disponible | no disponible | GPU/CPU convencional | Apache-2.0 |
| Otros LLM de ~1B en embebido (p. ej. variantes QNN de Llama 3.2 1B) | 1B | variable | W4A16 | QNN Hexagon | licencias de cada modelo |

No se dispone de datos de rendimiento ni de resultados de benchmarks comparativos entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros y formato de despliegue.

## Limitaciones y advertencias

- Incidencia conocida: errores en aritmetica; en las pruebas del autor respondio 371 a "23 * 17" frente a 391 del modelo original.
- Incidencia conocida: en coreano, respuestas largas pueden quedar atascadas repitiendo una misma palabra hasta agotar los tokens.
- Contexto limitado a 1024 tokens; los prompts o historiales mas largos deben truncarse o resumirse.
- Idiomas: unicamente ingles, chino y coreano; no hay soporte documentado de castellano.
- Riesgo de alucinacion: al ser una cuantizacion a 4/8 bits sobre un modelo de 1B, la degradacion de calidad en tareas de razonamiento y calculo es plausible y ya se ha observado en aritmetica.
- Licencia Apache-2.0: permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente y no cuenta con soporte de Qualcomm; el autor no ofrece garantias.
- El paquete esta compilado para QCS6490; no es portable directamente a otras NPUs sin recompilacion de los binarios de contexto.
- Cualquier integracion en produccion deberia validar tareas sensibles a calculo numerico y a generacion larga en coreano hasta que se resuelvan las incidencias documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-1B-QCS6490
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B (revision `ac83f813ba7da263c51a9f3ec37c2072597e54af`)
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/minicpm5-1b-qc/
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantizacion (referenciado en la card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (en el repositorio del modelo)
- Documentacion de ONNX Runtime QNN: no disponible en la informacion proporcionada
- Paper del modelo base: no disponible en la informacion proporcionada
