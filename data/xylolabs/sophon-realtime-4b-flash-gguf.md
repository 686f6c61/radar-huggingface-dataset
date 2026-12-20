# Xylolabs/Sophon-Realtime-4B-Flash-GGUF

## Resumen

Sophon-Realtime-4B-Flash-GGUF es la version cuantizada en formato GGUF del decodificador de texto (el llamado "thinker") del modelo adventists-ai/Sophon-Realtime-4B-Flash, un sistema de conversacion por voz en tiempo real y full-duplex desarrollado por Adventists.ai. Xylolabs se encarga de la conversion a GGUF y de la cuantizacion para su uso con llama.cpp, lo que permite ejecutar el componente de texto en hardware local sin GPU de datacenter.

El modelo base forma parte de la familia Sophon-Realtime, disenada para escuchar mientras el usuario habla, decidir a partir de la voz cuando ha terminado y generar respuestas con etiquetas de sonido que un modelo de habla ligero convierte en audio. El cerebro de 4B parametros es DuplexJev-4B-Para con un adaptador de escritura de etiquetas fusionado; esta version GGUF contiene unicamente el decodificador de texto, no el modulo de voz.

Es relevante porque ofrece una via de despliegue en llama.cpp con cuantizaciones desde Q2_K hasta Q8_0, con metricas de fidelidad frente a BF16 publicadas por el cuantizador, y porque el modelo original declara licencia Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decodificador de texto del sistema Sophon-Realtime; el modelo base es DuplexJev-4B-Para con adaptador de etiquetas) |
| Parametros totales | 4.022.468.096 (aproximadamente 4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (segun el ejemplo de ejecucion con `-c 32768`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, Q3_K_M, Q2_K |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con sidecar imatrix de 7,77 MB |

## Arquitectura y entrenamiento

La ficha disponible no detalla la arquitectura interna del modelo base mas alla de que se trata de un decodificador de texto de 4B parametros integrado en un sistema full-duplex. El modelo original, Sophon-Realtime-4B-Flash, usa un cerebro de 4B (DuplexJev-4B-Para) con un adaptador de escritura de etiquetas fusionado que genera respuestas con marcas de sonido como `[laughter]`, `[cough]`, `[sigh]`, `[breath]` y `<strong>…</strong>`. Un modelo de habla ligero convierte esas respuestas etiquetadas en audio con un forward pass por cada fotograma de 80 ms.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion realizada por Xylolabs emplea un fichero imatrix y publica metricas de divergencia KL y acuerdo top-1 frente a BF16 para cada nivel de cuantizacion, lo que indica un proceso de calibracion cuidadoso. El modelo base es solo de voz: no incluye vision.

## Capacidades

- Generacion de texto conversacional en chino e ingles.
- Generacion de respuestas con etiquetas de sonido (risa, tos, suspiro, respiracion, enfasis) destinadas a ser interpretadas por un modelo de habla.
- Diseno full-duplex en el sistema completo: escucha activa, deteccion de fin de turno basada en la voz y respuesta simultanea a la escritura.
- Compatibilidad con endpoints estilo OpenAI Realtime en el despliegue completo (vLLM-Omni), aunque esta ficha GGUF cubre solo el decodificador de texto.
- No dispone de vision ni de capacidades multimodales de imagen.
- No se documenta soporte explicito de tool calling, function calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Asistentes de voz en tiempo real: el decodificador de texto genera respuestas etiquetadas que un modulo TTS ligero convierte en audio, permitiendo conversaciones naturales con interrupciones en un unico GPU de 24 GB.
- Atencion al cliente automatizada: con 32K de contexto, el modelo puede mantener conversaciones multi-turno con historial extenso y responder en chino o ingles segun el usuario.
- Sistemas de voz para dispositivos edge: las cuantizaciones Q4_K_M (2,50 GB) y Q3_K_M (2,08 GB) permiten desplegar el decodificador en equipos con VRAM limitada mediante llama.cpp.
- Prototipado de agentes conversacionales: la compatibilidad con llama-server y `--jinja` facilita integrar el modelo en pipelines de desarrollo con plantillas de chat.
- Investigacion en sistemas full-duplex: al ser un componente abierto con licencia Apache 2.0, se puede usar como base para experimentos de dialogo por voz y evaluacion de latencia.
- Despliegue en macOS: el ecosistema llama.cpp y la variante MLX del modelo base permiten ejecutar el sistema en Apple silicon con 16 GB o mas.
- Generacion de contenido conversacional multilingue: util para aplicaciones de chat de voz en mercados chino e ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El cuantizador publica metricas de fidelidad frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 4,28 GB | 0,001298 | 98,27% | 0,001165 | 98,53% | 0,002291 | 98,06% |
| Xylolabs Q6_K | 3,31 GB | 0,004544 | 96,73% | 0,004013 | 97,18% | 0,006404 | 96,84% |
| Xylolabs Q5_K_M | 2,89 GB | 0,010587 | 95,33% | 0,009248 | 96,14% | 0,012417 | 95,22% |
| Xylolabs Q4_K_M | 2,50 GB | 0,036419 | 91,78% | 0,030192 | 92,67% | 0,035295 | 91,02% |
| Xylolabs Q4_K_S | 2,38 GB | 0,042298 | 91,12% | 0,036180 | 92,33% | 0,040708 | 90,63% |
| Xylolabs Q3_K_M | 2,08 GB | 0,117611 | 85,58% | 0,099802 | 86,39% | 0,136515 | 82,92% |
| Xylolabs Q2_K | 1,67 GB | 0,364607 | 74,48% | 0,368231 | 77,22% | 0,479837 | 69,51% |

Del modelo base se mencionan resultados del sistema completo: Full-Duplex-Bench v1.0 (media de 4 tareas) de 87,7 para la variante Flash de 4B, y VoiceBench overall de 62,4 para el 4B frente a 82,8 del 32B. El dato de Big Bench Audio aparece truncado en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos Q8_0 ocupan 4,28 GB y la cache KV en f16 a 32K de contexto ocupa 4,83 GB, por lo que el total ronda los 9-10 GB con Q8_0 a contexto completo.
- Con Q4_K_M (2,50 GB) y contexto de 32K el consumo total se situa alrededor de 7-8 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas de VRAM puede ejecutar cuantizaciones Q4_K_M o inferiores; para Q8_0 a 32K se recomienda al menos 12 GB.
- El sistema completo Sophon-Realtime-4B-Flash esta disenado para un unico GPU de 24 GB (uso aproximado de 21 GB), segun la model card del modelo base.
- Opciones de despliegue: llama.cpp (llama-server o llama-cli), con soporte de `--jinja` y `-ngl 99`; el sistema completo se sirve como un unico modelo vLLM-Omni con endpoints `/v1/realtime` y `/v1/chat/completions`.
- Requiere llama.cpp en el commit `cd959bae` o posterior.
- Latencia del sistema completo: primer audio en 0,21 s para la variante Flash en una RTX PRO 6000, segun el modelo base.
- Throughput y latencia del decodificador de texto aislado no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sophon-Realtime-4B-Flash-GGUF (este) | 4B | 32K | Apache 2.0 | GGUF | Decodificador de texto para sistema de voz full-duplex |
| Sophon-Realtime-4B-Tag | 4B | no disponible | Apache 2.0 | safetensors (HF) | Variante con modelo de habla expresivo, requiere GPU de 32 GB |
| Sophon-Realtime-4B-E2E | 4B | no disponible | Apache 2.0 | safetensors (HF) | Variante end-to-end con talker de aproximadamente 350M, requiere GPU de 32 GB |
| Sophon-Realtime-32B-Flash | 32B | no disponible | Apache 2.0 | safetensors (HF) | Version de mayor calidad (VoiceBench 82,8 frente a 62,4 del 4B) |

No se dispone de comparacion con modelos de texto generalistas de 4B en la informacion proporcionada.

## Limitaciones y advertencias

- Esta ficha GGUF contiene unicamente el decodificador de texto ("thinker"); no incluye el modulo de voz, por lo que no produce audio por si sola.
- El modelo base es solo de voz: no tiene capacidades de vision.
- Idiomas limitados a chino e ingles; no se documenta soporte de otros idiomas.
- El modelo base declara una evaluacion VoiceBench de 62,4, inferior a la variante de 32B (82,8), por lo que la calidad de respuesta es menor que en los modelos grandes de la familia.
- Las cuantizaciones bajas (Q2_K y Q3_K_M) muestran una degradacion notable (top-1 de 74,48% y 85,58% respectivamente), por lo que no se recomiendan para produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; al ser un modelo conversacional de voz, conviene validar las respuestas en dominios sensibles.
- Licencia Apache 2.0 permite uso comercial, pero el cuantizador indica que el modelo original es de Adventists.ai y que el fichero NOTICE debe conservar la atribucion.
- Requiere una version reciente de llama.cpp (commit `cd959bae` o posterior) para funcionar correctamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-GGUF
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash
- Variante MLX: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash-MLX
- Variante Tag: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Tag
- Variante E2E: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-E2E
- Variante 32B Flash: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash
- Cerebro 4B (DuplexJev-4B-Para): https://huggingface.co/adventists-ai/DuplexJev-4B-Para
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/adventists-ai/Sophon-Realtime
- Repositorio GitHub: https://github.com/adventists-ai/sophon-realtime
- Changelog: https://github.com/adventists-ai/sophon-realtime/blob/main/CHANGELOG.md
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/sophon-realtime-4b-flash-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- API hospedada: https://api.adventists.ai/console/
- Documentacion de la API: https://api.adventists.ai/console/docs
- ModelScope (Tag): https://www.modelscope.cn/models/AdventistsAI/Sophon-Realtime-4B-Tag
- ModelScope (Flash): https://www.modelscope.cn/models/AdventistsAI/Sophon-Realtime-4B-Flash
- ModelScope (E2E): https://www.modelscope.cn/models/AdventistsAI/Sophon-Realtime-4B-E2E
