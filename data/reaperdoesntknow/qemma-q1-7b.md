# reaperdoesntknow/Qemma-Q1.7B

## Resumen

Qemma-Q1.7B es un modelo de lenguaje híbrido experimental desarrollado por reaperdoesntknow (Convergent Intelligence LLC, Research Division) que fusiona a nivel de pesos dos modelos existentes: el cuerpo y MLP de Gemma-3 (1B) de Google y el mecanismo de atención de Qwen3 (1.7B) de Alibaba. No se trata de un ensamblaje mediante adaptadores, sino de una fusión directa de tensores con proyección y alineación al tamaño oculto de Gemma, seguida de un ajuste fino supervisado (SFT) orientado a razonamiento paso a paso.

El modelo se presenta como parte del marco teórico "Discrepancy Calculus" (DISC) del autor, una aproximación de teoría de la medida al análisis de fallos de entrenamiento. Incluye escalado RoPE de tipo Yarn con una longitud máxima declarada de 242.144 posiciones, aunque esta cifra debe tratarse con cautela dado el tamaño real del modelo.

Con aproximadamente 1.000 millones de parámetros reales (999.891.712 según safetensors), un repositorio de 8,1 GB y licencia OSL-3.0, el modelo está pensado para investigación, experimentación con arquitecturas híbridas y ajuste adicional. Su relevancia es más metodológica que práctica: demuestra técnicas de fusión entre arquitecturas dispares (Gemma y Qwen) y sirve como banco de pruebas para el marco DISC.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (cuerpo/MLP Gemma-3 + atención Qwen3), fusión a nivel de pesos |
| Parametros totales | 999.891.712 (~1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 242.144 posiciones declaradas con RoPE Yarn; no verificado |
| Tipos de cuantizacion | no disponible (repo solo con safetensors en bfloat16) |
| Idiomas soportados | inglés (en) |
| Licencia | OSL-3.0 (Open Software License 3.0) |
| Formato de pesos | safetensors |
| Capas | 26 (Gemma-3 backbone), 28 capas de atención declaradas |
| Hidden size | 1152 (Gemma) / 2048 (atención Qwen) |
| Cabezas de atención | 16 cabezas, 8 KV heads, head_dim 128 |
| Tokenizer | Gemma-3 tokenizer y chat template |
| Framework | transformers 4.57.1, TRL 0.25.0, PyTorch 2.8.0 |

## Arquitectura y entrenamiento

La arquitectura resulta de una fusión heterogénea: se toma el backbone de Gemma-3 (26 capas, hidden 1152, MLP 6912) y se le injerta la atención estilo Qwen3 (16 cabezas de atención, 8 KV heads, head_dim 128), reagrupada a las 4×256 cabezas de Gemma y proyectada al tamaño oculto de 1152. La model card menciona además un hidden de 2048 e intermediate_size de 6144 para el bloque de atención Qwen original, lo que implica una proyección de dimensiones durante la fusión. El tokenizer y la plantilla de chat son los de Gemma-3.

El entrenamiento consistió en aproximadamente 512 pasos de warm-start sobre HuggingFaceH4/ultrachat_200k, seguidos de 8 pasos de post-fusión para realinear embeddings, y unos 256 pasos de SFT combinando TIGER-Lab/MathInstruct con ultrachat_200k. Se aplicó escalado RoPE Yarn con ratio 1:* sobre un max_position_embeddings de 242.144. La innovación técnica declarada es la "fusión por capas" con alineación de embeddings posterior, así como el uso de etiquetas think para razonamiento paso a paso. No se documentan fases de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional e instrucciones en inglés.
- Razonamiento paso a paso mediante etiquetas think en la plantilla de chat.
- Razonamiento matemático básico, reforzado por el SFT sobre MathInstruct.
- Ayuda con código y análisis, según la sección de uso previsto.
- Seguimiento de instrucciones multi-turno (entrenado sobre ultrachat_200k).
- Punto de partida para SFT/RLHF adicional.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y multi-step reasoning autónomo: no disponible.
- Capacidades multilingües: solo inglés declarado.
- Visión, audio o modalidades adicionales: no disponibles.

## Casos de uso

- Investigación en fusión de arquitecturas: sirve para estudiar cómo se comportan pesos de dos familias distintas (Gemma y Qwen) al combinarse a nivel de tensor, útil para papers sobre model merging.
- Experimentación con el marco DISC: permite reproducir y extender los conceptos de discrepancia, jump sets y ghost imprinting descritos por el autor.
- Base para SFT especializado: al ser un modelo pequeño (~1B) y con licencia OSL-3.0, es un punto de partida barato para ajustar tareas concretas en inglés.
- Generación de razonamiento paso a paso en prototipos: las etiquetas think permiten separar cadena de razonamiento de respuesta final en demos de investigación.
- Docencia y divulgación: ejemplo didáctico de cómo se fusionan dos modelos con tokenizers y dimensiones distintas.
- Pruebas de robustez y alucinación: útil como caso de estudio de modelos híbridos con entrenamiento limitado para medir tasas de error.
- Evaluación de RoPE Yarn a larga distancia: banco de pruebas para verificar si la ventana declarada de 242.144 posiciones es real o nominal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada en bfloat16: ~2 GB para los pesos (1B parámetros × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en fp32: ~4 GB.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4060 Ti, RTX 4090 e incluso GPUs de 4-6 GB con cuantización (aunque el repo no publica GGUF).
- GPU recomendadas para producción: A100, H100 o L4 para servir con throughput alto; cualquier GPU consumer moderna sirve para inferencia individual.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (tag endpoints_compatible), potencialmente llama.cpp/Ollama si se genera un GGUF (no incluido).
- Latencia y throughput estimados: no disponibles. Por tamaño, se espera inferencia interactiva en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qemma-Q1.7B | ~1B | 242.144 declarado (no verificado) | OSL-3.0 | Hugging Face | Fusión Gemma-3 + Qwen3, solo inglés |
| google/gemma-3-1b-it | ~1B | 32K típico | Gemma Terms | Hugging Face | Modelo base de una de las mitades; instrucciones multilingües |
| Qwen/Qwen3-1.7B | 1.7B | 32K nativo (extensible) | Apache 2.0 | Hugging Face | Modelo base de la otra mitad; multilingüe, tool calling |
| HuggingFaceTB/SmolLM2-1.7B | 1.7B | 8K | Apache 2.0 | Hugging Face | Alternativa pequeña para edge, sin fusión híbrida |

La comparación directa es difícil porque Qemma-Q1.7B es un experimento de fusión sin benchmarks publicados; los modelos base son opciones más maduras y documentadas para producción.

## Limitaciones y advertencias

- Riesgo de alucinación explícitamente reconocido por el autor; no apto para decisiones médicas, legales, financieras o de seguridad crítica.
- Solo inglés declarado; sin soporte multilingüe verificado.
- La ventana de contexto de 242.144 posiciones es una declaración de configuración RoPE Yarn, no un dato validado empíricamente; el entrenamiento fue de solo ~776 pasos totales, insuficiente para consolidar contextos largos.
- El modelo es una fusión experimental con entrenamiento muy limitado (512 warm-start + 8 post-fusión + 256 SFT), lo que sugiere calidad conversacional y de razonamiento modesta frente a los modelos base.
- Licencia OSL-3.0: permite uso comercial pero impone obligaciones de copyleft sobre obras derivadas y distribución del código fuente; revisar compatibilidad antes de integrar en productos propietarios.
- Sin datos de benchmarks, sin GGUF publicado y sin garantías de soporte a largo plazo (proyecto individual, 0 likes, 2.402 descargas).
- Posible confusión entre el nombre "Q1.7B" y los parámetros reales (~1B), ya que la fusión hereda el tamaño de Gemma-3 1B.
- El marco teórico DISC y las referencias a "jump sets" y "ghost imprinting" no cuentan con validación independiente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-Q1.7B
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Paper DISC (Discrepancy Calculus): https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Three Teachers to Dual Cognition: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo base Gemma-3-1b-it: https://huggingface.co/google/gemma-3-1b-it
- Dataset ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset MathInstruct: https://huggingface.co/datasets/TIGER-Lab/MathInstruct
- Repositorio TRL: https://github.com/huggingface/trl
