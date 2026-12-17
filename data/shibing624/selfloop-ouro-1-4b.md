# shibing624/SelfLoop-Ouro-1.4B

## Resumen

SelfLoop-Ouro-1.4B es un modelo de lenguaje de 1.434 millones de parametros derivado de ByteDance/Ouro-1.4B-Thinking mediante un post-entrenamiento con SelfLoop-RL, una receta de aprendizaje por refuerzo (Short-GRPO combinado con DCSD, Depth-Cross Self-Distillation) que ajusta el modelo para mejorar el razonamiento matematico reduciendo la longitud de las cadenas de pensamiento generadas. Lo publica el usuario shibing624 bajo licencia Apache-2.0.

La arquitectura es un modelo de lenguaje "looped" con profundidad recurrente: el modelo reutiliza bloques de transformer en un bucle de T pasos (T=4 en el modelo base), de modo que la profundidad efectiva de computo se controla en tiempo de inferencia sin aumentar el numero de parametros. El post-entrenamiento con DCSD destila desde un profesor con T=8 hacia un estudiante con T=4, anclando la capacidad de razonamiento en la profundidad recurrente entrenada.

Su relevancia actual radica en que demuestra que un modelo de 1.4B con profundidad recurrente puede superar a modelos densos mas grandes (Qwen3-1.7B y Qwen3-4B) en MATH-500 y GSM8K, con menos tokens de salida y transferencia zero-shot a tareas de codigo. Es un caso de estudio de como el RL y la destilacion entre profundidades de recurrencia pueden optimizar la eficiencia de razonamiento en modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped language model con profundidad recurrente (recurrent-depth), basado en ByteDance/Ouro-1.4B-Thinking, con `total_ut_steps = 4` |
| Parametros totales | 1.434.652.673 (segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte de ByteDance/Ouro-1.4B-Thinking, un transformer con profundidad recurrente ("looped"): en lugar de apilar capas distintas, reutiliza un bloque en un bucle de `total_ut_steps = 4` iteraciones, lo que permite variar la profundidad de computo en inferencia (T=1, 2, 3, 4, 6, 8). Sobre esta base se aplica SelfLoop-RL, una receta de RL que combina Short-GRPO (con modelado de longitud mediante rampa lineal no saturada y normalizacion de ventajas por grupo con `std` relativa) y DCSD (Depth-Cross Self-Distillation), que destila las salidas de un profesor con T=8 hacia el estudiante con T=4 con un peso de destilacion de 0.05 y KL acotada en el rango [0, 10.0].

El entrenamiento RL se realizo exclusivamente con datos de matematicas. El barrido causal de profundidad sobre `eval_240` (T=1/2/3/4/6/8: 30.42% / 63.33% / 70.42% / 73.33% / 72.92% / 71.67%) confirma que el pico de razonamiento queda anclado en la profundidad recurrente entrenada T=4. La receta y el codigo de entrenamiento estan publicados en el repositorio `shibing624/selfloop-rl`.

## Capacidades

- Generacion de texto y razonamiento matematico de varios pasos (MATH-500, GSM8K).
- Generacion de codigo con transferencia zero-shot desde el entrenamiento solo en matematicas (HumanEval y MBPP+).
- Razonamiento con cadenas de pensamiento ("thinking") heredado del modelo base Ouro-1.4B-Thinking.
- Profundidad de computo configurable en inferencia mediante el numero de pasos recurrentes (`ut_steps`).
- Formato conversacional (pipeline `text-generation`, tag `conversational`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni capacidades multilingues especificas.

## Casos de uso

- Evaluacion de razonamiento matematico en entornos de investigacion: el modelo sirve como referencia para medir el efecto del RL y la destilacion entre profundidades de recurrencia sobre MATH-500 y GSM8K, con metricas de precision y longitud de salida ya publicadas.
- Generacion de codigo en pipelines de evaluacion: aunque se entreno solo con matematicas, transfiere zero-shot a HumanEval y MBPP+ con +2.03 pp sobre la base, por lo que es util como generador de codigo en scripts de evaluacion batch con vLLM.
- Despliegue en entornos con recursos limitados: con 1.4B de parametros y pesos en bfloat16 (repo de 2.9 GB), cabe en GPUs de consumo y permite experimentar con profundidad recurrente ajustable para equilibrar latencia y calidad.
- Investigacion sobre eficiencia de cadenas de pensamiento: el modelo reduce tokens de salida un 24.2% en MATH-500 y un 33.7% en GSM8K respecto a la base, lo que lo hace adecuado para estudiar trade-offs entre precision y coste de inferencia.
- Base para fine-tuning posterior: al estar bajo Apache-2.0 y en formato transformers con `trust_remote_code`, se puede adaptar con LoRA o SFT a dominios especificos partiendo de un modelo ya optimizado para razonamiento conciso.
- Experimentos de destilacion entre profundidades: el codigo de SelfLoop-RL permite reproducir la receta DCSD y aplicarla a otros modelos looped de la familia (SelfLoop-Ouro-2.6B, SelfLoop-Qwen4-35B-A3B).

## Benchmarks y rendimiento

Resultados publicados en la model card (greedy, `temperature = 0.0`, `max_new_tokens = 4096`):

| Modelo | MATH-500 (n=500) | GSM8K (n=1319) | eval_240 (n=240) | eval_240 avg@4 / pass@4 | Code OOD (n=542, HE / MBPP+) |
|---|---|---|---|---|---|
| Ouro-1.4B-Thinking (T=4 base) | 82.00% @ 2.091 tok | 91.13% @ 857 tok | 70.83% @ 2.209 tok | 71.67% / 78.75% | 72.88% @ 1.785 tok (82.3% / 68.8%) |
| Qwen3-1.7B (RL control v3 s30) | 81.20% @ 2.502 tok | 88.70% @ 1.366 tok | 69.58% @ 2.517 tok | 68.75% / 74.17% | 67.34% @ 1.744 tok (74.4% / 64.3%) |
| Qwen3-4B (Thinking base) | 79.60% @ 3.106 tok | 92.49% @ 1.950 tok | 69.17% @ 2.946 tok | 68.96% / 76.67% | 70.48% @ 2.165 tok (—) |
| SelfLoop-Ouro-1.4B (DCSD+RL v3 s30) | 86.40% @ 1.585 tok | 91.89% @ 568 tok | 73.33% @ 1.797 tok | 72.71% / 81.25% | 74.91% @ 1.446 tok (82.9% / 71.4%) |

Barrido causal de profundidad sobre eval_240 (T=1/2/3/4/6/8): 30.42% / 63.33% / 70.42% / 73.33% / 72.92% / 71.67%.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB en bfloat16 para los pesos (1.434 millones de parametros, repo de 2.9 GB), mas memoria para KV cache y activaciones; el contexto no esta documentado, por lo que la VRAM total depende de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para bfloat16; A100, H100 o RTX 4090 para evaluacion batch con vLLM.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores con bfloat16 o cuantizacion; no se documentan cuantizaciones oficiales GGUF.
- Opciones de despliegue: transformers con `trust_remote_code=True` (ejemplo oficial) y vLLM para evaluacion batch (script `scripts/eval_math_vllm.py`). No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La model card reporta longitudes medias de salida (568-1.797 tokens segun benchmark) pero no tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SelfLoop-Ouro-1.4B | 1.434M | No disponible | 86.40% | 91.89% | Apache-2.0 | Hugging Face (shibing624) |
| Ouro-1.4B-Thinking (base) | ~1.4B | No disponible | 82.00% | 91.13% | Apache-2.0 (segun la card) | Hugging Face (ByteDance) |
| Qwen3-1.7B | ~1.7B | No disponible en la informacion | 81.20% | 88.70% | No disponible en la informacion | Hugging Face (Qwen) |
| Qwen3-4B (Thinking) | ~4B | No disponible en la informacion | 79.60% | 92.49% | No disponible en la informacion | Hugging Face (Qwen) |

SelfLoop-Ouro-1.4B supera a su base en MATH-500 (+4.40 pp) y GSM8K (+0.70 pp) con menos tokens, y supera a Qwen3-1.7B y Qwen3-4B en MATH-500 y eval_240 pese a tener menos parametros. Qwen3-4B mantiene la mejor puntuacion en GSM8K (92.49%).

## Limitaciones y advertencias

- El RL se entreno exclusivamente con datos de matematicas; el rendimiento en otros dominios (codigo, conocimiento general, instrucciones abiertas) solo esta validado de forma limitada (transferencia zero-shot a HumanEval y MBPP+).
- No se documentan sesgos conocidos ni evaluaciones de seguridad o alucinacion; en produccion conviene validar salidas en dominios fuera de matematicas.
- La longitud de contexto y los idiomas soportados no estan disponibles; no se debe asumir soporte multilingue ni ventanas largas.
- Requiere `trust_remote_code=True` por el codigo personalizado de la arquitectura looped, lo que implica ejecutar codigo remoto del repositorio.
- La profundidad recurrente debe fijarse en T=4 para obtener el rendimiento publicado; otros valores de T degradan el resultado (segun el barrido causal).
- La licencia Apache-2.0 permite uso comercial, pero se hereda de ByteDance/Ouro-1.4B-Thinking y conviene verificar las condiciones del modelo base.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shibing624/SelfLoop-Ouro-1.4B
- Modelo base: https://huggingface.co/ByteDance/Ouro-1.4B-Thinking
- Codigo y recetas de entrenamiento: https://github.com/shibing624/selfloop-rl
- Familia de modelos: https://huggingface.co/shibing624/SelfLoop-Ouro-1.4B
- Familia de modelos (2.6B): https://huggingface.co/shibing624/SelfLoop-Ouro-2.6B
- Familia de modelos (Qwen4-35B-A3B): https://huggingface.co/shibing624/SelfLoop-Qwen4-35B-A3B
