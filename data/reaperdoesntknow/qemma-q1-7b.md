# reaperdoesntknow/Qemma-Q1.7B

## Resumen

Qemma-Q1.7B es un modelo de lenguaje de tipo híbrido creado por reaperdoesntknow (Convergent Intelligence LLC, Research Division) que fusiona a nivel de pesos dos modelos existentes: el backbone de Gemma-3 (1B) de Google y la atención de Qwen3-1.7B de Alibaba. El resultado es un modelo de aproximadamente 1000 millones de parámetros almacenados (999.891.712 según los metadatos del Hub) que combina el cuerpo MLP de Gemma con la atención de Qwen, proyectada y alineada al tamaño oculto de Gemma, y que después se ajusta mediante SFT para razonamiento paso a paso.

El modelo está orientado a investigación, seguimiento de instrucciones, ayuda con código y análisis, y como base para SFT o RLHF adicional. Su relevancia radica en que es un ejemplo de fusión de arquitecturas heterogéneas sin adaptadores (weight-level merge), una técnica poco común que permite explorar la combinación de componentes de dos familias de modelos distintos. El contexto declarado alcanza 242.144 posiciones mediante RoPE scaling de tipo YaRN, aunque la model card no detalla la configuración exacta de ese escalado.

La ficha se basa únicamente en la información publicada en la model card y en los metadatos del Hub; no hay benchmarks publicados ni detalles exhaustivos de la arquitectura final tras la fusión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: backbone Gemma-3 (MLP/cuerpo) + atención estilo Qwen, fusionadas a nivel de pesos |
| Parametros totales | 999.891.712 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 242.144 posiciones (max_position_embeddings con RoPE scaling YaRN) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bfloat16) |
| Idiomas soportados | inglés (en) |
| Licencia | osl-3.0 |
| Formato de pesos | safetensors |
| Capas | 26 (backbone Gemma-3) / 28 (atención Qwen) según model card |
| Hidden size | 1152 (Gemma) / 2048 (Qwen, proyectado) |
| Cabezas de atención | 16 cabezas, 8 KV heads, head_dim=128 |
| Tokenizer | Gemma-3 tokenizer y chat template |

## Arquitectura y entrenamiento

La arquitectura es una fusión híbrida a nivel de pesos: se toma el backbone de Gemma-3 1B (26 capas, hidden 1152, MLP 6912) y se le injerta la atención de Qwen3-1.7B, reagrupada a 4×256 cabezas con head_dim=128, 16 cabezas de atención y 8 KV heads, proyectada y alineada al tamaño oculto de Gemma. La model card menciona también una segunda fusión ("Redux") entre Qemma-redux y Qwen3-1.7B, con lógica de fusión por capa y alineación de embeddings posterior a la fusión. El tokenizer y la plantilla de chat son los de Gemma-3.

El entrenamiento consistió en aproximadamente 512 pasos de warm-start con HuggingFaceH4/ultrachat_200k, seguidos de 8 pasos de entrenamiento post-fusión para favorecer la realineación de embeddings, y unos 256 pasos de SFT con TIGER-Lab/MathInstruct y HuggingFaceH4/ultrachat_200k. No se especifica el número total de tokens de entrenamiento ni si hubo RLHF o DPO. El modelo emplea RoPE scaling de tipo YaRN con ratio 1:* y una longitud máxima declarada de 242.144 posiciones.

## Capacidades

- Generación de texto en inglés con seguimiento de instrucciones.
- Razonamiento paso a paso mediante etiquetas think y bloques de razonamiento.
- Resolución de problemas matemáticos (entrenado con MathInstruct).
- Ayuda con código y análisis técnico.
- Conversación multi-turno con plantilla de chat de Gemma-3.
- Capacidad de contexto largo declarada (hasta 242.144 posiciones con YaRN), aunque no hay evaluación publicada de su calidad en contextos extensos.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni capacidades multimodales.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Investigación sobre fusión de modelos: el modelo sirve como caso de estudio reproducible de merge a nivel de pesos entre arquitecturas heterogéneas (Gemma + Qwen), útil para quienes investigan técnicas de model merging.
- Generación de respuestas instructivas en inglés: puede emplearse en tareas de question answering y conversación general gracias al SFT sobre ultrachat_200k, con la plantilla de chat de Gemma-3.
- Razonamiento matemático básico: el ajuste con MathInstruct lo hace adecuado para problemas aritméticos y de razonamiento paso a paso en entornos de investigación, no para producción crítica.
- Base para SFT adicional: al ser un modelo pequeño (≈1B parámetros), es viable reentrenarlo o ajustarlo con datasets propios en una sola GPU consumer.
- Experimentación con contexto largo: la configuración YaRN permite probar tareas de recuperación de información en ventanas extensas, aunque la calidad real no está evaluada.
- Prototipado de asistentes conversacionales en inglés: su tamaño reducido permite desplegarlo en entornos con recursos limitados para demos y pruebas internas.
- Análisis y ayuda con código en tareas ligeras: puede asistir en explicación de fragmentos de código o generación de snippets simples, siempre con revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2 GB para los pesos (≈1B parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica, entre 2,5 y 4 GB según longitud de contexto.
- En cuantización de 8 bits: alrededor de 1,2-1,5 GB; en 4 bits: alrededor de 0,8-1 GB (estimaciones basadas en el tamaño, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer con ≥4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090) para inferencia en bfloat16 o cuantizada; A100/H100 no son necesarias.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 4 GB o más.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag presente), endpoints compatibles; no se mencionan GGUF, llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qemma-Q1.7B | ~1B (999.891.712) | 242.144 (YaRN) | osl-3.0 | Hugging Face | Fusión Gemma-3 1B + Qwen3-1.7B, solo inglés |
| Qwen/Qwen3-1.7B | 1.7B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face | Modelo base original de la atención |
| google/gemma-3-1b-it | ~1B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face | Modelo base original del backbone |
| Gemma-3 1B (variante estándar) | ~1B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face | Alternativa directa sin fusión |

No hay datos de rendimiento comparativo publicados para Qemma-Q1.7B, por lo que la comparativa se limita a parámetros, contexto declarado y licencia.

## Limitaciones y advertencias

- Riesgo de alucinación reconocido explícitamente por el autor; no apto para decisiones críticas de seguridad, médicas, legales o financieras.
- Solo soporta inglés; no hay evaluación de otros idiomas.
- La fusión de arquitecturas heterogéneas puede introducir inestabilidades numéricas o degradación de calidad no documentada; no hay benchmarks que la respalden.
- El contexto declarado de 242.144 posiciones con YaRN no está validado empíricamente en la información disponible.
- Licencia OSL-3.0: es necesario revisar sus términos antes de uso comercial; no se detallan restricciones concretas en la ficha.
- El modelo se entrenó con muy pocos pasos (≈512 warm-start + 8 post-fusión + ≈256 SFT), lo que sugiere un ajuste limitado y posiblemente insuficiente para tareas complejas.
- La model card incluye referencias a un marco teórico propio (Discrepancy Calculus) sin validación externa; debe tratarse como material de investigación, no como garantía de calidad.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que requieran esas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-Q1.7B
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Discrepancy Calculus: Foundations and Core Theory: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Three Teachers to Dual Cognition: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo base Gemma-3-1b-it: https://huggingface.co/google/gemma-3-1b-it
- Dataset ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset MathInstruct: https://huggingface.co/datasets/TIGER-Lab/MathInstruct
- Repositorio TRL: https://github.com/huggingface/trl
