# vanshnawander/Dream-v0-Instruct-7B-SparseGPT-30

## Resumen

Dream-v0-Instruct-7B-SparseGPT-30 es un checkpoint podado del modelo de difusión para texto Dream-org/Dream-v0-Instruct-7B, publicado por el usuario vanshnawander. Se ha aplicado una poda estructurada del 30 % con patrón 3:10 mediante SparseGPT, calibrada sobre WikiText-2 (128 secuencias de 2048 tokens, semilla 42). El resultado conserva 7.615.616.512 parámetros en formato safetensors y un tamaño de repositorio de 15,3 GB.

El modelo base Dream-v0-Instruct-7B emplea una arquitectura de difusión discreta para generación de texto (no autoregresiva), con capacidad de denoising paralelo y modo instruct. Este checkpoint concreto es relevante para quienes investigan compresión de modelos de difusión de lenguaje y buscan reducir el coste de inferencia manteniendo un rendimiento medible en benchmarks estándar.

La ficha se basa únicamente en los metadatos del Hub y la model card del autor; no se dispone de información adicional sobre licencia, idiomas o detalles de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion discreta para texto (familia Dream), transformer con custom_code |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Poda | Estructurada, 30 %, patron 3:10 (SparseGPT) |
| Calibracion de poda | WikiText-2, 128 x 2048 tokens, semilla 42 |
| Modelo base | Dream-org/Dream-v0-Instruct-7B (revision 05334cb9faaf763692dcf9d8737c642be2b2a6ae) |

## Arquitectura y entrenamiento

El checkpoint deriva del modelo Dream-v0-Instruct-7B, que utiliza una arquitectura de difusión discreta para generacion de texto: en lugar de predecir tokens de forma autoregresiva, el modelo aprende a revertir un proceso de ruido sobre secuencias de tokens. Esta familia se caracteriza por permitir generacion paralela y modo instruct, aunque la model card no detalla la configuracion interna (capas, dimensiones, atencion) ni el corpus o numero de tokens de entrenamiento del modelo base.

La innovacion de este checkpoint es la poda estructurada con SparseGPT aplicada a un modelo de difusion de lenguaje. La poda elimina el 30 % de los pesos con un patron 3:10 (tres pesos no nulos de cada diez), lo que reduce el coste computacional y de memoria. El autor indica que los pesos y el tokenizer fueron guardados y verificados con una pasada forward tras recargar, y que la configuracion de poda es identica a la usada en otros checkpoints de la coleccion (LLaDA y Dream Base). No se documenta si hubo fine-tuning posterior a la poda ni si se aplicaron tecnicas como RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto mediante difusion discreta con denoising paralelo.
- Capacidades instruct (heredadas del modelo base Dream-v0-Instruct-7B).
- Razonamiento y comprension de lenguaje evaluados en benchmarks tipo ARC, BoolQ, PIQA, OpenBookQA y Winogrande.
- Generacion de codigo evaluada en HumanEval (pass@1 = 0,274).
- Razonamiento matematico evaluado en tinyGSM8k (5-shot, exact match = 0,425).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Investigacion en compresion de modelos: el checkpoint permite comparar el rendimiento de un modelo de difusion de texto con poda 3:10 frente al modelo base sin podar, usando los JSON de evaluacion publicados (perplejidad en C4 y WikiText-2, tareas zero-shot).
- Evaluacion comparativa de metodos de poda: al compartir configuracion de poda con los checkpoints LLaDA y Dream Base de la misma coleccion, sirve como punto de referencia para estudios de SparseGPT en modelos de difusion.
- Despliegue con recursos limitados: la reduccion del 30 % de pesos con patron 3:10 disminuye la huella de memoria frente al modelo base, util en entornos con VRAM restringida para prototipado de generacion de texto no autoregresiva.
- Generacion de codigo experimental: el modelo obtiene 0,274 de pass@1 en HumanEval, adecuado para prototipos de asistencia de codigo en investigacion, no para produccion sin validacion adicional.
- Responder preguntas de conocimiento general: los resultados en BoolQ (0,869) y ARC-easy (0,837 acc_norm) permiten usar el modelo en tareas de QA zero-shot dentro de pipelines de evaluacion.
- Razonamiento aritmetico de pocos pasos: con 0,425 de exact match en tinyGSM8k (5-shot), puede emplearse en demos de resolucion de problemas matematicos simples en entornos de investigacion.
- Base para fine-tuning: al ser un checkpoint instruct podado, puede servir como punto de partida para adaptaciones con LoRA en tareas especificas, siempre que la licencia del modelo base lo permita (no verificada).

## Benchmarks y rendimiento

Resultados publicados en la model card (BF16, semilla 42, MC=128, batch size 32, zero-shot salvo tinyGSM8k con 5-shot; HumanEval y tinyGSM8k generan 512 tokens con 512 pasos de denoising):

| Benchmark | Metrica | Valor |
|---|---|---:|
| ppl:c4 | perplejidad | 22,218206 |
| ppl:wikitext2 | perplejidad | 15,910134 |
| arc_challenge | acc | 0,561433 |
| arc_challenge | acc_norm | 0,608362 |
| arc_easy | acc | 0,819865 |
| arc_easy | acc_norm | 0,836700 |
| boolq | acc | 0,868502 |
| humaneval | pass@1 (create_test) | 0,274390 |
| openbookqa | acc | 0,300000 |
| openbookqa | acc_norm | 0,436000 |
| piqa | acc | 0,742655 |
| piqa | acc_norm | 0,752448 |
| tinyGSM8k | exact_match (strict) | 0,424616 |
| tinyGSM8k | exact_match (flexible) | 0,424616 |
| winogrande | acc | 0,669298 |

No se incluyen en la model card resultados del modelo base sin podar para comparar directamente la perdida por poda. Los benchmarks ausentes estan pendientes, no son cero.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,2 GB solo para pesos (7,615 mil millones de parametros x 2 bytes), mas overhead de activaciones y KV cache; se recomienda al menos 24 GB para comodidad.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para BF16. En GPUs de 16 GB seria necesario cuantizar a 8 bits o inferior.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en BF16; en RTX 4080/4070 Ti (16 GB) solo con cuantizacion.
- Opciones de despliegue: carga via transformers.AutoModel.from_pretrained con trust_remote_code=True (requerido por custom_code). No se documenta soporte en vLLM, llama.cpp, Ollama o TGI; el formato safetensors y la arquitectura de difusion con codigo personalizado limitan el ecosistema compatible.
- Latencia y throughput: no disponibles. La generacion por difusion con 512 pasos de denoising (configuracion usada en HumanEval y tinyGSM8k) implica un coste computacional elevado frente a decodificacion autoregresiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---|---|---|
| Dream-v0-Instruct-7B-SparseGPT-30 (este) | 7,62 B | no disponible | no disponible | Poda 3:10, 30 %, SparseGPT |
| Dream-org/Dream-v0-Instruct-7B | ~7,6 B | no disponible | no disponible | Modelo base sin podar |
| LLaDA (checkpoint podado en la misma coleccion) | no disponible | no disponible | no disponible | Misma configuracion de poda segun el autor |
| Dream Base (checkpoint podado en la misma coleccion) | no disponible | no disponible | no disponible | Misma configuracion de poda segun el autor |

No se dispone de datos de rendimiento del modelo base ni de los otros checkpoints podados en la informacion proporcionada, por lo que no es posible cuantificar la degradacion por poda.

## Limitaciones y advertencias

- Licencia no especificada en el Hub: no se puede confirmar el uso comercial; debe verificarse la licencia del modelo base Dream-org/Dream-v0-Instruct-7B antes de cualquier despliegue.
- Riesgo de alucinacion: inherente a modelos de lenguaje; no hay datos especificos de calibracion o mitigacion en este checkpoint.
- Sesgos conocidos: no disponibles; dependen del corpus del modelo base, no documentado aqui.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- La poda 3:10 puede degradar tareas de razonamiento y codigo; HumanEval pass@1 de 0,274 y tinyGSM8k de 0,425 son valores moderados que sugieren cautela en produccion.
- Requiere trust_remote_code=True por el codigo personalizado de la arquitectura Dream, lo que implica ejecutar codigo del repositorio y revisar su procedencia.
- El checkpoint es una publicacion de un usuario individual (vanshnawander) con 52 descargas y 0 likes; no hay evidencia de validacion comunitaria extensa.
- La evaluacion usa 512 pasos de denoising en HumanEval y tinyGSM8k, lo que puede no reflejar el rendimiento con configuraciones de inferencia mas rapidas.

## Enlaces

- Hugging Face: https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-SparseGPT-30
- Modelo base: https://huggingface.co/Dream-org/Dream-v0-Instruct-7B
- Revision del modelo base citada: 05334cb9faaf763692dcf9d8737c642be2b2a6ae
- JSON de evaluacion (referenciados en la model card dentro del repositorio, ruta eval/23107a50fdcd93c2518643beafc6d5016199559c/fcd7a3a2c0cc/): ppl_c4.json, ppl_wikitext2.json, task_arc_challenge.json, task_arc_easy.json, task_boolq.json, task_humaneval.json, task_openbookqa.json, task_piqa.json, task_tinyGSM8k.json, task_winogrande.json
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
