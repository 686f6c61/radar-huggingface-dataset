# PiotrSty/HIP-BEAT

## Resumen

HIP-BEAT es un tokenizador de vocabulario de 131 072 entradas desarrollado por PiotrSty, publicado bajo licencia Apache 2.0 y distribuido a través de Hugging Face con la librería `transformers`/`tokenizers`. No se trata de un modelo de lenguaje con pesos neuronales, sino de un componente de tokenización lossless (ida y vuelta sin pérdida) orientado a pipelines multilingües con fuerte peso del polaco.

La propuesta técnica combina un vocabulario construido en dos etapas mediante SuperBPE (con una segunda fase que genera tokens multi-palabra) y una selección posterior de vocabulario guiada por la minimización del número de tokens en segmentaciones de camino más corto. La decodificación se realiza con un decodificador shortest-path basado en Unigram/Viterbi, que elige la segmentación con el mínimo número de tokens.

Su relevancia práctica reside en que ofrece un vocabulario de 128K adaptado a un perfil lingüístico concreto (polaco 41 %, inglés 20 %, código 19 %, agentes/tool-calling 9 %, alemán/español/francés 3 % cada uno y matemáticas 2 %) y garantiza round-trip del 100 %, lo que resulta útil para entrenar o adaptar modelos con un tokenizador que reduzca la longitud de secuencia en polaco y en contextos de código y JSON estructurado.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador SuperBPE (dos etapas) con decodificador shortest-path (Unigram/Viterbi) |
| Parametros totales | No aplica (no es un modelo neuronal; es un tokenizador) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo que use el tokenizador) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | pl, en, de, es, fr (con datos de código y matemáticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `tokenizer.json` (formato de la librería `tokenizers`); sin safetensors ni GGUF |

## Arquitectura y entrenamiento

El vocabulario se construye en dos etapas de SuperBPE: la primera genera tokens sub-palabra convencionales y la segunda incorpora tokens multi-palabra, lo que permite representar secuencias frecuentes con una sola entrada. Posteriormente se aplica una selección de vocabulario que elimina los tokens menos utilizados en segmentaciones de camino más corto, optimizando el vocabulario resultante para minimizar el número de tokens por secuencia. El resultado son 131 072 entradas.

La decodificación emplea un enfoque shortest-path (Unigram/Viterbi) que selecciona la segmentación con el menor número de tokens posible, y el autor declara round-trip del 100 % (la decodificación reproduce exactamente el texto original). La composición del corpus de entrenamiento del tokenizador es: polaco 41 % (FineWeb-2 `pol_Latn` más Wikipedia en polaco), inglés 20 % (FineWeb-Edu), código 19 % (code-search-net con licencias permisivas), agentes/tool-calling 9 % (JSON sintético), alemán, español y francés 3 % cada uno (Wikipedia) y matemáticas 2 % (open-web-math). No se documentan fases de RLHF, DPO ni ajuste por preferencias, al no tratarse de un modelo generativo.

## Capacidades

- Tokenización lossless con round-trip garantizado del 100 % sobre el texto de entrada.
- Segmentación shortest-path que minimiza el número de tokens por secuencia.
- Cobertura multilingüe para polaco, inglés, alemán, español y francés, con especial énfasis en polaco.
- Vocabulario orientado a código (19 % del corpus) y a estructuras JSON de agentes y tool-calling (9 %).
- Cobertura de expresiones matemáticas (2 % del corpus, open-web-math).
- Vocabulario de 131 072 entradas, compatible con la API de `tokenizers` y con `transformers`.
- No incluye capacidades de generación, razonamiento, visión ni audio: es exclusivamente un tokenizador.

## Casos de uso

- Entrenamiento de modelos de lenguaje centrados en polaco: el 41 % del corpus de vocabulario está en polaco, lo que reduce la longitud media de las secuencias y, con ello, el coste de entrenamiento e inferencia en ese idioma.
- Preprocesado de pipelines multilingües europeos: la cobertura de pl/en/de/es/fr permite usar un único tokenizador para corpus que mezclan estos cinco idiomas sin recurrir a vocabularios separados.
- Procesamiento de código en herramientas de análisis estático o generación asistida: el 19 % de código en el corpus favorece una segmentación más compacta de identificadores y estructuras habituales.
- Serialización y parseo de JSON para agentes y tool-calling: el 9 % de datos sintéticos de JSON busca reducir el número de tokens en cargas útiles estructuradas típicas de pipelines de agentes.
- Tokenización de documentación técnica y artículos científicos con fórmulas: la inclusión de open-web-math permite representar expresiones matemáticas con mayor eficiencia que un vocabulario puramente generalista.
- Sustitución de tokenizadores en modelos existentes durante el preentrenamiento o el continued pretraining: al ser un componente independiente con formato `tokenizer.json`, puede integrarse en flujos de trabajo basados en `transformers` sin cambios de infraestructura.
- Evaluación comparativa de eficiencia de tokenización: sirve como referencia para medir tokens por secuencia frente a tokenizadores BPE convencionales en los idiomas cubiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente declara round-trip del 100 % y el tamaño de vocabulario (131 072 entradas); no se aportan métricas de compresión (tokens por palabra), comparativas con otros tokenizadores ni latencias.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; un tokenizador no requiere GPU y se ejecuta en CPU.
- GPU recomendadas: no aplica.
- Cabe en cualquier GPU consumer y en CPU: el artefacto principal es un `tokenizer.json` de tamaño reducido (del orden de megabytes, dependiendo del vocabulario).
- Opciones de despliegue: librería `tokenizers` (Rust/Python), `transformers` (`AutoTokenizer`), y cualquier servidor de inferencia que acepte un tokenizador compatible (vLLM, TGI, llama.cpp) siempre que el modelo asociado se entrene o adapte con este vocabulario.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Tokenizador | Tipo | Tamaño de vocabulario | Idiomas destacados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HIP-BEAT (PiotrSty) | SuperBPE + shortest-path | 131 072 | pl, en, de, es, fr, código, math | Apache 2.0 | Hugging Face |
| Tokenizadores BPE de Llama 3 | BPE | 128 256 | Multilingüe generalista | Licencia Llama | Hugging Face |
| Tokenizador de Qwen2.5 | BPE | 151 643 | Multilingüe con fuerte peso de chino e inglés | Apache 2.0 | Hugging Face |
| Tokenizador de Mistral (v3) | BPE | 131 072 | Multilingüe europeo y código | Apache 2.0 | Hugging Face |

La comparación se limita a parámetros estructurales (tipo, tamaño de vocabulario, idiomas y licencia); no hay datos públicos de rendimiento de HIP-BEAT frente a estos tokenizadores en la información disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni razona; solo tokeniza y detokeniza.
- El vocabulario está fuertemente sesgado hacia el polaco (41 %) y el inglés (20 %); el rendimiento en otros idiomas no cubiertos puede ser deficiente.
- La cobertura de alemán, español y francés es limitada (3 % cada uno), basada únicamente en Wikipedia, lo que puede no representar registros coloquiales o dominios especializados.
- El 9 % de datos de agentes/tool-calling es sintético (JSON), por lo que su generalización a cargas reales no está validada en la información disponible.
- No se han publicado métricas de compresión ni comparativas con tokenizadores establecidos; la afirmación de lossless se limita al round-trip declarado por el autor.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la ausencia de benchmarks y de validación externa desaconseja su adopción en producción sin una evaluación propia.
- Al ser un tokenizador, cualquier modelo que lo use debe entrenarse o adaptarse con él; no es intercambiable sin reentrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/PiotrSty/HIP-BEAT
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
