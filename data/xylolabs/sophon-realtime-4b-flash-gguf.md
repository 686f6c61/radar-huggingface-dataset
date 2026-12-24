# Xylolabs/Sophon-Realtime-4B-Flash-GGUF

## Resumen

Sophon-Realtime-4B-Flash-GGUF es la version cuantizada en formato GGUF del decodificador de texto (el componente "thinker") del modelo adventists-ai/Sophon-Realtime-4B-Flash, publicado por Xylolabs. Se trata de un modelo de generacion de texto de 4.022 millones de parametros destinado a ejecutarse con llama.cpp, pensado para alimentar sistemas de conversacion en tiempo real: el modelo original forma parte de una arquitectura full-duplex que escucha mientras el usuario habla, decide cuando este ha terminado y genera respuestas con etiquetas de sonido.

El modelo base es un modelo del habla de 4B (DuplexJev-4B-Para) con un adaptador de escritura de etiquetas fusionado. Esta version GGUF contiene unicamente el decodificador de texto, es decir, la parte que produce la respuesta escrita; la sintesis de voz se resuelve en el sistema completo con un modelo de voz ligero independiente. Soporta chino e ingles y se distribuye bajo licencia Apache 2.0.

Su relevancia actual radica en que permite desplegar el componente de razonamiento del modelo en hardware de consumo o en entornos con restricciones de VRAM, con cuantizaciones que van de 1,67 GB (Q2_K) a 4,28 GB (Q8_0), manteniendo una fidelidad medida frente a BF16 mediante divergencia KL y acuerdo top-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base del habla, decodificador de texto) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (configuracion de ejemplo en la model card; KV cache f16 a 32K: 4,83 GB) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, Q3_K_M, Q2_K |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Datos adicionales: el repositorio ocupa 19,1 GB e incluye el fichero sidecar de importancia `Sophon-Realtime-4B-Flash.imatrix` (7,77 MB). Requiere llama.cpp en el commit `cd959bae` o posterior.

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base ni los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se indica es que el cerebro de 4B deriva de DuplexJev-4B-Para, un modelo del habla abierto de 4B parametros, con un adaptador de escritura de etiquetas fusionado. El modelo genera respuestas con etiquetas de sonido como `[laughter]`, `[cough]`, `[sigh]`, `[breath]` o `<strong>...</strong>`, que en el sistema completo se interpretan para la sintesis de voz.

En el diseno full-duplex, el sistema escucha al usuario, decide a partir de la voz cuando ha terminado y escribe la respuesta mientras la pronuncia; un modelo de voz mas ligero sintetiza la respuesta etiquetada con un paso hacia delante por cada trama de 80 ms. Esta cuantizacion GGUF de Xylolabs convierte y cuantiza unicamente los pesos del "thinker" (el decodificador de texto), no el resto del pipeline de audio.

## Capacidades

- Generacion de texto conversacional en chino e ingles.
- Produccion de etiquetas de sonido integradas en la respuesta (`[laughter]`, `[cough]`, `[sigh]`, `[breath]`, `<strong>...</strong>`), que el sistema de voz del modelo base interpreta.
- Componente de razonamiento ("thinker") de un sistema de conversacion en tiempo real full-duplex.
- Integracion con llama.cpp mediante `llama-server`, con soporte de plantilla Jinja (`--jinja`).
- Compatibilidad con endpoints (`endpoints_compatible` en los metadatos del Hub).
- Soporte de cuantizacion con importancia (imatrix) para reducir la perdida de calidad.
- No dispone de vision: el cerebro de 4B es solo de voz y texto.

## Casos de uso

- Asistentes de voz en tiempo real: este GGUF actua como decodificador de texto que genera la respuesta etiquetada, que despues sintetiza el modelo de voz del sistema; permite ejecutar el componente de razonamiento en una GPU de consumo mientras el audio se gestiona por separado.
- Chat de baja latencia en ingles o chino: con la cuantizacion Q4_K_M (2,50 GB) cabe en GPUs de 8-12 GB y permite respuestas conversacionales con una ventana de 32.768 tokens.
- Agentes conversacionales multi-turno con contexto largo: la ventana de 32K permite mantener historiales extensos de dialogo, util en atencion al cliente o soporte tecnico en ingles y chino.
- Sustitucion del modelo base en pipelines ya basados en llama.cpp: al ser una cuantizacion directa del thinker con fidelidad medida (Q8_0 con 98,27 % de acuerdo top-1 en WikiText-2), permite migrar un despliegue existente sin cambiar la infraestructura.
- Despliegue en entornos con VRAM limitada: las variantes Q3_K_M (2,08 GB) y Q2_K (1,67 GB) permiten ejecutar el modelo en tarjetas de 4-6 GB o en CPU, a costa de una caida notable de calidad (Q2_K baja al 74,48 % de acuerdo top-1).
- Investigacion sobre cuantizacion: los datos de KL y acuerdo top-1 publicados por Xylolabs entre cuantizaciones y BF16 sirven como referencia para estudios de degradacion por cuantizacion en modelos de 4B.
- Prototipado de aplicaciones de voz sin GPU dedicada: combinado con el modelo de voz ligero del sistema Flash, puede montarse una demo local de conversacion en hardware modesto.

## Benchmarks y rendimiento

La ficha incluye datos de fidelidad de cuantizacion frente a BF16 publicados por Xylolabs (divergencia KL y acuerdo top-1):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 4,28 GB | 0,001298 | 98,27 % | 0,001165 | 98,53 % | 0,002291 | 98,06 % |
| Q6_K | 3,31 GB | 0,004544 | 96,73 % | 0,004013 | 97,18 % | 0,006404 | 96,84 % |
| Q5_K_M | 2,89 GB | 0,010587 | 95,33 % | 0,009248 | 96,14 % | 0,012417 | 95,22 % |
| Q4_K_M | 2,50 GB | 0,036419 | 91,78 % | 0,030192 | 92,67 % | 0,035295 | 91,02 % |
| Q4_K_S | 2,38 GB | 0,042298 | 91,12 % | 0,036180 | 92,33 % | 0,040708 | 90,63 % |
| Q3_K_M | 2,08 GB | 0,117611 | 85,58 % | 0,099802 | 86,39 % | 0,136515 | 82,92 % |
| Q2_K | 1,67 GB | 0,364607 | 74,48 % | 0,368231 | 77,22 % | 0,479837 | 69,51 % |

Del modelo base (sistema Flash completo, no solo el decodificador de texto) se publican ademas: VoiceBench overall de 62,4 para el 4B frente a 82,8 del 32B; Full-Duplex-Bench v1.0 (media de 4 tareas) de 87,7; y un tiempo hasta el primer audio de 0,21 s en una RTX PRO 6000. Los datos de Big Bench Audio quedan truncados en la informacion disponible. No se publican resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM para inferencia: los pesos Q8_0 ocupan 4,28 GB y el KV cache f16 a 32.768 tokens ocupa 4,83 GB, por lo que la configuracion completa a 32K ronda los 9,1 GB; con Q4_K_M (2,50 GB) el total baja a unos 7,3 GB.
- GPU recomendadas: cualquier GPU con 8-12 GB basta para Q4_K_M o Q5_K_M a contexto moderado; para Q8_0 a 32K se necesitan al menos 10-12 GB por encima del consumo del sistema operativo.
- En consumer GPU: si cabe en RTX 3060 12 GB, RTX 4070 12 GB y superiores para cuantizaciones medias; Q2_K (1,67 GB) permite incluso tarjetas de 4-6 GB o ejecucion parcial en CPU.
- Opciones de despliegue: llama.cpp (`llama-server -m Sophon-Realtime-4B-Flash-Q4_K_M.gguf --jinja -ngl 99 -c 32768`), con requisito de commit `cd959bae` o posterior; la model card no menciona otros backends como vLLM, Ollama o TGI para esta version GGUF.
- Latencia y throughput: no disponibles para el decodificador de texto cuantizado; el dato de 0,21 s hasta el primer audio corresponde al sistema Flash completo en una RTX PRO 6000.
- El modelo base completo Flash esta disenado para ejecutarse en una GPU de 24 GB (usa aproximadamente 21 GB), por lo que esta cuantizacion GGUF solo cubre el componente de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento de referencia |
|---|---|---:|---|---|---|
| Sophon-Realtime-4B-Flash-GGUF (este) | 4,02B | 32K | GGUF | Apache 2.0 | Fidelidad Q8_0: 98,27 % top-1 vs BF16; VoiceBench 62,4 (sistema completo) |
| Sophon-Realtime-4B-Flash (original) | 4B | no disponible | safetensors/MLX | Apache 2.0 | VoiceBench 62,4; Full-Duplex-Bench v1.0: 87,7 |
| Sophon-Realtime-4B-Tag | 4B | no disponible | safetensors | no disponible | Full-Duplex-Bench v1.0: 94,3; requiere ~27 GB |
| Sophon-Realtime-4B-E2E | 4B (+ talker ~350M) | no disponible | safetensors | no disponible | Full-Duplex-Bench v1.0: 92,3; requiere ~31 GB |
| Sophon-Realtime-32B-Flash | 32B | no disponible | safetensors | no disponible | VoiceBench 82,8 |

No se dispone de comparativas con modelos GGUF de otros autores de la misma categoria (4B conversacionales en ingles y chino), por lo que no se incluyen datos frente a alternativas externas.

## Limitaciones y advertencias

- Solo chino e ingles: no hay soporte declarado de espanol ni de otros idiomas.
- No es multimodal: el cerebro de 4B no tiene vision; el modelo base es solo de voz y texto.
- Esta version GGUF contiene unicamente el decodificador de texto ("thinker"); no es un sistema de voz completo y necesita el resto del pipeline (modelo de voz, gestion full-duplex) para funcionar como en el modelo original.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de tareas de razonamiento, codigo o matematicas en la informacion disponible.
- Degradacion notable en cuantizaciones bajas: Q2_K pierde el 25,5 % de acuerdo top-1 en WikiText-2 y Q3_K_M baja al 85,58 %; para produccion se recomienda Q4_K_M o superior.
- Requiere una version concreta de llama.cpp (`cd959bae` o posterior); versiones anteriores pueden no cargar correctamente el modelo.
- La model card no documenta sesgos conocidos, evaluaciones de seguridad ni limitaciones especificas de idioma.
- Licencia Apache 2.0 heredada del modelo original declarado por Adventists.ai; el fichero `NOTICE` del repositorio debe conservarse al redistribuir.
- Los datos de benchmark del sistema (VoiceBench 62,4, Full-Duplex-Bench 87,7) corresponden al modelo base completo, no al decodificador cuantizado de forma aislada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-GGUF
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash
- Variante MLX: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash-MLX
- Variante Tag: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Tag
- Variante E2E: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-E2E
- Variantes 32B: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Tag · https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash · https://huggingface.co/adventists-ai/Sophon-Realtime-32B-E2E
- Modelo DuplexJev-4B-Para: https://huggingface.co/adventists-ai/DuplexJev-4B-Para
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/adventists-ai/Sophon-Realtime
- Repositorio GitHub: https://github.com/adventists-ai/sophon-realtime
- Changelog: https://github.com/adventists-ai/sophon-realtime/blob/main/CHANGELOG.md
- Guia de ejecucion de Model Zoo: https://modelzoo.xylolabs.com/m/sophon-realtime-4b-flash-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de Xylolabs (herramientas de cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
- API alojada: https://api.adventists.ai/console/ · Documentacion: https://api.adventists.ai/console/docs
- ModelScope: https://www.modelscope.cn/models/AdventistsAI/Sophon-Realtime-4B-Flash
- Fichero de benchmarks: https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-GGUF/blob/main/BENCHMARKS.md
