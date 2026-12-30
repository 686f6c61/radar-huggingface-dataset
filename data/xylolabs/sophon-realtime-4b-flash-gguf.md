# Xylolabs/Sophon-Realtime-4B-Flash-GGUF

## Resumen

Sophon-Realtime-4B-Flash-GGUF es la version cuantizada en formato GGUF del decodificador de texto (denominado "thinker") del modelo adventists-ai/Sophon-Realtime-4B-Flash, publicada por Xylolabs. El modelo base forma parte de la familia Sophon-Realtime 4B de Adventists.ai, disenada para conversacion de voz en modo full-duplex: escucha mientras el usuario habla y decide cuando ha terminado de hablar. Esta version GGUF, de 4.022.468.096 parametros, permite ejecutar exclusivamente la parte de generacion de texto con llama.cpp, sin las capas de audio.

La cuantizacion se ha realizado con tablas imatrix (archivo sidecar de 7,77 MB) y cubre rangos desde Q2_K hasta Q8_0, con ficheros de entre 1,67 GB y 4,28 GB. El modelo original tiene licencia Apache 2.0 y soporta chino e ingles. La version Q8_0 cabe en una GPU de 12 GB con contexto de 32.768 tokens, lo que facilita el despliegue local en hardware de consumo.

Su relevancia actual reside en que permite reproducir localmente el generador de texto de un modelo de voz en tiempo real sin depender de GPU de gran memoria, y en que incluye datos detallados de divergencia KL frente a BF16 para elegir el nivel de cuantizacion segun el compromiso entre tamano y fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del "thinker" del modelo base (adaptador de escritura de etiquetas de sonido fusionado; sin capas de audio en esta version GGUF). Arquitectura interna detallada no disponible |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (ejemplo de despliegue con `-c 32768`); no se especifica el maximo del modelo base |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, Q3_K_M, Q2_K, generadas con imatrix |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors del modelo base no disponible en este repo) |

Tamano del repositorio: 19,1 GB (incluye todos los niveles de cuantizacion). Descargas: 7.895. Likes: 5. Fecha de creacion: 2026-11-28; ultima actualizacion: 2026-12-28.

## Arquitectura y entrenamiento

El modelo base, Sophon-Realtime-4B-Flash, es un modelo de voz full-duplex construido sobre el cerebro de 4B denominado DuplexJev-4B-Para, con un adaptador de escritura de etiquetas fusionado. El decodificador de texto (thinker) genera respuestas con etiquetas de sonido (`[laughter]`, `[cough]`, `[sigh]`, `[breath]`, `<strong>...</strong>`) que despues son interpretadas por un modelo de habla mas ligero que produce la voz en un pase forward por cada 80 ms. Esta version GGUF contiene exclusivamente los pesos del thinker convertidos a GGUF y cuantizados por Xylolabs.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El proceso de cuantizacion de Xylolabs usa imatrix y publica metricas de fidelidad frente a BF16 en tres conjuntos (WikiText-2, Chat y Held-out) con divergencia KL y acuerdo top-1. El modelo base no tiene vision; es solo de habla en el original, y en esta version GGUF solo texto.

## Capacidades

- Generacion de texto conversacional en chino e ingles.
- Generacion de etiquetas de sonido no verbales (`[laughter]`, `[cough]`, `[sigh]`, `[breath]`) y marcado de enfasis (`<strong>...</strong>`), pensadas para ser interpretadas por un sintetizador de voz.
- Formato de chat compatible con plantilla Jinja (`--jinja` en llama.cpp).
- Compatible con endpoints de la API de Hugging Face (`endpoints_compatible`).
- No incluye procesamiento de audio ni de voz en esta version GGUF: solo decodificacion de texto.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni vision.
- Profundidad de razonamiento o modo thinking: no disponible (la model card no menciona etiquetas think para este modelo).

## Casos de uso

- Integracion en pipelines de voz en tiempo real: usar este GGUF como thinker en un sistema que combine un reconocedor de voz y un sintetizador ligero; el modelo genera la respuesta textual con etiquetas de sonido que el sintetizador convierte en habla. Apropiado por su tamano de 4B y su contexto de 32K, que permite mantener el historial de la conversacion.
- Chat conversacional local en chino e ingles: despliegue con llama-server en una GPU de consumo; util para prototipos de asistentes que deben ejecutarse sin conexion.
- Seleccion de nivel de cuantizacion para produccion: los datos de KL y top-1 frente a BF16 permiten elegir Q4_K_M (2,50 GB, 91,78% top-1 en WikiText-2) para hardware limitado o Q8_0 (4,28 GB, 98,27% top-1) cuando la fidelidad es prioritaria.
- Evaluacion de investigacion sobre fidelidad de cuantizacion: el repositorio publica metricas comparables entre cuantizaciones en tres dominios, util para estudiar el impacto de la cuantizacion en un modelo de 4B.
- Integracion con agentes de codigo: la model card incluye un prompt de arranque rapido para que un agente de programacion levante el modelo en llama.cpp, orientado a pruebas automatizadas del despliegue.
- Generacion de respuestas con prosodia marcada en aplicaciones de accesibilidad o entretenimiento interactivo, donde las etiquetas de sonido aportan expresividad a la salida de voz.
- Uso en entornos con GPU de 12 GB: Q8_0 con contexto de 32K cabe en una GPU de 12 GB, lo que permite ejecutar el thinker localmente en estaciones de trabajo modestas.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente a BF16 (divergencia KL y acuerdo top-1) en WikiText-2, Chat y Held-out:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 4,28 GB | 0,001298 | 98,27% | 0,001165 | 98,53% | 0,002291 | 98,06% |
| Q6_K | 3,31 GB | 0,004544 | 96,73% | 0,004013 | 97,18% | 0,006404 | 96,84% |
| Q5_K_M | 2,89 GB | 0,010587 | 95,33% | 0,009248 | 96,14% | 0,012417 | 95,22% |
| Q4_K_M | 2,50 GB | 0,036419 | 91,78% | 0,030192 | 92,67% | 0,035295 | 91,02% |
| Q4_K_S | 2,38 GB | 0,042298 | 91,12% | 0,036180 | 92,33% | 0,040708 | 90,63% |
| Q3_K_M | 2,08 GB | 0,117611 | 85,58% | 0,099802 | 86,39% | 0,136515 | 82,92% |
| Q2_K | 1,67 GB | 0,364607 | 74,48% | 0,368231 | 77,22% | 0,479837 | 69,51% |

En la informacion disponible no se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) para el modelo base ni para esta cuantizacion. Como referencia del modelo base de la familia, la tabla de la model card upstream menciona Full-Duplex-Bench v1.0 (4 tareas) para las tres variantes de 4B: Tag 94,3, Flash 87,7 y E2E 92,3; esa metrica corresponde al sistema de voz completo, no solo al decodificador de texto.

## Requisitos de hardware

- Q8_0 (4,28 GB): cabe en una GPU de 12 GB con contexto de 32.768 tokens, segun la model card.
- Q4_K_M (2,50 GB) y Q4_K_S (2,38 GB): aptos para GPU de consumo de 6-8 GB con contexto moderado.
- Q2_K (1,67 GB) y Q3_K_M (2,08 GB): opciones para hardware muy limitado, con perdida notable de fidelidad (top-1 de 74,48% y 85,58% en WikiText-2, respectivamente).
- Requiere llama.cpp en el commit `cd959bae` o posterior.
- Despliegue: llama-server con `--jinja -ngl 99 -c 32768`; tambien ejecutable con llama.cpp en modo CLI y con Ollama u otros frontends que consuman GGUF, aunque la model card solo documenta llama.cpp.
- El modelo base completo (audio + voz) requiere una GPU de 24 GB (usa ~21 GB); esta version GGUF solo necesita los requisitos del thinker.
- Latencia y throughput estimados: no disponibles para la version GGUF. Para el sistema completo, la model card upstream indica 0,21 s hasta el primer audio en una RTX PRO 6000 para la variante Flash.
- No se recomienda usar Q2_K en produccion salvo que la restriccion de memoria sea extrema, dado el acuerdo top-1 inferior al 70% en Held-out.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Rendimiento (datos disponibles) |
|---|---|---|---|---|---|
| Sophon-Realtime-4B-Flash-GGUF (este) | ~4B | 32.768 tokens en ejemplo | GGUF Q2_K a Q8_0 | Apache 2.0 | Top-1 Q8_0 98,27% en WikiText-2; sin benchmarks estandar publicados |
| Sophon-Realtime-4B-Flash (base, safetensors) | ~4B | no disponible | BF16 (referencia) | Apache 2.0 | Full-Duplex-Bench v1.0: 87,7 (sistema completo) |
| Sophon-Realtime-4B-Tag | ~4B | no disponible | BF16 | Apache 2.0 | Full-Duplex-Bench v1.0: 94,3; requiere GPU de 32 GB (~27 GB) |
| Sophon-Realtime-4B-E2E | ~4B (+ talker ~350M) | no disponible | BF16 | Apache 2.0 | Full-Duplex-Bench v1.0: 92,3; requiere GPU de 32 GB (~31 GB) |
| Sophon-Realtime-4B-Flash-MLX | ~4B | no disponible | MLX | Apache 2.0 | Variante para Apple silicon con 16 GB o mas |

No se dispone de datos de otros modelos comparables de 4B con cuantizacion GGUF en la informacion proporcionada.

## Limitaciones y advertencias

- Esta version GGUF contiene solo el decodificador de texto (thinker); no incluye las capas de audio ni de voz del modelo original. No funciona por si sola como sistema de voz full-duplex.
- Solo soporta chino e ingles; la calidad en otros idiomas no esta garantizada.
- El modelo base no tiene vision; la model card upstream indica "Speech only: the 4B brain has no vision".
- Riesgo de alucinacion inherente a un modelo de 4B en tareas abiertas: no se publican evaluaciones de factualidad ni benchmarks estandar.
- La cuantizacion Q4_K_M y siguientes degradan el acuerdo top-1 por debajo del 92% en WikiText-2; Q2_K lo reduce al 74,48%, lo que compromete la calidad generativa.
- No se documentan sesgos concretos ni evaluaciones de seguridad del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; el archivo NOTICE nombra el origen de los pesos. El autor de la cuantizacion es Xylolabs y el modelo base es de Adventists.ai.
- Requiere una version concreta de llama.cpp (`cd959bae` o posterior); versiones anteriores pueden no cargar los pesos correctamente.
- El modelo genera etiquetas de sonido (`[laughter]`, `[cough]`, etc.) que un sintetizador debe interpretar; en una aplicacion solo de texto estas etiquetas aparecen literalmente en la salida.
- No hay informacion sobre tool calling ni sobre comportamiento en tareas de agentes; no debe asumirse soporte en produccion.
- El contexto maximo del modelo base no esta documentado; el ejemplo de 32.768 tokens no implica que ese sea el limite maximo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-GGUF
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash
- Modelo base (MLX): https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash-MLX
- Variantes de 4B: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Tag · https://huggingface.co/adventists-ai/Sophon-Realtime-4B-E2E
- Modelos equivalentes en ModelScope: https://www.modelscope.cn/models/AdventistsAI/Sophon-Realtime-4B-Flash
- Cerebro base: https://huggingface.co/adventists-ai/DuplexJev-4B-Para
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/sophon-realtime-4b-flash-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio del modelo base: https://github.com/adventists-ai/sophon-realtime
- Changelog: https://github.com/adventists-ai/sophon-realtime/blob/main/CHANGELOG.md
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/adventists-ai/Sophon-Realtime
- API alojada y documentacion: https://api.adventists.ai/console/ · https://api.adventists.ai/console/docs
- Repositorio de conversion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks de cuantizacion (relativo dentro del repo): ./BENCHMARKS.md y fichero imatrix `Sophon-Realtime-4B-Flash.imatrix` (7,77 MB)
