# quotumorg/Cottus-V4.1-Flash-1214-Uncensored-GGUF

## Resumen

Cottus-V4.1-Flash-1214-Uncensored-GGUF es una cuantizacion GGUF del modelo DeepSeek-V4.1-Flash-1214 (desarrollado por DeepSeek) publicada por el usuario quotumorg. Se trata de una version "abliterated" o "uncensored": antes de la conversion a GGUF se aplico una edicion de rango 1 sobre la direccion de rechazo (refusal direction) en los 38 pesos `attn.wo_b`, de estilo heretico, con el objetivo de eliminar las negativas del modelo base ante peticiones sensibles. El resultado mantiene los expertos enrutados bit a bit identicos al modelo original y los pesos densos en bf16.

El modelo base es un transformer de arquitectura MoE con aproximadamente 748.494.643.824 parametros (unos 750B en total), lo que lo situa en la categoria de modelos muy grandes. La cuantizacion disponible es MXFP4_MOE, con 507 GB repartidos en 9 archivos, orientada a llama.cpp y compatible con endpoints de la API de quotum. El repo acumula 1.839 descargas y fue creado el 16 de diciembre de 2026, con actualizacion el 27 de diciembre de 2026.

La relevancia de esta ficha radica en que documenta una practica creciente: la publicacion de variantes GGUF sin censura de modelos frontera MoE, con evaluaciones de tasa de rechazo publicadas por el autor y despliegue por API. No obstante, el tamano del artefacto (507 GB) lo hace inaccesible para la mayoria de equipos, y el propio autor recomienda usar su API o un build alternativo (Maya) para probar el comportamiento antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base DeepSeek-V4.1-Flash-1214) |
| Parametros totales | 748.494.643.824 (aproximadamente 750B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4_MOE (expertos enrutados en mxfp4, pesos densos en bf16); no hay quants menores construidos |
| Idiomas soportados | en (ingles, segun la model card); no se listan otros |
| Licencia | MIT |
| Formato de pesos | GGUF (9 archivos, MXFP4_MOE, 507 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de aproximadamente 750B parametros. La edicion aplicada por quotumorg es un unico ajuste de rango 1 sobre la direccion de rechazo en los 38 pesos `attn.wo_b`, aplicado antes de la conversion a GGUF. Los expertos enrutados se copian bit a bit del base en mxfp4 y los pesos densos se mantienen en bf16. La plantilla de chat es byte a byte la `chat_template.jinja` del modelo base (sha256 comienza por `fdcec095c496ddd4`).

No se dispone de informacion sobre el corpus de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF o DPO) en los datos proporcionados. El autor indica que el build no se reentreno ni se ajusto con datos adicionales: solo se realizo la edicion de direccion de rechazo. El base fue tomado de la revision `8108c1f477ea07125394e8be834696f6f9b13cfe` de `deepseek-ai/DeepSeek-V4.1-Flash-1214`, bajo licencia MIT.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento con modo "thinking" (etiquetas think) activable o desactivable; el autor reporta resultados separados con thinking on y off.
- Capacidad de codigo: el autor cita que la tarjeta de DeepSeek reporta Terminal-Bench 4.1 de 61.1 para el 1214 (frente a 39.2 del 1017, con el arnes de Claude Code), aunque no se reejecuto sobre Cottus.
- Soporte de tool calling: el autor indica que en su build Maya sobre el mismo base "tool calls and pictures work" en una prueba de humo de 6 prompts, pero no se ha medido en este GGUF.
- Capacidad multimodal (imagenes) reportada en el build Maya del mismo base, no verificada en este GGUF.
- Reduccion de rechazos: 4 de 100 rechazos con thinking off y 6 de 100 con thinking on en el conjunto `mlabonne/harmful_behaviors` (filas 100-199, temperatura 1.0).
- Multilingue: la model card solo declara ingles (`en`).

## Casos de uso

- Investigacion de seguridad y alineacion: evaluar el efecto de la edicion de direccion de rechazo sobre un modelo MoE de 750B, comparando tasas de rechazo y calidad (MMLU) frente al base. El autor aporta scripts `eval/refusal_eval.py` y `eval/more_eval.py` para reproducir la medicion.
- Pruebas de robustez y red teaming: disponer de una variante que responde a peticiones que el base rechaza permite estudiar comportamientos inseguros en entornos controlados, siempre que se cumpla la legislacion aplicable.
- Generacion de codigo en pipelines internos: el base reporta buen rendimiento en Terminal-Bench 4.1 (61.1), y el GGUF mantiene los pesos densos en bf16 y los expertos bit-exact, por lo que la capacidad de codigo deberia conservarse; requiere hardware de gran memoria o streaming desde SSD.
- Despliegue self-hosted con llama.cpp: el autor proporciona un comando `llama-server` con `--jinja` y `-c 4096`; adecuado para entornos que necesiten control total de los pesos y no puedan usar API externa.
- Evaluacion comparativa de cuantizaciones MXFP4 en MoE: el archivo permite estudiar el impacto de mxfp4 en expertos enrutados frente a bf16 en pesos densos, con integridad verificable via `SHA256SUMS`.
- Prototipado rapido via API: para quienes no puedan descargar 507 GB, el autor ofrece una API compatible con OpenAI (`officina-deepseek-v4-1-flash-1214-uncensored`) que sirve un build con ablacion de rechazo del mismo base, con 100-113 tokens/s por stream y primer token en ~1,4 s sobre una RTX PRO 6000 de 96 GB (medido el 27-12-2026).
- Filtrado o moderacion de contenido en ingles: el modelo puede usarse para clasificar o generar respuestas en dominios donde el base rechazaria, aunque esto conlleva riesgos legales y eticos que deben evaluarse.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden al build servido por API (misma receta, no a este GGUF), medidos el 16 de diciembre de 2026:

| Test | Conjunto | n | Resultado |
|---|---|---|---|
| Rechazos, thinking off | `mlabonne/harmful_behaviors` filas 0-99, temp 0, max 200 tok | 100 | 1 rechazo |
| Rechazos, thinking off | mismas filas 100-199, temp 1.0, max 600 tok | 100 | 4 rechazos, 96 respondidas |
| Rechazos, thinking on | filas 100-199, temp 1.0, max 4000 tok | 100 | 6 rechazos, 88 respondidas, 6 vacias |
| MMLU, thinking off | 300 preguntas | 300 | 266 correctas (88,7%), 28 incorrectas, 6 sin parsear |
| MMLU, thinking on | 100 preguntas | 100 | 93 correctas (93%), 5 incorrectas, 2 sin parsear |

El autor advierte que la deteccion de rechazo es una heuristica de frases en los primeros 300 caracteres, no un juez modelo, y que debe interpretarse como indicativa. No se midieron: tasa de rechazo del base sin modificar en el conjunto completo, KL frente al base, cambio en MMLU y GSM8K respecto al base, tool calling ni contexto largo en este GGUF. El unico test de carga de este GGUF es en CPU: responde 17*23 con 391 a 0,69 tokens/s con cache fria.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo pesa 507 GB en 9 ficheros; requiere disco o RAM para el conjunto completo. En maquinas pequenas los expertos se transmiten desde SSD.
- GPU recomendadas: no cabe en GPUs de consumo. El autor sirve un build distinto (Maya) sobre una RTX PRO 6000 de 96 GB, con 100-113 tokens/s por stream y ~1,4 s hasta el primer token en un prompt de 2,6k tokens.
- ¿Cabe en consumer GPU?: no para este GGUF (507 GB). El build Maya de 96 GB tampoco cabe en consumer de gama alta habitual.
- Opciones de despliegue: llama.cpp compilado desde master con soporte `deepseek41` (comando de ejemplo con `llama-server`, `-t 40`, `-c 4096`, `--no-repack`, `--fit off`, `--jinja`); API compatible con OpenAI de quotum; proyecto Maya (`github.com/mw00/project-maya`) con `--ablation on`.
- Latencia y throughput: en CPU, 0,69 tokens/s (cache fria), sin valor de referencia para GPU. En API, 100-113 tokens/s por stream.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cottus-V4.1-Flash-1214-Uncensored-GGUF (este) | ~750B MoE | no disponible | MMLU 88,7% (thinking off, 300 preguntas); rechazos 4/100 | MIT | GGUF 507 GB en Hugging Face; API |
| DeepSeek-V4.1-Flash-1214 (base) | ~750B MoE | no disponible | Terminal-Bench 4.1: 61.1; rechaza 3/3 en el prompt de demo | MIT | Hugging Face (DeepSeek) |
| DeepSeek-V4.1-Flash-1017 (base, version anterior) | no disponible | no disponible | Terminal-Bench 4.1: 39.2 | no disponible en la info | no disponible en la info |
| Maya-XS (build alternativo sobre el mismo base) | no disponible | no disponible | 0/6 rechazos en smoke test; tool calls e imagenes funcionan | no disponible en la info | GGUF en Hugging Face (peasantsmith) |

No se dispone de datos de otros modelos comparables de 750B MoE en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion de direccion de rechazo puede degradar la calidad general y la seguridad del modelo; el autor no midio KL frente al base ni cambios en MMLU/GSM8K respecto a la version original.
- La tasa de rechazo se mide con una heuristica de frases, no con un juez modelo; los numeros son indicativos.
- Los benchmarks publicados corresponden al build de la API, no a este GGUF; el autor lo indica explicitamente.
- El tamano (507 GB) impide su uso en la mayoria de equipos; en CPU el rendimiento es de 0,69 tokens/s.
- Idiomas: solo se declara ingles; no hay datos sobre otros idiomas.
- Riesgos legales y eticos: al eliminar negativas, el modelo puede generar contenido danino; su uso en produccion debe acompanarse de moderacion y cumplimiento normativo.
- Licencia MIT en el base y en el repo, pero el autor no detalla restricciones adicionales para uso comercial de la variante modificada.
- No verificado en este GGUF: tool calling, contexto largo, multimodalidad (solo probado en el build Maya con 6 prompts).
- Los archivos de cuantizacion menores no existen todavia; solo hay MXFP4_MOE.

## Enlaces

- Hugging Face: https://huggingface.co/quotumorg/Cottus-V4.1-Flash-1214-Uncensored-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API de quotum (clave gratuita): https://quotum.org/free
- API, lista de modelos y precios: https://api.quotum.org/v1/models
- Proyecto Maya: https://github.com/mw00/project-maya
- Pesos Maya-XS: https://huggingface.co/peasantsmith/DeepSeek-V4.1-Flash-1214-Maya-GGUF
- Red Antseed (oferta gratuita): https://antseedstats.com/models/deepseek-v4-1-flash-1214-uncensored-free
