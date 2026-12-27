# Xylolabs/Sophon-Realtime-4B-Flash-GGUF

## Resumen
Sophon-Realtime-4B-Flash-GGUF es una cuantización GGUF de los pesos del "thinker" (el decodificador de texto) del modelo adventists-ai/Sophon-Realtime-4B-Flash, realizada por Xylolabs. El modelo base pertenece a la familia Sophon-Realtime, un sistema de voz full-duplex de Adventists.ai diseñado para escuchar, detectar el final de turno desde la señal de voz y responder con etiquetas de sonido ([laughter], [cough], [sigh], [breath], [strong]…), hablando mientras escribe.

La cuantización está pensada para llama.cpp y llama-server (requiere llama.cpp `cd959bae` o posterior), e incluye ficheros GGUF en formatos Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, Q3_K_M y Q2_K, con tablas de divergencia KL y acuerdo top-1 frente a BF16. El modelo base es un cerebro de 4.022.468.096 parámetros (~4B) con contexto configurable (32K es la configuración recomendada en el quickstart).

Es relevante ahora porque permite ejecutar localmente en GPUs de consumo y estaciones de 24 GB el componente de razonamiento de un sistema de voz en tiempo real, algo que en la familia solo está accesible en builds de 32B que requieren ~27-31 GB de VRAM. La licencia Apache 2.0 del modelo original se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (familia Sophon-Realtime; el base deriva de DuplexJev-4B-Para; este repositorio contiene solo el decodificador de texto "thinker" en GGUF) |
| Parametros totales | 4.022.468.096 (metadatos Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 32.768 tokens en la configuración de llama-server (`-c 32768`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, Q3_K_M, Q2_K (con imatrix) |
| Idiomas soportados | zh (chino), en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); fichero sidecar imatrix `Sophon-Realtime-4B-Flash.imatrix` (7,77 MB) |

## Arquitectura y entrenamiento
El modelo base, adventists-ai/Sophon-Realtime-4B-Flash, es un sistema de voz full-duplex construido sobre un cerebro de 4B parámetros denominado DuplexJev-4B-Para, al que se ha fusionado un adaptador para escribir etiquetas de sonido. El "thinker" emite respuestas en texto con etiquetas especiales (por ejemplo `[laughter]`, `[cough]`, `[sigh]`, `[breath]`, `<strong>…</strong>`), y en la variante Flash un modelo de voz más ligero sintetiza la respuesta etiquetada con un único forward pass por cada fotograma de 80 ms. La arquitectura interna del backbone (transformer, MoE, híbrido) no se detalla en la información disponible.

Este repositorio es únicamente una conversión y cuantización del thinker de texto a GGUF mediante Xylolabs; no incluye el modelo de voz ni la parte de visión (el cerebro 4B es solo voz). La cuantización se ha evaluado con un imatrix y se publican métricas de divergencia KL y acuerdo top-1 frente a BF16 en WikiText-2, dataset de chat y conjunto held-out, lo que permite seleccionar la cuantización según el presupuesto de memoria. No se documentan en la información disponible detalles sobre número de tokens de entrenamiento, composición del dataset ni métodos de alineación como RLHF o DPO.

## Capacidades
- Generación de texto conversacional a partir de la salida del thinker (respuestas con etiquetas de sonido integradas).
- Decisión de fin de turno guiada por la voz del usuario en el sistema full-duplex completo (esta capacidad corresponde al modelo base, no solo a la cuantización GGUF).
- Soporte de chat templating mediante `--jinja` en llama-server.
- Inferencia con cuantización seleccionable según calidad (Q8_0 casi sin pérdida, Q4_K_M como compromiso habitual).
- Idiomas: chino y inglés.
- No se documentan visión, audio de salida (requiere modelo de voz aparte), tool calling, capacidades de agentes ni modo de razonamiento extendido en la información disponible.

## Casos de uso
- Asistentes de voz locales: el thinker cuantizado se integra en llama.cpp para generar respuestas etiquetadas que un modelo TTS dedicado convierte en audio, permitiendo conversación en tiempo real sin depender de APIs externas.
- Atención al cliente bilingüe chino-inglés: con contexto de hasta 32K tokens, el modelo mantiene historiales largos de conversación en entornos de soporte.
- Sistemas de voz embebidos en GPUs de consumo: las cuantizaciones Q4_K_M (2,50 GB) o Q5_K_M (2,89 GB) permiten desplegar el componente de texto en tarjetas de 8-16 GB junto al modelo de voz.
- Investigación sobre interacción full-duplex: reproducir experimentos sobre turn-taking y etiquetado de sonidos con pesos GGUF modificables y cuantizables a bajo coste.
- Prototipos de asistentes para macOS: junto a la variante MLX del base (Sophon-Realtime-4B-Flash-MLX), cubrir Apple silicon de 16 GB o más, usando llama.cpp en el resto de plataformas.
- Evaluación de cuantizaciones en producción: la tabla de KL/top-1 permite medir la degradación aceptable según el escenario antes de congelar una cuantización.
- Generación de texto conversacional marcado: en aplicaciones donde las respuestas deben incluir marcadores prosódicos o de estilo (risa, suspiros, énfasis) que un postprocesado interprete.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantización frente a BF16 publicadas por Xylolabs:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 4,28 GB | 0,001298 | 98,27% | 0,001165 | 98,53% | 0,002291 | 98,06% |
| Q6_K | 3,31 GB | 0,004544 | 96,73% | 0,004013 | 97,18% | 0,006404 | 96,84% |
| Q5_K_M | 2,89 GB | 0,010587 | 95,33% | 0,009248 | 96,14% | 0,012417 | 95,22% |
| Q4_K_M | 2,50 GB | 0,036419 | 91,78% | 0,030192 | 92,67% | 0,035295 | 91,02% |
| Q4_K_S | 2,38 GB | 0,042298 | 91,12% | 0,036180 | 92,33% | 0,040708 | 90,63% |
| Q3_K_M | 2,08 GB | 0,117611 | 85,58% | 0,099802 | 86,39% | 0,136515 | 82,92% |
| Q2_K | 1,67 GB | 0,364607 | 74,48% | 0,368231 | 77,22% | 0,479837 | 69,51% |

Rendimiento de la familia Sophon-Realtime 4B (modelo base completo, no la cuantización GGUF):

| Build | Full-Duplex-Bench v1.0 (media 4 tareas) | Primer audio (RTX PRO 6000) | VRAM |
|---|---:|---:|---:|
| Tag | 94,3 | 0,4 s | 32 GB (~27 GB usados) |
| Flash | 87,7 | 0,21 s | 24 GB (~21 GB usados) |
| E2E | 92,3 | 0,31 s | 32 GB (~31 GB usados) |

No se han publicado resultados de benchmarks estándar de texto (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM para los pesos GGUF del thinker: 4,28 GB (Q8_0), 3,31 GB (Q6_K), 2,89 GB (Q5_K_M), 2,50 GB (Q4_K_M), 2,38 GB (Q4_K_S), 2,08 GB (Q3_K_M), 1,67 GB (Q2_K).
- Caché KV: con f16 y 32K de contexto ocupa 4,83 GB adicionales (dato del README).
- Despliegue del sistema completo Flash: el modelo base requiere una GPU de 24 GB (~21 GB usados, por ejemplo RTX 3090/4090, RTX PRO con 24 GB); en RTX PRO 6000 el primer audio llega en 0,21 s.
- Cabe en GPUs de consumo en modo solo thinker: Q4_K_M (2,50 GB) más caché KV de 32K (~4,83 GB en f16) suma del orden de 7-8 GB, apto para RTX 3060 12 GB, RTX 4070 y superiores; con contextos menores o caché en cuantizado cabe en 8 GB.
- Opciones de despliegue: llama.cpp / llama-server (requiere `cd959bae` o posterior), flag `--jinja` y `-ngl 99`; el sistema completo se sirve con vLLM-Omni y endpoints `/v1/realtime` y `/v1/chat/completions`.
- Latencia y throughput de generación de texto: no disponibles; la latencia de primer audio del build Flash completo es 0,21 s en RTX PRO 6000.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento disponible | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sophon-Realtime-4B-Flash-GGUF (este) | ~4,02B | 32K (config.) | KL/top-1 por cuantización; FDB v1.0 87,7 con sistema completo | Apache 2.0 | HF (GGUF) |
| Sophon-Realtime-4B-Tag | 4B | No disponible | FDB v1.0 94,3; 32 GB VRAM | No disponible | HF, ModelScope |
| Sophon-Realtime-4B-E2E | 4B + talker ~350M | No disponible | FDB v1.0 92,3; 32 GB VRAM | No disponible | HF, ModelScope |
| Sophon-Realtime-32B-Flash | 32B | No disponible | No disponible | No disponible | HF |

## Limitaciones y advertencias
- Este repositorio solo contiene el thinker de texto en GGUF; para voz en tiempo real hace falta el modelo de voz y el pipeline completo (vLLM-Omni o equivalente).
- El cerebro 4B es solo voz: no tiene visión.
- Idiomas limitados a chino e inglés; no se garantiza comportamiento en español ni otras lenguas.
- La cuantización Q2_K y Q3_K_M degradan notablemente la fidelidad (top-1 69,51%-85,58% frente a BF16); para producción se recomienda Q4_K_M o superior.
- Riesgo de alucinación inherente a modelos de ~4B; las etiquetas de sonido generadas deben validarse antes de pasar al TTS.
- Licencia Apache 2.0 del original: mantiene obligaciones de atribución y aviso de licencia; revisar el fichero NOTICE del repositorio.
- Requiere una versión concreta de llama.cpp (`cd959bae` o posterior); versiones antiguas pueden no soportar el modelo.
- El modelo base declara instalación de servicio con endpoints compatibles, pero el GGUF solo expone endpoints estándar de llama-server, no `/v1/realtime` de vLLM-Omni.
- No se dispone de datos de sesgos, filtros de seguridad ni evaluación en benchmarks de texto estándar.

## Enlaces
- Repositorio Hugging Face (este modelo): https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-GGUF
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash
- Bersión MLX para Apple silicon: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash-MLX
- Variante Tag: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Tag
- Variante E2E: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-E2E
- Variante 32B Flash: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash
- Cerebro DuplexJev-4B-Para: https://huggingface.co/adventists-ai/DuplexJev-4B-Para
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/adventists-ai/Sophon-Realtime
- Repositorio GitHub del proyecto: https://github.com/adventists-ai/sophon-realtime
- Changelog: https://github.com/adventists-ai/sophon-realtime/blob/main/CHANGELOG.md
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/sophon-realtime-4b-flash-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Consola API de Adventists.ai: https://api.adventists.ai/console/
- Documentación de la API: https://api.adventists.ai/console/docs
- ModelScope (Flash): https://www.modelscope.cn/models/AdventistsAI/Sophon-Realtime-4B-Flash
- ModelScope (Tag): https://www.modelscope.cn/models/AdventistsAI/Sophon-Realtime-4B-Tag
