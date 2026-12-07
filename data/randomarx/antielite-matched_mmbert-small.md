# RandomArx/antielite-matched_mmbert-small

## Resumen

El modelo `RandomArx/antielite-matched_mmbert-small` es un clasificador de texto especializado en la deteccion de anti-elitismo (`antielite`), una de las dimensiones del discurso populista. Lo desarrolla el usuario RandomArx y se construye mediante fine-tuning del modelo base `jhu-clsp/mmBERT-small`, un encoder multilingue de la familia ModernBERT desarrollado por JHU-CLSP. El repositorio contiene multiples subcarpetas, cada una correspondiente a un modelo entrenado con un conjunto de datos distinto (los 25 idiomas agregados o un idioma individual) y una semilla concreta (42-46).

La innovacion metodologica declarada es el "matched budget": cada conjunto de entrenamiento (tanto el multilingue `all` como cada uno de los 25 idiomas) contiene exactamente el mismo numero de publicaciones positivas y negativas, tomando el mayor presupuesto que cada idioma puede aportar. El entrenamiento y la parada temprana usan solo las muestras emparejadas, mientras que la evaluacion se realiza sobre el conjunto de test completo. Esta estrategia busca evitar el desbalance de clases y facilitar comparaciones justas entre idiomas con recursos muy distintos.

El modelo es relevante para investigadores en ciencias sociales computacionales y analisis de discurso politico que necesiten clasificar grandes volumenes de texto multilingue en la dimension de anti-elitismo, con un modelo compacto (variante small de mmBERT) que puede desplegarse en hardware modesto. La licencia no esta declarada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base mmBERT-small) |
| Parametros totales | no disponible (variante "small" de mmBERT, cifra exacta no publicada en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion (mmBERT soporta contexto largo, valor exacto no confirmado) |
| Tipos de cuantizacion | no disponible (compatible con cuantizacion estandar de transformers, no declarada) |
| Idiomas soportados | 25 idiomas (segun la model card, conjuntos por idioma y conjunto `all` multilingue) |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato por defecto de transformers; no confirmado explicitamente) |

## Arquitectura y entrenamiento

El modelo se basa en `jhu-clsp/mmBERT-small`, un encoder de la familia ModernBERT disenado para clasificacion y comprension de texto multilingue. Sobre esta base se anade una cabeza de clasificacion de secuencias (`AutoModelForSequenceClassification`) con dos etiquetas, donde la etiqueta 1 corresponde a `antielite`. El fine-tuning se realizo mediante el cuaderno `07_matched_budget_antielite.ipynb`.

El aspecto tecnico mas destacable es la estrategia de entrenamiento "matched budget": para cada conjunto de datos (el agregado `all` y cada uno de los 25 idiomas) se iguala el numero de ejemplos positivos y negativos al maximo que ese idioma puede aportar. El entrenamiento y la parada temprana se efectuan exclusivamente sobre las muestras emparejadas, mientras que la evaluacion se hace sobre el test completo. Se generan cinco semillas por conjunto (42-46), lo que permite estimar la variabilidad del rendimiento. No se detalla en la informacion el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en clasificacion).

## Capacidades

- Clasificacion de texto binaria: distingue publicaciones con contenido anti-elitista (etiqueta 1) frente a las que no lo son.
- Multilingue: cubre 25 idiomas, con modelos especificos por idioma y un modelo agregado `all`.
- Analisis de discurso politico: orientado a la deteccion de una dimension concreta del populismo (anti-elitismo).
- Robustez ante desbalance: el emparejamiento de clases en entrenamiento reduce el sesgo hacia la clase mayoritaria.
- Reproducibilidad: cinco semillas por configuracion permiten analisis de estabilidad.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un encoder de clasificacion.

## Casos de uso

- Monitorizacion de discurso politico en redes sociales: clasificar grandes volumenes de publicaciones en varios idiomas para cuantificar la presencia de retorica anti-elitista a lo largo del tiempo.
- Investigacion en comunicacion politica: analizar corpus multilingues comparando niveles de anti-elitismo entre paises, aprovechando los modelos por idioma y el agregado.
- Moderacion de contenido asistida: como senal adicional para priorizar revision humana de mensajes con posible retorica anti-sistema.
- Analisis de medios de comunicacion: procesar articulos y comentarios para estudiar la evolucion del discurso anti-elite en cobertura informativa.
- Estudios longitudinales de campanas electorales: clasificar publicaciones durante periodos electorales y correlacionar picos de anti-elitismo con eventos politicos.
- Construccion de datasets etiquetados: usar el modelo para preetiquetar corpus y acelerar el etiquetado humano en nuevas investigaciones.
- Analisis comparado entre idiomas: emplear las cinco semillas por idioma para estimar intervalos de confianza y comparar de forma justa poblaciones linguisticas distintas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; al ser una variante "small" de un encoder tipo BERT, es esperable que quepa en GPU de consumo con margen amplio, pero no se confirma en la informacion.
- GPU recomendadas: no disponible; por tamano de la familia mmBERT-small, una GPU de consumo moderna (por ejemplo RTX 3060 o superior) seria suficiente en la mayoria de escenarios, si bien no hay dato oficial.
- Cabe en GPU de consumo: probablemente si, aunque no confirmado en la informacion.
- Opciones de despliegue: transformers (libreria declarada), con posibilidad de exportacion a otros runtimes no documentada; vLLM, llama.cpp, Ollama o TGI no se mencionan.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RandomArx/antielite-matched_mmbert-small | no disponible (small) | no disponible | Clasificacion anti-elitismo | no disponible | Hugging Face |
| jhu-clsp/mmBERT-small (modelo base) | no disponible (small) | no disponible | Encoder multilingue general | no disponible en esta ficha | Hugging Face |
| Otros clasificadores de populismo basados en BERT | no disponible | no disponible | Clasificacion de discurso populista | variable | Hugging Face / literatura |

No se dispone de datos de rendimiento comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial; es necesario contactar con el autor antes de utilizarlo en produccion.
- Modelo de investigacion con 0 descargas y 0 likes: no hay validacion externa ni evidencia de robustez en dominios distintos al de entrenamiento.
- Riesgo de alucinacion no aplica en sentido generativo (es un clasificador), pero si existe riesgo de falsos positivos y negativos en la deteccion de anti-elitismo.
- Sesgos potenciales derivados del corpus de entrenamiento: la definicion de "anti-elitismo" depende del etiquetado original y puede no transferirse a contextos culturales o linguisticos distintos.
- Cobertura de 25 idiomas declarada, pero el rendimiento puede variar mucho entre idiomas segun el tamano del presupuesto disponible en cada uno.
- El "matched budget" reduce el desbalance pero tambien descarta ejemplos, lo que puede limitar la diversidad de las muestras de entrenamiento.
- La evaluacion se hace sobre el test completo, no emparejado, lo que puede dificultar la comparacion directa con modelos entrenados de forma distinta.
- No es un modelo generativo: no sirve para resumen, traduccion ni generacion de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RandomArx/antielite-matched_mmbert-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
