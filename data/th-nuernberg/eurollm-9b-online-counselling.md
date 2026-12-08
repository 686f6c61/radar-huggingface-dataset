# th-nuernberg/eurollm-9b-online-counselling

## Resumen

`eurollm-9b-online-counselling` es un adaptador LoRA (PEFT) desarrollado por la Technische Hochschule Nürnberg Georg Simon Ohm que se aplica sobre el checkpoint preentrenado `utter-project/EuroLLM-9B`. El adaptador se ha ajustado mediante supervisión (SFT) sobre conversaciones de orientación psicológica profesional en alemán e inglés, con el objetivo de que el modelo aprenda a generar el turno del consejero en un diálogo de counselling por correo electrónico. No es un modelo clínico ni un asistente para personas que buscan ayuda: es un artefacto de investigación para medir el registro lingüístico del consejero.

El adaptador acompaña al artículo *Advice Before Understanding: Where Counsellor-Side Language Models Depart from Professional Practice* (AAAI 2027, Special Track on AI for Social Impact), en el que se comparan cinco familias de modelos en cuatro versiones cada una (base preentrenada, instruida, y ambas tras fine-tuning preservando conversación). El adaptador tiene 407 MB, rango LoRA r=64 y alpha=128, y se entrenó con QLoRA en 4 bits NF4 sobre secuencias de 2.048 tokens durante 3 épocas.

Su relevancia es metodológica: introduce la idea de "fine-tuning preservando conversación", en el que los turnos del cliente permanecen visibles en el contexto pero solo los turnos del consejero contribuyen a la pérdida. La licencia es estrictamente de investigación y prohíbe el uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (LlamaForCausalLM) con adaptador LoRA sobre EuroLLM-9B |
| Parametros totales | 9B en el modelo base; adaptador LoRA de 407 MB (r=64, alpha=128) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens en entrenamiento; contexto nativo del base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Entrenado con QLoRA 4-bit NF4 con doble cuantizacion; el adaptador se distribuye en safetensors (sin cuantizar) |
| Idiomas soportados | Aleman (de), ingles (en) |
| Licencia | research-only-no-clinical-use (adaptador); modelo base bajo Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `utter-project/EuroLLM-9B`, un modelo decoder-only de tipo Llama. Los modulos objetivo del LoRA son `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, es decir, atencion y MLP completos. El entrenamiento uso QLoRA con backbone en 4 bits NF4 y doble cuantizacion, optimizador paged AdamW de 32 bits en bfloat16, learning rate 5e-5 con schedule coseno y 3 % de warmup, 3 epocas, batch efectivo de 8 (1 por dispositivo x 8 pasos de acumulacion), longitud maxima de 2.048 tokens, sin packing y semilla 42. No se realizo busqueda de hiperparametros.

La innovacion clave es el objetivo de "conversation-preserving fine-tuning": los turnos del cliente se mantienen en el contexto pero solo los turnos del consejero generan perdida. El corpus profesional combina cuatro fuentes (GEMCo, HOPE, AnnoMI y CounselChat) en las que cada respuesta del consejero fue escrita por un profesional. Cada conversacion se incluye en su idioma original y traducida al otro, produciendo 17.806 filas bilingues de entrenamiento. El split es 70/10/20 por identificador hasheado, y las traducciones heredan el split de su fuente. El conjunto de referencia real-DE (correo real de counselling en aleman) nunca se uso para entrenamiento.

## Capacidades

- Generacion de texto en registro de consejero de orientacion psicologica por correo electronico, en aleman e ingles.
- Generacion del siguiente turno del consejero condicionada a un historial multi-turno de cliente y consejero.
- Manejo de un formato de prompt de texto plano con lineas `User:` y `Counsellor:`, no del chat template del modelo base.
- Capacidad multilingue limitada a aleman e ingles, con datos de entrenamiento en ambos idiomas y traducciones cruzadas.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre registro linguistico en counselling: el adaptador permite comparar turnos generados por el modelo con turnos de consejeros profesionales en el marco del articulo, midiendo desviaciones de registro sin pretender evaluar calidad.
- Analisis de diferencias entre modelo base, modelo instruido y modelo ajustado: al ser uno de los diez adaptadores liberados, sirve para estudiar el efecto del fine-tuning preservando conversacion sobre el estilo del consejero.
- Estudio de sesgos de estilo en modelos de salud mental: permite analizar si el modelo imita formulas de consejero profesional o introduce patrones propios, con fines academicos.
- Evaluacion de tecnicas de PEFT en dominios sensibles: el adaptador documenta un recipe reproducible (QLoRA, r=64, alpha=128) para comparar con otras estrategias de ajuste en dominios de alto riesgo.
- Reproducibilidad de resultados del paper: investigadores pueden cargar el adaptador con el codigo del repositorio `advice-before-understanding` para replicar las mediciones del articulo.
- Docencia e investigacion en etica de IA: sirve como caso de estudio de un modelo deliberadamente restringido a investigacion, con licencia que prohibe uso clinico y uso frente a personas que buscan ayuda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base EuroLLM-9B en bfloat16 requiere aproximadamente 18 GB; en 8 bits unos 9-10 GB; en 4 bits unos 5-6 GB. El adaptador LoRA anade unos 0,4 GB.
- GPU recomendadas: A100 40 GB o H100 para bfloat16 sin cuantizar; RTX 4090 (24 GB) para bfloat16; RTX 3090 o RTX 4080 para cuantizacion 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 en bfloat16 y en GPUs de 8-12 GB con cuantizacion 4 bits.
- Opciones de despliegue: transformers + PEFT (recipe oficial de la model card); vLLM y TGI admiten adaptadores LoRA; llama.cpp y Ollama requeririan fusionar el adaptador con el base y convertir a GGUF, lo que no se documenta en la model card.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| eurollm-9b-online-counselling | 9B (base) + LoRA 407 MB | 2.048 tokens (entrenamiento) | research-only-no-clinical-use | Hugging Face (adaptador PEFT) |
| utter-project/EuroLLM-9B (base) | 9B | no disponible | Apache 2.0 | Hugging Face (requiere aceptar licencia) |
| Modelo instruido de EuroLLM-9B | 9B | no disponible | segun release publico | Hugging Face |
| Otros adaptadores de la misma linea (4 familias restantes) | variable | 2.048 tokens (entrenamiento) | research-only-no-clinical-use | Hugging Face |

La comparacion con modelos de counselling de proposito general no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no hace ninguna afirmacion sobre calidad, seguridad, manejo de crisis ni exactitud factual del counselling generado; el articulo mide diferencias respecto a respuestas profesionales, no calidad.
- Prohibido su uso frente a personas que buscan ayuda, supervisado o no, y cualquier uso clinico, incluyendo counselling, psicoterapia e intervencion en crisis.
- Prohibido el despliegue no supervisado de cualquier tipo.
- Prohibida la identificacion de personas o la reconstruccion de registros desidentificados.
- Licencia research-only-no-clinical-use: no permite uso comercial; el modelo base esta bajo Apache 2.0 pero el adaptador impone restricciones adicionales.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el fine-tuning es deliberadamente modesto y no separa (la model card se interrumpe en este punto).
- Idiomas limitados a aleman e ingles; no se documenta soporte para otros idiomas.
- Contexto de entrenamiento de 2.048 tokens, inferior al de muchos modelos actuales, lo que limita conversaciones largas.
- El acceso al modelo base requiere aceptar su licencia en la pagina de Hugging Face.
- No se distribuyen datos de entrenamiento con el adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/th-nuernberg/eurollm-9b-online-counselling
- Modelo base: https://huggingface.co/utter-project/EuroLLM-9B
- Codigo del proyecto: https://github.com/th-nuernberg/advice-before-understanding
- Licencia del adaptador: https://huggingface.co/th-nuernberg/eurollm-9b-online-counselling/blob/main/LICENSE
- Licencia Apache 2.0 del base: https://www.apache.org/licenses/LICENSE-2.0
