# vanshnawander/LLaDA-8B-Instruct-SliceGPT-40-LoRA

## Resumen

LLaDA-8B-Instruct-SliceGPT-40-LoRA es un checkpoint experimental derivado de LLaDA-8B-Instruct, un modelo de difusion de texto de 8.000 millones de parametros desarrollado por el grupo de investigacion de LLaDA (LLaDA-8B-Instruct). El autor del repositorio, vanshnawander, ha aplicado una poda estructurada del 40% mediante SliceGPT sobre la arquitectura base y ha entrenado un adaptador LoRA sobre el modelo podado, fusionandolo posteriormente en los pesos guardados.

El modelo resuelve un problema de eficiencia: reducir el coste computacional y de memoria de un modelo de difusion de texto de 8B mediante poda estructurada, manteniendo un rendimiento razonable en tareas de comprension y generacion. Es relevante para investigadores que exploran tecnicas de compresion de modelos de difusion y para desarrolladores interesados en desplegar modelos de difusion de texto en hardware mas modesto.

La informacion disponible es limitada: no se especifican licencia, idiomas ni parametros exactos tras la poda, y los benchmarks publicados muestran un rendimiento claramente degradado respecto al modelo original, especialmente en generacion de codigo y matematicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion de texto (LLaDA) con poda estructurada SliceGPT (40%) y adaptador LoRA fusionado |
| Parametros totales | No disponible (modelo base de 8B, reducido aproximadamente un 40% por poda estructurada; cifra exacta no publicada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint en BF16 segun la evaluacion publicada) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo de 11,1 GB) |

## Arquitectura y entrenamiento

El modelo base es LLaDA-8B-Instruct, un modelo de difusion de texto que genera tokens mediante un proceso de denoising iterativo en lugar de decodificacion autoregresiva. Sobre esta arquitectura, el autor aplica SliceGPT, una tecnica de poda estructurada que elimina filas y columnas de las matrices de pesos mediante rotaciones ortogonales, reduciendo el 40% de los parametros. Posteriormente entrena un adaptador LoRA sobre los datos de entrenamiento en el orden WikiText-2, C4 y Alpaca, y fusiona el adaptador final en la arquitectura SliceGPT guardada.

Los adaptadores intermedios y finales se encuentran en el directorio `adapters/`, y los ajustes y revisiones de origen estan registrados en `finetune_manifest.json`. Segun la model card, la verificacion de recarga y forward pass fue superada. La evaluacion se realizo en BF16, con semilla 42, MC=128, batch size 32, y configuracion zero-shot excepto en GSM8K/tinyGSM8k (5-shot integrado). HumanEval y tinyGSM8k generan 512 tokens con 512 pasos de denoising (un bloque de 512 tokens para LLaDA).

## Capacidades

- Generacion de texto mediante difusion iterativa (denoising no autoregresivo).
- Razonamiento basico y respuesta a preguntas de opcion multiple (evaluado en ARC, OpenBookQA, PIQA, BoolQ, WinoGrande).
- Generacion de codigo: capacidad muy limitada (pass@1 de 0,000 en HumanEval).
- Matematicas: capacidad limitada (exact match de 0,0899 en tinyGSM8k strict-match).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- No se documentan capacidades de vision, audio ni modo thinking.

## Casos de uso

- Investigacion en compresion de modelos de difusion: el checkpoint permite estudiar el impacto de la poda estructurada SliceGPT al 40% sobre un modelo de difusion de texto, comparando curvas de perplejidad y benchmarks frente al modelo original.
- Evaluacion de tecnicas de recuperacion tras poda: el adaptador LoRA entrenado sobre WikiText-2, C4 y Alpaca sirve como caso de estudio de hasta que punto el fine-tuning ligero recupera capacidad tras una poda agresiva.
- Despliegue experimental en hardware con VRAM limitada: al reducir aproximadamente un 40% los parametros del modelo base de 8B, el checkpoint puede caber en GPUs consumer de gama alta (por ejemplo, RTX 4090 de 24 GB) en BF16 o cuantizado, aunque no se publican requisitos exactos.
- Reproduccion de pipelines de evaluacion de difusion de texto: el repositorio incluye JSONs crudos de evaluacion y un runner portable (`structured-diffusion-eval`), util para validar metodologias de evaluacion de modelos de difusion.
- Generacion de texto exploratoria en tareas de comprension lectora: con resultados moderados en BoolQ (0,62), PIQA (0,67) y WinoGrande (0,62), puede usarse en prototipos de clasificacion y respuesta a preguntas de opcion multiple.
- Estudio de la relacion entre perplejidad y rendimiento downstream: las perplejidades publicadas (15,47 en WikiText-2 y 31,47 en C4) permiten analizar la degradacion tras poda y fine-tuning.

## Benchmarks y rendimiento

Resultados publicados en la model card (BF16, seed 42, MC=128, batch size 32):

| Benchmark | Metrica | Valor |
|---|---|---|
| ppl:c4 | perplexity | 31,473723 |
| ppl:wikitext2 | perplexity | 15,471312 |
| arc_challenge | acc | 0,370307 |
| arc_challenge | acc_norm | 0,401877 |
| arc_easy | acc | 0,582492 |
| arc_easy | acc_norm | 0,530724 |
| boolq | acc | 0,621713 |
| humaneval | pass@1 (create_test) | 0,000000 |
| openbookqa | acc | 0,250000 |
| openbookqa | acc_norm | 0,360000 |
| piqa | acc | 0,668118 |
| piqa | acc_norm | 0,657780 |
| tinyGSM8k | exact_match (strict-match) | 0,089918 |
| tinyGSM8k | exact_match (flexible-extract) | 0,122278 |
| winogrande | acc | 0,616417 |

No se han publicado resultados comparativos con el modelo base sin podar en la informacion disponible. Los benchmarks ausentes estan pendientes, no son cero.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repo ocupa 11,1 GB en safetensors, lo que sugiere que en BF16 el checkpoint pesa aproximadamente esa cifra; en cuantizacion de 8 bits o 4 bits podria reducirse a la mitad o a un cuarto, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: no disponibles. Por tamano, cabria en GPUs con 16-24 GB de VRAM en BF16 (por ejemplo, RTX 4090, A10G, L4) y en GPUs de datacenter (A100, H100) con margen amplio.
- Cabe en consumer GPU: probablemente si en RTX 4090 (24 GB) y RTX 3090 (24 GB) en BF16; en GPUs de 16 GB requeriria cuantizacion, no documentada.
- Opciones de despliegue: la model card indica cargar con `load_checkpoint.py` incluido en el repo o con el runner portable `structured-diffusion-eval`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La generacion con 512 pasos de denoising para 512 tokens implica un coste computacional elevado por token generado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLaDA-8B-Instruct-SliceGPT-40-LoRA (este) | ~8B base, podado ~40% | No disponible | Ver tabla de benchmarks | No disponible | Hugging Face, 41 descargas |
| LLaDA-8B-Instruct (base) | 8B | No disponible en esta ficha | No disponible en esta ficha | No disponible | Hugging Face (modelo original) |
| LLaDA-8B-Instruct-SliceGPT-40 (sin LoRA) | ~8B base, podado ~40% | No disponible | No disponible en esta ficha | No disponible | Hugging Face (modelo base del adaptador) |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas de otros autores (por ejemplo, modelos de difusion de texto de tamano similar). Los datos de los modelos comparables listados no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento degradado: los benchmarks muestran un rendimiento bajo en tareas de generacion de codigo (HumanEval 0,000) y matematicas (tinyGSM8k 0,0899 strict-match), lo que limita su uso en produccion para estas tareas.
- Poda agresiva: la poda estructurada del 40% puede haber eliminado capacidad del modelo; las perplejidades (15,47 en WikiText-2, 31,47 en C4) son elevadas y sugieren una degradacion notable respecto al modelo original, aunque no se publica la comparacion directa.
- Licencia no disponible: no se especifica la licencia del checkpoint ni del modelo base en la informacion proporcionada, lo que impide confirmar si el uso comercial esta permitido.
- Idiomas no disponibles: no se documenta que idiomas soporta el modelo.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; los modelos de difusion de texto pueden generar contenido incoherente si el proceso de denoising no converge bien.
- Limitaciones de contexto: no se publica la longitud de contexto soportada.
- Dependencias de codigo personalizado: el modelo requiere `custom_code` y scripts especificos (`load_checkpoint.py`, runner `structured-diffusion-eval`), lo que anade friccion de despliegue.
- Bajo numero de descargas (41) y 0 likes: el checkpoint tiene poca validacion comunitaria.
- Fecha de creacion y actualizacion: el repositorio indica fechas de 2026, lo que puede indicar metadatos no verificados o un entorno de pruebas; conviene verificar la procedencia antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/vanshnawander/LLaDA-8B-Instruct-SliceGPT-40-LoRA
- Modelo base del adaptador: https://huggingface.co/vanshnawander/LLaDA-8B-Instruct-SliceGPT-40
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
