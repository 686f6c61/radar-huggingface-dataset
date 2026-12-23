# YuvrajSingh9886/mathy-sft

## Resumen

`mathy-smollm2-sft-k0` es un ajuste fino completo (full fine-tuning) del modelo instructivo `HuggingFaceTB/SmolLM2-360M-Instruct`, publicado por el usuario YuvrajSingh9886 dentro del proyecto Mathy. El objetivo es especializar un modelo de 361,8 millones de parámetros en la resolución de problemas matemáticos de primaria del conjunto GSM8K, forzando una salida estructurada con etiquetas `<reasoning>` y `<answer>`.

El modelo se entrenó en Apple Silicon (MPS) con TRL `SFTTrainer` en precisión `bf16`, sin ejemplos few-shot (`k=0`), durante 4 épocas sobre las 7.473 muestras de entrenamiento de `openai/gsm8k` y con una longitud máxima de secuencia de 512 tokens. Su relevancia radica en que demuestra que un modelo de menos de 400 millones de parámetros puede aprender un formato de razonamiento explícito y obtener una precisión estricta de 0,1653 en el conjunto de test de GSM8K, frente al 0,0000 del modelo base con prompting directo.

Es un modelo de investigación y experimentación, con 70 descargas y 0 likes en el momento de la consulta, orientado a reproducir experimentos de post-entrenamiento en hardware de consumo, no a despliegues de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia SmolLM2) |
| Parametros totales | 361.821.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; `max_length` de entrenamiento: 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente fp16/bf16) |
| Idiomas soportados | ingles (`en` segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SmolLM2-360M-Instruct, un transformer decoder-only con atención causal estándar. El ajuste es de parámetros completos (no LoRA), realizado con el `SFTTrainer` de TRL sobre MPS en `bf16`. La configuración de entrenamiento documentada incluye: tasa de aprendizaje 1,575e-4 (mejor valor de un estudio de Optuna), tamaño de batch efectivo 2 (`bs=1`, `ga=2`), 4 épocas con selección del mejor checkpoint por `eval_loss`, `max_length=512` y `packing=false`. No se usan demostraciones few-shot en entrenamiento (`k=0`, semilla 7).

El conjunto de datos es únicamente `openai/gsm8k` (7.473 ejemplos de entrenamiento y 1.319 de test), reformateado para que las respuestas sigan el esquema `<reasoning>...</reasoning>` seguido de `<answer>...</answer>`. No se documenta RLHF, DPO ni ninguna otra etapa de alineamiento posterior al SFT. La evaluación se realizó con una tarea personalizada de `lm-eval` para GSM8K (`max_gen_toks=1024`, `batch_size=32`, `float16` en MPS) y decodificación greedy con tres semillas (7, 42 y 1234).

## Capacidades

- Resolución de problemas aritméticos de primaria del estilo GSM8K con razonamiento paso a paso.
- Generación de salida estructurada con etiquetas `<reasoning>` y `<answer>` (el 97,4 % de las generaciones evaluadas contienen ambas etiquetas correctamente cerradas).
- Conversación multi-turno básica mediante plantilla de chat, heredada de SmolLM2-360M-Instruct.
- Generación de texto en inglés; el soporte multilingüe no está documentado y la model card solo declara `en`.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido más allá del formato de etiquetas descrito.

## Casos de uso

- Evaluación de técnicas de post-entrenamiento en hardware de consumo: el modelo sirve como referencia reproducible para comparar full fine-tuning frente a LoRA en modelos de menos de 500 millones de parámetros sobre GSM8K, con logs y recetas publicados en el repositorio de datos del proyecto.
- Investigación sobre formatos de razonamiento estructurado: permite estudiar cómo el ajuste con etiquetas `<reasoning>`/`<answer>` afecta a la precisión estricta frente a la extracción flexible, dado que ambas métricas coinciden (0,1653) en este modelo.
- Generación de datos sintéticos de razonamiento matemático: puede utilizarse para producir trazas de razonamiento paso a paso en inglés que luego se filtren por corrección antes de usarse en el entrenamiento de modelos mayores.
- Prototipado educativo de asistentes matemáticos: con 361,8 millones de parámetros cabe en cualquier GPU de consumo y permite demostrar en un aula o taller el funcionamiento de un asistente que muestra su razonamiento antes de la respuesta.
- Benchmark de pipelines de evaluación: la tarea personalizada de `lm-eval` y las métricas strict/flex/proper tags documentadas permiten validar infraestructura de evaluación (harness, extracción de respuestas, semillas) antes de escalar a modelos mayores.
- Pruebas de cuantización y despliegue ligero: al ser un modelo pequeño en safetensors, es adecuado para experimentar con conversión a GGUF y ejecución en CPU o en dispositivos con poca memoria, aunque el autor no publica versiones cuantizadas.

## Benchmarks y rendimiento

Resultados en el conjunto de test de GSM8K (`n=1319`, decodificación greedy, media de 3 semillas):

| Metrica | Valor |
|---|---|
| strict (`exact_match,strict-match`, número dentro de `<answer>`) | 0,1653 ± 0,0000 |
| flex (`exact_match,flexible-extract`, cualquier número en la salida) | 0,1653 ± 0,0000 |
| Etiquetas correctas (`<reasoning>` y `<answer>` cerradas) | 97,4 ± 0,0 % |
| `eval_loss` | 0,4668 |

Comparativa dentro del proyecto Mathy sobre SmolLM2-360M-Instruct:

| Modelo | Tipo | k | strict | flex | Etiquetas correctas |
|---|---|---:|---:|---:|---:|
| `mathy-smollm2-sft-k0` (este modelo) | Full-FT | 0 | 0,1653 ± 0,0000 | 0,1653 ± 0,0000 | 97,4 ± 0,0 % |
| `mathy-smollm2-sft-k1` | Full-FT | 1 | 0,1825 ± 0,0031 | 0,1825 ± 0,0031 | 99,2 ± 0,2 % |
| `mathy-smollm2-sft-k3` | Full-FT | 3 | 0,166 ± 0,002 | no disponible | 99,6 % |
| `mathy-smollm2-sft-lora-k0` | LoRA | 0 | 0,1835 ± 0,0000 | 0,1835 ± 0,0000 | 96,6 ± 0,0 % |
| `mathy-smollm2-sft-lora-k1` | LoRA | 1 | 0,1676 ± 0,0027 | 0,1676 ± 0,0027 | 99,0 ± 0,3 % |
| `mathy-smollm2-sft-lora-k3` | LoRA | 3 | 0,1706 ± 0,0023 | 0,1706 ± 0,0023 | 99,9 ± 0,1 % |

Referencia del modelo base `SmolLM2-360M-Instruct` con prompting: k=0 strict 0,0000 / flex 0,0819 (0,0 % de etiquetas); k=5 strict 0,0882 ± 0,0134 / flex 0,0917 ± 0,0157 (92,6 ± 0,4 % de etiquetas).

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,8-1 GB solo para pesos (361,8 M de parámetros), más overhead de activaciones y caché KV; el repositorio ocupa 4,3 GB, lo que sugiere que puede contener varios artefactos además de los pesos principales.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, así como en Apple Silicon vía MPS (el autor entrenó y evaluó en MPS).
- También es viable en CPU con cuantización a 8 o 4 bits, aunque no se publican versiones GGUF en el repositorio.
- Opciones de despliegue: `transformers` con `device_map="auto"` (ejemplo oficial en la model card), vLLM, llama.cpp u Ollama tras conversión a GGUF; no se documentan despliegues con TGI.
- Latencia y throughput: no disponibles. La evaluación usó `batch_size=32` y `max_gen_toks=1024` en `float16` sobre MPS, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K strict | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mathy-smollm2-sft-k0` (este) | 361,8 M | 512 en entrenamiento (contexto nativo no disponible) | 0,1653 | apache-2.0 | Hugging Face (70 descargas) |
| `HuggingFaceTB/SmolLM2-360M-Instruct` (base) | 361,8 M | no disponible en esta ficha | 0,0000 con k=0; 0,0882 con k=5 | apache-2.0 | Hugging Face |
| `mathy-gemma-sft-k0` (misma familia de experimentos, base Gemma-3-270m-it) | no disponible | no disponible | 0,0660 | no disponible | Hugging Face |
| `mathy-smollm2-sft-lora-k0` (misma base, LoRA) | 361,8 M | 512 en entrenamiento | 0,1835 | apache-2.0 | Hugging Face |

El modelo supera claramente al base con prompting directo (0,1653 frente a 0,0000 en strict) y queda ligeramente por debajo de las variantes LoRA y con un ejemplo few-shot del mismo proyecto (0,1835 y 0,1825 respectivamente).

## Limitaciones y advertencias

- Precisión baja en términos absolutos: solo acierta el 16,53 % de los problemas de GSM8K en modo estricto; no es apto para uso como calculadora o tutor fiable sin verificación.
- Entrenado exclusivamente en inglés y sobre un único dataset (GSM8K); el rendimiento fuera de ese dominio y en otros idiomas no está medido y previsiblemente será pobre.
- Riesgo alto de alucinación en razonamientos matemáticos: el formato correcto de etiquetas (97,4 %) no garantiza que el razonamiento intermedio sea válido.
- Longitud de contexto limitada: `max_length=512` durante el entrenamiento; problemas con razonamientos largos pueden truncarse.
- Licencia apache-2.0, permisiva para uso comercial, pero hereda las limitaciones y sesgos del modelo base SmolLM2-360M-Instruct.
- Modelo de investigación con 70 descargas y 0 likes; sin pipeline declarado en el Hub y sin versiones cuantizadas publicadas.
- La model card incluye una nota del autor indicando que se reejecutó con `packing=false` y `eff_bs=2` para alinearse con otras variantes del proyecto, lo que sugiere posibles diferencias de configuración respecto a ejecuciones previas.
- El identificador del repositorio en el Hub (`YuvrajSingh9886/mathy-sft`) difiere del nombre usado en la model card (`mathy-smollm2-sft-k0`); conviene verificar el identificador correcto antes de cargar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YuvrajSingh9886/mathy-sft
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset y logs del proyecto Mathy: https://huggingface.co/datasets/YuvrajSingh9886/Mathy
- Logs y receta de este brazo: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/sft/smollm2-full-k0
- Estudio Optuna: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/optuna/smollm2-sft-full-k0
- Charts y base de datos Trackio: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/trackio/mathy-smollm2-sft
- Colección Mathy: https://huggingface.co/collections/YuvrajSingh9886/mathy-6b1ffb436ee1c7bb16e4cfb1
- Código y WORKLOG: https://github.com/YuvrajSingh-mist/Paper-Replications-and-Experiments/tree/smollm-gsm8k/Post-Training/math/posttrain
- Variante k1: https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-k1
- Variante k3: https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-k3
- Variante LoRA k0: https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-lora-k0
