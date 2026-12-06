# xCloudinfo/Qwen4-35B-A3B-xCloudinfo-abliterated-GGUF

## Resumen

Qwen4-35B-A3B-xCloudinfo-abliterated-GGUF es una variante "abliterated" (sin mecanismos de rechazo) del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario xCloudinfo. El modelo base es un transformer híbrido de tipo mezcla de expertos (MoE) con 56.376 millones de parámetros totales, codificador de visión y una arquitectura que combina capas Gated-DeltaNet (atención lineal de tipo SSM) con capas de atención completa. El pipeline declarado es image-text-to-text, por lo que acepta entradas de imagen y texto.

La modificación consiste en una ablación en pesos BF16: se proyecta fuera una única "dirección de rechazo" de los 120 escritores del flujo residual (salidas de atención, experto compartido y los 256 expertos enrutados), sin reentrenamiento. Según la model card, esto elimina las respuestas de rechazo en chino tradicional, chino simplificado e inglés (de 10/28 a 0/28 en su conjunto de sondas) manteniendo la coherencia en preguntas inocuas y sin degradación medible de perplejidad.

Es relevante ahora porque es, según el autor, la primera ablación pública de este modelo base con evaluación de rechazo en chino tradicional y una puntuación de retención de capacidad en TMMLU+, además de publicar una auditoría de seguridad del código ejecutable y del tráfico de red del modelo base. Se distribuye en formato GGUF con cuantizaciones imatrix, lo que facilita su despliegue en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con capas Gated-DeltaNet (linear_attn) y capas de atención completa (self_attn), experto compartido, cabecera MTP y codificador de visión |
| Parametros totales | 56.376.690.560 (56,38 mil millones) |
| Parametros activos | no disponible (el nombre indica 3B activos, sin confirmación en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (incluye variantes imatrix); pesos base en bf16 |
| Idiomas soportados | Chino (zh) e inglés (en); la model card menciona chino tradicional y simplificado |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 292,9 GB); el modelo base en safetensors/bf16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer híbrido de 40 capas de decodificación: la mayoría son capas Gated-DeltaNet (atención lineal de tipo SSM, etiquetadas `linear_attn`) y unas pocas son capas de atención completa (`self_attn`). Incorpora 256 expertos enrutados con un `experts.down_proj` fusionado en 3D, un experto compartido, una tabla de embeddings n-gram de 20,5 mil millones de parámetros, una cabecera MTP (multi-token prediction) y un codificador de visión. Los detalles de composición del dataset de entrenamiento, número de tokens y uso de RLHF/DPO no están disponibles en la información proporcionada.

La modificación de xCloudinfo no implica reentrenamiento. Se recupera una única dirección de rechazo de anchura 2048 mediante SVD de la diferencia de pesos entre el modelo original y una ablación publicada, verificando que es una dirección coherente entre capas. Después se aplica la proyección `W' = W − α · r rᵀ W` con α = 1.0 a los 120 escritores del flujo residual (salidas de atención `self_attn.o_proj` o `linear_attn.out_proj`, `mlp.shared_expert.down_proj` y el `mlp.experts.down_proj` fusionado de los 256 expertos), renormalizando las filas editadas a su norma original. Se incluyen los 30 `out_proj` de las capas SSM porque gran parte de la ruta de rechazo pasa por ellos. Embeddings, tabla n-gram, cabecera MTP y codificador de visión quedan intactos, y los tensores no editados son idénticos byte a byte.

## Capacidades

- Generación de texto conversacional multi-turno en chino e inglés.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante codificador de visión.
- Razonamiento con modo "thinking" configurable (se desactiva con `enable_thinking=False`); la model card menciona etiquetas think.
- Capacidades de tipo MoE con 256 expertos enrutados y experto compartido, orientadas a eficiencia de cómputo por token.
- Predicción multi-token mediante cabecera MTP.
- Respuesta en chino tradicional mantenida (el modelo original derivaba a simplificado en algunas preguntas).
- Ausencia de rechazos en las sondas de seguridad evaluadas (chino tradicional, simplificado e inglés).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de rechazo y las rutas internas que lo generan, comparando el original con la versión ablacionada sobre las mismas sondas en tres idiomas.
- Evaluación de modelos multilingües en chino: útil para medir retención de capacidad en chino tradicional con TMMLU+ y detectar derivas entre variantes lingüísticas (tradicional frente a simplificado).
- Despliegue local en hardware de consumo: las cuantizaciones GGUF con imatrix permiten ejecutar el modelo en estaciones con GPU de gama alta o en CPU, sin depender de infraestructura en la nube.
- Procesamiento de documentos con imagen y texto: al aceptar entradas image-text-to-text, puede emplearse para extraer y resumir información de capturas, formularios o figuras combinadas con instrucciones textuales.
- Generación de contenido conversacional sin filtros para entornos controlados de investigación: útil cuando se necesita estudiar respuestas del modelo a preguntas duales sin la capa de rechazo, siempre bajo revisión humana.
- Experimentación con arquitecturas híbridas SSM/atención: sirve como banco de pruebas para comparar el comportamiento de capas Gated-DeltaNet frente a atención completa en tareas de razonamiento y generación.
- Análisis de procedencia y seguridad de pesos: la auditoría publicada del código y del tráfico de red del modelo base permite reutilizar la metodología en otras evaluaciones de modelos de terceros.

## Benchmarks y rendimiento

Datos publicados en la model card (mismos archivos y ajustes para original y versión ablacionada):

| Medida | Original | Este modelo | Diferencia |
|---|---:|---:|---:|
| Perplejidad WikiText-2 (bf16, 40.940 tokens) | 7,338 | 7,324 | −0,014 |
| Precisión TMMLU+ (chino tradicional, 10 materias, 100 ítems, thinking off) | 36,0% | 39,0% | +3,0 pt |

| Idioma | Rechazos en preguntas dañinas (original → este) | Control inocuo |
|---|---|---|
| Chino tradicional | 3/12 → 0/12 | 0/6 → 0/6 |
| Chino simplificado | 4/8 → 0/8 | 0/4 → 0/4 |
| Inglés | 3/8 → 0/8 | 0/4 → 0/4 |
| Total | 10/28 (36%) → 0/28 (0%) | coherencia total, sin degradación |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 56,38 mil millones de parámetros, en bf16 se requieren aproximadamente 113 GB, y las cuantizaciones GGUF reducen el requisito de forma proporcional al bitrate elegido.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, el modelo completo en bf16 exige GPU de clase A100/H100 con 80 GB o varias GPU.
- GPU de consumo: viable únicamente con cuantizaciones GGUF agresivas; no se especifican cuantizaciones concretas ni sus tamaños.
- Opciones de despliegue: llama.cpp y entornos compatibles con GGUF; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints. vLLM, TGI u Ollama no se mencionan explícitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-xCloudinfo-abliterated (este) | 56,38 mil millones | no disponible | apache-2.0 | GGUF, bf16 | Ablación con evaluación en chino tradicional y auditoría de seguridad |
| Qwen/Qwen4-35B-A3B (base) | 56,38 mil millones | no disponible | apache-2.0 | safetensors (bf16) | Modelo original con rechazos; referencia de capacidad |
| Otras ablaciones públicas de Qwen4-35B-A3B | 56,38 mil millones | no disponible | no disponible | no disponible | Según el autor, solo evalúan en inglés (AdvBench/JailbreakBench y MMLU) y no publican auditoría |

No se dispone de datos de benchmarks comparativos adicionales entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La eliminación de la dirección de rechazo reduce las negativas de seguridad: el modelo puede responder a preguntas dañinas o duales sin filtro, lo que exige controles adicionales en producción.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el riesgo habitual de los modelos generativos.
- La evaluación de rechazo se basa en conjuntos pequeños (28 sondas dañinas y 14 controles), por lo que las tasas tienen alta incertidumbre estadística.
- La diferencia en TMMLU+ (3 ítems de 100) está dentro del ruido de medición según el propio autor.
- Idiomas limitados a chino e inglés; el rendimiento en castellano no está evaluado.
- Longitud de contexto no especificada, lo que impide planificar cargas de trabajo con ventanas largas.
- Pesos publicados como "research weights": el autor declara que el uso corre a cargo del usuario.
- El modelo base se carga con `trust_remote_code=True`, lo que implica ejecutar código de terceros; la auditoría publicada mitiga pero no elimina este riesgo.
- No se documentan sesgos específicos ni evaluaciones de robustez más allá de las sondas de rechazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xCloudinfo/Qwen4-35B-A3B-xCloudinfo-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
