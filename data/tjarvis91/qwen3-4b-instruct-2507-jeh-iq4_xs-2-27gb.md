# tjarvis91/Qwen3-4B-Instruct-2507-JEH-IQ4_XS-2.27GB

## Resumen

Qwen3-4B-Instruct-2507-JEH-IQ4_XS-2.27GB es una cuantizacion GGUF en formato IQ4_XS del modelo Qwen/Qwen3-4B-Instruct-2507, realizada por JE Horizon LLC (Thomas D. Jarvis) mediante llama-quantize con una matriz de importancia (imatrix) calibrada sobre 24 ventanas de 512 tokens. El archivo resultante ocupa 2,27 GB en decimal (2.270.750.208 bytes), lo que supone una reduccion de 3,55x respecto al peso original en FP16 (8,05 GB), con un aumento de perplejidad del 1,29% (de 11,2169 a 11,3620) sobre un extracto fijo de WikiText-2 raw.

El objetivo es ejecutar un modelo de 4.022.468.096 parametros en GPUs de 8 GB de VRAM manteniendo una ventana de contexto de 16.384 tokens con flash attention y claves/valores en F16. En una RTX 5050 el pico de VRAM fue de 4.604 MiB sobre 8.151 MiB, con 2.304 MiB dedicados al buffer KV y 3.547 MiB libres en el pico. La velocidad mediana de generacion reportada es de 88,7 tokens/s en diez prompts cortos de matematicas, codigo y factuales.

Es relevante porque demuestra que un modelo instructivo de ~4B puede desplegarse en hardware consumer de gama media-baja con contexto largo sin sacrificar demasiada calidad, y porque publica verificacion criptografica del artefacto (SHA-256 y revision fijada) junto con la metodologia de calibracion, algo poco habitual en cuantizaciones comunitarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3); cuantizacion GGUF IQ4_XS con imatrix |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (configuracion medida con flash attention, KV en F16) |
| Tipos de cuantizacion | IQ4_XS (unica variante en este repo; existe variante IQ3_M en otro repo del mismo autor) |
| Idiomas soportados | en (segun metadatos del Hub) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (archivo unico, 2.270.750.208 bytes) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del base Qwen/Qwen3-4B-Instruct-2507 (revision cdbee75f17c01a7cc42f958dc650907174af0554). La arquitectura subyacente es la de Qwen3 en su variante de 4B parametros, un transformer denso; esta ficha no dispone de detalles adicionales sobre numero de capas, dimensiones o atencion del modelo original, por lo que no se reportan. El proceso de cuantizacion consistio en convertir los pesos originales a GGUF en FP16 y aplicar llama-quantize con cuantizacion IQ4_XS usando una calibracion llama-imatrix guardada de 24 ventanas de 512 tokens cada una.

Las mediciones se realizaron con llama.cpp build 12974 (commit 72a780e6a). La perplejidad se evaluo sobre ocho ventanas de 512 tokens del mismo extracto fijo de WikiText-2 raw test para ambos archivos (FP16 e IQ4_XS). Diez prompts cortos de matematicas, codigo y factuales produjeron respuestas utilizables sin bucles, con 10/10 coincidencias con la respuesta esperada. No se dispone de informacion sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline text-generation, tag conversational).
- Razonamiento de nivel instructivo: el autor reporta respuestas correctas en 10/10 prompts de matematicas, codigo y factuales (muestra pequena).
- Generacion de codigo: incluida en la bateria de smoke prompts del autor.
- Modo conversacional en llama-cli con la bandera `-cnv` y razonamiento desactivable con `--reasoning off`.
- Contexto largo de hasta 16.384 tokens con flash attention y KV en F16, medido con un prefill de 15.872 tokens y generacion de 16 tokens a 52,5 tokens/s.
- Compatible con endpoints (tag endpoints_compatible).
- No se reportan capacidades de vision, audio, tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente conversacional local en GPU de 8 GB: el modelo cabe completo en VRAM (pico de 4.604 MiB en RTX 5050) con 16.384 tokens de contexto, lo que permite mantener conversaciones multi-turno largas sin offloading a CPU.
- Generacion de codigo en estaciones de trabajo sin GPU de datacenter: con 4B parametros y 88,7 tokens/s medianos, es viable para autocompletado y generacion de fragmentos en editores o scripts locales.
- Procesamiento de documentos largos: el prefill de 15.872 tokens a 52,5 tokens/s permite resumir o extraer informacion de articulos, contratos o informes de decenas de paginas en una sola pasada.
- Prototipado rapido de aplicaciones LLM: al ser un GGUF unico compatible con llama.cpp y endpoints, sirve para validar prompts, plantillas y flujos antes de migrar a un modelo mayor.
- Clasificacion y extraccion de informacion en ingles: tareas factuales y de extraccion estructurada sobre texto en ingles, aprovechando la ventana de 16K.
- Despliegue en entornos con restricciones de memoria o edge: 2,27 GB de pesos permiten ejecutar el modelo en portatiles con GPU consumer de 8 GB o en servidores con multiples instancias concurrentes.
- Evaluacion comparativa de cuantizaciones: el repo publica perplejidad, SHA-256 y revision fijada, lo que lo hace util como referencia reproducible frente a otras cuantizaciones del mismo base (por ejemplo, la variante IQ3_M de 2,00 GB del mismo autor).

## Benchmarks y rendimiento

| Metrica | Original (FP16) | Este modelo (IQ4_XS) | Cambio |
|---|---:|---:|---:|
| Tamano del archivo de pesos (GB decimales) | 8,05 | 2,27 | 3,55x menor |
| Perplejidad (WikiText-2 raw, 8 ventanas de 512 tokens) | 11,2169 | 11,3620 | +1,29% |
| VRAM pico en RTX 5050 (16.384 tokens, FA, KV F16) | no disponible | 4.604 MiB de 8.151 MiB | no disponible |
| Buffer KV a 16.384 tokens | no disponible | 2.304 MiB | no disponible |
| Velocidad mediana de generacion (10 prompts cortos, RTX 5050) | no disponible | 88,7 tokens/s | no disponible |
| Prefill de 15.872 tokens + 16 tokens generados | no disponible | 52,5 tokens/s | no disponible |
| Acierto en 10 smoke prompts (matematicas, codigo, factual) | no disponible | 10/10 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son mediciones del autor en el setup indicado y con una muestra pequena; no establecen precision general.

## Requisitos de hardware

- VRAM estimada para inferencia: ~4,6 GB en el pico medido con 16.384 tokens de contexto, flash attention y KV en F16 (2,27 GB de pesos + 2.304 MiB de buffer KV + overhead). Con contexto menor, el uso de VRAM baja proporcionalmente.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM. El autor verifico en RTX 5050 (8 GB). No se reportan mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o superiores (RTX 5050, 4060, 3060 Ti, 3070, 4070, etc., segun el mismo presupuesto de VRAM). En GPUs de 6 GB requeriria reducir contexto o cuantizar el KV.
- Opciones de despliegue: llama.cpp (build 12974 o posterior, comando de ejemplo en la model card con `-ngl 999 -c 16384 -fa on -ctk f16 -ctv f16 --reasoning off -cnv`). No se mencionan vLLM, Ollama ni TGI en la informacion disponible, aunque al ser GGUF estandar es compatible con el ecosistema llama.cpp.
- Latencia y throughput: 88,7 tokens/s medianos en generacion sobre RTX 5050 con prompts cortos; 52,5 tokens/s en un prefill de 15.872 tokens seguido de 16 tokens generados.
- Verificacion del artefacto: SHA-256 `262804270f56b68ac6a0ad96bbc9083d6f781af794c5546484d235009823c9bb` en la revision b0438e04ae56864919f1a998333cd374ef813405.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano de pesos | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-JEH-IQ4_XS-2.27GB (este) | 4,02B | 16.384 (medido) | 2,27 GB (IQ4_XS) | Apache 2.0 | Perplejidad 11,3620; 88,7 tok/s en RTX 5050 |
| Qwen3-4B-Instruct-2507-JEH-IQ3_M-2.00GB | 4,02B | no disponible | 2,00 GB (IQ3_M) | Apache 2.0 | Misma familia, cuantizacion mas agresiva; enlazado por el autor |
| Qwen/Qwen3-4B-Instruct-2507 (FP16) | 4,02B | no disponible en esta ficha | 8,05 GB | Apache 2.0 | Modelo base sin cuantizar; perplejidad 11,2169 |

No se dispone de datos comparativos con otros modelos de la misma categoria (por ejemplo, Llama 3.2 3B o Gemma 3 4B) en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion se basa en diez prompts cortos y ocho ventanas de 512 tokens; la muestra es pequena y no establece precision en tareas generales, tal como advierte el propio autor.
- La cuantizacion IQ4_XS introduce una perdida medible de calidad: +1,29% de perplejidad frente al FP16. En tareas sensibles a precision puede ser insuficiente.
- Idioma: los metadatos del Hub declaran unicamente ingles (`en`); no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinacion: inherente a modelos de 4B; no se han publicado evaluaciones de factualidad.
- Sesgos: no se reporta analisis de sesgos en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y la atribucion al modelo base Qwen y al cuantizador JE Horizon LLC.
- Reproducibilidad: las cifras de rendimiento dependen de los prompts, la calibracion y los ajustes de runtime exactos; repetirlas exige el mismo entorno (llama.cpp build 12974, misma imatrix, mismos parametros).
- El repo tiene 0 likes y 640 descargas; es una cuantizacion comunitaria sin validacion independiente mas alla de la publicada por el autor.
- El contexto de 16.384 tokens esta medido con KV en F16; usar cuantizacion de KV o contextos mayores cambiara el presupuesto de VRAM y puede degradar la calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tjarvis91/Qwen3-4B-Instruct-2507-JEH-IQ4_XS-2.27GB
- Revision fijada (b0438e04ae56): https://huggingface.co/tjarvis91/Qwen3-4B-Instruct-2507-JEH-IQ4_XS-2.27GB/tree/b0438e04ae56864919f1a998333cd374ef813405
- Variante IQ3_M del mismo autor: https://huggingface.co/tjarvis91/Qwen3-4B-Instruct-2507-JEH-IQ3_M-2.00GB
- Modelo base Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Revision del modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/tree/cdbee75f17c01a7cc42f958dc650907174af0554
- Indice de investigacion JE Horizon: https://github.com/jarvist0254/research
- Sitio del cuantizador: https://jehorizon.com
- Discord de la comunidad: https://discord.gg/PtuHZDv5ju
