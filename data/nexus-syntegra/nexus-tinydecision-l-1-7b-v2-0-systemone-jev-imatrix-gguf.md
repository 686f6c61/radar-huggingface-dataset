# nexus-syntegra/Nexus-TinyDecision-L-1.7B-v2.0-SystemOne-Jev-IMatrix-GGUF

## Resumen

Nexus TinyDecision L 1.7B v2.0 SystemOne Jev IMatrix GGUF es la version cuantizada en formato GGUF del modelo Nexus TinyDecision L 1.7B v2.0 SystemOne Jev, desarrollado por nexus-syntegra. Se trata de un modelo de clasificacion y toma de decisiones construido sobre LiquidAI/LFM3-1.7B, afinado para responder preguntas tipadas sobre un texto (si/no, eleccion entre hasta 255 opciones o puntuacion de hasta 10 niveles) devolviendo una probabilidad para cada opcion en un unico forward pass, sin generar texto.

El modelo resuelve el problema de tener que parsear la salida de un modelo conversacional cuando lo que se necesita es una decision estructurada con confianza calibrada: clasificacion de intenciones, analisis de sentimiento o seleccion de herramienta. Con 1.728.801.600 parametros, responde en una mediana de 27,6 ms en una RTX 5090 y los pesos en precision original ocupan 3,46 GB. Esta variante concreta aplica cuantizacion con IMatrix para llama.cpp, lo que reduce el peso en disco (repo de 6,4 GB con todos los quants).

Es relevante porque ofrece una alternativa determinista y de baja latencia a los LLM generativos para tareas de decision en produccion, con calibracion medida (ECE de 6,92 puntos en CLINC150 frente a 62,63 del modelo base) y una licencia LFM Open License v1.0 que permite uso comercial a empresas con ingresos anuales inferiores a 10 millones de dolares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de LiquidAI/LFM3-1.7B), con cabeza de clasificacion sobre token reservado `<ans>` |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con IMatrix (varios niveles en el repo; tamanos exactos no disponibles) |
| Idiomas soportados | en (ingles) |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | GGUF (repo); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo parte de LFM3-1.7B de LiquidAI y se afina con una perdida calculada unicamente en el token reservado `<ans>`, colocado tras la pregunta y restringido a las opciones de esa pregunta. No se entrena al modelo para escribir texto: toda la capacidad se concentra en la distribucion de probabilidad sobre las opciones y en la calibracion de esa confianza. La inferencia se realiza en el layout `read_twice`, que duplica el estado y la pregunta, que es el formato para el que fue entrenado.

El conjunto de entrenamiento contiene 135.709 elementos. De ellos, 93.585 provienen de 15 familias de preguntas generadas por codigo propio, con la respuesta correcta calculada por el propio codigo; el resto procede de datasets publicos con etiquetas propias: Super-NaturalInstructions (134 tareas), MASSIVE, MultiDoGO, Cosmos QA y HealthVer. Ninguna etiqueta fue generada por un modelo. Para robustez, una cuarta parte de los elementos se entrena con claves de opcion renombradas, la mitad de las preguntas de eleccion se presentan con opciones rotadas y la mitad se formula en el layout `read_twice`. Una segunda perdida mantiene la distribucion de siguiente token en chat ordinario proxima a la del modelo original, usando 8.366 completaciones escritas por el propio modelo base, para preservar el conocimiento previo.

## Capacidades

- Clasificacion de texto con salida probabilistica por opcion en un solo forward pass, sin generacion de texto.
- Preguntas booleanas (si/no) con probabilidad asociada.
- Eleccion entre hasta 255 opciones por pregunta.
- Puntuacion en escalas de hasta 10 niveles.
- Clasificacion de intenciones (intent classification) y analisis de sentimiento.
- Confianza calibrada: la probabilidad devuelta es una guia util de la probabilidad de acierto.
- Robustez parcial a renombrado de claves de opcion y a rotacion del orden de las opciones.
- Capacidad residual de generacion de texto en ingles, preservada mediante la perdida de destilacion sobre el modelo base.
- Soporte de tool calling / function calling: no disponible como capacidad documentada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Vision y audio: no disponibles.

## Casos de uso

- Clasificacion de intenciones en atencion al cliente: el modelo recibe el mensaje del usuario y una lista de intenciones tipadas y devuelve la probabilidad de cada una en una sola pasada, lo que permite enrutar tickets con umbrales de confianza explicitos.
- Analisis de sentimiento en resenas o feedback: se formula una pregunta de hasta 10 niveles y se obtiene la distribucion sobre la escala, util para metricas agregadas y para detectar casos de baja confianza que requieran revision humana.
- Seleccion de herramienta en pipelines de agentes: dado un request y un catalogo de herramientas como opciones, el modelo devuelve la probabilidad de cada herramienta; su latencia de 27,6 ms de mediana en RTX 5090 lo hace viable como paso previo a un LLM generativo.
- Moderacion y triaje de contenido: preguntas booleanas multiples sobre el mismo texto (por ejemplo, si contiene toxicidad, si requiere escalado) resueltas en un unico forward pass con probabilidades calibradas.
- Enrutamiento en sistemas de RAG: decidir a que indice o coleccion enviar una consulta entre un conjunto acotado de opciones, con la confianza como criterio de fallback a busqueda general.
- Clasificacion por lotes en CPU o GPU de consumo: al ser un modelo de 1,7B en GGUF, puede desplegarse con llama.cpp en hardware modesto para etiquetado masivo de datos con salida probabilistica.
- Extraccion de decisiones estructuradas en formularios o encuestas: convertir respuestas de texto libre en una opcion de un conjunto cerrado y registrar la confianza para auditoria.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluados sobre elementos no vistos en entrenamiento, comparados con el modelo original leido por su ruta de letra de respuesta):

| Benchmark | Nexus TinyDecision L | Modelo original |
|---|---|---|
| Decision Index 0.3 (suite publica) | 24,89 | 4,78 |
| Tablero de 4.200 elementos (6 areas) | 36,36 | 13,87 |
| MMLU-Pro como preguntas de letra estandar | 1,16 puntos por debajo | referencia |
| MMLU-Pro por lectura de respuesta propia | 0,2951 | 0,1834 |
| CLINC150 (exactitud) | 76,22% | 7,60% |
| Banking77 (exactitud) | 66,98% | 6,10% |
| ECE en CLINC150 (menor es mejor) | 6,92 puntos | 62,63 puntos |
| ECE en Banking77 (menor es mejor) | 14,04 puntos | 58,43 puntos |

En la suite del Decision Index 0.3, el modelo supera al original en 27 de 37 benchmarks, empata en 10 y no queda por debajo en ninguno. Para escala, Nexus SmallDecision 26B A4B obtiene 53,54 en la misma suite. Latencia en una RTX 5090 con un cliente: mediana de 27,6 ms y percentil 95 de 88,7 ms.

## Requisitos de hardware

- Pesos en precision original: 3,46 GB; el servicio en una RTX 5090 alcanza un pico de 5.113 MiB de VRAM.
- Los quants GGUF reducen el peso en disco y VRAM; los tamanos exactos por nivel no estan disponibles en la informacion proporcionada.
- GPU recomendadas: RTX 5090 para el rendimiento declarado; cualquier GPU con al menos ~6 GB de VRAM para los quants mas pequenos (estimacion no confirmada).
- Cabe en GPU de consumo: si, dado el tamano del modelo; modelos como RTX 4090, 4080 o 3090 deberian alojarlo con holgura en formato GGUF, aunque no hay cifras publicadas para esas tarjetas.
- Opciones de despliegue: llama.cpp (formato nativo del repo), runtime independiente publicado por el autor; vLLM, TGI y Ollama no estan documentados para esta variante.
- Latencia y throughput: mediana de 27,6 ms y p95 de 88,7 ms en RTX 5090 con un cliente; throughput con concurrencia no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nexus TinyDecision L 1.7B v2.0 (este) | 1,73B | no disponible | Clasificacion con salida probabilistica | LFM Open License v1.0 | GGUF + runtime |
| LiquidAI/LFM3-1.7B (base) | 1,7B | no disponible | Generacion de texto | LFM Open License v1.0 | safetensors |
| Nexus SmallDecision 26B A4B | 26B (MoE, 4B activos) | no disponible | Clasificacion con salida probabilistica | no disponible | no disponible |

No se dispone de datos de benchmark comparables con clasificadores dedicados de terceros (por ejemplo, modelos BERT o DeBERTa afinados) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- La calibracion es buena pero no perfecta: el ECE en Banking77 es de 14,04 puntos, lo que implica desviaciones apreciables entre confianza y exactitud en ese dominio.
- La robustez a renombrado de claves y rotacion de opciones es parcial: el autor reconoce que el modelo no la alcanza del todo y que algunas respuestas cambian segun la clave o posicion.
- El ajuste fino puede degradar la generacion de texto libre respecto al modelo base; el autor documenta un coste en la tabla de generacion libre.
- MMLU-Pro en formato estandar de letras queda 1,16 puntos por debajo del modelo original: no es un modelo de razonamiento general.
- Las evaluaciones usan elementos no vistos, pero el entrenamiento incluyo otros textos de intencion y sentimiento, por lo que no miden tareas de tipos desconocidos.
- Licencia LFM Open License v1.0: uso comercial gratuito solo para empresas con ingresos anuales inferiores a 10 millones de dolares; por encima se requiere licencia comercial.
- Riesgo de alucinacion en la generacion de texto residual; para decisiones, la salida es una distribucion y no una respuesta verificada.
- No hay datos publicados de contexto maximo ni de comportamiento con entradas largas.

## Enlaces

- Hugging Face (este repo GGUF): https://huggingface.co/nexus-syntegra/Nexus-TinyDecision-L-1.7B-v2.0-SystemOne-Jev-IMatrix-GGUF
- Modelo base en Hugging Face: https://huggingface.co/nexus-syntegra/Nexus-TinyDecision-L-1.7B-v2.0-SystemOne-Jev
- Modelo original de LiquidAI: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM Open License v1.0: incluida como LICENSE en el repositorio de Hugging Face
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada
