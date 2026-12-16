# PiotrSty/HIP-ethiopic-64k

## Resumen

HIP-ethiopic-64k es un tokenizador byte-level BPE diseñado específicamente para el silabario ge'ez (etiópico), que cubre el amárico (`am`) y el tigriña (`ti`), con inglés (`en`) como idioma de equilibrio. Lo desarrolla Piotr Styła (PiotrSty) como parte de la familia HIP de investigación independiente en tokenización, y se publica bajo licencia Apache-2.0.

El problema que resuelve es la fragmentación extrema que sufren las lenguas etiópicas en los tokenizadores comerciales: el silabario ge'ez es precompuesto (cada punto de código U+1200–U+137F ya codifica una sílaba consonante+vocal), pero tokenizadores como `o200k_base` lo tratan como bytes raros y lo parten en 8–9,5 tokens por palabra, lo que supone una penalización de 7,54× frente al inglés. HIP-ethiopic-64k reduce esa penalización a 1,55× en amárico (fertilidad 1,689 frente a 9,539 de `o200k_base`) y a 1,378 en tigriña, manteniendo una decodificación sin pérdidas del 100 %.

Es relevante ahora porque cuantifica y ataca la llamada "tasa de las lenguas africanas" (*African Language Tax*, arXiv 2606.24460), un cuello de botella de coste y contexto para modelos multilingües en lenguas de bajos recursos. No es un modelo de lenguaje: es un tokenizador con vocabulario de 64 000 tokens sin checkpoint asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE (ByteLevel, `use_regex=False`), `byte_fallback=True` |
| Parametros totales | No aplica (tokenizador, no modelo neuronal) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (tokenizador sin ventana de contexto) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Amárico (`am`), tigriña (`ti`), inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Ficheros de tokenizer de Hugging Face (`tokenizers` / `transformers`), sin pesos de modelo |
| Vocabulario | 64 000 tokens, `min_frequency=2` |
| Pre-tokenizador | ByteLevel con `use_regex=False` (256 tokens de byte para cobertura completa) |
| Reversibilidad | Lossless verificado (round-trip 100 %) sobre U+1200–U+137F, U+1380–U+139F, U+2D80–U+2DDF, emoji, marcas combinantes y ZWJ |

## Arquitectura y entrenamiento

El tokenizador es un BPE a nivel de byte con pre-tokenizador ByteLevel y `use_regex=False`. La decisión clave es mantener los 256 tokens de byte como base, lo que garantiza que cualquier secuencia Unicode sea representable y que la decodificación sea exactamente reversible sin normalización previa. El vocabulario final es de 64 000 tokens con `min_frequency=2` y `byte_fallback=True`.

Los datos de entrenamiento son Amharic Wikipedia (21,8 millones de caracteres), Tigrinya Wikipedia (0,7 millones) y FineWeb-Edu en inglés (80 millones). No se aplica normalización Unicode al texto. El autor no documenta el número total de tokens de entrenamiento ni detalles de mezcla más allá de esas cifras de caracteres. Al ser un tokenizador, no hay fases de RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Tokenización y detokenización sin pérdidas de texto en amárico y tigriña, con cobertura completa del silabario ge'ez (U+1200–U+137F, U+1380–U+139F y U+2D80–U+2DDF).
- Reconstrucción de sílabas ge'ez en un único token, lo que reduce drásticamente la fertilidad frente a tokenizadores comerciales.
- Manejo correcto de emoji, marcas combinantes, ZWJ y texto de escritura mixta (ge'ez + latín).
- Compatibilidad con la librería `tokenizers` y con `AutoTokenizer` de `transformers`.
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni modo de razonamiento: es exclusivamente un componente de tokenización.
- Idiomas soportados: amárico, tigriña e inglés; el amárico es el objetivo principal.

## Casos de uso

- Entrenamiento de modelos de lenguaje en amárico o tigriña: sustituir el tokenizador por defecto de un LLM por HIP-ethiopic-64k reduce entre un 82,3 % (amárico) y un 83,2 % (tigriña) el número de tokens por el mismo texto, lo que abarata el preentrenamiento y amplía la ventana efectiva de contexto.
- Ampliación de vocabulario de modelos existentes: añadir los tokens ge'ez del vocabulario de 64 000 a un modelo multilingüe ya entrenado y ajustar los embeddings correspondientes para mejorar la eficiencia en lenguas etiópicas.
- Sistemas de recuperación y búsqueda (RAG) sobre corpus amáricos o tigriñas: la fertilidad de 1,689 y 1,378 tokens por palabra permite indexar y recuperar documentos con menos fragmentación y mejor alineación semántica.
- Traducción automática amárico-inglés o tigriña-inglés: usar el tokenizador en el lado fuente y destino reduce la longitud de las secuencias y el coste computacional del entrenamiento e inferencia.
- Análisis de coste y planificación de presupuestos de API: medir con este tokenizador cuántos tokens consume realmente un corpus etiópico permite estimar el ahorro frente a `o200k_base` o `cl100k_base`.
- Investigación sobre la "tasa de las lenguas africanas": reproducir y comparar métricas de fertilidad y *premium* entre tokenizadores en lenguas de bajos recursos usando el mismo protocolo del artículo arXiv 2606.24460.
- Procesamiento de texto mixto ge'ez/latín en aplicaciones de atención al cliente o redes sociales: el round-trip del 100 % evita pérdida de caracteres en entradas con emoji, ZWJ o marcas combinantes.

## Benchmarks y rendimiento

Datos publicados por el autor sobre texto de Wikipedia reservado (fertilidad = tokens por palabra, menor es mejor):

| Tokenizador | Fertilidad amárico | Fertilidad tigriña | Fertilidad inglés | Premium amárico vs inglés |
|---|---|---|---|---|
| HIP-ethiopic-64k | 1,689 | 1,378 | 1,088 | 1,55× |
| GPT-4o/5 `o200k_base` | 9,539 | 8,226 | 1,266 | 7,54× |

Reducción frente a `o200k_base`: −82,3 % de tokens en amárico y −83,2 % en tigriña. Como referencia, el autor cita que el mejor tokenizador de propósito general para lenguas africanas, Gemma 4, alcanza un *premium* medio de 2,38× según arXiv 2606.24460.

Verificación de reversibilidad: round-trip (decode∘encode) del 100 % sobre los bloques ge'ez completos, emoji, marcas combinantes, ZWJ y texto de escritura mixta, sin normalización.

## Requisitos de hardware

- Un tokenizador no requiere GPU: la inferencia de codificación y decodificación se ejecuta en CPU.
- Consumo de memoria estimado: del orden de decenas de megabytes para cargar el vocabulario de 64 000 tokens en memoria (no se publica una cifra exacta).
- No aplica VRAM ni GPU recomendada (A100, H100, RTX 4090 u otras).
- Despliegue: librería `tokenizers` de Hugging Face, `AutoTokenizer` de `transformers`, o cualquier runtime que cargue ficheros `tokenizer.json` (por ejemplo, pipelines de entrenamiento en PyTorch, JAX o vLLM cuando se integra en un modelo).
- Latencia y throughput: no disponibles en la información proporcionada; al ser BPE a nivel de byte, la codificación es lineal en el número de bytes de entrada.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Fertilidad amárico | Fertilidad tigriña | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HIP-ethiopic-64k | 64 000 | 1,689 | 1,378 | Apache-2.0 | Hugging Face (`PiotrSty/HIP-ethiopic-64k`) |
| GPT-4o/5 `o200k_base` | ~200 000 | 9,539 | 8,226 | Propietaria (API) | Solo vía API de OpenAI |
| Gemma 4 (tokenizador) | No disponible | No disponible (premium medio 2,38× en lenguas africanas) | No disponible | No disponible | Pesos abiertos de Google |
| `cl100k_base` (GPT-4) | ~100 000 | No disponible (el autor lo sitúa en la misma franja de 8–9,5 tokens/palabra) | No disponible | Propietaria (API) | Solo vía API de OpenAI |

La comparativa se limita a tokenizadores de propósito general; no se han identificado en la información disponible otros tokenizadores dedicados al silabario ge'ez.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni razona; debe emparejarse con un checkpoint que use ese vocabulario o adaptarse a uno existente.
- Desequilibrio de datos: el amárico cuenta con 21,8 millones de caracteres de entrenamiento frente a 0,7 millones de tigriña; el tigriña se beneficia del silabario compartido, pero su cobertura puede ser menos robusta en dominios especializados.
- El vocabulario de 64 000 tokens está dimensionado para tres idiomas; en inglés la fertilidad (1,088) es buena pero no está optimizada frente a tokenizadores monolingües ingleses.
- No se aplica normalización Unicode, lo que puede producir diferencias de tokenización entre formas canónicamente equivalentes (NFC frente a NFD) de un mismo texto.
- Riesgo de alucinación: no aplica directamente al tokenizador, pero sí al modelo que lo use; el tokenizador no mitiga ni agrava ese riesgo.
- Licencia Apache-2.0: permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no impone restricciones adicionales de uso.
- Al no estar asociado a ningún checkpoint, no hay benchmarks de tareas downstream (MMLU, HumanEval, GSM8K) que validen su impacto real en un modelo entrenado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopción ni de validación independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/PiotrSty/HIP-ethiopic-64k
- Artículo citado, *The African Language Tax*: arXiv 2606.24460 (referencia proporcionada por el autor; no se incluye URL directa en la información disponible)
- Documentación de `tokenizers` de Hugging Face: no disponible en la información proporcionada
- Repositorio de código o demo: no disponible en la información proporcionada
