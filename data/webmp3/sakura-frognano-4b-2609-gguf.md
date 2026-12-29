# webmp3/Sakura-FrogNano-4B-2609-GGUF

## Resumen
Sakura-FrogNano-4B-2609-GGUF es una recopilación de dos archivos GGUF de distinto tamaño generados a partir de pesos BF16 del modelo FrogNano-4B-2609 de Microsoft, un modelo multimodal compacto de arquitectura Qwen3.5 con licencia MIT, soporte de tool calling y capas de predicción multi-token. La cuantización es obra de la comunidad, bajo el usuario webmp3, y no constituye una publicación oficial de Microsoft. El repositorio aloja dos distribuciones: una de 1,89 GiB (3,73 bpw) orientada a presupuestos de memoria muy ajustados y otra de 2,33 GiB (4,60 bpw) más cercana al original en BF16.

La relevancia de esta ficha radica en que reduce un modelo multimodal de 4.326.350.848 parámetros a menos de 2,5 GiB sin salirse del estándar llama.cpp, lo que permite ejecutarlo en equipos con poca VRAM o memoria unificada. El proceso combina cuantización con matriz de importancia y una asignación exacta de tipos por matriz mediante un problema de mochila en bytes, protegiendo capas iniciales y finales, proyecciones down, embeddings y capas de predicción multi-token.

El autor advierte explícitamente de que no se han ejecutado benchmarks downstream para los archivos actuales y de que no se emite ninguna afirmación de calidad por tarea; el archivo pequeño incurre en una pérdida de calidad visible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 compacta, multimodal (pipeline image-text-to-text) |
| Parámetros totales | 4.326.350.848 |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | IQ3_S, Q3_K, Q4_K, Q8_0, IQ4_XS, IQ3_XXS, Q5_K (archivo de 1,89 GiB); IQ4_XS, Q5_K, Q8_0 (archivo de 2,33 GiB) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |
| Archivo pequeño | Sakura-FrogNano-4B-2609-1.89GiB.gguf: 1,89 GiB, 3,73 bpw |
| Archivo grande | Sakura-FrogNano-4B-2609-2.33GiB.gguf: 2,33 GiB, 4,60 bpw |
| Tamaño del repositorio | 12,1 GB |
| Modelo base | microsoft/FrogNano-4B-2609 |
| Precisión original | BF16 |

## Arquitectura y entrenamiento
La ficha del modelo base corresponde a FrogNano-4B-2609 de Microsoft, descrito por el autor de la cuantización como un modelo multimodal compacto de arquitectura Qwen3.5 con soporte de tool calling y capas de predicción multi-token (multi-token prediction). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. Tampoco se detalla el mecanismo multimodal concreto ni la ventana de contexto.

El proceso de cuantización documentado parte de un GGUF BF16 y de una matriz de importancia proporcionados por bartowski. Para cada matriz grande se cuantizó una vez con cada tipo candidato (Q2_K, IQ2_S, IQ3_XXS, IQ3_S, Q3_K, IQ4_XS, Q4_K, Q5_K, Q6_K y Q8_0) mediante `llama-quantize`, estimando el error por matriz con ponderación por importancia y protección manual de las primeras y últimas capas, las proyecciones down y los embeddings. Después, una asignación exacta de presupuesto (problema de mochila de opción múltiple sobre bytes) eligió un tipo por matriz para cada tamaño objetivo, ensamblando el modelo final a partir de los tensores almacenados sin recuantizar. Las normas, los tensores pequeños y las capas de predicción multi-token permanecen en alta precisión; no se publican las elecciones por tensor.

## Capacidades
- Generación de texto y conversación multiturno: la etiqueta `conversational` aparece en los metadatos del repositorio.
- Capacidad multimodal de entrada imagen-texto: el pipeline declarado es `image-text-to-text`.
- Tool calling y function calling: el modelo base incorpora soporte explícito según la información del repositorio.
- Predicción multi-token: las capas MTP se conservan en alta precisión en la cuantización.
- Ejecución en llama.cpp estándar: todos los tipos ggml empleados son nativos de llama.cpp, lo que permite usar el ecosistema estándar sin parches.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` está presente en los metadatos del Hub.
- Capacidades de razonamiento paso a paso, matemáticas, código o thinking mode: no disponible en la información proporcionada.

## Casos de uso
- Asistente conversacional en memoria unificada: con 4,33 mil millones de parámetros y archivos de 1,89 o 2,33 GiB, el modelo puede cargarse en portátiles con CPU y GPU integrada mediante llama.cpp, útil para prototipos de chatbot local sin presupuesto de VRAM dedicada.
- Procesamiento de imagen y texto en el borde: el pipeline `image-text-to-text` permite construir herramientas de descripción de imágenes, extracción de información de capturas o resúmenes de documentos escaneados ejecutándose íntegramente en local.
- Automatización con tool calling: el soporte nativo de function calling en el modelo base permite integrar el modelo en agentes ligeros que consultan APIs, con la salvedad de que no hay evaluación publicada de fiabilidad.
- Evaluación de técnicas de cuantización: la rica mezcla de tipos por archivo (hasta siete tipos distintos en el archivo pequeño) convierte este repositorio en un caso práctico para estudiar el compromiso bpw-calidad en modelos multimodales bajo licencia pormissiva.
- Distribución offline y entornos air-gapped: al tratarse de un único archivo GGUF de pocos gigabytes, se puede empaquetar en imágenes de contenedor o medios extraíbles para despliegues sin acceso a internet.
- Prototipado en pipelines de CI: el archivo de 1,89 GiB permite incluir una prueba de humo de un modelo multimodal en flujos de integración continua con recursos compartidos.
- Pruebas comparativas de decodificación especulativa: la presencia de capas MTP en alta precisión permite experimentar con este tipo de decodificación en llama.cpp, aunque no se documentan tasas de aceleración.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor advierte que no se ejecutaron benchmarks downstream para los archivos actualmente publicados y que no se emite ninguna afirmación de calidad por tarea. Las tablas de calidad que el repositorio mostraba anteriormente pertenecían a archivos sustituidos el 4 de octubre de 2026.

## Requisitos de hardware
- VRAM estimada: alrededor de 2,0 GiB para el archivo de 1,89 GiB y unos 2,5 GiB para el de 2,33 GiB, sin contar el espacio de la caché KV ni los tensores temporales; la ventana de contexto no se ha publicado, por lo que la reserva adicional depende de su configuración.
- GPU de consumo: ambos archivos caben holgadamente en GPUs de consumo con al menos 4 GB de VRAM (por ejemplo, tarjetas de gama entrada como GTX 1650 de 4 GB o RTX 3050 de 6/8 GB); con GPU integrada o memoria unificada (Apple Silicon desde 8 GB) también deberían cargar.
- GPU de centro de datos: A100, H100 o L40S pueden ejecutarlo sobradamente, aunque son desproporcionadas para este tamaño salvo que se requiera baja latencia o muchas peticiones concurrentes.
- Despliegue: llama.cpp (formato GGUF nativo); herramientas compatibles como Ollama o servidores basados en llama.cpp; vLLM y TGI no se mencionan en la información disponible como soportados para GGUF multimodales.
- Latencia y throughput: no disponible; no se ofrece información de tokens por segundo ni de tiempos de primera token.
- CPU pura: los archivos de menos de 3 GiB son aptos para inferencia en CPU, pero sin datos de rendimiento publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Sakura-FrogNano-4B-2609 (archivo 1,89 GiB) | 4,33 M | No disponible | GGUF | MIT | 3,73 bpw, pérdida de calidad visible |
| Sakura-FrogNano-4B-2609 (archivo 2,33 GiB) | 4,33 M | No disponible | GGUF | MIT | 4,60 bpw, más cercano al BF16 |
| bartowski/FrogNano-4B-2609-GGUF | 4,33 M | No disponible | GGUF | MIT | Cuantizaciones estándar del mismo base; fuente del BF16 y de la matriz de importancia |
| microsoft/FrogNano-4B-2609 | 4,33 M | No disponible | BF16 | MIT | Modelo original sin cuantizar |

La tabla se limita al propio linaje del modelo porque la información proporcionada no describe alternativas externas de la misma categoría.

## Limitaciones y advertencias
- No hay benchmarks downstream ni mediciones de calidad para los dos archivos actuales; la calidad de tarea es desconocida.
- La cuantización degrada la calidad de forma inevitable, y el archivo de 3,73 bpw incurre en una pérdida visible según el propio autor.
- La ventana de contexto, los idiomas soportados y la composición del dataset de entrenamiento no se han publicado en la información disponible.
- El autor no publica las elecciones por tensor empleadas en la asignación, lo que complica la reproducibilidad exacta de los archivos.
- Es una cuantización comunitaria bajo el usuario webmp3, no una versión oficial de Microsoft; el soporte y las garantías dependen de la comunidad.
- La licencia MIT del modelo base se incluye como archivo `LICENSE`, pero conviene verificar las restricciones específicas de los archivos de la arquitectura Qwen3.5 y de los datos de entrenamiento subyacentes antes de uso comercial en producción.
- La etiqueta de idiomas no está presente en el Hub y la model card indica idiomas no disponibles; no debe asumirse cobertura multilingüe sin prueba empírica.
- Riesgo de alucinación inherente a modelos de ~4B: no se dispone de evaluación de factualidad ni de sesgos.
- En entornos de producción con requisitos de latencia, el uso de GGUF con llama.cpp limita opciones de batching y paralelización frente a motores dedicados de centro de datos.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-FrogNano-4B-2609-GGUF
- Colección Sakura: https://huggingface.co/collections/webmp3/sakura-6aba73f6376c82b665cf2ea2
- Modelo base: https://huggingface.co/microsoft/FrogNano-4B-2609
- Cuantización de referencia (BF16 GGUF e importance matrix): https://huggingface.co/bartowski/FrogNano-4B-2609-GGUF
- Proyecto llama.cpp: https://github.com/ggml-org/llama.cpp
