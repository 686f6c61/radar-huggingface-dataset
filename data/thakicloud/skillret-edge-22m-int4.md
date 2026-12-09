# ThakiCloud/SKILLRET-Edge-22M-int4

## Resumen

SKILLRET-Edge-22M-int4 es un modelo bi-encoder de 22,7 millones de parámetros especializado en recuperación de habilidades (skill retrieval) para agentes de IA. Lo desarrolla ThakiCloud y su función es seleccionar la habilidad adecuada dentro de un catálogo a partir de una petición en lenguaje natural, una tarea crítica en arquitecturas de agentes que orquestan decenas o cientos de herramientas. Es un destilado del modelo docente ThakiCloud/SKILLRET-Embedding-0.6B, con una ventana de contexto de 512 tokens y una arquitectura BERT base.

La relevancia de esta variante concreta está en su tamaño: el checkpoint empaquetado ocupa 17,0 MB en cuantización int4 con grupo de 16, lo que permite ejecutarlo en CPU junto al propio agente sin depender de GPU. Según la model card, alcanza un NDCG@10 de 75,14 en el split de test público de ThakiCloud/SKILLRET (4.392 consultas y 6.006 habilidades), apenas 0,12 puntos porcentuales por debajo de la versión fp16 y a un 95,7% del rendimiento del modelo docente.

El modelo está pensado para despliegues on-device y entornos con recursos limitados donde la latencia de recuperación debe ser de milisegundos. La licencia Apache 2.0 facilita su integración en productos comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (bi-encoder, sentence-transformers) |
| Parámetros totales | 22.713.216 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (secuencia de entrenamiento e inferencia) |
| Tipos de cuantización | int4 con grupo de 16 (asimétrica min/max, escalas y zero-points en fp16); también disponible fp16, int8/g16 e int3/g16 en la familia |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (valores de-cuantizados a fp16) y model-int4-g16.bin (payload empaquetado real de 17,012 MB) |

## Arquitectura y entrenamiento

El modelo es un bi-encoder basado en BERT que codifica consultas y descripciones de habilidades en un espacio vectorial compartido, de modo que la similitud coseno entre ambos embeddings ordena las habilidades por relevancia. Se entrenó mediante destilación de conocimiento desde ThakiCloud/SKILLRET-Embedding-0.6B con un peso de destilación (kd_weight) de 0,7, usando una pérdida InfoNCE multi-positivo sobre 1 a 3 habilidades correctas por consulta, 12 épocas y un scheduler coseno. La selección de época se hizo sobre un holdout disjunto de habilidades, sin usar el split de test.

La cuantización es group-wise asimétrica min/max con tamaño de grupo 16, con escalas y zero-points almacenados en fp16, una estructura análoga a los bloques Q4_K/Q8_0 de GGUF. El repositorio incluye tanto los pesos de-cuantizados a fp16 en safetensors (para compatibilidad inmediata con transformers y sentence-transformers) como el payload empaquetado real en model-int4-g16.bin. Es importante señalar que la ruta safetensors ejecuta aritmética en fp32, por lo que las latencias publicadas no corresponden a kernels enteros; el archivo quantization.json documenta el layout por tensor para quien quiera implementar dichos kernels.

## Capacidades

- Generación de embeddings de texto para recuperación semántica (feature-extraction).
- Recuperación de habilidades de agente: mapea una petición en lenguaje natural a la habilidad más adecuada de un catálogo.
- Búsqueda y ranking por similitud coseno con embeddings normalizados.
- Ejecución en CPU con latencias de milisegundos, apta para despliegue on-device.
- Soporte de lotes (batch) para indexar catálogos completos de habilidades.
- Compatible con la librería sentence-transformers y con text-embeddings-inference.
- No soporta tool calling, agentes multi-paso, visión, audio ni modo de razonamiento: es exclusivamente un modelo de representación.

## Casos de uso

- Enrutamiento de herramientas en agentes: dado un catálogo de habilidades o funciones disponibles, el modelo selecciona la más apropiada para cada petición del usuario con una latencia de 3 a 7 ms por consulta en CPU, lo que permite integrarlo en el bucle de decisión del agente sin penalizar la respuesta.
- Asistentes de escritorio y aplicaciones locales: al ocupar 17 MB empaquetados y ejecutarse en CPU, puede embeberse en aplicaciones de escritorio o móviles que necesiten seleccionar acciones sin conexión a servicios en la nube.
- Indexación de catálogos de plugins o skills: con soporte de batch (1,25 ms por elemento en un EPYC 9355), permite precalcular los embeddings de miles de habilidades y mantener un índice vectorial actualizado.
- Filtrado previo en pipelines RAG de agentes: actúa como primera etapa de recuperación para reducir el conjunto de habilidades candidatas antes de un reranker más costoso.
- Servicios de atención al cliente con acciones predefinidas: mapea la intención del usuario a una acción concreta del sistema (por ejemplo, "convertir una hoja de cálculo en un gráfico") a partir de descripciones de habilidades en lenguaje natural.
- Evaluación y monitorización de agentes: permite medir si la habilidad seleccionada coincide con la esperada en pruebas automatizadas, comparando embeddings de la consulta con el catálogo de referencia.
- Despliegue en entornos edge con recursos restringidos: al no requerir GPU, encaja en dispositivos con poca memoria y en contenedores ligeros con text-embeddings-inference.

## Benchmarks y rendimiento

Resultados en el split de test público de ThakiCloud/SKILLRET (4.392 consultas, 6.006 habilidades), métrica NDCG@10:

| Variante | Tamaño en disco | NDCG@10 | Respecto al docente |
|---|---|---|---|
| SKILLRET-Embedding-0.6B (docente) | 1191,6 MB | 78,48 | — |
| fp16 | 45,4 MB | 75,26 ± 0,45 | 95,9% |
| int8 / g16 | 28,4 MB | 75,27 ± 0,45 | 95,9% |
| int4 / g16 (este modelo) | 17,0 MB | 75,14 ± 0,45 | 95,7% |
| int3 / g16 | 14,2 MB | 73,82 ± 0,46 | 94,1% |
| base sin entrenar | 90,9 MB | 50,07 ± 0,58 | 63,8% |

La diferencia entre int4 y fp16 es de 0,12 puntos porcentuales (t pareada de 1,15), no estadísticamente significativa, con una reducción de tamaño de 2,7 veces.

Latencia en CPU con PyTorch, aritmética fp32 y 4 hilos:

| Máquina | Consulta única p50 | Lote de 32 por elemento |
|---|---|---|
| Apple M4 Pro, 4 hilos | 6,5 ms | 5,11 ms |
| AMD EPYC 9355, 4 hilos | 3,1 ms | 1,25 ms |

Como referencia separada y no comparable, el docente de 0,6B exportado a ONNX con pesos INT8 en Apple M4 Pro (ONNX Runtime, hilos por defecto, secuencia 512) presenta p50 de 517,6 ms, p95 de 598,8 ms y p99 de 649,6 ms.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo empaquetado ocupa 17,0 MB y la versión safetensors en fp16, 45,4 MB.
- GPU recomendadas: ninguna imprescindible; cualquier GPU consumer (RTX 4090, RTX 3060) puede ejecutarlo, pero el diseño está orientado a CPU.
- Cabe en cualquier GPU consumer y en CPU de portátil o servidor; el límite práctico es la memoria RAM del sistema, inferior a 100 MB para el modelo.
- Opciones de despliegue: sentence-transformers, transformers, text-embeddings-inference (el repo incluye endpoints_compatible) y, previa implementación de kernels, llama.cpp u ONNX Runtime a partir del payload int4 y de quantization.json.
- Latencia: 3,1 ms p50 por consulta en AMD EPYC 9355 y 6,5 ms en Apple M4 Pro con 4 hilos y fp32; en lote de 32, 1,25 ms y 5,11 ms por elemento respectivamente.
- Throughput: no se publica una cifra agregada de consultas por segundo; puede estimarse a partir de las latencias por elemento en lote.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | NDCG@10 (SKILLRET test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SKILLRET-Edge-22M-int4 | 22,7 M | 512 | 75,14 | Apache 2.0 | Hugging Face |
| SKILLRET-Edge-22M (fp16) | 22,7 M | 512 | 75,26 | Apache 2.0 | Hugging Face |
| SKILLRET-Embedding-0.6B (docente) | 0,6 B | no disponible | 78,48 | no disponible | Hugging Face |
| base sin entrenar (referencia interna) | 22,7 M | 512 | 50,07 | no disponible | no disponible |

No se dispone en la información proporcionada de comparaciones con modelos de recuperación de terceros (por ejemplo, familias de embeddings generalistas); por tanto, la comparativa se limita a las variantes de la propia familia SKILLRET.

## Limitaciones y advertencias

- Solo soporta inglés; las consultas en otros idiomas degradarán la calidad de recuperación.
- Ventana de contexto de 512 tokens, insuficiente para descripciones de habilidades o consultas muy largas.
- Es un modelo de embeddings, no generativo: no produce texto, no razona y no ejecuta llamadas a herramientas por sí mismo.
- El rendimiento está medido en un dominio específico (catálogo de habilidades de ThakiCloud); la generalización a otros catálogos no está documentada.
- La ruta safetensors ejecuta aritmética fp32, no kernels enteros; las ganancias de velocidad de la cuantización int4 solo se materializan si se implementan kernels INT a partir del payload empaquetado, algo no medido por el autor.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de falsos positivos en el ranking cuando las descripciones de habilidades son ambiguas o muy similares entre sí.
- Es imprescindible usar el mismo prefijo de consulta en entrenamiento y evaluación; la model card advierte explícitamente de que codificar consultas con prefijo de instrucción altera los resultados (las consultas deben codificarse sin prefijo, según query_prefix.json).
- La model card incluye correcciones de septiembre y noviembre de 2026 sobre métricas y tamaños publicados anteriormente; conviene citar siempre la versión actual de la tarjeta.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda conservar los avisos de atribución y verificar la licencia del modelo docente base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/SKILLRET-Edge-22M-int4
- Modelo base: https://huggingface.co/ThakiCloud/SKILLRET-Edge-22M
- Blog de ingeniería (inglés): https://thakicloud.com/tech-blog/en/llmops/skillret-small-family-cpu-skill-retrieval/
- Blog de ingeniería (coreano): https://thakicloud.com/tech-blog/ko/llmops/skillret-small-family-cpu-skill-retrieval/
- Dataset: https://huggingface.co/datasets/ThakiCloud/SKILLRET
- Paper de referencia (arXiv 2605.05726): https://arxiv.org/abs/2605.05726
- Paper de referencia (arXiv 2609.16391): https://arxiv.org/abs/2609.16391
