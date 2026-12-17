# Weedoo/Inkling-2-Mini-OPSD

## Resumen
Inkling-2-Mini-OPSD es un adaptador LoRA de destilación on-policy (OPSD, on-policy self-distillation) sobre el modelo base thinkingmachines/Inkling-2-Mini, publicado por el usuario Weedoo. El adaptador enseña al modelo base a actuar como agente de terminal bajo un prompt ordinario, imitando a un profesor congelado que dispone de una señal adicional de presupuesto de turnos (un contador de diez turnos insertado en los resultados de herramientas). El estudiante genera sus propias trayectorias y el profesor puntúa esas mismas acciones, incluidas las fallidas.

El repositorio no contiene pesos completos, sino 101 checkpoints de adaptadores PEFT LoRA sin fusionar (pasos 00000 a 00100), con el adaptador raíz correspondiente al paso 100. Cada adaptador tiene 17.498.112 parámetros en 24 capas de atención de texto, con rango 32 y alpha 32, y se carga sobre una revisión exacta del modelo base. El entrenamiento se realizó sobre 200 tareas de UltraTerminal durante dos épocas, con 1.600 rollouts y 21.600 turnos de asistente.

Es relevante ahora porque documenta un método reproducible de destilación on-policy para agentes multi-turno con datos públicos de trazas (Weedoo/Inkling-OPSD-Traces) y verificación criptográfica de cada checkpoint, lo que facilita la investigación sobre comportamiento de agentes de terminal y presupuestos de turnos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer de atención de texto; el modelo base usa el tipo de bucle Inkling2Loop |
| Parametros totales | 17.498.112 parámetros por adaptador (240 tensores FP32); el modelo base no se declara |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (configuración de entrenamiento del estudiante) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en FP32; el base admite formatos nativos de expertos según la model card) |
| Idiomas soportados | en |
| Licencia | El modelo base es Apache 2.0 con Model Acceptable Use Policy; el autor no declara licencia adicional para los pesos del adaptador |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json) y checkpoints/step-NNNNN/ |

## Arquitectura y entrenamiento
El adaptador es un LoRA de rango 32, alpha 32, dropout 0 y sin sesgo, aplicado sobre 24 capas de atención de texto del modelo base. Los módulos objetivo son q_proj.linear, k_proj.linear, v_proj.linear, o_proj.linear y o_proj.gate_proj dentro de self_attn. No se incluyen pesos de expertos ni pesos base. El modelo base se carga mediante la clase Inkling2LoopForConditionalGeneration de Transformers, lo que sugiere una arquitectura de bucle iterativo sobre el bloque transformer, aunque la model card no detalla más.

El entrenamiento consistió en destilación on-policy: el estudiante muestreó 16 rollouts por actualización con el checkpoint N−1, y el profesor (el modelo base congelado con una regla adicional de presupuesto de turnos y realimentación de herramientas) puntuó las mismas acciones. Se usaron 200 tareas de UltraTerminal durante dos épocas, con temperatura 1, top-p 1, top-k 0, esfuerzo de razonamiento alto, contexto de 65.536 tokens y presupuesto acumulado de 32.768 tokens de salida incluyendo compactación. El muestreo empleó el especulador DFlash2 con siete propuestas. La pérdida aproximó la KL inversa usando los 100 tokens principales del estudiante y un único bin de cola, con AdamW, tasa de aprendizaje 1e-5 y recorte de norma de gradiente 1. Se contabilizaron 27.488.337 tokens elegibles de asistente. Las notas de Docker se monitorizaron por separado de la pérdida.

## Capacidades
- Generación de texto y razonamiento en inglés, orientado a tareas de agente de terminal.
- Ejecución de comandos de shell como agente multi-turno bajo el prompt ordinario de Pi.
- Uso de herramientas (tool calling) con realimentación de resultados de herramientas y recordatorios de presupuesto de turnos.
- Razonamiento multi-paso con presupuesto de turnos y compactación de contexto.
- Aprendizaje de comportamiento de agente mediante destilación on-policy: el estudiante imita al profesor con presupuesto de turnos sin necesitar la señal en inferencia.
- Soporte de contenido multimodal en los resultados de herramientas (la model card describe cómo añadir elementos de texto a contenido multimodal).
- No se declaran capacidades de visión, audio ni otros idiomas distintos del inglés.

## Casos de uso
- Investigación sobre agentes de terminal multi-turno: el adaptador permite comparar el comportamiento del estudiante frente al profesor con y sin la señal de presupuesto de turnos, usando las mismas herramientas e historial.
- Evaluación de presupuestos de turnos: se puede medir cómo cambia la tasa de finalización de tareas al variar el número de turnos disponibles, gracias a los 101 checkpoints intermedios.
- Reproducción de experimentos de destilación on-policy: el repositorio incluye trazas de entrenamiento (1.600 rollouts, 21.600 turnos) y huellas SHA-256 para verificar cada adaptador.
- Análisis de fallos de agentes: el profesor puntúa también las acciones fallidas, por lo que las trazas permiten estudiar patrones de error en comandos de shell.
- Integración en pipelines de evaluación automatizada: los adaptadores se cargan con PEFT y Transformers sobre una revisión fijada del base, lo que permite ejecutar comparativas reproducibles en entornos aislados.
- Estudio de compactación de contexto: el entrenamiento incluyó compactación dentro del presupuesto de 32.768 tokens de salida, útil para investigar agentes con ventanas largas.
- Base para ajuste posterior: al ser un LoRA de bajo rango (32) y 17,5 M de parámetros, se puede combinar o continuar entrenando sobre el mismo base sin tocar sus pesos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- El adaptador pesa 7,1 GB en el repositorio (101 checkpoints); un solo adaptador contiene 240 tensores FP32 de 17,5 M de parámetros, por lo que su huella en memoria es pequeña frente al modelo base.
- La VRAM necesaria depende casi por completo del modelo base thinkingmachines/Inkling-2-Mini, cuyos parámetros no se declaran en la información disponible.
- GPU recomendadas: no disponible; la carga de ejemplo usa device_map="auto", por lo que se puede repartir entre varias GPU.
- No se indica si cabe en GPU de consumo; depende del tamaño del base, no disponible.
- Despliegue: PEFT 0.22.0 y Transformers 5.24.0 con Inkling2LoopForConditionalGeneration; el muestreo de entrenamiento usó el especulador DFlash2. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se dispone de datos de rendimiento ni de especificaciones del modelo base en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas.

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-OPSD | LoRA sobre Inkling-2-Mini | 17,5 M (adaptador) | 65.536 (entrenamiento) | Base Apache 2.0; adaptador sin licencia declarada | Hugging Face (Weedoo) |
| thinkingmachines/Inkling-2-Mini | Modelo base | no disponible | no disponible | Apache 2.0 + política de uso aceptable | Hugging Face (Thinking Machines) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Los adaptadores están pensados para investigación sobre agentes multi-turno; los comandos de shell generados pueden dañar un sistema o exponer datos, por lo que deben usarse en entornos aislados y sin credenciales.
- Solo se declara soporte de inglés.
- El adaptador requiere una revisión exacta del modelo base (fcd43a4241eb71e9f56f5f4d4bb125438cc613d9) y un runtime que soporte Inkling2Loop y los formatos nativos de expertos del base; otra revisión puede romper la carga.
- PEFT puede modificar en sitio el modelo pasado; para obtener el base o el profesor hay que cargar una copia congelada sin adaptador activo.
- La señal de presupuesto de turnos del profesor es advisory: el agente puede continuar hasta el turno 50, así que las comparaciones exactas requieren el tokenizador fijado y los IDs de prompt registrados donde ids_exact es verdadero.
- Retokenizar texto decodificado puede cambiar los límites de tokens y alterar las comparaciones.
- No se declara licencia adicional para los pesos del adaptador; la licencia Apache 2.0 y la política de uso aceptable corresponden al modelo base.
- Riesgo de alucinación y sesgos conocidos: no disponible en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.

## Enlaces
- Adaptador en Hugging Face: https://huggingface.co/Weedoo/Inkling-2-Mini-OPSD
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Revisión fijada del base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/fcd43a4241eb71e9f56f5f4d4bb125438cc613d9
- Dataset de trazas: https://huggingface.co/datasets/Weedoo/Inkling-OPSD-Traces
- Especulador DFlash2: https://huggingface.co/RedHatAI/Inkling-2-Mini-speculator.dflash2/tree/d64131bf0406448e306b869aec20852301a84989
- Política de uso aceptable del base: https://thinkingmachines.ai/model-acceptable-use-policy/
- Ficheros de verificación en el repo: checkpoints.csv y SHA256SUMS
