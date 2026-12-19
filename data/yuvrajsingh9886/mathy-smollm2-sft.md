# YuvrajSingh9886/mathy-smollm2-sft

## Resumen

`mathy-smollm2-sft` es un ajuste fino completo (full fine-tuning) del modelo `SmolLM2-360M-Instruct` de Hugging Face, desarrollado por YuvrajSingh9886 dentro del proyecto Mathy. El modelo está especializado en la resolución de problemas matemáticos de primaria del tipo GSM8K, generando respuestas estructuradas con etiquetas `reasoning` y `answer` que separan el razonamiento paso a paso del resultado final. El ajuste se realizó con `SFTTrainer` de TRL sobre el conjunto de entrenamiento de GSM8K (7.473 ejemplos) durante 4 épocas en hardware Apple Silicon con backend MPS en `bf16`.

Con 361,8 millones de parámetros, el modelo es un transformer decoder-only de la familia SmolLM2, pensado para ejecutarse en dispositivos con recursos limitados. Su relevancia radica en que demuestra hasta qué punto un modelo de menos de 400 millones de parámetros puede aprender un formato de salida estructurado y obtener una precisión estricta del 16,53 % en GSM8K, partiendo de un modelo base que con prompting directo y sin ejemplos obtiene un 0 % en modo estricto. Es un caso de estudio útil para investigar el post-entrenamiento de modelos pequeños en tareas de razonamiento matemático.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia SmolLM2) |
| Parametros totales | 361.821.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (max_length de entrenamiento: 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones derivadas como GGUF no publicadas por el autor) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 4,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de `HuggingFaceTB/SmolLM2-360M-Instruct`, un transformer decoder-only de 361,8 millones de parámetros. El proceso de post-entrenamiento fue un fine-tuning completo de todos los parámetros usando `SFTTrainer` de TRL en precisión `bf16` sobre Apple Silicon (backend MPS). Se entrenó sobre el split `train` de `openai/gsm8k` (7.473 ejemplos) durante 4 épocas, con una tasa de aprendizaje de 1,575e-4 seleccionada mediante Optuna, tamaño de batch efectivo de 2 (`bs=1`, `ga=2`), `max_length` de 512, sin packing y sin demos few-shot en entrenamiento (`k=0`). El checkpoint final se seleccionó por `eval_loss` (0,4668).

La innovación técnica principal es el formato de salida estructurado: el modelo aprende a emitir etiquetas `reasoning` con el razonamiento paso a paso y etiquetas `answer` con el resultado numérico final. El 97,4 % de las generaciones en el conjunto de test contienen ambas etiquetas correctamente cerradas, lo que facilita el parseo programático de la respuesta. No se empleó RLHF ni DPO en este ajuste.

## Capacidades

- Resolución de problemas matemáticos de primaria del estilo GSM8K con razonamiento paso a paso.
- Generación de texto estructurado con etiquetas `reasoning` y `answer` (97,4 % de generaciones con etiquetas correctas).
- Seguimiento de instrucciones conversacionales heredado del modelo base instruct.
- Generación de código y texto general básica (capacidad residual del modelo base, no reforzada en este ajuste).
- Soporte de chat template (`apply_chat_template`) con mensajes de sistema, usuario y asistente.
- Capacidad multilingüe limitada: el modelo está etiquetado únicamente para inglés.
- No dispone de tool calling, function calling, modo thinking nativo, visión ni audio.

## Casos de uso

- Evaluación de post-entrenamiento en modelos pequeños: sirve como referencia reproducible para comparar técnicas de SFT (full-FT frente a LoRA, con distintos valores de `k`) sobre el mismo modelo base y dataset, gracias a los logs y estudios de Optuna publicados.
- Extracción programática de respuestas matemáticas: el formato con etiquetas `answer` permite parsear el resultado final con una expresión regular fiable en el 97,4 % de los casos, lo que simplifica la integración en pipelines de evaluación automática.
- Prototipado en dispositivos de recursos limitados: con 361,8 millones de parámetros cabe en GPU de consumo y en Apple Silicon, útil para experimentos de razonamiento matemático en local sin infraestructura de servidor.
- Generación de datos sintéticos de razonamiento: el modelo puede producir trazas de razonamiento etiquetadas que sirvan como datos de entrenamiento o aumentación para modelos mayores.
- Investigación educativa sobre razonamiento en LLM: permite estudiar cómo un modelo de menos de 400 millones de parámetros aprende a estructurar el razonamiento matemático y dónde falla (precisión estricta del 16,53 %).
- Benchmark de referencia para la familia Mathy: los resultados publicados (estricto, flexible y etiquetas correctas con 3 semillas) permiten comparar variantes del mismo proyecto y de otras familias como Gemma-3-270m-it.

## Benchmarks y rendimiento

Resultados en el conjunto de test de GSM8K (`n=1319`, decodificación greedy, media de 3 semillas `{7, 42, 1234}`):

| Metrica | Valor |
|---|---|
| Exact match estricto (dentro de etiquetas `answer`) | 0,1653 ± 0,0000 |
| Exact match flexible (cualquier numero en la salida) | 0,1653 ± 0,0000 |
| Etiquetas correctas (`reasoning` y `answer` cerradas) | 97,4 ± 0,0 % |
| `eval_loss` | 0,4668 |

Referencia del modelo base `SmolLM2-360M-Instruct` con prompting: `k=0` estricto 0,0000 / flexible 0,0819 (0,0 % de etiquetas); `k=5` estricto 0,0882 ± 0,0134 / flexible 0,0917 ± 0,0157 (92,6 ± 0,4 % de etiquetas).

Comparativa dentro del proyecto Mathy (misma familia SmolLM2-360M-Instruct):

| Modelo | Tipo | k | Estricto | Flexible | Etiquetas correctas |
|---|---|---:|---:|---:|---:|
| `mathy-smollm2-sft` (este modelo) | Full-FT | 0 | 0,1653 ± 0,0000 | 0,1653 ± 0,0000 | 97,4 ± 0,0 % |
| `mathy-smollm2-sft-k1` | Full-FT | 1 | 0,1825 ± 0,0031 | 0,1825 ± 0,0031 | 99,2 ± 0,2 % |
| `mathy-smollm2-sft-k3` | Full-FT | 3 | 0,166 ± 0,002 | no disponible | 99,6 % |
| `mathy-smollm2-sft-lora-k0` | LoRA | 0 | 0,1835 ± 0,0000 | 0,1835 ± 0,0000 | 96,6 ± 0,0 % |
| `mathy-smollm2-sft-lora-k1` | LoRA | 1 | 0,1676 ± 0,0027 | 0,1676 ± 0,0027 | 99,0 ± 0,3 % |
| `mathy-smollm2-sft-lora-k3` | LoRA | 3 | 0,1706 ± 0,0023 | 0,1706 ± 0,0023 | 99,9 ± 0,1 % |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB en `fp16`/`bf16` (361,8 M de parámetros), alrededor de 0,7-0,8 GB en cuantización de 4 bits (estimación orientativa; el autor no publica cuantizaciones).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM en `fp16`; cabe holgadamente en RTX 3060, RTX 4090, A100 y H100, así como en Apple Silicon vía MPS (entorno usado en el entrenamiento).
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna de consumo y en portátiles con GPU integrada de gama media.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` (único método documentado por el autor); al ser un transformer estándar en safetensors es compatible con vLLM, llama.cpp, Ollama y TGI previa conversión a GGUF o formatos soportados.
- Latencia y throughput estimados: no disponible (no se publican mediciones de latencia ni throughput).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K estricto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mathy-smollm2-sft` (este modelo) | 361,8 M | no disponible (entrenamiento a 512) | 0,1653 | Apache 2.0 | Hugging Face |
| `SmolLM2-360M-Instruct` (base) | 361,8 M | no disponible | 0,0000 (k=0) / 0,0882 (k=5) | Apache 2.0 | Hugging Face |
| `mathy-smollm2-sft-lora-k0` | 361,8 M | no disponible | 0,1835 | Apache 2.0 | Hugging Face |
| `mathy-gemma-sft` (Gemma-3-270m-it) | ~270 M | no disponible | 0,0660 | no disponible | Hugging Face |

El ajuste completo mejora claramente al modelo base en precisión estricta (de 0,0000 a 0,1653 con `k=0`), aunque la variante LoRA `k=0` del mismo proyecto obtiene un resultado ligeramente superior (0,1835). Frente a la familia Gemma-3-270m-it del mismo proyecto, el modelo SmolLM2 rinde mejor en GSM8K estricto.

## Limitaciones y advertencias

- Precisión absoluta baja: 16,53 % de exact match estricto en GSM8K; no es apto para aplicaciones matemáticas en producción sin supervisión humana.
- Entrenado exclusivamente en inglés (`en`); el rendimiento en otros idiomas no está evaluado y previsiblemente será pobre.
- El ajuste se realizó únicamente sobre GSM8K, por lo que puede degradar capacidades generales del modelo base fuera del dominio matemático (olvido catastrófico).
- Riesgo de alucinación en el razonamiento: el 97,4 % de etiquetas correctas no garantiza que el razonamiento intermedio sea válido, solo que el formato es correcto.
- Ventana de contexto de entrenamiento de 512 tokens: problemas o razonamientos más largos pueden truncarse o degradar la calidad.
- Licencia Apache 2.0: permite uso comercial, pero el modelo hereda las limitaciones del modelo base SmolLM2-360M-Instruct.
- Solo 49 descargas y 0 likes en el momento de la consulta: proyecto de investigación con validación comunitaria limitada.
- No se han publicado cuantizaciones oficiales ni mediciones de latencia/throughput; el despliegue en producción requeriría validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset del proyecto Mathy (logs y evaluaciones): https://huggingface.co/datasets/YuvrajSingh9886/Mathy
- Logs y receta de este brazo: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/sft/smollm2-full-k0
- Estudio de HPO con Optuna: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/optuna/smollm2-sft-full-k0
- Charts y base de datos de Trackio: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/trackio/mathy-smollm2-sft
- Coleccion Mathy en Hugging Face: https://huggingface.co/collections/YuvrajSingh9886/mathy-6b1ffb436ee1c7bb16e4cfb1
- Codigo y WORKLOG en GitHub: https://github.com/YuvrajSingh-mist/Paper-Replications-and-Experiments/tree/smollm-gsm8k/Post-Training/math/posttrain
