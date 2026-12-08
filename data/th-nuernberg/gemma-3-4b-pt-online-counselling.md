# th-nuernberg/gemma-3-4b-pt-online-counselling

## Resumen

El modelo `th-nuernberg/gemma-3-4b-pt-online-counselling` es un adaptador LoRA para el checkpoint preentrenado `google/gemma-3-4b-pt`, desarrollado por la Technische Hochschule Nürnberg Georg Simon Ohm. Se trata de un artefacto de investigación asociado al artículo *Advice Before Understanding: Where Counsellor-Side Language Models Depart from Professional Practice* (AAAI 2027, Special Track on AI for Social Impact), cuyo objetivo es medir en qué puntos las respuestas generadas por modelos de lenguaje se desvían de las de consejeros profesionales.

El adaptador se ha entrenado con ajuste supervisado que preserva la estructura conversacional: los turnos del cliente permanecen visibles en el contexto, pero solo los turnos del consejero contribuyen a la función de pérdida. De este modo, el modelo aprende el registro del lado consejero y no la transcripción completa. El entrenamiento se realizó en alemán e inglés sobre 17.806 filas bilingües procedentes de cuatro corpus de consejería profesional.

Por su naturaleza, no es un modelo de propósito general ni un producto clínico: la licencia es exclusivamente de investigación y prohíbe explícitamente su uso clínico o con personas que buscan ayuda. Es relevante ahora como herramienta metodológica para estudiar el registro de consejería y como ejemplo de adaptación LoRA sobre un modelo multimodal preentrenado de 4B parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre `Gemma3ForConditionalGeneration` (transformer multimodal con torre de visión SigLIP) |
| Parametros totales | No disponible para el adaptador; el modelo base Gemma 3 4B tiene aproximadamente 4.000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (longitud máxima de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | Entrenamiento con 4-bit NF4 y doble cuantización (QLoRA); el adaptador se distribuye en safetensors de precisión completa |
| Idiomas soportados | Alemán (de) e inglés (en) |
| Licencia | `research-only-no-clinical-use` (LICENSE propia) junto con los Gemma Terms of Use |
| Formato de pesos | safetensors (adaptador LoRA de 262 MB, repositorio de 0,3 GB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA con rango 64, alpha 128 y dropout 0,05, aplicado sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. Como los nombres de los módulos se especificaron sin prefijo, PEFT los emparejó tanto en el modelo de lenguaje como en la torre de visión SigLIP; sin embargo, las matrices B de las proyecciones visuales son todas cero (inicialización estándar de LoRA) porque ningún imagen pasó por el codificador durante el entrenamiento, de modo que la parte visual del adaptador deja el codificador intacto. El adaptador está pensado exclusivamente para entrada de texto.

El entrenamiento consistió en ajuste supervisado con pérdida calculada únicamente sobre los turnos del consejero, manteniendo los turnos del cliente en el contexto. Se usó QLoRA con backbone en 4-bit NF4 y doble cuantización, learning rate 5e-5 con schedule coseno y 3 % de warmup, 3 épocas, batch efectivo de 8 (1 por dispositivo × 8 pasos de acumulación), longitud máxima de secuencia de 2.048 tokens, optimizador paged AdamW de 32 bits en bfloat16, gradient checkpointing, sin packing y semilla 42. No se realizó búsqueda de hiperparámetros; la receta se comparte entre las cinco familias de modelos del estudio, ajustando learning rate y longitud de secuencia al tamaño del modelo.

El conjunto de datos combina cuatro corpus en los que cada respuesta del consejero fue escrita por un profesional: GEMCo (consejería online por correo electrónico, alemán), HOPE (sesiones transcritas, inglés), AnnoMI (demostraciones transcritas de entrevista motivacional, inglés) y CounselChat (plataforma de preguntas y respuestas de consejería online, inglés). Cada conversación se incluye en su idioma original y traducida al otro, lo que da 17.806 filas bilingües. La división es 70/10/20 por identificador hasheado, y las traducciones heredan la división de su fuente. El conjunto de referencia real de correo de consejería alemán (real-DE) nunca se usó para entrenamiento, solo como referencia de test.

## Capacidades

- Generación de texto en registro de consejería, con estilo de respuesta propio del lado consejero en conversaciones multi-turno.
- Comprensión y producción en alemán e inglés, incluyendo cambios de idioma dentro de la misma conversación.
- Seguimiento de contexto conversacional cliente-consejero mediante el formato de prompt `User:` / `Counsellor:`.
- Generación de respuestas de consejería por correo electrónico y en formatos transcritos de sesión.
- No soporta tool calling ni function calling de forma nativa (no se menciona en la model card).
- No soporta agentes ni razonamiento multi-paso explícito (no se menciona).
- No soporta visión en la práctica: aunque el adaptador contiene pesos LoRA para la torre SigLIP, estos son cero y el adaptador está pensado para texto.
- No dispone de modo de razonamiento (thinking mode) ni etiquetas think.
- Capacidad de adaptación al registro profesional de consejería, que es precisamente el objeto de estudio del artículo.

## Casos de uso

- Investigación sobre registro de consejería: el adaptador permite generar turnos de consejero y compararlos sistemáticamente con los de profesionales reales para medir desviaciones de práctica, que es el objetivo central del artículo.
- Evaluación de sesgos de estilo en modelos de lenguaje: al comparar las cinco familias y sus cuatro versiones (base, instruction-tuned, y ambas tras fine-tuning), se puede aislar el efecto del ajuste conversacional sobre el registro.
- Estudio de preservación de contexto conversacional: el formato de entrenamiento (solo pérdida en turnos del consejero) sirve como referencia metodológica para otros investigadores que quieran adaptar modelos a roles específicos dentro de un diálogo.
- Generación de datos sintéticos de consejería para experimentos controlados: útil para crear corpus de prueba con registro profesional en alemán e inglés, siempre en entornos de investigación.
- Análisis comparativo multilingüe: permite estudiar diferencias de registro entre alemán e inglés en el mismo modelo, ya que el entrenamiento fue bilingüe y las traducciones heredan la división.
- Reproducibilidad de resultados académicos: al ser un artefacto publicado junto con el código en GitHub, permite replicar los experimentos del paper y extenderlos a otras familias de modelos.
- Docencia e investigación en IA para impacto social: sirve como ejemplo práctico de QLoRA sobre un modelo multimodal preentrenado para una tarea de dominio acotado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas (MMLU, HumanEval, GSM8K u otras) ni comparaciones numéricas de rendimiento con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA pesa 262 MB (repositorio de 0,3 GB) y se aplica sobre el modelo base Gemma 3 4B. En bfloat16, el modelo base requiere aproximadamente 8 GB de VRAM; en 4-bit, alrededor de 3-4 GB.
- GPU recomendadas: A100, H100 o L40S para despliegues de investigación con batch grande; RTX 4090, RTX 3090 o RTX A6000 para inferencia en bfloat16; GPUs con 8 GB o más para cuantización 4-bit.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) sin cuantización y en GPUs de 8-12 GB con cuantización 4-bit.
- Opciones de despliegue: transformers + PEFT (según el ejemplo de la model card), vLLM (previa fusión del adaptador con el modelo base), llama.cpp u Ollama (requiere convertir el modelo fusionado a GGUF), TGI (previa fusión).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| th-nuernberg/gemma-3-4b-pt-online-counselling | ~4B (base) + LoRA | 2.048 tokens (entrenamiento) | research-only-no-clinical-use | Hugging Face, requiere aceptar licencia de Gemma | Adaptador de investigación para consejería |
| google/gemma-3-4b-pt | ~4B | No disponible en la información proporcionada | Gemma Terms of Use | Hugging Face | Checkpoint base preentrenado, sin ajuste de consejería |
| google/gemma-3-4b-it | ~4B | No disponible en la información proporcionada | Gemma Terms of Use | Hugging Face | Versión instruction-tuned del mismo base |
| Adaptadores de la misma línea (otras familias del paper) | Variable | 2.048 tokens | research-only-no-clinical-use | Hugging Face | Misma receta, distintas familias de modelos |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de investigación: la licencia `research-only-no-clinical-use` prohíbe explícitamente su uso clínico y su uso con personas que buscan ayuda.
- No es un producto de salud mental: no debe desplegarse en producción para atención a usuarios reales.
- Riesgo de alucinación: como cualquier modelo de lenguaje, puede generar contenido plausible pero incorrecto; en un contexto de consejería esto es especialmente sensible.
- Sesgos conocidos: no se documentan sesgos específicos en la model card, pero el entrenamiento se limita a cuatro corpus (GEMCo, HOPE, AnnoMI, CounselChat) con posibles sesgos de dominio, idioma y cultura.
- Limitaciones de contexto: la longitud máxima de secuencia usada en entrenamiento es de 2.048 tokens, lo que limita conversaciones largas.
- Limitaciones de idioma: solo alemán e inglés; no se ha evaluado en otros idiomas.
- La torre de visión no está entrenada: aunque el adaptador contiene pesos LoRA para SigLIP, estos son cero y el modelo no procesa imágenes de forma efectiva.
- Requiere aceptar la licencia de Gemma en Hugging Face para acceder al modelo base.
- No se distribuye ningún dato de entrenamiento con el adaptador.
- No se han publicado benchmarks que permitan estimar su calidad objetiva frente a alternativas.
- El formato de prompt es específico (líneas `User:` / `Counsellor:` con línea de sistema y dos líneas vacías), no el chat template del modelo base; usarlo con el template estándar puede degradar el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/th-nuernberg/gemma-3-4b-pt-online-counselling
- Modelo base: https://huggingface.co/google/gemma-3-4b-pt
- Código del proyecto: https://github.com/th-nuernberg/advice-before-understanding
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Artículo: *Advice Before Understanding: Where Counsellor-Side Language Models Depart from Professional Practice* (AAAI 2027, Special Track on AI for Social Impact) — no se proporciona enlace directo en la información disponible.
