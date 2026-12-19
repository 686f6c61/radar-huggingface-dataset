# PiotrSty/slayer-tokenizer-superbpe-128k

## Resumen

Slayer Tokenizer — SuperBPE 128K v2 es un tokenizador de nivel de byte (byte-level) de dos etapas basado en SuperBPE, desarrollado por el usuario PiotrSty y publicado en Hugging Face bajo licencia Apache 2.0. No es un modelo de lenguaje, sino el componente de tokenización que se usaría junto a un transformer: su propósito es segmentar texto en tokens de forma reversible (lossless) para entrenar o servir modelos centrados en polaco, inglés, código y matemáticas.

El vocabulario tiene 131 017 entradas: 98 048 tokens de Stage-1 BPE más 32 768 tokens multi-palabra de Stage-2, además de los tokens de byte. La receta de entrenamiento está fuertemente sesgada hacia polaco (41 %), seguido de inglés (20 %), código (19 %), tool-call sintético (9 %), alemán, español y francés (3 % cada uno) y matemáticas (2 %).

Su relevancia radica en la combinación de dos etapas BPE con una ventana de 128K y una política de no normalización, lo que garantiza un round-trip exacto del texto. Las métricas de fertility reportadas (PL 5.84, EN 6.10, código 4.79) son competitivas para un tokenizador orientado a polaco y código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level SuperBPE de dos etapas (Stage-1 BPE + Stage-2 multi-word) |
| Parametros totales | No aplica (no es un modelo neuronal; 131 017 entradas de vocabulario) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (el tokenizador no tiene ventana de contexto propia; se asocia al modelo que lo use) |
| Tipos de cuantizacion | No aplica (tokenizador) |
| Idiomas soportados | pl, en, de, es, fr (con sesgo fuerte hacia pl y en) |
| Licencia | Apache 2.0 |
| Formato de pesos | tokenizer.json (librería `tokenizers` / `transformers`) |

## Arquitectura y entrenamiento

El tokenizador emplea un esquema byte-level SuperBPE en dos etapas. La primera etapa es un BPE estándar con 98 048 entradas; la segunda añade 32 768 tokens multi-palabra que permiten fusionar secuencias de tokens Stage-1 en unidades mayores, reduciendo la fertility en texto natural. El vocabulario total es de 131 017 entradas, incluyendo los tokens de byte necesarios para la reversibilidad completa. No se aplica normalización al texto de entrada, de modo que `decode(encode(text))` devuelve exactamente el texto original (round-trip 100 %).

La receta de entrenamiento (v2) combina: polaco al 41 % (FineWeb-2 `pol_Latn` y Wikipedia en polaco), inglés al 20 % (FineWeb-Edu), código al 19 % (code-search-net con licencias permisivas), tool-call/agente al 9 % (JSON sintético), alemán, español y francés al 3 % cada uno (Wikipedia) y matemáticas al 2 % (open-web-math). Las métricas de fertility en held-out, ponderadas como en el leaderboard, son: PL 5.84, EN 6.10, código 4.79, DE 4.54, ES 4.84 y FR 4.80.

## Capacidades

- Tokenización byte-level reversible (lossless) con round-trip exacto del texto.
- Segmentación multi-palabra mediante la etapa Stage-2 de SuperBPE, orientada a reducir el número de tokens por palabra en texto natural.
- Cobertura multilingüe con foco en polaco e inglés y soporte secundario de alemán, español y francés.
- Tokenización específica para código fuente (19 % de la receta) y expresiones matemáticas (2 %).
- Soporte para texto de tool-call / agente en formato JSON sintético (9 % de la receta).
- Sin normalización de entrada, lo que preserva mayúsculas, diacríticos y espacios exactos.
- Compatible con la librería `tokenizers` y con `transformers` (campo `library_name: transformers`).
- No es un modelo generativo: no produce texto, razonamiento ni respuestas; solo segmenta y reconstruye cadenas.

## Casos de uso

- Entrenamiento de modelos de lenguaje centrados en polaco: el tokenizador reduce la fertility a 5.84 en polaco held-out, lo que disminuye el número de tokens necesarios para representar el mismo corpus y abarata el coste de entrenamiento e inferencia en ese idioma.
- Preprocesado de corpus multilingües europeos: con soporte de pl, en, de, es y fr, se puede usar como tokenizador único en pipelines que mezclan estos idiomas sin cambiar de vocabulario.
- Tokenización de código en pipelines de modelos de programación: la fertility de 4.79 en código y el 19 % de la receta dedicado a código lo hacen adecuado para modelos que asisten en generación o autocompletado de código.
- Formateo de prompts de agentes y tool-calling: el 9 % de la receta en JSON sintético permite tokenizar de forma eficiente las estructuras de llamadas a herramientas sin fragmentar excesivamente las claves y valores.
- Procesado de expresiones matemáticas: el 2 % de la receta en open-web-math permite representar fórmulas y notación matemática con menos tokens que un BPE genérico.
- Verificación y auditoría de texto: al ser lossless y no aplicar normalización, es útil en pipelines donde se requiere reconstruir exactamente el texto original (por ejemplo, indexación, búsqueda o comparación de cadenas).
- Integración en modelos existentes que requieran un vocabulario de 128K con cobertura polaca: puede sustituir tokenizadores con menor cobertura de polaco en arquitecturas que acepten un vocabulario de ese tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que se trata de un tokenizador y no de un modelo de lenguaje. Las únicas métricas reportadas son las de fertility en held-out:

| Idioma / dominio | Fertility |
|---|---|
| Polaco (PL) | 5.84 |
| Inglés (EN) | 6.10 |
| Código | 4.79 |
| Alemán (DE) | 4.54 |
| Español (ES) | 4.84 |
| Francés (FR) | 4.80 |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; un tokenizador no requiere GPU y se ejecuta en CPU con consumo de memoria mínimo (del orden de decenas de MB para el `tokenizer.json`).
- GPU recomendadas: no aplica; cualquier CPU es suficiente.
- Cabe en consumer GPU: sí, aunque no es necesario; se ejecuta en CPU.
- Opciones de despliegue: librería `tokenizers` (Rust/Python), `transformers`, y cualquier servidor de inferencia que cargue el tokenizador junto al modelo (vLLM, TGI, llama.cpp, Ollama) siempre que el modelo asociado sea compatible con el vocabulario.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de comparación con otros tokenizadores en la información proporcionada. Como referencia cualitativa, la categoría comparable serían tokenizadores byte-level BPE de vocabulario ~128K orientados a polaco y multilingüe (por ejemplo, los tokenizadores de modelos como Llama 3 o Qwen, que usan vocabularios de ~128K y ~150K respectivamente), pero no se han aportado métricas de fertility ni de cobertura de esos tokenizadores en esta ficha, por lo que no se incluye una tabla comparativa con números.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no responde preguntas; solo tokeniza y reconstruye cadenas.
- Sesgo de idioma: la receta está dominada por polaco (41 %) e inglés (20 %); el soporte de alemán, español y francés es minoritario (3 % cada uno) y puede traducirse en una fertility peor en esos idiomas que en un tokenizador entrenado específicamente para ellos.
- Cobertura limitada de dominios: matemáticas (2 %) y tool-call (9 %) tienen peso reducido, por lo que la tokenización de esos dominios puede ser menos eficiente que en texto general.
- Sin normalización: aunque garantiza el round-trip exacto, no corrige variantes Unicode ni errores de codificación; el pipeline debe gestionar la normalización antes o después según el caso.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento citados (FineWeb-2, FineWeb-Edu, code-search-net, Wikipedia, open-web-math) si se requiere trazabilidad legal completa.
- Sin métricas de benchmarks de modelos ni de latencia/throughput publicadas; cualquier estimación de rendimiento en producción debe medirse directamente.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria; se recomienda evaluar su comportamiento en el corpus objetivo antes de adoptarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/PiotrSty/slayer-tokenizer-superbpe-128k
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
