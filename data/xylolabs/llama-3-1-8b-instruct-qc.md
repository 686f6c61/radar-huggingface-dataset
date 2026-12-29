# Xylolabs/Llama-3.1-8B-Instruct-QC

## Resumen

Llama-3.1-8B-Instruct-QC es una cuantizacion del modelo meta-llama/Llama-3.1-8B-Instruct (commit `0e9e39f249a1`) publicada por Xylolabs en formato de binarios de contexto QNN para la NPU Qualcomm Hexagon. Se trata de un decoder GQA de 32 capas con pesos en W4A16 (4 bits de peso, 16 bits de activacion) y cache KV en UINT8, orientado a ejecucion en hardware Qualcomm mediante onnxruntime-qnn, no en GPU convencional.

El modelo resuelve el despliegue de un LLM de 8.000 millones de parametros en SoCs Qualcomm (plataforma de referencia QCS6490 DragonWing, Hexagon HTP v68). La ventaja principal es el consumo de memoria: los binarios ocupan 4,06 GB con `AR=1` y 3,55 GB con `AR=64`, con un RSS de 499 MB y una temperatura de 52,0 °C en la placa de pruebas.

Es relevante ahora como ejemplo de LLM cuantizado para inferencia en el borde (edge) sobre NPU, pero el propio autor advierte de que esta build es defectuosa: acierta 71 de 96 preguntas frente a las 89 del original, y anuncia una build corregida. Ademas, la longitud de contexto se limita a 1024 tokens, muy por debajo de los 131.072 tokens del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer GQA de 32 capas (base Llama 3.1 8B), exportado como binarios de contexto QNN |
| Parametros totales | 8,03 mil millones (heredados del modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits); cache KV en UINT8 |
| Idiomas soportados | Ingles, coreano, aleman y frances (segun metadatos del repo) |
| Licencia | Llama 3.1 Community License, con Acceptable Use Policy |
| Formato de pesos | Binarios de contexto QNN para Qualcomm Hexagon (HTP v68); libreria onnxruntime / onnxruntime-qnn; repo de 8,7 GB |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (PTQ) del checkpoint instruct de Llama 3.1 8B, que mantiene la estructura de decoder con Grouped Query Attention de 32 capas. La conversion genera binarios de contexto QNN para la NPU Hexagon, con precision W4A16 y cuantizacion de la cache KV a UINT8. El runner incluido (`run_qnn_llm.py`) aplica la plantilla de chat de Meta, con el bloque de sistema que genera su template, tal como se indica en el changelog del 29 de diciembre de 2026.

No se han publicado en la informacion disponible datos sobre el proceso de cuantizacion (calibracion, algoritmo GTPQ o similar), el dataset de calibracion ni el numero de tokens de entrenamiento. El repositorio de GitHub asociado a la organizacion se denomina `tensix-bfp-gptq`, pero la model card no detalla su metodologia. La model card si indica que esta build tiene perdida de precision respecto al original: 71 de 96 respuestas correctas frente a 89 de 96.

## Capacidades

- Generacion de texto multilingue en ingles, coreano, aleman y frances, heredada del base Llama 3.1 8B Instruct.
- Seguimiento de instrucciones en formato chat, con plantilla oficial de Meta y bloque de sistema.
- Razonamiento y respuesta a preguntas de conocimiento general, evaluado en el propio benchmark del autor (96 preguntas).
- Ejecucion en NPU Hexagon mediante onnxruntime-qnn, con runners especificos (`run_qnn_llm.py` y `qnn_multipd.py`).
- Contexto limitado a 1024 tokens, lo que restringe conversaciones multi-turno largas y prompts extensos.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistentes de voz locales en dispositivos Qualcomm: el modelo corre en NPU con 499 MB de RSS y 52 °C de temperatura en QCS6490, lo que permite atencion conversacional embebida en barras de sonido, altavoces inteligentes o terminales de coche que integren dicho SoC.
- Procesado de texto en el borde sin conexion: para transcripcion resumida, clasificacion de notas o generacion de respuestas en equipos industriales o portatiles con NPU Hexagon, donde no se quiere depender de la nube.
- Prototipos de inferencia en NPU para investigacion: el repo `XylolabsInc/npu-benchmarks` y la guia del Model Zoo permiten comparar throughput y precision entre bloques de cuantizacion y hardware.
- Evaluacion de pipelines onnxruntime-qnn: util como banco de pruebas para medir `pp128` (66,35 tokens/s) y `tg32` (2,57 tokens/s) y ajustar politicas de batching o `AR` (1 frente a 64) antes de llevar modelos mayores.
- Generacion de respuestas cortas en aplicaciones de kiosco o terminal: con 1024 tokens de contexto y baja latencia de prefill (66 tokens/s), encaja en interacciones de una o dos preguntas, siempre que no se forme un barkstick de conversation larga.
- Banco de pruebas para cuantizacion de bajo rango: sirve para analizar el impacto de W4A16 y KV UINT8 frente al modelo original (compárese 71 frente a 89 aciertos) en tareas de evaluacion de 96 preguntas.

## Benchmarks y rendimiento

El autor publica un benchmark propio medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`). No se incluyen resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp | Aciertos / original |
|---|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 4,06 GB / 3,55 GB | 66,35 | 2,57 | 499 MB / 52,0 °C | 71/96 / 89/96 |

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (por ejemplo, QCS6490 DragonWing); no esta pensado para GPU NVIDIA ni CPU generica.
- VRAM / memoria: binarios de 4,06 GB (`AR=1`) o 3,55 GB (`AR=64`); RSS en ejecucion de 499 MB en la placa de pruebas.
- No cabe en GPU de consumo por formato: los pesos estan en binarios QNN, no en GGUF ni safetensors; no hay ruta oficial de despliegue en RTX, A100 o H100.
- Despliegue: onnxruntime + onnxruntime-qnn, mas el runner `run_qnn_llm.py` incluido en el repo. No se documenta soporte de vLLM, TGI, llama.cpp u Ollama.
- Throughput medido: 66,35 tokens/s de prefill (`pp128`) y 2,57 tokens/s de decodificacion (`tg32`) en QCS6490.
- Se recomienda leer `BENCHMARKS.md` y el repositorio `XylolabsInc/npu-benchmarks` para detalles de precision y configuracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision / formato | Rendimiento | Licencia |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.1-8B-Instruct-QC | 8,03B | 1024 | W4A16, QNN para Hexagon | 71/96 aciertos en 96 preguntas; 2,57 tok/s en QCS6490 | Llama 3.1 Community |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | 131.072 | BF16/FP16 safetensors | 89/96 aciertos en la misma evaluacion | Llama 3.1 Community |
| Cuantizaciones GGUF Q4_K_M de Llama 3.1 8B | 8,03B | Hasta 131.072 | GGUF Q4_K_M | No disponible en la informacion facilitada | Llama 3.1 Community |

La comparativa de cuantizaciones GGUF es meramente categorica: la informacion disponible no incluye sus metricas, por lo que el rendimiento figura como no disponible.

## Limitaciones y advertencias

- La propia model card reconoce que esta build rinde peor que el modelo original: 71 de 96 aciertos frente a 89 de 96, y anuncia una build corregida que sustituira a esta.
- Contexto limitado a 1024 tokens, muy inferior a los 131.072 tokens de Llama 3.1 8B, lo que invalida tareas de documentos largos o conversaciones extensas.
- Dependencia estricta de hardware Qualcomm Hexagon (HTP v68); no hay ruta de despliegue estandar en GPU o CPU.
- El changelog advierte de que las versiones anteriores de `run_qnn_llm.py` y `qnn_multipd.py` podian colgar la placa si la NPU rechazaba un fichero de pesos; hay que usar las versiones actuales.
- Riesgo de alucinacion inherente al modelo base, agravado por la perdida de precision de la cuantizacion W4A16.
- Licencia Llama 3.1 Community con Acceptable Use Policy: hay restricciones de uso comercial y obligaciones de atribucion; hay que consultar `LICENSE`, `USE_POLICY.md` y `NOTICE`.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm Incorporated; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm.
- Solo 173 descargas y 0 likes en el momento de la consulta; el ecosistema de soporte y las pruebas de terceros son escasos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-QC
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct (commit `0e9e39f249a16976918f6564b8830bc894c89659`)
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.1-8b-instruct-qc/
- Repositorio de benchmarks en NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio asociado de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivos de licencia y avisos en el repo: `LICENSE`, `USE_POLICY.md`, `NOTICE`, `BENCHMARKS.md`
