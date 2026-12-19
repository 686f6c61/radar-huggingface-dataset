# vanshnawander/Dream-v0-Base-7B-SliceGPT-30-LoRA

## Resumen

Dream-v0-Base-7B-SliceGPT-30-LoRA es un checkpoint derivado del modelo de difusion para texto Dream-v0-Base-7B, publicado por el usuario vanshnawander. Combina dos tecnicas de compresion: poda estructural mediante SliceGPT al 30 % (eliminacion de un 30 % de los canales o dimensiones internas del transformer) y un adaptador LoRA entrenado sobre los splits de entrenamiento en el orden WikiText-2 y luego C4. El adaptador final queda fusionado en la arquitectura SliceGPT guardada, y los adaptadores intermedios y finales se conservan en el directorio `adapters/`.

El modelo resuelve un problema practico de ingenieria: reducir el coste de inferencia de un modelo de difusion de 7 000 millones de parametros manteniendo una calidad utilizable tras el recorte. Al tratarse de un modelo de difusion (no autorregresivo), la generacion se realiza por desruido iterativo, lo que permite controlar el numero de pasos de denoising y evaluar el compromiso entre latencia y calidad.

Es relevante ahora porque los modelos de difusion para lenguaje (LLaDA, Dream) estan ganando atencion como alternativa a los transformers autorregresivos, y este checkpoint demuestra que es viable aplicar tecnicas de poda y ajuste fino eficiente (LoRA) sobre ellos. El repositorio ocupa 11,9 GB y las evaluaciones publicadas estan fijadas a una revision concreta de pesos (`ab732f52c09e`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para texto (masked diffusion, estilo Dream), podado con SliceGPT al 30 % |
| Parametros totales | 7B nominales antes de poda; el numero exacto tras la poda del 30 % no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en BF16 segun la evaluacion publicada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (con `custom_code`, requiere cargador propio) |

## Arquitectura y entrenamiento

El modelo parte de Dream-v0-Base-7B, un transformer de difusion para texto que genera secuencias mediante desruido iterativo de tokens enmascarados, en lugar de la prediccion autorregresiva token a token. Sobre esa base se aplica SliceGPT, una tecnica de poda estructural que elimina el 30 % de las dimensiones internas del modelo (canales de atencion y MLP) mediante rotaciones ortogonales que preservan la funcion de la red. Posteriormente se entrena un adaptador LoRA para recuperar calidad tras el recorte.

El entrenamiento del adaptador se realizo secuencialmente sobre los splits de entrenamiento en el orden WikiText-2 y luego C4. El adaptador final se fusiona en la arquitectura SliceGPT guardada; los adaptadores intermedios y finales quedan en `adapters/`, y la configuracion y las revisiones de codigo fuente se registran en `finetune_manifest.json`. El autor indica que la verificacion de recarga y forward pass fue satisfactoria. No se dispone de datos sobre numero total de tokens de entrenamiento, composicion exacta del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto mediante difusion (desruido iterativo con numero configurable de pasos de denoising).
- Evaluacion zero-shot en tareas de comprension y sentido comun (ARC, BoolQ, OpenBookQA, PIQA, WinoGrande).
- Razonamiento aritmetico basico mediante generacion de cadena de razonamiento (evaluado en tinyGSM8k con 5-shot).
- Generacion de codigo (evaluado en HumanEval, aunque los resultados no estan publicados en la informacion disponible).
- Capacidad de ajuste fino eficiente mediante LoRA sobre la arquitectura podada.
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion en modelos de difusion para lenguaje: sirve como punto de partida para estudiar como afecta la poda estructural del 30 % a la calidad de generacion y al coste de denoising en modelos Dream.
- Evaluacion de tecnicas de compresion: permite comparar directamente, frente al modelo base sin podar, el impacto de SliceGPT mas LoRA sobre perplejidad (WikiText-2, C4) y tareas zero-shot.
- Despliegue con restricciones de memoria: al reducir dimensiones internas, el checkpoint podado facilita la inferencia en GPUs con menos VRAM que las necesarias para un modelo de 7B completo, aunque el ahorro exacto no esta cuantificado en la informacion disponible.
- Reproduccion de pipelines de evaluacion: el repositorio incluye `load_checkpoint.py` y un runner portable de evaluacion de difusion estructurada, util para reproducir los resultados publicados con semilla 42 y configuracion BF16.
- Generacion de texto en tareas de comprension y sentido comun: adecuado para prototipos academicos donde se prioriza explorar la generacion por difusion frente a la autorregresiva, con resultados moderados en ARC, PIQA y WinoGrande.
- Base para ajuste fino posterior: los adaptadores intermedios en `adapters/` permiten continuar el entrenamiento o experimentar con nuevos dominios sin partir del modelo completo.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados en BF16, semilla 42, MC=128, batch size 32, zero-shot salvo GSM8K/tinyGSM8k (5-shot integrado). HumanEval y tinyGSM8k generan 512 tokens con 512 pasos de denoising. Pesos fijados a la revision `ab732f52c09e`.

| Benchmark | Metrica | Valor |
|---|---|---:|
| ppl:c4 | perplexity | 27.309424 |
| ppl:wikitext2 | perplexity | 17.317845 |
| arc_challenge | acc | 0.342150 |
| arc_challenge | acc_norm | 0.384812 |
| arc_easy | acc | 0.635522 |
| arc_easy | acc_norm | 0.610690 |
| boolq | acc | 0.698777 |
| openbookqa | acc | 0.252000 |
| openbookqa | acc_norm | 0.354000 |
| piqa | acc | 0.665397 |
| piqa | acc_norm | 0.673558 |
| tinyGSM8k | exact_match, strict-match | 0.123618 |
| tinyGSM8k | exact_match, flexible-extract | 0.131951 |
| winogrande | acc | 0.589582 |

No se han publicado resultados de HumanEval ni de MMLU en la informacion disponible. Los benchmarks ausentes estan pendientes, no son puntuaciones cero.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El checkpoint completo en BF16 con 11,9 GB de repositorio sugiere del orden de 14-16 GB de VRAM para cargar los pesos y el estado de inferencia, pero el dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponible. Por tamano, un modelo de 7B en BF16 requiere GPUs de gama alta (A100, H100 o RTX 4090 de 24 GB); con cuantizacion a 8 o 4 bits podria caber en GPUs consumer de 16-24 GB, aunque no hay confirmacion.
- No hay datos sobre si cabe en GPU consumer concretas.
- Opciones de despliegue: el autor recomienda `snapshot_download` y el cargador incluido `load_checkpoint.py`, o el runner portable de evaluacion de difusion estructurada. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al requerir `custom_code` y ser un modelo de difusion, el soporte en esos motores es dudoso.
- Latencia y throughput: no disponibles. La generacion de 512 tokens con 512 pasos de denoising implica un coste computacional alto por token generado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Dream-v0-Base-7B-SliceGPT-30-LoRA (este) | 7B nominales, 30 % podado | no disponible | no disponible | HF, 17 descargas |
| Dream-v0-Base-7B (base sin podar) | 7B | no disponible | no disponible | HF (modelo base referenciado) |
| LLaDA (mencionado en la evaluacion) | no disponible | no disponible | no disponible | HF |
| Dream-v0-Base-7B-SliceGPT-30 (base podado sin LoRA) | 7B nominales, 30 % podado | no disponible | no disponible | HF (modelo base referenciado) |

La comparativa detallada de rendimiento frente a estos modelos no esta disponible en la informacion proporcionada; la model card menciona a LLaDA en la configuracion de evaluacion, pero no publica una tabla comparativa de puntuaciones.

## Limitaciones y advertencias

- La poda del 30 % con SliceGPT degrada la calidad respecto al modelo base; la perplejidad en C4 (27,3) y WikiText-2 (17,3) refleja ese coste, aunque no se dispone de la referencia del modelo sin podar para cuantificarlo.
- Los resultados en tareas de razonamiento son bajos: tinyGSM8k ronda el 12-13 % de exact match, y openbookqa acc esta en 0,252.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de difusion de texto sin ajuste de instrucciones documentado, la fidelidad factual no esta garantizada.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene verificar la licencia del modelo base Dream-v0-Base-7B antes de cualquier despliegue en produccion.
- Requiere `custom_code` y un cargador especifico (`load_checkpoint.py`); no es un checkpoint estandar cargable con `AutoModel` sin codigo adicional.
- No hay informacion sobre idiomas soportados, longitud de contexto ni cuantizaciones disponibles.
- El numero de descargas (17) y likes (0) indica que es un checkpoint experimental de bajo uso, sin validacion comunitaria extensa.
- La evaluacion esta fijada a una revision concreta de pesos (`ab732f52c09e`); actualizar la model card no cambia los pesos evaluados, pero si se modifican los pesos habria que reevaluar.

## Enlaces

- Hugging Face: https://huggingface.co/vanshnawander/Dream-v0-Base-7B-SliceGPT-30-LoRA
- Modelo base podado: https://huggingface.co/vanshnawander/Dream-v0-Base-7B-SliceGPT-30
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
