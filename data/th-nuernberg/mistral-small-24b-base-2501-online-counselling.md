# th-nuernberg/mistral-small-24b-base-2501-online-counselling

## Resumen

El modelo `th-nuernberg/mistral-small-24b-base-2501-online-counselling` es un adaptador LoRA desarrollado por la Technische Hochschule Nürnberg Georg Simon Ohm sobre el checkpoint base pretrained `mistralai/Mistral-Small-24B-Base-2501`. Se trata de un artefacto de investigación, no de un producto: el adaptador afina el modelo base sobre conversaciones de consejería profesional en alemán e inglés, con el objetivo de medir dónde las respuestas generadas por modelos de lenguaje se desvían de las respuestas de consejeros profesionales reales.

El adaptador forma parte del conjunto de modelos del artículo *Advice Before Understanding: Where Counsellor-Side Language Models Depart from Professional Practice* (AAAI 2027, Special Track on AI for Social Impact). El artículo compara cinco familias de modelos en cuatro versiones cada una: el base pretrained, su versión instruction-tuned, y ambas de nuevo tras un fine-tuning que preserva la estructura conversacional sobre turnos de consejeros profesionales.

La innovación metodológica clave es el "conversation-preserving fine-tuning": los turnos del cliente permanecen visibles en el contexto, pero solo los turnos del consejero contribuyen a la función de pérdida. Así, el modelo aprende el lado del consejero de una conversación, no la transcripción completa. El adaptador tiene un tamaño de 1,48 GB y se distribuye bajo una licencia de solo investigación y prohibición de uso clínico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (MistralForCausalLM) con adaptador LoRA |
| Parámetros totales | No disponible (el adaptador LoRA es de 1,48 GB; el modelo base Mistral-Small-24B tiene 24 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens durante el entrenamiento; contexto del modelo base no especificado en la información disponible |
| Tipos de cuantización | No disponible (entrenamiento en bfloat16 sin cuantizar; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | Alemán (de) e inglés (en) |
| Licencia | Research-only, no clinical use; modelo base bajo Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA compatible con PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA con r = 64, alpha = 128 y dropout de 0,05, aplicado sobre los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` del modelo base Mistral-Small-24B-Base-2501. El backbone se mantuvo sin cuantizar en bfloat16 durante el entrenamiento. Se usó un objetivo de supervised fine-tuning con la pérdida calculada únicamente sobre los turnos del consejero, learning rate de 1e-4 con schedule coseno y 3 % de warmup, 3 épocas, batch efectivo de 8 (2 por dispositivo × 4 pasos de acumulación), longitud máxima de secuencia de 4.096 tokens, optimizador paged AdamW de 32 bits en bfloat16 con gradient checkpointing, sin packing y semilla 42. No se realizó búsqueda de hiperparámetros; la receta se comparte entre las cinco familias del artículo, ajustando learning rate y longitud de secuencia al tamaño del modelo, y entrenando el lado base a una tasa mayor que el lado instruction-tuned.

Los datos de entrenamiento combinan cuatro corpus en los que cada respuesta del consejero fue escrita por un profesional: GEMCo (consejería online por correo electrónico, alemán), HOPE (sesiones transcritas, inglés), AnnoMI (demostraciones de entrevista motivacional, inglés) y CounselChat (plataforma de Q&A de consejería online, inglés). Cada conversación entra en su idioma original y en traducción al otro idioma, lo que da 17.806 filas de entrenamiento bilingües. Las conversaciones se dividen 70/10/20 por identificador hasheado, y las traducciones heredan la partición de su fuente. El conjunto de referencia retenido de correo real de consejería en alemán (real-DE) nunca se usó para entrenamiento.

## Capacidades

- Generación de texto en formato de conversación de consejería, con turnos etiquetados como `User:` y `Counsellor:`.
- Generación del siguiente turno del consejero en conversaciones multi-turno de consejería por correo electrónico.
- Capacidad bilingüe alemán-inglés, con entrenamiento cruzado en ambos idiomas mediante traducción.
- Aprendizaje del registro y estilo de consejeros profesionales (no de calidad clínica).
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el adaptador está orientado a la generación de un turno de consejero.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre registro de consejería: el adaptador permite generar turnos de consejero y compararlos con respuestas profesionales reales para medir desviaciones de registro, tal como hace el artículo.
- Análisis de desviaciones en modelos de lenguaje: sirve como condición experimental para aislar el efecto del fine-tuning sobre turnos de consejero frente al modelo base pretrained.
- Estudio de fine-tuning que preserva la conversación: permite replicar la metodología de pérdida solo en turnos del consejero en otras familias de modelos.
- Evaluación bilingüe alemán-inglés: al entrenarse con traducciones cruzadas, permite estudiar si el registro de consejería se transfiere entre idiomas.
- Investigación sobre sesgos de registro: comparar respuestas generadas con las de profesionales permite identificar patrones sistemáticos de desviación (por ejemplo, exceso de consejos directivos frente a escucha reflexiva).
- Reproducibilidad académica: al liberarse como adaptador PEFT sobre un base público, permite a otros grupos reproducir los experimentos del artículo sin reentrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El artículo asociado mide diferencias de registro frente a respuestas profesionales, no métricas de calidad ni benchmarks estándar (MMLU, HumanEval, GSM8K).

## Requisitos de hardware

- El adaptador LoRA ocupa 1,48 GB, pero requiere cargar el modelo base Mistral-Small-24B (24 mil millones de parámetros) para la inferencia.
- VRAM estimada para inferencia en bfloat16: aproximadamente 48 GB solo para los pesos del base, más overhead de activaciones y contexto; se recomienda GPU con 80 GB (A100, H100) para comodidad.
- En cuantización de 8 bits, el base rondaría los 24 GB; en 4 bits, unos 12-14 GB, lo que permitiría GPUs consumer de gama alta (RTX 4090 de 24 GB, RTX 3090), aunque la cuantización del adaptador no está documentada.
- Opciones de despliegue: transformers + PEFT (documentado en la model card); vLLM, llama.cpp, Ollama o TGI no están documentados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mistral-small-24b-base-2501-online-counselling (este) | 24B base + LoRA r=64 | 4.096 tokens (entrenamiento) | Research-only, no clinical use | Hugging Face (adaptador PEFT) |
| mistralai/Mistral-Small-24B-Base-2501 | 24B | No disponible en la información | Apache 2.0 | Hugging Face |
| Versión instruction-tuned de Mistral-Small-24B (familia del artículo) | 24B | No disponible en la información | Según checkpoint público | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada. Las otras familias del artículo (cinco en total, cuatro versiones cada una) no se detallan en la model card de este adaptador.

## Limitaciones y advertencias

- El adaptador no hace ninguna afirmación sobre calidad de consejería, seguridad, manejo de crisis ni exactitud factual; el artículo mide diferencias frente a respuestas profesionales, no calidad.
- Uso prohibido con personas que buscan ayuda, supervisado o no; uso clínico prohibido, incluida consejería, psicoterapia e intervención en crisis; despliegue no supervisado de cualquier tipo prohibido.
- Prohibido identificar personas o reconstruir registros desidentificados.
- El fine-tuning es deliberadamente modesto y no separa (texto truncado en la model card).
- Riesgo de alucinación inherente al modelo base, no mitigado por el adaptador.
- Sesgos conocidos: no documentados en la información disponible; el corpus combina fuentes alemanas e inglesas con posibles sesgos de muestreo.
- Limitación de contexto: 4.096 tokens durante el entrenamiento, lo que restringe conversaciones largas.
- Limitación de idioma: solo alemán e inglés.
- Restricción de licencia: no apto para uso comercial ni clínico; el modelo base es Apache 2.0, pero el adaptador impone restricciones adicionales.
- No se distribuyen datos de entrenamiento con el adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/th-nuernberg/mistral-small-24b-base-2501-online-counselling
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-24B-Base-2501
- Código: https://github.com/th-nuernberg/advice-before-understanding
- Licencia del adaptador: LICENSE (en el repositorio de Hugging Face)
- Licencia Apache 2.0 del base: https://www.apache.org/licenses/LICENSE-2.0
