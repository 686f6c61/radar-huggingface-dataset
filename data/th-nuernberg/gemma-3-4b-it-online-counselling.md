# th-nuernberg/gemma-3-4b-it-online-counselling

## Resumen

El modelo `th-nuernberg/gemma-3-4b-it-online-counselling` es un adaptador LoRA desarrollado por la Technische Hochschule Nürnberg Georg Simon Ohm sobre el checkpoint instruido `google/gemma-3-4b-it`. Su propósito no es desplegar un asistente conversacional, sino servir como artefacto de investigación para medir el registro lingüístico del consejero en conversaciones de counselling. Se enmarca en el artículo *Advice Before Understanding: Where Counsellor-Side Language Models Depart from Professional Practice* (AAAI 2027, Special Track on AI for Social Impact).

El ajuste se realizó mediante *conversation-preserving fine-tuning*: los turnos del cliente permanecen visibles en el contexto, pero solo los turnos del consejero contribuyen a la función de pérdida. De este modo, el adaptador aprende a generar la parte del consejero, no a reproducir transcripciones completas. El adaptador tiene 262 MB, rango 64 y se entrenó sobre un backbone cuantizado en 4 bits NF4 con QLoRA.

La relevancia del modelo es metodológica: forma parte de una comparativa de cinco familias de modelos en cuatro versiones cada una (base preentrenada, versión instruida y ambas tras el ajuste), lo que permite aislar en qué puntos las respuestas generadas por modelos se apartan de las de consejeros profesionales. La licencia es explícitamente de solo investigación y prohíbe el uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal `Gemma3ForConditionalGeneration` (Gemma 3 4B) |
| Parametros totales | No disponible (adaptador de 262 MB; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens durante el entrenamiento; el contexto nativo del base no se especifica en la información disponible |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 con doble cuantización (QLoRA); el adaptador se distribuye en safetensors de precisión completa |
| Idiomas soportados | Alemán (de) e inglés (en) |
| Licencia | `research-only-no-clinical-use` (research-only, sin uso clínico), junto con los Gemma Terms of Use |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | r = 64, alpha = 128, dropout 0.05 |
| Módulos objetivo | `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` (LM y torre de visión SigLIP) |
| Modelo base | google/gemma-3-4b-it |
| Librería | peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer multimodal Gemma 3 4B. Los módulos objetivo se especificaron con nombres simples, de modo que PEFT los emparejó tanto en el modelo de lenguaje como en la torre de visión SigLIP. El adaptador contiene por tanto pesos LoRA para `q_proj`, `k_proj` y `v_proj` del codificador visual, pero sus matrices B son cero (inicialización estándar de LoRA) porque ningún imagen pasó por el codificador durante el entrenamiento; esa parte del adaptador deja el encoder sin cambios. El entrenamiento fue solo de texto.

El ajuste es supervisado, con la pérdida calculada únicamente sobre los turnos del consejero. Se usó QLoRA con backbone en 4 bits NF4 y doble cuantización, learning rate 3e-5 con schedule coseno y 3 % de warmup, 3 épocas, batch efectivo de 8 (1 por dispositivo × 8 pasos de acumulación), longitud máxima de secuencia de 2.048 tokens, optimizador paged AdamW de 32 bits en bfloat16, gradient checkpointing, sin packing y semilla 42. No se ejecutó búsqueda de hiperparámetros; la receta se comparte entre las cinco familias y la tasa de aprendizaje y la longitud de secuencia se ajustan al tamaño del modelo, entrenando la variante base a una tasa mayor que la instruida.

Los datos combinan cuatro corpus en los que cada respuesta del consejero fue escrita por un profesional: GEMCo (counselling online por correo electrónico, alemán), HOPE (sesiones transcritas, inglés), AnnoMI (demostraciones transcritas de entrevista motivacional, inglés) y CounselChat (plataforma de preguntas y respuestas de counselling online, inglés). Cada conversación entra en su idioma original y en traducción al otro idioma, lo que da 17.806 filas bilingües de entrenamiento. La partición es 70/10/20 por identificador hasheado, y las traducciones heredan la partición de su origen. La referencia retenida de correo real de counselling en alemán (real-DE) nunca se usó para entrenamiento y sirvió solo como test; no se publica ninguna salida condicionada a ella.

El formato de prompt es texto plano, no la plantilla de chat del modelo base: una línea de sistema, dos líneas vacías, la conversación con líneas `User:` y `Counsellor:`, y un `Counsellor:` final tras el cual el modelo escribe el siguiente turno del consejero. La línea de sistema sigue el contexto de cada corpus y el idioma de la fila (por ejemplo, `Du bist Berater(in) in einer E-Mail-Beratung.`). El `chat_template.jinja` incluido en el repositorio es el del modelo base y no se usó en el entrenamiento.

## Capacidades

- Generación de texto conversacional en el registro de consejero, en alemán e inglés.
- Continuación de diálogos de counselling manteniendo visibles los turnos del cliente y generando solo la respuesta del consejero.
- Adaptación al contexto de cada corpus (correo electrónico, sesión transcrita, entrevista motivacional, plataforma de preguntas y respuestas).
- Capacidad multilingüe limitada a alemán e inglés, con pares de traducción en el entrenamiento.
- El modelo base subyacente conserva las capacidades generales de Gemma 3 4B (texto, razonamiento, código), pero el adaptador no fue entrenado para reforzarlas.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso en la información disponible.
- El adaptador no procesa imágenes: la parte visual tiene matrices B a cero y el entrenamiento fue solo de texto.

## Casos de uso

- Investigación sobre registro de counselling: comparar las respuestas del adaptador con las de consejeros profesionales en el conjunto real-DE para identificar desviaciones de estilo, estructura o contenido, que es el objetivo declarado del artículo.
- Estudio de sesgos de estilo por familia de modelo: usar las cuatro versiones de cada familia (base, instruida, base ajustada, instruida ajustada) para aislar el efecto del ajuste frente al del preentrenamiento.
- Análisis de la asimetría cliente/consejero: el ajuste con pérdida solo en turnos del consejero permite estudiar cómo modela el sistema la parte reactiva del diálogo sin contaminarse con los turnos del cliente.
- Evaluación de calidad de traducción en dominios sensibles: los pares bilingües de los corpus permiten analizar si el registro de counselling se preserva al traducir entre alemán e inglés.
- Docencia e investigación en PLN clínica: el adaptador sirve como ejemplo reproducible de QLoRA con pérdida selectiva por rol en conversaciones.
- Reproducción de resultados: el código en el repositorio de GitHub permite reentrenar y verificar las métricas del artículo sobre las cinco familias.
- No es adecuado para atención a ayuda buscada real ni para uso clínico, según la propia licencia y la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas de counselling; solo describe el diseño experimental del artículo.

## Requisitos de hardware

- El adaptador pesa 262 MB y se carga junto con el modelo base Gemma 3 4B; la VRAM necesaria la determina el base, no el adaptador.
- En bfloat16, el base de 4B requiere aproximadamente 8-9 GB de VRAM solo para pesos, más overhead de activaciones y caché KV; en la práctica, 12-16 GB cubren inferencia con secuencias moderadas.
- En cuantización 4 bits (NF4 o GGUF Q4), el base baja a unos 2,5-3 GB, por lo que cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090.
- El ejemplo de uso de la model card emplea `device_map="auto"` con `torch_dtype=torch.bfloat16`, lo que permite repartir el modelo entre varias GPUs o GPU y CPU.
- Despliegue: el adaptador es PEFT, por lo que se carga con `peft.PeftModel` sobre transformers; para servir en producción se puede fusionar con el base y exportar a vLLM o TGI. No se documenta soporte directo en llama.cpp u Ollama para el adaptador LoRA en la información disponible.
- No se proporcionan datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-4b-it-online-counselling (este) | Adaptador LoRA sobre 4B | 2.048 tokens en entrenamiento | de, en | research-only-no-clinical-use | Hugging Face, código en GitHub |
| google/gemma-3-4b-it | 4B | No disponible en la información | Multilingüe (Gemma 3) | Gemma Terms of Use | Hugging Face |
| Otras versiones de la misma línea (base e instruidas de las cinco familias) | Variable según familia | No disponible | de, en | research-only-no-clinical-use | Hugging Face (adaptadores) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada; la comparativa del artículo se centra en la desviación respecto a respuestas profesionales, no en benchmarks estándar.

## Limitaciones y advertencias

- Licencia de solo investigación y prohibición explícita de uso clínico; no debe usarse con personas que buscan ayuda.
- El adaptador aprende el registro del consejero, no la comprensión clínica; puede producir respuestas plausibles en forma pero inadecuadas en contenido.
- Riesgo de alucinación inherente al modelo base, agravado en un dominio sensible donde una respuesta errónea puede tener consecuencias.
- Entrenado solo en alemán e inglés; no se garantiza comportamiento en otros idiomas.
- Longitud de contexto de entrenamiento limitada a 2.048 tokens; conversaciones más largas pueden degradar la coherencia.
- El adaptador no procesa imágenes pese a heredar la arquitectura multimodal; la torre de visión queda sin modificar.
- El formato de prompt es texto plano específico (`User:` / `Counsellor:`); usar la plantilla de chat del base puede degradar los resultados.
- No se distribuye ningún dato de entrenamiento con el adaptador.
- No se ejecutó búsqueda de hiperparámetros, lo que limita las garantías de optimalidad del ajuste.
- El conjunto real-DE se usó solo como referencia de test y no se publican salidas condicionadas a él, lo que restringe la reproducibilidad externa de esa parte de la evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/th-nuernberg/gemma-3-4b-it-online-counselling
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Código del proyecto: https://github.com/th-nuernberg/advice-before-understanding
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Licencia del adaptador: https://huggingface.co/th-nuernberg/gemma-3-4b-it-online-counselling/blob/main/LICENSE
