# rusting-studio/SparkV1.1-50M-A36M

## Resumen

SparkV1.1-50M-A36M es un modelo de lenguaje pequeno (50,37 M de parametros de transformer, 36,18 M activos por token) desarrollado por rusting-studio y orientado a generacion de texto en ingles, con foco en conversacion cotidiana, conocimiento general y razonamiento sencillo. Su propuesta tecnica combina un router de profundidad que permite que algunos tokens repitan los cuatro bloques centrales de la red (mixture of recursions), expertos enrutados tipo MoE (uno compartido y dos de ocho por token activo) y una tabla de memoria de n-gramas separada con 33,56 M de valores aprendidos para secuencias de dos y tres tokens.

El modelo se entrena en una unica RTX 3060, lo que lo convierte en un caso de estudio sobre cuanto puede aprender un modelo muy pequeno al reutilizar capas. En el momento de la publicacion de esta ficha, la model card indica que el entrenamiento esta en curso: los pesos y los resultados finales de benchmarks estan pendientes. El repositorio de Hugging Face ocupa 0,0 GB, por lo que no hay artefactos descargables.

Su relevancia actual es principalmente experimental: documenta una arquitectura hibrida poco comun (recursion condicionada por token + MoE + memoria n-gram) en un rango de parametros donde dominan los transformers densos convencionales, y publica el codigo de entrenamiento en Rust.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mixture of recursions (router de profundidad) y mixture of experts, mas tabla de memoria de n-gramas |
| Parametros totales | 50,37 M (transformer); 33,56 M adicionales en la tabla de memoria de n-gramas |
| Parametros activos | 36,18 M por token (contando cada bloque fisico una vez) |
| Longitud de contexto | Entrenamiento con secuencias de hasta 2.048 tokens; recall probado por separado a 4K y 8K (sin verificar) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | No disponible (pesos pendientes de publicacion) |

## Arquitectura y entrenamiento

Cada token atraviesa diez bloques: tres bloques de entrada, cuatro bloques compartidos y tres bloques de salida. Un router de profundidad decide que tokens vuelven a pasar por los cuatro bloques centrales, de modo que la repeticion anade computo sin anadir pesos nuevos. Dentro de cada bloque compartido, cada token activo se procesa con un experto compartido y dos de ocho expertos enrutados. Ademas, una tabla de lookup independiente almacena 33,56 M de valores aprendidos para secuencias de dos y tres tokens; esos valores ocupan almacenamiento pero no se cuentan en las cifras del nombre del modelo.

El entrenamiento actual tiene como objetivo 100 M de tokens adicionales procedentes de lecciones sinteticas, problemas resueltos, historias y conversaciones generadas con DeepSeek V4.1 Flash. El pipeline de filtrado descarta repeticiones, conversaciones mal formadas, algunos errores aritmeticos y solapamiento con el material de evaluacion, aunque la propia model card advierte de que pueden pasar errores factuales. La etapa actual entrena con secuencias de hasta 2.048 tokens y limita a dos el numero de pasadas por los bloques compartidos; el piloto original de 50 M permitia tres pasadas.

La evaluacion prevista cubre ARC, OpenBookQA, PIQA, HellaSwag, WinoGrande y BoolQ con 500 preguntas cada uno, puntuando cada respuesta por la suma de log-probabilidades, sin demostraciones ni razonamiento generado. Tambien se comprueban la capacidad de recordar correcciones, seguir cambios de tema y completar peticiones de escritura. El codigo de entrenamiento publico, en Rust, corresponde al piloto original de 50 M bajo su nombre anterior.

## Capacidades

- Generacion de texto en ingles orientada a chat conversacional.
- Conocimiento general de nivel basico y razonamiento simple.
- Memoria de n-gramas para secuencias de dos y tres tokens, integrada como tabla de lookup.
- Reutilizacion condicional de capas mediante router de profundidad (hasta dos pasadas por los bloques centrales).
- Enrutado disperso tipo MoE con un experto compartido y dos de ocho expertos activos por token.
- Seguimiento de cambios de tema y recuerdo de correcciones: incluido en el plan de evaluacion, sin resultados publicados.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Vision, audio o modo de razonamiento explicito: no disponible.

## Casos de uso

- Chat conversacional ligero en ingles: el modelo esta disenado para conversacion cotidiana con secuencias de hasta 2.048 tokens, adecuado para asistentes de proposito general en entornos con recursos muy limitados.
- Prototipado de arquitecturas hibridas: sirve como banco de pruebas reproducible para investigar mixture of recursions y MoE en modelos de menos de 100 M de parametros, con codigo de entrenamiento en Rust disponible.
- Educacion e investigacion: permite estudiar en una unica RTX 3060 el efecto de repetir capas compartidas y de anadir una tabla de memoria n-gram sobre el rendimiento en tareas de sentido comun (ARC, PIQA, HellaSwag, WinoGrande).
- Experimentos de evaluacion por log-probabilidad: su plan de evaluacion sin generacion de razonamiento lo hace util como referencia para comparar metodos de scoring en modelos pequenos.
- Despliegue en entornos embebidos o CPU: con 36,18 M de parametros activos y una tabla de 33,56 M de valores, el coste de inferencia es muy bajo, aunque los pesos aun no estan publicados.
- Generacion de texto de bajo coste para tareas acotadas: completar peticiones de escritura sencillas o generar borradores cortos en ingles, siempre que se valide la calidad tras la publicacion de los pesos.
- Filtrado y generacion de datos sinteticos a pequena escala: el propio autor usa un modelo mayor (DeepSeek V4.1 Flash) para generar el corpus; Spark podria emplearse en tareas de generacion masiva de bajo coste una vez evaluado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados finales estan pendientes y describe unicamente el plan de evaluacion: ARC, OpenBookQA, PIQA, HellaSwag, WinoGrande y BoolQ con 500 preguntas cada uno, puntuadas por suma de log-probabilidades sin demostraciones ni razonamiento generado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 50,37 M de parametros de transformer, en FP16 el peso ronda los 100 MB; en cuantizacion de 8 bits, unos 50 MB; en 4 bits, unos 25 MB. A ello hay que sumar la tabla de n-gramas de 33,56 M de valores, cuyo coste depende del tipo de dato almacenado (no especificado).
- GPU recomendadas: el entrenamiento se realiza en una unica RTX 3060, por lo que la inferencia cabe holgadamente en esa y en GPUs consumer muy inferiores.
- Cabe en GPU consumer: si, incluida cualquier GPU con mas de 1 GB de VRAM; tambien es viable en CPU.
- Opciones de despliegue: no disponible. No hay pesos publicados ni confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SparkV1.1-50M-A36M | 50,37 M (36,18 M activos) + 33,56 M en tabla n-gram | 2.048 en entrenamiento | Transformer + mixture of recursions + MoE + memoria n-gram | No disponible | Pesos pendientes |
| SparkV1-10M-A7M | 10 M (7 M activos, segun el nombre) | No disponible | No disponible | No disponible | Publicado por el mismo autor |
| Alternativas densas de ~50 M | No disponible | No disponible | Transformer denso | No disponible | No disponible |

No se dispone de datos de rendimiento de ninguno de los modelos citados, por lo que la comparativa se limita a parametros y disponibilidad.

## Limitaciones y advertencias

- Pesos no publicados: el repositorio ocupa 0,0 GB y la model card indica que el entrenamiento esta en curso; no es posible ejecutar el modelo.
- Sin resultados de benchmarks: no hay evidencia publicada de calidad en las tareas de evaluacion previstas.
- Solo ingles: el modelo no soporta otros idiomas.
- Contexto limitado: el entrenamiento usa secuencias de hasta 2.048 tokens; el rendimiento a 4K y 8K no esta verificado.
- Riesgo de alucinacion: el filtrado del corpus sintetico no elimina errores factuales, segun reconoce la propia model card.
- Datos generados por un modelo mayor (DeepSeek V4.1 Flash): el corpus sintetico puede heredar sesgos y errores del generador.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido.
- Coste de almacenamiento adicional: la tabla de n-gramas anade 33,56 M de valores que no aparecen en el nombre del modelo pero si ocupan memoria.
- Proyecto de investigacion con 0 descargas y 0 likes en Hugging Face: no hay validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rusting-studio/SparkV1.1-50M-A36M
- Coleccion Spark: https://huggingface.co/collections/rusting-studio/spark-6b28800501d5d03b9c0bb579
- SparkV1 10M: https://huggingface.co/rusting-studio/SparkV1-10M-A7M
- Codigo de entrenamiento (KazeTraining, Rust): https://github.com/RustingStudio/KazeTraining/tree/main/models/kaze-t1-50m
