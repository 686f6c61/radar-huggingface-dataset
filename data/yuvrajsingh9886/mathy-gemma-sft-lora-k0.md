# YuvrajSingh9886/mathy-gemma-sft-lora-k0

## Resumen

`mathy-gemma-sft-lora-k0` es un adaptador LoRA publicado por YuvrajSingh9886 sobre el modelo base `google/gemma-3-270m-it`, entrenado con ajuste supervisado (SFT) sobre el conjunto de datos `openai/gsm8k` para tareas de razonamiento matemático de primaria. Forma parte del proyecto Mathy, una colección de experimentos de post-entrenamiento de modelos instruct pequeños (Gemma-3-270m-it y SmolLM2-360M-Instruct) ejecutados en Apple Silicon (MPS) con el objetivo de inducir un formato estructurado de etiquetas `reasoning` y `answer` en las respuestas.

El adaptador tiene un tamaño de repositorio de 0,1 GB y se distribuye en formato safetensors con licencia Apache 2.0. Se trata de una variante LoRA con rango 16 y alpha 128, entrenada sin ejemplos few-shot (k=0) y con una tasa de aprendizaje de 2,607e-4 durante 4 épocas. Su relevancia es principalmente experimental: documenta una receta reproducible de SFT con LoRA sobre un modelo de 270 millones de parámetros y publica métricas de evaluación detalladas (strict match, flex match y porcentaje de etiquetas bien formadas) que permiten comparar distintas configuraciones del mismo proyecto.

Los resultados publicados son modestos: 4,62 % de exactitud estricta y 2,88 % flexible en GSM8K test (n=1319), con solo un 14,3 % de salidas con etiquetas correctamente cerradas. El modelo debe entenderse como un artefacto de investigación y no como un sistema listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Gemma-3-270m-it) con adaptador LoRA |
| Parametros totales | 270 millones (modelo base); adaptador LoRA con r=16, alpha=128, dropout=0,05 en todas las capas lineales |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (max_length de entrenamiento: 512) |
| Tipos de cuantizacion | No disponible (evaluado en bfloat16 sobre MPS) |
| Idiomas soportados | Ingles (`en` segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA compatible con PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 128 con dropout de 0,05 aplicado a todas las capas lineales del modelo base `google/gemma-3-270m-it`. El entrenamiento se realizó con TRL `SFTTrainer` en precisión bfloat16 sobre Apple Silicon (MPS), con un tamaño de lote efectivo de 2 (batch size 1, gradient accumulation 2), 4 épocas, `max_length` de 512, `packing` desactivado y una tasa de aprendizaje fija de 2,607e-4. No se usaron demostraciones few-shot en entrenamiento (k=0, semilla 7). El mejor checkpoint se seleccionó por `eval_loss`.

El conjunto de datos es `openai/gsm8k` (7.473 ejemplos de entrenamiento y 1.319 de test), reformateado para que el modelo genere una respuesta con etiquetas `reasoning` y `answer`. La model card advierte de que el 76,2 % de las salidas cerraron `</answer>` o `</reasoning>` sin etiqueta de apertura, lo que indica un fallo de adherencia al formato aprendido. No se menciona el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de texto en inglés orientada a la resolución de problemas matemáticos de primaria (aritmética de varios pasos, estilo GSM8K).
- Producción de razonamiento paso a paso dentro de etiquetas `reasoning` y respuesta final dentro de etiquetas `answer` (formato aprendido, aunque con baja adherencia: 14,3 % de etiquetas correctamente formadas).
- Instrucciones conversacionales básicas heredadas del modelo base `gemma-3-270m-it` (chat template con roles system/user).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de pensamiento explícito más allá del formato de etiquetas.
- Capacidades multilingües no disponibles: la model card declara únicamente inglés.

## Casos de uso

- Investigación de post-entrenamiento: sirve como punto de referencia (baseline LoRA con k=0) para comparar con variantes full-FT y con k=1 o k=3 dentro del proyecto Mathy, permitiendo medir el efecto del número de demostraciones few-shot y del método de ajuste.
- Reproducción de experimentos en Apple Silicon: la receta completa (TRL SFTTrainer, MPS, bfloat16) está documentada y es reproducible en un Mac con GPU integrada, útil para validar pipelines de entrenamiento en hardware de consumo.
- Estudio de adherencia a formatos estructurados: el fallo documentado del 76,2 % de etiquetas de cierre sin apertura lo convierte en un caso de estudio sobre cómo los modelos pequeños pierden el formato bajo SFT con LoRA.
- Evaluación de modelos pequeños en GSM8K: permite comparar el rendimiento de un adaptador LoRA de 0,1 GB frente a full fine-tuning del mismo modelo base con el mismo conjunto de datos.
- Docencia y divulgación: ejemplo didáctico de cómo se estructura un adaptador PEFT, cómo se carga con `PeftModel.from_pretrained` y cómo se evalúa con un harness de `lm-eval` personalizado.
- Prototipado de asistentes matemáticos de bajo coste: aunque los resultados son bajos (4,62 % strict), el modelo puede usarse como componente inicial en demos internas de razonamiento aritmético con formato estructurado, siempre que se valide la salida.

## Benchmarks y rendimiento

Evaluación en GSM8K test (n=1319, decodificación greedy, 3 semillas {7, 42, 1234}, bfloat16 en MPS):

| Metrica | Valor |
|---|---|
| strict (`exact_match,strict-match`) | 0,0462 ± 0,0000 |
| flex (`exact_match,flexible-extract`) | 0,0288 ± 0,0000 |
| Proper tags (ambas etiquetas presentes y cerradas) | 14,3 ± 0,0 % |
| `eval_loss` | 0,5205 |

Comparativa dentro del proyecto Mathy (Gemma-3-270m-it):

| Modelo | Tipo | k | strict | flex | Proper tags |
|---|---|---:|---:|---:|---:|
| mathy-gemma-sft-k0 | Full-FT | 0 | 0,0660 | 0,0667 | — |
| mathy-gemma-sft-k1 | Full-FT | 1 | 0,1064 | 0,1066 | — |
| mathy-gemma-sft-k3 | Full-FT | 3 | 0,0983 | 0,0983 | — |
| mathy-gemma-sft-lora-k0 (este modelo) | LoRA | 0 | 0,0462 | 0,0288 | 14,3 % |
| mathy-gemma-sft-lora-k1 | LoRA | 1 | 0,1112 | 0,0662 | — |
| mathy-gemma-sft-lora-k3 | LoRA | 3 | 0,1001 | 0,0200 | — |

Comparativa con la familia SmolLM2-360M-Instruct (mismo proyecto):

| Modelo | Tipo | k | strict | flex | Proper tags |
|---|---|---:|---:|---:|---:|
| mathy-smollm2-sft-k0 | Full-FT | 0 | 0,1653 | 0,1653 | 97,4 % |
| mathy-smollm2-sft-k1 | Full-FT | 1 | 0,1825 | 0,1825 | 99,2 % |
| mathy-smollm2-sft-k3 | Full-FT | 3 | 0,166 | — | 99,6 % |
| mathy-smollm2-sft-lora-k0 | LoRA | 0 | 0,1835 | 0,1835 | 96,6 % |
| mathy-smollm2-sft-lora-k1 | LoRA | 1 | 0,1676 | 0,1676 | 99,0 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 270 millones de parámetros; en bfloat16 ocupa aproximadamente 0,54 GB solo en pesos, y el adaptador LoRA añade una fracción mínima (repo de 0,1 GB). En la práctica cabe holgadamente en cualquier GPU con 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna es suficiente; el autor lo evaluó en Apple Silicon (MPS) en bfloat16. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual (por ejemplo, RTX 3060 o superior), así como en CPU con cuantización.
- Opciones de despliegue: carga mediante `transformers` + `peft` (`PeftModel.from_pretrained`) según el ejemplo de la model card. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un adaptador LoRA sobre un modelo de 270M, la conversión a GGUF requeriría fusionar el adaptador con el modelo base.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La evaluación usó `batch_size=32` y `max_gen_toks=1024` en MPS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K strict | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mathy-gemma-sft-lora-k0 (este) | 270M + LoRA r=16 | No disponible (entrenamiento 512) | 0,0462 | Apache 2.0 | Hugging Face |
| mathy-gemma-sft-lora-k1 | 270M + LoRA r=16 | No disponible | 0,1112 | Apache 2.0 | Hugging Face |
| mathy-gemma-sft-k1 (full-FT) | 270M | No disponible | 0,1064 | Apache 2.0 | Hugging Face |
| mathy-smollm2-sft-lora-k0 | 360M + LoRA | No disponible | 0,1835 | No disponible | Hugging Face |

Dentro de la misma familia Gemma-3-270m-it, la variante k=1 supera claramente a este adaptador k=0 (0,1112 frente a 0,0462 en strict). La familia SmolLM2-360M-Instruct obtiene resultados superiores en GSM8K (hasta 0,1835 strict) y una adherencia al formato muy superior (96-99 % de etiquetas correctas frente al 14,3 % de este modelo).

## Limitaciones y advertencias

- Rendimiento muy bajo en GSM8K: 4,62 % strict y 2,88 % flex, por debajo incluso de otras variantes del mismo proyecto con el mismo modelo base.
- Adherencia deficiente al formato: el 76,2 % de las salidas cerraron `</answer>` o `</reasoning>` sin etiqueta de apertura; solo el 14,3 % produjo ambas etiquetas correctamente.
- Idioma: únicamente inglés; no se declara soporte multilingüe.
- Contexto: no se documenta la longitud de contexto del modelo base en la información disponible; el entrenamiento usó `max_length=512`.
- Licencia: Apache 2.0, lo que permite uso comercial, pero el modelo base `google/gemma-3-270m-it` tiene sus propios términos que deben verificarse antes de un uso comercial.
- Riesgo de alucinación: alto en un modelo de 270M entrenado con SFT sobre un único dataset matemático; no se documentan evaluaciones de seguridad ni de sesgos.
- Precisión numérica: el autor advierte de que la evaluación en fp16 produce logits NaN en MPS; debe usarse bfloat16.
- Artefacto de investigación: sin descargas ni likes en el momento de la consulta, sin pipeline declarado y sin garantías de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/YuvrajSingh9886/mathy-gemma-sft-lora-k0
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset del proyecto Mathy (logs y evaluaciones): https://huggingface.co/datasets/YuvrajSingh9886/Mathy
- Logs y receta de este brazo: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/sft/gemma-lora-k0
- Gráficas y base de datos Trackio: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/trackio/mathy-gemma-sft-lora
- Colección Mathy: https://huggingface.co/collections/YuvrajSingh9886/mathy-6b1ffb436ee1c7bb16e4cfb1
- Código y WORKLOG en GitHub: https://github.com/YuvrajSingh-mist/Paper-Replications-and-Experiments/tree/smollm-gsm8k/Post-Training/math/posttrain
