# Weedoo/Inkling-2-Mini-OPSD

## Resumen

Inkling-2-Mini-OPSD es un adaptador LoRA (PEFT) publicado por el usuario Weedoo sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Se trata de un experimento de auto-destilación on-policy (OPSD, on-policy self-distillation) en el que un estudiante aprende a actuar bajo un prompt ordinario de agente de terminal imitando a una copia congelada del modelo base que dispone de una señal adicional de presupuesto de turnos (un contador descendente de diez turnos insertado en los resultados de herramientas).

El repositorio contiene 101 checkpoints (pasos 00000 a 00100) como adaptadores LoRA sin fusionar, más ficheros de trazabilidad (`checkpoints.csv`, `SHA256SUMS`) y enlaces a dos datasets de trazas (entrenamiento y evaluación) que estaban en privado durante la revisión. El adaptador raíz corresponde al paso 100. El entrenamiento se realizó sobre 200 tareas UltraTerminal durante dos épocas, con 16 rollouts por actualización generados por el checkpoint anterior, y se evaluó sobre 81 tareas de Terminal-Bench 2.1.

Es relevante ahora porque documenta de forma inusualmente exhaustiva el proceso de destilación de un agente de terminal (trazas, huellas SHA-256, receta de reconstrucción del profesor), un área donde escasean los artefactos reproducibles. El adaptador ocupa 7,1 GB en el repositorio y añade 17.498.112 parámetros sobre 24 capas de atención de texto del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer `Inkling2LoopForConditionalGeneration` (modelo base `thinkingmachines/Inkling-2-Mini`) |
| Parametros totales | 17.498.112 parametros entrenables en el adaptador (240 tensores FP32); parametros totales del modelo base: no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens durante el entrenamiento (contexto nativo del modelo base: no disponible) |
| Tipos de cuantizacion | no disponible (los adaptadores se distribuyen en FP32; el modelo base admite formatos de experto nativos, segun la model card) |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptadores LoRA PEFT: `adapter_model.safetensors` + `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32, alpha 32, dropout 0 y sin sesgo, aplicado sobre 24 capas de atención de texto del modelo base. Los módulos objetivo son `q_proj.linear`, `k_proj.linear`, `v_proj.linear`, `o_proj.linear` y `o_proj.gate_proj` dentro de `self_attn`. No se incluyen pesos de expertos ni pesos base. Cada adaptador contiene 240 tensores en FP32 con 17.498.112 parámetros.

El entrenamiento siguió un esquema de auto-destilación on-policy: cada actualización N utilizó 16 rollouts generados por el checkpoint N-1 sobre 200 tareas UltraTerminal, durante dos épocas. El profesor es una copia congelada del modelo base con una regla adicional de presupuesto de turnos (una viñeta en las reglas del sistema Pi y un recordatorio tras cada resultado de herramienta indicando los turnos restantes de un total de 10). El estudiante genera sus propias historias y el profesor puntúa esas mismas acciones, incluidas las fallidas. Se usó AdamW con tasa de aprendizaje 1e-5 y recorte de norma de gradiente 1. La pérdida aproxima la KL inversa usando los 100 tokens más probables del estudiante y un único bin de cola, sobre 27.488.337 tokens elegibles de asistente. El muestreo empleó DFlash2 con siete propuestas, temperatura 1, top-p 1, top-k 0, esfuerzo de razonamiento alto, contexto de 65.536 tokens y presupuesto acumulado de 32.768 tokens de salida incluyendo compactación. Las calificaciones Docker se monitorizaron por separado de la pérdida.

## Capacidades

- Actuación como agente de terminal bajo el prompt ordinario de Pi, aprendida por imitación de un profesor con señal de presupuesto de turnos.
- Generación de texto y razonamiento de múltiples pasos dentro de bucles de herramientas (el modelo base expone `Inkling2LoopForConditionalGeneration`).
- Uso de herramientas y realimentación de resultados de herramientas, con historiales de hasta 50 turnos de asistente (la pista de presupuesto es advisory).
- Capacidad de compactación de contexto durante la ejecución de tareas largas.
- Soporte multimodal heredado del modelo base (la model card menciona contenido multimodal en los resultados de herramientas).
- Capacidades multilingües: solo inglés declarado.
- No se documentan capacidades específicas de visión, audio o modo de razonamiento explícito más allá del esfuerzo de razonamiento alto usado en el muestreo.

## Casos de uso

- Automatización de tareas de terminal en entornos Docker: el adaptador está entrenado específicamente sobre tareas UltraTerminal y evaluado en Terminal-Bench 2.1, por lo que encaja en pipelines de agentes que ejecutan comandos y leen resultados de herramientas.
- Investigación en destilación on-policy: el repositorio incluye 101 checkpoints y trazas de entrenamiento y evaluación, lo que permite reproducir la curva de aprendizaje paso a paso y comparar estudiante, base y profesor.
- Estudio de señales de presupuesto en agentes: la receta de reconstrucción del profesor (viñeta en reglas Pi y recordatorio de turnos) permite aislar el efecto de una señal textual de presupuesto sin cambiar los pesos del profesor.
- Evaluación reproducible de agentes: los ficheros `checkpoints.csv` y `SHA256SUMS` permiten verificar qué adaptador generó cada rollout y validar la integridad de los pesos descargados.
- Agentes de codificación y operaciones con contexto largo: el entrenamiento con 65.536 tokens de contexto y compactación lo hace adecuado para sesiones de terminal prolongadas con historial extenso.
- Banco de pruebas para comparar políticas: la evaluación incluye cinco políticas (dos checkpoints de estudiante, base congelado, profesor con contador y adaptador Harness Hub Pi) sobre 81 tareas con tres intentos cada una.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe la existencia de una evaluación sobre 81 tareas de Terminal-Bench 2.1 con 1.215 intentos calificados (tres intentos por tarea para cada una de cinco políticas), pero no incluye las cifras de rendimiento en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador pesa 7,1 GB en el repositorio (101 checkpoints); un solo checkpoint LoRA en FP32 ocupa aproximadamente 70 MB (17,5 M de parámetros × 4 bytes), pero la VRAM total depende del modelo base, cuyo tamaño no se indica.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base `Inkling-2-Mini` y de sus formatos de experto nativos.
- Opciones de despliegue: PEFT + Transformers con `Inkling2LoopForConditionalGeneration` y la revisión exacta `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9` del modelo base. El runtime debe soportar `Inkling2Loop` y los formatos de experto nativos del base. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. El muestreo durante el entrenamiento usó DFlash2 con siete propuestas, pero no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-OPSD | Adaptador LoRA sobre Inkling-2-Mini | 17,5 M entrenables (adaptador) | 65.536 tokens en entrenamiento | no disponible | Hugging Face (Weedoo) |
| thinkingmachines/Inkling-2-Mini | Modelo base | no disponible | no disponible | no disponible | Hugging Face |
| Harness Hub Pi adapter | Adaptador incluido en la evaluación | no disponible | no disponible | no disponible | no disponible |
| RedHatAI/Inkling-2-Mini-speculator.dflash2 | Especulador DFlash2 | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar rendimiento, licencia o parámetros totales con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial del adaptador ni del modelo base.
- Solo inglés declarado; no hay soporte multilingüe documentado.
- El adaptador está entrenado para el prompt ordinario de Pi y para tareas UltraTerminal; su comportamiento fuera de ese dominio no está caracterizado.
- La señal de presupuesto de turnos del profesor es advisory: el agente puede continuar hasta el turno 50, por lo que el estudiante no garantiza el cumplimiento del límite de 10 turnos.
- El adaptador no incluye pesos de expertos ni pesos base; es obligatorio cargar la revisión exacta del modelo base para evitar discrepancias.
- PEFT puede modificar el modelo pasado in-place; para comparar con base o profesor hay que cargar una copia congelada nueva.
- Los datasets de trazas estaban en privado durante la revisión, lo que limita la reproducibilidad completa del entrenamiento.
- La retokenización de texto decodificado puede cambiar los límites de tokens; las comparaciones exactas requieren el tokenizador fijado y los IDs de prompt registrados donde `ids_exact` es verdadero.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- El repositorio pesa 7,1 GB por incluir 101 checkpoints; conviene descargar solo el checkpoint necesario.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Weedoo/Inkling-2-Mini-OPSD
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Revisión exacta del modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/fcd43a4241eb71e9f56f5f4d4bb125438cc613d9
- Checkpoint paso 50: https://huggingface.co/Weedoo/Inkling-2-Mini-OPSD/tree/main/checkpoints/step-00050
- Dataset de trazas de entrenamiento: https://huggingface.co/datasets/Weedoo/Inkling-OPSD-Traces
- Dataset de trazas de evaluación (mencionado en la model card): https://huggingface.co/datasets/Weedoo/Inkling-OPSD-Eval-Traces
- Especulador DFlash2: https://huggingface.co/RedHatAI/Inkling-2-Mini-speculator.dflash2/tree/d64131bf0406448e306b869aec20852301a84989
