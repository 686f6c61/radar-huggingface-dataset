# thanhadc1/vlm-ocr-q35-mix-e1-lora

## Resumen

`thanhadc1/vlm-ocr-q35-mix-e1-lora` es un adaptador LoRA de tipo SFT (supervised fine-tuning) publicado por el usuario thanhadc1 en Hugging Face. No se trata de un modelo completo, sino de un conjunto de pesos de adaptador (formato safetensors, librería PEFT 0.22.0) que debe cargarse sobre el modelo base `unsloth/Qwen3.5-2B`, un transformer de 2.000 millones de parámetros de la familia Qwen3.5 distribuido por Unsloth. El nombre del repositorio sugiere un ajuste orientado a tareas de OCR y visión-lenguaje, aunque la model card no documenta explícitamente el dataset ni el objetivo de entrenamiento.

El interés de esta ficha es limitado pero relevante como ejemplo de la práctica actual de publicar adaptadores ligeros (el repositorio ocupa 0,1 GB) sobre modelos base pequeños, lo que permite especializar un modelo de 2B en una tarea concreta con un coste de cómputo reducido. Sin embargo, la ausencia casi total de documentación (secciones de la plantilla original sin rellenar, licencia e idiomas no declarados, cero descargas y cero likes en el momento de la consulta) obliga a tratar el artefacto con cautela en cualquier evaluación seria.

La ficha se ha redactado exclusivamente a partir de los metadatos disponibles en Hugging Face y de la model card publicada. Todo dato no confirmado se marca como "no disponible"; no se han inferido cifras de rendimiento ni características de entrenamiento que el autor no haya declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen3.5-2B |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 2B (según su identificador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-2B, no declarada en la model card) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; la cuantización dependería del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |
| Libreria | PEFT 0.22.0, compatible con transformers, trl y unsloth |
| Tamano del repositorio | 0,1 GB |
| Modelo base | unsloth/Qwen3.5-2B |
| Tag de pipeline | text-generation |
| Fecha de creacion | 2026-12-10 |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) entrenado mediante SFT, según los tags `lora` y `sft` y las dependencias declaradas (`peft`, `trl`, `unsloth`). La arquitectura subyacente es la del modelo base `unsloth/Qwen3.5-2B`, un transformer decoder-only de la familia Qwen3.5 con aproximadamente 2.000 millones de parámetros; la model card no detalla capas, dimensiones ocultas, mecanismo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni los hiperparámetros (rango del LoRA, alpha, tasa de aprendizaje, precisión mixta). La model card conserva la plantilla genérica de Hugging Face con todas las secciones marcadas como "[More Information Needed]", incluyendo la sección de hiperparámetros y la de impacto ambiental. El nombre del repositorio ("vlm-ocr-q35-mix-e1") sugiere un entrenamiento mixto orientado a OCR y visión-lenguaje, pero esta interpretación no está confirmada por el autor.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen3.5-2B y del pipeline declarado (`text-generation`).
- Especialización presumible en OCR y tareas visión-lenguaje, inferida únicamente del nombre del repositorio; no documentada en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Modo thinking, visión, audio u otras capacidades especiales: no disponible.

## Casos de uso

Dado que la model card no documenta usos previstos, los siguientes escenarios son propuestas de aplicación razonables a partir del tipo de artefacto (adaptador LoRA sobre un modelo de 2B con nombre orientado a OCR), no recomendaciones validadas por el autor:

- Experimentación en OCR sobre documentos: cargar el adaptador sobre `unsloth/Qwen3.5-2B` y evaluar la extracción de texto en imágenes o PDFs digitalizados, comparando con el modelo base sin adaptador para medir la ganancia real del ajuste.
- Prototipado de pipelines de digitalización: integrar el adaptador en un servicio de extracción de campos (facturas, formularios) siempre que se valide previamente la calidad con un conjunto de test propio, dado que no hay métricas publicadas.
- Investigación sobre fine-tuning eficiente: usar el adaptador como caso de estudio de SFT con LoRA sobre modelos de 2B, reproduciendo el entrenamiento con TRL y Unsloth para analizar el efecto del ajuste en tareas de percepción documental.
- Evaluación comparativa de adaptadores: servir el modelo con vLLM o TGI (cargando base + adaptador) y comparar su salida frente a otros adaptadores OCR publicados sobre el mismo modelo base.
- Docencia y formación técnica: emplear el repositorio como ejemplo práctico de publicación de adaptadores PEFT en Hugging Face y de las carencias típicas de documentación en modelos de investigación.
- Pruebas de integración en entornos con recursos limitados: al tratarse de un modelo de 2B con un adaptador de 0,1 GB, puede desplegarse en GPUs de gama media para validar latencia y viabilidad antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye la sección "Evaluation" sin rellenar y no aporta métricas de OCR, MMLU, HumanEval ni de ningún otro conjunto de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo base de 2B en FP16 se necesitan aproximadamente 4-5 GB solo para pesos, más overhead de activaciones y KV cache. El adaptador LoRA añade un consumo marginal (0,1 GB en disco).
- GPU recomendadas: no declaradas por el autor. Por tamaño del modelo base, cabría en GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4090, así como en A100/H100 para despliegues por lotes.
- Cabe en GPU consumer: probablemente sí, en función de la cuantización elegida para el modelo base (no confirmado por el autor).
- Opciones de despliegue: PEFT + transformers (carga de adaptador), vLLM con soporte de adaptadores LoRA, TGI, llama.cpp/Ollama si se fusiona el adaptador con el base y se convierte a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para una comparativa rigurosa: el autor no publica métricas, licencia ni detalles de entrenamiento, y no se han identificado adaptadores OCR comparables sobre el mismo modelo base en la información proporcionada. Como referencia estructural, se incluye una comparación limitada:

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thanhadc1/vlm-ocr-q35-mix-e1-lora | Adaptador sobre 2B | LoRA SFT | No disponible | No disponible | Hugging Face (0 descargas) |
| unsloth/Qwen3.5-2B (base) | 2B | Transformer decoder-only | No disponible en esta ficha | No disponible | Hugging Face |
| Alternativas OCR/VLM de 2B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Documentación prácticamente inexistente: la model card es la plantilla por defecto sin rellenar; no hay información sobre datos, hiperparámetros, evaluación ni usos previstos.
- Licencia no declarada: no puede asumirse uso comercial; es imprescindible contactar con el autor o verificar la licencia del modelo base antes de cualquier despliegue en producción.
- Idiomas no declarados: se desconoce el soporte multilingüe real del adaptador.
- Riesgo de alucinación: inherente a los modelos generativos de 2B; sin benchmarks no puede acotarse su fiabilidad en tareas de OCR.
- Especialización no verificada: el nombre del repositorio sugiere OCR, pero no hay evidencia documentada de que el ajuste mejore al modelo base en esa tarea.
- Sin tracción comunitaria: cero descargas y cero likes en el momento de la consulta, lo que reduce la probabilidad de que existan informes independientes de uso.
- Dependencia del modelo base: el adaptador solo es válido con `unsloth/Qwen3.5-2B`; cualquier cambio de versión del base puede romper la compatibilidad.
- Fecha de creación futura (2026-12-10) en los metadatos: conviene verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thanhadc1/vlm-ocr-q35-mix-e1-lora
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- Paper citado en los tags (Lacoste et al., 2019, impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact#compute
