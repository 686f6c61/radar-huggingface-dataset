# YuvrajSingh9886/mathy-smollm2-sft

## Resumen

`mathy-smollm2-sft` (identificador interno `mathy-smollm2-sft-k0`) es un ajuste fino completo (full fine-tuning) del modelo instructivo `HuggingFaceTB/SmolLM2-360M-Instruct`, desarrollado por el usuario YuvrajSingh9886 dentro del proyecto Mathy. El objetivo es especializar un modelo pequeño de 361,8 millones de parámetros en la resolución de problemas matemáticos de primaria del conjunto de datos GSM8K, forzando una salida estructurada con etiquetas `reasoning` y `answer` que separan el razonamiento paso a paso del resultado final.

El modelo se entrenó con el `SFTTrainer` de TRL en Apple Silicon (MPS, precisión bf16), sin demostraciones few-shot en el conjunto de entrenamiento (`k=0`), durante 4 épocas y con una longitud máxima de secuencia de 512 tokens. Su relevancia radica en que demuestra que un modelo de menos de 400 millones de parámetros puede aprender un formato de razonamiento explícito y mejorar de forma medible sobre el modelo base en GSM8K, lo que lo convierte en un caso de estudio útil para replicar pipelines de post-entrenamiento en hardware de consumo.

La ficha se ha elaborado a partir de la model card y los metadatos publicados en el Hub de Hugging Face; no se dispone de información adicional fuera de esas fuentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-360M-Instruct) |
| Parametros totales | 361.821.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (entrenamiento con `max_length=512`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 4,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de `SmolLM2-360M-Instruct`, un transformer decoder-only de 361,8 millones de parámetros. El ajuste es de parámetros completos (full fine-tuning), no LoRA, realizado con el `SFTTrainer` de TRL sobre el split de entrenamiento de `openai/gsm8k` (7.473 ejemplos). La configuración reportada incluye una tasa de aprendizaje de 1,575e-4 (mejor valor obtenido mediante un estudio de Optuna), tamaño de batch efectivo de 2 (`bs=1`, `ga=2`), 4 épocas con selección del mejor checkpoint por `eval_loss`, `max_length=512` y `packing=false`. El entrenamiento se ejecutó en MPS con precisión bf16.

El formato de salida objetivo son dos bloques etiquetados: uno de razonamiento (`reasoning`) con el desarrollo paso a paso y otro de respuesta (`answer`) con el número final. No se menciona en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación posteriores al SFT, ni detalles sobre la composición exacta del dataset de entrenamiento más allá de GSM8K. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés con formato estructurado de razonamiento y respuesta mediante etiquetas `reasoning` y `answer`.
- Resolución de problemas matemáticos aritméticos de nivel escolar (GSM8K), con razonamiento paso a paso.
- Cumplimiento del formato de salida: el 97,4 % de las generaciones en la evaluación incluyen ambas etiquetas correctamente cerradas.
- Capacidad de seguir instrucciones de sistema que especifican el formato de respuesta (según el ejemplo de uso de la model card).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de pensamiento adicional.
- Capacidades multilingües: solo inglés según los metadatos (`language: en`).

## Casos de uso

- Evaluación de pipelines de post-entrenamiento: el modelo sirve como referencia reproducible para comparar full fine-tuning frente a LoRA sobre un modelo pequeño, con recetas, logs y estudio de hiperparámetros publicados en el repositorio de datos Mathy.
- Investigación educativa sobre razonamiento matemático en modelos pequeños: permite estudiar hasta qué punto un modelo de 360 M parámetros aprende a separar razonamiento y respuesta con solo 7.473 ejemplos de GSM8K.
- Generación de soluciones matemáticas paso a paso en inglés: adecuado para prototipos de tutores aritméticos donde se requiere mostrar el desarrollo antes del resultado, aunque con precisión limitada (16,53 % en GSM8K).
- Experimentos de destilación o generación de datos sintéticos: las salidas etiquetadas `reasoning`/`answer` pueden usarse como material de entrenamiento para modelos mayores o para estudiar la calidad del razonamiento generado por modelos pequeños.
- Benchmarking en hardware de consumo: al caber en GPU de gama baja y en Apple Silicon, permite medir latencia y throughput de inferencia en MPS o CUDA con modelos de menos de 400 M de parámetros.
- Pruebas de formato y parsing en producción: útil para validar extractores de etiquetas `reasoning`/`answer` y métricas strict/flex antes de desplegar modelos mayores con el mismo esquema de salida.
- Docencia y divulgación: ejemplo práctico de fine-tuning completo con TRL, Optuna y evaluación con lm-eval sobre un dataset estándar.

## Benchmarks y rendimiento

Resultados en GSM8K test (`n=1319`, decodificación greedy, 3 semillas `{7, 42, 1234}`, float16 en MPS, `max_gen_toks=1024`, `batch_size=32`):

| Metrica | Valor |
|---|---|
| strict (`exact_match,strict-match`, número dentro de `answer`) | 0.1653 ± 0.0000 |
| flex (`exact_match,flexible-extract`, cualquier número) | 0.1653 ± 0.0000 |
| Etiquetas correctas (ambas presentes y cerradas) | 97.4 ± 0.0 % |
| `eval_loss` | 0.4668 |

Comparativa dentro de la familia Mathy (SmolLM2-360M-Instruct):

| Modelo | Tipo | k | strict | flex | Etiquetas correctas |
|---|---|---:|---:|---:|---:|
| `mathy-smollm2-sft-k0` (este modelo) | Full-FT | 0 | 0.1653 ± 0.0000 | 0.1653 ± 0.0000 | 97.4 ± 0.0 % |
| `mathy-smollm2-sft-k1` | Full-FT | 1 | 0.1825 ± 0.0031 | 0.1825 ± 0.0031 | 99.2 ± 0.2 % |
| `mathy-smollm2-sft-k3` | Full-FT | 3 | 0.166 ± 0.002 | no disponible | 99.6 % |
| `mathy-smollm2-sft-lora-k0` | LoRA | 0 | 0.1835 ± 0.0000 | 0.1835 ± 0.0000 | 96.6 ± 0.0 % |
| `mathy-smollm2-sft-lora-k1` | LoRA | 1 | 0.1676 ± 0.0027 | 0.1676 ± 0.0027 | 99.0 ± 0.3 % |
| `mathy-smollm2-sft-lora-k3` | LoRA | 3 | 0.1706 ± 0.0023 | 0.1706 ± 0.0023 | 99.9 ± 0.1 % |

Referencia del modelo base `SmolLM2-360M-Instruct` con prompting: k=0 strict 0.0000 / flex 0.0819 (0,0 % de etiquetas); k=5 strict 0.0882 ± 0.0134 / flex 0.0917 ± 0.0157 (92,6 ± 0,4 % de etiquetas).

Comparativa con la familia Gemma-3-270m-it del mismo proyecto (datos parciales en la model card):

| Modelo | Tipo | k | strict | flex | Etiquetas correctas |
|---|---|---:|---:|---:|---:|
| `mathy-gemma-sft-k0` | Full-FT | 0 | 0.0660 ± 0.0000 | 0.0667 ± 0.0000 | no disponible |
| `mathy-gemma-sft-k1` | Full-FT | 1 | 0.1064 ± 0.0063 | 0.1066 ± 0.0064 | no disponible |
| `mathy-gemma-sft-k3` | Full-FT | 3 | 0.0983 ± 0.0022 | 0.0983 ± 0.0022 | no disponible |
| `mathy-gemma-sft-lora-k0` | LoRA | 0 | 0.0462 ± 0.0000 | 0.0288 ± 0.0000 | 14.3 ± 0.0 % |
| `mathy-gemma-sft-lora-k1` | LoRA | 1 | 0.1112 ± 0.0022 | 0.0662 ± 0.0016 | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 361,8 M de parámetros, en fp16/bf16 los pesos ocupan aproximadamente 0,72 GB; en fp32, unos 1,45 GB. Con cuantización de 8 bits o 4 bits (si se generan pesos GGUF o GPTQ, no publicados) el consumo sería inferior a 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre en fp16; funciona en RTX 3060, RTX 4090, A100, H100 y también en Apple Silicon vía MPS (el autor entrenó y evaluó en MPS).
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna de gama media o superior, y también en CPU para inferencia con llama.cpp u Ollama si se convierte a GGUF.
- Opciones de despliegue: `transformers` (según el ejemplo de la model card con `device_map="auto"`), y previsiblemente vLLM, TGI, llama.cpp u Ollama si se generan los formatos correspondientes, aunque la model card solo documenta el uso con `transformers`.
- Latencia y throughput estimados: no disponibles. La evaluación se realizó con `batch_size=32`, `max_gen_toks=1024` y float16 en MPS, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mathy-smollm2-sft-k0` (este modelo) | 361,8 M | no disponible (entrenado a 512) | 0.1653 | apache-2.0 | Hugging Face |
| `SmolLM2-360M-Instruct` (base) | 361,8 M | no disponible | 0.0000 (k=0) / 0.0882 (k=5, prompting) | apache-2.0 | Hugging Face |
| `mathy-smollm2-sft-lora-k0` | 361,8 M | no disponible | 0.1835 | apache-2.0 | Hugging Face |
| `mathy-gemma-sft-k0` (Gemma-3-270m-it) | ~270 M | no disponible | 0.0660 | no disponible en esta ficha | Hugging Face |

El modelo supera claramente al base en formato y en precisión strict, y queda ligeramente por debajo de la variante LoRA `k0` (0.1835 frente a 0.1653) y de la variante full-FT `k1` (0.1825). Frente a la familia Gemma-3-270m-it del mismo proyecto, el rendimiento en GSM8K es superior en todas las variantes comparadas.

## Limitaciones y advertencias

- Precisión baja en GSM8K: 16,53 % strict/flex, insuficiente para uso en producción como resolutor matemático fiable.
- Riesgo alto de alucinación en razonamientos y resultados numéricos, propio de un modelo de 360 M de parámetros entrenado con 7.473 ejemplos.
- Solo inglés: no hay soporte multilingüe documentado.
- Contexto de entrenamiento limitado a 512 tokens; no se documenta la longitud de contexto nativa del modelo base ni su comportamiento más allá de ese límite.
- El formato de salida depende de que el prompt de sistema indique explícitamente las etiquetas `reasoning` y `answer`; fuera de ese esquema el comportamiento no está garantizado.
- No se documentan capacidades de tool calling, agentes ni visión.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base SmolLM2 tiene su propia licencia Apache 2.0 que debe respetarse igualmente.
- El repositorio ocupa 4,3 GB para un modelo de 361,8 M de parámetros, lo que sugiere la presencia de artefactos adicionales (checkpoints u otros ficheros) no detallados en la model card.
- El identificador del modelo en el Hub (`mathy-smollm2-sft`) difiere del usado en la model card (`mathy-smollm2-sft-k0`); conviene verificar cuál es el nombre correcto al cargarlo.
- El autor advierte en la model card que este brazo se entrenó con `packing=false` y `eff_bs=2`, a diferencia de otros brazos del proyecto, lo que limita la comparabilidad directa de hiperparámetros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset del proyecto Mathy: https://huggingface.co/datasets/YuvrajSingh9886/Mathy
- Logs y receta de este brazo: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/sft/smollm2-full-k0
- Estudio de hiperparámetros con Optuna: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/optuna/smollm2-sft-full-k0
- Gráficas y base de datos de Trackio: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/trackio/mathy-smollm2-sft
- Colección Mathy en Hugging Face: https://huggingface.co/collections/YuvrajSingh9886/mathy-6b1ffb436ee1c7bb16e4cfb1
- Código y WORKLOG en GitHub: https://github.com/YuvrajSingh-mist/Paper-Replications-and-Experiments/tree/smollm-gsm8k/Post-Training/math/posttrain
