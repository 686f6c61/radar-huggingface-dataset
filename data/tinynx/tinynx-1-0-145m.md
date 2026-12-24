# TinyNX/TinyNX-1.0-145M

## Resumen

TinyNX-1.0-145M es un modelo de lenguaje pequeño (SLM) de 145 millones de parámetros desarrollado por TinyNX, publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo base (no instruct) orientado a la generación de texto en inglés, entrenado con 59.000 millones de tokens en cuatro días sobre una única GPU RTX PRO 6000 Blackwell de 96 GB. Su relevancia radica en ser la primera incursión del autor en el entrenamiento de SLM desde cero con una arquitectura híbrida poco habitual en este rango de tamaño.

La arquitectura combina capas GatedDeltaNet (un mecanismo de atención lineal de tipo delta) con Gated GQA, sumando 28 capas físicas, un vocabulario BPE personalizado de 36.864 tokens y una longitud de contexto de 4.096 tokens. El modelo se distribuye en formato safetensors con código personalizado (`trust_remote_code=True`), lo que exige confiar en el código del repositorio para cargarlo.

Por su tamaño y ventana de contexto, está pensado para experimentación en entornos con recursos limitados (inferencia en CPU, GPU de consumo o nodos edge) y como banco de pruebas para investigar arquitecturas híbridas eficientes en tokens, más que para tareas de producción exigentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida GatedDeltaNet + Gated GQA, 28 capas físicas |
| Parametros totales | 144.983.437 (metadatos Hub) / 144.721.277 (model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible de forma explícita; pesos en safetensors, compatible con cuantización estándar (fp16, int8, 4-bit) vía librerías de terceros |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con código personalizado, `custom_code`) |

## Arquitectura y entrenamiento

TinyNX-1.0-145M emplea una arquitectura híbrida que alterna capas GatedDeltaNet —un mecanismo de atención lineal basado en deltas con compuertas, orientado a reducir el coste computacional del contexto— con capas Gated GQA (Grouped Query Attention con compuertas). El modelo cuenta con 28 capas físicas y un tokenizador BPE propio con un vocabulario de 36.864 entradas. La ventana de contexto es de 4.096 tokens, una cifra modesta pero suficiente para muchas tareas de generación y evaluación zero-shot.

El entrenamiento se realizó en tres fases sobre una sola GPU RTX PRO 6000 Blackwell (96 GB), consumiendo un total de 59.000 millones de tokens:
1. Pretraining base (30B tokens) sobre un corpus abierto que mezcla ClimbMix, Nemotron-CC-Math y FinePhrase.
2. Pipeline de autoentrenamiento (4B tokens) con datos generados por el propio modelo y filtrados por un pipeline cerrado (según la model card, no abierto).
3. Cooldown final (25B tokens) evitando shards ya vistos de Nemotron-CC-Math y ClimbMix.

Entre los datasets mencionados en los metadatos figuran adicionalmente FineMath, TinyPython y TxT360-v2. No se documenta el uso de RLHF ni DPO; el modelo se presenta como base, sin ajuste de instrucciones.

## Capacidades

- Generación de texto en inglés a partir de un prompt, en modo continuación (modelo base, sin plantilla de chat).
- Evaluación zero-shot de comprensión del lenguaje (HellaSwag, ARC, PIQA) y aritmética básica (ArithMark-3).
- Razonamiento de sentido común y preguntas de opción múltiple en inglés.
- Capacidades matemáticas básicas, reforzadas por el uso de Nemotron-CC-Math y FineMath en el corpus.
- Generación de código de forma limitada, apoyada por el dataset TinyPython.
- Inferencia tanto en CPU como en GPU mediante `transformers` (requiere `trust_remote_code=True`).
- No dispone de tool calling, function calling, modo de razonamiento explícito (etiquetas think), visión, audio ni capacidades de agente documentadas.

## Casos de uso

- Experimentación académica con arquitecturas híbridas GatedDeltaNet + GQA: el modelo es un sujeto de estudio pequeño y entrenable en una sola GPU, idóneo para comparar eficiencia de entrenamiento por token frente a transformers clásicos del mismo tamaño.
- Prototipado de pipelines de generación en local: con 145M de parámetros cabe en CPU o en cualquier GPU de consumo, lo que permite validar integraciones con `transformers` antes de escalar a modelos mayores.
- Evaluación zero-shot reproducible: el repositorio incluye script `scripts/benchmark.py` y configuraciones de `lm-evaluation-harness`, útil como plantilla para montar evaluaciones de SLM en investigación.
- Aprendizaje de tokenización BPE personalizada: el vocabulario de 36.864 tokens y el código personalizado permiten estudiar el impacto de un tokenizador propio en modelos pequeños.
- Fine-tuning posterior en dominios concretos en inglés: al ser un modelo base pequeno con licencia Apache 2.0, es viable adaptarlo con LoRA o fine-tuning completo a tareas específicas (clasificación de texto, generación estructurada sencilla) en entornos con recursos limitados.
- Investigación sobre autoentrenamiento y cooldown: la model card documenta un pipeline de self-training de 4B tokens y una fase de cooldown de 25B, lo que sirve de referencia para estudios sobre curvas de aprendizaje en SLM.
- Demostraciones educativas sobre mecánica de atención lineal: las capas GatedDeltaNet pueden compararse con atención estándar en cursos o tutoriales sobre eficiencia de contexto.

## Benchmarks y rendimiento

Los resultados declarados por el autor (todos zero-shot `acc_norm`, salvo indicación) son los siguientes:

| Benchmark | Metrica | Resultado | Herramienta |
|---|---|---|---|
| ARC-Challenge | acc_norm | 31,31 | lm-evaluation-harness 0.4.13 |
| HellaSwag | acc_norm | 42,31 | lm-evaluation-harness 0.4.13 |
| PIQA | acc_norm | 66,10 | lm-evaluation-harness 0.4.13 |
| ARC-Easy | acc_norm | 56,27 | lm-evaluation-harness 0.4.13 |
| ArithMark-3 | acc_norm | 46,40 | ArithMark 3.0 script |
| Media (5 benchmarks) | acc_norm | 48,48 | Media de los cinco |

Nota: el autor indica que ArithMark-3 en precisión bruta obtiene 46,10. Las condiciones de evaluación fueron: `lm_eval` 0.4.13, `dtype=float16`, `batch_size=32`, `device=cuda:0` para los benchmarks estándar; y `dtype=float32`, `batch_size=8`, `max_context=1024` para ArithMark-3. No se han publicado resultados adicionales de benchmarks (por ejemplo MMLU, HumanEval o GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: en fp16, aproximadamente 290 MB para los pesos (145M × 2 bytes), más overhead de activaciones y KV cache; en 4-bit, alrededor de 80-100 MB.
- GPU recomendadas: cualquier GPU moderna; el modelo cabe holgadamente en RTX 4090, RTX 3060, A100, H100 o GPUs de portátil con 4 GB o más. El autor entrenó en una RTX PRO 6000 Blackwell de 96 GB, pero solo para el entrenamiento completo (59B tokens en 4 días).
- Cabe en GPU de consumo: sí, prácticamente en cualquier modelo con 2 GB o más de VRAM; también en CPU.
- Opciones de despliegue: inferencia vía `transformers` con `trust_remote_code=True` (documentada). No se menciona soporte verificado para vLLM, llama.cpp, Ollama ni TGI; al usar capas personalizadas, es probable que requiera conversión o portado a esos motores.
- Latencia y throughput: no disponible en la información proporcionada. A modo orientativo, con 145M parámetros en una GPU moderna debería alcanzar cientos de tokens por segundo, pero no hay mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Benchmark disponible | Notas |
|---|---|---|---|---|---|
| TinyNX-1.0-145M | 145M | 4.096 | Apache 2.0 | Media acc_norm 48,48 en 5 benchmarks | Arquitectura híbrida GatedDeltaNet + GQA, solo inglés |
| SmolLM2-135M | 135M | 8.192 | Apache 2.0 | No disponible en esta ficha | Transformer estándar, multilingüe parcial, ampliamente adoptado |
| Qwen2.5-0.5B | 494M | 32.768 | Apache 2.0 | No disponible en esta ficha | Transformer, multilingüe, con variantes instruct |
| Pythia-160M | 160M | 2.048 | Apache 2.0 | No disponible en esta ficha | Investigación, solo inglés |

Comparativa basada en datos públicos conocidos de los modelos alternativos; no se dispone de sus resultados directos en esta información. TinyNX destaca por su arquitectura híbrida y bajo coste de entrenamiento por token, aunque su contexto (4.096) es menor que SmolLM2-135M (8.192) o Qwen2.5-0.5B (32.768).

## Limitaciones y advertencias

- Modelo base sin ajuste de instrucciones: no está alineado para conversación ni para seguir órdenes; requiere fine-tuning o prompting específico para tareas.
- Solo inglés: el tokenizador y los datos están orientados al inglés; el rendimiento en castellano u otros idiomas es previsiblemente bajo.
- Contexto limitado a 4.096 tokens: restringe tareas de razonamiento de largo alcance o resúmenes extensos.
- Riesgo de alucinación propio de un SLM base entrenado con 59B tokens: la calidad factual y el razonamiento complejo son limitados.
- Los resultados de benchmarks no están verificados independientemente (`verified: false` en `model-index`); las puntuaciones son declaradas por el autor.
- Requiere `trust_remote_code=True`: la carga exige ejecutar código personalizado del repositorio, lo que introduce un riesgo de seguridad en producción.
- Parte del pipeline de entrenamiento (self-training) utiliza componentes cerrados no públicos, lo que reduce la reproducibilidad completa.
- Licencia Apache 2.0: permite uso comercial, pero sin garantías de idoneidad para producción.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento explícito (etiquetas think).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TinyNX/TinyNX-1.0-145M
- Repositorio lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- Dataset ArithMark 3.0: https://huggingface.co/datasets/AxiomicLabs/Arithmark-3.0
- Dataset nvidia/Nemotron-ClimbMix: https://huggingface.co/datasets/nvidia/Nemotron-ClimbMix
- Dataset HuggingFaceFW/finephrase: https://huggingface.co/datasets/HuggingFaceFW/finephrase
- Dataset nvidia/Nemotron-CC-Math-v1: https://huggingface.co/datasets/nvidia/Nemotron-CC-Math-v1
- Dataset BertilBraun/TinyPython: https://huggingface.co/datasets/BertilBraun/TinyPython
- Dataset IFM/TxT360-v2: https://huggingface.co/datasets/IFM/TxT360-v2
- Dataset HuggingFaceTB/finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
