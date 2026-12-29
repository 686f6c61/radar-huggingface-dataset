# Sposborn/llm-course-ch06-custom-bpe-tokenizer

## Resumen

Este repositorio no contiene un modelo de lenguaje sino un tokenizador BPE a nivel de byte (byte-level BPE) personalizado, construido de forma didáctica como parte del capítulo 6 de un curso de LLM. El autor, Sposborn, lo publica en Hugging Face bajo el identificador `Sposborn/llm-course-ch06-custom-bpe-tokenizer` y lo empaqueta con `PreTrainedTokenizerFast` de la librería `transformers`, lo que permite cargarlo con la API estándar aunque no exista un modelo asociado.

El tokenizador se entrenó sobre el corpus WikiText-2 con un vocabulario de 8.000 tokens y una configuración por bloques: normalizador NFKC, pre-tokenizador ByteLevel, modelo BPE y post-procesador/decodificador ByteLevel. Es relevante como referencia práctica para quien quiera entender cómo se ensambla un tokenizador rápido desde cero sin depender de un checkpoint preentrenado, y como pieza reutilizable en prototipos de entrenamiento propios.

No hay pesos, arquitectura de red, parámetros ni ventana de contexto: cualquier evaluación de capacidades generativas queda fuera del alcance de este artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (tokenizador byte-level BPE; no es un modelo neuronal) |
| Parametros totales | No disponible (no hay pesos de modelo) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (el tokenizador no define ventana de contexto) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Ingles (etiqueta `en`); el BPE a nivel de byte puede codificar cualquier UTF-8, pero el vocabulario se entrenó solo con WikiText-2 en inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica (artefacto de tokenizador: ficheros `tokenizer.json`, `tokenizer_config.json` y vocabulario asociado según el formato de `PreTrainedTokenizerFast`) |

Parámetros adicionales del tokenizador:

| Parametro | Valor |
|---|---|
| Tipo de tokenizador | Byte-level BPE envuelto en `PreTrainedTokenizerFast` |
| Tamaño de vocabulario | 8.000 |
| Normalizador | NFKC |
| Pre-tokenizador | ByteLevel |
| Post-procesador | ByteLevel |
| Decodificador | ByteLevel |
| Corpus de entrenamiento | WikiText-2 |
| Librería | `transformers` |
| Compatibilidad con endpoints | Sí (`endpoints_compatible`) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El artefacto es un pipeline de tokenización, no una red neuronal. Se construye bloque por bloque: primero un normalizador Unicode NFKC que unifica formas equivalentes; después un pre-tokenizador ByteLevel que parte el texto en unidades base y garantiza cobertura de cualquier byte UTF-8; a continuación un modelo BPE entrenado hasta un vocabulario de 8.000 tokens; y finalmente un post-procesador y decodificador ByteLevel que permiten reconstruir texto a partir de los IDs.

El entrenamiento del vocabulario se realizó sobre WikiText-2, un corpus en inglés de artículos de Wikipedia. No se indica el número de tokens procesados, el tamaño del conjunto, ni si hubo filtrado o normalización adicional más allá del NFKC. Al ser un tokenizador a nivel de byte, no hay pérdida por tokens desconocidos: cualquier secuencia UTF-8 se descompone en bytes y se codifica, aunque la eficiencia de compresión fuera del dominio inglés (o incluso fuera del registro de Wikipedia) será previsiblemente peor.

No hay RLHF, DPO ni ninguna fase de ajuste, porque no existe un modelo base entrenado.

## Capacidades

- Codificación y decodificación de texto a IDs y viceversa mediante `PreTrainedTokenizerFast`.
- Cobertura completa de bytes UTF-8 gracias al esquema ByteLevel, sin tokens `UNK` para caracteres no vistos.
- Normalización Unicode NFKC antes de la tokenización.
- Vocabulario de 8.000 tokens optimizado para inglés y para el registro de WikiText-2.
- Carga directa con `AutoTokenizer` de `transformers` y compatibilidad declarada con endpoints.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües más allá de la cobertura técnica de bytes.

## Casos de uso

- Docencia y reproducción del capítulo 6 del curso: permite inspeccionar paso a paso cómo se ensambla un tokenizador rápido y comparar el efecto de cada componente (normalizador, pre-tokenizador, modelo BPE, post-procesador).
- Entrenamiento de modelos pequeños desde cero: sirve como tokenizador base para prototipos de transformers de juguete entrenados sobre WikiText-2, donde un vocabulario de 8.000 tokens reduce el tamaño de la matriz de embeddings frente a los 32.000 o 50.000 habituales.
- Análisis de compresión de tokens: útil para medir cuántos tokens consume un texto en inglés frente a otros tokenizadores y evaluar el impacto del tamaño de vocabulario.
- Depuración de pipelines de datos: al ser un tokenizador mínimo y transparente, facilita aislar errores de normalización o de decodificación en preprocesados propios.
- Pruebas de integración con `transformers` y servidores de inferencia: permite verificar el flujo de carga de un `PreTrainedTokenizerFast` personalizado y su compatibilidad con endpoints antes de sustituirlo por un tokenizador de producción.
- Experimentos de multilingüismo y robustez: al operar sobre bytes, se puede comprobar empíricamente cómo degrada la eficiencia de tokenización con texto en otros idiomas o con símbolos poco frecuentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un tokenizador y no de un modelo de lenguaje, métricas como MMLU, HumanEval o GSM8K no son aplicables. Tampoco se han publicado mediciones de compresión (tokens por palabra o por carácter) sobre WikiText-2 ni sobre otros corpus.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el tokenizador es un artefacto de CPU sin pesos neuronales.
- GPU recomendadas: ninguna; no requiere aceleración por hardware.
- Compatibilidad con GPU de consumo: irrelevante, funciona en CPU en cualquier equipo.
- Opciones de despliegue: carga mediante `transformers` (`AutoTokenizer` / `PreTrainedTokenizerFast`); puede integrarse en pipelines de vLLM, TGI o llama.cpp solo como componente de tokenización de un modelo que use exactamente este vocabulario, algo que no se distribuye aquí.
- Latencia y throughput: no disponibles; dependen del tamaño del texto y del entorno, pero al ser un tokenizador BPE rápido sobre bytes, el coste es del orden de microsegundos por token en CPU moderna.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Corpus de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| `Sposborn/llm-course-ch06-custom-bpe-tokenizer` | 8.000 | WikiText-2 | Apache 2.0 | Hugging Face, 0 descargas |
| GPT-2 tokenizer (byte-level BPE) | 50.257 | WebText | MIT | Ampliamente extendido |
| Llama 2 / Llama 3 tokenizer (BPE/SentencePiece) | 32.000 / 128.256 | Corpus multilingüe propietario | Licencia Llama | Hugging Face |
| Tokenizador BPE de ejemplo de `tokenizers` (documentación) | Configurable, normalmente 30.000 o 50.000 | WikiText-2 o corpus de ejemplo | Apache 2.0 | Repositorio `huggingface/tokenizers` |

La diferencia principal frente a los tokenizadores de producción es el tamaño de vocabulario (8.000 frente a 32.000-128.000) y el dominio de entrenamiento (únicamente WikiText-2 en inglés). No se dispone de datos comparativos de compresión para emitir una valoración cuantitativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no tiene parámetros; no debe presentarse como un LLM.
- El vocabulario se entrenó solo con WikiText-2 en inglés, por lo que la eficiencia de tokenización en castellano u otros idiomas será previsiblemente baja pese a la cobertura de bytes.
- No se especifica el número de tokens de entrenamiento, el preprocesado completo ni la versión exacta de los ficheros, lo que dificulta reproducir el entrenamiento del vocabulario.
- El proyecto tiene 0 descargas y 0 likes y se creó y actualizó el mismo día (29 de diciembre de 2026): es un artefacto didáctico sin mantenimiento ni garantías.
- Licencia Apache 2.0, permisiva para uso comercial, pero sin modelo asociado que explotar comercialmente.
- No debe usarse como base de un sistema en producción sin sustituirlo por un tokenizador entrenado sobre el dominio y los idiomas objetivos.

## Enlaces

- Hugging Face: https://huggingface.co/Sposborn/llm-course-ch06-custom-bpe-tokenizer
- No se han encontrado en la información proporcionada otros enlaces a papers, repositorios, blogs o demos.
