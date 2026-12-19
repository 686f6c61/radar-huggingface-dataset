# ukisai/Swift-1.5-Qwen3.8-27b

## Resumen

Swift 1.5 Qwen3.8-27B es un ajuste fino (derivado) de Qwen/Qwen3.8-27B desarrollado por UkisAI, orientado a razonamiento eficiente en tokens. Su propuesta central es reducir el consumo de tokens de razonamiento un 58,5 % respecto al modelo base manteniendo (y según el autor, superando ligeramente en un 0,35 %) la precisión, lo que se traduce en una aceleración de hasta 1,95× en varias tareas.

El modelo tiene 27.781.427.952 parámetros (≈27,8 B) en pesos safetensors, con pipeline image-text-to-text, por lo que hereda capacidades multimodales de entrada (imagen y texto) del modelo base. Se distribuye bajo la licencia propietaria swift-open-license-1.0, con acceso restringido (gated) y opción de licencia empresarial.

Es relevante para desarrolladores y equipos de investigación que despliegan modelos de razonamiento en producción y necesitan controlar el coste por consulta: menos tokens de pensamiento implican menor latencia y menor gasto en inferencia sin renunciar a tareas de código y agentes de largo horizonte, que son el foco declarado del post-entrenamiento de esta versión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivado de Qwen/Qwen3.8-27B; detalles internos de capas no disponibles |
| Parametros totales | 27.781.427.952 (≈27,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (repositorios GGUF y GSQ-RCO GGUF publicados por el autor); safetensors en el repo principal |
| Idiomas soportados | no disponible |
| Licencia | swift-open-license-1.0 (categoría "other", acceso gated) |
| Formato de pesos | safetensors (transformers); GGUF en repositorios derivados |

## Arquitectura y entrenamiento

El modelo es un ajuste fino post-entrenado sobre Qwen/Qwen3.8-27B, con relación declarada `finetune`. La innovación principal descrita por el autor es un método de compresión del razonamiento: identificar los tokens asociados a "sobrepensamiento patológico" y penalizarlos sin atacar directamente la longitud del razonamiento, para después recuperar precisión mediante RL y OPD (on-policy distillation). El resultado declarado es una reducción del 58,5 % en tokens de pensamiento con una mejora de 0,35 % en puntuación agregada frente al base.

Swift 1.5 se construye a partir de Swift 1.0 (el modelo anterior del autor, con más de 350 000 descargas), escalando el post-entrenamiento con foco en tareas de largo horizonte, agentes y código, lo que se refleja en las mejoras reportadas en LiveCodeBench y Terminal Bench 2.1. El autor publica el dataset de entrenamiento (ukisai/Qwen3.8-27B-multi-turn-agent-sft), aunque advierte que no se usa tal cual, sino re-muestreado y convertido en entornos de RL. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO convencional más allá del RL y OPD mencionados.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento eficiente en tokens (etiquetas think), con reducción declarada del 58,5 % de tokens de pensamiento.
- Generación de código, incluyendo proyectos completos de varios ficheros (demo de un juego 3D generado en 11,39 minutos frente a 104,6 minutos del base).
- Tareas agénticas de largo horizonte y uso de terminal (evaluado en Terminal Bench 2.1).
- Entrada multimodal imagen-texto (pipeline image-text-to-text heredado del base).
- Conversación multi-turno (etiqueta conversational; dataset de SFT multi-turno agéntico publicado).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Agentes de terminal y automatización de sistemas: el modelo está entrenado específicamente para tareas de terminal y largo horizonte (Terminal Bench 2.1), por lo que encaja en pipelines que ejecutan comandos, interpretan salidas y corrigen errores de forma iterativa con menos tokens de razonamiento y menor latencia.
- Generación de código en producción: su rendimiento en LiveCodeBench y la demo de generación de un juego 3D completo lo hacen adecuado para asistentes de código que deben producir proyectos funcionales en una sola pasada, con coste por consulta reducido gracias a la eficiencia en tokens.
- Asistentes conversacionales multi-turno: el ajuste sobre datos conversacionales y agénticos permite mantener diálogos con historial; la reducción de tokens de pensamiento baja el coste de cada turno en despliegues con muchas sesiones concurrentes.
- Análisis de imágenes con salida textual: al heredar el pipeline image-text-to-text del base, puede usarse para describir, extraer información o responder preguntas sobre imágenes dentro de flujos documentales.
- Evaluación y prototipado de investigación sobre eficiencia de razonamiento: el método de penalización de tokens de sobrepensamiento y el dataset publicado permiten reproducir o comparar estrategias de compresión de cadenas de pensamiento.
- Despliegue en infraestructura con presupuesto de latencia ajustado: la aceleración declarada de 1,95× en varias tareas permite servir el modelo en GPUs de gama media-alta con cuantización GGUF, reduciendo el tiempo de respuesta percibido por el usuario.
- Enrutado de consultas complejas en sistemas RAG o de soporte técnico: el modelo puede razonar sobre contexto recuperado y decidir acciones, con un coste de tokens de pensamiento inferior al de un modelo de razonamiento estándar de tamaño similar.

## Benchmarks y rendimiento

Resultados publicados por el autor (porcentajes agregados finales, mismos protocolos de evaluación para ambos modelos):

| Benchmark | Qwen3.8-27B (base) | Swift 1.5 | Cambio |
|---|---|---|---|
| Puntuación agregada (según el autor) | referencia | +0,35 % | mejora |
| Tokens de pensamiento | referencia | −58,5 % | reducción |
| Aceleración en varias tareas | 1× | 1,95× | mejora |
| LiveCodeBench | no disponible en el extracto | mejora declarada | mejora |
| Terminal Bench 2.1 | no disponible en el extracto | mejora declarada | mejora |
| Demo de generación de juego 3D (tiempo de construcción) | 104,6 minutos | 11,39 minutos | ≈9,2× más rápido |

No se han publicado en la información disponible las cifras numéricas concretas por benchmark (MMLU, HumanEval, GSM8K, etc.); solo se indican las comparativas agregadas y cualitativas anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27,8 B de parámetros, en FP16/BF16 se requieren aproximadamente 56 GB de VRAM (coherente con un repo de 55,6 GB); en cuantización GGUF de 8 bits, en torno a 28-30 GB; en 4 bits, aproximadamente 15-17 GB. Estimaciones basadas en el tamaño de parámetros, no publicadas por el autor.
- GPU recomendadas: A100 80 GB o H100 para FP16/BF16; A100 40 GB o L40S/A6000 para cuantizaciones de 8 bits; RTX 4090 (24 GB) viable con cuantización de 4 bits.
- Cabe en GPU de consumo: sí, con cuantización GGUF de 4 bits en tarjetas de 24 GB (RTX 3090/4090) o de 16 GB con cuantizaciones más agresivas.
- Opciones de despliegue: transformers (librería declarada), llama.cpp/Ollama mediante los repositorios GGUF del autor, y servidores compatibles con endpoints (etiqueta endpoints_compatible); vLLM y TGI no se mencionan explícitamente.
- Latencia y throughput: no disponibles de forma numérica; el autor declara una aceleración de 1,95× en varias tareas respecto al base gracias a la reducción de tokens de pensamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift 1.5 Qwen3.8-27B | ≈27,8 B | no disponible | +0,35 % sobre base; −58,5 % tokens de pensamiento; 1,95× más rápido | swift-open-license-1.0 (gated) | Hugging Face, GGUF y GSQ-RCO GGUF |
| Qwen3.8-27B (base) | ≈27 B | no disponible | referencia | licencia de Qwen (no detallada aquí) | Hugging Face |
| Swift 1.0 Qwen3.8-27B | ≈27 B | no disponible | inferior a Swift 1.5 según el autor; 350 000+ descargas | swift-open-license (versión anterior) | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo hereda los del base Qwen3.8-27B, no documentados en la información proporcionada.
- Riesgo de alucinación: no cuantificado; la compresión de tokens de razonamiento puede afectar a tareas que requieren cadenas de pensamiento largas, aunque el autor declara mantener la precisión.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados en la información disponible.
- Restricciones de licencia: licencia propietaria swift-open-license-1.0 con acceso restringido (gated); es necesario revisar el texto de la licencia y, para uso comercial o empresarial, contactar con el autor para licencia enterprise.
- Caveats para producción: el acceso gated requiere aceptar condiciones en Hugging Face; los benchmarks publicados son agregados y no incluyen cifras por tarea; el modelo es un derivado de terceros, por lo que las obligaciones de la licencia del base Qwen3.8-27B pueden aplicar adicionalmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Licencia: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b/blob/main/LICENSE
- GGUF: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GGUF
- GSQ-RCO GGUF: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Swift 1.0: https://huggingface.co/ukisai/Swift-Qwen3.8-27b
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/ukisai/Qwen3.8-27B-multi-turn-agent-sft
- Web del autor: https://ukisai.com
- Página de producto: https://ukisai.com/products/swift
- Demo interactiva: https://ukisai.com/swift-games/27b
