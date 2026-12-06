# RolanDorisTech/Qwen3.8-4B-Distill-MLX-8bit

## Resumen

Qwen3.8-4B-Distill-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo empero-ai/Qwen3.8-4B-Distill, un destilado comunitario de Qwen/Qwen3.8-2.4T-A95B sobre la arquitectura de Qwen3.5-4B. Lo publica el usuario RolanDorisTech y emplea la metodología propietaria oQe (oMLX Universal Dynamic Quantization con ponderación por importancia de activaciones), que asigna presupuestos de bits distintos por capa en lugar de una precisión uniforme. El resultado es un checkpoint de 4,2 GB con 4.205.751.296 parámetros en safetensors, pensado para ejecución local en hardware Apple Silicon mediante mlx-lm, oMLX, LM Studio o mlx-swift.

El modelo hereda la ventana de contexto de 262.144 tokens nativa de la arquitectura Qwen3.5-4B y el modo de razonamiento con etiquetas think del linaje Qwen3. La licencia es Apache-2.0. Su relevancia actual reside en que permite ejecutar un modelo de 4B con contexto largo y capacidades de razonamiento en un portátil o sobremesa con Apple Silicon, con un consumo de memoria medido de 4,651 GB en pico y un throughput de 48,4 tok/s en un M1 Max de 64 GB.

Conviene subrayar que no es un lanzamiento oficial de Alibaba/Qwen ni de Empero: es una destilación comunitaria de un modelo mayor (2,4T parámetros totales con 95B activos) destilada sobre una arquitectura menor, y posteriormente cuantizada por un tercero. No hay benchmarks de precisión publicados en la información disponible; el autor anuncia que se publicarán evaluaciones comunitarias de MMLU, GSM8K o HumanEval en futuras actualizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (linaje Qwen3.5, derivado de Qwen3) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | oQ8e (8 bits mixto con ponderación por importancia de activaciones, imatrix); la familia incluye variantes oQ4e, oQ5e, oQ6e y oQ8e |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (compatible con mlx-lm, oMLX, LM Studio y mlx-swift); incluye chat_template.jinja |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5-4B, un transformer denso de la familia Qwen3, sobre el que se ha realizado una destilación desde Qwen/Qwen3.8-2.4T-A95B, un modelo MoE de 2,4 billones de parámetros totales y 95.000 millones activos. El proceso de destilación generó aproximadamente 45.000 trazas para la variante de 4B (frente a ~30.000 en las variantes de 2B y ~70.000 en las de 9B), según la tabla de familia de la model card. No se detalla la composición del dataset de destilación, el número de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO.

La innovación técnica destacable de este checkpoint no está en el entrenamiento sino en la cuantización: oQe combina la medición de sensibilidad por capa con una pasada de calibración de importancia de activaciones (imatrix). Las capas más sensibles (lm_head, embeddings de tokens y los primeros y últimos bloques) reciben más bits, mientras que las capas tolerantes se comprimen más. El autor documenta la metodología con referencias a SqueezeLLM (arXiv:2306.07629) y al observador imatrix_mse de LLM Compressor de vLLM, aunque el benchmark comparativo que publica (MMLU sobre Qwen3.5-35B-A3B) evalúa oQ, no oQe, y no constituye una medida de calidad de este modelo concreto.

## Capacidades

- Generación de texto y razonamiento multi-paso en modo thinking, con etiquetas think integradas en la plantilla de chat de Qwen3.
- Razonamiento destilado de un modelo de escala 2,4T, orientado a tareas de lógica y resolución de problemas.
- Generación de código y matemáticas: capacidades heredadas del linaje Qwen3, aunque sin benchmarks publicados que las cuantifiquen en esta variante.
- Contexto largo de hasta 262.144 tokens, apto para documentos extensos y conversaciones multi-turno prolongadas.
- Ejecución nativa en Apple Silicon mediante MLX, con integración en mlx-lm, LM Studio y mlx-swift.
- Soporte de tool calling y function calling: no confirmado en la información disponible; la model card no lo menciona explícitamente.
- Capacidades de agente y multi-step reasoning: no confirmadas explícitamente en la información disponible.
- Capacidades multilingües: no disponibles; la model card no enumera idiomas.
- Capacidades de visión o audio: no disponibles; el modelo es solo de texto.

## Casos de uso

- Asistente de código en local sobre Mac: con 4,2 GB de pesos y 48,4 tok/s en M1 Max, se puede integrar en editores o terminales mediante mlx-lm para autocompletado y explicación de fragmentos sin enviar código a la nube.
- Análisis de documentos largos: los 262.144 tokens de contexto permiten cargar contratos, informes o bases de código completas en una sola pasada para resumen, extracción de cláusulas o preguntas y respuestas sobre el contenido.
- Razonamiento asistido en cuadernos y scripting: el modo thinking con etiquetas think resulta adecuado para descomponer problemas matemáticos o lógicos paso a paso en entornos de investigación con hardware Apple.
- Prototipado rápido de aplicaciones LLM en macOS: al ser safetensors MLX estándar, se puede cargar directamente en LM Studio u oMLX para validar prompts y plantillas de chat antes de migrar a un despliegue mayor.
- Chat multi-turno con memoria extensa: conversaciones de atención al cliente o tutoría donde el historial crece mucho se benefician del contexto nativo de 262K sin truncamiento agresivo.
- Evaluación comparativa de técnicas de cuantización: investigadores que estudian oQe frente a cuantización uniforme pueden usar este checkpoint como referencia reproducible en Apple Silicon, dado que el autor publica la metodología y las mediciones de memoria y velocidad.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local, encaja en flujos donde los datos no pueden salir del dispositivo, como análisis de documentación interna o datos personales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (MMLU, GSM8K, HumanEval u otros) en la información disponible. El autor indica que las evaluaciones comunitarias se publicarán en una futura actualización.

Las únicas mediciones disponibles son de rendimiento de inferencia, tomadas por RolanDorisTech en un M1 Max de 64 GB:

| Metrica | Valor |
|---|---|
| Throughput | 48,4 tok/s |
| Memoria pico | 4,651 GB |
| Tamano del checkpoint | 4,2 GB |
| Hardware de medida | M1 Max 64 GB |

El benchmark de metodología oQ que aparece en la model card (MMLU, 300 muestras, Qwen3.5-35B-A3B) no evalúa este modelo y no debe interpretarse como una medida de su calidad.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 4,651 GB en pico medidos en M1 Max con esta cuantización de 8 bits; conviene reservar al menos 6 GB para el contexto y el runtime.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). El formato MLX no está pensado para GPU NVIDIA o AMD.
- GPU consumer: cabe holgadamente en cualquier Mac con 8 GB o más de memoria unificada; en un M1 Max de 64 GB las mediciones del autor confirman 48,4 tok/s.
- Opciones de despliegue: mlx-lm (CLI y API de Python), oMLX, LM Studio y mlx-swift. No es compatible con vLLM, llama.cpp ni TGI sin conversión previa a otro formato.
- Latencia y throughput: 48,4 tok/s medidos en M1 Max 64 GB; no hay datos para otros chips.
- Contexto largo: con 262.144 tokens, la memoria de la caché KV crece de forma significativa y puede superar ampliamente los 4,651 GB del modelo en sesiones largas; no se han publicado mediciones de memoria con contexto completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen3.8-4B-Distill-MLX-8bit (este) | 4,2B | 262.144 | oQ8e 8 bits | Apache-2.0 | MLX safetensors | 48,4 tok/s y 4,651 GB pico en M1 Max |
| empero-ai/Qwen3.8-4B-Distill | 4,2B (aprox.) | 262.144 (heredado) | sin cuantizar (base) | no disponible | safetensors | Modelo base del que deriva este checkpoint |
| RolanDorisTech 4B-oQ4e (misma familia) | 4,2B | 262.144 | oQ4e 4 bits | Apache-2.0 | MLX safetensors | 2,3 GB, menor huella y presumiblemente mayor pérdida de precisión |
| RolanDorisTech 9B-oQ8e (misma familia) | ~9B | no disponible | oQ8e 8 bits | Apache-2.0 | MLX safetensors | 8,9 GB, más capacidad a costa de memoria |

No se dispone de datos de benchmarks que permitan comparar la calidad de estos modelos entre sí ni con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Es una destilación comunitaria, no un lanzamiento oficial de Alibaba/Qwen ni de Empero; la calidad depende del proceso de destilación de terceros y no está respaldada por el equipo original.
- No hay benchmarks de precisión publicados: no se puede afirmar su rendimiento en MMLU, GSM8G, HumanEval ni tareas similares sin evaluarlo por cuenta propia.
- La cuantización de 8 bits con oQe introduce pérdida de precisión respecto al modelo base sin cuantizar; el grado exacto de degradación no está medido en esta variante.
- Riesgo de alucinación inherente a los modelos de 4B destilados: la capacidad de razonamiento es inferior a la del modelo profesor de 2,4T y puede fallar en tareas de lógica compleja.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento adecuado fuera del inglés o el chino sin validación previa.
- Compatibilidad limitada a Apple Silicon: el formato MLX no se ejecuta en GPU NVIDIA, AMD ni en CPU x86 convencional sin conversión.
- El contexto de 262.144 tokens es nativo de la arquitectura, pero no se han publicado mediciones de memoria ni de calidad con contextos muy largos en esta cuantización.
- Soporte de tool calling y de agentes no confirmado en la model card; conviene verificarlo empíricamente antes de diseñar flujos de producción que dependan de ello.
- La licencia Apache-2.0 permite uso comercial, pero al tratarse de un destilado conviene revisar las condiciones del modelo base empero-ai/Qwen3.8-4B-Distill y del linaje Qwen subyacente.
- Las mediciones de rendimiento provienen de un único equipo (M1 Max 64 GB) y de un solo autor; no son extrapolables a otros chips sin verificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RolanDorisTech/Qwen3.8-4B-Distill-MLX-8bit
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-4B-Distill
- Documentación de la metodología oQ: https://github.com/jundot/omlx/blob/main/docs/oQ_Quantization.md
- Paper SqueezeLLM: https://arxiv.org/abs/2306.07629
- Documentación de imatrix en LLM Compressor (vLLM): https://docs.vllm.ai/projects/llm-compressor/en/latest/examples/imatrix/
- Canal del autor: https://www.youtube.com/@RolanDorisTech
