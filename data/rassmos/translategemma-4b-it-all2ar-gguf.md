# rassmos/translategemma-4b-it-all2ar-GGUF

## Resumen

TranslateGemma-4B-IT all2ar es una cuantizacion GGUF personalizada del modelo `google/translategemma-4b-it`, publicada por el usuario rassmos en Hugging Face. Se trata de una variante especializada en traduccion desde veintiun idiomas hacia arabe (y de arabe a ingles), generada con una importance matrix (imatrix) construida especificamente a partir de corpus paralelos alineados hacia arabe, en lugar de usar calibracion generica dominada por ingles.

El modelo base es un transformer de 3.880 millones de parametros (aproximadamente 4B) desarrollado por Google, con licencia Gemma, disenado para tareas de traduccion multilingue. Esta version concreta se distribuye en formato GGUF con cuantizacion IQ4_XS, pensada para inferencia eficiente con llama.cpp en GPUs de consumo, y ocupa entre 2,09 y 2,17 GB segun la variante de precision del tensor de embeddings.

La relevancia de esta publicacion radica en su enfoque de cuantizacion orientada a una direccion de traduccion concreta: el autor sostiene que las cuantizaciones genericas mantienen el enorme tensor `token_embd`/`lm_head` (vocabulario de 262.000 tokens) en Q6_K, lo que supone cerca del 22% del modelo en una sola operacion matvec. Esta version reduce ese coste y ajusta la calibracion al par linguistico de destino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Google TranslateGemma-4B-IT; detalles internos no disponibles) |
| Parametros totales | 3.880.263.168 (3,88B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (los flags de ejemplo usan `-c 4096`) |
| Tipos de cuantizacion | IQ4_XS con `token_embd`/`output` en Q5_K (recomendada) o Q4_K; pesos originales F16 de 7,77 GB |
| Idiomas soportados | ar, en, fr, es, de, it, pt, ru, tr, ja, ko, zh, fa, he, hi, el, nl, pl, uk, th, id |
| Licencia | Gemma (terminos de licencia de Google) |
| Formato de pesos | GGUF (llama.cpp), F16 de origen |

## Arquitectura y entrenamiento

El modelo base es un transformer de aproximadamente 4B parametros de Google, perteneciente a la familia TranslateGemma y orientado a traduccion. La model card no detalla la composicion del dataset de entrenamiento original, el numero de tokens ni si hubo fases de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada. La arquitectura interna presenta capas GeGLU fusionadas y una dimension de proyeccion K=2560, segun se deduce de las notas del cuantizador sobre la optimizacion `mmvq` `small_k`.

La aportacion tecnica de esta publicacion es el proceso de cuantizacion. El autor calculo una importance matrix dedicada "all-languages to Arabic" de 200 chunks de 512 tokens, derivada de 1.938 pares paralelos traducidos por humanos (1,39 MB), formateados con la sintaxis exacta de turnos de TranslateGemma. Las fuentes son `google/wmt24pp` (pares alineados multi-direccion desde veinte idiomas hacia `ar_SA` y `ar_EG`, mas `ar` a `en`), `Helsinki-NLP/opus-100` (pares ar-en, ar-fr, ar-de, ar-ru, ar-zh, ar-nl) y pares adicionales de jerga tecnica, redes sociales y desarrollo hacia arabe. La cuantizacion se realizo directamente desde los pesos F16 sin perdidas (7,77 GB) usando `llama.cpp b12843`, con precision controlada del tensor de embeddings (Q5_K frente a Q4_K).

## Capacidades

- Traduccion multilingue hacia arabe desde veinte idiomas de origen (entre ellos ingles, frances, espanol, aleman, italiano, portugues, ruso, turco, japones, coreano, chino, persa, hebreo, hindi, griego, neerlandes, polaco, ucraniano, tailandes e indonesio).
- Traduccion de arabe a ingles (par `ar` a `en` incluido en el entrenamiento de la imatrix).
- Traduccion de jerga tecnica, de redes sociales y de desarrollo hacia arabe, segun los pares incluidos en la calibracion.
- Manejo de alfabetos latino, CJK, cirilico, japones y arabe, con preservacion de terminos tecnicos segun el autor.
- Formato conversacional (sufijo `-it`, instruction-tuned) con soporte de plantilla de turnos propia de TranslateGemma.
- Inferencia compatible con llama.cpp y con endpoints compatibles (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Traduccion de documentacion tecnica al arabe: el modelo puede procesar parrafos de manuales y guias en ingles, frances o aleman y generar versiones en arabe estandar, apoyandose en la calibracion especifica con jerga de desarrollo incluida en la imatrix.
- Localizacion de interfaces y cadenas de producto: con un modelo de 2,17 GB y 71,5 tok/s en una T4, es viable desplegar un servidor `llama-server` que atienda multiples peticiones cortas de localizacion en un pipeline de CI/CD.
- Atencion al cliente en arabe: traduccion en tiempo real de mensajes entrantes en veinte idiomas hacia arabe para agentes o sistemas de ticketing, con un throughput suficiente para conversaciones concurrentes (el ejemplo de despliegue usa `-np 4`).
- Moderacion y analisis de contenido multilingue: traduccion previa al arabe de publicaciones en redes sociales (incluida jerga) para su revision por equipos que trabajan en ese idioma.
- Traduccion de articulos periodisticos y contenido editorial: el uso de pares de `wmt24pp` como calibracion favorece el registro de noticias y textos formales entre los idiomas cubiertos.
- Investigacion en traduccion automatica: la imatrix publicada (`translategemma-4b-all2ar.imatrix.gguf`, 6,9 MB) es reutilizable para generar cuantizaciones propias orientadas a arabe con otras precisiones.
- Despliegue en hardware limitado: al caber en GPUs de consumo con unos 2,2 GB de pesos, permite traduccion local sin conexion en estaciones de trabajo con RTX 4060 u equivalentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BLEU, COMET) en la informacion disponible. El autor unicamente reporta datos de velocidad y una comparacion cualitativa de calidad:

| Metrica | IQ4_XS embdQ5K | F16 | Notas |
|---|---|---|---|
| Velocidad en T4 | 71,5 tok/s | 30,4 tok/s | Inferencia con llama.cpp |
| Tamano de pesos | 2,174 GB | 7,77 GB | Reduccion aproximada del 72% |
| Calidad cualitativa | Equiparable a F16 en latin, CJK, cirilico, japones y terminos tecnicos arabes | Referencia | Segun `quality_report.json` del autor (no verificado de forma independiente) |

La variante `embdQ4K` (2,090 GB) es aproximadamente un 2% mas rapida que `embdQ5K`, a costa de menor precision en embeddings.

## Requisitos de hardware

- VRAM estimada: en torno a 2,2-3 GB para la variante `embdQ5K` con contexto moderado; la variante `embdQ4K` reduce ligeramente el footprint. El contexto largo incrementa el consumo por la cache KV.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para la variante cuantizada; el autor valida explicitamente RTX 4060 y NVIDIA T4. Para despliegues de mayor concurrencia, A100 o H100 no son necesarias dado el tamano, pero permiten servir muchas peticiones en paralelo.
- Cabe en GPU de consumo: si, en RTX 4060, RTX 3060 y superiores; tambien es viable en CPU con llama.cpp, aunque con menor throughput.
- Opciones de despliegue: llama.cpp (`llama-server` con flags `-ngl 99 -fa on --swa-full`), y cualquier runtime compatible con GGUF. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: 71,5 tok/s en T4 con IQ4_XS `embdQ5K`, frente a 30,4 tok/s en F16, segun el autor. El ejemplo de servidor usa `-np 4` (cuatro slots) y contexto de 4096.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| rassmos/translategemma-4b-it-all2ar-GGUF | 3,88B | No disponible | GGUF IQ4_XS (2,09-2,17 GB) | Gemma | Traduccion a arabe con imatrix dedicada |
| google/translategemma-4b-it (base) | 3,88B | No disponible | Safetensors / F16 | Gemma | Traduccion multilingue general |
| Cuantizaciones GGUF genericas del base (p. ej. i1-Q4_K_M) | 3,88B | No disponible | GGUF Q4_K_M (2,48 GB) | Gemma | Traduccion general con calibracion dominada por ingles |

La diferencia principal frente a las cuantizaciones genericas es la calibracion especifica hacia arabe y la reduccion de precision del tensor de embeddings, que en las versiones genericas se mantiene en Q6_K y supone cerca del 22% del modelo. No se dispone de comparaciones con otros modelos de traduccion (NLLB, M2M-100, SeamlessM4T) en la informacion proporcionada.

## Limitaciones y advertencias

- La calidad reportada es una comparacion cualitativa del propio autor; no hay evaluacion independiente con metricas estandar de traduccion (BLEU, COMET, chrF).
- El modelo esta optimizado para la direccion hacia arabe; el rendimiento en otras direcciones puede degradarse respecto al modelo base, ya que la imatrix se calculo solo para `all2ar` y `ar2en`.
- Riesgo de alucinacion y de omision de contenido en textos largos o con terminologia muy especializada no cubierta por los corpus de calibracion.
- La cuantizacion IQ4_XS introduce perdida respecto a F16; el autor afirma paridad en varios alfabetos, pero no se ha verificado de forma exhaustiva.
- La licencia Gemma impone terminos de uso de Google, incluida la politica de uso aceptable; es necesario revisarlos antes de un uso comercial.
- El modelo base no documenta en esta ficha su longitud de contexto maxima ni sus sesgos; conviene consultar la model card de `google/translategemma-4b-it`.
- El repositorio tiene muy pocas descargas (1.000) y cero likes en el momento de la consulta, por lo que la validacion comunitaria es escasa.
- El ejemplo de despliegue usa flags especificos de llama.cpp (`--swa-full`, `-cram`) que requieren una version reciente del runtime (b12843 o superior).

## Enlaces

- Hugging Face: https://huggingface.co/rassmos/translategemma-4b-it-all2ar-GGUF
- Modelo base: https://huggingface.co/google/translategemma-4b-it
- Dataset de calibracion WMT24++: https://huggingface.co/datasets/google/wmt24pp
- Dataset de calibracion OPUS-100: https://huggingface.co/datasets/Helsinki-NLP/opus-100
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
