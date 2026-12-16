# TurkuNLP/udmono-models

## Resumen

TurkuNLP/udmono-models es un conjunto de modelos de análisis sintáctico y morfológico para el framework Universal Dependencies (UD 2.18), desarrollado por el grupo TurkuNLP. A diferencia de un modelo generativo, se trata de un sistema de tokenización y etiquetado que recibe texto plano y devuelve directamente el formato CoNLL-U completo: segmentación de oraciones, tokenización, expansión de tokens multi-palabra, etiquetas UPOS/XPOS/FEATS, lematización y árboles de dependencias.

El paquete cubre 188 treebanks y 108 idiomas, con un modelo independiente por treebank. Cada treebank se distribuye como un pack ligero de aproximadamente 170 MB que contiene adaptadores LoRA y cabezales de clasificación sobre un encoder base compartido, FacebookAI/xlm-roberta-large, que se descarga una única vez. Cualquier número de treebanks puede cargarse simultáneamente y el cambio entre ellos es instantáneo.

Es relevante porque unifica en un solo pipeline (la librería `udmono`) tareas que tradicionalmente requieren encadenar varios modelos (segmentador, tokenizador, POS-tagger, lematizador y parser de dependencias), reduciendo la complejidad de despliegue y manteniendo puntuaciones competitivas en el conjunto de evaluación oficial CoNLL 2018.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (XLM-RoBERTa large) con adaptadores LoRA y cabezales de token-classification por treebank |
| Parametros totales | No disponible (el encoder base XLM-RoBERTa large tiene ~560M; los packs LoRA añaden ~170 MB por treebank) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 108 idiomas (188 treebanks UD 2.18); la model card lista 108 códigos ISO, entre ellos es, en, fr, de, fi, ca, etc. |
| Licencia | Apache 2.0 (atención: las licencias de los treebanks individuales varían, p. ej. CC BY-SA 4.0, CC BY-NC-SA 3.0, CC BY 4.0) |
| Formato de pesos | safetensors (adaptadores LoRA + cabezales; el encoder base se descarga aparte) |

## Arquitectura y entrenamiento

El sistema se basa en un encoder compartido FacebookAI/xlm-roberta-large sobre el que se entrenan adaptadores LoRA y cabezales específicos para cada treebank de Universal Dependencies 2.18. Cada treebank constituye un pack de aproximadamente 170 MB que se descarga bajo demanda; el encoder base se descarga una sola vez y se reutiliza para todos los treebanks.

El pipeline realiza de extremo a extremo: segmentación de oraciones, tokenización, expansión de tokens multi-palabra, asignación de UPOS, XPOS y FEATS, lematización y análisis de dependencias, produciendo directamente CoNLL-U. No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, composición del dataset ni si se empleó RLHF o DPO (no aplica a un modelo discriminativo de este tipo).

## Capacidades

- Segmentación de oraciones y tokenización a partir de texto plano.
- Expansión de tokens multi-palabra (multiword tokens).
- Etiquetado morfosintáctico: UPOS, XPOS y FEATS.
- Lematización.
- Análisis de dependencias (dependency parsing) con árboles completos.
- Salida directa en formato CoNLL-U.
- Soporte multilingüe amplio: 108 idiomas y 188 treebanks de UD 2.18, incluyendo lenguas clásicas (latín, griego antiguo, copto, eslavo eclesiástico antiguo) y lenguas de bajos recursos.
- Carga simultánea de múltiples treebanks con cambio instantáneo entre ellos.
- No es un modelo generativo: no realiza generación de texto, razonamiento, código ni tool calling.

## Casos de uso

- Análisis lingüístico masivo de corpus: procesar grandes volúmenes de texto en cualquiera de los 108 idiomas soportados y obtener CoNLL-U listo para estudios cuantitativos o corpus lingüísticos.
- Enriquecimiento de datos para NLP downstream: generar anotaciones morfosintácticas y de dependencias para entrenar o mejorar modelos de NER, análisis de sentimiento o extracción de relaciones.
- Procesamiento de lenguas clásicas y de bajos recursos: treebanks como `cop_bohairic`, `cu_proiel`, `egy_pc` o `bxr_bdt` permiten analizar textos históricos o de baja disponibilidad que otros modelos no cubren.
- Construcción de pipelines de anotación para investigación en humanidades digitales: generar anotaciones sintácticas consistentes sobre textos literarios o históricos en varios idiomas.
- Evaluación y benchmarking de sistemas UD: usar los treebanks como referencia para comparar parsers propios frente a las puntuaciones oficiales publicadas.
- Integración en herramientas de análisis gramatical para docencia o edición: obtener lemas, categorías gramaticales y dependencias sobre texto plano de forma unificada.
- Normalización de texto multilingüe en pipelines de búsqueda o indexación: la tokenización y lematización por treebank facilita la construcción de índices normalizados.

## Benchmarks y rendimiento

Puntuaciones sobre los conjuntos de test de UD 2.18 con texto plano de entrada (el modelo realiza su propia segmentación y tokenización), evaluadas con el script oficial CoNLL 2018 (F1). Se muestran algunos treebanks representativos:

| Treebank | Idioma | UPOS | UFeats | Lemmas | LAS | MLAS | BLEX |
|---|---|---|---|---|---|---|---|
| `af_afribooms` | Afrikaans | 98.94 | 98.61 | 98.58 | 88.62 | 80.81 | 82.06 |
| `ar_padt` | Árabe | 97.04 | 95.46 | 96.30 | 87.46 | 80.54 | 82.55 |
| `bg_btb` | Búlgaro | 99.51 | 98.58 | 98.95 | 94.91 | 90.36 | 91.62 |
| `ca_ancora` | Catalán | 99.29 | 98.83 | 99.62 | 94.40 | 89.73 | 91.34 |
| `cs_cac` | Checo | 99.67 | 98.13 | 99.13 | 95.12 | 91.28 | 93.06 |
| `de_hdt` | Alemán | 98.63 | 94.13 | 98.51 | 97.01 | 86.54 | 92.88 |
| `en_ewt` | Inglés | 97.99 | 98.31 | 98.06 | 93.12 | 88.63 | 89.08 |
| `es_ancora` | Español | 99.23 | 98.96 | 99.60 | 93.72 | 89.26 | 90.88 |

Los resultados varían mucho según el tamaño del treebank: los treebanks grandes alcanzan LAS por encima de 90, mientras que treebanks con pocas frases de entrenamiento (p. ej. `bxr_bdt` con 18 frases o `as_aiw` con 51) obtienen puntuaciones notablemente inferiores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al estar basado en XLM-RoBERTa large (~560M parámetros) más adaptadores LoRA de ~170 MB por treebank, el consumo típico de un encoder de este tamaño en FP16 ronda los 1-2 GB, pero no se confirma en la información disponible.
- GPU recomendadas: no disponible. Un encoder de ~560M parámetros cabe en GPUs consumer actuales; no hay datos específicos en la información proporcionada.
- Cabe en consumer GPU: previsiblemente sí, pero no se confirma en la información disponible.
- Opciones de despliegue: la librería oficial `udmono` (instalable con `pip install udmono`), con CLI (`udmono parse -t <treebank> input.txt -o output.conllu`) y API Python (`Pipeline("<treebank>")`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TurkuNLP/udmono-models | Parser UD completo (encoder XLM-R + LoRA por treebank) | 108 idiomas, 188 treebanks | No disponible | Apache 2.0 (treebanks con licencias variables) | Hugging Face + librería `udmono` |
| Stanza (Stanford NLP) | Pipeline UD multi-tarea | ~70 idiomas | No disponible | Apache 2.0 | Librería Python |
| spaCy + modelos UD | Pipeline UD por idioma | Decenas de idiomas | No disponible | MIT / modelos con licencias variables | Librería Python |
| UDPipe 2 | Parser UD | ~100 idiomas | No disponible | Mozilla Public License / modelos variables | Librería C++/Python |

No se han publicado comparativas directas en la información disponible; la tabla anterior recoge alternativas de la misma categoría a partir de conocimiento general, sin datos de rendimiento comparados.

## Limitaciones y advertencias

- El rendimiento depende fuertemente del tamaño del treebank: los treebanks con pocas frases de entrenamiento (p. ej. `bxr_bdt` con 18 frases, `as_aiw` con 51) obtienen puntuaciones muy bajas (LAS 18.89 y 61.18, respectivamente).
- Las licencias de los treebanks individuales varían (CC BY-SA 4.0, CC BY-NC-SA 3.0, CC BY 4.0, etc.); aunque el paquete se publica como Apache 2.0, el uso comercial de ciertos treebanks puede estar restringido por su licencia original (p. ej. los marcados CC BY-NC-SA).
- Es un modelo discriminativo de análisis lingüístico, no un modelo generativo: no sirve para generación de texto, razonamiento ni tool calling.
- La información sobre longitud de contexto, cuantizaciones y requisitos de hardware no está disponible en la model card.
- El repo ocupa 53.8 GB, aunque los packs se descargan bajo demanda por treebank (~170 MB cada uno) más el encoder base.
- No se han publicado datos sobre sesgos, riesgo de alucinación (no aplica en sentido generativo) ni caveats de producción más allá de los derivados de las licencias de los treebanks.

## Enlaces

- Hugging Face: https://huggingface.co/TurkuNLP/udmono-models
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Universal Dependencies: https://universaldependencies.org/
- Librería `udmono`: instalable vía `pip install udmono` (no se proporciona URL de repositorio en la información disponible)
