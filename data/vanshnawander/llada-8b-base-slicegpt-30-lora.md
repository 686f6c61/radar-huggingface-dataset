# vanshnawander/LLaDA-8B-Base-SliceGPT-30-LoRA

## Resumen

LLaDA-8B-Base-SliceGPT-30-LoRA es un checkpoint derivado de LLaDA-8B-Base (un modelo de difusion para lenguaje de 8.000 millones de parametros) al que se ha aplicado una poda estructurada del 30 % mediante SliceGPT y sobre el que se ha entrenado un adaptador LoRA. El autor del repositorio es el usuario de Hugging Face `vanshnawander`, que publica el resultado como un checkpoint experimental orientado a evaluar el impacto de la poda en modelos de difusion para texto.

El modelo no es una nueva arquitectura: es una variante comprimida y ajustada de LLaDA-8B-Base. El adaptador LoRA se entrena sobre los splits de entrenamiento en el orden WikiText-2 → C4 y se fusiona posteriormente en la arquitectura SliceGPT guardada. El repositorio incluye los adaptadores intermedios y finales en `adapters/`, asi como un `finetune_manifest.json` con la configuracion y las revisiones de origen.

Su relevancia es metodologica: sirve como referencia reproducible para estudiar si la poda estructurada del 30 % combinada con LoRA permite mantener capacidades razonables en un modelo de difusion de 8B, con benchmarks publicados de forma separada y verificables mediante los JSON incluidos en el repositorio. El tamano del repositorio es de 12,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para lenguaje (LLaDA), podado con SliceGPT al 30 % y con adaptador LoRA fusionado |
| Parametros totales | 8B nominales en el modelo base; el numero exacto tras la poda del 30 % no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en BF16 segun la evaluacion) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (con `custom_code` y script `load_checkpoint.py` incluido) |

## Arquitectura y entrenamiento

El modelo base, LLaDA-8B-Base, es un modelo de difusion para lenguaje que genera texto mediante un proceso de denoising iterativo sobre bloques de tokens, en lugar de la decodificacion autorregresiva clasica. Sobre esa base, este checkpoint aplica SliceGPT, una tecnica de poda estructurada que elimina un 30 % de las dimensiones internas (filas y columnas de matrices de proyeccion) reorientando los pesos mediante rotaciones ortogonales para minimizar la perdida de rendimiento.

Tras la poda se entrena un adaptador LoRA sobre los splits de entrenamiento en el orden WikiText-2 → C4, y el adaptador final se fusiona en la arquitectura SliceGPT guardada. El repositorio conserva los adaptadores intermedios y finales en `adapters/` y documenta la configuracion y las revisiones de origen en `finetune_manifest.json`. La evaluacion se realiza en BF16, con semilla 42, MC=128, batch size 32 y configuracion zero-shot salvo en GSM8K/tinyGSM8k (5-shot integrado). Para HumanEval y tinyGSM8k se generan 512 tokens con 512 pasos de denoising (un unico bloque de 512 tokens en LLaDA). La verificacion de recarga y forward pass paso correctamente.

## Capacidades

- Generacion de texto mediante difusion iterativa (denoising por bloques), no autorregresiva.
- Razonamiento y respuesta a preguntas de opcion multiple (evaluado en ARC, OpenBookQA, PIQA, BoolQ, WinoGrande).
- Modelado de lenguaje y perplexidad sobre corpus generales (C4, WikiText-2).
- Generacion de codigo evaluada en HumanEval (512 tokens, 512 pasos de denoising).
- Razonamiento matematico evaluado en GSM8K/tinyGSM8k en modo 5-shot.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion sobre poda estructurada en modelos de difusion: el checkpoint permite reproducir el efecto de SliceGPT al 30 % combinado con LoRA sobre LLaDA-8B-Base, comparando perplexidad en C4 y WikiText-2 frente al modelo sin podar.
- Evaluacion de tecnicas de compresion en produccion: sirve como punto de referencia para decidir si una reduccion del 30 % en dimensiones internas es aceptable en terminos de precision en tareas de razonamiento (ARC, PIQA, WinoGrande).
- Estudio de generacion de codigo con modelos de difusion: los resultados de HumanEval con 512 pasos de denoising permiten analizar el coste computacional frente a modelos autorregresivos equivalentes.
- Banco de pruebas para runners de difusion estructurada: el repositorio incluye `load_checkpoint.py` y un runner portable de evaluacion de difusion estructurada, util para integrar el modelo en pipelines de evaluacion reproducibles.
- Analisis de adaptadores LoRA intermedios: los adaptadores en `adapters/` permiten estudiar la evolucion del ajuste a lo largo del entrenamiento WikiText-2 → C4.
- Docencia y formacion en compresion de modelos: como ejemplo practico y verificable de flujo completo (poda SliceGPT, ajuste LoRA, fusion, evaluacion con JSON crudos y procedencia de pesos fijada por revision).

## Benchmarks y rendimiento

Resultados publicados en la model card (BF16, semilla 42, MC=128, batch size 32, zero-shot salvo GSM8K/tinyGSM8k en 5-shot):

| Benchmark | Metrica | Valor |
|---|---|---|
| ppl:c4 | perplexity | 22,076453 |
| ppl:wikitext2 | perplexity | 10,926310 |
| arc_challenge | acc | 0,388225 |
| arc_challenge | acc_norm | 0,452218 |
| arc_easy | acc | 0,706229 |
| arc_easy | acc_norm | 0,665825 |
| boolq | acc | 0,638532 |
| openbookqa | acc | 0,268000 |
| openbookqa | acc_norm | 0,366000 |
| piqa | acc | 0,716540 |
| piqa | acc_norm | 0,720348 |
| winogrande | acc | 0,650355 |

Los pesos evaluados estan fijados a la revision `983288f6b66f` y cada resultado enlaza a un JSON crudo con la configuracion completa. Los benchmarks ausentes estan pendientes, no son cero. No se han publicado en la informacion disponible resultados de HumanEval ni de GSM8K/tinyGSM8k pese a mencionarse su configuracion de generacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el checkpoint se evalua en BF16 y el repositorio ocupa 12,8 GB, por lo que se requiere al menos ~16 GB de VRAM en BF16 para cargar los pesos completos.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, GPUs con 24 GB o mas (RTX 4090, A100 40/80 GB, H100) son las candidatas naturales, aunque el autor no lo especifica.
- Cabe en GPU de consumo: no confirmado; con cuantizacion a 8 bits o 4 bits podria caber en GPUs de 16-24 GB, pero no se han publicado tipos de cuantizacion soportados.
- Opciones de despliegue: carga mediante `snapshot_download` y el script `load_checkpoint.py` incluido, o mediante el runner portable de evaluacion de difusion estructurada. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Como referencia de coste, la evaluacion usa 512 pasos de denoising para generar 512 tokens en HumanEval y tinyGSM8k, lo que implica un coste computacional elevado por secuencia generada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLaDA-8B-Base-SliceGPT-30-LoRA (este) | 8B nominales, podado 30 % | No disponible | Ver tabla de benchmarks | No disponible | Hugging Face, 11 descargas |
| LLaDA-8B-Base (modelo base) | 8B | No disponible | No disponible en esta ficha | No disponible | Hugging Face |
| LLaDA-8B-Base-SliceGPT-30 (sin LoRA) | 8B nominales, podado 30 % | No disponible | No disponible | No disponible | Hugging Face |
| Otros modelos de difusion para lenguaje de ~8B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento frente al modelo base sin podar ni frente a otros modelos de difusion para lenguaje en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental con 11 descargas y 0 likes; no hay evidencia de uso en produccion ni validacion por terceros.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Es imprescindible verificar la licencia del modelo base LLaDA-8B-Base antes de cualquier uso.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue.
- Longitud de contexto no disponible; la evaluacion usa bloques de 512 tokens, lo que sugiere un contexto corto en la practica, pero no esta confirmado.
- La poda del 30 % con SliceGPT puede degradar tareas de razonamiento y generacion de codigo; los resultados de ARC-Challenge (acc_norm 0,452) y OpenBookQA (acc 0,268) son moderados y deben interpretarse con cautela.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; los modelos de difusion para texto pueden generar contenido plausible pero incorrecto, especialmente en tareas de conocimiento factual.
- Requiere `custom_code` y un script de carga especifico (`load_checkpoint.py`); no es un checkpoint estandar cargable directamente con `AutoModelForCausalLM` sin codigo adicional.
- Los benchmarks ausentes (HumanEval, GSM8K/tinyGSM8k) estan pendientes, no son cero; no deben interpretarse como resultados negativos ni positivos.
- El coste de inferencia es elevado: 512 pasos de denoising para 512 tokens en las tareas de generacion evaluadas.
- Los pesos evaluados estan fijados a la revision `983288f6b66f`; actualizaciones posteriores de la model card no cambian los pesos evaluados, pero si el repositorio se modifica, los resultados pueden no ser reproducibles sin fijar esa revision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vanshnawander/LLaDA-8B-Base-SliceGPT-30-LoRA
- Modelo base (padre): https://huggingface.co/vanshnawander/LLaDA-8B-Base-SliceGPT-30
- JSON de evaluacion ppl:c4: https://huggingface.co/vanshnawander/LLaDA-8B-Base-SliceGPT-30-LoRA/blob/main/eval/983288f6b66fd150379f228a756bd6df149d7f01/fcd7a3a2c0cc/ppl_c4.json
- JSON de evaluacion ppl:wikitext2: https://huggingface.co/vanshnawander/LLaDA-8B-Base-SliceGPT-30-LoRA/blob/main/eval/983288f6b66fd150379f228a756bd6df149d7f01/fcd7a3a2c0cc/ppl_wikitext2.json
- JSON de evaluacion arc_challenge: https://huggingface.co/vanshnawander/LLaDA-8B-Base-SliceGPT-30-LoRA/blob/main/eval/983288f6b66fd150379f228a756bd6df149d7f01/fcd7a3a2c0cc/task_arc_challenge.json
- JSON de evaluacion arc_easy: https://huggingface.co/vanshnawander/LLaDA-8B-Base-SliceGPT-30-LoRA/blob/main/eval/983288f6b66fd150379f228a756bd6df149d7f01/fcd7a3a2c0cc/task_arc_easy.json
- JSON de evaluacion boolq: https://huggingface.co/vanshnawander/LLaDA-8B-Base-SliceGPT-30-LoRA/blob/main/eval/983288f6b66fd150379f228a756bd6df149d7f01/fcd7a3a2c0cc/task_boolq.json
- JSON de evaluacion openbookqa: https://huggingface.co/vanshnawander/LLaDA-8B-Base-SliceGPT-30-LoRA/blob/main/eval/983288f6b66fd150379f228a756bd6df149d7f01/fcd7a3a2c0cc/task_openbookqa.json
- JSON de evaluacion piqa: https://huggingface.co/vanshnawander/LLaDA-8B-Base-SliceGPT-30-LoRA/blob/main/eval/983288f6b66fd150379f228a756bd6df149d7f01/fcd7a3a2c0cc/task_piqa.json
- JSON de evaluacion winogrande: https://huggingface.co/vanshnawander/LLaDA-8B-Base-SliceGPT-30-LoRA/blob/main/eval/983288f6b66fd150379f228a756bd6df149d7f01/fcd7a3a2c0cc/task_winogrande.json
