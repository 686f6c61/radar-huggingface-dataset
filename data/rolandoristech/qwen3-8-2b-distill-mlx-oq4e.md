# RolanDorisTech/Qwen3.8-2B-Distill-MLX-oQ4e

## Resumen

Qwen3.8-2B-Distill-MLX-oQ4e es una versión cuantizada a 4 bits en formato MLX del modelo empero-ai/Qwen3.8-2B-Distill, una destilación comunitaria de Qwen/Qwen3.8-2.4T-A95B sobre la arquitectura de Qwen3.5. El autor de la cuantización es RolanDorisTech, que aplica su metodología propia oMLX Universal Dynamic Quantization (oQe), una asignación de bits mixta guiada por la sensibilidad real de cada capa y ponderada por estadísticas de activación (imatrix). No es un modelo oficial de Alibaba ni de Qwen: es una destilación de terceros redistribuida bajo licencia Apache-2.0.

El modelo tiene 1.881.825.088 parámetros reales según los safetensors (etiquetado comercialmente como "2B"), un tamaño de repositorio de 1,1 GB y una ventana de contexto nativa de 262.144 tokens. Está pensado para inferencia local en Apple Silicon mediante mlx-lm, oMLX, LM Studio o mlx-swift, y conserva el modo de razonamiento con etiquetas think del Qwen3 chat template.

Su relevancia actual reside en dos factores: por un lado, demuestra que la cuantización dinámica por capas permite mantener calidad a 4 bits efectivos en modelos pequeños con contexto muy largo; por otro lado, ofrece un modelo de razonamiento de 1,1 GB ejecutable en un portátil con Apple Silicon a velocidades superiores a 100 tokens por segundo, algo que hasta hace poco requería hardware dedicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, familia Qwen3.5 (tag qwen3_5) |
| Parametros totales | 1.881.825.088 (1,88 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | oQ4e (4 bits mixto con ponderación por importancia de activación); la familia incluye oQ4e, oQ5e, oQ6e y oQ8e |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (compatible con mlx-lm, oMLX, LM Studio y mlx-swift) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5, un transformer decoder-only denso con atención estándar y plantilla de chat Qwen3 que incluye etiquetas think para el modo de razonamiento. El modelo base empero-ai/Qwen3.8-2B-Distill se generó destilando Qwen/Qwen3.8-2.4T-A95B (un MoE de 2,4 billones de parámetros totales y 95.000 millones activos) sobre la arquitectura Qwen3.5 de 2B, con aproximadamente 30.000 trazas de destilación según la tabla de la familia. No se detalla en la información disponible la composición del dataset de destilación, el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

La innovación técnica de esta ficha no está en el entrenamiento sino en la cuantización. oQ mide la sensibilidad real de cada capa al error de cuantización pasando datos de calibración por el modelo y asigna más bits a las capas sensibles (lm_head, embeddings de tokens, primeros y últimos bloques) y menos a las tolerantes. oQe añade una pasada de calibración de importancia de activación con estadísticas por canal (imatrix) para ponderar el error en los canales relevantes. El resultado es un checkpoint MLX safetensors estándar, sin capas adicionales ni kernels personalizados, lo que garantiza compatibilidad con el ecosistema mlx-lm. La model card cita como base metodológica SqueezeLLM (arXiv:2306.07629) y el observer imatrix_mse de LLM Compressor de vLLM.

## Capacidades

- Generación de texto y razonamiento multi-paso en modo thinking mediante etiquetas think del chat template Qwen3.
- Razonamiento matemático y resolución de problemas de varios pasos, heredado de la destilación del modelo grande.
- Generación de código y explicación de código, aunque sin benchmarks publicados que lo cuantifiquen.
- Conversaciones multi-turno con contexto muy largo: hasta 262.144 tokens nativos, útil para documentos extensos o sesiones prolongadas.
- Soporte de tool calling y function calling a través del chat template de Qwen3, aunque la model card no lo verifica explícitamente para esta destilación.
- Capacidades de agente y razonamiento encadenado, condicionadas a la calidad del modelo base destilado.
- Capacidades multilingües: no declaradas en la información disponible; se asume herencia parcial del modelo Qwen original, sin garantías.
- Inferencia nativa en Apple Silicon con MLX, incluida integración en LM Studio y mlx-swift.
- No incluye visión, audio ni otras modalidades según la información disponible.

## Casos de uso

- Asistente de razonamiento en local para portátiles Apple Silicon: con 1,1 GB y 1,241 GB de pico de memoria en M1 Max, el modelo cabe holgadamente en cualquier Mac con 8 GB o más y permite asistentes privados sin conexión a internet.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite resumir contratos, informes o expedientes completos en una sola pasada, sin troceado ni recuperación externa.
- Prototipado rápido de agentes con tool calling: al ser compatible con mlx-lm y LM Studio, se puede integrar en bucles de agente locales para pruebas de concepto antes de migrar a modelos mayores en producción.
- Generación de código en entornos con restricciones de privacidad: útil para autocompletado y explicación de fragmentos en estaciones de trabajo sin GPU dedicada, donde no se permite enviar código a la nube.
- Educación y tutoría interactiva: el modo thinking permite mostrar el razonamiento paso a paso en matemáticas y lógica, adecuado para entornos docentes con hardware modesto.
- Evaluación de técnicas de cuantización: sirve como referencia práctica para comparar oQ4e frente a cuantizaciones uniformes de mlx-lm en el mismo modelo base, ya que la familia incluye variantes oQ8e para comparación directa.
- Chatbot de atención al cliente de bajo coste en edge: con más de 100 tokens por segundo en M1 Max, puede atender conversaciones multi-turno en local sin coste de API, siempre que el dominio no exija alta precisión factual.

## Benchmarks y rendimiento

La model card indica explícitamente que los benchmarks de precisión (MMLU, GSM8K, HumanEval) están pendientes de publicación. Solo se ofrecen métricas de rendimiento de inferencia medidas por el autor en un M1 Max de 64 GB:

| Metrica | Valor |
|---|---|
| Throughput | 118,6 tok/s |
| Memoria pico | 1,241 GB |
| Tamano del modelo en disco | 1,1 GB |
| Hardware de medida | Apple M1 Max 64 GB |

La tabla comparativa de oQ frente a cuantización uniforme que aparece en la model card corresponde a Qwen3.5-35B-A3B en MMLU con 300 muestras (4 bits: 79,7 % uniforme frente a 83,3 % oQ), y el propio autor advierte que no es un benchmark de calidad de estos modelos destilados.

No se han publicado resultados de benchmarks de precisión en la información disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada para inferencia: aproximadamente 1,2 GB de pico según la medición del autor; en la práctica, reservar 2 GB para el runtime de MLX y el contexto.
- GPU recomendadas: cualquier chip Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max, Ultra). En M1 Max se midieron 118,6 tok/s.
- Cabe en GPU de consumo: sí, en cualquier Mac con memoria unificada de 8 GB o más. No está pensado para GPU NVIDIA o AMD, ya que el formato es MLX.
- Opciones de despliegue: mlx-lm (CLI y API Python), oMLX, LM Studio y mlx-swift. No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin conversión previa a otro formato.
- Latencia y throughput: 118,6 tok/s medidos en M1 Max 64 GB con el prompt de ejemplo de la model card; no hay datos para otros chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-2B-Distill-MLX-oQ4e (este) | 1,88 B | 262.144 | MLX safetensors 4 bits | Apache-2.0 | 1,1 GB, 118,6 tok/s en M1 Max |
| Qwen3.8-2B-Distill-MLX-oQ8e | 1,88 B | 262.144 | MLX safetensors 8 bits | Apache-2.0 | 1,9 GB, mayor fidelidad al base |
| empero-ai/Qwen3.8-2B-Distill | 1,88 B | 262.144 | safetensors sin cuantizar | no disponible en la información | Modelo base de la destilación |
| Qwen3.8-4B-Distill-MLX-oQ4e | ~4 B | 262.144 | MLX safetensors 4 bits | Apache-2.0 | 2,3 GB, más capacidad a costa de memoria |

No se dispone de datos de benchmarks para comparar el rendimiento de precisión frente a estas alternativas; la comparación se limita a tamaño, formato y licencia.

## Limitaciones y advertencias

- No es un modelo oficial de Alibaba ni de Qwen: es una destilación comunitaria de terceros, con posibles desviaciones de comportamiento respecto al Qwen3.8 original.
- No se han publicado benchmarks de precisión (MMLU, GSM8K, HumanEval) para esta variante; la calidad real en tareas de razonamiento y código no está verificada de forma independiente.
- Riesgo de alucinación inherente a un modelo de 1,88 B parámetros: no es adecuado para tareas que exijan alta precisión factual sin verificación externa.
- La cuantización a 4 bits puede degradar el razonamiento en cadenas largas; se recomienda validar contra la variante oQ8e en el dominio de uso.
- Idiomas soportados no declarados: el rendimiento en castellano no está garantizado ni documentado.
- El formato MLX limita el despliegue a hardware Apple Silicon; no se puede ejecutar en GPU NVIDIA sin conversión a GGUF u otro formato.
- El repositorio tiene 82 descargas y 0 likes, lo que implica escasa validación por parte de la comunidad.
- Aunque la licencia es Apache-2.0, conviene revisar las condiciones del modelo base empero-ai/Qwen3.8-2B-Distill y del Qwen3.8 original antes de un uso comercial en producción.
- El soporte de tool calling y de agentes no está verificado explícitamente para esta destilación en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RolanDorisTech/Qwen3.8-2B-Distill-MLX-oQ4e
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-2B-Distill
- Documentación de la metodología oQ: https://github.com/jundot/omlx/blob/main/docs/oQ_Quantization.md
- Paper SqueezeLLM: https://arxiv.org/abs/2306.07629
- Documentación de imatrix en LLM Compressor: https://docs.vllm.ai/projects/llm-compressor/en/latest/examples/imatrix/
- Canal del autor en YouTube: https://www.youtube.com/@RolanDorisTech
