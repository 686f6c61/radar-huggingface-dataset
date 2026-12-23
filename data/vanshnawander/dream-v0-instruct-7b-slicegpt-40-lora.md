# vanshnawander/Dream-v0-Instruct-7B-SliceGPT-40-LoRA

## Resumen

Dream-v0-Instruct-7B-SliceGPT-40-LoRA es un adaptador LoRA publicado por el usuario vanshnawander sobre el checkpoint podado `vanshnawander/Dream-v0-Instruct-7B-SliceGPT-40`, una version de Dream-v0-Instruct-7B (modelo de difusion para generacion de texto de 7B parametros) reducida mediante SliceGPT al 40 % de sus canales. El adaptador se ha entrenado de forma secuencial sobre los splits de entrenamiento WikiText-2, C4 y Alpaca, y el adaptador final aparece fusionado en la arquitectura SliceGPT guardada, mientras que los adaptadores intermedios y finales se conservan en el directorio `adapters/`.

Se trata de un artefacto de investigacion orientado a evaluar la degradacion de un modelo de difusion tras poda estructurada y recuperacion mediante LoRA. El repositorio ocupa 10,3 GB, requiere codigo personalizado (`custom_code`) y no declara licencia, idiomas ni pipeline. Su relevancia es metodologica: documenta con manifiestos y resultados JSON reproducibles como se comporta un modelo de difusion de 7B podado al 40 % en perplejidad y en tareas de razonamiento zero-shot y few-shot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para texto (Dream), podado con SliceGPT al 40 % y adaptado con LoRA |
| Parametros totales | 7B nominales en el modelo base; no disponible el recuento exacto tras la poda |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en BF16 segun la evaluacion) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors, con `custom_code` y scripts `load_checkpoint.py` incluidos |

## Arquitectura y entrenamiento

El modelo base es Dream-v0-Instruct-7B, un transformer de difusion para generacion de texto que produce tokens mediante un proceso de denoising iterativo en lugar de decodificacion autoregresiva. Sobre ese checkpoint se aplico SliceGPT, una tecnica de poda estructurada que elimina canales de las matrices de pesos mediante rotaciones ortogonales, reduciendo el modelo al 40 % de su anchura original. El checkpoint resultante se adapto con un unico adaptador LoRA entrenado de forma secuencial sobre WikiText-2, C4 y Alpaca, en ese orden.

El adaptador final se fusiono en los pesos guardados de la arquitectura SliceGPT, y los adaptadores intermedios y finales se conservan en `adapters/`. Los ajustes y las revisiones de codigo fuente quedan registrados en `finetune_manifest.json`. La evaluacion se realizo en BF16 con semilla 42, MC=128 y tamano de lote 32; HumanEval y tinyGSM8k generan 512 tokens con 512 pasos de denoising (en LLaDA se usa un unico bloque de 512 tokens). No se especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset mas alla de los tres splits citados.

## Capacidades

- Generacion de texto mediante difusion no autoregresiva con decodificacion por denoising iterativo.
- Razonamiento zero-shot en tareas de sentido comun y comprension lectora (ARC, BoolQ, OpenBookQA, PIQA, WinoGrande).
- Razonamiento matematico few-shot (tinyGSM8k con 5-shot integrado).
- Generacion de codigo evaluada con HumanEval (512 tokens, 512 pasos de denoising).
- Instrucciones en formato instruct, heredadas del modelo base Dream-v0-Instruct-7B.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion sobre poda estructurada en modelos de difusion: el checkpoint permite reproducir el pipeline SliceGPT al 40 % sobre Dream-v0-Instruct-7B y comparar la perplejidad en C4 (38,98) y WikiText-2 (22,68) frente al modelo sin podar.
- Estudio de recuperacion con LoRA tras poda: los adaptadores intermedios y finales en `adapters/` permiten analizar el efecto de cada etapa de entrenamiento secuencial (WikiText-2, C4, Alpaca) sobre las metricas finales.
- Evaluacion reproducible de modelos de difusion: el runner portable `structured-diffusion-eval` y los JSON por benchmark permiten replicar las condiciones (BF16, semilla 42, MC=128) y auditar la procedencia de los pesos.
- Experimentos de eficiencia en inferencia: al reducir la anchura al 40 %, el checkpoint sirve para medir el ahorro de memoria y latencia en GPUs de gama media, aunque no se publican cifras concretas de throughput.
- Analisis de degradacion en tareas de razonamiento: los resultados de ARC-Challenge (0,363 de accuracy), OpenBookQA (0,260) y tinyGSM8k (0,107 de exact match estricto) permiten cuantificar la perdida de calidad frente al modelo original.
- Banco de pruebas para comparar estrategias de recuperacion: al conservar los adaptadores intermedios, se puede contrastar el ajuste secuencial con alternativas como ajuste conjunto o destilacion tras la poda.

## Benchmarks y rendimiento

Resultados publicados en la model card (BF16, semilla 42, MC=128, batch 32; zero-shot salvo tinyGSM8k con 5-shot; HumanEval y tinyGSM8k con 512 tokens y 512 pasos de denoising):

| Benchmark | Metrica | Valor |
|---|---|---:|
| ppl:c4 | perplexity | 38,976618 |
| ppl:wikitext2 | perplexity | 22,678336 |
| arc_challenge | acc | 0,362628 |
| arc_challenge | acc_norm | 0,418089 |
| arc_easy | acc | 0,624158 |
| arc_easy | acc_norm | 0,620370 |
| boolq | acc | 0,718349 |
| openbookqa | acc | 0,260000 |
| openbookqa | acc_norm | 0,358000 |
| piqa | acc | 0,651795 |
| piqa | acc_norm | 0,649075 |
| tinyGSM8k | exact_match, strict-match | 0,107042 |
| tinyGSM8k | exact_match, flexible-extract | 0,097373 |
| winogrande | acc | 0,581689 |

No se han publicado resultados de HumanEval ni de MMLU en la informacion disponible. La model card indica que un benchmark ausente esta pendiente, no que sea cero.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint ocupa 10,3 GB en el repositorio y la evaluacion se ejecuta en BF16, lo que sugiere un requisito de al menos 14-16 GB de VRAM para pesos mas activaciones en BF16.
- GPU recomendadas: no disponibles; por tamano, encaja en A100, H100, L40S y GPUs consumer de 16 GB o mas (RTX 4080, RTX 4090, RTX 5090) en BF16.
- Cabe en GPU consumer de gama alta (RTX 4090 de 24 GB) en BF16; en GPUs de 8-12 GB requeriria cuantizacion, no documentada para este checkpoint.
- Opciones de despliegue: carga mediante `snapshot_download` y el script `load_checkpoint.py` incluido, o el runner portable `structured-diffusion-eval`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el uso de `custom_code` complica la integracion en servidores estandar.
- Latencia y throughput estimados: no disponibles. La generacion por difusion con 512 pasos de denoising para 512 tokens implica un coste computacional elevado frente a decodificacion autoregresiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dream-v0-Instruct-7B-SliceGPT-40-LoRA (este) | 7B nominales, podado al 40 % | no disponible | ppl C4 38,98; ARC-C 0,363; tinyGSM8k 0,107 | no disponible | Hugging Face, 28 descargas |
| vanshnawander/Dream-v0-Instruct-7B-SliceGPT-40 (base) | 7B nominales, podado al 40 % | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| Dream-v0-Instruct-7B (modelo original) | 7B | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| LLaDA (referencia citada en la evaluacion) | no disponible | no disponible | no disponible en esta ficha | no disponible | no disponible |

La comparativa se limita a los modelos citados en la informacion proporcionada; no se dispone de cifras de los modelos alternativos para contrastar directamente.

## Limitaciones y advertencias

- Checkpoint experimental de investigacion: la poda al 40 % con SliceGPT degrada de forma apreciable el rendimiento (tinyGSM8k con 0,107 de exact match estricto y OpenBookQA con 0,260 de accuracy son valores bajos).
- La licencia no esta declarada, por lo que no se puede asumir uso comercial sin consultar al autor y al modelo base.
- Requiere `custom_code` y scripts propios de carga; no es un checkpoint directamente compatible con servidores de inferencia estandar.
- La generacion por difusion con 512 pasos de denoising es costosa en latencia frente a modelos autoregresivos equivalentes.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto; la evaluacion es principalmente en ingles.
- Riesgo de alucinacion no cuantificado; el modelo base es instructivo y la poda puede aumentar la incoherencia en generaciones largas.
- Los benchmarks ausentes (HumanEval, MMLU) estan pendientes segun la model card y no deben interpretarse como cero.
- El repositorio tiene un uso muy bajo (28 descargas, 0 likes) y no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-SliceGPT-40-LoRA
- Modelo base: https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-SliceGPT-40
- Resultados JSON de evaluacion: https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-SliceGPT-40-LoRA/tree/main/eval/79f656075c796175a8dfb518dbeafa3b4fc15f73/fcd7a3a2c0cc
- Adaptadores intermedios y finales: https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-SliceGPT-40-LoRA/tree/main/adapters
- Script de carga: https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-SliceGPT-40-LoRA/blob/main/load_checkpoint.py
- Manifiesto de ajuste: https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-SliceGPT-40-LoRA/blob/main/finetune_manifest.json
