# vanshnawander/Dream-v0-Instruct-7B-SinkAware-20

## Resumen

Dream-v0-Instruct-7B-SinkAware-20 es una versión podada de forma estructurada del modelo de difusión de texto Dream-v0-Instruct-7B, publicado por el usuario vanshnawander en el Hub de Hugging Face. El checkpoint aplica una poda estructurada con patrón 2:10 y un objetivo del 20 % sobre los pesos del modelo base, calibrando con WikiText-2 (128 secuencias de 2048 tokens, semilla 42). El resultado conserva el formato de pesos safetensors del original e incluye código personalizado (`trust_remote_code=True`), lo que indica que la arquitectura de difusión subyacente no está integrada de forma nativa en `transformers`.

La relevancia de esta ficha radica en que Dream es una familia de modelos de lenguaje basados en difusión (no autorregresivos), una alternativa emergente a los transformers decodificadores clásicos. Esta variante concreta explora la compresión mediante poda estructurada tipo N:M, un enfoque que busca reducir el coste de inferencia manteniendo la calidad en un modelo de 7,6 mil millones de parámetros. El modelo pesa 15,3 GB en el repositorio, cuenta con 40 descargas y 0 likes, y no dispone de licencia ni idiomas declarados en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para texto (Dream), transformer con decodificacion por difusion; requiere `trust_remote_code=True` |
| Parametros totales | 7.615.616.512 (7,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16 segun la evaluacion; safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 15,3 GB) |

## Arquitectura y entrenamiento

El modelo base Dream-v0-Instruct-7B emplea una arquitectura de difusion de texto, en la que la generacion se realiza mediante un proceso de denoising iterativo sobre tokens enmascarados en lugar de decodificacion autorregresiva token a token. La evaluacion del checkpoint podado se realizo en BF16 con semilla 42, MC=128 y batch size 32, en modo zero-shot salvo GSM8K/tinyGSM8k (5-shot integrado). Para HumanEval y tinyGSM8k se generan 512 tokens con 512 pasos de denoising (en LLaDA se usa un unico bloque de 512 tokens).

La innovacion principal de este checkpoint es la poda estructurada con patron 2:10 (dos pesos no nulos de cada diez) y un objetivo del 20 % de poda. La calibracion se hizo con WikiText-2 (128 x 2048 tokens, semilla 42), la misma configuracion que los checkpoints LLaDA y Dream Base de la misma coleccion. Los pesos y el tokenizer se guardaron y verificaron mediante un forward pass tras recargar. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto mediante difusion iterativa (denoising), no autorregresiva.
- Razonamiento y conocimiento general evaluado en benchmarks como ARC, BoolQ, OpenBookQA, PIQA y Winogrande.
- Matematicas: evaluado en tinyGSM8k con 5-shot (exact match estricto 0,4299; flexible 0,4404).
- Generacion de codigo: la evaluacion menciona HumanEval con 512 tokens y 512 pasos de denoising, aunque no se reporta el valor en la tabla.
- Capacidad de instrucciones heredada del modelo base Instruct.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion en modelos de difusion de texto: este checkpoint permite estudiar el efecto de la poda estructurada 2:10 sobre la calidad de generacion en modelos de difusion, comparando su perplexity en C4 (21,37) y WikiText-2 (15,52) frente al modelo base sin podar.
- Evaluacion de compresion de modelos: util para validar metodologias de pruning N:M en arquitecturas no autorregresivas, donde el comportamiento de la poda puede diferir respecto a transformers decodificadores.
- Prototipado de inferencia de bajo coste: al reducir el 20 % de los pesos con patron 2:10, puede servir como banco de pruebas para medir ahorro de VRAM y latencia en GPUs de gama media, aunque no se han publicado cifras de throughput.
- Generacion de texto en tareas de conocimiento general: su rendimiento en BoolQ (0,8734) y ARC-Easy (0,8350 acc_norm) lo hace adecuado para experimentos de clasificacion y respuesta a preguntas en ingles.
- Razonamiento matematico basico: con tinyGSM8k en 5-shot (0,44 flexible) puede emplearse en pipelines de evaluacion de razonamiento numerico de pocos pasos, siempre con expectativas moderadas.
- Linea base para comparativas de poda: junto con los checkpoints LLaDA y Dream Base de la misma coleccion, permite construir comparativas reproducibles con la misma configuracion de calibracion (WikiText-2, semilla 42).

## Benchmarks y rendimiento

Resultados reportados en la model card del checkpoint podado (BF16, semilla 42, MC=128, batch size 32):

| Benchmark | Metrica | Valor |
|---|---|---:|
| ppl:c4 | perplexity | 21,365431 |
| ppl:wikitext2 | perplexity | 15,516569 |
| arc_challenge | acc | 0,570819 |
| arc_challenge | acc_norm | 0,619454 |
| arc_easy | acc | 0,827862 |
| arc_easy | acc_norm | 0,835017 |
| boolq | acc | 0,873394 |
| openbookqa | acc | 0,310000 |
| openbookqa | acc_norm | 0,436000 |
| piqa | acc | 0,750816 |
| piqa | acc_norm | 0,764962 |
| tinyGSM8k | exact_match (strict) | 0,429850 |
| tinyGSM8k | exact_match (flexible) | 0,440387 |
| winogrande | acc | 0,678769 |

No se reportan resultados de HumanEval en la tabla, aunque la model card indica que se genero con 512 tokens y 512 pasos de denoising. No se dispone de los valores del modelo base sin podar para calcular la degradacion exacta.

## Requisitos de hardware

- VRAM estimada para inferencia: con 7,6 B de parametros en BF16, se necesitan aproximadamente 15,2 GB solo para pesos, mas overhead de activaciones y KV cache; en cuantizacion de 8 bits rondaria 8-9 GB y en 4 bits unos 5-6 GB (estimacion general, no publicada para este checkpoint).
- GPU recomendadas: A100 40/80 GB, H100 o L40S para BF16 sin problemas; RTX 4090 (24 GB) puede alojar los pesos en BF16 pero con margen ajustado para activaciones y contexto largo.
- Cabe en consumer GPU: si, en RTX 4090 en BF16 con contexto moderado, y en GPUs de 12-16 GB si se cuantiza a 8 o 4 bits (aunque no se han publicado cuantizaciones GGUF para este checkpoint).
- Opciones de despliegue: requiere `transformers.AutoModel.from_pretrained(repo_id, trust_remote_code=True)`; no se han publicado integraciones con vLLM, llama.cpp, Ollama o TGI para este checkpoint de difusion.
- Latencia y throughput: no disponibles; la generacion por difusion con 512 pasos de denoising implica un coste computacional distinto al de la decodificacion autorregresiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| vanshnawander/Dream-v0-Instruct-7B-SinkAware-20 | 7,6 B | no disponible | no disponible | Hugging Face (40 descargas) | Poda estructurada 2:10, 20 % |
| Dream-org/Dream-v0-Instruct-7B | 7 B (aprox.) | no disponible | no disponible | Hugging Face | Modelo base sin podar |
| LLaDA (checkpoint de la misma coleccion) | no disponible | no disponible | no disponible | Hugging Face | Misma configuracion de poda (WikiText-2, semilla 42) |
| Dream Base (checkpoint de la misma coleccion) | no disponible | no disponible | no disponible | Hugging Face | Misma configuracion de poda |

No se dispone de datos suficientes de los modelos comparables para una comparativa cuantitativa de rendimiento.

## Limitaciones y advertencias

- La poda estructurada del 20 % con patron 2:10 puede degradar la calidad respecto al modelo base; no se han publicado los valores del modelo sin podar para cuantificar la perdida.
- La licencia no esta declarada en el Hub, por lo que el uso comercial no esta autorizado de forma explicita y debe consultarse con el autor o el modelo base.
- Los idiomas soportados no estan declarados; los benchmarks disponibles son en ingles.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de fidelidad o tasas de alucinacion para este checkpoint.
- La generacion por difusion con cientos de pasos de denoising puede ser mas lenta que la decodificacion autorregresiva equivalente; no hay datos de latencia publicados.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio.
- El checkpoint tiene muy poca adopcion (40 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que no cuenta con validacion comunitaria extensa.
- No se dispone de cuantizaciones GGUF ni de soporte en frameworks de inferencia estandar para este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-SinkAware-20
- Modelo base: https://huggingface.co/Dream-org/Dream-v0-Instruct-7B
- Revision del modelo base citada: 05334cb9faaf763692dcf9d8737c642be2b2a6ae
- Archivos de evaluacion (JSON) referenciados en la model card: rutas `eval/2bc2639eb22d3b961d2bf3f1d1472903e8719da2/fcd7a3a2c0cc/` dentro del repositorio del modelo.
