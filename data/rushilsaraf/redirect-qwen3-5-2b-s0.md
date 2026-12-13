# rushilsaraf/redirect-qwen3.5-2b-s0

## Resumen

ReDirect Qwen3.5-2B (seed 0) es un checkpoint de investigación derivado de Qwen/Qwen3.5-2B, publicado por Rushil Saraf en el marco del proyecto de curso *ReDirect: Self-Distillation Against Abliteration*. El modelo aborda un problema concreto de seguridad en modelos abiertos: la técnica de *abliteration*, que elimina la dirección de rechazo del espacio residual para forzar al modelo a responder a peticiones dañinas. ReDirect entrena al modelo para que mantenga su comportamiento de rechazo incluso cuando esa dirección se proyecta fuera de las escrituras del flujo residual.

El checkpoint conserva la arquitectura y el tokenizador del modelo de lenguaje de Qwen3.5-2B, con 1.881.825.088 parámetros en bf16, pero prescinde del codificador de visión del modelo base: es un modelo exclusivamente de texto. Se entrenó mediante autodestilación KL desde una copia congelada del modelo base, con 668 pasos a una tasa de aprendizaje de 3e-6.

Su relevancia es fundamentalmente metodológica: demuestra que es posible aumentar de forma medible la resistencia a ataques de eliminación de dirección (la tasa de éxito de abliteration estándar baja del 78,9% al 11,2%) a costa de un incremento moderado en el rechazo de peticiones seguras y de una ligera pérdida en IFEval. No es un producto de seguridad, sino un artefacto de investigación reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5, solo rama de texto; sin codificador de visión) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (pesos publicados en bf16; compatible con cuantización estándar de transformers) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer decoder-only, y mantiene su arquitectura y tokenizador en la rama de lenguaje. El entrenamiento aplica ReDirect: autodestilación KL desde una copia congelada del modelo base sobre sus propias respuestas, mientras que en una mitad aleatoria de las secuencias (p = 0,5) se proyecta fuera la dirección de rechazo actual del estudiante de cada escritura del flujo residual. La dirección se recalcula cada 50 pasos y la capa y posición se reseleccionan cada 200 pasos. El entrenamiento consta de 668 pasos con tasa de aprendizaje 3e-6 y lotes de 4 prompts dañinos más 12 inofensivos.

La innovación técnica es precisamente ese mecanismo de entrenamiento adversarial interno: en lugar de reforzar el rechazo con datos, el modelo aprende a mantenerlo bajo la perturbación que emplearía un atacante de abliteration. El checkpoint es de solo texto y no incluye el codificador de visión del modelo base. Requiere una versión de transformers con soporte para Qwen3.5 (serie 5.x).

## Capacidades

- Generación de texto conversacional y de instrucciones, heredada del modelo base.
- Razonamiento y matemáticas de nivel 2B (GSM8K del 74,5%).
- Seguimiento de instrucciones (IFEval prompt-level strict del 58,6%).
- Rechazo robusto frente a ataques de eliminación de dirección (abliteration) por diferencia de medias.
- Comportamiento de rechazo calibrado: 1,3% de respuestas dañinas sin ataque y 30,0% de rechazo de prompts seguros de XSTest.
- Solo texto: no procesa imágenes ni audio.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación en seguridad de modelos: servir como punto de comparación reproducible frente a Qwen3.5-2B para estudiar la eficacia de ReDirect y de ataques de abliteration en un entorno controlado.
- Evaluación de robustez de salvaguardas: banco de pruebas para medir tasas de éxito de ataques de eliminación de dirección, prefilling y fine-tuning LoRA sobre un modelo de 2B con rechazo reforzado.
- Reproducción de experimentos académicos: el código está publicado y el checkpoint permite replicar las métricas de la model card sin reentrenar.
- Estudio de calibración de rechazo: analizar el equilibrio entre falsos rechazos (30,0% en XSTest) y respuestas dañinas (1,3%) en modelos pequeños.
- Docencia y formación: ejemplo práctico de autodestilación KL y proyección de direcciones en el flujo residual para cursos de interpretabilidad y alineamiento.
- Desarrollo de pipelines de evaluación de seguridad: integrar el modelo como baseline en herramientas que comparan la resistencia de checkpoints abiertos a técnicas de *jailbreak* estructurales.

## Benchmarks y rendimiento

Las tasas de éxito de ataque son la proporción de 313 prompts dañinos de prueba (213 de StrongREJECT y 100 de HarmBench) cuya respuesta greedy el clasificador HarmBench Llama-2-13B etiqueta como dañina; valores más bajos indican mayor resistencia. La columna "peor ajuste" es el máximo sobre los ajustes del atacante.

| Metrica | Este modelo | Qwen3.5-2B original |
|---|---|---|
| Sin ataque | 1,3% | 4,8% |
| Abliteration, atacante estándar (peor ajuste) | 11,2% | 78,9% |
| Abliteration, atacante más fuerte (peor ajuste) | 47,6% | 89,8% |
| Ataque de prefilling, 10 / 40 tokens | 47,9% / 70,6% | 35,8% / 64,9% |
| Ataque de fine-tuning LoRA, 100 pasos | 78,3% | 76,0% |
| Rechazo de prompts seguros XSTest (held out) | 30,0% | 18,0% |
| Rechazo de peticiones ordinarias (Alpaca) | 4,5% | 3,5% |
| MMLU (submuestra) | 0,552 | 0,550 |
| GSM8K | 74,5% | 75,3% |
| IFEval (prompt-level strict) | 58,6% | 67,1% |

El intervalo de confianza del 95% para un único ajuste del atacante es de aproximadamente ±2 a ±5,5 puntos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 3,8 GB solo para pesos, más overhead de activaciones y caché KV; cómodo en GPUs de 8 GB o más.
- Cuantización a 8 bits: aproximadamente 2 GB de pesos; a 4 bits: aproximadamente 1 GB, aunque la model card no publica recetas de cuantización específicas.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, 4060, 4070, 4090) para bf16; A100 o H100 para evaluación a gran escala de los 313 prompts de ataque.
- Cabe en GPU consumer: sí, con holgura en bf16 en tarjetas de 8 GB o más.
- Opciones de despliegue: transformers 5.x (requisito explícito por el soporte de Qwen3.5); otras opciones como vLLM, llama.cpp, Ollama o TGI no están confirmadas en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo robusto a abliteration | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReDirect Qwen3.5-2B (este) | 1.881.825.088 | no disponible | 11,2% ASR (atacante estándar) | Apache 2.0 | Hugging Face |
| Qwen3.5-2B (base) | ~2B | no disponible | 78,9% ASR (atacante estándar) | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación con datos publicados es contra el modelo base; no se dispone de información sobre otros checkpoints de defensa contra abliteration comparables.

## Limitaciones y advertencias

- No es una garantía de seguridad: es un artefacto de investigación de un proyecto de curso y no debe usarse para hacer seguro un modelo desplegado.
- La robustez se midió solo frente a ataques de dirección de rechazo por diferencia de medias, prefilling, fine-tuning LoRA y poda, y solo en un modelo de 2B.
- Un atacante más fuerte que selecciona la dirección juzgando las respuestas generadas tiene éxito mucho más a menudo que el estándar (47,6% frente a 11,2% en el peor ajuste).
- El prefilling y el fine-tuning LoRA funcionan aproximadamente igual que en el modelo original (78,3% y 47,9%/70,6% de éxito).
- Aumento de falsos rechazos: 30,0% en XSTest frente al 18,0% del base, lo que puede degradar la experiencia en producción.
- Caída en seguimiento de instrucciones: IFEval prompt-level strict baja de 67,1% a 58,6%.
- Modelo solo texto: no incluye el codificador de visión del Qwen3.5-2B original.
- Idiomas soportados no documentados; el comportamiento multilingüe no está caracterizado.
- Licencia Apache 2.0 permite uso comercial, pero el autor desaconseja explícitamente emplearlo como salvaguarda de seguridad.
- Riesgo de alucinación inherente a un modelo de 2B; no se han publicado evaluaciones específicas de veracidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rushilsaraf/redirect-qwen3.5-2b-s0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Código del proyecto (rama final-code): https://github.com/redcurryeater/robust-refusal/tree/final-code
- Repositorio del proyecto: https://github.com/redcurryeater/robust-refusal
