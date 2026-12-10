# ONG-OSDY/yipunu-asy-tokenizer

## Resumen

El repositorio `ONG-OSDY/yipunu-asy-tokenizer` contiene un tokenizador de tipo `PreTrainedTokenizerFast` con modelo `WordLevel`, construido específicamente sobre los 42 tokens atómicos del Alfabeto Estandarizado del Yipunu (ASY). Lo desarrolla Brice Alain MAMBINGA MBIBA bajo el paraguas de la ONG OSDY (Organización para la Salvaguarda y el Desarrollo del Yipunu), en el marco del proyecto PROSY de estandarización de esta lengua bantú hablada en Gabón y la República del Congo.

No se trata de un modelo de lenguaje generativo, sino de un componente de preprocesamiento lingüístico: define cómo se segmenta el texto yipunu en unidades atómicas (dígrafos como `mb` o `nd`, y caracteres individuales) antes de alimentar cualquier modelo posterior. Su relevancia radica en que fija una representación canónica del yipunu para pipelines de NLP de bajos recursos, evitando la fragmentación arbitraria que los tokenizadores multilingües genéricos aplican a lenguas con ortografía no latina estándar o con dígrafos consonánticos propios.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no declara pipeline ni métricas de evaluación. Es, por tanto, un artefacto lingüístico de base más que un modelo evaluable con benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Tokenizador `PreTrainedTokenizerFast` con modelo `WordLevel` |
| Parámetros totales | no disponible (no es un modelo neuronal) |
| Parámetros activos | no aplica |
| Longitud de contexto | no disponible (no aplica a tokenizadores) |
| Tipos de cuantización | no disponible (no aplica) |
| Idiomas soportados | yipunu (`puu`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ficheros de tokenizador de Hugging Face (`tokenizer.json`, `vocab.json`, `tokenizer_config.json`; no confirmado en la información disponible) |

## Arquitectura y entrenamiento

El tokenizador emplea el modelo `WordLevel` de la librería `transformers`, es decir, una segmentación por correspondencia directa contra un vocabulario cerrado de 42 tokens atómicos definidos por el ASY. No hay red neuronal, atención ni parámetros entrenables: el "entrenamiento" consiste en la construcción del vocabulario a partir del referencial `ONG-OSDY/yipunu-asy`, un dataset del mismo autor que actúa como corpus de referencia.

La innovación técnica es de naturaleza ortográfica y lexicográfica: el vocabulario incluye dígrafos consonánticos del yipunu (`mb`, `nd`) como unidades atómicas, de modo que el ejemplo de la model card segmenta `"mbolue na ndejua"` en `['mb', 'o', 'l', 'u', 'e', 'n', 'a', 'nd', 'e', 'j', 'u', 'a']`. No se documentan tamaños de corpus, número de tokens de entrenamiento, ni procesos de RLHF o DPO, que no aplican a este tipo de artefacto.

## Capacidades

- Segmentación determinista de texto yipunu en 42 tokens atómicos según el ASY.
- Reconocimiento de dígrafos consonánticos (`mb`, `nd`) como unidades indivisibles.
- Integración directa con `AutoTokenizer` de Hugging Face y, por extensión, con cualquier pipeline de `transformers`.
- Uso como capa de preprocesamiento para entrenamiento o inferencia de modelos de lenguaje sobre yipunu.
- Normalización ortográfica coherente con el referencial del proyecto PROSY.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking: no es un modelo generativo.
- Capacidad multilingüe: ninguna; está restringido al código de idioma `puu`.

## Casos de uso

- Preprocesamiento para entrenamiento de un modelo de lenguaje en yipunu: el tokenizador garantiza que el corpus se segmenta de forma consistente con el ASY antes de alimentar un transformer, evitando que los dígrafos se partan de forma arbitraria.
- Construcción de corpus anotados: investigadores que etiqueten morfología o sintaxis yipunu pueden usar la segmentación atómica como unidad de anotación estable entre anotadores.
- Normalización ortográfica en herramientas de edición: un corrector o editor de texto yipunu puede tokenizar la entrada y verificar que cada unidad pertenece al alfabeto estándar.
- Indexación y búsqueda léxica: al fijar un vocabulario cerrado de 42 unidades, se simplifica la construcción de índices invertidos o diccionarios sobre textos yipunu.
- Docencia y preservación lingüística: el tokenizador materializa el alfabeto estándar en software, lo que facilita herramientas educativas alineadas con la norma PROSY.
- Base para tokenizadores derivados: proyectos que necesiten un vocabulario BPE o Unigram sobre yipunu pueden partir de este vocabulario atómico como semilla o como capa de validación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Al tratarse de un tokenizador y no de un modelo de lenguaje, las métricas habituales (MMLU, HumanEval, GSM8K) no son aplicables; no se documentan tampoco métricas intrínsecas de tokenización como fertilidad, cobertura de vocabulario o tasa de tokens desconocidos.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula; el tokenizador se ejecuta en CPU y ocupa del orden de kilobytes a unos pocos megabytes en memoria.
- GPU recomendadas: ninguna; no requiere aceleración por hardware.
- Cabe en cualquier GPU consumer y en cualquier CPU, incluidos entornos embebidos y de bajo consumo.
- Opciones de despliegue: `transformers` (`AutoTokenizer`), y de forma indirecta cualquier servidor que cargue tokenizadores de Hugging Face (vLLM, TGI, llama.cpp con vocabulario compatible, siempre que el modelo asociado lo permita).
- Latencia y throughput: no disponibles; al ser una operación de búsqueda en diccionario, la latencia es del orden de microsegundos por secuencia en CPU.

## Comparativa con modelos similares

| Tokenizador | Idiomas | Tipo | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ONG-OSDY/yipunu-asy-tokenizer | yipunu (`puu`) | WordLevel, 42 tokens atómicos | 42 | Apache 2.0 | Hugging Face |
| Tokenizadores multilingües genéricos (p. ej. los de modelos tipo mT5 o XLM-R) | 100+ idiomas | BPE/Unigram subword | decenas de miles | variables | Hugging Face |
| Tokenizadores específicos de lenguas bantúes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre tokenizadores comparables específicos para yipunu u otras lenguas bantúes de bajos recursos en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no puede usarse para tareas de comprensión o generación por sí solo.
- Vocabulario cerrado de 42 unidades: cualquier carácter, signo diacrítico o variante ortográfica fuera del ASY quedará como token desconocido o se fragmentará de forma no controlada.
- Cobertura limitada al yipunu (`puu`); no debe aplicarse a otras lenguas bantúes sin validación previa.
- No se documenta el corpus de referencia ni el proceso de construcción del vocabulario, lo que dificulta auditar su cobertura real sobre texto en uso.
- Sin métricas publicadas: se desconoce la tasa de tokens desconocidos sobre corpus reales y la fertilidad del tokenizador.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la procedencia del dataset `ONG-OSDY/yipunu-asy` por si incorpora material con restricciones adicionales.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay evidencia de mantenimiento ni de adopción por parte de la comunidad.
- No se especifican los ficheros exactos incluidos en el repositorio; la compatibilidad con `AutoTokenizer` se deduce de la model card, no de una verificación directa.

## Enlaces

- Repositorio del tokenizador: https://huggingface.co/ONG-OSDY/yipunu-asy-tokenizer
- Dataset de referencia: https://huggingface.co/datasets/ONG-OSDY/yipunu-asy
- Documentación de `AutoTokenizer`: https://huggingface.co/docs/transformers/main_classes/tokenizer
