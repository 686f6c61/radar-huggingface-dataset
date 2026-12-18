# vanshnawander/LLaDA-8B-Base-SliceGPT-40-LoRA

## Resumen

LLaDA-8B-Base-SliceGPT-40-LoRA es un adaptador LoRA desarrollado por el usuario vanshnawander sobre un checkpoint de LLaDA-8B-Base al que se ha aplicado una poda estructurada del 40 % mediante SliceGPT y posteriormente se ha afinado con LoRA. LLaDA es un modelo de difusion de lenguaje (no autorregresivo) de 8.000 millones de parametros; este repositorio publica el adaptador ya fusionado en la arquitectura podada, junto con los adaptadores intermedios y los manifiestos de entrenamiento.

El modelo resuelve un problema de eficiencia: reducir el coste computacional y de memoria de un modelo de difusion de 8B mediante poda estructurada de filas y columnas, recuperando calidad con un ajuste LoRA ligero sobre datos de WikiText-2 y C4. Es relevante para investigadores que exploran la compresion de modelos de difusion de lenguaje y para quien necesite ejecutar LLaDA en hardware mas modesto sin renunciar por completo al rendimiento del modelo original.

El repositorio ocupa 11,0 GB e incluye pesos en safetensors, codigo personalizado (`custom_code`), el script `load_checkpoint.py` y un manifiesto `finetune_manifest.json` con las revisiones del modelo base. La licencia y los idiomas soportados no estan declarados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaDA (difusion de lenguaje, transformer no autorregresivo) con poda estructurada SliceGPT al 40 % |
| Parametros totales | 8.000 millones nominales del modelo base; tras poda del 40 % no disponible con exactitud (el repo ocupa 11,0 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos guardados en BF16 segun la evaluacion) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (con `custom_code` y `load_checkpoint.py`) |

## Arquitectura y entrenamiento

El modelo base LLaDA-8B-Base es un modelo de difusion de lenguaje: genera texto mediante un proceso de denoising iterativo sobre bloques de tokens, en lugar de la decodificacion autorregresiva token a token. Sobre ese checkpoint se aplico una poda estructurada SliceGPT del 40 %, que elimina filas y columnas de las matrices de pesos manteniendo la forma del transformer, y a continuacion se entreno un adaptador LoRA para recuperar la calidad perdida.

El adaptador se entreno con splits de entrenamiento en el orden WikiText-2 → C4. El adaptador final esta fusionado en la arquitectura SliceGPT guardada; los adaptadores intermedios y finales se encuentran en `adapters/`, y los ajustes y revisiones de origen estan en `finetune_manifest.json`. La verificacion de recarga y forward pass paso correctamente. No se dispone de datos sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto mediante difusion (denoising iterativo por bloques), no autorregresiva.
- Razonamiento y respuesta a preguntas de opcion multiple (evaluado en ARC, OpenBookQA, PIQA, BoolQ, Winogrande).
- Generacion de codigo (evaluado en HumanEval con 512 tokens y 512 pasos de denoising).
- Razonamiento matematico (evaluado en GSM8K y tinyGSM8k en modo 5-shot).
- Modelado de lenguaje y perplejidad sobre C4 y WikiText-2.
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en compresion de modelos de difusion: el checkpoint permite reproducir y comparar el efecto de una poda SliceGPT del 40 % con recuperacion LoRA frente al LLaDA-8B-Base original, usando los manifiestos y revisiones fijadas.
- Evaluacion de perplejidad en pipelines de investigacion: sirve para medir el impacto de la poda en C4 (perplejidad 25,54) y WikiText-2 (perplejidad 12,39) con configuracion BF16 y seed 42 reproducible.
- Generacion de codigo en entornos de evaluacion: el modelo completa HumanEval con 512 tokens y 512 pasos de denoising, util para estudiar el comportamiento de la difusion en tareas de codigo.
- Razonamiento matematico few-shot: con GSM8K/tinyGSM8k en modo 5-shot integrado, puede usarse como banco de pruebas para comparar estrategias de denoising en tareas aritmeticas.
- Despliegue con menor huella de memoria: al estar podado un 40 %, es candidato para ejecutar LLaDA en GPUs con menos VRAM que el modelo completo, siempre que se use el codigo personalizado incluido.
- Base para nuevos adaptadores LoRA: los adaptadores intermedios y el manifiesto permiten continuar el ajuste sobre la arquitectura podada para dominios concretos.

## Benchmarks y rendimiento

Resultados publicados en la model card (BF16, seed 42, MC=128, batch size 32, zero-shot salvo GSM8K/tinyGSM8k en 5-shot; HumanEval y tinyGSM8k con 512 tokens y 512 pasos de denoising):

| Benchmark | Metrica | Valor |
|---|---|---|
| ppl:c4 | perplexity | 25,544177 |
| ppl:wikitext2 | perplexity | 12,389351 |
| arc_challenge | acc | 0,326792 |
| arc_challenge | acc_norm | 0,379693 |
| arc_easy | acc | 0,618266 |
| arc_easy | acc_norm | 0,574916 |
| boolq | acc | 0,638226 |
| openbookqa | acc | 0,248000 |
| openbookqa | acc_norm | 0,344000 |
| piqa | acc | 0,680631 |
| piqa | acc_norm | 0,676279 |
| winogrande | acc | 0,617995 |

Los benchmarks ausentes estan pendientes, no son cero. Los resultados de HumanEval y GSM8K no aparecen en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repo ocupa 11,0 GB en safetensors, por lo que en BF16 se requiere aproximadamente esa cantidad de memoria mas overhead de activaciones.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, encaja en GPUs de 24 GB o superiores (por ejemplo RTX 4090, A5000, A100 40/80 GB, H100).
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en BF16, aunque no esta confirmado por el autor.
- Opciones de despliegue: carga mediante `load_checkpoint.py` incluido o el runner portable `structured-diffusion-eval`; no se declara soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLaDA-8B-Base-SliceGPT-40-LoRA (este) | 8B nominales, podado 40 % | no disponible | ppl C4 25,54; ppl WikiText-2 12,39; ARC-easy acc 0,618 | no disponible | Hugging Face, 11 descargas |
| LLaDA-8B-Base (original) | 8B | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| LLaDA-8B-Base-SliceGPT-40 (base sin LoRA) | 8B nominales, podado 40 % | no disponible | no disponible | no disponible | Hugging Face (modelo base declarado) |

No se dispone de datos suficientes para comparar con alternativas de difusion de lenguaje de otros autores.

## Limitaciones y advertencias

- La licencia no esta declarada; no se puede asumir uso comercial sin verificarla en el repositorio.
- El modelo es un checkpoint de investigacion con 11 descargas y 0 likes; no hay evidencia de uso en produccion.
- Requiere `custom_code` y el script `load_checkpoint.py`; no es compatible directamente con runners estandar sin adaptacion.
- La poda del 40 % implica perdida de calidad respecto al LLaDA-8B-Base original; los benchmarks publicados son limitados y faltan HumanEval y GSM8K.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- Idiomas soportados no declarados; no se garantiza soporte multilingue.
- La evaluacion usa configuraciones especificas (BF16, seed 42, 512 pasos de denoising); resultados fuera de esas condiciones pueden variar.

## Enlaces

- Hugging Face: https://huggingface.co/vanshnawander/LLaDA-8B-Base-SliceGPT-40-LoRA
- Modelo base declarado: https://huggingface.co/vanshnawander/LLaDA-8B-Base-SliceGPT-40
- Resultados de evaluacion (JSON): https://huggingface.co/vanshnawander/LLaDA-8B-Base-SliceGPT-40-LoRA/tree/main/eval
