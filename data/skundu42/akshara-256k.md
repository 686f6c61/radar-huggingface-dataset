# skundu42/akshara-256k

## Resumen

Akshara 256K es un tokenizador pan-indico e ingles de 256.000 tokens desarrollado por skundu42, disenado especificamente para modelos de lenguaje de gran escala (14B-100B+ parametros y arquitecturas MoE). No es un modelo generativo, sino un componente de tokenizacion: un BPE a nivel de byte con conciencia de akshara (unidades ortograficas de las escrituras indicas) que cubre las 22 lenguas programadas de la India, ingles, codigo, JSON y code-mixing.

El problema que resuelve es la ineficiencia de los tokenizadores genericos occidentales con las escrituras indicas: tokenizadores como el de Llama 3 o Qwen3 presentan tasas de fertilidad (tokens por palabra) de 7-8 en indico frente a 1,2-1,3 en ingles, lo que dispara el coste computacional y degrada la calidad del modelo. Akshara 256K reduce esa fertilidad a 1,746 en FLORES-200 indico (1,30x respecto a la paridad con ingles) y a 1,705 en el conjunto completo de 24 lenguas indicas evaluadas.

Su relevancia actual radica en que el autor reporta mejoras sobre el tokenizador de sarvamai/sarvam-105b en 26 de 27 categorias evaluadas, con una reduccion del 21,8%-26,4% en tokens indicos y una tasa de fallback a bytes crudos del 0,0207% (frente al 0,4784% de sarvam-105b y el 3,5298% de gemma-3). El repositorio pesa 0,0 GB y no contiene pesos de modelo, solo el tokenizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE a nivel de byte con conciencia de akshara (cuota por escritura, semilla de caracteres completos) |
| Parametros totales | No aplica (tokenizador, no modelo neuronal) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | 22 lenguas programadas de India + ingles: hindi, marathi, nepali, sanscrito, konkani, maithili, dogri, bodo, sindhi (devanagari y arabe), bengali, assames, manipuri (bengali y meitei mayek), gujarati, punjabi, odia, tamil, telugu, kannada, malayalam, urdu, kashmiri, santali (ol chiki) |
| Licencia | Apache-2.0 |
| Formato de pesos | Tokenizador en formato transformers (tokenizer.json) y plugin tiktoken (akshara-indic) |

Vocabulario: 256.000 tokens (2000 x 128, alineado con lm_head de Tensor Core). 256 tokens especiales reservados (BOS/EOS/PAD/UNK, chat, razonamiento, tool-call, FIM, multimodal y slots de expansion).

## Arquitectura y entrenamiento

El tokenizador emplea un algoritmo BPE a nivel de byte con conciencia de akshara, caracterizado por una cuota por escritura y una inicializacion con caracteres completos. El vocabulario de 256.000 tokens esta alineado a multiplos de 128 para ajustarse al lm_head de Tensor Cores. Incluye 256 tokens especiales reservados para BOS/EOS/PAD/UNK, chat, razonamiento, tool-call, FIM (fill-in-the-middle), multimodal y slots de expansion futura.

Los datos de entrenamiento provienen de corpus publicos: ai4bharat/sangraha (CC-BY-4.0), ai4bharat/IndicCorpV2 (CC0-1.0), HuggingFaceFW/fineweb-2 y fineweb-edu (ODC-BY), bigcode/commitpackft (MIT), bigcode/the-stack-smol-xl, allenai/MADLAD-400 (ODC-BY) y wikimedia/wikipedia. El autor reporta un pipeline de limpieza estricto: normalizacion NFC, filtrado de mojibake de KrutiDev/Shree-Lipi, deduplicacion cercana por SimHash y descontaminacion de 8-gramas en dos pasadas (intra e inter-lengua), con 0 solapamientos en 131.396 documentos verificados frente a FLORES-200 y shards de evaluacion reservados.

Una innovacion destacable es el normalizador `None` con semilla de caracteres completos en UTF-8, que garantiza un round-trip bit-exacto del 100,0% tanto en NFC como en entradas con nukta precompuesto de devanagari (U+0958..U+095F), a diferencia de Qwen2.5/Qwen3, que mutan esos codepoints al normalizar NFC. El autor reporta un rendimiento en CPU de 13,9 MB/s con un nucleo y 36,1 MB/s con cuatro nucleos usando tiktoken.

## Capacidades

- Tokenizacion y detokenizacion sin perdida (round-trip bit-exacto del 100,0% en 19/19 pruebas de tortura indicas).
- Cobertura de las 22 lenguas programadas de India en escrituras devanagari, bengali-assames, gujarati, gurmukhi, odia, dravidicas (tamil, telugu, kannada, malayalam), perso-arabe (urdu, kashmiri, sindhi) y escrituras minoritarias (meitei mayek, ol chiki).
- Soporte de ingles, code-mixing romanizado, digitos, JSON/YAML y codigo fuente.
- Compatibilidad con la libreria transformers via AutoTokenizer y con tiktoken mediante el plugin akshara-indic (pip install akshara-indic), con paridad bit-exacta entre ambos.
- Tasa de fallback a bytes crudos del 0,0207%, 23 veces menor que sarvam-105b y 170 veces menor que gemma-3.
- 256 tokens especiales reservados para chat, razonamiento, tool-call, FIM y multimodal, lo que facilita su integracion en modelos con esas capacidades.
- No es un modelo generativo: no produce texto, razonamiento, codigo ni vision por si mismo.

## Casos de uso

- Entrenamiento de LLMs pan-indicos desde cero: el tokenizador reduce la fertilidad indico a 1,746 en FLORES-200, lo que se traduce en un 37,49% menos de pasos de entrenamiento a igualdad de bytes frente a sarvam-105b, segun el autor. Es adecuado para modelos de 14B-100B+ y MoE que necesiten paridad razonable entre ingles e indico.
- Fine-tuning de modelos existentes con vocabulario ampliado: al cubrir las 22 lenguas programadas con una tasa de fallback minima, permite adaptar modelos base a dominios indicos sin degradar el rendimiento en ingles (fertilidad 1,254 en FLORES ingles, dentro de 0,016 tokens/palabra de la paridad).
- Procesamiento de corpus multilingues a gran escala: la tasa de fallback del 0,0207% y el round-trip del 100% lo hacen adecuado para pipelines de tokenizacion de datasets como Sangraha o IndicCorpV2 sin perdida de informacion en caracteres precompuestos.
- Sistemas de recuperacion y busqueda (RAG) en lenguas indicas: un tokenizador con fertilidad baja reduce el numero de tokens por documento, lo que disminuye el coste de indexacion y permite incluir mas contexto en la ventana del modelo.
- Generacion de codigo y JSON en contextos code-mixed: el tokenizador cubre codigo, JSON/YAML y code-mixing romanizado con una fertilidad de 3,423 en Code/JSON y 1,439 en Code-Mix, adecuado para asistentes de programacion que mezclan ingles e indico.
- Integracion en pipelines de inferencia en produccion: el plugin tiktoken ofrece 13,9 MB/s en un nucleo y 36,1 MB/s en cuatro nucleos, lo que permite tokenizar en CPU sin cuello de botella en servicios de alta concurrencia.
- Investigacion en tokenizacion multilingue: el repositorio GitHub incluye ablaciones y benchmarks reproducibles, util para comparar estrategias de BPE frente a unigram y frente a tokenizadores de referencia.

## Benchmarks y rendimiento

Datos reportados por el autor en el conjunto de evaluacion reservado FLORES-200 y una suite de 22 lenguas:

| Tokenizador | Vocab | Fertilidad FLORES indico | Paridad FLORES EN | Fertilidad 24 lenguas reservadas | Fertilidad dravidica | EN (FLORES) | Fallback a bytes % | Round-trip |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| skundu42/akshara-256k | 256.000 | 1,746 | 1,30x | 1,705 | 1,908 | 1,254 | 0,0207% | 100,0% |
| skundu42/akshara-unigram-256k | 256.000 | 1,784 | 1,33x | 1,725 | 1,943 | 1,254 | 0,0363% | 100,0% |
| skundu42/akshara-128k | 128.000 | 1,922 | 1,36x | 1,876 | 2,139 | 1,321 | 0,0331% | 100,0% |
| skundu42/akshara-unigram-128k | 128.000 | 1,930 | 1,37x | 1,877 | 2,139 | 1,311 | 0,0401% | 100,0% |
| sarvamai/sarvam-105b | 262.144 | 2,232 | 1,68x | 2,308 | 2,593 | 1,238 | 0,4784% | 100,0% |
| google/gemma-3 | 262.145 | 2,734 | 2,08x | 3,041 | 2,920 | 1,238 | 3,5298% | 100,0% |
| tiktoken o200k_base | 200.019 | 3,514 | 2,74x | 3,831 | 3,134 | 1,227 | 9,7284% | 100,0% |
| sarvamai/sarvam-1 | 68.096 | 4,086 | 2,89x | 4,350 | 2,616 | 1,435 | 21,5891% | 100,0% |
| mistralai Tekken | 131.072 | 4,648 | 3,44x | 4,750 | 3,981 | 1,271 | 0,0047% | 100,0% |
| Qwen/Qwen3 | 151.669 | 7,788 | 5,60x | 7,661 | 11,243 | 1,261 | 34,5014% | 18/19* |
| meta-llama/Meta-Llama-3 | 128.256 | 8,139 | 5,88x | 7,578 | 13,565 | 1,241 | 33,4961% | 100,0% |

*Qwen2.5/Qwen3 aplican normalizacion NFC en tokenizer.json, lo que muta codepoints precompuestos de devanagari con nukta (U+0958..U+095F) en el round-trip.

Metricas adicionales reportadas: ahorro computacional del 37,49% en pasos de entrenamiento a igualdad de bytes frente a sarvam-105b; throughput en CPU de 13,9 MB/s (1 nucleo) y 36,1 MB/s (4 nucleos) con tiktoken; 19/19 pruebas de tortura indicas superadas con round-trip del 100,00%.

## Requisitos de hardware

- Al ser un tokenizador y no un modelo neuronal, no requiere VRAM ni GPU para su uso.
- La tokenizacion se ejecuta en CPU: 13,9 MB/s con un nucleo y 36,1 MB/s con cuatro nucleos usando tiktoken.
- El tamano del repositorio es de 0,0 GB, por lo que cabe en cualquier equipo, incluidos entornos embebidos y contenedores ligeros.
- Opciones de despliegue: libreria transformers (AutoTokenizer), plugin tiktoken (pip install akshara-indic), o integracion directa en pipelines de entrenamiento e inferencia que acepten tokenizadores compatibles con transformers o tiktoken.
- No se dispone de datos de latencia o throughput en GPU porque el componente no ejecuta inferencia neuronal.

## Comparativa con modelos similares

Comparativa con tokenizadores de referencia de la misma categoria (multilingues de gran vocabulario):

| Tokenizador | Vocab | Fertilidad FLORES indico | Fallback a bytes % | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| skundu42/akshara-256k | 256.000 | 1,746 | 0,0207% | Apache-2.0 | Hugging Face + PyPI (akshara-indic) |
| sarvamai/sarvam-105b | 262.144 | 2,232 | 0,4784% | No disponible | Hugging Face |
| google/gemma-3 | 262.145 | 2,734 | 3,5298% | No disponible | Hugging Face |
| Qwen/Qwen3 | 151.669 | 7,788 | 34,5014% | No disponible | Hugging Face |
| meta-llama/Meta-Llama-3 | 128.256 | 8,139 | 33,4961% | No disponible | Hugging Face |

Akshara 256K presenta la menor fertilidad indico y la menor tasa de fallback de la tabla, con round-trip del 100% y licencia Apache-2.0 permisiva para uso comercial. La comparativa se basa en datos reportados por el autor del tokenizador; no se han verificado de forma independiente.

## Limitaciones y advertencias

- El autor reporta los benchmarks; no se han verificado de forma independiente por terceros.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica adopcion nula y ausencia de validacion comunitaria.
- Es un tokenizador, no un modelo: no genera texto ni resuelve tareas por si mismo; su utilidad depende del modelo que lo integre.
- La licencia Apache-2.0 cubre el codigo y el empaquetado del tokenizador, pero los corpus de entrenamiento tienen licencias diversas (CC-BY-4.0, CC0-1.0, ODC-BY, MIT); el uso comercial de modelos entrenados con el tokenizador debe verificar las condiciones de los datos subyacentes.
- El vocabulario de 256.000 tokens es grande, lo que incrementa el tamano de la matriz de embeddings y del lm_head del modelo que lo use; en modelos pequenos puede no ser eficiente.
- La cobertura se limita a las 22 lenguas programadas de India y al ingles; otras lenguas indias no programadas o lenguas vecinas pueden tener un rendimiento inferior al reportado.
- No se dispone de informacion sobre sesgos, alucinacion o comportamiento en dominios especificos, ya que el componente no genera contenido.
- La fecha de creacion del repositorio (2026-12-19) es posterior a la fecha actual; se recomienda verificar la integridad y procedencia del artefacto antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/skundu42/akshara-256k
- Repositorio GitHub (codigo, ablaciones y benchmarks reproducibles): https://github.com/skundu42/akshara
- Paquete PyPI (plugin tiktoken y utilidades Python): pip install akshara-indic
- Datasets de entrenamiento referenciados: ai4bharat/sangraha, ai4bharat/IndicCorpV2, HuggingFaceFW/fineweb-2, HuggingFaceFW/fineweb-edu, bigcode/the-stack-smol-xl, bigcode/commitpackft, wikimedia/wikipedia, allenai/MADLAD-400
