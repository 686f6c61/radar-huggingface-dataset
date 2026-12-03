# Shadow6m/Qwen3-4B-Thinking-2507

## Resumen

Qwen3-4B-Thinking-2507 es un modelo de lenguaje causal de 4.022 millones de parámetros (3.6B sin contar embeddings) desarrollado por el equipo Qwen de Alibaba. Se trata de una actualización del Qwen3-4B original centrada en escalar la capacidad de razonamiento: mejora la profundidad y calidad del pensamiento en tareas de lógica, matemáticas, ciencia, código y benchmarks académicos, además de reforzar el seguimiento de instrucciones, el uso de herramientas y la comprensión de contexto largo.

La arquitectura es un transformer denso de 36 capas con atención GQA (32 cabezas de consulta y 8 de clave-valor) y una ventana de contexto nativa de 262.144 tokens. El modelo funciona exclusivamente en modo pensamiento (thinking): la plantilla de chat incluye por defecto las etiquetas think, por lo que la salida puede contener solo la etiqueta de cierre sin la de apertura. Esto lo orienta a tareas de razonamiento complejo más que a respuestas inmediatas de baja latencia.

La relevancia actual reside en que ofrece capacidades de razonamiento cercanas a modelos mucho mayores (por ejemplo, iguala a Qwen3-30B-A3B Thinking en GPQA con 65.8) en un formato compacto de 4B parámetros, con licencia Apache 2.0 y compatibilidad con los principales motores de inferencia (transformers, vLLM, SGLang, TGI). Esta ficha describe el checkpoint publicado por el usuario Shadow6m en Hugging Face, que replica el modelo oficial de Qwen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con GQA (32 cabezas Q, 8 cabezas KV), 36 capas |
| Parámetros totales | 4.022.468.096 (4.0B); 3.6B sin embeddings |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantización | No disponible en la información proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | No disponible de forma explícita; los benchmarks multilingües (MultiIF, MMLU-ProX, INCLUDE, PolyMATH) sugieren cobertura multilingüe amplia |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 8,1 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 36 capas con atención de consultas agrupadas (GQA), 32 cabezas de consulta y 8 de clave-valor, lo que reduce el coste de memoria de la caché KV frente a atención multi-cabeza completa. Cuenta con 4.0B parámetros totales y 3.6B excluyendo embeddings. La ventana de contexto es de 262.144 tokens de forma nativa, sin necesidad de técnicas de extensión adicionales según la model card.

El entrenamiento combina una fase de preentrenamiento y otra de post-entrenamiento (post-training). La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO; indica únicamente que la versión 2507 escala la capacidad de pensamiento del Qwen3-4B base, mejorando la calidad y profundidad del razonamiento. La innovación principal es el modo de pensamiento obligatorio: la plantilla de chat inyecta automáticamente las etiquetas think, de modo que el modelo genera cadenas de razonamiento largas antes de la respuesta final. La model card advierte que esta versión incrementa la longitud de pensamiento y recomienda su uso en tareas de razonamiento muy complejas.

## Capacidades

- Generación de texto y razonamiento profundo en modo pensamiento (thinking) obligatorio, con cadenas de razonamiento extensas.
- Razonamiento matemático y científico de alto nivel (AIME25, HMMT25, GPQA, SuperGPQA).
- Generación y razonamiento sobre código (LiveCodeBench, CFEval, OJBench).
- Seguimiento de instrucciones y alineación con preferencias humanas (IFEval, Arena-Hard v2, WritingBench).
- Uso de herramientas y function calling (BFCL-v3, TAU1 y TAU2 en dominios retail, airline y telecom).
- Comportamiento agéntico multi-paso en entornos con herramientas.
- Comprensión de contexto largo de hasta 262.144 tokens.
- Capacidades multilingües (MultiIF, MMLU-ProX, INCLUDE, PolyMATH).
- Escritura creativa (Creative Writing v3).
- No soporta modo no-thinking: solo funciona en modo razonamiento.

## Casos de uso

- Resolución de problemas matemáticos y científicos: el modelo puede abordar problemas de competición (AIME25, HMMT25) generando cadenas de razonamiento largas; su puntuación de 81.3 en AIME25 lo hace adecuado para tutoría avanzada o verificación de soluciones.
- Asistentes de código en producción: con 55.2 en LiveCodeBench v6 y soporte de tool calling, puede integrarse en pipelines de CI/CD para revisión de parches, generación de tests y explicación de errores de compilación.
- Agentes autónomos con herramientas: sus resultados en TAU2 (58.0 en airline, 53.5 en retail) permiten construir agentes que consultan APIs, reservan recursos o gestionan flujos multi-paso con contexto largo.
- Análisis de documentos extensos: la ventana de 262.144 tokens permite procesar contratos, informes técnicos o bases de código completas en una sola pasada, resumiendo y razonando sobre el contenido.
- Atención al cliente compleja: el modelo puede gestionar conversaciones multi-turno con historial largo y derivar a herramientas internas mediante function calling, manteniendo coherencia gracias al contexto extendido.
- Evaluación y verificación de razonamiento: útil como modelo juez o generador de justificaciones detalladas en pipelines de evaluación de otros modelos, dado su rendimiento en GPQA y MMLU-Pro.
- Generación de contenido técnico y creativo: con 83.3 en WritingBench y 75.6 en Creative Writing v3, sirve para redactar documentación técnica, artículos divulgativos o narrativa con estructura razonada.

## Benchmarks y rendimiento

Resultados publicados en la model card (comparación con Qwen3-4B Thinking y Qwen3-30B-A3B Thinking):

| Benchmark | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---|---|---|
| MMLU-Pro | 78.5 | 70.4 | 74.0 |
| MMLU-Redux | 89.5 | 83.7 | 86.1 |
| GPQA | 65.8 | 55.9 | 65.8 |
| SuperGPQA | 51.8 | 42.7 | 47.8 |
| AIME25 | 70.9 | 65.6 | 81.3 |
| HMMT25 | 49.8 | 42.1 | 55.5 |
| LiveBench 20241125 | 74.3 | 63.6 | 71.8 |
| LiveCodeBench v6 (25.02-25.05) | 57.4 | 48.4 | 55.2 |
| CFEval | 1940 | 1671 | 1852 |
| OJBench | 20.7 | 16.1 | 17.9 |
| IFEval | 86.5 | 81.9 | 87.4 |
| Arena-Hard v2 | 36.3 | 13.7 | 34.9 |
| Creative Writing v3 | 79.1 | 61.1 | 75.6 |
| WritingBench | 77.0 | 73.5 | 83.3 |
| BFCL-v3 | 69.1 | 65.9 | 71.2 |
| TAU1-Retail | 61.7 | 33.9 | 66.1 |
| TAU1-Airline | 32.0 | 32.0 | 48.0 |
| TAU2-Retail | 34.2 | 38.6 | 53.5 |
| TAU2-Airline | 36.0 | 28.0 | 58.0 |
| TAU2-Telecom | 22.8 | 17.5 | 27.2 |
| MultiIF | 72.2 | 66.3 | 77.3 |
| MMLU-ProX | 73.1 | 61.0 | 64.2 |
| INCLUDE | 71.9 | 61.8 | 64.4 |
| PolyMATH | 46.1 | 40.0 | 46.2 |

Notas de la model card: para tareas muy exigentes (PolyMATH y todas las de razonamiento y código) se usó una longitud de salida de 81.920 tokens; para el resto, 32.768 tokens. Los win rates de Arena-Hard v2 se evaluaron con GPT-4.1.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): aproximadamente 8 GB solo para pesos, más caché KV; con contexto largo (262.144 tokens) la caché KV crece de forma notable y puede superar los 40-60 GB según el lote y la longitud efectiva.
- Cuantización: no se documentan cuantizaciones oficiales en la información disponible; en FP8 o INT8 el peso se reduciría a unos 4 GB, pero estos formatos no están confirmados para este checkpoint.
- GPU recomendadas: A100 40/80 GB o H100 para contexto completo de 262.144 tokens; RTX 4090 (24 GB) puede ejecutar el modelo en BF16 con contexto moderado (decenas de miles de tokens) y lotes pequeños.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 (24 GB) y potencialmente en GPUs de 16 GB si se aplica cuantización, aunque la información no confirma formatos cuantizados.
- Opciones de despliegue: transformers (>= 4.51.0), vLLM (>= 0.8.5) con `--enable-reasoning --reasoning-parser deepseek_r1`, SGLang (>= 0.4.6.post1) con `--reasoning-parser deepseek-r1`, y text-generation-inference (tag `text-generation-inference` en el repo).
- Latencia y throughput: no disponibles en la información proporcionada; la model card remite al blog y la documentación de Qwen para detalles de rendimiento de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GPQA | AIME25 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507 | 4.0B | 262.144 | 65.8 | 81.3 | Apache 2.0 | Hugging Face (checkpoint de Shadow6m y oficial de Qwen) |
| Qwen3-4B Thinking | 4.0B | 32.768 (según versión original) | 55.9 | 65.6 | Apache 2.0 | Hugging Face |
| Qwen3-30B-A3B Thinking | 30B totales (3B activos, MoE) | 262.144 | 65.8 | 70.9 | Apache 2.0 | Hugging Face |

El modelo 2507 supera claramente a su predecesor Qwen3-4B Thinking en casi todas las métricas y se aproxima o iguala al MoE de 30B en GPQA, con la ventaja de tener solo 4B parámetros densos. Frente a modelos de otros fabricantes de tamaño similar, no se dispone de datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- Modo de pensamiento obligatorio: no admite desactivar el razonamiento; esto incrementa la latencia y el consumo de tokens, lo que puede ser inadecuado para aplicaciones de respuesta inmediata.
- Longitud de pensamiento aumentada: la model card advierte que esta versión genera cadenas de razonamiento más largas, con el coste computacional asociado.
- Riesgo de alucinación: como todo modelo generativo, puede producir contenido plausible pero incorrecto, especialmente en dominios fuera de su distribución de entrenamiento.
- Sesgos: no se documentan sesgos específicos en la información disponible; se recomienda auditoría previa a producción.
- Contexto e idioma: aunque soporta 262.144 tokens, el rendimiento en contextos muy largos puede degradarse; la cobertura de idiomas no está listada explícitamente y los benchmarks multilingües muestran resultados inferiores a los monolingües.
- Licencia Apache 2.0: permite uso comercial, pero el checkpoint de Shadow6m es una réplica no oficial; para producción se recomienda verificar el modelo oficial de Qwen y su LICENSE.
- Requisitos de memoria: el contexto completo exige GPUs de gran capacidad; en hardware de consumo habrá que reducir la longitud de contexto o aplicar cuantización no documentada.
- Repo con pocas descargas (120) y sin likes: no hay evidencia de validación comunitaria del checkpoint de Shadow6m.

## Enlaces

- Hugging Face (checkpoint de Shadow6m): https://huggingface.co/Shadow6m/Qwen3-4B-Thinking-2507
- Modelo oficial de Qwen: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Licencia: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507/blob/main/LICENSE
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub: https://github.com/QwenLM/Qwen3
- Documentación: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Paper de referencia (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
