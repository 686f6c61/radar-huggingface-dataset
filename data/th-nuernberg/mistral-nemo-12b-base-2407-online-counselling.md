# th-nuernberg/mistral-nemo-12b-base-2407-online-counselling

## Resumen

El modelo `th-nuernberg/mistral-nemo-12b-base-2407-online-counselling` es un adaptador LoRA desarrollado por la Technische Hochschule Nürnberg Georg Simon Ohm sobre el checkpoint base `mistralai/Mistral-Nemo-Base-2407`, un transformer decoder-only de 12.000 millones de parámetros. El adaptador se ha entrenado mediante supervisión fina (SFT) sobre conversaciones de consejería profesional en alemán e inglés, con el objetivo de reproducir el registro lingüístico del lado del consejero en interacciones de orientación psicológica por correo electrónico y sesiones transcritas.

El modelo no es un producto de asistencia clínica ni un sistema conversacional de atención a personas: es un artefacto de investigación asociado al artículo *Advice Before Understanding: Where Counsellor-Side Language Models Depart from Professional Practice* (AAAI 2027, Special Track on AI for Social Impact). Su función es servir como referencia controlada para medir en qué puntos las respuestas generadas por modelos de lenguaje se desvían de las de consejeros humanos profesionales.

La relevancia actual reside en su enfoque metodológico: entrena únicamente sobre los turnos del consejero, manteniendo visibles los del cliente, de modo que el modelo aprende el lado del consejero y no el guion completo de la conversación. El adaptador ocupa 456 MB, se distribuye bajo licencia de solo investigación sin uso clínico y no incluye datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (MistralForCausalLM) con adaptador LoRA |
| Parametros totales | 12.000 millones (modelo base) + adaptador LoRA de 456 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (longitud maxima de entrenamiento: 2.048 tokens) |
| Tipos de cuantizacion | Entrenamiento con 4-bit NF4 y doble cuantizacion (QLoRA); el adaptador se distribuye en safetensors |
| Idiomas soportados | Aleman (de), ingles (en) |
| Licencia | research-only-no-clinical-use (modelo base bajo Apache 2.0) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el checkpoint base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Mistral-Nemo-Base-2407, un transformer decoder-only con atención causal estándar. El LoRA tiene rango 64, alpha 128 y dropout 0,05, y se inserta en los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. Durante el entrenamiento el backbone se mantiene en 4 bits NF4 con doble cuantización (QLoRA), con optimizador paged AdamW de 32 bits, bfloat16, gradient checkpointing y sin packing.

El entrenamiento es SFT con la pérdida calculada exclusivamente sobre los turnos del consejero, manteniendo los turnos del cliente en el contexto. Se usan 3 épocas, learning rate 5e-5 con schedule coseno y 3 % de warmup, batch efectivo de 8 (1 por dispositivo × 8 pasos de acumulación), longitud máxima de secuencia de 2.048 tokens y semilla 42. No se realizó búsqueda de hiperparámetros. El corpus combina cuatro fuentes con respuestas de consejero profesional: GEMCo (consejería por correo, alemán), HOPE (sesiones transcritas, inglés), AnnoMI (entrevista motivacional, inglés) y CounselChat (plataforma de Q&A, inglés). Cada conversación se incluye en su idioma original y traducida al otro, generando 17.806 filas bilingües, divididas 70/10/20 por identificador hasheado. El conjunto de referencia real-DE nunca se usó para entrenamiento.

## Capacidades

- Generación de texto en formato de conversación de consejería, con turnos etiquetados como `User:` y `Counsellor:`.
- Producción de respuestas en el registro del consejero, no del cliente, gracias al enmascaramiento de la pérdida.
- Soporte bilingüe alemán-inglés, con datos de entrenamiento en ambos idiomas y traducciones cruzadas.
- Generación de respuestas de consejería por correo electrónico y de sesiones transcritas, según el formato de prompt de la model card.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- No se documentan capacidades de código ni matemáticas.

## Casos de uso

- Investigación sobre registro de consejería: el adaptador permite generar turnos de consejero y compararlos con los de profesionales para medir desviaciones, tal como plantea el artículo asociado.
- Evaluación de sesgos de registro en modelos base frente a modelos ajustados: al existir versiones base e instruction-tuned con y sin ajuste, se puede aislar el efecto del fine-tuning sobre el estilo de respuesta.
- Estudio de la asimetría cliente-consejero: el enmascaramiento de la pérdida sobre turnos del cliente permite analizar qué aprende el modelo del lado del consejero y qué no.
- Análisis bilingüe de consejería: las filas traducidas permiten comparar el registro en alemán e inglés sobre el mismo contenido semántico.
- Reproducibilidad de experimentos académicos: el adaptador y el repositorio de código permiten replicar las mediciones del paper con el mismo checkpoint y receta.
- Docencia e investigación en NLP clínico: sirve como ejemplo controlado de fine-tuning con QLoRA sobre un modelo de 12B en un dominio sensible, con licencia restringida a investigación.
- No debe usarse para atención a personas que buscan ayuda, ni en contextos clínicos, de crisis o de despliegue no supervisado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones automáticas de calidad; el paper asociado mide diferencias de registro frente a respuestas profesionales, no rendimiento en benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador requiere cargar el modelo base de 12B. En bfloat16, aproximadamente 24 GB de VRAM; en 4 bits (NF4), aproximadamente 7-8 GB; en 8 bits, aproximadamente 13 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para bfloat16 sin cuantizar; RTX 4090 (24 GB) para bfloat16 ajustado o 8 bits; RTX 3090/4080 (16-24 GB) para 8 bits; RTX 4060 Ti 16 GB o inferiores para 4 bits.
- Cabe en GPU de consumo: sí, en 4 bits en GPUs con 8 GB o más; en bfloat16 requiere 24 GB o más.
- Opciones de despliegue: transformers + PEFT (receta oficial de la model card), vLLM y TGI tras fusionar el adaptador con el modelo base; llama.cpp/Ollama requerirían conversión del adaptador fusionado a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mistral-nemo-12b-base-2407-online-counselling | 12B + LoRA | no disponible (entrenamiento a 2.048) | research-only-no-clinical-use | Hugging Face (adaptador PEFT) |
| mistralai/Mistral-Nemo-Base-2407 | 12B | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| mistralai/Mistral-Nemo-Instruct-2407 | 12B | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia Mistral-Nemo porque la información proporcionada no incluye otros adaptadores de consejería comparables. El adaptador se distingue por su licencia restrictiva y por el enmascaramiento de la pérdida sobre turnos del cliente, ausente en los checkpoints públicos.

## Limitaciones y advertencias

- El adaptador no hace ninguna afirmación sobre calidad, seguridad, manejo de crisis ni exactitud factual de las respuestas; el paper mide diferencias frente a respuestas profesionales, no calidad.
- El fine-tuning es deliberadamente modesto y no separa el efecto de cada componente del entrenamiento, según la propia model card.
- Riesgo de alucinación: no evaluado en la información disponible; el modelo es un checkpoint base sin alineamiento instructivo, por lo que puede generar contenido incoherente o inventado.
- Sesgos conocidos: no documentados en la información proporcionada; los corpus de origen (GEMCo, HOPE, AnnoMI, CounselChat) pueden introducir sesgos demográficos, culturales y de registro.
- Limitaciones de idioma: solo alemán e inglés; no se garantiza comportamiento en otros idiomas.
- Restricciones de licencia: uso exclusivamente de investigación, prohibido el uso clínico, el uso frente a personas que buscan ayuda, el despliegue no supervisado y la reidentificación de personas o reconstrucción de registros de-identificados.
- El modelo base está bajo Apache 2.0, pero el adaptador añade restricciones adicionales que prevalecen para el uso conjunto.
- No se distribuyen datos de entrenamiento con el adaptador; la reproducibilidad completa depende del acceso a los corpus originales.
- El formato de prompt es texto plano con etiquetas `User:` y `Counsellor:`, no la plantilla de chat del modelo base; usar la plantilla de chat puede degradar el comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/th-nuernberg/mistral-nemo-12b-base-2407-online-counselling
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Base-2407
- Repositorio de código: https://github.com/th-nuernberg/advice-before-understanding
- Licencia del adaptador: LICENSE (en el repositorio de Hugging Face)
- Licencia Apache 2.0 del modelo base: https://www.apache.org/licenses/LICENSE-2.0
