# nutrientdocs/grounding-v2

## Resumen

grounding-v2 es un cross-encoder especializado en la verificacion de la fundamentacion (grounding) de valores extraidos de documentos. Lo desarrolla Nutrient (nutrientdocs), empresa centrada en herramientas de procesamiento documental, y resuelve un problema muy concreto en pipelines de extraccion de datos: determinar si un valor extraido (un numero, una fecha, una celda de tabla, un campo de formulario o una casilla) esta realmente respaldado por la parte del documento que se cita. A diferencia de los modelos NLI genericos, que solo comprueban si un valor aparece en algun lugar del texto, este modelo verifica la posicion exacta del valor en la tabla o lista, asi como su formato de impresion (separadores, divisas, porcentajes, escalas y formatos de fecha locales).

El modelo es un cross-encoder de la familia grounding de Nutrient, con una ventana de contexto de 2.048 tokens sobre el contexto citado. Soporta diez idiomas (ingles, aleman, frances, espanol, italiano, neerlandes, portugues, japones, chino y multilingue) y esta disenado especificamente para document AI: tablas financieras, formularios y listas. Se distribuye con licencia comercial propietaria (nutrient-commercial) y un repositorio de 144 GB, lo que sugiere pesos de gran tamano o multiples variantes empaquetadas.

Su relevancia actual radica en que aborda la deteccion de alucinaciones en la extraccion documental con un enfoque de especialista frente a modelos generalistas: sus resultados en tareas retenidas (filings reales de la SEC y formularios generados) superan ampliamente a los modelos NLI genericos, especialmente en la verificacion posicional dentro de tablas y en la normalizacion de formatos entre locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder (transformer) para clasificacion de pares premisa-hipotesis |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (contexto citado de servicio) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | multilingue, en, de, fr, es, it, nl, pt, ja, zh (13 locales para formatos de fecha y numero) |
| Licencia | nutrient-commercial (propietaria, uso comercial bajo terminos del autor) |
| Formato de pesos | no disponible (libreria transformers; repo de 144 GB) |

## Arquitectura y entrenamiento

grounding-v2 es un cross-encoder que puntua un par formado por una premisa (la parte citada del documento, mas como maximo un bloque vecino a cada lado de la misma pagina) y una afirmacion (una frase sobre un unico valor extraido). El modelo esta entrenado sobre un formato de entrada propietario denominado `grounding-input-v1`, con layouts especificos para prosa, tablas indexadas por filas y columnas, cabeceras multi-fila con celdas combinadas, celdas vacias y leyendas de escala (por ejemplo, "USD in millions"). La premisa conserva el valor tal como lo imprime la pagina y la afirmacion lo expresa tal como se ha extraido, de modo que el modelo aprende a emparejar ambas representaciones a traves de separadores, divisas, porcentajes, parentesis para negativos y formatos de fecha locales.

Los detalles concretos sobre el numero de tokens de entrenamiento, la composicion del dataset y el uso de RLHF o DPO no estan disponibles en la informacion proporcionada. El modelo se evalua sobre el dataset publico `nutrientdocs/grounding-benchmark` y sobre suites de tareas retenidas de Nutrient (filings reales de la SEC de empresas no vistas en entrenamiento y formularios generados). La innovacion tecnica principal es la verificacion posicional: comprueba que un valor este en la fila y columna correctas de una tabla o en la posicion correcta de una lista, no solo que aparezca en la pagina, ademas de la normalizacion cross-locale de formatos numericos y de fecha.

## Capacidades

- Clasificacion de fundamentacion: puntua si una afirmacion sobre un valor extraido esta respaldada por el contexto citado del documento.
- Verificacion posicional en tablas: comprueba fila y columna correctas, incluyendo cabeceras multi-fila, celdas combinadas y celdas vacias.
- Verificacion de elementos de listas y arrays.
- Verificacion de campos de formulario y casillas (checkboxes) en 9 idiomas.
- Normalizacion de formatos: separadores de miles y decimales, divisas, porcentajes, parentesis para negativos, leyendas de escala y formatos de fecha locales en 13 locales.
- Deteccion de alucinaciones y fact-verification sobre pares premisa-hipotesis.
- Capacidad multilingue con plantillas de afirmacion en ingles y nombres de concepto y valores en cualquier idioma.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling ni razonamiento multi-paso; es un modelo de clasificacion, no generativo.

## Casos de uso

- Verificacion de extraccion en pipelines de document AI: tras extraer valores de facturas o estados financieros, el modelo puntua cada valor contra el fragmento citado para descartar extracciones no fundamentadas antes de enviarlas a sistemas downstream.
- Auditoria de tablas financieras: comprobar que una cifra concreta esta en la fila y columna correctas de un estado de resultados, lo que permite detectar errores de desplazamiento de columna que la simple busqueda de texto no captura.
- Control de calidad en formularios: validar campos y casillas extraidos de formularios en 9 idiomas, marcando como no fundamentados los valores que no coinciden con el campo citado.
- Normalizacion cross-locale: verificar que un valor extraido como `2025-12-31` corresponde a la fecha impresa `31.12.2025` o que `1482.5` corresponde a `$ 1,482.50`, util en procesos con documentos de multiples paises.
- Deteccion de alucinaciones en asistentes documentales: puntuar las afirmaciones que un asistente genera sobre un documento antes de mostrarlas al usuario, usando el score del cross-encoder como filtro de confianza.
- Verificacion de series y listas: comprobar que cada elemento de un array o lista extraida corresponde a la posicion correcta del documento original.
- Enriquecimiento de datasets de evaluacion: generar etiquetas de fundamentacion sobre pares extraidos para construir benchmarks internos de calidad de extraccion.

## Benchmarks y rendimiento

Resultados en el benchmark publico `grounding-benchmark` (ROC-AUC, scorer de referencia). grounding-v2 se evalua con su contexto de servicio de 2.048 tokens; los modelos de comparacion, con 512 tokens.

| Faceta | grounding-v2 | grounding-multilingual | mDeBERTa-v3-base XNLI-2mil7 | DeBERTa-v3-large zero-shot |
|---|---:|---:|---:|---:|
| Ingles: global | 0,929 | 0,925 | 0,700 | 0,786 |
| Ingles: premisas de tabla | 0,933 | 0,915 | no disponible | no disponible |
| Ingles: valores de cadena | 0,995 | 0,949 | no disponible | no disponible |
| Ingles: valores numericos | 0,901 | 0,969 | no disponible | no disponible |
| Multilingue: global | 0,942 | 0,965 | 0,894 | no disponible |
| Multilingue: valores numericos | 0,989 | 0,999 | 0,775 | no disponible |
| Multilingue: premisas de tabla | 0,991 | 0,999 | 0,727 | no disponible |

Resultados en las suites de tareas retenidas de Nutrient (filings reales de la SEC de empresas no vistas en entrenamiento y formularios generados):

| Tarea (retenida) | grounding-v2 | grounding-multilingual |
|---|---:|---:|
| Valor en la fila y columna correctas de un estado financiero | 1,000 | 0,675 |
| Mismo valor impreso en otro formato o locale (13 locales) | 0,996 | no disponible |
| Elemento de un array o lista | 1,000 | no disponible |
| Campos de formulario y casillas (9 idiomas) | 1,000 | no disponible |
| Valores calculados y comparaciones (totales, diferencias, crecimiento, rankings) | 0,863 | 0,540 |
| Afirmaciones escritas por humanos sobre tablas | 0,866 | 0,737 |

Rendimiento en una NVIDIA H100 NVL (batch 64, PyTorch): aproximadamente 184 pares/s a 512 tokens y 63 pares/s a 2.048 tokens en ingles, unas 1,8 veces el modelo multilingue anterior a la misma longitud en la misma maquina.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio (144 GB) no permite inferir directamente los parametros del modelo.
- GPU recomendadas: los datos de rendimiento publicados corresponden a una NVIDIA H100 NVL; no se documentan pruebas en otras GPU.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: transformers (libreria indicada en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 184 pares/s a 512 tokens y 63 pares/s a 2.048 tokens en H100 NVL con batch 64 en PyTorch.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Rendimiento (ROC-AUC global EN) | Disponibilidad |
|---|---|---|---|---|---|
| grounding-v2 | Cross-encoder especialista en document AI | 2.048 tokens | nutrient-commercial | 0,929 | Hugging Face |
| grounding-multilingual | Cross-encoder de la misma familia | 512 tokens (en benchmark) | no disponible | 0,925 | Hugging Face |
| mDeBERTa-v3-base XNLI-2mil7 | NLI multilingue generico | 512 tokens (en benchmark) | no disponible | 0,700 | Hugging Face |
| DeBERTa-v3-large zero-shot | NLI generico zero-shot | 512 tokens (en benchmark) | no disponible | 0,786 | Hugging Face |

grounding-v2 mejora a los NLI genericos en todas las facetas evaluadas, con especial ventaja en premisas de tabla (0,933 frente a 0,700 de mDeBERTa y 0,786 de DeBERTa en la comparacion global) y en las tareas retenidas de verificacion posicional. Frente a grounding-multilingual, la mejora es clara en tareas retenidas (1,000 frente a 0,675 en fila/columna correctas), aunque grounding-multilingual obtiene mejores resultados en algunos subconjuntos del benchmark publico, como valores numericos en ingles (0,969 frente a 0,901) y facetas multilingues.

## Limitaciones y advertencias

- Es un modelo de clasificacion, no generativo: no produce texto, codigo ni respuestas; solo emite un score de fundamentacion por par premisa-hipotesis.
- Depende de un formato de entrada propietario (`grounding-input-v1`); construir las entradas de forma distinta a la documentada puede degradar el rendimiento.
- La ventana de contexto es de 2.048 tokens sobre el contexto citado; tablas largas se ventanean alrededor de las filas citadas, lo que puede perder contexto fuera de la ventana.
- Las plantillas de afirmacion deben permanecer en ingles; el nombre del concepto y el valor pueden ir en cualquier idioma.
- Riesgo de sesgo y de alucinacion no documentado en la informacion proporcionada; al ser un clasificador, el riesgo principal es de falsos positivos o negativos en la verificacion.
- Licencia propietaria nutrient-commercial: el uso comercial esta sujeto a los terminos del autor; no es una licencia open source.
- No se documentan tipos de cuantizacion ni formatos de pesos alternativos, lo que limita las opciones de despliegue eficiente en hardware modesto.
- El rendimiento publicado se ha medido unicamente en H100 NVL; no hay datos de latencia en otras GPU.
- Los resultados en valores calculados y comparaciones (0,863) y en afirmaciones humanas sobre tablas (0,866) son los mas bajos del conjunto retenido, por lo que conviene revisar esos casos en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nutrientdocs/grounding-v2
- Demo: https://huggingface.co/spaces/nutrientdocs/grounding-demo
- Leaderboard: https://huggingface.co/spaces/nutrientdocs/grounding-leaderboard
- Benchmark: https://huggingface.co/datasets/nutrientdocs/grounding-benchmark
