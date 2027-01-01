# nexus-syntegra/Muse-Glimmer-1.5-30B-DoomQuant-GGUF

## Resumen

Muse Glimmer 1.5 30B DoomQuant GGUF es una familia de cuantizaciones GGUF del modelo multimodal Muse Glimmer 1.5 30B, desarrollado por meta-models y redistribuido por nexus-syntegra bajo el método de cuantización propietario DoomQuant. El modelo base es un transformer multimodal de tipo image-text-to-text con 29.776.626.688 parámetros (27,85 mil millones según los metadatos del Hub) y una ventana de contexto de 1.048.576 tokens, lo que le permite procesar documentos e imágenes de gran extensión en una sola pasada.

La propuesta de esta publicación no es el modelo en sí, sino la familia de ficheros cuantizados que lo hacen ejecutable en hardware de consumo: el fichero recomendado, `DQ-Q4_K_M`, ocupa 16,93 GB frente a los 59,55 GB de los pesos originales, una reducción del 72%, y requiere 17,63 GB de memoria con 8K de contexto, por lo que cabe en una GPU de 24 GB. El autor estima que conserva en torno al 99% de la puntuación del original en pruebas de matemáticas, código, seguimiento de instrucciones, uso de herramientas y conocimiento general, aunque esa cifra es una estimación derivada de mediciones de deriva y no de benchmarks ejecutados sobre estos ficheros.

Su relevancia actual radica en que ofrece capacidades de razonamiento, tool calling y visión en un formato estándar GGUF compatible con llama.cpp, Ollama y LM Studio, sin necesidad de instalar componentes adicionales, con un contexto de un millón de tokens poco habitual en modelos de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); no se detalla la variante interna |
| Parametros totales | 29.776.626.688 (modelo original); 27.854.794.240 según metadatos del Hub |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | GGUF: DQ-IQ3_XXS, DQ-Q3_K_M, DQ-IQ4_XS, DQ-Q4_K_M, DQ-Q5_K_M, DQ-Q6_K (6 variantes) |
| Idiomas soportados | Inglés (probado en inglés; el autor original no lista idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

Datos adicionales de los ficheros publicados:

| Version | Tamano de descarga | Memoria con 8K de contexto | Memoria con 32K de contexto |
|---|---:|---:|---:|
| DQ-IQ3_XXS | No disponible | No disponible | No disponible |
| DQ-Q3_K_M | No disponible | No disponible | No disponible |
| DQ-IQ4_XS | 15,34 GB | No disponible | No disponible |
| DQ-Q4_K_M | 16,93 GB | 17,63 GB | 18,00 GB |
| DQ-Q5_K_M | No disponible | No disponible | No disponible |
| DQ-Q6_K | No disponible | No disponible | No disponible |

## Arquitectura y entrenamiento

La información disponible no describe en detalle la arquitectura interna del modelo base: se indica únicamente que es un modelo multimodal de tipo image-text-to-text, con soporte de chat, lectura de imágenes, llamada a herramientas y razonamiento previo a la respuesta (etiquetas think). El contexto máximo es de 1.048.576 tokens y el modelo base pertenece a meta-models bajo el identificador `meta-models/Muse-Glimmer-1.5-30B`.

Tampoco se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. Respecto al proceso de cuantización, DoomQuant se presenta como un método que prioriza la calidad sobre el tamaño: cada versión se calcula específicamente para el modelo y para el runtime que lo ejecuta, y se valida con texto no visto durante el proceso. El autor mide la "deriva" (drift) de cada versión frente al original, con valores de 7,55 para DQ-Q4_K_M y 0 para el modelo original, y estima la retención de rendimiento a partir de un estudio sobre 142 copias cuantizadas de 10 modelos de entre 1,9 y 35 mil millones de parámetros, con una validación cruzada de 142 de 142 aciertos y un error medio del 1,2% de la puntuación del original. Todos los ficheros se cargaron y probaron sobre 161.626 tokens de texto no utilizado en su creación.

## Capacidades

- Generación de texto conversacional multiturno en inglés.
- Razonamiento previo a la respuesta mediante etiquetas think (modo de pensamiento).
- Lectura e interpretación de imágenes (entrada image-text-to-text).
- Tool calling y function calling, según los tags del repositorio.
- Razonamiento multi-paso orientado a agentes.
- Razonamiento matemático y generación de código, según el conjunto de pruebas que el autor menciona (matemáticas, código, seguimiento de instrucciones, uso de herramientas y conocimiento general).
- Capacidad de manejar entradas muy extensas gracias a la ventana de 1.048.576 tokens.
- Multilingüismo: no acreditado; solo se ha probado en inglés.

## Casos de uso

- Análisis de documentos extensos con imágenes: el modelo puede ingerir informes, contratos o artículos con figuras y tablas en una única ventana de 1.048.576 tokens, sin necesidad de trocear el contenido ni de recuperación externa, lo que evita pérdidas de contexto entre fragmentos.
- Asistencia de código con llamada a herramientas: al soportar tool calling, puede integrarse en un IDE o en un pipeline de CI/CD como agente que consulta documentación, ejecuta linters y propone parches, con razonamiento previo mediante etiquetas think antes de emitir la respuesta.
- Extracción estructurada de información de capturas y formularios: la entrada multimodal permite procesar imágenes de tickets, formularios o paneles de control y devolver campos estructurados en JSON.
- Atención al cliente automatizada: con contexto de un millón de tokens puede mantener el histórico completo de una conversación multi-turno junto con el manual de producto, reduciendo las alucinaciones derivadas de resúmenes intermedios.
- Agentes autónomos de navegación o escritorio: combina visión, tool calling y razonamiento multi-paso para interpretar capturas de pantalla y accionar APIs o herramientas de forma secuencial.
- Despliegue en estaciones de trabajo sin GPU de datacenter: al ser GGUF estándar, se ejecuta en llama.cpp, Ollama o LM Studio sobre macOS con Apple Silicon, GPU AMD o Intel, o incluso solo con CPU, lo que permite prototipado local sin infraestructura en la nube.
- Evaluación y comparación de cuantizaciones: útil para equipos que quieran medir la pérdida de calidad de distintas cuantizaciones sobre su propio corpus, aprovechando que se ofrecen seis variantes y métricas públicas de deriva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que las cifras de retención son estimaciones derivadas de mediciones de deriva y que "medidas reales reemplazarán esta estimación" cuando se ejecuten las pruebas.

Los únicos datos numéricos publicados son de fidelidad y rendimiento de inferencia:

| Metrica | DQ-Q4_K_M | Original |
|---|---:|---:|
| Descarga | 16,93 GB | 59,55 GB |
| Memoria con 8K de contexto | 17,63 GB | No medido |
| Memoria con 32K de contexto | 18,00 GB | No medido |
| Misma siguiente palabra, de 100 | 97,7 | 100 |
| Deriva (drift) | 7,55 | 0 |
| Generacion, 1 chat (tokens/s) | 78 | No medido |
| Generacion, 32 chats simultaneos, total (tokens/s) | 644 | No medido |
| Bits por parametro (media) | 4,86 | 16 |
| Contexto (tokens) | 1.048.576 | 1.048.576 |

Estimaciones de retención de puntuación declaradas por el autor:

| Version | Retencion esperada | Rango mas probable |
|---|---:|---:|
| DQ-IQ3_XXS | ~99% | 95% - 100% |
| DQ-Q3_K_M | ~99% | 97% - 100% |
| DQ-IQ4_XS | ~99% | 97% - 100% |
| DQ-Q4_K_M | ~99% | 97% - 100% |
| DQ-Q5_K_M | ~99% | 97% - 100% |
| DQ-Q6_K | ~99% | 97% - 100% |

## Requisitos de hardware

- VRAM para DQ-Q4_K_M: 17,63 GB con 8K de contexto y 18,00 GB con 32K de contexto; cabe en GPU de 24 GB (RTX 3090, RTX 4090, RTX 5090).
- VRAM para DQ-IQ4_XS: 15,34 GB de descarga; se deduce que puede fit en GPU de 16 GB, aunque el dato de memoria en ejecución no está publicado.
- Resto de variantes (DQ-IQ3_XXS, DQ-Q3_K_M, DQ-Q5_K_M, DQ-Q6_K): tamaños y requisitos de memoria no disponibles en la información proporcionada.
- GPU recomendadas: el autor solo reporta mediciones en una NVIDIA GeForce RTX 5090; no publica datos para A100, H100 u otras.
- Compatibilidad con hardware de consumo: sí, según el autor, en equipos con GPU NVIDIA, AMD o Intel, en Mac con Apple Silicon y en equipos sin GPU dedicada.
- Runtimes de despliegue: llama.cpp, LM Studio y Ollama; el modelo declara compatibilidad con endpoints y con cualquier aplicación que acepte GGUF.
- Rendimiento: 78 tokens/s en un chat individual y 644 tokens/s totales con 32 chats concurrentes en RTX 5090, con DQ-Q4_K_M.
- Velocidad relativa: el autor reporta una mediana de 102,9% de la velocidad de otros ficheros GGUF de igual tamaño, medida en 9 pares sobre una RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Formato |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B DQ-Q4_K_M | 29,8B (original) | 1.048.576 | Apache 2.0 | Hugging Face (este repo) | GGUF |
| Muse Glimmer 1.5 30B (original) | 29,8B | 1.048.576 | Apache 2.0 | meta-models (Hugging Face) | No disponible (safetensors implícito por cuantizacion) |
| Muse Glimmer 1.5 30B ggml-org Q4_K_M | No disponible | No disponible | No disponible | Hugging Face | GGUF (19,25 GB) |

El autor no publica tablas comparativas con modelos alternativos de otros fabricantes. Las únicas referencias comparativas son los 9 ficheros GGUF publicados por terceros que midió junto a sus sustituciones: DoomQuant queda más cerca del original que 6 de ellos, empatado con 1 y por detrás de 2. Concretamente, DQ-IQ4_XS (15,34 GB) presenta menor deriva que ggml-org Q4_K_M (19,25 GB) con un 20% menos de descarga. No hay modelos comparables adicionales detallados en la información disponible.

## Limitaciones y advertencias

- Las cifras de retención de rendimiento (~99%) son estimaciones derivadas de mediciones de deriva, no resultados de benchmark; el propio autor advierte de que aún no ha ejecutado las pruebas y de que "una sola clase de tarea puede salir mejor o peor".
- El alcance de las pruebas se limita al inglés: el autor original no lista idiomas soportados, por lo que no hay evidencia de calidad en otros idiomas e incluso en inglés las pruebas son parciales.
- No se documentan sesgos conocidos del modelo base ni evaluaciones de seguridad en la información disponible.
- Riesgo de alucinación inherente a modelos de 30B con modo de razonamiento; no se publican tasas de falsos positivos ni comparaciones con sistemas RAG.
- Las capacidades de visión no están evaluadas: no hay benchmarks multimodales publicados para esta cuantización, y el pipeline image-text-to-text conviene validarlo en la tarea concreta antes de llevarlo a producción.
- La licencia Apache 2.0 del modelo base se declara heredada, pero no se especifica en la información proporcionada si el modelo base impone términos adicionales aguas arriba, por lo que conviene verificar la ficha de `meta-models/Muse-Glimmer-1.5-30B` antes de uso comercial.
- La serie DQ se asocia a un método de cuantización propietario cuyos detalles de implementación no se publican; las estimaciones de calidad dependen de la metodología interna del autor.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, de modo que no hay señal de uso de la comunidad ni validación independiente.
- El tamaño total del repositorio es de 104 GB por incluir las seis variantes; descargar solo el fichero necesario.
- No se especifica en la información disponible si el contexto de 1.048.576 tokens es nativo o extendido mediante técnicas de escalado, y la memoria a contextos largos solo está cuantificada hasta 32K.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nexus-syntegra/Muse-Glimmer-1.5-30B-DoomQuant-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Articulo de referencia sobre el metodo: https://arxiv.org/abs/2605.12327
- Segundo articulo de referencia: https://arxiv.org/abs/2606.19558
- Estudio de compromisos de cuantizacion: https://github.com/JAYANSHUBADLANI/llm-quantization-tradeoffs
- Modelo comparado citado: https://huggingface.co/sliedes/Qwen3.5-4B-GGUF
