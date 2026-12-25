# WindyTranslate/translate-tc-big-el-en

## Resumen
`translate-tc-big-el-en` es un modelo de traduccion automatica neuronal griego-ingles publicado por WindyTranslate (bajo la marca Windstorm Labs) como parte de su catalogo abierto de modelos. Se trata de un fine-tune completo del modelo `Helsinki-NLP/opus-mt-tc-big-el-en` de Helsinki-NLP, que a su vez emplea la arquitectura Marian (transformer encoder-decoder para traduccion). El modelo cuenta con 236,6 millones de parametros y se distribuye en formato safetensors para la libreria transformers.

El modelo resuelve la tarea concreta de traduccion unidireccional de griego moderno a ingles, un par con menos recursos que los pares de alta densidad como ingles-aleman o ingles-frances. La relevancia actual es limitada: el propio autor reporta una puntuacion de cribado de chrF++ de 3,63 y BLEU de 0,01 en 48 frases de FLORES-200, lo que lo situa en la banda "no recomendado" segun su propia escala. La ficha se publica como referencia tecnica de un modelo derivado con trazabilidad de pesos verificada tensor a tensor.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | 236.657.101 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en este repositorio (el autor menciona builds externos CTranslate2 INT8, no incluidos) |
| Idiomas soportados | griego (el) a ingles (en), una sola direccion |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento
El modelo se basa en la arquitectura Marian, un transformer encoder-decoder disenado especificamente para traduccion automatica. El modelo base, `Helsinki-NLP/opus-mt-tc-big-el-en`, forma parte de la familia OPUS-MT de Helsinki-NLP entrenada sobre datos paralelos de OPUS. El repositorio de WindyTranslate aplica un fine-tune completo sobre datos del corpus paralelo OPUS-100.

El autor documenta que se modificaron 37 de 254 tensores, con una delta maxima absoluta de pesos de 3,090e-01, verificada tensor a tensor frente al original el 2026-07-26. Metodologicamente es un detalle relevante porque la comparacion es de tensores y no de hashes de archivo, distinguiendo si el cambio real esta en los pesos. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion exacta del dataset ni uso de tecnicas de alineacion como RLHF o DPO.

## Capacidades
- Traduccion de texto de griego a ingles, unica direccion soportada.
- Generacion de texto tipo seq2seq (tarea `text2text-generation`).
- Carga directa con `AutoTokenizer` y `AutoModelForSeq2SeqLM` en transformers.
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue: limitada al par el-en.

## Casos de uso
- Traduccion de documentacion tecnica griega a ingles en entornos donde se dispone de una GPU con transformers y se acepta una calidad de cribado baja.
- Prototipado de pipelines de traduccion unidireccional en investigacion academica sobre pares de bajos recursos.
- Generacion de datos sinteticos bilingues para experimentos internos, con revision humana obligatoria por la calidad reportada.
- Integracion como linea base en evaluaciones comparativas frente a otros modelos de traduccion el-en.
- Uso como referencia reproducible de trazabilidad de pesos en experimentos de fine-tune.
- Traduccion de contenido no critico en entornos de prueba internos donde se conoce la limitacion de calidad.
- Aplicaciones de demostracion o educativas sobre arquitecturas Marian y OPUS-MT.

## Benchmarks y rendimiento
| Benchmark | chrF++ | BLEU | Banda |
|---|---:|---:|---|
| FLORES-200 dev, 48 frases (el a en) | 3,63 | 0,01 | No recomendado |

Escala declarada por el autor: Excelente >=60, Bueno 45-60, Usable 30-45, Limitado 15-30, No recomendado <15 (chrF++). La medicion data del 2026-08-04 y es una puntuacion de cribado, no un resultado publicable. No se han publicado resultados adicionales de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en fp16: aproximadamente 0,5-0,8 GB para 236,6 M de parametros (pesos mas activaciones).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (T4, L4, RTX 3050 o superiores); no se requiere A100 ni H100.
- Cabe en tarjetas consumer de gama baja; incluso inferencia en CPU es viable.
- Opciones de despliegue: transformers (`AutoModelForSeq2SeqLM`), CTranslate2 con build INT8 externo (no incluido en el repositorio), y despliegue como endpoint compatible con la API de inferencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Direccion | Licencia | Disponibilidad | Benchmark reportado |
|---|---:|---|---|---|---|
| WindyTranslate/translate-tc-big-el-en | 236,6 M | el a en | CC-BY-4.0 | Hugging Face | chrF++ 3,63 (cribado) |
| Helsinki-NLP/opus-mt-tc-big-el-en | ~236 M | el a en | CC-BY-4.0 | Hugging Face | no disponible en esta ficha |
| Otros modelos marian el-en de OPUS-MT | no disponible | el a en | CC-BY-4.0 (familia) | Hugging Face | no disponible |

La comparativa directa con el modelo base debe hacerse evaluando ambos con la misma bateria de FLORES-200, ya que las puntuaciones de cribado publicadas por el autor indican un rendimiento muy bajo para el fine-tune.

## Limitaciones y advertencias
- Calidad muy baja segun la evaluacion del propio autor: chrF++ 3,63 y BLEU 0,01 en FLORES-200 dev (banda "no recomendado").
- El fine-tune se realizo sobre OPUS-100, cuyo solapamiento con FLORES-200 u otros corpus evaluados puede influir en la medicion; la puntuacion reportada es de cribado, no de publicacion.
- Unica direccion de traduccion (griego a ingles); no soporta el sentido inverso.
- Riesgo alto de alucinacion y errores gramaticales en produccion por la baja puntuacion.
- Licencia CC-BY-4.0: permite uso comercial con atribucion obligatoria a Helsinki-NLP como modelo base y a Windstorm Labs como autor del fine-tune.
- El repositorio no incluye builds cuantizados; los despliegues con CTranslate2 INT8 deben obtenerse o generarse aparte.
- No se dispone de informacion sobre longitud de contexto, sesgos especificos ni cobertura de dialectos del griego.
- El autor advierte que la calidad no es monotona con el tamano del modelo ni con la cantidad de fine-tuning aplicado, por lo que versiones posteriores de este modelo podrian degradar o mejorar sin garantia.

## Enlaces
- Hugging Face: https://huggingface.co/WindyTranslate/translate-tc-big-el-en
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-el-en
- Ficha del catalogo del autor: https://windytranslate.com/models/translate-tc-big-el-en
- Aplicacion web del autor: https://windytraveler.com
