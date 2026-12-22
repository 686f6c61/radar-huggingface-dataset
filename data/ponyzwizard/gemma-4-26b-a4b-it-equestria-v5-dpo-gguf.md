# ponyzwizard/gemma-4-26B-A4B-it-equestria-v5-dpo-GGUF

## Resumen

`ponyzwizard/gemma-4-26B-A4B-it-equestria-v5-dpo-GGUF` es un ajuste fino del modelo `google/gemma-4-26B-A4B-it` (arquitectura MoE de 26B parametros totales y 4B activos) orientado a dialogo de personajes en tiempo real, conversaciones entre multiples personajes y generacion de etiquetas estructuradas de accion y estado para el proyecto Home: Equestria (0.3.2+ Ponyville Overhaul). Lo mantiene el usuario de Hugging Face `ponyzwizard` y se distribuye como un unico archivo GGUF cuantizado con imatrix.

El modelo se ha entrenado en dos fases: primero un SFT QLoRA (v4) y despues un DPO QLoRA (v5-DPO), ambos con el modo de razonamiento desactivado (`enable_thinking=False`) para reducir la latencia en inferencia local. La cuantizacion emplea precision mixta: proyecciones de atencion en Q8_0, expertos MoE en IQ4_XS e IQ4_NL, embeddings en Q6_K y normas en F32, con un archivo resultante de 14,79 GB (13,77 GiB) que cabe en una GPU de 24 GB de VRAM con descarga completa a GPU y contexto de 16K a 32K.

Su relevancia es acotada pero clara: demuestra un pipeline completo y reproducible de ajuste fino de un MoE grande con Unsloth y TRL sobre datos de dominio, con evaluacion automatica contra parsers de produccion, y ofrece un caso practico de cuantizacion imatrix guiada por dominio. La model card indica que esta version ha sido reemplazada por `gemma-4-26B-A4B-it-equestria-v7-dpo-GGUF`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Gemma 4 26B-A4B: 128 expertos, 8 activos) |
| Parametros totales | 25.233.142.046 (segun metadatos del Hub; ~26B nominales) |
| Parametros activos | ~4B (denominacion A4B del modelo base) |
| Longitud de contexto | 16.384 a 32.768 tokens en configuracion recomendada (entrenado con longitud maxima de secuencia 8192) |
| Tipos de cuantizacion | Imatrix IQ4_XS con atencion Q8_0 (denominado iIQ4_XS_Q8attn): atencion Q8_0, expertos MoE IQ4_XS + IQ4_NL, embeddings Q6_K, normas y routers en F32 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo, 14,79 GB / 13,77 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 128 expertos y 8 activos por token, de ahi la denominacion 26B-A4B. El ajuste se realizo con Unsloth y TRL, con `enable_thinking=False` y longitud maxima de secuencia de 8192 tokens. La etapa 1 (v4 SFT) uso QLoRA de 4 bits con rango 16, alpha 16 y enmascaramiento de perdida solo en la respuesta, sobre 562 ejemplos de entrenamiento y 62 de validacion validados contra los parsers del juego (0 etiquetas descartadas, 0 defectos de formato o higiene), con lr 8,5e-5 durante 2,5 epocas y fusion posterior en los pesos BF16 del base.

La etapa 2 (v5-DPO) aplico un DPO QLoRA conservador de 4 bits con rango 8, alpha 16, beta 0,12 y perdida sigmoide, congelando el router MoE y usando logprobs de referencia precalculados exactos. Los datos fueron 224 pares de preferencia de entrenamiento y 25 de validacion, cubriendo turnos individuales de 16 personajes y conversaciones grupales, emparejando rollouts limpios de v4 con objetivos reescritos de voz y cumplimiento de personaje. Se entreno con lr 1,5e-5, schedule coseno y 2,0 epocas, y se fusiono en BF16 antes de cuantizar a iIQ4_XS_Q8attn.

La cuantizacion se genero con una matriz de importancia especifica del dominio (120 fragmentos de calibracion, 295 entradas) y precision mixta: 115 tensores de proyecciones de atencion en Q8_0, 90 tensores de normas en F32, 30 tensores de expertos en IQ4_XS, 30 en IQ4_NL, 30 routers y escalas en F32, y `token_embd.weight` en Q6_K. El GGUF contiene unicamente los pesos del modelo de lenguaje de texto: no incluye proyector de vision ni archivo `mmproj`.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogo de personaje en tiempo real.
- Produccion de etiquetas estructuradas de accion, grupo y habla segun el formato de parsers de Home: Equestria.
- Conversaciones multi-personaje con alternancia de voces diferenciadas por personaje.
- Cumplimiento de formato e higiene estilistica (0 etiquetas descartadas y 0 LLM-isms en la sonda de voz de 46 casos).
- Inferencia de baja latencia con razonamiento desactivado (`--reasoning off`), alineado con el entrenamiento.
- Compatibilidad con decodificacion especulativa MTP usando el cabezal borrador `mtp-gemma-4-26B-A4B-it.gguf`, ya que el router MoE se mantuvo congelado durante el DPO.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Vision y audio: no disponibles (el GGUF no incluye proyector multimodal).

## Casos de uso

- Dialogo de PNJ en videojuegos: el modelo genera turnos de personaje con etiquetas de accion y habla que los parsers de Home: Equestria (0.3.2+) consumen directamente, con 80,0% de aprobacion estricta en la suite de 60 casos retenidos.
- Banter entre multiples personajes: soporta conversaciones grupales con diversidad lexica entre personajes (0,930 y 0,944 en prompts neutros compartidos frente a 0,902 y 0,932 en v4), adecuado para escenas con varios interlocutores.
- Inferencia local en tiempo real: con `--reasoning off` y cuantizacion iIQ4_XS_Q8attn cabe en 24 GB de VRAM con descarga completa y contexto de 16K, y alcanza aproximadamente 145-175 tok/s en una RTX 4090 con decodificacion especulativa MTP.
- Servidor de dialogo en red local: se despliega con `llama-server` en `127.0.0.1:18791` con alias `gemma-4-26b-a4b`, parametros de muestreo recomendados (temp 0,6, top-k 64, top-p 0,9, min-p 0,05, repeat-penalty 1,1) y contexto de 16384, integrable en un cliente de juego por HTTP.
- Generacion de contenido narrativo con estado estructurado: util para producir acciones con canales de movimiento controlados (mejora de 4/5 a 5/5 en aprobacion estricta de canal unico de movimiento tras el DPO).
- Evaluacion de pipelines de ajuste fino: sirve como referencia reproducible de SFT + DPO sobre un MoE de 26B con evaluacion automatica contra parsers de produccion.
- Prototipado de personajes con voz consistente: la sonda de voz de 46 casos y 16 personajes da 97,8% de comprobaciones aprobadas y 95,7% de aprobacion estricta, con longitud media hablada de 24,6 palabras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta evaluaciones internas de dominio.

Cumplimiento de acciones, etiquetas y formato (suite retenida de 60 casos, `--reasoning off`, temperatura 0,6):

| Modelo | Comprobaciones aprobadas | Higiene limpia | Aprobacion estricta |
|---|---|---|---|
| v4 SFT (iIQ4_XS_Q8attn) | 47/60 (78,3%) | 54/60 (90,0%) | 44/60 (73,3%) |
| v5-DPO (iIQ4_XS_Q8attn) | 50/60 (83,3%) | 53/60 (88,3%) | 48/60 (80,0%) |
| google/gemma-4-26B-A4B-it QAT Q4_0 (linea base inicial de 36 casos) | 19/36 (52,8%) | no disponible | 11/36 (30,6%) |

Mejoras destacadas de v5-DPO sobre v4: `movement_stop_stay` pasa de 3/9 a 7/9, `movement_follow` de 5/9 a 7/9 y `single_movement_channel` de 4/5 a 5/5 en aprobacion estricta.

Sonda de voz de personaje (46 casos, 16 personajes): 45/46 comprobaciones aprobadas (97,8%), 44/46 aprobacion estricta (95,7%), 0 etiquetas descartadas, 0 LLM-isms, 0 guiones largos, longitud media hablada de 24,6 palabras.

## Requisitos de hardware

- VRAM estimada: 14,79 GB (13,77 GiB) de pesos; la model card indica que cabe comodamente en 24 GB de VRAM con descarga completa a GPU y contexto de 16K a 32K.
- GPU recomendadas: RTX 4090 (24 GB) para descarga completa con contexto de 16K-32K; el rendimiento medido con MTP es de aproximadamente 145-175 tok/s en RTX 4090. No se han publicado datos para A100 ni H100.
- GPU de consumo: cabe en tarjetas de 24 GB; para tarjetas de 16 GB o menos no hay datos publicados sobre el particionado de capas.
- Opciones de despliegue: `llama.cpp` / `llama-server` con `--n-gpu-layers 99` y `--reasoning off`; compatible con el ecosistema GGUF (Ollama y otros motores basados en llama.cpp no estan confirmados en la informacion disponible). No hay datos sobre vLLM ni TGI para este GGUF.
- Decodificacion especulativa: opcional con `--model-draft mtp-gemma-4-26B-A4B-it.gguf`, `--spec-type draft-mtp` y `--spec-draft-n-max 3`.
- Descarga: `hf download ponyzwizard/gemma-4-26B-A4B-it-equestria-v5-dpo-GGUF gemma-4-26B-A4B-it-equestria-v5-dpo.iIQ4_XS_Q8attn.gguf`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-26B-A4B-it-equestria-v5-dpo (iIQ4_XS_Q8attn) | 25,2B totales / ~4B activos | 16K-32K en configuracion recomendada | 83,3% comprobaciones, 80,0% estricto (60 casos) | Apache 2.0 | GGUF en Hugging Face |
| google/gemma-4-26B-A4B-it (QAT Q4_0) | 26B totales / 4B activos | no disponible | 52,8% comprobaciones, 30,6% estricto (36 casos) | Apache 2.0 | Hugging Face |
| gemma-4-26B-A4B-it-equestria-v4 SFT (iIQ4_XS_Q8attn) | 25,2B totales / ~4B activos | 16K-32K en configuracion recomendada | 78,3% comprobaciones, 73,3% estricto (60 casos) | Apache 2.0 | GGUF en Hugging Face |
| gemma-4-26B-A4B-it-equestria-v7-dpo | no disponible | no disponible | no disponible | no disponible | GGUF en Hugging Face (sucesor recomendado) |

## Limitaciones y advertencias

- Version reemplazada: la model card indica explicitamente que esta ficha queda sustituida por `gemma-4-26B-A4B-it-equestria-v7-dpo-GGUF`.
- Uso previsto restringido: disenado para dialogo local en Home: Equestria con sus prompts de personaje y su formato de etiquetas; no es un modelo de proposito general para razonamiento ni para codigo.
- Solo ingles: el unico idioma declarado es `en`.
- Razonamiento desactivado: entrenado con `enable_thinking=False`; debe usarse con `--reasoning off` para alinearse con el entrenamiento.
- Alucinacion: no hay datos publicados sobre tasas de alucinacion; la evaluacion se limita al cumplimiento de formato y voz de personaje.
- Sesgos: no se han publicado analisis de sesgos en la informacion disponible.
- Cuantizacion: al ser IQ4_XS, la model card advierte de que las salidas pueden diferir ocasionalmente de los pesos BF16 completos en casos limite.
- Multimodalidad: el GGUF no incluye proyector de vision ni archivo `mmproj`, por lo que no hay capacidades de vision.
- Datos de entrenamiento muy pequenos: 562 ejemplos de SFT y 224 pares de DPO, lo que limita la generalizacion fuera del dominio del juego.
- Licencia Apache 2.0: permite uso comercial, pero las limitaciones de dominio y de idioma siguen aplicando.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ponyzwizard/gemma-4-26B-A4B-it-equestria-v5-dpo-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Sucesor recomendado: https://huggingface.co/ponyzwizard/gemma-4-26B-A4B-it-equestria-v7-dpo-GGUF
- Repositorio de Home: Equestria: https://github.com/homedevanon/home-equestria
