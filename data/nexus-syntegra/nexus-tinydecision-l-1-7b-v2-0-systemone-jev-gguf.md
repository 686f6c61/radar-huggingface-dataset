# nexus-syntegra/Nexus-TinyDecision-L-1.7B-v2.0-SystemOne-Jev-GGUF

## Resumen

Nexus-TinyDecision-L-1.7B-v2.0-SystemOne-Jev-GGUF es una version cuantizada en formato GGUF de Nexus TinyDecision L 1.7B 2.0, un modelo de clasificación y toma de decisiones desarrollado por nexus-syntegra a partir de LiquidAI/LFM3-1.7B. En lugar de generar texto libre, el modelo recibe un texto y una pregunta tipada (si/no, elección entre hasta 255 opciones o puntuación de hasta 10 niveles) y devuelve, en una única pasada forward, una probabilidad calibrada por cada opción.

El modelo está pensado para tareas de decisión estructurada: clasificación de intención, análisis de sentimiento, enrutamiento de herramientas y etiquetado automático, donde un LLM conversacional obligaría a parsear texto generado. Con 1.728.801.600 parámetros, un peso de 3,46 GB en su versión original y una mediana de 27,6 ms por petición en una RTX 5090, es relevante por su combinación de latencia baja, salida probabilística directamente utilizable y licencia LFM Open License v1.0 que permite uso comercial a empresas por debajo de 10 millones de dólares de ingresos anuales. Esta variante GGUF permite ejecutarlo con llama.cpp y runtimes compatibles en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de LiquidAI/LFM3-1.7B (modelo base: nexus-syntegra/Nexus-TinyDecision-L-1.7B-v2.0-SystemOne-Jev) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones multiples; el modelo card indica que los quants GGUF estan en dos repositorios separados y remite a la seccion de archivos para tamaños) |
| Idiomas soportados | ingles (en) |
| Licencia | lfm1.0 (LFM Open License v1.0, etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (repo cuantizado); el modelo base se distribuye en pesos safetensors (3,46 GB) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B y se ajusta exclusivamente para decidir, no para generar texto. La perdida de entrenamiento lee las puntuaciones del modelo en un unico token reservado, `<ans>`, colocado tras la pregunta y restringido a las opciones de esa pregunta concreta. No se entrena la generacion de texto, por lo que toda la capacidad se concentra en la respuesta y en su calibracion. El modelo se sirve en el layout `read_twice`, que repite el estado y la pregunta, y que es el formato con el que fue entrenado.

La mezcla de entrenamiento contiene 135.709 elementos: 93.585 provienen de 15 familias de preguntas generadas por codigo propio con la respuesta correcta calculada programaticamente (sin etiquetado por parte de ningun modelo), y el resto procede de datasets publicos con etiquetas propias: Super-NaturalInstructions (134 tareas), MASSIVE, MultiDoGO, Cosmos QA y HealthVer. Para mejorar la robustez, una cuarta parte de los elementos se entrena con claves de opcion renombradas, la mitad de las preguntas de eleccion se muestran con las opciones en orden rotado y la mitad se presentan en el layout `read_twice`. Ademas, una segunda perdida mantiene la distribucion de siguiente token del modelo original en chat ordinario (8.366 completaciones generadas por el modelo base) para no sobreescribir lo que ya sabia. El conjunto de datos solo usa licencias permisivas, sin share-alike, auditado con 0 violaciones, y excluye los splits de train y test de Banking77, CLINC150, SST-5, IMDB y AG News.

## Capacidades

- Clasificacion de intencion y analisis de sentimiento con salida probabilistica por opcion.
- Preguntas de decision tipadas: si/no, eleccion entre hasta 255 opciones y puntuacion de hasta 10 niveles, todo en una pasada forward sin generar texto.
- Calibracion de confianza: la probabilidad devuelta es una guia util de la probabilidad de acierto (ECE de 6,92 puntos en CLINC150 y 14,04 en Banking77, frente a 62,63 y 58,43 del modelo original).
- Razonamiento de una sola pasada ("system one"): no hay decodificacion autoregresiva ni espera token a token.
- Integracion con llama.cpp y runtimes compatibles con GGUF.
- Capacidad de generacion libre de texto limitada: el fine-tune penaliza la generacion de chat ordinario (el modelo card indica que existe una tabla "Free generation" con el coste exacto, no incluida en la informacion disponible).
- Multilingue: no disponible (solo ingles declarado en la model card).

## Casos de uso

- Clasificacion de intencion en atencion al cliente: el modelo recibe el mensaje del usuario como texto y una pregunta de eleccion con las intenciones posibles (hasta 255), y devuelve una probabilidad por intencion en una sola pasada, sin parsear texto. En CLINC150 responde correctamente el 76,22% de los items de test.
- Analisis de sentimiento en reviews o tickets: con una pregunta de eleccion (positivo/neutro/negativo) o una escala de hasta 10 niveles, el modelo devuelve la probabilidad de cada nivel; su calibracion (ECE de 6,92 puntos en CLINC150) permite fijar umbrales de confianza para escalar a revision humana los casos dudosos.
- Enrutamiento de herramientas en agentes: dada una peticion, el modelo elige entre las herramientas disponibles como opciones de una pregunta de eleccion, devolviendo una distribucion que permite fallback o clarificacion cuando la confianza es baja, con latencia mediana de 27,6 ms que encaja en bucles de agentes.
- Filtrado y moderacion de contenido en tiempo real: clasificacion rapida de miles de mensajes por segundo en un servicio con llama.cpp, sin coste de generacion autoregresiva y con un pico de 5.113 MiB de GPU en una RTX 5090.
- Etiquetado automatico de documentos en pipelines de datos: ruptura de datasets como MASSIVE, MultiDoGO o HealthVer para asignar etiquetas con probabilidad asociada y decidir automaticamente que items requieren revision humana.
- Verificacion de consistencia en sistemas de decisiones automaticas: al entrenarse con opciones en orden rotado y claves renombradas, el modelo tolera cambios de formato en las opciones, util cuando los identificadores de opcion cambian entre versiones de un pipeline.
- Evaluacion de riesgo en scoring empresarial: con preguntas de puntuacion de hasta 10 niveles, el modelo asigna un nivel probabilistico a cada texto para priorizar colas de revision o triaje.

## Benchmarks y rendimiento

| Benchmark | Nexus TinyDecision L 1.7B v2.0 | Modelo original (respuesta por letra) | Notas |
|---|---|---|---|
| Decision Index 0.3 (suite publica) | 24,89 | 4,78 | Por encima en 27 de 37 benchmarks, igual en 10, por debajo en ninguno. Nexus SmallDecision 26B A4B obtiene 53,54 en la misma suite |
| CLINC150 (precision) | 76,22% | 7,60% | Items de test no vistos; el entrenamiento incluyo otro texto de intencion y sentimiento |
| Banking77 (precision) | 66,98% | 6,10% | Items de test no vistos |
| CLINC150 (ECE, menor es mejor) | 6,92 puntos | 62,63 puntos | Brecha entre confianza y exactitud |
| Banking77 (ECE) | 14,04 puntos | 58,43 puntos | Brecha entre confianza y exactitud |
| MMLU-Pro como preguntas de letra estandar | 1,16 puntos por debajo del original | -- | -- |
| MMLU-Pro con lectura de respuesta propia | 0,2951 | 0,1834 | -- |
| Tablero de 4.200 items (seis areas) | 36,36 | 13,87 | Items de tareas publicas de decision en seis areas |

## Requisitos de hardware

- VRAM estimada: el modelo original de 3,46 GB de pesos consume un pico de 5.113 MiB de GPU en una RTX 5090. Esta variante GGUF reduce el consumo segun la cuantizacion elegida (tamaños concretos en la seccion de archivos del repo, no detallados en la informacion disponible).
- GPU recomendadas: RTX 5090 para el rendimiento de referencia (mediana de 27,6 ms por peticion con un cliente, p95 de 88,7 ms). Cualquier GPU consumer con al menos ~6 GB de VRAM deberia poder ejecutar cuantizaciones de 8 bits o inferiores en llama.cpp, aunque no hay cifras publicadas para otras GPU.
- Cabe en GPU consumer: si, en tarjetas con VRAM suficiente para los pesos cuantizados (no se publican tamanos exactos por cuantizacion).
- Opciones de despliegue: llama.cpp (formato GGUF), y segun los tags, cualquier runtime compatible con GGUF; el modelo card menciona un runtime autonomo publicado junto a los pesos.
- Latencia y throughput: 27,6 ms de mediana por request en una RTX 5090 (un cliente a la vez), con p95 de 88,7 ms. No hay cifras de throughput agregado publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nexus-TinyDecision-L-1.7B-v2.0-SystemOne-Jev-GGUF | 1,73B | no disponible | Decision Index 24,89; CLINC150 76,22%; Banking77 66,98% | LFM Open License v1.0 (comercial bajo 10M USD de ingresos) | Hugging Face, GGUF |
| Nexus SmallDecision 26B A4B | no disponible (MoE) | no disponible | Decision Index 53,54 | no disponible | release del mismo autor |
| LiquidAI/LFM3-1.7B (modelo base) | 1,7B | no disponible | Decision Index 4,78; CLINC150 7,60%; Banking77 6,10% | LFM Open | Hugging Face |
| Modelos de clasificacion tipo encoder (p. ej. BERT) | ~110M-350M | 512 tokens tipicos | no disponible | segun modelo | amplia |

## Limitaciones y advertencias

- Solo ingles declarado en la model card; no hay datos de rendimiento en otros idiomas.
- La longitud de contexto no se publica; no hay garantias sobre textos largos.
- Aunque se entrena con opciones en orden rotado y claves renombradas, la model card admite explicitamente que el modelo "no lo consigue del todo": hay preguntas cuya respuesta aun cambia segun la posicion o la clave.
- Las evaluaciones de intencion y sentimiento usan items no vistos, pero el entrenamiento incluia otro texto de intencion y sentimiento, por lo que no miden la generalizacion a tareas nuevas.
- El fine-tune degrada la generacion libre de texto (la model card remite a una tabla de "Free generation" con el coste, no incluida); el modelo no debe usarse como chat generativo.
- Riesgo de alucinacion no aplica en el mismo sentido que en un LLM generativo, pero la calibracion no es perfecta (ECE de 6,92 en CLINC150 y 14,04 en Banking77): conviene fijar umbrales de confianza en produccion.
- Licencia LFM Open License v1.0: el uso comercial es gratuito solo para empresas con menos de 10 millones de USD de ingresos anuales; por encima se requiere licencia adicional. La etiqueta del Hub es "other".
- Al ser una cuantizacion GGUF, la precision puede degradarse respecto al modelo en safetensors; no se publican evaluaciones especificas por cuantizacion.
- La moderacion de contenido en tiempo real puede verse afectada por sesgos de los datasets de entrenamiento (Super-NaturalInstructions, MASSIVE, MultiDoGO, Cosmos QA, HealthVer), no evaluados en la informacion disponible.

## Enlaces

- Hugging Face (este repositorio GGUF): https://huggingface.co/nexus-syntegra/Nexus-TinyDecision-L-1.7B-v2.0-SystemOne-Jev-GGUF
- Modelo base en Hugging Face: https://huggingface.co/nexus-syntegra/Nexus-TinyDecision-L-1.7B-v2.0-SystemOne-Jev
- Modelo original del que parte el ajuste: https://huggingface.co/LiquidAI/LFM3-1.7B
- Los resultados de busqueda web para "Nexus" no contienen informacion relevante sobre este modelo (devuelven Nexus Mods, la revista francesa Nexus y la enciclopedia Wikipedia).
