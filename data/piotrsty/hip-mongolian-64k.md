# PiotrSty/HIP-mongolian-64k

## Resumen

HIP-mongolian-64k es un tokenizador BPE a nivel de byte (byte-level BPE) desarrollado por PiotrSty y publicado en Hugging Face bajo licencia Apache-2.0. Su propósito es resolver un problema concreto de eficiencia computacional: los tokenizadores generalistas de última generación (como o200k, empleado por GPT-4o y GPT-5) fragmentan el texto en mongol cirílico con una fertilidad media de 2,69 tokens por palabra, mientras que este tokenizador la reduce a 1,44, un 46 % menos de tokens para el mismo contenido.

El artefacto está orientado específicamente a mongol (mn), con soporte secundario de inglés (en). Incluye el alfabeto completo de 256 bytes de ByteLevel, lo que garantiza que cualquier secuencia UTF-8 pueda codificarse y decodificarse sin pérdida, incluyendo el alfabeto mongol tradicional (rango U+1800–U+18AF). Tiene un vocabulario de 64 000 unidades y no es un modelo de lenguaje entrenado: es el componente de tokenización que se acopla a un modelo base para reducir el coste de preentrenamiento, inferencia y longitud de contexto efectiva en textos mongoles.

Su relevancia ahora es práctica: en idiomas de bajos recursos como el mongol, la fertilidad de un tokenizador generalista infla los costes de entrenamiento y consume ventana de contexto en tareas que no lo necesitan. Este tokenizador reduce esa penalización a un sobrecoste del 1,08× frente al inglés, lo que acerca el rendimiento por token del mongol al de los idiomas de altos recursos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE (byte-level BPE) |
| Parametros totales | No aplica (tokenizador, sin pesos de modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (el contexto lo define el modelo que lo consuma) |
| Tipos de cuantizacion | No aplica (artefacto de tokenización) |
| Idiomas soportados | Mongol (mn) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Ficheros de tokenizador (no disponibles en detalle; no se publican pesos en safetensors ni GGUF) |

| Parametro adicional | Valor |
|---|---|
| Tamano de vocabulario | 64 000 tokens |
| Alfabeto | ByteLevel completo (256 bytes) |
| Regex de pre-tokenización | Desactivada (`use_regex=False`) |
| Scripts cubiertos | Cirílico mongol (principal), mongol tradicional U+1800–U+18AF |
| Commit verificado | `000d2c4ed677460ebcee3ac9dc41f9ada69b7a3c` |
| Fecha de creación | 16 de diciembre de 2026 |
| Última actualización | 17 de diciembre de 2026 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

HIP-mongolian-64k es un tokenizador BPE de nivel de byte generado con la librería `tokenizers` de Hugging Face, con `initial_alphabet=ByteLevel.alphabet()` y `use_regex=False`. El vocabulario de 64 000 tokens se construye sobre el repertorio completo de 256 bytes, lo que asegura cobertura total de cualquier secuencia UTF-8 independientemente de si el corpus de entrenamiento la contenía.

La propiedad destacada es la ausencia de pérdida (lossless): según la model card, el round-trip (codificar y decodificar) se verificó en todas las clases de UTF-8, incluyendo el carácter DEL, U+07FF, U+40000, U+100000, emojis y secuencias con ZWJ, con 0 bytes perdidos. El script mongol tradicional (U+1800–U+18AF) también round-trip lossless. Esto contrasta con tokenizadores que aplican normalizaciones o filtran caracteres raros durante la construcción del vocabulario.

No se publican en la información disponible datos sobre el corpus de entrenamiento del tokenizador (tamaño, composición, procedencia de los textos), número de tokens empleados para ajustar los merges, ni procesos de RLHF o DPO, que no aplican a un tokenizador.

## Capacidades

- Tokenización byte-level BPE con un vocabulario de 64 000 unidades.
- Cobertura completa del alfabeto UTF-8 de 256 bytes, sin bytes ausentes.
- Round-trip lossless verificado: decodificar el texto codificado devuelve la secuencia original.
- Codificación del mongol cirílico con una fertilidad de 1,44 en el conjunto de evaluación de Wikipedia; para el inglés, 1,34.
- Soporte lossless del script mongol tradicional (U+1800–U+18AF).
- Relación de premium mn/en de 1,08× (frente a ~2,0× en o200k).
- Sin regex de pre-tokenización (`use_regex=False`), lo que evita la fragmentación por patrones de espacios y puntuación que introduce el pre-tokenizador estándar.

## Casos de uso

- Entrenamiento de modelos de lenguaje en mongol: usar este tokenizador en lugar de uno generalista reduce el número de tokens procesados en un 46 % respecto a o200k, lo que se traduce directamente en menos pasos de entrenamiento y menor consumo de GPU para el mismo corpus.
- Extensión de vocabulario de un modelo base multilingüe: se puede fusionar o sustituir el tokenizador del modelo base por este para dar soporte real al mongol, ajustando después los embeddings nuevos, con la ventaja de que la cobertura byte-level evita que aparezcan tokens `[unk]`.
- Aplicaciones de OCR o transcripción de textos en mongol tradicional: al ser lossless en U+1800–U+18AF, el texto codificado puede decodificarse y almacenarse sin modificación, lo que es importante en edición de documentos, archivística y publicación.
- Compresión y almacenamiento de corpus: la menor fertilidad reduce el tamaño de los ficheros tokenizados en disco (arrays de enteros) en aproximadamente un 46 % frente a o200k, útil en pipelines de datos de gran volumen.
- Modelos con ventana de contexto limitada: al consumir menos tokens por palabra, un modelo de contexto fijo puede procesar aproximadamente el doble de texto mongol que con un tokenizador generalista.
- Sistemas de búsqueda y recuperación en mongol: tokenizar consultas y documentos con este vocabulario mejora la coherencia entre la longitud de la consulta y los pasajes recuperados, reduciendo el truncamiento de contextos largos.
- Investigación sobre tokenizadores de bajos recursos: sirve como referencia reproducible (con commit fijado) para estudios comparativos de fertilidad y compresión en idiomas con scripts no latinos.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a fertilities medidas sobre un conjunto de evaluación de Wikipedia:

| Tokenizador | Fertilidad mn | Fertilidad en | Premium mn/en |
|---|---|---|---|
| HIP-mongolian-64k | 1,44 | 1,34 | 1,08× |
| o200k (GPT-4o/5) | 2,69 | 1,35 | 1,99× |

La diferencia principal es una reducción del 46 % en el número de tokens para mongol respecto a o200k, y una bajada del sobrecoste de codificación del mongol frente al inglés de ~2,0× a 1,08×.

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que este artefacto es un tokenizador y no un modelo.

## Requisitos de hardware

- VRAM para inferencia: no aplica. Un tokenizador de 64 000 tokens ocupa del orden de megabytes en CPU (conjunción de vocabulario y reglas de merges); no requiere GPU para funcionar.
- GPU recomendadas: ninguna; la tokenización y la decodificación se ejecutan en CPU.
- Ejecución en GPU de consumo: no procede; el cuello de botella es siempre el modelo que consume los tokens.
- Opciones de despliegue: librería `tokenizers` de Hugging Face, `transformers`, vLLM, TGI, llama.cpp (a través de la conversión a GGUF del modelo que lo use) y cualquier runtime que acepte un `tokenizer.json` de Hugging Face.
- Latencia y throughput: no se publican cifras medidas. Con 64 000 entradas y BPE estándar, la tokenización por lotes en CPU es habitual en el orden de millones de tokens por segundo, pero no hay dato experimental en la información disponible.

## Comparativa con modelos similares

| Tokenizador | Tipo | Vocabulario | Fertilidad mn (Wikipedia) | Fertilidad en (Wikipedia) | Licencia |
|---|---|---|---|---|---|
| HIP-mongolian-64k | Byte-level BPE | 64 000 | 1,44 | 1,34 | Apache-2.0 |
| o200k (GPT-4o/5) | BPE con pre-tokenizador | ~200 000 | 2,69 | 1,35 | Propietaria |
| Llama 2 / 3 (comparación de referencia) | BPE | 32 000 / 128 000 | No disponible | No disponible | Licencia Llama |
| Tokenizador estándar de SentencePiece en mongol | Unigram o BPE | No disponible | No disponible | No disponible | Variable según origen |

La única comparación directa disponible en la información proporcionada es frente a o200k. Para el resto de tokenizadores no hay datos de fertilidad publicados en esta ficha. Tanto o200k como los tokenizadores de la familia Llama tienen la limitación de no estar orientados a un idioma concreto; HIP-mongolian-64k prioriza explícitamente la eficiencia en mongol con un vocabulario más pequeño.

## Limitaciones y advertencias

- Sesgo de idioma: el tokenizador está optimizado para mongol y para inglés como lengua secundaria; el rendimiento en otros idiomas no está documentado y probablemente sea inferior al de tokenizadores generalistas.
- No es un modelo: no genera texto, no razona y no puede usarse por sí solo; requiere un modelo de lenguaje que consuma su vocabulario.
- Compatibilidad con modelos preentrenados: los embeddings y la capa de salida de un modelo existente están dimensionados para su propio vocabulario; usar este tokenizador con un modelo ya entrenado exige redimensionar y reentrenar esos parámetros.
- Riesgo de alucinación: no aplica al tokenizador, pero sí al modelo que se le acople; un vocabulario inusual puede afectar a la estabilidad de la generación si el ajuste no se realiza correctamente.
- Datos de entrenamiento desconocidos: no se documentan la composición ni el tamaño del corpus usado para construir los merges, lo que dificulta reproducir o auditar el vocabulario.
- Comportamiento en secuencias largas no documentado: no hay datos publicados sobre la longitud máxima de prefijo que el vocabulario codifica de forma óptima.
- Adopción nula verificable: el repositorio figura con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de evaluación de terceros.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución; no impone restricciones adicionales más allá de las del texto de la licencia, pero conviene conservar el aviso de copyright y el fichero de licencia.
- El commit verificado en la model card (`000d2c4ed677460ebcee3ac9dc41f9ada69b7a3c`) debe usarse al fijar versiones, dado que el repositorio se actualizó el 17 de diciembre de 2026.

## Enlaces

- Hugging Face: https://huggingface.co/PiotrSty/HIP-mongolian-64k
- Commit verificado: `000d2c4ed677460ebcee3ac9dc41f9ada69b7a3c`
- Fichero de licencia Apache-2.0 en el propio repositorio (no se ha podido verificar el enlace directo).
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
