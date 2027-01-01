# PiotrSty/HIP-turkish-superbpe-128k

## Resumen

HIP-turkish-superbpe-128k es un tokenizador byte-level BPE de dos etapas para turco, desarrollado por PiotrSty (firmado como Styla, Piotr) y publicado en Hugging Face bajo licencia Apache-2.0. No es un modelo de lenguaje, sino el componente de tokenizacion que se acopla a un modelo: implementa la receta SuperBPE, que anade una segunda fase de merges "cross-word" sobre un vocabulario BPE base de 98.048 entradas, alcanzando un vocabulario final de 130.816 tokens.

El problema que resuelve es la baja eficiencia de los tokenizadores generalistas (o incluso de BPE especificos de turco) sobre una lengua aglutinante y de palabras largas: en la validacion turca de `allenai/c4` (primeras 4.000 lineas, 112.180 palabras) logra una fertility de 1,3775 y 6,025 bytes por token, frente a 1,4443/5,746 del HIP-turkish-128k v2 y 2,3610/3,515 del tokenizador o200k de GPT-4o. Es relevante ahora porque reduce el numero de tokens necesarios para representar texto turco, lo que se traduce directamente en menor coste de contexto y mayor throughput en modelos entrenados con este tokenizador.

El tokenizador es 100% lossless gracias al byte fallback, y el autor publica ademas los scripts del pipeline de construccion (dos etapas) y los resultados de benchmark en JSON.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE de dos etapas (SuperBPE: BPE base + merges cross-word) |
| Parametros totales | No aplica (tokenizador); 130.816 entradas de vocabulario, 130.597 merges mas alfabeto de bytes |
| Parametros activos | No disponible (no es un MoE) |
| Longitud de contexto | No aplica (tokenizador; sin ventana de contexto propia) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Turco (tr); tokenizador byte-level, por lo que cualquier texto puede codificarse de forma lossless |
| Licencia | Apache-2.0 |
| Formato de pesos | `tokenizer.json` (libreria `tokenizers`), `tokenizer_config.json` |

## Arquitectura y entrenamiento

El pipeline consta de dos etapas. La etapa 1 es un BPE byte-level con `normalizer: null` y `byte_fallback=true`, usando pretokenizacion Split + ByteLevel, identica a la del HIP-turkish-128k, que produce un vocabulario de 98.048 entradas. La etapa 2 aprende 32.768 merges cross-word como un BPE a nivel de caracter sobre el flujo de tokens de la etapa 1, aplicados a fragmentos "superword" acotados a un maximo de 8 tokens y 32 caracteres, mediante entrenamiento con simbolos placeholder. El resultado son 130.816 entradas finales.

Los datos de entrenamiento provienen de `train_mix_200M.txt`: 100 millones de caracteres de Wikipedia turca (snapshot del 1 de noviembre de 2023) y 100 millones de caracteres de web turca de `allenai/c4`. La innovacion tecnica es precisamente el aprendizaje de merges que cruzan fronteras de palabra (la firma de SuperBPE), que es lo que baja la fertility de 1,44 a 1,38 en el mismo conjunto de evaluacion.

## Capacidades

- Tokenizacion y detokenizacion de texto turco con round-trip exacto (lossless) gracias a `byte_fallback=true`.
- Codificacion de cualquier cadena de bytes: emoji, codigo, numeros, formularios NFD, cadenas vacias, tabuladores y saltos de linea, y bytes latin-1 crudos.
- Compresion eficiente de palabras aglutinantes turcas: la palabra de prueba `Çekoslovakyalılaştıramadıklarımızdanmışsınız` se codifica en 7 tokens.
- Integracion con la libreria `tokenizers` (`Tokenizer.from_file`) y con `transformers` (`PreTrainedTokenizerFast`).
- Scripts reproducibles de construccion en dos etapas incluidos en el repositorio (`superbpe.py`, `train_superbpe.py`, `train_superbpe_stage2.py`).
- No es un modelo generativo: no tiene capacidades de texto, razonamiento, codigo, vision ni tool calling por si mismo.

## Casos de uso

- Entrenamiento de modelos de lenguaje en turco: usar este tokenizador como base para un modelo from-scratch reduce la longitud media de las secuencias y, con ello, el coste computacional por documento y el numero de tokens necesarios para cubrir un corpus.
- Reduccion de costes de API en produccion: para modelos que cobren por token, un texto turco codificado con una fertility de 1,3775 frente a 1,4443 (HIP-turkish-128k v2) o 2,3610 (o200k) implica menos tokens facturados por el mismo contenido, sin perdida de informacion.
- Ajuste fino (fine-tuning) de modelos multilingues existentes: sustituir el tokenizador por uno mas eficiente en turco permite aumentar la ventana efectiva de contexto sobre el mismo presupuesto de tokens; requiere reentrenar embeddings y head de salida.
- Pipelines de preprocesado de corpus turcos: tokenizacion de grandes volumenes de texto (Wikipedia, Common Crawl, foros) con garantia de round-trip exacto, necesario cuando se almacenan ids y se reconstruye el texto original para auditoria o deduplicacion.
- Analisis de longitud y presupuesto de contexto: medir fertility y bytes/token sobre un corpus propio para dimensionar ventanas de contexto y estimar costes antes de elegir un modelo base.
- Investigacion en tokenizacion: el repositorio aporta scripts de SuperBPE en dos etapas y un JSON de benchmarks medidos, utiles como linea base reproducible para comparar variantes de vocabulario o de merges cross-word.
- Sistemas de recuperacion y busqueda sobre turco: un vocabulario mas granular reduce el truncado de documentos en indices con limite de tokens por fragmento.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card y en `benchmark_results_superbpe_128k.json`. La evaluacion usa `allenai/c4`, division `tr`, primeras 4.000 lineas (112.180 palabras). "Fertility" es tokens por palabra (menor es mejor); "bytes/token" es bytes por token (mayor es mejor); "famous word" es el numero de tokens de la palabra de prueba indicada.

| Tokenizador | Vocabulario | Fertility (menor mejor) | Bytes/token (mayor mejor) | Famous word (menor mejor) |
|---|---:|---:|---:|---:|
| HIP-turkish-superbpe-128k | 130.816 | 1,3775 | 6,025 | 7 |
| HIP-turkish-128k (v2) | 128.068 | 1,4443 | 5,746 | 6 |
| HIP-turkish-128k (v1) | 128.000 | 1,4445 | 5,745 | 8 |
| BERTurk 128k | 128.000 | 1,5058 | 5,511 | 8 |
| NC-128k | 128.000 | 1,5226 | 5,450 | 9 |
| HIP-turkish-superbpe-64k | 63.488 | 1,5494 | 5,356 | 8 |
| Bilge-9B 144k | 144.000 | 1,6347 | 5,077 | 10 |
| TURNA 32k | 32.000 | 1,7268 | 4,806 | 10 |
| o200k (GPT-4o) | 200.019 | 2,3610 | 3,515 | 18 |

Penalizacion NFD (eficiencia sobre entrada ya normalizada en NFD): +52,5%, frente a +49,2% de HIP-turkish-128k y +71,2% de Bilge; la codificacion sigue siendo lossless. Se verifico el round-trip en 200 de 200 documentos aleatorios de validacion y en casos limite (emoji, codigo, numeros, NFD, vacio, tabuladores y saltos de linea, bytes latin-1 crudos).

## Requisitos de hardware

- Un tokenizador no requiere GPU: la codificacion se ejecuta en CPU con la libreria `tokenizers` (implementacion en Rust) o mediante `PreTrainedTokenizerFast`.
- No hay VRAM minima asociada al tokenizador; la memoria necesaria es la del propio fichero `tokenizer.json` (vocabulario de 130.816 entradas) y el buffer del texto procesado.
- No se han publicado medidas de latencia ni de throughput en la informacion disponible.
- No hay opciones de despliegue tipo vLLM, llama.cpp, Ollama o TGI propias: se integra en el flujo de entrenamiento o inferencia del modelo al que se acople.
- Aplicaciones practicas en hardware domestico: tokenizacion y preprocesado de corpus turcos en cualquier CPU; el coste dominante es el del modelo que consume los ids.

## Comparativa con modelos similares

Comparativa de tokenizadores para turco sobre el mismo conjunto de evaluacion (`allenai/c4` tr, 4.000 lineas, 112.180 palabras):

| Tokenizador | Autor / origen | Vocabulario | Fertility | Bytes/token | Licencia |
|---|---|---:|---:|---:|---|
| HIP-turkish-superbpe-128k | PiotrSty | 130.816 | 1,3775 | 6,025 | Apache-2.0 |
| HIP-turkish-128k (v2) | PiotrSty | 128.068 | 1,4443 | 5,746 | No disponible en la informacion |
| BERTurk 128k | BERTurk | 128.000 | 1,5058 | 5,511 | No disponible en la informacion |
| NC-128k | No disponible | 128.000 | 1,5226 | 5,450 | No disponible en la informacion |
| HIP-turkish-superbpe-64k | PiotrSty | 63.488 | 1,5494 | 5,356 | No disponible en la informacion |
| TURNA 32k | No disponible | 32.000 | 1,7268 | 4,806 | No disponible en la informacion |
| o200k (GPT-4o) | OpenAI | 200.019 | 2,3610 | 3,515 | Propietaria |

Frente a HIP-turkish-128k v2, el modelo reduce la fertility en 0,0668 puntos (4,6%) a cambio de 2.748 entradas adicionales de vocabulario y de una penalizacion NFD ligeramente mayor (+52,5% frente a +49,2%). Frente a o200k, usa aproximadamente un 35% menos de vocabulario y consume un 42% menos de tokens por palabra.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni tiene capacidades de razonamiento, codigo, vision, tool calling o agentes. La ficha describe un tokenizador.
- La penalizacion NFD es del +52,5% en eficiencia: si el corpus de entrada ya esta en forma descompuesta, el ahorro de tokens se reduce de forma apreciable (sigue siendo lossless). Conviene normalizar a NFC antes de tokenizar.
- El vocabulario de 130.816 entradas es grande para un tokenizador especifico de una sola lengua: aumenta el numero de parametros de la capa de embeddings del modelo que lo use en comparacion con un vocabulario de 32k.
- La evaluacion se limita a un unico conjunto (primeras 4.000 lineas de `allenai/c4` turco, 112.180 palabras) y a una unica palabra de prueba para la metrica "famous word"; no hay evaluacion en dominios como codigo, derecho o medicina.
- El entrenamiento se hizo con 200 millones de caracteres (Wikipedia turca de noviembre de 2023 y web de C4); el sesgo de dominio y de fecha de ese corpus puede trasladarse al comportamiento del tokenizador sobre vocabulario nuevo o jerga reciente.
- Uso comercial permitido bajo Apache-2.0, con la obligacion de conservar el fichero `NOTICE` y la atribucion al redistribuir. Los datos de entrenamiento mantienen sus propias licencias abiertas, atribuidas en `NOTICE`.
- El tokenizador contiene estadisticas aprendidas (pesos de merges), no texto fuente reproducido.
- No hay datos publicados de comportamiento con scripts distintos del turco; el byte fallback garantiza lossless pero con eficiencia degradada.

## Enlaces

- Hugging Face: https://huggingface.co/PiotrSty/HIP-turkish-superbpe-128k
- DOI: https://doi.org/10.57967/hf/12880
- Fabryka AI (agradecimiento y benchmarks abiertos de tokenizadores): https://fabryka.ai/
- Conjunto de evaluacion: https://huggingface.co/datasets/allenai/c4
- No se han encontrado en la informacion disponible enlaces a paper, blog o demo adicionales.
