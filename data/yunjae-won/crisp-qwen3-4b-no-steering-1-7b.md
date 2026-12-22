# yunjae-won/CRISP-Qwen3-4B-No-Steering-1.7B

## Resumen

CRISP-Qwen3-4B-No-Steering-1.7B es un ajuste fino (finetune) del modelo Qwen3-4B de Alibaba, publicado por el usuario yunjae-won en el marco del proyecto CRISP (Contrastive Rewards from Instruction-Steered Policies). El modelo se entrena mediante destilación contrastiva de conocimiento, donde la señal de recompensa es la diferencia de log-probabilidades por token entre dos políticas maestras: Qwen3-14B (numerador) y Qwen3-1.7B (denominador), ambas evaluadas con el prompt estándar de matemáticas. La variante "No Steering" indica que no se aplica guiado de instrucciones a las políticas que generan la recompensa.

El modelo se especializa en razonamiento matemático y se entrena sobre el split de matemáticas de OpenThoughts (30.000 ejemplos), con un coeficiente KL de 1 y 50 pasos de entrenamiento. Su relevancia radica en que ejemplifica una técnica de destilación contrastiva que aprovecha maestros peores como contraste para mejorar el estudiante, un enfoque propuesto en el artículo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (ICLR 2027). El checkpoint reportado en el artículo es `step-50`, con una precisión media Accuracy@12 del 31,33% en un conjunto de benchmarks matemáticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3-4B, no se detalla en la model card) |
| Parametros totales | 4.022.468.096 (~4,02B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 16,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de aproximadamente 4.022 millones de parámetros. El entrenamiento es un ajuste fino por destilación contrastiva: la recompensa se define como la diferencia de log-probabilidades por token entre Qwen3-14B y Qwen3-1.7B, ambas políticas evaluadas con el prompt estándar de matemáticas. La variante "No Steering" implica que las políticas maestras no reciben guiado de instrucciones. Se emplea un coeficiente KL (β) de 1 y 50 pasos de entrenamiento sobre el split de matemáticas de OpenThoughts (`yunjae-won/openthoughts_math_30k_opsd_split`).

El método se describe en el artículo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (ICLR 2027, arXiv:2612.15491). La innovación técnica principal es el uso de un maestro peor (Qwen3-1.7B) como denominador en la recompensa contrastiva, lo que permite señalar errores paso a paso en lugar de depender únicamente de la señal del maestro fuerte. El repositorio incluye checkpoints etiquetados cada 10 pasos (`step-10` a `step-50`), y la rama `main` apunta a `step-50`.

## Capacidades

- Generación de texto y razonamiento matemático, con especialización en problemas de competición (AMC23, AIME24, AIME25, HMMT25).
- Razonamiento paso a paso en el dominio matemático, potenciado por la destilación contrastiva.
- Modo de pensamiento desactivable: la evaluación reportada se realizó con el modo thinking deshabilitado.
- Generación conversacional (tag `conversational` en el Hub).
- Compatibilidad con `text-generation-inference` y endpoints compatibles según los tags del Hub.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Resolución de problemas matemáticos de competición: el modelo está entrenado específicamente para razonamiento matemático y reporta un 31,33% de Accuracy@12 en benchmarks como AIME y HMMT, lo que lo hace adecuado para tareas de resolución de problemas con verificación por muestreo múltiple.
- Generación de soluciones paso a paso para plataformas educativas: la destilación contrastiva con maestros peores como señal refuerza la corrección de pasos intermedios, útil para tutoría matemática automatizada.
- Evaluación de técnicas de destilación: el modelo sirve como referencia reproducible para investigadores que quieran comparar métodos de destilación contrastiva frente a destilación estándar sobre Qwen3-4B.
- Investigación en RLHF/DPO con recompensas contrastivas: el checkpoint permite reproducir experimentos del artículo CRISP con diferentes números de pasos (`step-10` a `step-50`).
- Integración en pipelines de generación con TGI: los tags del Hub indican compatibilidad con `text-generation-inference` y endpoints compatibles, facilitando el despliegue en infraestructura de inferencia estándar.
- Benchmarking de razonamiento matemático con muestreo múltiple: la configuración de evaluación (12 completions, temperatura 1.0, top-p 1.0, 16.384 tokens nuevos) es directamente reproducible para comparar modelos del mismo tamaño.
- Base para ajustes finos posteriores en dominios STEM: al ser un finetune de Qwen3-4B con foco matemático, puede servir como punto de partida para especializaciones adicionales.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Accuracy@12 media (AMC23, AIME24, AIME25, HMMT25 Feb, HMMT25 Nov) | 31,33% (step-50) |

Condiciones de evaluación: modo thinking deshabilitado, 12 completions por problema, temperatura 1.0, top-p 1.0, sin corte top-k, límite de 16.384 tokens nuevos. No se han publicado resultados desglosados por benchmark ni comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8-9 GB para los pesos (4,02B parámetros), más overhead de activaciones y KV cache; el repo de 16,1 GB sugiere pesos en bf16 o safetensors sin cuantizar.
- VRAM estimada con cuantización de 8 bits: ~4-5 GB; con 4 bits: ~2,5-3 GB (estimaciones basadas en el tamaño de parámetros, no confirmadas por el autor).
- GPU recomendadas: A100, H100 o L40S para inferencia en bf16 con contexto largo; RTX 4090 (24 GB) para bf16 con margen amplio.
- Cabe en GPU de consumo: sí, en RTX 4090 y potencialmente en GPUs de 12-16 GB con cuantización.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag del Hub), endpoints compatibles. No se mencionan llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-No-Steering-1.7B | ~4,02B | no disponible | 31,33% Accuracy@12 (media matemática) | no disponible | Hugging Face (0 descargas) |
| Qwen3-4B (base) | ~4B | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| Qwen3-1.7B (maestro denominador) | ~1,7B | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| Qwen3-14B (maestro numerador) | ~14B | no disponible | no disponible en esta ficha | no disponible | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe verificarse antes de desplegar en producción.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingüe más allá de lo que herede de Qwen3-4B.
- Longitud de contexto no disponible: no se puede planificar el uso con documentos largos sin verificar la configuración del modelo base.
- Especialización estrecha: el entrenamiento se centra en matemáticas; el rendimiento en otras tareas (código, conversación general) no está documentado y puede degradarse respecto al base.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar pasos matemáticos plausibles pero incorrectos; la evaluación con Accuracy@12 sugiere que la tasa de acierto es moderada (31,33%).
- Checkpoint de solo 50 pasos: el ajuste es breve, lo que puede limitar la magnitud de la mejora frente al base.
- Modelo con 0 descargas y 0 likes: no hay evidencia comunitaria de validación independiente.
- El artículo asociado (ICLR 2027) y el identificador arXiv:2612.15491 deben verificarse; la fecha del repositorio (diciembre de 2026) es coherente con un artículo futuro, pero conviene confirmar su disponibilidad.
- No se documentan sesgos conocidos ni restricciones específicas de uso en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-No-Steering-1.7B
- Checkpoint step-50: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-No-Steering-1.7B/tree/step-50
- Artículo: https://arxiv.org/abs/2612.15491
- Colección CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Dataset de entrenamiento: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
