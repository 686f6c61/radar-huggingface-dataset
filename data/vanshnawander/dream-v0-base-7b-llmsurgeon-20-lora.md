# vanshnawander/Dream-v0-Base-7B-LLMSurgeon-20-LoRA

## Resumen

Dream-v0-Base-7B-LLMSurgeon-20-LoRA es un adaptador LoRA entrenado de forma secuencial sobre el checkpoint podado Dream-v0-Base-7B-LLMSurgeon-20, un modelo de difusión para generación de texto de la familia Dream. Lo publica el usuario vanshnawander en Hugging Face y su propósito es recuperar o ajustar el comportamiento del modelo base tras el proceso de poda estructural aplicado con LLM Surgeon.

El adaptador se entrenó en dos fases consecutivas, primero sobre WikiText-2 y después sobre C4, y finalmente se fusionó en el checkpoint podado. Además, los factores LoRA se enmascararon para que las filas y columnas eliminadas por la poda permanezcan exactamente a cero, manteniendo la coherencia estructural con el modelo comprimido. El repositorio incluye los adaptadores intermedios y finales en la carpeta `adapters/` y un `finetune_manifest.json` con los ajustes y revisiones de origen.

El modelo es relevante como ejemplo reproducible de ajuste de un modelo de difusión de texto después de podarlo, con evaluación publicada de perplejidad y de tareas de razonamiento y sentido común. El repositorio ocupa 15,4 GB e incluye pesos en safetensors con código personalizado (`trust_remote_code=True`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para generación de texto (familia Dream) con adaptador LoRA fusionado sobre checkpoint podado |
| Parametros totales | No disponible (el identificador indica 7B, dato no verificado en la model card) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors, con código personalizado (`custom_code`) |

## Arquitectura y entrenamiento

El modelo parte de Dream, una familia de modelos de difusión para texto que generan secuencias mediante un proceso de denoising iterativo en lugar de decodificación autorregresiva token a token. Sobre el checkpoint base `Dream-v0-Base-7B-LLMSurgeon-20`, que ya había sido podado con LLM Surgeon, se entrenó un adaptador LoRA de forma secuencial: primero sobre los splits de entrenamiento de WikiText-2 y después sobre C4. El adaptador final se fusionó en el checkpoint podado y los factores LoRA se enmascararon para que las filas y columnas prunadas quedaran exactamente a cero, igual que en la implementación de LoRA de LLM Surgeon.

La evaluación publicada se realizó en BF16 con semilla 42, MC=128, tamaño de lote 32 y configuración zero-shot, salvo GSM8K/tinyGSM8k, que usa 5-shot integrado. En HumanEval y tinyGSM8k se generan 512 tokens con 512 pasos de denoising (en LLaDA se emplea un único bloque de 512 tokens). Cada archivo de resultados registra su configuración exacta de generación. No se detallan en la model card el número total de tokens de entrenamiento, la composición completa del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto mediante difusión iterativa (denoising), no autorregresiva.
- Evaluado en tareas de razonamiento y sentido común: ARC-Challenge, ARC-Easy, BoolQ, OpenBookQA, PIQA y WinoGrande.
- Evaluado en razonamiento matemático con tinyGSM8k en modo 5-shot.
- Evaluación de perplejidad en C4 y WikiText-2.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multipaso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales como visión, audio o modo de pensamiento: no disponibles.

## Casos de uso

- Investigación en poda y recuperación de modelos de difusión de texto: el repositorio permite reproducir el efecto de un ajuste LoRA secuencial (WikiText-2 y luego C4) sobre un checkpoint podado con LLM Surgeon, manteniendo ceros estructurales en las filas y columnas eliminadas.
- Evaluación comparativa de checkpoints podados: los JSON de evaluación incluidos permiten contrastar perplejidad y exactitud en tareas estándar frente al checkpoint base sin podar.
- Experimentos académicos sobre modelos de difusión para lenguaje: el uso de 512 pasos de denoising en HumanEval y tinyGSM8k sirve como referencia de configuración de generación para este tipo de arquitecturas.
- Desarrollo de pipelines de evaluación reproducible: el archivo `finetune_manifest.json` y las revisiones fijadas de pesos facilitan auditorías y replicación de resultados.
- Estudio de fusión de adaptadores LoRA con máscaras estructurales: el repo conserva adaptadores intermedios y finales en `adapters/`, útil para investigar cómo se comporta la fusión cuando hay parámetros podados.
- Prototipado de generación de texto no autorregresiva: el modelo puede usarse con `transformers.AutoModel.from_pretrained(repo_id, trust_remote_code=True)` para experimentar con decodificación por difusión en lugar de decodificación autorregresiva.

## Benchmarks y rendimiento

Datos publicados en la model card (BF16, semilla 42, MC=128, lote 32, zero-shot salvo indicación):

| Benchmark | Metrica | Valor |
|---|---|---|
| ppl:c4 | perplexity | 22,084191 |
| ppl:wikitext2 | perplexity | 13,700619 |
| task:arc_challenge | acc | 0,492321 |
| task:arc_challenge | acc_norm | 0,535836 |
| task:arc_easy | acc | 0,765572 |
| task:arc_easy | acc_norm | 0,783670 |
| task:boolq | acc | 0,385015 |
| task:openbookqa | acc | 0,264000 |
| task:openbookqa | acc_norm | 0,366000 |
| task:piqa | acc | 0,699129 |
| task:piqa | acc_norm | 0,714908 |
| task:tinyGSM8k | exact_match, strict-match | 0,411707 |
| task:tinyGSM8k | exact_match, flexible-extract | 0,411707 |
| task:winogrande | acc | 0,649566 |

No se han publicado en la información disponible resultados comparativos frente a modelos similares. Los benchmarks ausentes se indican como pendientes, no como cero.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 15,4 GB en safetensors.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del repositorio (15,4 GB) sugiere que no encaja cómodamente en GPUs de consumo con menos de 16 GB en precisión completa.
- Opciones de despliegue: carga mediante `transformers.AutoModel.from_pretrained(..., trust_remote_code=True)`. No se documentan soportes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La generación usa 512 pasos de denoising en las tareas evaluadas, lo que implica un coste computacional elevado por token generado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dream-v0-Base-7B-LLMSurgeon-20-LoRA | No disponible (identificador 7B no verificado) | No disponible | Perplejidad C4 22,08; WikiText-2 13,70; ARC-Challenge acc_norm 0,536 | No disponible | Hugging Face |
| Dream-v0-Base-7B-LLMSurgeon-20 (checkpoint base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| LLaDA | No disponible | No disponible | No disponible (mencionado como referencia de configuración de bloque de 512 tokens) | No disponible | No disponible |

No se dispone de datos suficientes para comparar parámetros, contexto, rendimiento ni licencia con alternativas equivalentes.

## Limitaciones y advertencias

- La licencia no está especificada, por lo que no se puede confirmar el uso comercial permitido.
- El modelo es un adaptador LoRA fusionado sobre un checkpoint podado; puede presentar degradaciones derivadas de la poda estructural.
- Los resultados de BoolQ (0,385) y OpenBookQA (0,264 en acc) son bajos y sugieren un rendimiento limitado en tareas de razonamiento de sentido común.
- La generación basada en difusión requiere cientos de pasos de denoising (512 en las evaluaciones), lo que aumenta la latencia frente a modelos autorregresivos.
- El repositorio utiliza código personalizado y requiere `trust_remote_code=True`, lo que implica ejecutar código del autor.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento fuera de las tareas evaluadas.
- El recuento de parámetros no está verificado y no debe inferirse a partir del identificador del modelo.
- No hay resultados de benchmarks frente a modelos comparables en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanshnawander/Dream-v0-Base-7B-LLMSurgeon-20-LoRA
- Checkpoint base: https://huggingface.co/vanshnawander/Dream-v0-Base-7B-LLMSurgeon-20
- Resultados de evaluación incluidos en el repositorio (JSON bajo `eval/`), referenciados en la model card.
