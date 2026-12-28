# reaperdoesntknow/MoA-400M

## Resumen

MoA-400M (también denominado MoA-Metric-LM-400M Convergent) es un modelo de lenguaje causal de aproximadamente 400 millones de parámetros desarrollado por el usuario reaperdoesntknow y publicado en Hugging Face el 21 de septiembre de 2025. Su propuesta principal es sustituir la atención por producto escalar estándar por una atención nativa de métricas (distancias L2, coseno o Mahalanobis diagonal) y un bloque Mixture-of-Architectures (MoA) que combina cuatro cabezas por capa: convolución local, atención multi-cabeza basada en métricas, mezcla de canales y atención multi-query con claves y valores compartidos.

El modelo incorpora BlackHoleRoPE, una variante de RoPE con rotación unitaria en Q/K y amplificación de energía acotada en V, y se ha diseñado explícitamente para entrenar e inferir en CPU en precisión FP32 sobre máquinas con AVX2/AVX-512. La arquitectura resultante es un transformer causal de 12 a 24 capas según la variante, con tamaño oculto de al menos 1024 en la variante de 400 M y una ventana de contexto configurada hasta 2048 tokens, aunque el entrenamiento se centró en longitudes de 512 a 1024 tokens.

Su relevancia radica en el carácter experimental de la atención métrica y de la regularización por desigualdad triangular, orientadas a la investigación sobre sesgos inductivos geométricos, así como en su bajo coste de despliegue en hardware modesto. No obstante, el presupuesto de entrenamiento reportado (cientos de miles de tokens) es muy reducido, lo que limita su uso fuera de entornos de investigación y prototipado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con bloques MoA (Mixture-of-Architectures) y atención nativa de métricas (L2 / coseno / Mahalanobis diagonal), más MetricMQA; 12 a 24 capas según variante |
| Parámetros totales | Aproximadamente 400 M (el recuento exacto depende del vocabulario; ver config.json) |
| Parámetros activos | No aplica (no es MoE; el router MoA mezcla cabezas, no expertos) |
| Longitud de contexto | Entrenado principalmente a 512–1024 tokens; la configuración admite hasta 2048 |
| Tipos de cuantización | No se documentan cuantizaciones específicas; inferencia en FP32, BF16 y FP16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 según la model card (el campo de licencia de Hugging Face aparece como no disponible) |
| Formato de pesos | No disponible (librería transformers; tamaño del repositorio de 3,4 GB) |

## Arquitectura y entrenamiento

La arquitectura reemplaza las puntuaciones por producto escalar con tres familias de distancias: L2 negativa escalada por la raíz de la dimensión del head, coseno normalizado y Mahalanobis diagonal por cabeza. Los logits se escalan con un parámetro aprendible alfa y existe la opción de aplicar una máscara de poda basada en radio. El camino de valores incluye un proyector Up/Down con gating posterior a la atención. La variante MetricMQA comparte una única proyección de K y V entre todas las cabezas de consulta, reduciendo memoria y aumentando el rendimiento.

BlackHoleRoPE aplica rotación de módulo unitario solo a Q y K, preservando las normas, y una amplificación de energía acotada entre energy_min y energy_max a V, opcionalmente modulada por una señal de discrepancia. Sus parámetros se sintetizan a partir de una base de Fourier pequeña, lo que reduce el tamaño de caché y facilita la extrapolación a longitudes no vistas. El router TokenRouter asigna pesos por token mediante softmax sobre las cuatro cabezas, con un sesgo opcional, y las compuertas de características aplican escalas multiplicativas por cabeza en el rango (0, 2). La FFN es HyperFFN, que combina un MLP SwiGLU con SepConv1d y una ruta de bajo rango. Se añade un regularizador de desigualdad triangular que penaliza violaciones sobre tripletas aleatorias para evitar geometrías métricas degeneradas.

El entrenamiento se realizó en CPU con FP32, optimizador AdamW o Adam (beta1 = 0.9, beta2 entre 0.95 y 0.999), programación de LR coseno o warmup lineal y tamaños de lote entre 2 y 4 con secuencias de 512 a 1024 tokens. Los datos citados incluyen HuggingFaceH4/MATH-500 y akoksal/LongForm, así como yzhuang/Agentic-Long-Context-Understanding-QA mencionado en la model card, con presupuestos globales de cientos de miles de tokens. No se documenta uso de RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto causal en inglés y respuestas conversacionales básicas.
- Razonamiento matemático paso a paso, orientado por el conjunto MATH-500.
- Preguntas y respuestas sobre contextos largos y recuperación de información dentro de documentos.
- Mezcla adaptativa por token entre convulación local, atención métrica multi-cabeza, MLP y atención multi-query.
- Compatible con la API estándar de transformers (AutoModelForCausalLM y pipeline de text-generation).
- Inferencia en CPU en FP32 con buen comportamiento en AVX2 y AVX-512, y soporte de BF16 y FP16 en GPU.
- Capacidad multilingüe: no disponible.
- Tool calling y function calling: no disponible.
- Capacidades de agente, visión o audio: no disponibles.

## Casos de uso

- Investigación sobre atención basada en distancias: el modelo permite comparar directamente L2, coseno y Mahalanobis diagonal frente a producto escalar en tareas controladas, gracias a su implementación de las tres métricas por cabeza.
- Experimentos de generalización de longitud: BlackHoleRoPE está pensado para extrapolar más allá de la ventana de entrenamiento, por lo que sirve para medir degradación de calidad entre 512, 1024 y 2048 tokens en entornos de laboratorio.
- Prototipado en portátiles sin GPU: con 400 M de parámetros y entrenamiento en FP32 sobre CPU, es viable ejecutar pruebas y ajustes pequeños en máquinas con AVX2 o AVX-512 sin depender de aceleradores.
- Asistentes compactos de dominio acotado: su tamaño reduce el coste de memoria y latencia, y puede integrarse en aplicaciones de texto con presupuesto de hardware reducido, siempre que se valide la calidad antes de producción.
- Razonamiento matemático elemental: el entrenamiento con MATH-500 lo hace adecuado para prototipos de resolución de problemas aritméticos y algebraicos de varios pasos, con generación muestreada y temperatura controlada.
- Pruebas de lectura de documentos largos: el conjunto Agentic-Long-Context-Understanding-QA apunta a tareas de seguimiento de contexto y recuperación a largo plazo, útil para evaluar hasta qué punto la arquitectura métrica mantiene el contexto.
- Validación de regularizadores geométricos: el penalizador de desigualdad triangular permite estudiar experimentalmente si las métricas aprendidas mantienen propiedades de espacio métrico en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona únicamente un descenso sano de la pérdida durante el entrenamiento a 512 y 1024 tokens, sin cifras concretas ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en FP32 para 400 M de parámetros, unos 0,8 GB en BF16 o FP16 y en torno a 0,4–0,5 GB con cuantización de 8 bits (estimación a partir del número de parámetros; no publicada).
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria para FP32, como GTX 1650 o superiores; RTX 4090, A100 o H100 quedan sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, incluida la mayoría de GPU con 4 GB o más; también en CPU.
- Opciones de despliegue: transformers con accelerate y sentencepiece, y pipeline de text-generation; vLLM, llama.cpp, Ollama o TGI no están documentados para esta arquitectura personalizada y la compatibilidad no está garantizada.
- Latencia y throughput: no disponibles; el autor indica que está optimizado para FP32 en CPU con AVX2 o AVX-512, sin métricas publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoA-400M | ~400 M | 512–1024 en entrenamiento; hasta 2048 en configuración | Transformer causal con atención métrica y bloques MoA | Apache-2.0 | Hugging Face (1.687 descargas, 1 like) |
| SmolLM2-360M | 360 M | No disponible en esta búsqueda | Transformer estándar | No disponible en esta búsqueda | Ampliamente distribuido en Hugging Face |
| Qwen2.5-0.5B | ~490 M | No disponible en esta búsqueda | Transformer estándar | No disponible en esta búsqueda | Ampliamente distribuido en Hugging Face |
| Pythia-410M | 410 M | No disponible en esta búsqueda | Transformer estándar con atención por producto escalar | No disponible en esta búsqueda | EleutherAI, Hugging Face |

La comparación se limita a parámetros y disponibilidad: no hay resultados de benchmarks publicados para MoA-400M que permitan contrastar rendimiento con las alternativas.

## Limitaciones y advertencias

- Presupuesto de entrenamiento muy reducido (cientos de miles de tokens), insuficiente para fiabilidad factual; riesgo alto de alucinación.
- No está destinado a QA factual a escala web ni a aplicaciones críticas para la seguridad, según el propio autor.
- La calidad más allá de 1024 tokens no está validada, aunque la configuración permita 2048.
- La licencia Apache-2.0 aparece en la model card, pero el campo de licencia de Hugging Face figura como no disponible; conviene verificar el fichero LICENSE del repositorio antes de uso comercial.
- Los idiomas soportados no se declaran; no hay garantía de comportamiento multilingüe.
- Al tratarse de una arquitectura personalizada con atención métrica y BlackHoleRoPE, la compatibilidad con herramientas de inferencia optimizadas (vLLM, llama.cpp, TGI) no está garantizada ni documentada.
- El autor advierte de posibles NaN o Inf en muestreo si las máscaras no son aditivas (0/-inf), si no se recortan logits en filas totalmente enmascaradas o si no se define pad_token_id en generate().
- El repositorio tiene 1.687 descargas y 1 like: la comunidad de validación es mínima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/MoA-400M
- Datasets citados: https://huggingface.co/datasets/HuggingFaceH4/MATH-500 , https://huggingface.co/datasets/akoksal/LongForm , https://huggingface.co/datasets/yzhuang/Agentic-Long-Context-Understanding-QA
- Paper, blog, repositorio de código y demos: no disponibles en la información proporcionada.
