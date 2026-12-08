# th-nuernberg/mistral-small-24b-instruct-2501-online-counselling

## Resumen

El modelo `th-nuernberg/mistral-small-24b-instruct-2501-online-counselling` es un adaptador LoRA desarrollado por la Technische Hochschule Nürnberg Georg Simon Ohm sobre el checkpoint instructivo `mistralai/Mistral-Small-24B-Instruct-2501`. Se trata de un artefacto de investigación entrenado mediante ajuste fino supervisado (SFT) sobre conversaciones de consejería psicológica profesional en alemán e inglés, con el objetivo de reproducir el registro lingüístico del lado del consejero (counsellor) en diálogos de orientación. El adaptador forma parte de la línea de modelos del artículo *Advice Before Understanding: Where Counsellor-Side Language Models Depart from Professional Practice* (AAAI 2027, Special Track on AI for Social Impact).

El propósito declarado no es desplegar un asistente terapéutico, sino medir empíricamente en qué puntos las respuestas generadas por modelos de lenguaje se desvían de las de consejeros profesionales reales. Para ello se entrenan cinco familias de modelos en cuatro versiones cada una (base preentrenada, versión instructiva, y ambas tras ajuste fino preservando la conversación); este adaptador corresponde a la versión instructiva ajustada de la familia Mistral-Small-24B.

La relevancia del artefacto es metodológica: introduce la técnica de "conversation-preserving fine-tuning", en la que los turnos del cliente permanecen visibles en el contexto pero solo los turnos del consejero contribuyen a la función de pérdida. El adaptador pesa 1,48 GB y se distribuye bajo licencia de solo investigación y prohibición de uso clínico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`MistralForCausalLM`) con adaptador LoRA (PEFT) |
| Parámetros totales | 24B en el modelo base; adaptador LoRA de 1,48 GB |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de secuencia durante el entrenamiento); contexto nativo del base no especificado en la información disponible |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 con doble cuantización (QLoRA); el adaptador se puede aplicar sobre el base en bfloat16 o cuantizado |
| Idiomas soportados | Alemán (de), inglés (en) |
| Licencia | `research-only-no-clinical-use` (modelo base bajo Apache 2.0) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | r = 64, alpha = 128, dropout 0,05 |
| Módulos objetivo | `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` |
| Librería | `peft` (compatible con `transformers`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Mistral-Small-24B-Instruct-2501, un transformer decoder-only de 24.000 millones de parámetros. El ajuste fino emplea LoRA con rango 64 y alpha 128 sobre los siete módulos lineales principales de atención y MLP, con dropout de 0,05. Durante el entrenamiento el backbone se mantiene en 4-bit NF4 con doble cuantización (QLoRA), optimizador paged AdamW de 32 bits en bfloat16, learning rate 5e-5 con schedule coseno y 3 % de warmup, tres épocas, batch efectivo de 8 (1 por dispositivo × 8 pasos de acumulación), longitud máxima de 4.096 tokens, sin packing y semilla 42. No se realizó búsqueda de hiperparámetros; la receta se comparte entre las cinco familias del estudio, ajustando learning rate y longitud de secuencia según el tamaño del modelo.

La innovación clave es el enmascaramiento de la pérdida por rol: los turnos del cliente permanecen en el contexto pero solo los turnos del consejero contribuyen al cálculo del loss, de modo que el modelo aprende el lado del consejero y no la transcripción completa. El corpus de entrenamiento combina cuatro colecciones en las que cada respuesta del consejero fue escrita por un profesional: GEMCo (consejería online por correo electrónico, alemán), HOPE (sesiones transcritas, inglés), AnnoMI (demostraciones de entrevista motivacional, inglés) y CounselChat (plataforma de Q&A de consejería online, inglés). Cada conversación entra en su idioma original y traducida al otro, generando 17.806 filas bilingües, divididas 70/10/20 por identificador hasheado. El conjunto de referencia real-DE (correo real de consejería en alemán) se reservó exclusivamente como test y nunca se usó para entrenamiento. El prompt de entrenamiento no usa la plantilla de chat del base, sino un formato de texto plano con línea de sistema, dos líneas vacías y turnos etiquetados como `User:` y `Counsellor:`.

## Capacidades

- Generación de texto conversacional multi-turno en alemán e inglés con registro de consejería.
- Producción de respuestas del lado del consejero en diálogos donde el turno del cliente permanece visible en el contexto.
- Adaptación al formato de prompt específico del estudio (línea de sistema + turnos `User:`/`Counsellor:`), no a la plantilla de chat nativa del base.
- Capacidad de razonamiento, código y matemáticas heredada del modelo base Mistral-Small-24B-Instruct-2501 (no evaluada ni garantizada en el adaptador).
- Soporte de tool calling y function calling heredado del base, no validado en el adaptador.
- Capacidades multilingües limitadas al par alemán-inglés en el ajuste fino; el base soporta más idiomas pero el adaptador no fue entrenado para ellos.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido en el adaptador.

## Casos de uso

- Investigación sobre registro de consejería: generar turnos de consejero sintéticos para compararlos con los de profesionales reales y medir desviaciones de estilo, empatía y estructura, tal como plantea el artículo del que forma parte.
- Análisis de desalineación entre modelos y práctica profesional: usar el adaptador como condición experimental "instruct + fine-tuned" frente a las versiones base y solo instructiva de la misma familia, para aislar el efecto del ajuste fino en el registro.
- Evaluación de metodologías de enmascaramiento por rol: servir de referencia reproducible para estudiar cómo el loss solo sobre turnos del consejero afecta a la calidad y el estilo de las respuestas generadas.
- Estudio de transferencia bilingüe: comparar respuestas en alemán e inglés sobre el mismo tipo de conversación, aprovechando que el corpus de entrenamiento incluye cada fila en ambos idiomas.
- Generación de datos sintéticos para investigación en salud mental: producir corpus anotados de turnos de consejero para experimentos controlados de NLP clínico, siempre fuera de entornos con usuarios reales.
- Reproducibilidad académica: replicar los resultados del paper AAAI 2027 cargando el adaptador sobre el checkpoint público del base y aplicando la misma receta de prompt documentada.
- Análisis de sesgos de registro: estudiar qué patrones lingüísticos (formulaciones, estructura de consejo, longitud) aprende el modelo del corpus profesional y cuáles sobreajusta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas cuantitativas (MMLU, HumanEval, GSM8K ni evaluaciones específicas de consejería); el artículo asociado mide desviaciones de registro frente a consejeros profesionales, pero sus resultados no se recogen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el base de 24B en bfloat16 requiere aproximadamente 48 GB; en cuantización de 8 bits, unos 24-26 GB; en 4 bits, unos 13-15 GB. El adaptador LoRA añade 1,48 GB en precisión completa, marginal en el total.
- GPU recomendadas: A100 80 GB o H100 para bfloat16 sin cuantizar; A100 40 GB o L40S para 8 bits; RTX 4090 (24 GB) viable en 8 bits con margen ajustado o en 4 bits con holgura.
- Cabe en GPU de consumo: sí, en 4 bits cabe en RTX 3090/4090 (24 GB) y en GPUs con 16 GB con cuantización agresiva; en 8 bits requiere 24 GB o más.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado en la model card), vLLM y TGI fusionando el adaptador en el base, llama.cpp/Ollama solo si se convierte el base a GGUF y se fusiona el adaptador previamente (no documentado por el autor).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mistral-small-24b-instruct-2501-online-counselling (este) | 24B + LoRA 1,48 GB | 4.096 (entrenamiento) | Adaptador LoRA sobre Mistral-Small-24B-Instruct | Research-only, no clinical use | Hugging Face |
| mistralai/Mistral-Small-24B-Instruct-2501 (base) | 24B | no disponible en la información | Modelo instructivo completo | Apache 2.0 | Hugging Face |
| Otras versiones de la misma familia del paper (base preentrenado, base + fine-tuned) | 24B | 4.096 (entrenamiento) | Checkpoint completo o adaptador | Según versión | Hugging Face (referenciadas, no enlazadas) |

No se dispone de datos de benchmarks ni de otros adaptadores de consejería comparables en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Uso prohibido con personas que buscan ayuda: el autor declara explícitamente que no debe usarse frente a help-seekers, ni supervisado ni sin supervisión.
- Prohibido el uso clínico: consejería, psicoterapia e intervención en crisis quedan fuera de alcance.
- Prohibido el despliegue no supervisado de cualquier tipo.
- Prohibida la identificación de personas o la reconstrucción de registros de-identificados.
- La licencia `research-only-no-clinical-use` restringe el uso comercial; el modelo base es Apache 2.0 pero el adaptador no hereda esa permisividad.
- El adaptador no hace ninguna afirmación sobre calidad, seguridad o adecuación de la consejería; no ha sido evaluado para ello.
- Riesgo de alucinación inherente al modelo base, no mitigado por el ajuste fino.
- El prompt de entrenamiento no es la plantilla de chat del base; usar `chat_template.jinja` produce respuestas fuera de distribución.
- Longitud de contexto de entrenamiento limitada a 4.096 tokens; conversaciones más largas pueden degradar la calidad.
- Cobertura lingüística restringida a alemán e inglés; otros idiomas del base no fueron entrenados.
- Sesgos potenciales derivados del corpus (GEMCo, HOPE, AnnoMI, CounselChat), de la traducción automática de las filas bilingües y del desbalance entre entornos de consejería.
- No se distribuye ningún dato de entrenamiento con el adaptador.
- El conjunto real-DE se reservó como test y no se libera ninguna salida condicionada a él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/th-nuernberg/mistral-small-24b-instruct-2501-online-counselling
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501
- Repositorio de código del paper: https://github.com/th-nuernberg/advice-before-understanding
- Licencia del adaptador: LICENSE (en el repositorio de Hugging Face)
- Licencia Apache 2.0 del base: https://www.apache.org/licenses/LICENSE-2.0
