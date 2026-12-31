# XooR/RAI-superBPE-tokenizer

## Resumen

RAI-superBPE-tokenizer es un tokenizador de dos etapas desarrollado por XooR para la iniciativa Romanian AI (RAI) en capablanca.ai. No es un modelo de lenguaje con pesos entrenados, sino el componente de tokenizacion: el repositorio contiene los vocabularios, reglas de merge y runtime en Python para 12 tokenizadores distintos, todos con 96.000 entradas de vocabulario. Su objetivo es reducir el numero de tokens necesarios para procesar texto en rumano, un idioma con peor cobertura en los tokenizadores multilingues dominantes.

La variante por defecto, SuperBPE B, usa una primera etapa de 80.000 entradas aprendidas sobre bytes UTF-8 y una segunda etapa de 16.000 entradas que fusiona piezas vecinas a traves de espacios, de modo que expresiones como "o carte" o "de la" ocupan un solo token. Segun la model card, emplea un 15,48% menos de tokens que el tokenizador RAI BPE original sobre 3.126 documentos rumanos, y un 29,71% menos que Neurograf 80k, un 33,50% menos que OpenAI o200k_base y un 41,27% menos que Llama 3 8B.

Su relevancia actual reside en que la eficiencia del tokenizador afecta directamente al coste de entrenamiento e inferencia y a la longitud efectiva de contexto disponible para el rumano. La licencia Apache 2.0 y la posibilidad de ejecutarlo en CPU sin PyTorch facilitan su adopcion tanto para tokenizar corpus como para entrenar nuevos modelos desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador SuperBPE en dos etapas (BPE sobre bytes UTF-8 + merges cruzando espacios) |
| Parametros totales | No aplica (vocabulario de 96.000 entradas; sin pesos de modelo) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Rumano (ro) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Vocabularios y reglas de merge acompanados de runtime Python; sin safetensors ni GGUF |

## Arquitectura y entrenamiento

El tokenizador aplica SuperBPE en dos fases. La primera aprende 80.000 entradas a partir de bytes UTF-8, cubriendo palabras frecuentes y fragmentos de palabra. La segunda anade 16.000 entradas mediante merges de piezas adyacentes que atraviesan espacios; cada merge de esta segunda etapa conto con soporte en al menos 100 documentos de entrenamiento. Las variantes A y C redistribuyen el presupuesto de vocabulario: A usa 64k + 32k y C usa 88k + 8k, mientras que B (por defecto) usa 80k + 16k.

Los datos de entrenamiento declarados en la model card incluyen HuggingFaceFW/fineweb-2, HPLT/HPLT2.0_cleaned, HuggingFaceFW/fineweb-edu, codeparrot/codeparrot-clean y HuggingFaceTB/finemath. Las tres variantes SuperBPE emplean una mezcla con un 65% de rumano y las mismas reglas de digitos y guiones; el RAI BPE original usaba una mezcla con un 70% de rumano y separacion estandar. La variante B preserva las 1.000 cadenas de tres digitos de "000" a "999" como tokens unicos, mientras que A mantiene intactas 798. El repositorio ocupa 3,0 GB e incluye 12 tokenizadores, con runtime en Python 3.11 o superior y aceleracion opcional con Cython en el paquete de GitHub.

## Capacidades

- Tokenizacion y detokenizacion de texto en rumano e ingles con vocabulario de 96.000 entradas.
- Reduccion del numero de tokens en rumano mediante merges que atraviesan espacios (expresiones de varias palabras en un solo token).
- Conservacion de cadenas de tres digitos como tokens unicos en la variante B (1.000 de 1.000) y de 798 en la variante A.
- Ejecucion en CPU sin PyTorch, con soporte de batching, padding y salida en arrays de NumPy.
- Integracion con la libreria transformers mediante AutoTokenizer y trust_remote_code.
- CLI y aceleracion opcional con Cython a traves del paquete de GitHub.
- No incluye pesos de modelo de lenguaje: solo tokeniza texto o sirve de base para entrenar un modelo nuevo.

## Casos de uso

- Entrenamiento de modelos de lenguaje en rumano: usar el vocabulario de 96.000 entradas como base para un LLM nuevo, reduciendo entre un 15% y un 16% los tokens necesarios frente al RAI BPE y, con ello, el coste de computo por documento procesado.
- Procesamiento de corpus legales y administrativos: la variante B reduce un 14,56% los tokens en legislacion (132 documentos, de 848.375 a 724.832 tokens) gracias a las reglas de digitos y guiones, util en pipelines de indexacion y analisis documental.
- Indexacion y busqueda sobre Wikipedia en rumano: la reduccion del 16,47% en tokens (de 1.305.092 a 1.090.105 en 2.759 documentos) permite almacenar mas contenido dentro de los limites de contexto de un modelo o de un indice vectorial.
- Traduccion automatica rumano-ingles: sobre 2.009 pares de frases FLORES-200, la variante B promedia 23,88 tokens en rumano frente a 22,90 en ingles, lo que facilita presupuestos de secuencia equilibrados entre ambos lados del par.
- Procesamiento de libros y textos literarios: la reduccion del 14,44% en 235 libros (de 499.049 a 426.974 tokens) abarata el preprocesado de corpus editoriales de gran volumen.
- Evaluacion comparativa de tokenizadores: el repositorio incluye 12 variantes y un ranking de 65 configuraciones, util para seleccionar tokenizador segun el dominio y el presupuesto de vocabulario.
- Despliegue en entornos sin GPU: el tokenizador corre en CPU sin PyTorch, adecuado para servicios de preprocesado en contenedores ligeros o entornos con politicas que prohiben codigo remoto (via paquete de GitHub).

## Benchmarks y rendimiento

| Tokenizador | Primera etapa + entradas cruzando palabras | Tokens en rumano (menos es mejor) | Tokens por palabra | Reduccion frente a RAI |
|---|---:|---:|---:|---:|
| SuperBPE A | 64k + 32k | 2.235.267 | 1,396 | 15,73% |
| SuperBPE B (por defecto) | 80k + 16k | 2.241.911 | 1,400 | 15,48% |
| SuperBPE C | 88k + 8k | 2.269.227 | 1,417 | 14,45% |
| RAI BPE publicado | 96k + 0 | 2.652.516 | 1,657 | Referencia |

Evaluacion sobre 3.126 documentos rumanos (1.601.151 palabras separadas por espacios). La variante B usa un 29,71% menos de tokens que Neurograf 80k, un 33,50% menos que OpenAI o200k_base y un 41,27% menos que Llama 3 8B. Las 12 variantes SuperBPE ocuparon los 12 primeros puestos del ranking de 65 configuraciones.

| Fuente en rumano | Documentos | RAI BPE 96k | SuperBPE B | Reduccion |
|---|---:|---:|---:|---:|
| Wikipedia | 2.759 | 1.305.092 | 1.090.105 | 16,47% |
| Libros | 235 | 499.049 | 426.974 | 14,44% |
| Legislacion | 132 | 848.375 | 724.832 | 14,56% |

Aislando el efecto de la segunda etapa con la misma mezcla de datos, reglas de digitos y guiones y presupuesto de 96k, usar 16.000 entradas para merges cruzando palabras redujo el recuento de 2.531.339 a 2.241.911 tokens, un 11,43% menos frente a ese BPE de una sola etapa. En 2.009 pares de frases FLORES-200, la variante B promedia 23,88 tokens en rumano y 22,90 en ingles.

## Requisitos de hardware

- Inferencia en CPU: el tokenizador funciona sin GPU y sin PyTorch, con numpy y jinja2 como dependencias principales.
- Memoria: el repositorio ocupa 3,0 GB en disco por contener las 12 variantes; cargar una sola variante en memoria requiere solo su vocabulario y reglas de merge.
- GPU: no se requiere ninguna GPU; el rendimiento de tokenizacion esta limitado por la CPU y por la implementacion (Python puro o Cython).
- Aceleracion: el paquete de GitHub incluye Cython opcional para mejorar el throughput en procesado masivo de corpus.
- Despliegue: se usa con transformers (transformers>=5.27.1,<6 y tokenizers==0.23.3) o con el paquete de GitHub; no hay despliegue con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no se han publicado mediciones de latencia o throughput en la informacion disponible.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Enfoque | Tokens en rumano (3.126 docs) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| SuperBPE B (RAI) | 96.000 | SuperBPE en dos etapas con merges cruzando espacios | 2.241.911 | Apache 2.0 | Hugging Face y GitHub |
| RAI BPE publicado | 96.000 | BPE de una etapa sobre 70% rumano | 2.652.516 | Apache 2.0 | Referencia en la model card |
| Neurograf 80k | No disponible | No disponible | 29,71% mas que SuperBPE B | No disponible | No disponible |
| OpenAI o200k_base | No disponible | No disponible | 33,50% mas que SuperBPE B | No disponible | No disponible |
| Llama 3 8B tokenizer | No disponible | No disponible | 41,27% mas que SuperBPE B | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni razona; solo tokeniza. Las capacidades de generacion exigen entrenar o descargar pesos aparte.
- Incompatibilidad de IDs: un modelo entrenado con otro tokenizador de 96k interpretara los IDs de forma distinta; no se pueden mezclar sin reentrenar.
- Cobertura multilingue limitada: la model card declara solo rumano e ingles; el comportamiento en otros idiomas no esta documentado.
- Sesgos de datos: el tokenizador se entreno con fineweb-2, HPLT2.0_cleaned, fineweb-edu, codeparrot-clean y finemath, por lo que hereda su distribucion y posibles sesgos.
- Requiere codigo remoto: el uso con transformers necesita trust_remote_code=True y fijar una revision concreta (2f0b9fc94a13d943b96dd1ea63af677462414e28) para revisar el codigo Python antes de habilitarlo.
- Alternativa sin codigo remoto: solo el paquete de GitHub cubre entornos con politicas que prohiben codigo remoto.
- Espacios repetidos: el benchmark conserva el espaciado original y los espacios repetidos en documentos legales afectan de forma desigual a los tokenizadores; existe una comparativa especifica sobre el efecto de colapsarlos.
- Diferencia de configuracion: las variantes SuperBPE usan mezcla con 65% de rumano y reglas de digitos y guiones distintas de las del RAI BPE original (70% de rumano), lo que limita comparaciones directas fuera de la mezcla controlada.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion con atribucion; no se declaran restricciones adicionales en la informacion disponible.
- Repositorio de 3,0 GB: la descarga completa arrastra las 12 variantes, lo que puede ser excesivo para entornos con almacenamiento limitado.

## Enlaces

- Hugging Face: https://huggingface.co/XooR/RAI-superBPE-tokenizer
- GitHub (codigo y benchmarks): https://github.com/GeorgeDeac/RAI-superBPE-tokenizer
- Licencia: https://huggingface.co/XooR/RAI-superBPE-tokenizer/blob/main/LICENSE
- Revision fijada con codigo Python: https://huggingface.co/XooR/RAI-superBPE-tokenizer/tree/2f0b9fc94a13d943b96dd1ea63af677462414e28
- Iniciativa Romanian AI: https://www.romania-ai.com/
- capablanca.ai: https://capablanca.ai/
- Leaderboard de tokenizadores: https://github.com/GeorgeDeac/RAI-superBPE-tokenizer#romanian-leaderboard
- Fuentes de tokenizadores de terceros: https://github.com/GeorgeDeac/RAI-superBPE-tokenizer/blob/main/THIRD_PARTY.md
- Metodologia de evaluacion: https://github.com/GeorgeDeac/RAI-superBPE-tokenizer/blob/main/docs/evaluation.md
- Comparativa de espaciado en documentos rumanos: https://github.com/GeorgeDeac/RAI-superBPE-tokenizer/blob/main/reports/parallel/README.md#repeated-spaces-in-romanian-documents
- Inicio rapido del paquete de GitHub: https://github.com/GeorgeDeac/RAI-superBPE-tokenizer#quick-start
- Paper de referencia (arxiv:2503.13423): https://arxiv.org/abs/2503.13423
