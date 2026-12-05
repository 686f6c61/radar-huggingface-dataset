# RodrigoFlorencio/UserLM-for-health-PTBR-Qwen3-8B-LoRA

## Resumen

UserLM-for-health-PTBR-Qwen3-8B-LoRA es un adaptador LoRA sobre Qwen/Qwen3-8B-Base desarrollado por RodrigoFlorencio que implementa un "User Language Model" (UserLM): en lugar de responder preguntas, genera la pregunta que haría un paciente brasileño dado un intent clínico (patología o descripción de síntomas) inyectado en el mensaje de sistema. El modelo produce portugués brasileño coloquial con oralidad y erratas reales, imitando el registro de foros y portales de salud.

El adaptador se entrena siguiendo la receta "Flipping the Dialogue" (arXiv 2510.06552), con pérdida calculada únicamente sobre el turno del usuario (completion_only_loss) y partiendo del checkpoint base, no del instruct. El corpus de entrenamiento son 33.957 preguntas únicas de pacientes sobre 62 patologías, extraídas de páginas públicas brasileñas y publicadas como dataset RodrigoFlorencio/duvidas-saude-ptbr.

Su relevancia es práctica: permite generar datos sintéticos de usuario para entrenar y evaluar sistemas de triaje médico, simuladores de paciente y pipelines de diálogo sanitario en portugués, un idioma con escasa cobertura en modelos de simulación de usuario. El adaptador ocupa 1.1 GB y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA sobre q/k/v/o/gate/up/down |
| Parametros totales | 8B (modelo base Qwen3-8B-Base) + adaptador LoRA r=32, alpha=32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (longitud de secuencia de entrenamiento); ventana nativa del base no disponible en la informacion |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors, base en bf16 segun model card) |
| Idiomas soportados | portugues (pt), con sesgo a portugues brasileño coloquial |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar Qwen/Qwen3-8B-Base por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-8B-Base, un transformer decoder-only de 8.000 millones de parametros. El entrenamiento usa LoRA con r=32 y alpha=32 sobre las proyecciones q, k, v, o, gate, up y down, mediante TRL 1.17.1. Se realizaron 3 epocas (1.434 pasos) con batch efectivo de 64, secuencia de 2048 tokens, learning rate 2e-4 con scheduler cosine y warmup de 40 pasos, sobre una unica GPU A10G Large durante aproximadamente 5 horas y 4 minutos.

La innovacion clave es la receta "Flipping the Dialogue": la perdida se calcula solo sobre la completion (la pregunta del paciente), no sobre el prompt de sistema que contiene el intent. El prompt se construye con el formato ChatML de Qwen y se abre directamente en el turno de usuario, sin `add_generation_prompt`. El corpus son 33.957 preguntas unicas sobre 62 patologias, deduplicadas por 7-gram y divididas 90/5/5 por hilo de conversacion. La perdida de entrenamiento bajo de 2.864 a 1.831 (minimo 1.791) y la de evaluacion de 2.153 a 2.086, con minimo de 2.069 en el paso 800, lo que sugiere un sobreajuste leve en las ultimas epocas; la model card indica que 2 epocas seria el punto optimo. La precision de token final fue de 0.595.

## Capacidades

- Generacion de preguntas de paciente en portugues brasileño coloquial a partir de un intent clinico en el mensaje de sistema.
- Reproduccion de oralidad y erratas reales del registro escrito informal de portales de salud.
- Simulacion de usuario para dialogos de dominio sanitario (no responde como asistente medico).
- Diversidad controlada: 1−Jaccard medio de 0.82–0.90 entre preguntas del mismo intent, frente a ~0.94 en humanos reales del paper.
- Cumplimiento de guardrails de generacion en 94 de 96 muestras evaluadas.
- No soporta tool calling, function calling, agentes multi-paso ni vision de forma nativa en este adaptador.
- Capacidad multilingue limitada al portugues; el base es multilingue pero el adaptador esta especializado en pt-BR.

## Casos de uso

- Generacion de datos sinteticos de paciente para entrenar sistemas de triaje: el modelo produce miles de formulaciones distintas de una misma duda clinica, lo que permite aumentar la cobertura del entrenamiento sin recolectar datos reales adicionales.
- Evaluacion de asistentes medicos conversacionales: se inyecta un intent y se obtienen preguntas realistas para probar la robustez del asistente ante erratas, oralidad y ambiguedad del lenguaje del paciente.
- Simulacion de paciente en entornos de formacion clinica: el modelo encarna a un paciente brasileño con un cuadro concreto y responde con el registro esperado en una consulta simulada.
- Pruebas de carga y red teaming de portales de salud: generacion masiva de consultas de usuario para validar filtros de moderacion, deteccion de temas sensibles y flujos de derivacion.
- Investigacion en linguistica de corpus sanitario: estudio de variacion dialectal y registro en la formulacion de sintomas en portugues brasileño.
- Aumento de datos para clasificadores de intencion medica: las preguntas generadas sirven como ejemplos etiquetados por patologia para entrenar modelos de enrutamiento o clasificacion.
- Generacion de FAQs de paciente para portales y chatbots: a partir de una patologia se obtienen las preguntas mas probables que haria un usuario, utiles para disenar la base de conocimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card reporta metricas propias de entrenamiento y evaluacion:

| Metrica | Valor |
|---|---|
| Train loss inicial | 2.864 |
| Train loss final | 1.831 (minimo 1.791) |
| Eval loss inicial | 2.153 |
| Eval loss final | 2.086 |
| Eval loss minimo | 2.069 (paso 800) |
| Precision de token final | 0.595 |
| Muestras que pasan guardrails | 94/96 |
| Diversidad media (1−Jaccard) | 0.82–0.90 |
| Entropia final | 1.857 |

## Requisitos de hardware

- VRAM estimada para inferencia: el base Qwen3-8B en bf16 requiere aproximadamente 16 GB; en cuantizacion de 8 bits unos 9 GB; en 4 bits unos 5-6 GB. El adaptador LoRA anade un consumo marginal (1.1 GB en disco, menos en memoria).
- GPU recomendadas: A100 40/80 GB o H100 para produccion en bf16 con lotes grandes; A10G, L4 o RTX 4090 (24 GB) suficientes para inferencia en bf16 de una sola peticion.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en bf16, y en GPUs de 8-12 GB si se cuantiza el base a 4 u 8 bits.
- Opciones de despliegue: transformers + peft (referencia de la model card), vLLM con soporte de adaptadores LoRA, TGI con adaptadores, y llama.cpp/Ollama si se fusiona el adaptador en el base y se convierte a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles. El entrenamiento se completo en una A10G Large en ~5 h 04 min para 1.434 pasos con batch efectivo 64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UserLM-for-health-PTBR-Qwen3-8B-LoRA | 8B + LoRA r=32 | 2048 (entrenamiento) | Simulacion de paciente pt-BR sanitario | Apache 2.0 | Hugging Face, 114 descargas |
| Qwen/Qwen3-8B-Base | 8B | no disponible | LLM base multilingue generalista | Apache 2.0 | Hugging Face |
| Modelos UserLM del paper "Flipping the Dialogue" | no disponible | no disponible | Simulacion de usuario (paper) | no disponible | no disponible |

No se dispone de otros adaptadores UserLM publicos comparables en portugues para salud en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no es un asistente medico: genera preguntas de paciente, no respuestas ni diagnosticos. No debe usarse como sistema de consejo clinico.
- Sobreajuste leve en las ultimas epocas (eval loss minimo en el paso 800 frente al final en 1.434); la model card recomienda 2 epocas.
- Precision de token de 0.595 y entropia de 1.857 indican una distribucion de salida relativamente plana; la calidad depende fuertemente de los hiperparametros de muestreo (temperatura 1.0, top_p 0.8).
- Requiere guardrails externos: parada en `<|im_start|>` ademas de `<|im_end|>`, `min_new_tokens=1` y scrub de codepoints no latinos, ya que el base es multilingue y puede filtrar caracteres de otros alfabetos.
- Ambito limitado a 62 patologias y a portugues brasileño; el rendimiento fuera de ese dominio o en portugues europeo no esta evaluado.
- Riesgo de alucinacion en la formulacion de sintomas: puede generar cuadros clinicos incoherentes con el intent proporcionado.
- Sesgos potenciales derivados del corpus (paginas publicas de internet), con posible sobrerrepresentacion de ciertas patologias o registros.
- Licencia Apache 2.0 permite uso comercial, pero el uso en contextos sanitarios exige validacion clinica y cumplimiento de normativa de datos y dispositivos medicos.
- Depende del checkpoint base Qwen3-8B-Base, que debe descargarse y cargarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RodrigoFlorencio/UserLM-for-health-PTBR-Qwen3-8B-LoRA
- Dataset de entrenamiento: https://huggingface.co/datasets/RodrigoFlorencio/duvidas-saude-ptbr
- Metricas del dataset: https://huggingface.co/datasets/RodrigoFlorencio/duvidas-saude-ptbr/tree/main/metrics
- Implementacion de guardrails: https://huggingface.co/datasets/RodrigoFlorencio/duvidas-saude-ptbr/blob/main/spaces/userlm_core.py
- Paper "Flipping the Dialogue": https://arxiv.org/abs/2510.06552
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
