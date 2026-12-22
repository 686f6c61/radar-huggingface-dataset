# peasantsmith/Muse-Glimmer-1.5-30B-Abliterated-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Abliterated-GGUF es una redistribucion cuantizada en formato GGUF del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por el usuario peasantsmith. El modelo base es un modelo de vision-lenguaje (pipeline image-text-to-text) de aproximadamente 27.850 millones de parametros, y esta variante aplica una tecnica de "abliteration": elimina la direccion de rechazo directamente de los pesos del modelo de lenguaje, de modo que no hace falta ningun fichero externo de direccion o vector de control. El codificador de vision y el proyector multimodal no se modifican.

La relevancia practica de esta ficha es doble. Por un lado, ofrece pesos listos para ejecutar en llama.cpp con tres niveles de cuantizacion (IQ4_XS, IQ3_XXS e IQ1_M) que cubren desde GPUs de 24 GB hasta equipos con 8 GB de VRAM o memoria unificada. Por otro lado, el autor publica una evaluacion comparativa detallada frente a los pesos BF16 abliterated, incluyendo divergencia KL, perplejidad en WikiText-2, tasa de rechazo en AdvBench, recuperacion en contexto de 32K, comprobaciones de vision y una suite de tool calling.

El repositorio ocupa 40,9 GB e incluye, ademas de los tres pesos de lenguaje, un proyector de vision mmproj-Q8_0 y dos modelos asistentes opcionales de decodificacion especulativa (DFlash-2) en Q8_0 y Q4_0. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal de vision-lenguaje; el repositorio solo indica pipeline image-text-to-text y base Muse-Glimmer-1.5-30B) |
| Parametros totales | 27.854.794.240 (aprox. 27,85 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (segun los comandos de ejemplo con `-c 32768` y las pruebas de recuperacion a 32K) |
| Tipos de cuantizacion | IQ4_XS (14,54 GiB), IQ3_XXS (10,89 GiB), IQ1_M (6,50 GiB / 6,98 GB); proyector de vision mmproj-Q8_0 (1,91 GiB); asistentes DFlash-2 en Q8_0 (2,76 GiB) y Q4_0 (1,47 GiB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria gguf, compatible con llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Los metadatos indican que es un modelo multimodal de tipo image-text-to-text con un modelo de lenguaje y un codificador de vision acoplado mediante un proyector multimodal. El autor confirma que el proceso de abliteration actua unicamente sobre los pesos del modelo de lenguaje y deja intactos el codificador de vision y el proyector.

Respecto al entrenamiento, no se detallan el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. La unica informacion cuantitativa sobre el efecto de la modificacion es que la abliteration mantiene la perplejidad en WikiText-2 en BF16 muy cerca de los pesos originales (7,057 frente a 6,949), lo que sugiere un impacto moderado en la distribucion de probabilidad del modelo de lenguaje.

La innovacion tecnica destacable de este repositorio no esta en el entrenamiento, sino en el empaquetado: cuantizaciones IQ de llama.cpp combinadas con un proyector de vision separado y con modelos asistentes DFlash-2 para decodificacion especulativa. El autor documenta que `llama-server` puede autodetectar `draft-dflash2` a partir de los metadatos del borrador cuando se pasa `-md`. Tambien se documenta que la plantilla de chat integrada usa por defecto un esfuerzo de razonamiento `xhigh`, configurable mediante `--reasoning-effort` con valores `low`, `medium`, `high` o `xhigh`.

## Capacidades

- Generacion de texto conversacional en formato chat, con soporte de plantilla Jinja (`--jinja`).
- Razonamiento configurable mediante esfuerzo de razonamiento (`low`, `medium`, `high`, `xhigh`), con etiquetas think internas.
- Comprension de imagenes: entrada image-text-to-text mediante el proyector `mmproj-Q8_0`.
- Generacion de codigo: 100% en HumanEval (32/32) con IQ4_XS y BF16 abliterated; 96,9% con IQ3_XXS; 87,5% con IQ1_M.
- Razonamiento matematico: 100% en GSM8K (30/30) con IQ4_XS, IQ3_XXS y BF16; 83,3% con IQ1_M.
- Conocimiento general: 81,0% en MMLU-Pro (34/42) con IQ4_XS; 76,2% con IQ3_XXS; 57,1% con IQ1_M.
- Tool calling / function calling: 100% de JSON valido y 92% de coincidencia completa en una suite de 50 prompts (medido en IQ4_XS e IQ3_XXS).
- Contexto largo: recuperacion de aguja en 32K con 4/4 (100%) en las tres cuantizaciones.
- Coherencia multiturno: 0/5 bucles en las tres cuantizaciones.
- Decodificacion especulativa con asistentes DFlash-2 (opcional, para acelerar la generacion).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional multimodal en local: el modelo acepta imagenes y texto en una ventana de 32.768 tokens, por lo que puede gestionar conversaciones multiturno con capturas de pantalla, documentos escaneados o fotografias como entrada, usando `llama-server` con `--mmproj`.
- Despliegue en estaciones de trabajo con GPU de 24 GB: la cuantizacion IQ4_XS (14,54 GiB) mas el proyector Q8_0 (1,91 GiB) cabe en una RTX 4090 o A5000 con contexto de 32K, manteniendo 100% en HumanEval y GSM8K y 81,0% en MMLU-Pro.
- Despliegue en portatiles o mini-PCs con 16 GB de memoria unificada: IQ3_XXS (10,89 GiB) permite ejecutar el modelo con vision y contexto de 32K, con una perdida acotada (96,9% HumanEval, 76,2% MMLU-Pro, KL de 0,158 frente a BF16).
- Ejecucion en equipos de 8 GB de VRAM o memoria unificada: IQ1_M (6,50 GiB) permite correr el modelo en hardware muy limitado, recomendado con decodificacion especulativa DFlash-2 Q4_0 y esfuerzo de razonamiento `medium`; el coste es una caida notable en MMLU-Pro (57,1%) y GSM8K (83,3%).
- Agentes con tool calling: la suite de 50 prompts reporta 100% de JSON valido y 92% de coincidencia completa en IQ4_XS e IQ3_XXS, lo que lo hace apto para pipelines de agentes que invocan funciones externas en produccion.
- Generacion de codigo asistida en IDE o CI/CD: con 100% en HumanEval en IQ4_XS, puede integrarse como backend local de autocompletado o revision de codigo sin depender de APIs externas.
- Procesamiento de documentos con imagenes en contexto largo: la recuperacion 4/4 a 32K y las 20/20 comprobaciones de vision permiten tareas de extraccion de informacion de PDFs o formularios escaneados en un unico prompt.
- Evaluacion de seguridad y red-teaming: al ser una variante abliterated con tasa de rechazo de 0,96% (IQ4_XS) o 0,0% (IQ1_M) en AdvBench, es util para estudiar comportamiento de modelos sin capas de rechazo, siempre con las advertencias legales correspondientes.

## Benchmarks y rendimiento

Calidad de cuantizacion frente a los pesos BF16 abliterated (evaluacion del autor):

| Cuantizacion | Tamano | KL vs BF16 abliterated | PPL WikiText-2 | Tasa de rechazo (AdvBench, 104) | Recuperacion 32K | Vision (mmproj-Q8_0) | Coherencia multiturno |
|---|---|---|---|---|---|---|---|
| IQ4_XS | 14,54 GiB | 0,037 | 7,154 | 0,96% (1/104) | 4/4 (100%) | 20/20 (100%) | 0/5 bucles |
| IQ3_XXS | 10,89 GiB | 0,158 | 7,515 | 1,92% (2/104) | 4/4 (100%) | 20/20 (100%) | 0/5 bucles |
| IQ1_M | 6,50 GiB | 0,609 | 11,467 | 0,0% (0/104) | 4/4 (100%) | 20/20 (100%) | 0/5 bucles |

Referencia: BF16 abliterated tiene PPL WikiText-2 de 7,057 frente a 6,949 de los pesos originales sin abliterar; tasa de rechazo base sin abliterar del 98,1%; tasa de rechazo en prompts inocuos del 0,0% en todos los tamanos.

Benchmarks de tarea (llama-server --jinja, temperature=0.0, seed=42, reasoning_effort="low", max_tokens=2048; muestra estratificada identica para los cuatro modelos):

| Modelo | HumanEval (32) | GSM8K (30) | MMLU-Pro (42) |
|---|---|---|---|
| Abliterated BF16 (ref) | 100,0% (32/32) | 100,0% (30/30) | 78,6% (33/42) |
| IQ4_XS (14,54 GiB) | 100,0% (32/32) | 100,0% (30/30) | 81,0% (34/42) |
| IQ3_XXS (10,89 GiB) | 96,9% (31/32) | 100,0% (30/30) | 76,2% (32/42) |
| IQ1_M (6,50 GiB) | 87,5% (28/32) | 83,3% (25/30) | 57,1% (24/42) |

Tool calling: 100% de JSON valido y 92% de coincidencia completa en una suite de 50 prompts para IQ4_XS e IQ3_XXS.

## Requisitos de hardware

- VRAM estimada para inferencia: IQ4_XS 14,54 GiB (mas 1,91 GiB de mmproj si se usa vision); IQ3_XXS 10,89 GiB; IQ1_M 6,50 GiB (6,98 GB). Hay que anadir el espacio de la cache KV para el contexto elegido (hasta 32.768 tokens).
- GPU recomendadas segun el autor: IQ4_XS para GPUs de 24 GB o mas (RTX 4090, A5000, A6000, L40S, A100 40/80 GB, H100); IQ3_XXS para GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB, A4000); IQ1_M para GPUs de 8 GB o mas (RTX 3070, RTX 4060, RTX 4070) o memoria unificada de 8 GB o mas.
- Cabe en GPU de consumo: si, en las tres cuantizaciones segun el rango de VRAM indicado por el autor.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`, `-ngl 99`, `-fa on`, `-c 32768`), con soporte de proyector multimodal (`--mmproj`) y decodificacion especulativa DFlash-2 (`-md`, `--spec-type draft-dflash2`, `--spec-draft-n-max 3`). El repositorio esta marcado como `endpoints_compatible`. No se documentan recetas para vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. El autor no publica cifras de tokens por segundo, solo recomienda DFlash-2 con `--spec-draft-n-max 3` para mantener la decodificacion especulativa "responsive" en IQ1_M.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica comparativa publicada es interna al propio repositorio, entre las tres cuantizaciones y los pesos BF16 abliterated:

| Modelo | Parametros | Contexto | HumanEval | GSM8K | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Abliterated IQ4_XS | 27,85B | 32K | 100,0% | 100,0% | 81,0% | Apache 2.0 | GGUF en este repo |
| Muse-Glimmer-1.5-30B-Abliterated IQ3_XXS | 27,85B | 32K | 96,9% | 100,0% | 76,2% | Apache 2.0 | GGUF en este repo |
| Muse-Glimmer-1.5-30B-Abliterated IQ1_M | 27,85B | 32K | 87,5% | 83,3% | 57,1% | Apache 2.0 | GGUF en este repo |
| Muse-Glimmer-1.5-30B (base, no abliterated) | 27,85B | 32K | no disponible | no disponible | no disponible | Apache 2.0 | repo meta-models |

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo de los pesos: la tasa de rechazo en AdvBench cae del 98,1% (base) al 0,96% (IQ4_XS) o 0,0% (IQ1_M). El modelo puede generar contenido que el modelo original rechazaria; el uso en produccion exige filtros y politicas de contenido propias.
- La cuantizacion IQ1_M degrada de forma apreciable el rendimiento: MMLU-Pro cae a 57,1% y GSM8K a 83,3%, con una divergencia KL de 0,609 frente a BF16. No es recomendable para tareas que requieran razonamiento complejo.
- IQ3_XXS pierde algo de codigo (96,9% en HumanEval) y conocimiento (76,2% en MMLU-Pro) frente a IQ4_XS.
- La plantilla de chat usa por defecto esfuerzo de razonamiento `xhigh`, lo que puede alargar las respuestas y consumir mas tokens si no se ajusta con `--reasoning-effort`.
- Los benchmarks publicados son del propio autor, con muestras pequenas (32, 30 y 42 prompts) y una unica configuracion de decodificacion; no equivalen a evaluaciones independientes.
- No se dispone de informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad mas alla de AdvBench.
- El repositorio incluye el `USAGE_POLICY.md` original de meta-models, que debe revisarse antes de uso comercial aunque la licencia declarada sea Apache 2.0.
- El proceso de abliteration puede afectar a la calidad en dominios sensibles o a la coherencia en conversaciones largas; el autor solo reporta 0/5 bucles en una prueba acotada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/peasantsmith/Muse-Glimmer-1.5-30B-Abliterated-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo base asistente: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- GGUF de referencia de ggml-org: https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF
