# WithinUsAI/Liquid.GPT6.Thinking.1B-GGUF

## Resumen
Liquid.GPT6.Thinking.1B-GGUF es la cuantización Q8_0 en formato GGUF del modelo WithinUsAI/Liquid.GPT6.Thinking.1B, un fine-tuning en tres fases de LiquidAI/LFM2.5-1.2B-Thinking realizado por WithinUsAI. El modelo emplea la arquitectura lfm2 (Lfm2ForCausalLM), con 16 capas híbridas (10 de convolución corta y 6 de atención completa), 2048 dimensiones ocultas y un vocabulario de 65536 tokens. El checkpoint tiene 1.170.340.608 parámetros y un tamaño de repo de 2,5 GB.

El modelo está orientado a razonamiento con modo "thinking" permanentemente activado, sin posibilidad de desactivarlo, y ofrece cuatro niveles de esfuerzo seleccionables mediante el kwarg `reasoning_effort` de la plantilla de chat: `med`, `high` (por defecto), `xhigh` y `xhyper`. Su entrenamiento se basa en 13 datasets de destilación de trazas de razonamiento y código, lo que lo hace relevante para tareas de generación de código, resolución de problemas matemáticos y razonamiento paso a paso en entornos con recursos limitados.

La licencia es LFM Open License v1.0 (etiquetada como `other` en el Hub), que permite uso comercial condicionado a un umbral de ingresos anuales de 10 millones de dólares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm2 (Lfm2ForCausalLM): 16 capas (10 short-conv + 6 full-attention), hidden 2048, vocab 65536, tied embedding |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (tensores 2D), F32 (normas y tensores pequeños) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | GGUF (148 tensores: 55 F32, 93 Q8_0) |

## Arquitectura y entrenamiento
El modelo se deriva de LiquidAI/LFM2.5-1.2B-Thinking mediante un fine-tuning en tres fases realizado por WithinUsAI. La arquitectura lfm2 combina capas de convolución corta con capas de atención completa, lo que reduce el coste computacional frente a un transformer puramente atencional. La tokenización usa un vocabulario de 65536 entradas con longitud efectiva de tokenizer de 64402, con BOS=1, EOS=7 y PAD=0.

El entrenamiento se apoya en 13 datasets de destilación, entre ellos TeichAI/gpt-5-codex-1000x, TeichAI/gpt-5.1-codex-max-1000x, TeichAI/gpt-5.1-high-reasoning-1000x, Roman1111111/gpt-5.4-step-by-step-reasoning, empero-ai/gpt-5.6-luna-sft-900x, greghavens/gpt-5.6-sol-coding-and-debugging-traces, zai-org/AgentInstruct, FlaneAI/GPT-6.1-Sol-Problem-solving-Reasoning-Distilled y FVLabs/tiny-gpt6.2sol-distill-math, entre otros. Las pérdidas de validación por fase fueron: fase 1 de 1,6476 a 1,4406; fase 2 de 2,3226 a 0,6540; fase 3 de 2,3351 a 1,9925 (los conjuntos de validación difieren entre fases, por lo que los valores no son comparables entre sí).

La fase de corrección (fix1, 2026-12-20) se entrenó con 269/269 pasos, 4300 ejemplos y 830747 tokens de pérdida, reduciendo la pérdida de validación de 2,1647 a 0,1391. Los datos de corrección incluyeron openai/gsm8k (2000 ejemplos, MIT, semilla 1147, deduplicado respecto a benchmarks), 1600 ejemplos procedurales de profundidad de modo y 800 ejemplos procedurales de coding-think. Esta fase corrigió el formato de respuesta numérica (`#### number`), el escalado de profundidad por modo, el bloque de pensamiento vacío en coding, el modo med poco poblado y un bug de doble BOS en la plantilla.

## Capacidades
- Generación de texto conversacional y de razonamiento paso a paso con modo thinking permanentemente activado.
- Cuatro niveles de profundidad de razonamiento seleccionables: `med`, `high` (por defecto), `xhigh` y `xhyper`; valores inválidos o `"off"` lanzan error por diseño.
- Generación de código con trazas de pensamiento (entrenado con datasets de coding y debugging traces).
- Resolución de problemas matemáticos con formato de respuesta exacta `#### number`.
- Razonamiento multi-paso con escalado de profundidad por modo (verificado en prompts de coding y generales; débil en matemáticas).
- Cierre correcto del bloque de pensamiento y parada por EOS en la mayoría de generaciones greedy (11/12 en la evaluación de humo).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible explícitamente, aunque el entrenamiento incluye zai-org/AgentInstruct.

## Casos de uso
- Generación de código asistida en local: el modelo puede ejecutarse en CPU con llama.cpp (verificado en Kaggle CPU con llama-cpp-python 0.3.38) para autocompletar y razonar sobre tareas de programación, gracias a su entrenamiento con trazas de coding y debugging.
- Resolución de problemas matemáticos con formato estructurado: el fix1 reparó el formato de respuesta `#### number`, lo que permite integrar el modelo en pipelines que parsean respuestas numéricas exactas (15/20 en la evaluación de humo de problemas tipo GSM8K).
- Razonamiento paso a paso configurable: los cuatro modos de esfuerzo permiten ajustar la profundidad de pensamiento según el coste de latencia, útil en entornos donde se necesita controlar el número de tokens generados (por ejemplo, `med` para consultas rápidas y `xhigh`/`xhyper` para análisis complejos).
- Prototipado en hardware limitado: con 1,17B parámetros y cuantización Q8_0 (1,25 GB de archivo), el modelo cabe en GPUs de consumo y puede ejecutarse en CPU, adecuado para entornos de desarrollo sin GPU dedicada.
- Educación y tutores de razonamiento: el modo thinking permanentemente activado y los niveles de esfuerzo permiten mostrar el proceso de razonamiento completo, útil en herramientas educativas que explican paso a paso.
- Evaluación de modelos destilados: como derivado de LFM2.5-1.2B-Thinking con fine-tuning en 13 datasets de destilación, sirve como caso de estudio para investigadores que analizan el efecto de la destilación de trazas de razonamiento en modelos pequeños.
- Despliegue en pipelines de CI/CD para tareas de análisis de código: aunque no se documenta tool calling, el modelo puede usarse para generar explicaciones o correcciones de código en scripts automatizados con llama.cpp.

## Benchmarks y rendimiento
Evaluación de humo verificada sobre el GGUF corregido (SHA-256 `4599245b...`, 2026-12-20) con llama.cpp (llama-cpp-python 0.3.38) en Kaggle CPU, greedy (temperatura 0), renderizado single-BOS. Suite de 20 tareas de coding tipo HumanEval (ejecutadas) y 20 problemas tipo GSM8K (respuesta exacta `####`), con thinking en 4 modos x 3 prompts. El autor advierte que son señales de humo, no afirmaciones de leaderboard, y que los datos de entrenamiento son trazas destiladas, por lo que aplican caveats de contaminación.

| Metrica | Resultado (GGUF corregido) | GGUF pre-fix |
|---|---|---|
| Coding (20 tareas HumanEval-style) | 13/20 pass | 14/20 |
| Razonamiento (20 problemas GSM8K-style) | 15/20 exact `####` | 0/20 (formato) |
| Formato thinking (open+close) | 12/12 | 12/12 |
| Parada limpia por EOS | 11/12 | 11/12 |

Palabras de pensamiento por modo (coding): med 48, high 169, xhigh 241, xhyper 396. General: 57/109/203/374. Math: 26/50/45/41. El escalado de profundidad por modo es fuerte en coding y general, y débil en matemáticas. El autor recomienda fijar un límite de max-tokens, especialmente en `xhyper` (xhyper/coding alcanzó el tope de 512 tokens).

## Requisitos de hardware
- VRAM estimada para inferencia: el archivo Q8_0 ocupa 1.246.262.912 bytes (~1,25 GB); con overhead de runtime y contexto, se estima un uso de VRAM en torno a 2-3 GB, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponible. El modelo se verificó en CPU (Kaggle CPU) con llama-cpp-python.
- Cabe en GPU de consumo: sí, por tamaño (1,17B parámetros en Q8_0), aunque no se documentan pruebas en GPUs concretas (RTX 4090, etc.).
- Opciones de despliegue: llama.cpp (requiere build con soporte de arquitectura `lfm2`; builds antiguos sin soporte lfm2 se niegan a cargarlo). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. La generación greedy en CPU cerró el bloque think y paró por EOS en 11/12 casos; el presupuesto de 256 tokens se señaló como causa de un fallo de EOS en la evaluación previa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Liquid.GPT6.Thinking.1B-GGUF | 1,17B | no disponible | 13/20 coding, 15/20 razonamiento (humo) | lfm1.0 | GGUF en HF |
| LiquidAI/LFM2.5-1.2B-Thinking | ~1,2B | no disponible | no disponible | LFM Open License v1.0 | HF |
| WithinUsAI/Liquid.GPT6.Thinking.1B | ~1,17B | no disponible | no disponible | lfm1.0 | bf16 en HF |

El modelo base LFM2.5-1.2B-Thinking de Liquid AI es el origen directo; este GGUF es una cuantización Q8_0 del fine-tuning de WithinUsAI, no un modelo independiente. No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- Thinking permanentemente activado: no existe modo "off"; valores inválidos o `"off"` en `reasoning_effort` lanzan error por diseño. Los runtimes que no pasan kwargs de plantilla usan el modo `high` por defecto.
- Riesgo de alucinación: no cuantificado en la información disponible; los datos de entrenamiento son trazas destiladas, con caveats de contaminación reconocidos por el autor.
- Escalado de profundidad débil en matemáticas (palabras de pensamiento 26/50/45/41 en med/high/xhigh/xhyper), lo que puede producir razonamiento insuficiente en problemas matemáticos complejos.
- Requiere un build de llama.cpp con soporte de arquitectura `lfm2`; builds antiguos rechazan cargar el archivo.
- Bug de doble BOS corregido en fix1: el runtime debe añadir BOS una sola vez (`tokenizer.ggml.add_bos_token=true`); builds anteriores podían duplicar el BOS.
- Recomendación de fijar max-tokens, especialmente en `xhyper`, donde xhyper/coding alcanzó el tope de 512 tokens.
- Licencia LFM Open License v1.0: uso comercial condicionado a un umbral de ingresos anuales de 10 millones de dólares; se requiere atribución. Los datasets de entrenamiento mantienen sus licencias de origen (por ejemplo, gsm8k es MIT).
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe.
- Evaluación de humo con conjuntos auto-escritos y datos destilados: no es una afirmación de leaderboard y los resultados pueden no generalizar.
- Soporte de tool calling y agentes no documentado, lo que limita su uso en pipelines agénticos sin validación previa.

## Enlaces
- Modelo GGUF: https://huggingface.co/WithinUsAI/Liquid.GPT6.Thinking.1B-GGUF
- Modelo base bf16: https://huggingface.co/WithinUsAI/Liquid.GPT6.Thinking.1B
- Modelo original de Liquid AI: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Datasets de entrenamiento (selección): https://huggingface.co/datasets/TeichAI/gpt-5-codex-1000x, https://huggingface.co/datasets/TeichAI/gpt-5.1-codex-max-1000x, https://huggingface.co/datasets/TeichAI/gpt-5.1-high-reasoning-1000x, https://huggingface.co/datasets/Roman1111111/gpt-5.4-step-by-step-reasoning, https://huggingface.co/datasets/empero-ai/gpt-5.6-luna-sft-900x, https://huggingface.co/datasets/techfren/pelican-astra-trace, https://huggingface.co/datasets/greghavens/gpt-5.6-sol-coding-and-debugging-traces, https://huggingface.co/datasets/Kazuki1450/pb-traj-astra_6_3_xhigh, https://huggingface.co/datasets/Kazuki1450/pb-traj-astra_6_3_high, https://huggingface.co/datasets/zai-org/AgentInstruct, https://huggingface.co/datasets/Kazuki1450/pb-traj-astra_6_3_medium, https://huggingface.co/datasets/FlaneAI/GPT-6.1-Sol-Problem-solving-Reasoning-Distilled, https://huggingface.co/datasets/FVLabs/tiny-gpt6.2sol-distill-math
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Script de conversión y publicación mencionado: `LiquidGPT6_GGUF_Publish_Kaggle_Cell.py` (incluido en el repo del modelo)
