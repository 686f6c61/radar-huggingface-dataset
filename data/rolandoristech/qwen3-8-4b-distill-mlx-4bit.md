# RolanDorisTech/Qwen3.8-4B-Distill-MLX-4bit

## Resumen

Qwen3.8-4B-Distill-MLX-4bit es una versión cuantizada del modelo empero-ai/Qwen3.8-4B-Distill, un destilado comunitario de Qwen/Qwen3.8-2.4T-A95B reconstruido sobre la arquitectura Qwen3.5. No es un lanzamiento oficial de Alibaba: se trata de un destilado de trazas generado por terceros y posteriormente cuantizado por RolanDorisTech mediante su metodología oQe (oMLX Universal Dynamic Quantization con ponderación por importancia de activaciones). El resultado es un modelo de 4.205.751.296 parámetros empaquetado en 2,3 GB de safetensors MLX.

El interés principal reside en dos frentes. Por un lado, la cuantización mixta oQe asigna presupuesto de bits por capa según su sensibilidad medida al error de cuantización, en lugar de aplicar una política uniforme, con el objetivo de preservar el razonamiento en capas críticas como `lm_head`, embeddings y los bloques inicial y final. Por otro, el formato MLX nativo permite ejecutar el modelo en Apple Silicon con mlx-lm, oMLX, LM Studio y mlx-swift, con un pico medido de 2,684 GB de memoria y 65,4 tok/s en un M1 Max.

El modelo conserva una ventana de contexto nativa de 262.144 tokens y una licencia Apache-2.0, lo que lo hace atractivo para prototipado local en Mac y para pipelines que necesiten contexto largo sin depender de GPU dedicadas. Su orientación declarada es el razonamiento y el modo thinking mediante etiquetas think en la plantilla de chat de Qwen3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (arquitectura Qwen3.5), destilado de Qwen3.8-2.4T-A95B |
| Parametros totales | 4.205.751.296 (4B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | oQ4e (4-bit mixto con ponderacion por importancia de activaciones); existen variantes oQ8e del mismo base |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (compatible con mlx-lm, oMLX, LM Studio, mlx-swift) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de aproximadamente 4B parámetros que sigue la arquitectura Qwen3.5. El base empero-ai/Qwen3.8-4B-Distill se construyó mediante destilación de trazas desde Qwen/Qwen3.8-2.4T-A95B (un modelo de mezcla de expertos de gran escala) hacia la arquitectura Qwen3.5, empleando aproximadamente 45.000 trazas de entrenamiento según la tabla de la familia publicada por el autor de la cuantización. No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el destilado original.

La innovación técnica destacable está en la cuantización. oQe combina dos mecanismos: una pasada de calibración que mide la sensibilidad real de cada capa al error de cuantización para asignar bits de forma no uniforme, y una pasada de importancia de activaciones (imatrix) que pondera el error por canal según estadísticas de activación. El autor cita como referencia metodológica SqueezeLLM (arXiv:2306.07629) y el observador `imatrix_mse` de LLM Compressor de vLLM. El modelo resultante ocupa 2,3 GB y mantiene la plantilla de chat de Qwen3 con etiquetas think para el razonamiento.

## Capacidades

- Generación de texto y razonamiento multi-paso en modo thinking, activado mediante etiquetas think en la plantilla de chat.
- Destilado orientado a trazas de razonamiento: el entrenamiento sobre ~45.000 trazas busca transferir patrones de cadena de pensamiento del modelo profesor.
- Contexto largo de 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Compatibilidad con la plantilla de chat de Qwen3 (`chat_template.jinja` incluida).
- Ejecución nativa en Apple Silicon mediante mlx-lm, con soporte en LM Studio y mlx-swift.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Capacidades multilingües: no disponibles (el campo de idiomas no está declarado).

## Casos de uso

- Razonamiento local en Mac: el modelo permite ejecutar cadenas de razonamiento con etiquetas think en un M1 Max con un pico de 2,684 GB y 65,4 tok/s, lo que lo hace viable para asistentes de escritorio sin conexión.
- Análisis de documentos largos: con 262.144 tokens de contexto se pueden procesar contratos, informes o bases de código completas en una sola pasada, útil para resumen y extracción de entidades en local.
- Prototipado de agentes en Apple Silicon: sirve como modelo de razonamiento en bucles multi-paso durante el desarrollo, antes de migrar a un modelo mayor en producción.
- Educación e investigación en destilación: al ser un destilado comunitario documentado con número de trazas y variantes por tamaño, es un caso de estudio para evaluar la fidelidad de la destilación de trazas frente al profesor.
- Evaluación de técnicas de cuantización: la comparación entre oQ4e y oQ8e del mismo base permite medir el impacto de la cuantización mixta en tareas de razonamiento.
- Generación de texto asistida en LM Studio: usuarios no técnicos pueden descargar el modelo desde el buscador integrado y usarlo con la plantilla de chat incluida sin configuración adicional.
- Integración en apps macOS y iOS: mediante mlx-swift se puede embeber el modelo en aplicaciones nativas del ecosistema Apple para tareas de generación y razonamiento offline.

## Benchmarks y rendimiento

El autor declara que los benchmarks de precisión (MMLU, GSM8K, HumanEval) se publicarán en una actualización futura y no están disponibles en la información proporcionada. Los únicos datos medidos son de rendimiento en inferencia local:

| Metrica | Valor | Entorno |
|---|---|---|
| Throughput | 65,4 tok/s | M1 Max 64 GB |
| Pico de memoria | 2,684 GB | M1 Max 64 GB |
| Tamano en disco | 2,3 GB | — |

El benchmark de metodología oQ publicado por el autor (MMLU, 300 muestras sobre Qwen3.5-35B-A3B) no evalúa este modelo y no debe interpretarse como una medida de su calidad:

| Bits | Cuantizacion uniforme (mlx-lm) | oQ |
|---:|---:|---:|
| 2-bit | 14,0% | 64,0% |
| 3-bit | 76,3% | 85,0% |
| 4-bit | 79,7% | 83,3% |

## Requisitos de hardware

- VRAM/RAM unificada estimada: 2,684 GB de pico medidos en M1 Max para la variante oQ4e; el repo ocupa 2,5 GB.
- GPU recomendadas: Apple Silicon (M1 Max medido); cualquier chip de la familia M con al menos 8 GB de memoria unificada debería poder cargarlo, aunque no hay mediciones publicadas para otros chips.
- GPU NVIDIA: no es el objetivo del formato MLX; para CUDA habría que recurrir al base empero-ai/Qwen3.8-4B-Distill en otro formato.
- Cabe en GPU de consumo: sí, en el ecosistema Apple; no hay datos para GPUs consumer NVIDIA con este formato.
- Opciones de despliegue: mlx-lm (CLI `mlx_lm.generate`), oMLX, LM Studio y mlx-swift.
- Latencia y throughput: 65,4 tok/s en M1 Max 64 GB según medición del autor; no hay datos para otros equipos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-4B-Distill-MLX-4bit (este) | 4,2B | 262.144 | MLX safetensors 4-bit | Apache-2.0 | 2,3 GB, 65,4 tok/s en M1 Max |
| Qwen3.8-4B-Distill-oQ8e | 4,2B | 262.144 | MLX safetensors 8-bit | Apache-2.0 | 4,2 GB, mayor fidelidad, mismo base |
| Qwen3.8-2B-Distill-oQ4e | ~2B | 262.144 | MLX safetensors 4-bit | Apache-2.0 | 1,1 GB, ~30.000 trazas |
| Qwen3.8-9B-Distill-oQ4e | ~9B | 262.144 | MLX safetensors 4-bit | Apache-2.0 | 4,9 GB, ~70.000 trazas |

No se dispone de comparativas de rendimiento frente a modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- No es un lanzamiento oficial de Alibaba/Qwen: es un destilado comunitario de trazas, con la fidelidad que ello implica respecto al profesor Qwen3.8-2.4T-A95B.
- No hay benchmarks de precisión publicados (MMLU, GSM8K, HumanEval pendientes), por lo que no se puede verificar la calidad del destilado ni el impacto real de la cuantización oQ4e en este modelo concreto.
- El benchmark de oQ que aparece en la model card corresponde a Qwen3.5-35B-A3B y no es una medida de calidad de este modelo; el propio autor lo advierte.
- Riesgo de alucinación: no cuantificado en la información disponible, pero habitual en modelos destilados de 4B con modo razonamiento.
- Idiomas soportados no declarados: no hay garantía de calidad multilingüe más allá de lo que herede de Qwen3.5.
- Formato exclusivamente MLX: no es directamente usable en vLLM, TGI, llama.cpp ni Ollama sin conversión; la compatibilidad de runtime debe verificarse contra la versión concreta de cada aplicación.
- La licencia Apache-2.0 permite uso comercial, pero al ser un destilado comunitario conviene revisar las condiciones del modelo base empero-ai y del profesor original antes de desplegarlo en producción.
- El modelo tiene 123 descargas y 1 like en el momento de la ficha: ecosistema de validación muy reducido.

## Enlaces

- Hugging Face: https://huggingface.co/RolanDorisTech/Qwen3.8-4B-Distill-MLX-4bit
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-4B-Distill
- Documentación de la metodología oQ: https://github.com/jundot/omlx/blob/main/docs/oQ_Quantization.md
- Paper SqueezeLLM: https://arxiv.org/abs/2306.07629
- Documentación de imatrix en LLM Compressor: https://docs.vllm.ai/projects/llm-compressor/en/latest/examples/imatrix/
- Canal del autor: https://www.youtube.com/@RolanDorisTech
