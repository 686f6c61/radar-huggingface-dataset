# Srija9632/adaption_indian_civil_case_extraction

## Resumen

`adaption_indian_civil_case_extraction` es un adaptador LoRA (PEFT) entrenado por el usuario Srija9632 sobre el modelo base `Qwen/Qwen3.5-4B`. Su propósito declarado es la extracción de información estructurada a partir de casos civiles del sistema legal indio, un dominio muy específico dentro del procesamiento de documentos jurídicos. El adaptador se ha entrenado mediante SFT (supervised fine-tuning) con la plataforma AutoScientist de Adaption Labs, según indica la model card.

Se trata de un artefacto de ajuste fino, no de un modelo autónomo: requiere cargar el modelo base Qwen3.5-4B y aplicar el adaptador encima. El repositorio ocupa 0,4 GB y contiene únicamente los pesos del adaptador en formato safetensors, junto con un script de uso basado en `transformers` y `peft`.

La relevancia de esta ficha es limitada desde el punto de vista de evaluación general: no hay benchmarks publicados, el modelo tiene cero descargas y cero likes en el momento de la consulta, y la model card es escueta. Aun así, documenta un caso típico de adaptación vertical con LoRA sobre un modelo pequeño (4B) para una tarea jurídica concreta, lo que puede interesar a quienes trabajen en extracción de entidades o resúmenes legales en dominios de bajos recursos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen3.5-4B); rango LoRA 64, alpha 128 |
| Parámetros totales | No disponible (el adaptador LoRA se añade a los ~4B del modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantización | No disponible (el adaptador se distribuye en safetensors; el modelo base admite las cuantizaciones habituales de Qwen) |
| Idiomas soportados | Inglés (`en` según la model card) |
| Licencia | `other` (no especificada en detalle) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B, un transformer decoder-only de aproximadamente 4.000 millones de parámetros. El ajuste es un LoRA con rango 64, alpha 128 y dropout 0, aplicado a los módulos `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj`. El entrenamiento se realizó con SFT en formato chat (`data_format: chat`), con `train_on_inputs: false`, 3 épocas, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,06, weight decay 0,01 y max grad norm 1. Se realizaron 5 evaluaciones intermedias (`n_evals: 5`).

El conjunto de entrenamiento consta de 1.138 filas adaptadas, con distribución de dominio 100% legal. No se especifica el número de tokens, la composición exacta del dataset ni si hubo etapas de RLHF o DPO; la model card solo menciona SFT. La innovación técnica destacable es el uso de AutoScientist de Adaption Labs para orquestar el ajuste, pero no se documentan detalles adicionales sobre el pipeline de datos ni sobre posibles técnicas de aumentación.

## Capacidades

- Generación de texto y extracción de información estructurada en el dominio de casos civiles indios.
- Procesamiento de documentos legales en inglés (idioma declarado en la model card).
- Conversación multi-turno en formato chat, ya que el adaptador se entrenó con `data_format: chat`.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- No se documenta capacidad de visión, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidad multilingüe no confirmada: solo se declara inglés.

## Casos de uso

- Extracción de partes y hechos en sentencias civiles: el adaptador puede recibir el texto de una resolución judicial india y devolver un resumen estructurado con demandante, demandado, materia y fallo, aprovechando el ajuste sobre 1.138 ejemplos legales.
- Preprocesamiento para bases de datos jurídicas: integrado en un pipeline que convierte documentos en campos tabulares antes de indexarlos en un sistema de búsqueda o en un repositorio de jurisprudencia.
- Asistencia a abogados en revisión documental: el modelo puede resumir expedientes y señalar los elementos clave del caso, reduciendo el tiempo de lectura preliminar.
- Generación de borradores de fichas de caso: a partir de un texto largo, producir una ficha normalizada con las entidades y la tipología del litigio.
- Anonimización y catalogación: al extraer nombres y roles de las partes, facilita la seudonimización de documentos antes de compartirlos con terceros.
- Investigación académica en NLP jurídico: sirve como línea base de adaptación LoRA sobre un modelo de 4B para tareas de extracción en dominios legales de bajos recursos, y permite comparar con adaptadores equivalentes sobre otros modelos base.

## Benchmarks y rendimiento

La model card reporta una única métrica de evaluación: win rate frente al modelo base en el dominio legal.

| Dominio | Win rate vs. modelo base |
|---|---|
| legal | 22% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El win rate del 22% indica que, en la evaluación realizada por el autor, el adaptador supera al modelo base en aproximadamente una de cada cinco comparaciones, lo que sugiere una mejora modesta y no cuantificada con mayor detalle.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un adaptador sobre un modelo de 4B, en FP16 se requieren aproximadamente 8-9 GB de VRAM; en cuantización de 8 bits, unos 5-6 GB; en 4 bits, unos 3-4 GB. Estas cifras son estimaciones basadas en el tamaño del modelo base y no están confirmadas en la model card.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090, RTX 3090 o RTX 4080 para uso individual.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM en FP16 y en tarjetas de 4-6 GB con cuantización.
- Opciones de despliegue: `transformers` + `peft` (con `merge_and_unload()` para fusionar el adaptador), vLLM tras la fusión, llama.cpp u Ollama si se convierte el modelo fusionado a GGUF, y TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre adaptadores comparables en el mismo dominio legal indio. Como referencia estructural, se compara con el modelo base y con alternativas genéricas de tamaño similar.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| adaption_indian_civil_case_extraction | ~4B (base) + LoRA | No disponible | `other` | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (base) | ~4B | No disponible | Según Qwen | Hugging Face, ampliamente usado |
| Alternativas de 3-4B para extracción legal | No disponible | No disponible | No disponible | No disponible |

No se conocen modelos comparables específicos para extracción de casos civiles indios en la información proporcionada.

## Limitaciones y advertencias

- El adaptador solo declara inglés, aunque la tarea sea sobre casos civiles indios; no se confirma soporte de hindi u otras lenguas oficiales de la India.
- El win rate frente al modelo base es del 22%, lo que indica una mejora modesta y posiblemente limitada a la distribución de entrenamiento.
- El conjunto de entrenamiento es pequeño (1.138 filas) y de un único dominio, lo que aumenta el riesgo de sobreajuste y de baja generalización fuera de la distribución.
- Riesgo de alucinación en la extracción de entidades y hechos jurídicos: no se documentan mecanismos de verificación ni métricas de precisión/recall.
- Licencia `other` sin texto detallado: es necesario contactar con el autor o revisar el repositorio antes de un uso comercial.
- Cero descargas y cero likes: no hay evidencia de validación por parte de la comunidad.
- No se documentan sesgos conocidos, pero al entrenarse sobre un corpus legal indio concreto puede heredar sesgos de ese corpus.
- El uso en producción requiere fusionar el adaptador con el modelo base y validar el comportamiento en el dominio objetivo; no se proporcionan métricas de latencia ni de robustez.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Srija9632/adaption_indian_civil_case_extraction
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Plataforma de entrenamiento Adaption: https://adaptionlabs.ai
