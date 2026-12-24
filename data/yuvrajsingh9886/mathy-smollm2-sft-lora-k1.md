# YuvrajSingh9886/mathy-smollm2-sft-lora-k1

## Resumen

`mathy-smollm2-sft-lora-k1` es un adaptador LoRA publicado por YuvrajSingh9886 sobre el modelo base `HuggingFaceTB/SmolLM2-360M-Instruct`, un transformer de 360 millones de parámetros. El adaptador forma parte del proyecto Mathy, cuyo objetivo es el post-entrenamiento de modelos instruct pequeños para resolver problemas aritméticos de GSM8K siguiendo una estructura fija de etiquetas de razonamiento (`<reasoning>` / `<answer>`) y un formato cerrado de respuesta.

El modelo resuelve un problema concreto: que un modelo de 360M parámetros produzca cadenas de razonamiento matemático bien delimitadas y una respuesta final extraíble, en lugar de texto libre difícil de parsear. Tras el ajuste SFT con 1 demostración few-shot por ejemplo (`k=1`), el adaptador eleva la exactitud estricta en el test de GSM8K (n=1319) de 0.0000 (prompt base con k=0) a 0.1676 ± 0.0027, con un 99.0 ± 0.3% de salidas con etiquetas bien formadas.

Es relevante ahora como referencia práctica de fine-tuning de bajo coste: se entrenó en Apple Silicon (MPS, bf16) con LoRA `r=16, α=128`, y viene acompañado de logs, estudio de hiperparámetros con Optuna y comparativas contra otras variantes del mismo proyecto (full-FT, LoRA k=0/k=3, familia Gemma-3-270m-it). Es un experimento de investigación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2-360M-Instruct) + adaptador LoRA |
| Parametros totales | 360M en el modelo base; rango LoRA r=16, α=128, dropout=0.05 en todas las capas lineales |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (`max_length` de entrenamiento); contexto nativo del base: no disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el base admite cuantizacion estandar de su ecosistema, sin datos publicados aqui) |
| Idiomas soportados | Ingles (`en` en la model card); otros idiomas: no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA compatible con PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `SmolLM2-360M-Instruct`, un transformer decoder-only de 360M parámetros con plantilla de chat instruct. El entrenamiento se realizó con TRL `SFTTrainer` en MPS (bf16), usando LoRA con rango 16, α=128 y dropout 0.05 en todas las capas lineales. El dataset es `openai/gsm8k` (7.473 ejemplos de entrenamiento, 1.319 de test), con 1 demostración few-shot por ejemplo (`k=1`, semilla 7), `packing=false`, `max_length=1024`, batch efectivo 2 (bs=1, ga=2) y 4 épocas, seleccionando el mejor checkpoint por `eval_loss`. La tasa de aprendizaje (2.607e-4) proviene de un estudio Optuna.

La innovación principal es de formato: los ejemplos se reescriben con etiquetas `<reasoning>` y `<answer>` cerradas, de modo que el modelo aprende a emitir razonamiento paso a paso delimitado y un número final aislado. Esto permite una evaluación estricta por extracción dentro de `<answer>…</answer>` y una evaluación flexible por búsqueda de cualquier número en la salida. No se reporta RLHF ni DPO; es SFT puro. El autor indica que una ejecución anterior entrenó por error SmolLM v1 durante 1 época y que esta versión corrige la configuración con SmolLM2-360M-Instruct.

## Capacidades

- Generación de texto y razonamiento matemático de tipo aritmético de primaria (GSM8K), con formato fijo de cadena de pensamiento y respuesta.
- Salida estructurada con etiquetas think de razonamiento y etiquetas de respuesta cerradas, con 99.0 ± 0.3% de formato correcto en el test.
- Instrucciones conversacionales básicas heredadas del modelo base instruct (plantilla de chat).
- Generación determinista con decodificación greedy en las evaluaciones reportadas.
- Multilingüe: solo inglés según la model card.
- Tool calling, function calling, agentes, visión y audio: no disponibles en la información proporcionada; no se han añadido y dependen de capacidades no documentadas del base.

## Casos de uso

- Evaluación experimental de post-entrenamiento en modelos pequeños: sirve como brazo LoRA de referencia en la comparativa Mathy (frente a full-FT y a k=0/k=3) para medir el efecto del formato estructurado en GSM8K.
- Investigación de extracción fiable de respuestas: el formato `<answer>…</answer>` permite parsear resultados numéricos sin heurísticas frágiles en pipelines de evaluación automatizada.
- Prototipado en Apple Silicon: su entrenamiento en MPS demuestra que el flujo LoRA + SFTTrainer es viable en un Mac para adaptar modelos de 360M con presupuesto mínimo.
- Generación de datos sintéticos de razonamiento: se pueden usar sus cadenas `<reasoning>` como plantillas para ampliar datasets matemáticos pequeños antes de filtrar por exactitud.
- Aplicaciones educativas offline de aritmética básica: con 360M parámetros es desplegable en portátiles o dispositivos embebidos para problemas escolares de suma, resta, multiplicación y división de varios pasos, aceptando una tasa de error alta.
- Base para destilación y ablaciones de hiperparámetros: los logs y el estudio Optuna publicados permiten reproducir y extender la receta con otros valores de k o rangos LoRA.
- Cliente de demostración de API PEFT: el snippet con `PeftModel.from_pretrained` sobre el base sirve como tutorial de carga de adaptadores LoRA en Hugging Face.

## Benchmarks y rendimiento

Resultados en GSM8K test (n=1319), greedy, 3 semillas {7, 42, 1234}, `max_gen_toks=1024`, `float16` en MPS:

| Metrica | Valor |
|---|---|
| strict (`<answer>`) | 0.1676 ± 0.0027 |
| flex (cualquier numero) | 0.1676 ± 0.0027 |
| Etiquetas bien formadas | 99.0 ± 0.3% |
| `eval_loss` | 0.3261 |

Comparativa dentro del proyecto Mathy sobre SmolLM2-360M-Instruct:

| Modelo | Tipo | k | strict | flex | Etiquetas |
|---|---|---:|---:|---:|---:|
| `mathy-smollm2-sft-k0` | Full-FT | 0 | 0.1653±0.0000 | 0.1653±0.0000 | 97.4±0.0% |
| `mathy-smollm2-sft-k1` | Full-FT | 1 | 0.1825±0.0031 | 0.1825±0.0031 | 99.2±0.2% |
| `mathy-smollm2-sft-k3` | Full-FT | 3 | 0.166±0.002 | no disponible | 99.6% |
| `mathy-smollm2-sft-lora-k0` | LoRA | 0 | 0.1835±0.0000 | 0.1835±0.0000 | 96.6±0.0% |
| `mathy-smollm2-sft-lora-k1` (este) | LoRA | 1 | 0.1676±0.0027 | 0.1676±0.0027 | 99.0±0.3% |
| `mathy-smollm2-sft-lora-k3` | LoRA | 3 | 0.1706±0.0023 | 0.1706±0.0023 | 99.9±0.1% |

Referencias del base sin adaptador: k=0 strict 0.0000 / flex 0.0819 (0.0% etiquetas); k=5 strict 0.0882±0.0134 / flex 0.0917±0.0157 (92.6±0.4% etiquetas). Familia Gemma-3-270m-it del mismo proyecto: `mathy-gemma-sft-k0` 0.0660 strict / 0.0667 flex; `mathy-gemma-sft-k1` 0.1064 strict / 0.1066 flex; `mathy-gemma-sft-k3` 0.0983 strict / 0.0983 flex.

No hay benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base es de 360M parámetros; en fp16 ronda ~0.7-0.8 GB de pesos y en cuantización de 4 bits ~0.25 GB, más overhead de activaciones y KV cache para contexto de hasta 1024 tokens (estimación orientativa; no publicada por el autor).
- GPU recomendadas: cualquier GPU consumer reciente basta; el entrenamiento y la evaluación se realizaron en Apple Silicon con MPS. No se reportan tiempos en A100, H100 ni RTX 4090.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4090, Apple M-series) y en CPU para inferencia lenta.
- Opciones de despliegue: carga mediante `transformers` + `peft` según el snippet de la model card. Compatibilidad con vLLM, llama.cpp, Ollama o TGI no está documentada para este adaptador; requeriría fusionar el LoRA en el base previamente (no verificado en la información proporcionada).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K strict | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mathy-smollm2-sft-lora-k1` | 360M + LoRA r=16 | 1024 (entrenamiento) | 0.1676 | Apache-2.0 | HF, adaptador PEFT |
| `mathy-smollm2-sft-lora-k0` | 360M + LoRA r=16 | 1024 | 0.1835 | Apache-2.0 | HF, adaptador PEFT |
| `mathy-smollm2-sft-lora-k3` | 360M + LoRA r=16 | 1024 | 0.1706 | Apache-2.0 | HF, adaptador PEFT |
| `mathy-smollm2-sft-k1` | 360M full-FT | 1024 | 0.1825 | Apache-2.0 | HF, pesos completos |
| `mathy-gemma-sft-k1` | ~270M full-FT | no disponible | 0.1064 | no disponible | HF |
| `SmolLM2-360M-Instruct` (base) | 360M | no disponible | 0.0000 (k=0) | Apache-2.0 | HF |

Dentro de la comparativa, este brazo queda por detrás de las variantes LoRA k=0 (0.1835) y k=3 (0.1706) y de la full-FT k=1 (0.1825), pero supera claramente a la familia Gemma-3-270m-it (0.1064 máximo) y al base sin adaptar. La diferencia con k=0 y k=3 es pequeña y las desviaciones típicas se solapan. Otros modelos comparables externos: no disponibles en la información proporcionada.

## Limitaciones y advertencias

- Exactitud baja: 16.8% en GSM8K test; siete de cada diez problemas se resuelven mal. No apto para uso matemático fiable sin verificación.
- Tamaño reducido (360M): el razonamiento complejo y las matemáticas de más de unos pocos pasos están fuera de alcance.
- Dependencia del formato: la evaluación estricta exige etiquetas cerradas; aunque el 99% las produce, el 1% restante requiere parseo tolerante.
- Entrenado solo en inglés y solo en GSM8K: riesgo alto de sobreajuste al estilo del dataset; capacidad de generalización no medida.
- Riesgo de alucinación numérica habitual en modelos de esta escala; la cadena de razonamiento puede ser plausible pero incorrecta.
- Licencia Apache-2.0 en el adaptador y en el base, compatible con uso comercial; el dataset GSM8K tiene sus propios términos (MIT según su ficha, no verificado aquí).
- Es un checkpoint de investigación sin pipeline declarado, con 0 descargas y 0 likes en el momento de la consulta; sin mantenimiento documentado.
- El autor documenta un error previo de configuración (entrenó SmolLM v1 una época); conviene verificar la reproducibilidad con los logs publicados antes de citar resultados.
- No hay datos de compatibilidad con servidores de inferencia ni de rendimiento en hardware GPU estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-lora-k1
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset del proyecto Mathy (logs y evaluaciones): https://huggingface.co/datasets/YuvrajSingh9886/Mathy
- Logs y receta de este brazo: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/sft/smollm2-lora-k1
- Estudio Optuna HPO: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/optuna/smollm2-sft-lora-k1
- Charts y base de datos Trackio: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/trackio/mathy-smollm2-sft-lora
- Coleccion Mathy: https://huggingface.co/collections/YuvrajSingh9886/mathy-6b1ffb436ee1c7bb16e4cfb1
- Codigo y WORKLOG: https://github.com/YuvrajSingh-mist/Paper-Replications-and-Experiments/tree/smollm-gsm8k/Post-Training/math/posttrain
- Variantes comparadas: https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-lora-k0 · https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-lora-k3 · https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-k0 · https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-k1 · https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-k3 · https://huggingface.co/YuvrajSingh9886/mathy-gemma-sft-k0 · https://huggingface.co/YuvrajSingh9886/mathy-gemma-sft-k1 · https://huggingface.co/YuvrajSingh9886/mathy-gemma-sft-k3
