# vanshnawander/LLaDA-8B-Instruct-SliceGPT-40-LoRA

## Resumen

LLaDA-8B-Instruct-SliceGPT-40-LoRA es un adaptador LoRA publicado por el usuario vanshnawander sobre un checkpoint ya podado de LLaDA-8B-Instruct. LLaDA es una familia de modelos de difusion para texto (no autorregresivos) de 8.000 millones de parametros; en esta variante se ha aplicado SliceGPT, una tecnica de poda estructurada que reduce el 40 % de los canales de las matrices de peso, y encima se ha entrenado un adaptador LoRA para recuperar calidad tras la poda.

El adaptador se entreno de forma secuencial sobre los splits de entrenamiento de WikiText-2, C4 y Alpaca, y el resultado final se fusiona en la arquitectura SliceGPT guardada. El repositorio incluye los adaptadores intermedios y finales en `adapters/`, un `finetune_manifest.json` con la configuracion y las revisiones de origen, y un script `load_checkpoint.py` para cargar el checkpoint.

Su relevancia es metodologica: documenta un flujo completo de compresion (poda estructurada + recuperacion con LoRA) sobre un modelo de difusion de texto, con evaluaciones reproducibles y pesos fijados por revision. No obstante, el proyecto tiene un uso muy limitado (9 descargas, 0 likes), no declara licencia ni idiomas, y no publica resultados de benchmarks frente al modelo base sin podar, por lo que no permite cuantificar la perdida de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para texto (LLaDA), con poda estructurada SliceGPT al 40 % y adaptador LoRA fusionado |
| Parametros totales | 8B nominales en el modelo base; el numero exacto tras la poda del 40 % no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo se evalua en BF16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (con `custom_code`); tamano del repo 11,1 GB |

## Arquitectura y entrenamiento

El modelo base LLaDA-8B-Instruct es un transformer de difusion para generacion de texto: en lugar de predecir el siguiente token de forma autorregresiva, genera secuencias mediante un proceso de denoising iterativo por bloques (la evaluacion del autor indica que HumanEval y tinyGSM8k generan 512 tokens con 512 pasos de denoising en un unico bloque de 512 tokens). Sobre esa arquitectura se aplico SliceGPT, que elimina el 40 % de los canales de las matrices de peso mediante rotaciones ortogonales, reduciendo el coste computacional y de memoria.

El adaptador LoRA se entreno en un unico flujo secuencial sobre los splits de entrenamiento de WikiText-2, C4 y Alpaca, y el adaptador final se fusiono en la arquitectura SliceGPT guardada. El repositorio conserva los adaptadores intermedios y finales en `adapters/` y registra ajustes y revisiones de origen en `finetune_manifest.json`. El autor indica que la verificacion de recarga y forward paso correctamente. No se especifican hiperparametros de LoRA, numero de tokens de entrenamiento ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto mediante difusion iterativa (denoising por bloques), no autorregresiva.
- Razonamiento y conocimiento general evaluado en tareas de opcion multiple (ARC, OpenBookQA, PIQA, BoolQ, WinoGrande).
- Generacion de codigo evaluada en HumanEval con 512 tokens y 512 pasos de denoising.
- Aritmetica y problemas matematicos evaluados en GSM8K y tinyGSM8k en modo 5-shot.
- Instrucciones: el checkpoint parte de LLaDA-8B-Instruct y se ajusta con Alpaca, por lo que conserva el formato de instrucciones del modelo base.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Evaluacion de metodos de compresion de modelos de difusion: el repositorio sirve como referencia reproducible para medir el impacto de SliceGPT al 40 % y de la recuperacion con LoRA sobre perplexidad (WikiText-2 y C4) y tareas zero-shot.
- Investigacion en generacion de texto no autorregresiva: permite experimentar con decodificacion por denoising en bloques de 512 tokens y comparar configuraciones de pasos y tamano de bloque.
- Despliegue en entornos con memoria limitada: al reducir un 40 % los canales de las matrices de peso, el checkpoint ocupa menos que el LLaDA-8B-Instruct completo, lo que facilita su ejecucion en GPUs de gama alta de consumo si se cuantiza.
- Generacion de codigo en pipelines de evaluacion: el modelo se ha probado en HumanEval con generacion de 512 tokens, por lo que puede usarse como baseline en harnesses de evaluacion de codigo.
- Clasificacion y respuesta a preguntas zero-shot: los resultados en ARC, BoolQ, PIQA y WinoGrande permiten usar el modelo en tareas de comprension y eleccion multiple sin ajuste adicional.
- Reproduccion de experimentos: el `finetune_manifest.json`, los adaptadores intermedios y los JSON de evaluacion permiten replicar el flujo completo de poda y ajuste.
- Fine-tuning adicional: al incluir adaptadores LoRA separados, es posible continuar el ajuste sobre el checkpoint podado sin tocar los pesos base.

## Benchmarks y rendimiento

Resultados publicados en la model card (BF16, seed 42, MC=128, batch size 32, zero-shot salvo GSM8K y tinyGSM8k en 5-shot; pesos fijados en la revision `9115987e835f`):

| Benchmark | Metrica | Valor |
|---|---|---|
| ppl:c4 | perplexity | 31,473723 |
| ppl:wikitext2 | perplexity | 15,471312 |
| arc_challenge | acc | 0,370307 |
| arc_challenge | acc_norm | 0,401877 |
| arc_easy | acc | 0,582492 |
| arc_easy | acc_norm | 0,530724 |
| boolq | acc | 0,621713 |
| openbookqa | acc | 0,250000 |
| openbookqa | acc_norm | 0,360000 |
| piqa | acc | 0,668118 |
| piqa | acc_norm | 0,657780 |
| winogrande | acc | 0,616417 |

No se publican resultados de GSM8K, tinyGSM8k, HumanEval ni MMLU en la informacion disponible; el autor indica que los benchmarks ausentes estan pendientes, no que sean cero. Tampoco se incluyen resultados del modelo base sin podar para comparar la perdida de calidad.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repo pesa 11,1 GB en safetensors (BF16); un modelo de 8B en BF16 requiere en torno a 16 GB de VRAM para los pesos, y la poda del 40 % reduce esa cifra de forma proporcional, aunque el autor no publica una estimacion concreta.
- GPU recomendadas: no disponible. Por tamano, cabria en GPUs de 24 GB (RTX 4090, A10G) en BF16 y en GPUs de 16 GB con cuantizacion, pero no hay datos confirmados.
- Cabe en GPU de consumo: probablemente si en RTX 4090 (24 GB) en BF16 y en GPUs de 16 GB cuantizado, sin confirmacion del autor.
- Opciones de despliegue: el autor indica cargar con `snapshot_download` y el script `load_checkpoint.py` incluido, o con el runner portable `structured-diffusion-eval`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el modelo requiere `custom_code` y no hay GGUF publicado.
- Latencia y throughput: no disponibles. La evaluacion usa 512 pasos de denoising para generar 512 tokens, lo que implica un coste de inferencia muy superior al de un modelo autorregresivo equivalente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLaDA-8B-Instruct-SliceGPT-40-LoRA | 8B nominales, podado 40 % | No disponible | Tabla de benchmarks arriba | No disponible | Hugging Face (9 descargas) |
| LLaDA-8B-Instruct (base) | 8B | No disponible | No disponible en esta ficha | No disponible | Hugging Face |
| LLaDA-8B-Instruct-SliceGPT-40 (sin LoRA) | 8B nominales, podado 40 % | No disponible | No disponible | No disponible | Hugging Face (modelo base declarado) |

No se dispone de datos de benchmarks del modelo base ni del checkpoint podado sin adaptador en la informacion proporcionada, por lo que no es posible comparar la recuperacion de calidad lograda por el LoRA.

## Limitaciones y advertencias

- No se declara licencia en el repositorio, lo que impide determinar si el uso comercial esta permitido; debe consultarse la licencia del modelo base LLaDA-8B-Instruct antes de cualquier uso en produccion.
- No se publican resultados frente al modelo sin podar: se desconoce cuanto rendimiento se pierde con la poda del 40 % y cuanto recupera el LoRA.
- Los benchmarks de generacion (GSM8K, tinyGSM8k, HumanEval) estan pendientes segun el autor; las puntuaciones actuales en ARC, OpenBookQA y WinoGrande son bajas (por ejemplo, OpenBookQA acc 0,25), lo que sugiere una degradacion considerable tras la poda.
- La generacion por difusion con 512 pasos de denoising para 512 tokens implica latencias altas y un coste computacional muy superior al de modelos autorregresivos de tamano similar.
- El modelo requiere `custom_code` para cargarse, lo que complica la integracion con frameworks de inferencia estandar.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion; al ser un modelo ajustado con Alpaca y podado, es previsible que herede sesgos del modelo base y de los datos de ajuste.
- Proyecto con muy poca traccion (9 descargas, 0 likes) y sin mantenimiento declarado; no es adecuado como dependencia de produccion sin validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/vanshnawander/LLaDA-8B-Instruct-SliceGPT-40-LoRA
- Modelo base declarado: https://huggingface.co/vanshnawander/LLaDA-8B-Instruct-SliceGPT-40
- Repositorio con scripts de carga: `load_checkpoint.py`, `finetune_manifest.json` y `adapters/` dentro del propio repositorio de Hugging Face
- Resultados de evaluacion: carpeta `eval/` del repositorio (JSON por benchmark)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
