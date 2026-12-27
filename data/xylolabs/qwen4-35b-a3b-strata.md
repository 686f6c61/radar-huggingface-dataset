# Xylolabs/Qwen4-35B-A3B-Strata

## Resumen

Qwen4-35B-A3B-Strata es una version cuantizada en formato Strata de Xylolabs del modelo multimodal Qwen/Qwen4-35B-A3B, un modelo MoE (mixture of experts) con 35.000 millones de parametros totales y 3.000 millones activos, orientado a tareas image-text-to-text. La cuantizacion emplea el esquema propietario Strata, que distribuye los pesos en ficheros autocontenidos de distinta precision (Compact, Balanced y Ultra) y mantiene la torre de vision en BF16.

El modelo resuelve el problema de desplegar un MoE multimodal de gran tamano en entornos con VRAM limitada: el tier Balanced ocupa 22,63 GB y cabe en una GPU de 24 GB, mientras que Compact baja a 11,49 GB para equipos de 12-16 GB. El modelo base Qwen4 introduce una arquitectura hibrida de atencion lineal y atencion dispersa con ventana nativa de 1.000.000 de tokens, pensada para agentes de horizonte largo.

Es relevante ahora por su relacion entre precision y huella de memoria (KL media de 0,043 en Balanced frente a BF16) y por su soporte de decodificacion especulativa mediante ficheros MTP separados y un fichero PLE en cuantizacion Q8_0. El repositorio suma 4.006 descargas desde su publicacion el 5 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE con encoder de vision; hibrido de atencion lineal y atencion dispersa, con embeddings n-gram |
| Parametros totales | 20.480.395.008 (segun metadatos del Hub; nombre del modelo: 35B) |
| Parametros activos | 3.000 millones (A3B del nombre; no desglosado en la model card) |
| Longitud de contexto | 1.000.000 de tokens nativos (modelo base Qwen4) |
| Tipos de cuantizacion | Strata en tres tiers: Compact (11,49 GB, por debajo de 4,5 bpw), Balanced (22,63 GB) y Ultra (28,08 GB); fichero PLE en Q8_0 y Q4; torre de vision en BF16; KV cache en fp16 en las mediciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Strata (.strata), GGUF (PLE), safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer causal con encoder de vision y arquitectura de mezcla de expertos de gran dispersion: 35.000 millones de parametros totales con 3.000 millones activos por token. La innovacion principal de la generacion Qwen4 es la combinacion de atencion lineal y atencion dispersa, que reduce el coste y la huella de memoria de la cache KV en secuencias largas y permite una ventana nativa de 1.000.000 de tokens. A ello se anaden embeddings n-gram, que mejoran la calidad sin incrementar el computo ni la memoria del acelerador. La model card del base cita como modelos compatibles Transformers, vLLM, SGLang y TokenSpeed.

La version de Xylolabs no reentrena el modelo: es una cuantizacion. Los ficheros Strata separan el peso principal en tiers de distinta precision (Compact, Balanced, Ultra), mantienen la torre de vision en BF16 y anaden ficheros independientes para MTP (decodificacion especulativa multi-token) y PLE (embeddings posicionales/por capa, segun la nomenclatura del autor), este ultimo tambien disponible en GGUF Q8_0 y Q4. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multimodal: pipeline image-text-to-text, con encoder de vision.
- Razonamiento de horizonte largo y tareas agente multi-paso, gracias a la ventana de 1.000.000 de tokens del modelo base.
- Generacion de codigo, con enfasis declarado del base en desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Eficiencia de tokens: segun el base, menos rondas de interaccion y razonamiento mas conciso por nivel de esfuerzo.
- Decodificacion especulativa mediante fichero MTP separado (`--mtp on` en el arranque de Strata).
- Capacidades multilingues: no disponible (el Hub no lista idiomas).
- Tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo local en estacion de trabajo con GPU de 24 GB: el tier Balanced (22,63 GB) permite ejecutar el MoE con 3.000 millones de parametros activos y un KL medio de 0,043 frente a BF16, adecuado para autocompletado e iteracion de codigo sin enviar datos fuera.
- Agente de analisis de repositorios extensos: la ventana de 1.000.000 de tokens del base y la atencion lineal/dispersa reducen la cache KV, lo que hace viable indexar y razonar sobre codebases completas en una sola pasada.
- Procesamiento de documentos con vision: el pipeline image-text-to-text y la torre de vision en BF16 permiten extraer texto y estructura de capturas, diagramas y PDFs escaneados, con cuantizacion solo en el decodificador para preservar la precision visual.
- Despliegue en servidor con VRAM limitada a 32 GB: el tier Ultra (28,08 GB) ofrece el mejor compromiso de precision (top-1 medio superior al 90 % en los tres conjuntos evaluados) para servicios de inferencia con requisitos de calidad altos.
- Inferencia en memoria muy limitada (12-16 GB): el tier Compact (11,49 GB, por debajo de 4,5 bpw) esta explicitamente pensado para equipos con poca memoria, a costa de un top-1 en WikiText-2 del 75,97 %.
- Flujos agente de horizonte largo con decodificacion especulativa: activar el sidecar MTP reduce el coste por token en tareas de muchas iteraciones, relevante en pipelines de automatizacion de tareas de conocimiento.
- Evaluacion comparativa de cuantizaciones: los ficheros y las graficas de KL y acuerdo top-1 permiten a un equipo de investigacion medir el punto de operacion optimo para su carga de trabajo antes de comprometerse con un despliegue.

## Benchmarks y rendimiento

Mediciones de la model card en `strata-q4-lite` (`--kv fp16`, `Qwen4-35B-A3B-PLE-Q8_0.gguf`) frente a BF16 en WikiText-2, chat y texto held-out:

| Tier | Fichero | Tamano | VRAM | KL media | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---|---:|---|---:|---|---|---|
| Compact | `Qwen4-35B-A3B-Compact.strata` | 11,49 GB | 12-16 GB | 0,337735 | 0,417236 / 75,97 % | 0,238948 / 79,05 % | 0,357021 / 72,57 % |
| Balanced | `Qwen4-35B-A3B-Balanced.strata` | 22,63 GB | 24 GB | 0,042947 | 0,052017 / 90,62 % | 0,025514 / 92,81 % | 0,051308 / 88,93 % |
| Ultra | `Qwen4-35B-A3B-Ultra.strata` | 28,08 GB | 32 GB+ | 0,032505 | 0,037684 / 91,87 % | 0,018979 / 93,70 % | 0,040851 / 90,22 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada por tier (segun la model card): Compact 12-16 GB, Balanced 24 GB, Ultra 32 GB o mas.
- GPU recomendadas: el tier Ultra encaja en A100 40/80 GB y H100; Balanced en RTX 4090, RTX 5090 o L40S (24 GB); Compact en GPUs de 16 GB como RTX 4080 o A4000.
- Caveat: el fichero PLE Q8_0 y la cache KV en fp16 se suman a la cifra del tier, por lo que el margen en GPUs de 24 GB es ajustado y puede requerir reducir la longitud de contexto.
- Opciones de despliegue: motor Strata v0.2.44 (`strata launch --family qwen4-35b-a3b`); el modelo base es compatible con Transformers, vLLM, SGLang y TokenSpeed, pero no queda claro en la informacion disponible si los ficheros `.strata` son consumibles por esos motores.
- Latencia y throughput: no disponibles. La activacion de MTP (`--mtp on`) esta orientada a decodificacion especulativa y a reducir el coste por token.
- El repositorio ocupa 96,7 GB, por lo que es necesario descargar de forma selectiva (`hf download` con ficheros concretos) y no clonar el repo completo.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen4-35B-A3B-Strata | 20,48 B segun Hub (nombre 35B) / 3 B | 1.000.000 (base) | Apache 2.0 | Hugging Face, motor Strata | Cuantizado: 11,49 / 22,63 / 28,08 GB |
| Qwen/Qwen4-35B-A3B | 35 B / 3 B (segun nombre) | 1.000.000 | Apache 2.0 (heredada) | Hugging Face, Qwen Cloud (`qwen4-35b-a3b`) | Pesos BF16 en safetensors; servido como API gestionada |
| Qwen4-Max | no disponible | no disponible | no disponible | Qwen (blog) | Flagship de la serie Qwen4, ultra-sparse, cerrado al publico segun la informacion disponible |

No hay en la informacion proporcionada otros modelos comparables.

## Limitaciones y advertencias

- Discrepancia de recuento de parametros: el nombre indica 35B y los metadatos del Hub informan de 20.480.395.008; no se aclara la causa (posible diferencia entre pesos desplegables y totales con PLE/MTP).
- El tier Compact esta por debajo de 4,5 bpw y pierde mas de 15 puntos de acuerdo top-1 en WikiText-2 respecto a Ultra; no es adecuado para tareas sensibles a la precision.
- La cuantizacion puede degradar mas el razonamiento multimodal que el texto; las mediciones publicadas son de texto (WikiText-2, chat, held-out) y no incluyen evaluaciones de vision, y el quickstart arranca con `--vision off`.
- El motor Strata es un runtime propio con version fijada (v0.2.44); los ficheros `.strata` no son GGUF estandar, por lo que el despliegue con vLLM, llama.cpp u Ollama no esta garantizado.
- El gradiente de calidad entre tiers es grande (KL media de 0,337 en Compact frente a 0,043 en Balanced), de modo que la eleccion de tier debe validarse con datos propios.
- La licencia Apache 2.0 permite uso comercial, pero los pesos derivados de Qwen4 heredan tambien las condiciones del modelo base, que no se detallan en el README citado.
- No hay informacion sobre sesgos, riesgos de alucinacion ni idiomas soportados en la documentacion disponible.
- El repositorio no registra ninguna valoracion (0 likes) a fecha de actualizacion, y la model card remite la instalacion rapida a un prompt para agentes de codigo, lo que puede introducir ejecucion automatica no supervisada si se sigue sin revisar.
- Las instrucciones de arranque cubren solo la configuracion Balanced PLE Q8 con MTP activo y vision desactivada; otras combinaciones no estan documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de tensix-bfp-gptq (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- Motor Strata, release v0.2.44: https://github.com/Niko1221/Strata/releases/tag/v0.2.44
- Repositorio de tokenizer: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud, ficha de Qwen4-35B-A3B: https://www.qwencloud.com/models/qwen4-35b-a3b
- Documento BENCHMARKS.md (PLE Q4 y precision por tensor): referenciado en la model card, no se ha incluido su URL directa en la informacion disponible
