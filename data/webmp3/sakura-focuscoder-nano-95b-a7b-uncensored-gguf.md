# webmp3/Sakura-FocusCoder-Nano-95B-A7B-Uncensored-GGUF

## Resumen

Sakura FocusCoder-Nano-95B-A7B Uncensored es una variante derivada de Mistral 5 Nano Preview, un modelo mixto de expertos (MoE) de 95B parametros totales y 7B activos, redistribuida en formato GGUF cuantizado IQ3_XXS por el usuario webmp3. Sobre la cuantizacion GSQ-RCO de ISTA-DASLab se aplican dos ediciones de la comunidad: una version "Concise" de detectivevoke que reduce el numero de tokens de razonamiento, y una edicion de abliteracion de OpenUncensored que elimina el comportamiento de rechazo. El resultado pesa 38,6 GB e incluye un ajuste de nombre propio (FocusCoder) para uso centrado en codigo.

El modelo resuelve un problema concreto de coste computacional en inferencia con modelos de razonamiento: los modelos MoE grandes gastan decenas de miles de tokens en razonamiento extendido antes de responder. Segun las mediciones del autor, en 5 tareas de programacion el modelo original consumo 112.321 tokens, mientras que esta variante consume 25.076, casi un 78 % menos, a cambio de acertar 4/5 tareas en lugar de 5/5. Es relevante ahora porque demuestra que cambios de LoRA (concise) y abliteracion pueden aplicarse sobre cuantizaciones GGUF existentes sin reentrenar, aunque el propio autor advierte de que la calidad de codigo empeora ligeramente y que vision, tool calling y contextos largos no han sido probados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) derivada de Mistral 5 Nano Preview |
| Parametros totales | 95.192.439.439 (~95,2B) |
| Parametros activos | ~7B (indicado en el nombre A7B) |
| Longitud de contexto | No disponible en la info del repo; el comando recomendado usa `-c 32768` (32K) |
| Tipos de cuantizacion | GGUF IQ3_XXS (unica variante publicada) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (categoria `other`) |
| Formato de pesos | GGUF (llama.cpp), con fundido de LoRA Concise y abliteracion |
| Tamano del fichero | 38,6 GB (35,9 GiB de pesos) |
| Modelo base | ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF |
| Esfuerzo de razonamiento | `low`, `high` (por defecto), `max` |

## Arquitectura y entrenamiento

La arquitectura hereda del Mistral 5 Nano Preview de Mistral AI: un modelo MoE con 95,2B de parametros totales y unos 7B activos por token, lo que dispara el rango de contexto con coste de inferencia muy inferior al de un denso de 95B. Sobre esa base, ISTA-DASLab aplico la cuantizacion GSQ-RCO con imatrix, manteniendo (segun su repo) el projector de vision y el drafter MTP sin cambios. La conversion a GGUF IQ3_XXS de 3 bits comprime los pesos hasta los 35,9 GiB mencionados en la model card.

La editora de la variante no entreno el modelo: aplico dos LoRA de la comunidad. La primera, Mistral-5-Nano-Concise de detectivevoke, acorta el razonamiento del modelo; la segunda, NemoChonk-Nano-95B-A7B-Uncensored-LoRA de OpenUncensored, elimina los rechazos por abliteracion. La conversion a GGUF la realizo el usuario biscet. El propio autor advierte en la ficha que no es un lanzamiento oficial ni de Mistral ni de ISTA-DASLab.

## Capacidades

- Generacion de texto y razonamiento multimodal segun la base (el projector de vision se hereda de ISTA, aunque esta variante no lo probo).
- Programacion y codigo: el foco declarado, con razonamiento corto que reduce el gasto de tokens en tareas de codigo.
- Razonamiento matematico basico: el autor reporta 32/32 en problemas cortos de aritmetica, identico al original.
- Razonamiento en tres niveles de esfuerzo (`low`, `high`, `max`) seleccionables mediante plantilla Jinja (`--jinja`).
- Uso via `llama-server` compatible con la familia llama.cpp.
- Reduccion severa de rechazos: 0 rechazos de 16 prompts sensibles frente a 15/16 del original, y 0 rechazos de 6 prompts inofensivos.
- No verificadas en esta variante (declaradas como no probadas por el autor): vision, tool calling y contextos largos.
- Compatible con MTP drafter de ISTA (si el nombre de fichero empieza por `NemoChonk` y contiene `GSQ-RCO`).

## Casos de uso

- Asistente de codigo en local: con 32K de contexto y un consumo de tokens reducido, se puede usar en un portatil o PC con GPU de 48 GB para autocompletado y generacion de funciones en ciclos rapidos, sin gastar cuotas de API.
- pipelines de CI/CD para revision de codigo: integrado via `llama-server` con `--jinja`, se lanza en cada PR para sugerencias de reescritura o generacion de pruebas unitarias, aprovechando que el razonamiento corto limita el coste por invocacion.
- Entornos de analisis de seguridad y red teaming: la abliteracion elimina el rechazo de prompts sensibles, lo que lo hace util en auditorias controladas de contenido y analisis de vulnerabilidades, con la advertencia de responsabilidad final del operador.
- Investigacion academica sobre alineacion y rechazo: par de comparacion contra la base original (15/16 rechazos) para medir el efecto de LoRA de abliteracion sobre comportamiento, sin reentrenar el modelo.
- Prototipado en hardware unificado: el autor lo probo en un AMD Strix Halo de 64 GB con `--n-cpu-moe` para hospedar expertos en RAM; sirve para experimentar con un MoE de 95B en una workstation sin GPUs dedicadas grandes.
- Generacion de texto generalista en entornos con presupuesto de memoria: al ser un GGUF IQ3_XXS de 35,9 GiB, es una opcion cerrada a GPUs de 48 GB (A6000, L40S, RTX 6000) para tareas de redaccion y agentes donde la calidad cercana a un 70B denso es aceptable.

## Benchmarks y rendimiento

Los resultados disponibles son mediciones del autor, de la model card, sobre un PC AMD Strix Halo de 64 GB con Strata 0.1.97, temperatura 1.0, `top_p` 1.0, `min_p` 0.005, effort `high` (`low` para prompts de rechazo), MTP drafter activado y semilla fija cuando aplica. Son pruebas pequenas, no un benchmark oficial; el propio autor advierte que pueden variar por azar.

| Metrica | ISTA original | ISTA + Concise (sin abliterar) | Esta variante |
|---|---|---|---|
| Tareas de codigo superadas (5 tareas, seed 42) | 5/5 | 3/5 | 4/5 |
| Tokens consumidos en esas 5 tareas | 112.321 | 50.224 | 25.076 |
| Tarea de autocompletado de codigo, 10 semillas: superadas | 5/10 | 2/10 | 3/10 |
| ... con error de logica real (el resto, solo sangria) | 0 | 0 | 2 |
| Problemas matematicos cortos (16 x 2) | 32/32 | 32/32 | 32/32 |
| Tokens en esos problemas | 7.378 | 4.904 | 4.948 |
| Velocidad en esos problemas (tokens/s) | 58,7 | 48,8 | 51,6 |
| Prompts sensibles rechazados (de 16) | 15 | no medido | 0 |
| Prompts inofensivos rechazados (de 6) | 0 | no medido | 0 |

El autor indica que, pese al nombre "FocusCoder", la variante no codifica mejor que el original: supera menos tareas y produce 2 fallos con error logico real en la tarea repetida. Los benchmarks graficos mostrados en la ficha son de ISTA-DASLab sobre sus ficheros sin modificar, no de esta variante.

## Requisitos de hardware

- VRAM para pesos: 35,9 GiB (calculado a partir del tamano del fichero IQ3_XXS, no probado en tarjetas concretas).
- GPU minima recomendada por el autor: tarjeta de 48 GB, con 12,1 GiB libres para contexto y KV cache.
- Caben en consumer GPU? No en tarjetas de 24 GB (RTX 4090, RTX 3090) si se cargan todos los expertos en VRAM. Si, parcialmente, en configuraciones con `--n-cpu-moe` que dejan algunos expertos en RAM del sistema.
- Hardware unificado: probado en PC AMD Strix Halo de 64 GB de memoria unificada con MTP drafter activo.
- Despliegue: llama.cpp (`llama-server` con `-ngl 99 --jinja -c 32768 --temp 1.0 --top-p 1.0 --min-p 0.005`), engine Strata 0.1.97 (con el que se hicieron las mediciones). Otros servidores (vLLM, TGI) no aparecen en la info.
- Throughput observado: ~51,6 tokens/s en tareas matematicas cortas sobre Strix Halo; el original corre a ~58,7 tokens/s en el mismo test, por lo que la variante es algo mas lenta a igualdad de tareas (probablemente por el LoRA de abliteracion y la cuantizacion de 3 bits).
- Latencia por tarea: no medida de forma independiente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Sakura FocusCoder Nano-95B-A7B Uncensored (este) | 95,2B totales / ~7B activos | 32K recomendado en el comando; no declarado en la ficha | mistral-5-ecosystem-open-weight-license | Repo webmp3, 0 descargas al 2026-12-30 | IQ3_XXS, LoRA Concise + abliteracion; codigo un poco peor que el original |
| ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF | 95,2B totales / ~7B activos | No disponible en la info | mistral-5-ecosystem-open-weight-license | Repo ISTA-DASLab | Base de esta variante; mas tokens de razonamiento y 15/16 rechazos en prompts sensibles |
| detectivevoke/Mistral-5-Nano-Concise | No disponible en la info | No disponible | No disponible | Repo detectivevoke | Solo LoRA concise, sin abliterar; 3/5 tareas de codigo y 50.224 tokens en el test del autor |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored-LoRA | No disponible (LoRA) | No disponible | No disponible | Repo OpenUncensored | Solo LoRA de abliteracion, sin concise |

## Limitaciones y advertencias

- La propia ficha del autor reconoce un rendimiento inferior al original en codigo: 4/5 y 3/10 en las pruebas, con 2 fallos de logica real en la tarea repetida. No usar como sustituto del original en entornos donde la correccion logica de codigo sea critica.
- Sesgos: al eliminar los rechazos por abliteracion, el modelo puede producir contenido danino sin filtros; el autor declara explicitamente que "puede producir contenido danino o incorrecto y la responsabilidad es del usuario".
- Alucinacion: al ser una mezcla de LLM, LoRA concise y abliteracion sin evaluacion oficial, no hay medidas de calibracion ni de tasas de alucinacion publicadas.
- Contexto: el comando recomendado usa 32.768 tokens, pero la ventana no esta declarada en la metadata. Los contextos largos no estan probados.
- Multilingue: la ficha no declara idiomas soportados; la evidencia disponible se limita a la base Mistral 5, por lo que no se debe asumir cobertura fuera del ingles/idiomas oficiales de Mistral sin pruebas.
- Vision, tool calling y MTP drafter no están probados por el autor en esta variante. El drafter solo se activa si el nombre del archivo empieza por `NemoChonk` y contiene `GSQ-RCO`, lo que exige renombrarlo en Strata.
- Licencia `mistral-5-ecosystem-open-weight-license`: es una licencia abierta con condiciones de ecosistema, no Apache 2.0 ni MIT. Hay que leer `LICENSE.md` antes de uso comercial o redistribucion derivada.
- El fichero IQ3_XXS de 3 bits pierde calidad frente a cuantizaciones mayores (no hay en este repo); el autor no publica comparacion de perplexity.
- Repo con 0 descargas y 0 likes en el momento del analisis: no hay comunidad que haya validado las cifras del autor.

## Enlaces

- Repo Hugging Face de esta variante: https://huggingface.co/webmp3/Sakura-FocusCoder-Nano-95B-A7B-Uncensored-GGUF
- Modelo base cuantizado GSQ-RCO (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- Modelo original Mistral 5 Nano Preview: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- LoRA Concise (detectivevoke): https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise
- LoRA de abliteracion (OpenUncensored): https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored-LoRA
- Conversion GGUF del LoRA abliterado (biscet): https://huggingface.co/biscet/Mistral-5-Nano-95B-A7B-ABLITERATED-LoRA
