# rusting-studio/KazeT-10m-A7.6M

## Resumen

SparkV1:10M-A7M (publicado en el Hub como `rusting-studio/KazeT-10m-A7.6M`) es un modelo de lenguaje conversacional en inglés de escala muy reducida, desarrollado por RustingStudio dentro de su gama ligera "Spark". Se entrenó desde cero en una única RTX 3060 de 12 GB y combina una columna transformer de unos 9,21 M de parámetros con 16,79 M de valores aprendidos en tablas n-gram, lo que da un total de unos 26 M de parámetros almacenados (coincidente con los 25.991.608 parámetros reportados por los metadatos del Hub).

Su interés técnico está en la arquitectura: incorpora un "mixture of recursions" (dos de los seis bloques pueden ejecutarse hasta tres veces, con compuertas aprendidas por token), un "mixture of experts" con experto compartido y dos de ocho expertos enrutados por token, atención local, atención latente global y estado recurrente, además de memoria n-gram con tablas hash. El resultado es un modelo que, con menos de 10 M de parámetros activos, alcanza un 40,3 % de acierto en un conjunto de 3.000 preguntas de opción múltiple, muy cerca del 42,3 % de GPT-2 124M.

Es relevante porque demuestra hasta dónde se puede llevar el rendimiento de un modelo entrenado con presupuesto de consumo (104,5 PFLOP estimados de cómputo de preentrenamiento, frente a 80.400 PFLOP de Pythia 70M), y porque distribuye pesos GGUF de entre 16,9 MB y 104,5 MB ejecutables en CPU con el runtime propio en Rust, RustingStrata. El checkpoint corresponde al antiguo nombre "Kaze", por lo que el modelo aún puede presentarse como Kaze.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con mixture-of-recursions, mixture-of-experts, atención local, atención latente global, estado recurrente y memoria n-gram con tablas hash |
| Parametros totales | 25.991.608 valores aprendidos según metadatos del Hub; 9,21 M de parámetros transformer y 16,79 M de valores n-gram según la model card |
| Parametros activos | ~6,84 M de pesos transformer por token (contando cada bloque compartido una vez); no disponible el total activo incluyendo n-gram (cada token lee 128 de esos valores) |
| Longitud de contexto | 32.768 posiciones (metadato declarado en los GGUF; el runtime debe soportarlo) |
| Tipos de cuantizacion | F32, F8 (E4M3FN escalado en tensores I8), Q6_K y Q4_K (estos dos con precisión mixta) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (contiene pesos, tokenizador, umbrales de enrutado, tablas n-gram y plantilla de conversación) |

## Arquitectura y entrenamiento

El modelo consta de seis bloques transformer con dos mecanismos de cómputo adaptativo. El mixture of recursions permite que dos bloques concretos se ejecuten hasta tres veces, de modo que las compuertas aprendidas deciden qué tokens continúan por iteraciones adicionales. Dentro de los bloques con bucle se aplica un mixture of experts con un experto compartido y dos de ocho expertos enrutados por token (top-2 de 8). El contexto se procesa mediante una combinación de atención local, atención latente global y estado recurrente, y se complementa con ocho tablas hash que aportan patrones aprendidos de pares y ternas de tokens; cada token consulta 128 entradas. El tokenizador tiene 8.192 entradas.

El entrenamiento se realizó desde cero en una sola RTX 3060 de 12 GB y cubrió 2.280 millones de posiciones de token en 556.201 actualizaciones con ventanas de 512 tokens. Los primeros 500 M de posiciones se repartieron a partes iguales entre código Rust e inglés de FineWeb-Edu; después se mezclaron FineWeb-Edu, Cosmopedia v2 y más código Rust. Para el ajuste conversacional se eliminó la cabeza auxiliar de predicción y se congelaron las tablas n-gram; se entrenó sobre respuestas del asistente, se rankearon respuestas plausibles a preguntas de ciencia y se practicó aritmética y correcciones. El código de entrenamiento está publicado en el repositorio SparkTraining; los conjuntos de datos originales no se distribuyen. No se especifica en la información disponible el uso de RLHF o DPO.

## Capacidades

- Generación de texto en inglés orientada a conversaciones cortas.
- Razonamiento elemental y selección de respuestas en preguntas de opción múltiple de ciencia, sentido común y lectura.
- Resolución de aritmética básica y práctica de correcciones tras el ajuste conversacional.
- Conocimiento de código Rust adquirido durante el preentrenamiento (sin datos de evaluación específicos disponibles).
- Plantilla de conversación incluida dentro del archivo GGUF, lista para uso conversacional con RustingStrata.
- Ejecución en CPU con el runtime propio RustingStrata, sin dependencia de GPU en inferencia.
- No disponible: tool calling, function calling, comportamiento de agente multi-paso, capacidades multimodales (visión o audio) ni modo de razonamiento extendido.

## Casos de uso

- Demos educativas de mecánica de modelos de lenguaje: al ser un modelo de 26 millones de valores y un GGUF de 16,9 MB (Q4_K), permite inspeccionar en clases y talleres cómo se comporta un transformer con recursión adaptativa y memoria n-gram, ejecutándose en CPU con `rustingstrata chat`.
- Prototipado de chatbots de conversación corta en inglés: el modelo tiene plantilla de conversación embebida y una ventana declarada de 32.768 posiciones, suficiente para pruebas de diálogo breve en entornos de desarrollo sin GPU.
- Evaluación de técnicas de eficiencia computacional: sirve como punto de referencia para investigar mixture-of-recursions y routing por token, comparando su coste estimado de preentrenamiento (104,5 PFLOP) con modelos de tamaño similar.
- Respuesta a preguntas enciclopédicas simples en inglés como componente de bajo coste: con un 58,4 % en BoolQ y un 55,2 % en PIQA, puede emplearse en pruebas de ranking de respuestas o como línea base en pipelines de selección de opciones.
- Generación asistida de fragmentos de Rust en entornos muy restringidos de memoria: el modelo se entrenó parcialmente con código Rust y el binario del runtime puede desplegarse donde no hay capacidad para modelos mayores, siempre como sugerencia y no como código de producción sin revisión.
- Validación de runtimes GGUF en Rust: ideal para comprobar soporte de metadatos de contexto de 32.768 posiciones y de formatos F32, F8, Q6_K y Q4_K en RustingStrata o en herramientas compatibles con GGUF.
- Investigación reproducible sobre el efecto de la memoria n-gram: las tablas hash se pueden estudiar de forma aislada, ya que el modelo consulta 128 valores por token y las tablas se congelaron durante el ajuste conversacional.

## Benchmarks y rendimiento

Evaluación propia del autor sobre 3.000 preguntas de opción múltiple (500 por tarea), con prompts zero-shot, mismo runner para todos los modelos y selección de respuesta por mayor probabilidad logarítmica sumada. El azar uniforme promedia 37,5 %.

| Modelo | Parámetros (transformer) | Precisión media | Cómputo de preentrenamiento |
|---|---|---|---|
| SparkV1 Chat | 9,21 M | 40,3 % | 104,5 PFLOP |
| FineWeb 10M Base | 10,10 M | 35,5 % | 12,1 PFLOP |
| Pythia 14M | 14,07 M | 36,4 % | 13.700 PFLOP |
| Pythia 31M | 30,49 M | 38,1 % | 31.700 PFLOP |
| Pythia 70M | 70,43 M | 40,1 % | 80.400 PFLOP |
| GPT-2 | 124,44 M | 42,3 % | no disponible |
| SmolLM2 135M | 134,52 M | 49,3 % | 1.610.000 PFLOP |
| SmolLM2 135M Instruct | 134,52 M | 44,0 % | 1.610.000 PFLOP |
| LFM2-350M | 354,48 M | 40,6 % | 21.300.000 PFLOP |
| Qwen2.5 0.5B Instruct | 494,03 M | 52,4 % | no disponible |

Desglose de SparkV1 por tarea:

| Tarea | Precisión |
|---|---|
| ARC-Easy | 34,2 % |
| OpenBookQA | 18,4 % |
| PIQA | 55,2 % |
| HellaSwag | 24,8 % |
| WinoGrande | 50,8 % |
| BoolQ | 58,4 % |

Notas del autor sobre la validez: Spark vio ejemplos de entrenamiento procedentes de las mismas familias de benchmarks; se filtró solapamiento, pero la exposición previa sigue siendo posible. Además, los desarrolladores inspeccionaron estas muestras públicas y compararon varios checkpoints, por lo que las cifras miden selección de respuesta sobre una muestra familiar y dicen poco sobre chat abierto. Solo OpenBookQA cubre su split de evaluación completo. Las tasas de acierto de las versiones F8, Q6_K y Q4_K no están verificadas.

## Requisitos de hardware

- VRAM para inferencia: 0 GB en GPU si se ejecuta en CPU con RustingStrata; el archivo F32 ocupa 104,5 MB, el F8 26,6 MB, el Q6_K 23,3 MB y el Q4_K 16,9 MB.
- GPU recomendadas: no disponible. El entrenamiento se hizo en una RTX 3060 de 12 GB, pero no se publican requisitos de GPU para inferencia con el runtime RustingStrata.
- Cabe en cualquier GPU de consumo en términos de tamaño de pesos (menos de 105 MB en F32), aunque el runtime documentado es de CPU; no se especifican backend GPU ni requisitos de VRAM adicionales por ventana de contexto.
- Opciones de despliegue: RustingStrata, el runtime propio en Rust del autor (`rustingstrata chat --model SparkV1-10M-A7M-chat-F32.gguf --temp 0`); el formato es GGUF, por lo que otras herramientas compatibles con GGUF podrían cargarlo, si bien la model card solo documenta RustingStrata y exige una compilación que acepte el metadato de 32.768 posiciones de contexto (de lo contrario, compilar desde la rama main del repositorio).
- Latencia y throughput: no disponible. El autor no publica mediciones de latencia ni de tokens por segundo.
- Punto de atención: el checkpoint chat acumula 1.134 descargas y 7 "likes" en el Hub en el momento de la consulta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión media (3.000 preguntas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SparkV1 Chat (este modelo) | 9,21 M transformer + 16,79 M n-gram | 32.768 posiciones | 40,3 % | Apache-2.0 | GGUF en Hugging Face, runtime RustingStrata |
| FineWeb 10M Base | 10,10 M | no disponible | 35,5 % | no disponible en la información | no disponible |
| Pythia 14M | 14,07 M | no disponible | 36,4 % | no disponible en la información | referenciado en la comparativa del autor |
| LFM2-350M | 354,48 M | no disponible | 40,6 % | no disponible en la información | referenciado en la comparativa del autor |
| SmolLM2 135M Instruct | 134,52 M | no disponible | 44,0 % | no disponible en la información | referenciado en la comparativa del autor |
| Qwen2.5 0.5B Instruct | 494,03 M | no disponible | 52,4 % | no disponible en la información | referenciado en la comparativa del autor |

Comparación específica con LFM2-350M: de las 870 preguntas en las que solo uno de los dos acertó, Spark acertó 431 y LFM2 439, una diferencia que el autor considera sin ventaja clara en esta muestra. Frente a FineWeb 10M Base, Spark acertó 144 preguntas más, 94 de ellas en BoolQ, atribuibles a más datos de entrenamiento y al ajuste conversacional.

## Limitaciones y advertencias

- Riesgo alto de alucinación y de respuestas incoherentes en conversación abierta: el tamaño es mínimo y la evaluación se limita a selección de respuestas de opción múltiple, no a generación libre.
- Sesgos conocidos: no se documentan análisis de sesgo; el modelo se entrenó en inglés sobre FineWeb-Edu, Cosmopedia v2 y código Rust, por lo que hereda los sesgos de esas fuentes.
- Idioma: solo inglés. No hay soporte declarado de español ni de otros idiomas.
- Exposición previa a los benchmarks: el autor reconoce que el modelo pudo ver ejemplos de las mismas familias de tareas evaluadas y que inspeccionó las muestras públicas, por lo que las cifras de precisión deben interpretarse como cota superior de rendimiento real.
- Las cuantizaciones F8, Q6_K y Q4_K solo pasaron comprobaciones de conversión y generación; su precisión en los benchmarks no está verificada.
- Nomenclatura inconsistente: el repositorio se llama `KazeT-10m-A7.6M`, la model card dice `SparkV1:10M-A7M` y el modelo puede presentarse como Kaze; conviene no asumir que las cifras de la card corresponden sin verificación a todas las variantes del Hub.
- Compatibilidad de runtime: las versiones antiguas de RustingStrata pueden rechazar el contexto de 32.768 posiciones; la card exige compilar desde la rama main como alternativa.
- Licencia Apache-2.0: permite uso comercial con atribución y conservación del aviso de licencia, pero no hay garantías de idoneidad para producción.
- No apto para producción sin supervisión: no hay soporte documentado de tool calling, agentes, filtros de seguridad ni evaluación de robustez frente a contenido adversario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rusting-studio/KazeT-10m-A7.6M
- Archivo F32: https://huggingface.co/rusting-studio/SparkV1-10M-A7M/resolve/main/SparkV1-10M-A7M-chat-F32.gguf?download=true
- Archivo F8: https://huggingface.co/rusting-studio/SparkV1-10M-A7M/resolve/main/SparkV1-10M-A7M-chat-F8.gguf?download=true
- Archivo Q6_K: https://huggingface.co/rusting-studio/SparkV1-10M-A7M/resolve/main/SparkV1-10M-A7M-chat-Q6_K.gguf?download=true
- Archivo Q4_K: https://huggingface.co/rusting-studio/SparkV1-10M-A7M/resolve/main/SparkV1-10M-A7M-chat-Q4_K.gguf?download=true
- Repositorio del runtime RustingStrata: https://github.com/RustingStudio/RustingStrata
- Repositorio de entrenamiento SparkTraining: https://github.com/RustingStudio/SparkTraining
- Guía de entrenamiento de la variante 10M: https://github.com/RustingStudio/SparkTraining/tree/main/models/spark-v1-10m
- Referencia arXiv citada en los tags del Hub (arxiv:2001.08361): https://arxiv.org/abs/2001.08361
