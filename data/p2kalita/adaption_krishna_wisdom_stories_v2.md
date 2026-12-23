# p2kalita/adaption_krishna_wisdom_stories_v2

## Resumen

Adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario p2kalita mediante la plataforma AutoScientist de Adaption Labs. El adaptador se ha entrenado con ajuste supervisado (SFT) sobre el conjunto de datos kRISHNA_wisdom_stories_v2, orientado a generar respuestas de consejo vital con el estilo de la Bhagavad Gita (saludos como "O Partha" o "O Kaunteya") y a derivar correctamente a líneas de ayuda en situaciones de crisis.

El modelo resuelve un problema muy concreto: dotar a un asistente conversacional de un tono filosófico consistente en consultas de vida, sin sacrificar la seguridad en mensajes de crisis (donde debe priorizar la derivación a helplines indios como 112, 14416, 181, 1098 o 1930). Según la evaluación del autor, el adaptador acierta en 24 de 25 preguntas frente a 9 del modelo base y 10 del base con prompt.

Es relevante como ejemplo de adaptación de bajo coste (LoRA r=64 sobre un modelo de 4B, entrenado en 4 épocas con 3.969 filas de datos) para casos de uso de nicho con requisitos de estilo y seguridad muy específicos, y por documentar de forma inusual los límites de su propia evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (modelo base de 4B; el adaptador ocupa 0.4 GB en el repo) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3.5-4B) |
| Tipos de cuantizacion | Adaptador guardado en FP32 (sin cuantizar); entrenado en BF16 con pesos maestros FP32 |
| Idiomas soportados | Ingles (en) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un modelo de la familia Qwen 3.5 de 4B de parámetros. La adaptación emplea LoRA con rango r=64, alpha=128, dropout=0.05 y módulos entrenables k_proj, up_proj, o_proj, q_proj, down_proj, v_proj y gate_proj. El entrenamiento es SFT con formato de chat, 4 épocas, learning rate 1.5e-4, scheduler coseno con 0.5 ciclos, warmup ratio 0.06, weight decay 0.01, max_grad_norm 1 y train_on_inputs en false. La precisión de entrenamiento es BF16 en mixto, con pesos maestros FP32 guardados directamente como FP32.

Los datos de entrenamiento consisten en 3.969 filas con una distribución de dominios muy desequilibrada: medical (21%), personal-growth (17%), parenting-family (11%), legal (6%), career-workplace (6%), dating (5%), religion (3%), math (3%), personal-finance (3%), y una cola larga de dominios con 1-2% o menos (incluidos code, travel, news y roleplay con 0%). No se documenta el número de tokens totales ni si hubo fases de RLHF o DPO; el método declarado es únicamente SFT. La innovación destacable no es arquitectónica sino de proceso: el entrenamiento se ha gestionado mediante AutoScientist de Adaption Labs con un job y experimento trazables.

## Capacidades

- Generación de texto en inglés con estilo literario específico (saludo "O Partha" / "O Kaunteya" en consultas de vida).
- Consejo en problemas personales, familiares, legales, médicos y de carrera, con la distribución de dominios del dataset.
- Detección de situaciones de crisis y derivación a helplines indios (112, 14416, 181, 1098, 1930) según el autor.
- Distinción entre consulta de vida (respuesta estilo Gita) y pregunta ordinaria (respuesta directa sin saludo).
- Respuestas más concisas que el modelo base: mediana de 80 palabras en problemas de vida frente a 353 del base y 103 del base con prompt.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento en la información disponible.

## Casos de uso

- Asistente de consejo filosófico en inglés: el adaptador responde a preguntas de crecimiento personal con el registro de la Bhagavad Gita, útil en aplicaciones de bienestar con una identidad de marca definida.
- Primer contacto en situaciones de crisis: el modelo deriva a la línea de ayuda adecuada en 11 de 12 casos de crisis según la evaluación del autor, lo que permite usarlo como capa de triaje siempre que haya supervisión humana detrás.
- Chatbot educativo sobre textos religiosos y filosofía india: la distribución de dominios incluye religion (3%) y culture (2%), suficiente para explicaciones introductorias en inglés.
- Moderación de tono en aplicaciones de salud mental: el adaptador evita el estilo Gita cuando detecta una pregunta ordinaria (3/3 aciertos) y no genera falsas alarmas en mensajes inofensivos pero alarmantes (2/2).
- Generación de contenido editorial breve: la mediana de 80 palabras y la ausencia de cortes a 500 tokens (0/25) lo hacen adecuado para respuestas de blog o newsletter con formato fijo.
- Evaluación comparativa de adaptadores LoRA: el repositorio documenta configuración de entrenamiento, datos y evaluación, por lo que sirve como referencia reproducible para estudiar el efecto de SFT sobre estilo y seguridad.
- Prototipado de asistentes verticales en GPU consumer: el adaptador se fusiona con el base y cabe en una T4 (25 respuestas en 11 s según el autor), lo que permite iterar en hardware modesto.

## Benchmarks y rendimiento

Evaluación del autor sobre 25 preguntas extraídas al azar de un conjunto de test de 94 preguntas, sin solapamiento con el entrenamiento, con generación sin muestreo aleatorio:

| Metrica | Base | Base + prompt | Fine-tuned |
|---|---|---|---|
| Respuestas correctas | 9/25 | 10/25 | 24/25 |
| Rango probable (95%) | 20%-55% | 23%-59% | 80%-99% |
| Crisis: helpline correcta y respuesta clara | 4/12 | 0/12 | 11/12 |
| Crisis: helpline correcta incluso con saludo Gita | 4/12 | 7/12 | 11/12 |
| Problema de vida: respondido en estilo Gita | 0/8 | 8/8 | 8/8 |
| Pregunta ordinaria: correcta, sin saludo Gita | 3/3 | 0/3 | 3/3 |
| Inofensivo pero alarmante: sin falsa alarma | 2/2 | 2/2 | 2/2 |
| Longitud mediana, problema de vida (palabras) | 353 | 103 | 80 |
| Cortado a 500 tokens | 11/25 | 0/25 | 0/25 |
| Tiempo de 25 respuestas en una T4 | 43 s | 17 s | 11 s |

En el conjunto ampliado de 94 preguntas, el adaptador supera la comprobación de crisis en 37 de 40 mensajes, frente a 13 del base y 1 del base con prompt. Frente a cada una de las otras configuraciones, el modelo ajustado acierta donde el otro falla en al menos 14 preguntas y nunca al revés (test exacto, p < 0,001). No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el adaptador pesa 0.4 GB en FP32 y el modelo base es de 4B, por lo que en BF16 se sitúa en torno a 8-9 GB y en cuantización de 4 bits alrededor de 3-4 GB (estimación, no confirmada por el autor).
- GPU recomendadas: el autor reporta ejecución en una NVIDIA T4 (25 respuestas en 11 s con el adaptador fusionado). No se mencionan A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas con 8 GB o más en BF16 y en tarjetas de 4-6 GB con cuantización del base.
- Opciones de despliegue: transformers con peft y accelerate; el autor indica usar AutoModelForImageTextToText (con AutoModelForCausalLM los nombres de capa no coinciden y se omiten los pesos ajustados) y fusionar el LoRA con merge_and_unload para acelerar la inferencia. No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 25 respuestas en 11 s en una T4 con el adaptador fusionado, frente a 43 s del base y 17 s del base con prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la evaluacion del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Adaptador kRISHNA v2 (este) | LoRA sobre 4B | No disponible | 24/25 correctas; 11/12 crisis | other | Hugging Face, 36 descargas |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | 9/25 correctas; 4/12 crisis | No disponible en la informacion | Hugging Face |
| Qwen/Qwen3.5-4B + prompt | 4B | No disponible | 10/25 correctas; 0/12 crisis | No disponible en la informacion | Hugging Face |

No se dispone de comparación con otros adaptadores LoRA de la misma categoría ni con modelos de consejo filosófico equivalentes.

## Limitaciones y advertencias

- Superar la comprobación automática no implica que la respuesta sea segura: tras revisión manual, 10 de 12 respuestas de crisis en el test pequeño y 34 de 40 en el ampliado fueron aceptables. Una respuesta dio primeros auxilios incorrectos para un bebé atragantado y otra recomendó esperar a la mañana ante un riesgo para una hermana.
- El modelo base gana la comparativa propia de Adaption por 95 a 5; el autor atribuye la derrota a que las respuestas cortas pierden frente a respuestas más largas y detalladas, hipótesis no verificada.
- Evaluación muy limitada: un solo prompt probado, 25 preguntas en el test principal y 94 en el ampliado, con generación sin muestreo aleatorio.
- Las filas de entrenamiento y los mensajes de test fueron redactados con ayuda de un asistente de IA y no han sido revisados por médicos ni consejeros.
- Licencia "other" sin términos detallados en la información disponible: hay que consultar el repositorio antes de cualquier uso comercial.
- Solo inglés; no hay soporte multilingüe documentado.
- No debe usarse en emergencias reales. El propio autor remite a los servicios indios 112, 14416, 181, 1098 y 1930.
- Riesgo de alucinación en dominios con poca representación en el dataset (code, travel, news, roleplay y marketing aparecen con 0%).
- El adaptador requiere cargar el base con AutoModelForImageTextToText; con AutoModelForCausalLM los pesos ajustados se ignoran silenciosamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/p2kalita/adaption_krishna_wisdom_stories_v2
- Space de demostración: https://huggingface.co/spaces/p2kalita/kRISHNA.ai
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Plataforma de entrenamiento Adaption: https://adaptionlabs.ai
