# VictorYeste/growth-self-protection-deberta-baseline

## Resumen

El modelo `VictorYeste/growth-self-protection-deberta-baseline` es un clasificador multi-etiqueta de texto en ingles que detecta la presencia de dos valores humanos de orden superior segun la teoria de Schwartz: Growth Anxiety-Free (crecimiento libre de ansiedad) y Self-Protection Anxiety-Avoidance (autoproteccion y evitacion de la ansiedad). Lo desarrolla Victor Yeste, en el marco de dos articulos academicos coescritos con Paolo Rosso (Universitat Politecnica de Valencia), y esta construido como baseline sobre `microsoft/deberta-base` con 138,6 millones de parametros.

El problema que resuelve es la deteccion automatica de lenguaje moral y valores en textos periodisticos y politicos, un area de investigacion en NLP que busca medir de forma cuantificable que valores expresa un enunciado. El modelo colapsa las 19 etiquetas refinadas del continuo de Schwartz en dos etiquetas binarias de orden superior, simplificando la tarea de clasificacion bajo desequilibrio de clases.

Es relevante como punto de partida reproducible para investigadores que trabajen con la teoria de valores de Schwartz, analisis de discurso y clasificacion multi-etiqueta, y como referencia contra la que comparar variantes con gating duro o ensembles descritos en los papers asociados. El modelo es solo texto, entrenado sobre la porcion en ingles traducida automaticamente del corpus ValueEval'24 / ValuesML.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-base) con cabeza de clasificacion personalizada `EnhancedDebertaForSequenceClassification` |
| Parametros totales | 138.603.266 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (DeBERTa-base admite hasta 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | microsoft/deberta-base |
| Tarea | Clasificacion multi-etiqueta (2 etiquetas de orden superior) |
| Metrica declarada | f1 |
| Tamano del repo | 0,6 GB |
| Codigo personalizado | Si (`trust_remote_code=True` requerido) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/deberta-base`, un encoder transformer con atencion desenredada (disentangled attention) que separa la codificacion de contenido y posicion. Sobre esta base se anade una cabeza de clasificacion personalizada (`EnhancedDebertaForSequenceClassification`) que, segun la model card, admite entradas de caracteristicas adicionales ademas de los tokens de entrada, lo que obliga a cargar el modelo con `trust_remote_code=True` en lugar de usar el pipeline estandar de `text-classification`.

El entrenamiento se realizo sobre la porcion en ingles, traducida automaticamente, del corpus ValueEval'24 / ValuesML para deteccion de valores humanos. La salida es una probabilidad por cada uno de los dos valores de orden superior, obtenida mediante sigmoide sobre los logits, y las etiquetas "attained" y "constrained" se colapsan en una unica etiqueta binaria por valor. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO, algo poco habitual en un clasificador de este tipo. La innovacion principal es la agregacion jerarquica de las 19 etiquetas de Schwartz en dos valores de orden superior, con solapamiento parcial entre ambas agrupaciones (por ejemplo, Achievement y Humility aparecen en las dos).

## Capacidades

- Clasificacion multi-etiqueta de texto en ingles a nivel de frase: devuelve una probabilidad para Growth Anxiety-Free y otra para Self-Protection Anxiety-Avoidance.
- Deteccion de lenguaje moral y valores en discurso periodistico y politico.
- Agregacion de 19 etiquetas refinadas de Schwartz en dos etiquetas de orden superior.
- Umbral configurable (por defecto 0,50) para decidir que etiquetas se consideran activas.
- Uso directo con `transformers` mediante `AutoModelForSequenceClassification` con `trust_remote_code=True`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto: es exclusivamente un clasificador.
- Capacidad multilingue limitada al ingles; el propio corpus de entrenamiento es una traduccion automatica.

## Casos de uso

- Investigacion sobre teoria de valores de Schwartz: el modelo permite etiquetar automaticamente frases con los dos valores de orden superior, sirviendo como linea base reproducible en experimentos academicos sobre deteccion de valores.
- Analisis de discurso politico: procesar discursos o programas electorales en ingles para cuantificar la presencia de marcos de crecimiento frente a marcos de autoproteccion y seguridad.
- Monitorizacion de medios de comunicacion: clasificar grandes volumenes de noticias en ingles para estudiar que valores se asocian a determinados temas o actores.
- Filtrado y enriquecimiento de datasets: preetiquetar corpus de texto con estas dos dimensiones para tareas posteriores de analisis o para entrenar modelos derivados.
- Estudios de sesgo y comparacion de grupos: tal como plantea el paper asociado, usar las probabilidades del clasificador para comparar la expresion de valores entre grupos o fuentes, con las cautelas metodologicas que los propios autores discuten.
- Baseline en pipelines de investigacion: punto de partida contra el que medir variantes con gating duro, ensembles o modelos mayores en la misma tarea de clasificacion de valores.
- Analisis de contenido en redes sociales o foros: clasificar mensajes individuales en ingles para estudiar la prevalencia de valores de crecimiento frente a valores de autoproteccion.

## Benchmarks y rendimiento

El model-index de la model card no declara resultados:

| Modelo | Resultados declarados |
|---|---|
| VictorYeste/growth-self-protection-deberta-baseline | Sin resultados en el model-index |

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara la metrica f1 como metrica de evaluacion, pero no incluye valores numericos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,6 GB para los pesos (138,6 M de parametros), mas activaciones; cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- En fp16 la huella de pesos baja a aproximadamente 0,3 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para alto throughput en lote, A100 o H100 aportan margen pero no son necesarias.
- Cabe en CPU para inferencia de baja latencia por frase, aunque el throughput en lote sera limitado.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la via documentada; al usar codigo personalizado, la compatibilidad con vLLM, TGI o llama.cpp no esta garantizada y no se documenta en la informacion disponible. Ollama no es aplicable directamente por el mismo motivo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VictorYeste/growth-self-protection-deberta-baseline | 138,6 M | no disponible | Clasificacion multi-etiqueta de 2 valores de orden superior | apache-2.0 | Hugging Face |
| microsoft/deberta-base | ~139 M | 512 tokens | Modelo base de propósito general (no clasificador de valores) | MIT | Hugging Face |
| Variantes con gating duro y ensembles del mismo autor (paper arXiv:2602.00913) | no disponible | no disponible | Deteccion de valores de Schwartz | no disponible | no disponible en la informacion |

La comparativa con alternativas especificas de deteccion de valores de Schwartz no esta disponible en la informacion proporcionada; el propio autor referencia variantes con gating duro y ensembles en sus papers, pero no se detallan sus especificaciones ni su disponibilidad publica.

## Limitaciones y advertencias

- Entrenado unicamente sobre la porcion en ingles traducida automaticamente del corpus ValueEval'24 / ValuesML: los sesgos de traduccion pueden propagarse al clasificador y el rendimiento en otros idiomas no esta validado.
- Es un baseline de investigacion: no fue entrenado ni auditado para decisiones de alto riesgo ni para uso en produccion sensible.
- Clasificacion a nivel de frase con etiquetas binarias colapsadas: pierde la distincion entre valores "attained" y "constrained" que si existe en el esquema original de 19 etiquetas.
- Las dos etiquetas de orden superior se solapan parcialmente (Achievement y Humility pertenecen a ambas), por lo que ambas probabilidades pueden ser altas simultaneamente; hay que interpretar las salidas con cautela.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si hay riesgo de falsos positivos y negativos en la deteccion de valores, especialmente bajo desequilibrio de clases.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio del autor; conviene revisar el codigo antes de desplegarlo.
- Licencia apache-2.0 permite uso comercial, pero la naturaleza de investigacion del modelo y la falta de auditoria desaconsejan su uso en contextos de alto impacto sin validacion adicional.
- No se documentan resultados de benchmarks ni curvas de calibracion en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/VictorYeste/growth-self-protection-deberta-baseline
- Paper 1: *Measuring Human Values in Text With Classifiers: Decision Rules, Bias, and Group Comparisons*, Victor Yeste, Paolo Rosso (2026), arXiv:2601.14172
- Paper 2: *Do Schwartz Higher-Order Values Help Sentence-Level Human Value Detection? When Hard Gating Hurts*, Victor Yeste, Paolo Rosso (2026), arXiv:2602.00913
- DOI: 10.57967/hf/8485
- Modelo base: https://huggingface.co/microsoft/deberta-base
