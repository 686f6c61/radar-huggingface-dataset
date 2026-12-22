# XyourfatherX/Lucy-Qwen3-8B-v1

## Resumen

Lucy-Qwen3-8B-v1 es un adaptador LoRA (QLoRA SFT) publicado por el usuario XyourfatherX sobre el modelo base huihui-ai/Huihui-Qwen3-8B-abliterated-v2, una variante "abliterated" (con las direcciones de rechazo suprimidas) de Qwen3-8B. El adaptador se ha entrenado sobre el split uncensored del dataset QuixiAI/dolphin (flan1m-alpaca-uncensored, 3.800 filas de entrenamiento y 200 de evaluación muestreadas con semilla 42) con el objetivo declarado de funcionar como asistente personal para el hardware del propio autor.

El modelo hereda del base la arquitectura Qwen3 de 8.000 millones de parámetros y la supresión de mecanismos de rechazo, y añade un ajuste fino con QLoRA de 4 bits (NF4), r=16 y α=32 sobre todas las proyecciones de atención y MLP, con 475 pasos y una única época. El autor publica además un repositorio GGUF en cuantización q8_0 para servir el modelo sin necesidad de fusionar el adaptador.

Su relevancia es limitada fuera del ámbito personal del autor: se trata de un fine-tune de nicho, sin benchmarks públicos, sin alineación de seguridad y con 0 descargas en el momento de la consulta. Resulta útil como ejemplo reproducible de pipeline QLoRA con TRL y Trackio, y como caso de estudio de fine-tuning sobre bases abliterated.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), adaptador LoRA sobre base abliterated |
| Parametros totales | 8B en el modelo base; el adaptador LoRA ocupa ~0,1 GB en disco |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso max_length 2048) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 para entrenamiento; GGUF q8_0 publicado en repo separado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF q8_0 en repo XyourfatherX/Lucy-Qwen3-8B-v1-GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y α=32 aplicado sobre todas las proyecciones de atención y MLP del base Huihui-Qwen3-8B-abliterated-v2. El entrenamiento se realizó con QLoRA de 4 bits en formato NF4, con tasa de aprendizaje 2e-4 y scheduler coseno, batch efectivo de 8, longitud máxima de 2048 tokens y una sola época (475 pasos). La pérdida se calculó sobre la secuencia completa, sin enmascarado de solo-completado (no completion-only masking).

El dataset empleado fue el split uncensored de QuixiAI/dolphin (flan1m-alpaca-uncensored), con 3.800 filas de entrenamiento y 200 de evaluación muestreadas con semilla 42. El entrenamiento se ejecutó con TRL 1.20.0 SFTTrainer sobre una instancia a10g-small en aproximadamente 58 minutos. La pérdida de entrenamiento descendió de 2,55 en el paso 5 a 1,12 en el paso 475; la pérdida de evaluación fue de 1,208 en el paso 200, 1,191 en el 400 y 1,191 en el 475, con una precisión media de token de 0,72. El autor documenta el seguimiento con Trackio.

## Capacidades

- Generación de texto conversacional en inglés (idioma del dataset de entrenamiento), sin datos sobre otros idiomas.
- Hereda del base abliterated la supresión de mecanismos de rechazo, por lo que no aplica filtros de seguridad estándar.
- Ajuste fino orientado a estilo de asistente personal (respuestas directas sobre datos alpaca/dolphin).
- No hay evidencia publicada de soporte de tool calling, function calling ni modo agente.
- No hay evidencia publicada de capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think) en este adaptador concreto.
- El base Qwen3-8B soporta contexto largo y razonamiento, pero el adaptador no documenta si preserva estas capacidades tras el SFT.

## Casos de uso

- Asistente personal local del autor: el propio model card indica que es un fine-tune personal para el hardware del propietario, pensado para conversación doméstica sin restricciones de contenido.
- Experimentación con pipelines QLoRA: sirve como ejemplo reproducible de SFT con TRL 1.20.0, r=16/α=32, 4-bit NF4 y seguimiento con Trackio para desarrolladores que quieran replicar la receta.
- Estudio de fine-tuning sobre bases abliterated: útil para investigadores que analicen cómo el SFT sobre datos uncensored modifica el comportamiento de un modelo previamente abliterated.
- Servido local con llama.cpp: el repo GGUF q8_0 permite desplegar el modelo en CPU o GPU de consumo sin fusionar el adaptador, adecuado para pruebas offline.
- Generación de texto sin filtros en entornos controlados: para casos donde se requiera contenido que los modelos alineados rechazan, siempre con revisión humana y en contextos de investigación.
- Base para nuevos adaptadores: al ser un adaptador PEFT ligero (~0,1 GB), se puede cargar sobre el base y continuar el ajuste con datos propios sin reentrenar los 8B parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta métricas de entrenamiento:

| Metrica | Valor |
|---|---|
| Train loss (paso 5 → 475) | 2,55 → 1,12 |
| Eval loss (paso 200 / 400 / 475) | 1,208 / 1,191 / 1,191 |
| Mean token accuracy | 0,72 |

No hay datos de MMLU, HumanEval, GSM8K ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; para un modelo de 8B en bf16 se sitúa típicamente en torno a 16 GB, y en GGUF q8_0 en torno a 8-9 GB, pero el autor no publica cifras.
- GPU recomendadas: el entrenamiento se realizó en una a10g-small (24 GB); para inferencia no se especifican GPU recomendadas.
- Cabe en GPU de consumo: no confirmado por el autor; el repo GGUF q8_0 está pensado para servir con llama.cpp en CPU/GPU, lo que sugiere viabilidad en GPUs de consumo con suficiente VRAM.
- Opciones de despliegue: transformers + peft (cargando el adaptador sobre el base), o llama.cpp con el repo GGUF XyourfatherX/Lucy-Qwen3-8B-v1-GGUF. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lucy-Qwen3-8B-v1 | 8B (adaptador LoRA) | No disponible | Sin benchmarks; eval loss 1,191 | Apache 2.0 | HF, 0 descargas |
| huihui-ai/Huihui-Qwen3-8B-abliterated-v2 | 8B | No disponible | No disponible | No disponible | HF (base) |
| Qwen3-8B (original) | 8B | No disponible | No disponible | No disponible | HF |

No se dispone de datos de benchmarks ni de contexto para establecer una comparativa cuantitativa fiable; la única diferencia documentada es que Lucy añade un SFT sobre datos uncensored al base abliterated.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo no está alineado con ninguna política de despliegue y no está destinado a uso por terceros.
- Hereda el comportamiento uncensored del base abliterated y de los datos de entrenamiento; no aplica filtros de seguridad.
- Riesgo de alucinación: no evaluado; el entrenamiento con pérdida sobre secuencia completa y sin enmascarado de solo-completado puede degradar la calidad de las respuestas.
- Sin benchmarks públicos: no hay evidencia de rendimiento en tareas estándar (razonamiento, código, matemáticas).
- Idiomas soportados no documentados; el dataset de entrenamiento es en inglés, por lo que el rendimiento en castellano es incierto.
- Licencia Apache 2.0 en el adaptador, pero el base abliterated puede tener condiciones propias no detalladas en la información disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario nulos.
- El adaptador requiere cargar el base huihui-ai/Huihui-Qwen3-8B-abliterated-v2; no es un modelo autónomo.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/XyourfatherX/Lucy-Qwen3-8B-v1
- Hugging Face (GGUF q8_0): https://huggingface.co/XyourfatherX/Lucy-Qwen3-8B-v1-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3-8B-abliterated-v2
- Dataset: https://huggingface.co/datasets/QuixiAI/dolphin
- Seguimiento de entrenamiento (Trackio): https://XyourfatherX-lucy-8b-uncensored-sft-trackio.hf.space?project=lucy-8b-uncensored-sft&runs=XyourfatherX-1797928487&sidebar=collapsed
