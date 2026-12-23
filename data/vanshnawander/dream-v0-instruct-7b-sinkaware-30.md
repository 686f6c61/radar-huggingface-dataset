# vanshnawander/Dream-v0-Instruct-7B-SinkAware-30

## Resumen

Dream-v0-Instruct-7B-SinkAware-30 es un checkpoint derivado de Dream-org/Dream-v0-Instruct-7B, un modelo de difusion para generacion de texto desarrollado por Dream-org, al que se le ha aplicado una poda estructurada del 30 % con patron 3:10 y un criterio de seleccion de pesos basado en "sink awareness". Lo publica el usuario vanshnawander como parte de una coleccion de checkpoints podados que incluye variantes de LLaDA y de Dream Base con la misma configuracion de calibracion.

El modelo conserva la arquitectura de difusion del original (generacion por desruido iterativo en lugar de decodificacion autoregresiva) y el mismo tokenizador, con 7.615.616.512 parametros en los metadatos del Hub. Su interes es practico: permite evaluar cuanto rendimiento se pierde al eliminar el 30 % de los pesos en un modelo de difusion de 7B, algo poco explorado frente a la poda de transformers autoregresivos.

La ficha se redacta a partir de la informacion disponible en el Hub y la model card; no hay datos sobre licencia, idiomas, requisitos de despliegue ni comparativas oficiales con el modelo sin podar, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion para generacion de texto (Dream, no autoregresiva), con codigo personalizado (`trust_remote_code=True`) |
| Parametros totales | 7.615.616.512 (segun metadatos del Hub; incluye los pesos tras poda del 30 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; la model card solo reporta evaluacion en BF16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo de 15,3 GB) |

## Arquitectura y entrenamiento

El checkpoint parte de Dream-org/Dream-v0-Instruct-7B en la revision `05334cb9faaf763692dcf9d8737c642be2b2a6ae`. Dream es un modelo de difusion discreta para texto: en lugar de predecir el siguiente token de forma autoregresiva, genera la secuencia completa mediante un proceso de desruido iterativo, lo que permite decodificacion en paralelo y control del numero de pasos de denoising. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

La innovacion de esta variante es la poda estructurada: se elimina el 30 % de los pesos con un patron 3:10 (tres pesos no nulos de cada diez), guiado por un criterio "sink aware" que prioriza la preservacion de los canales o atenciones identificados como sumideros de informacion. La calibracion se realizo con WikiText-2, usando 128 muestras de 2048 tokens y semilla 42, la misma configuracion empleada en los checkpoints LLaDA y Dream Base de la coleccion. Las estadisticas medidas de la poda se guardan en `pruning_statistics.json`, y los pesos y el tokenizador se verificaron con una pasada forward tras recargar el modelo.

## Capacidades

- Generacion de texto mediante difusion discreta con desruido iterativo (no autoregresiva).
- Razonamiento y conocimiento general evaluados en tareas de opcion multiple (ARC, BoolQ, OpenBookQA, PIQA, WinoGrande).
- Aritmetica basica y problemas de matematicas de primaria (tinyGSM8k, con evaluacion en 5-shot).
- Generacion de codigo no verificada: la model card menciona HumanEval en la configuracion de evaluacion, pero no reporta resultado.
- Modelo instructivo: hereda el ajuste de instrucciones del checkpoint base Dream-v0-Instruct-7B.
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de metodos de compresion: este checkpoint sirve como referencia para medir la degradacion de un modelo de difusion de 7B al aplicar poda estructurada 3:10, comparando sus perplexidades (C4 y WikiText-2) con las del modelo sin podar.
- Investigacion en generacion no autoregresiva: permite estudiar el efecto de la poda sobre el proceso de desruido y sobre el numero de pasos necesarios para converger, un aspecto que no se puede analizar con transformers autoregresivos.
- Clasificacion y respuesta a preguntas de opcion multiple: con resultados medidos en ARC-Challenge (59,1 % acc_norm), ARC-Easy (83,1 % acc_norm) y BoolQ (87,2 % acc), es utilizable como baseline en pipelines de evaluacion zero-shot.
- Razonamiento aritmetico de baja dificultad: tinyGSM8k con 5-shot integrado alcanza 37,9 % de exact match, adecuado para prototipos de resolucion de problemas de primaria donde no se requiere precision alta.
- Banco de pruebas de despliegue con codigo personalizado: al requerir `trust_remote_code=True`, sirve para validar integraciones de transformers con arquitecturas de difusion antes de pasar a modelos mayores.
- Estudio de robustez de la poda sink-aware: comparando este checkpoint con las variantes LLaDA y Dream Base de la misma coleccion se puede aislar si el criterio de seleccion de pesos funciona igual en arquitecturas de difusion y en modelos de lenguaje convencionales.

## Benchmarks y rendimiento

Resultados reportados en la model card (BF16, semilla 42, MC=128, batch size 32, zero-shot salvo tinyGSM8k en 5-shot; HumanEval y tinyGSM8k con 512 tokens y 512 pasos de denoising):

| Benchmark | Metrica | Valor |
|---|---|---:|
| ppl:c4 | perplexity | 22,381418 |
| ppl:wikitext2 | perplexity | 16,253453 |
| arc_challenge | acc | 0,554608 |
| arc_challenge | acc_norm | 0,591297 |
| arc_easy | acc | 0,824074 |
| arc_easy | acc_norm | 0,831229 |
| boolq | acc | 0,871560 |
| openbookqa | acc | 0,304000 |
| openbookqa | acc_norm | 0,430000 |
| piqa | acc | 0,735582 |
| piqa | acc_norm | 0,751360 |
| tinyGSM8k | exact_match (strict) | 0,378881 |
| tinyGSM8k | exact_match (flexible) | 0,378881 |
| winogrande | acc | 0,681137 |

No se han publicado en la informacion disponible los resultados de HumanEval ni los del modelo base sin podar, por lo que no es posible cuantificar la perdida exacta atribuible a la poda.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,2 GB solo para pesos (7,615 mil millones de parametros a 2 bytes), mas overhead de activaciones y KV cache; en la practica se recomienda al menos 24 GB para comodidad.
- Cuantizacion a 8 bits: en torno a 8 GB de pesos; a 4 bits, en torno a 4 GB, aunque la model card no publica recetas de cuantizacion para este checkpoint.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX A6000 para BF16 sin restricciones; RTX 4090 (24 GB) es suficiente en BF16 con lotes pequenos.
- GPU de consumo: cabe en RTX 3090/4090 (24 GB) en BF16 y en GPUs de 12-16 GB si se cuantiza.
- Opciones de despliegue: la model card solo indica carga con `transformers.AutoModel.from_pretrained(..., trust_remote_code=True)`. No hay informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI, y el codigo personalizado de difusion limita las opciones habituales.
- Latencia y throughput: no disponibles. En modelos de difusion el coste depende del numero de pasos de denoising; la evaluacion uso 512 pasos para generaciones de 512 tokens.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada para este checkpoint frente a alternativas. Como referencias de la misma coleccion y del mismo autor se mencionan los checkpoints podados de LLaDA y Dream Base con la misma configuracion de poda (WikiText-2, 128 x 2048 tokens, semilla 42), pero no se incluyen sus metricas. El modelo base sin podar es Dream-org/Dream-v0-Instruct-7B, del que tampoco se aportan resultados en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Dream-v0-Instruct-7B-SinkAware-30 | 7,62 B (tras poda) | No disponible | No disponible | Hugging Face |
| Dream-org/Dream-v0-Instruct-7B | No disponible | No disponible | No disponible | Hugging Face |
| Variantes LLaDA y Dream Base podadas (misma coleccion) | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- La poda del 30 % con patron 3:10 introduce degradacion no cuantificada: no hay comparacion publicada con el modelo base, por lo que no se conoce la perdida real de calidad.
- Perplexidades relativamente altas (22,38 en C4 y 16,25 en WikiText-2) que deben interpretarse con cautela al no existir linea base en la ficha.
- Resultados debiles en OpenBookQA (43,0 % acc_norm) y tinyGSM8k (37,9 % exact match), lo que limita su uso en tareas de razonamiento complejo o matematicas.
- Requiere `trust_remote_code=True`: el codigo personalizado de la arquitectura de difusion debe auditarse antes de ejecutarlo en entornos de produccion.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que consultar la licencia del modelo base Dream-org/Dream-v0-Instruct-7B.
- Idiomas no disponibles: no hay garantia de soporte multilingue, y el modelo base esta orientado presumiblemente al ingles.
- Longitud de contexto no disponible, lo que impide planificar casos de uso con ventanas largas.
- Riesgo de alucinacion no evaluado en la model card; al ser un modelo de difusion, la generacion por desruido puede producir texto incoherente si el numero de pasos es insuficiente.
- El checkpoint tiene 33 descargas y 0 likes: es un artefacto de investigacion sin validacion comunitaria ni mantenimiento garantizado.
- No hay informacion sobre sesgos conocidos ni sobre el proceso de alineacion del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-SinkAware-30
- Modelo base: https://huggingface.co/Dream-org/Dream-v0-Instruct-7B
- Revision del modelo base citada: `05334cb9faaf763692dcf9d8737c642be2b2a6ae`
- Estadisticas de poda: `pruning_statistics.json` en el repositorio del checkpoint
- Resultados crudos de evaluacion: directorio `eval/aea55dd92ca1ce04cf83db0de52f0095ab33f208/fcd7a3a2c0cc/` del repositorio
