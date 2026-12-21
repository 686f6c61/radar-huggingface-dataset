# vanshnawander/LLaDA-8B-Base-SliceGPT-20-LoRA

## Resumen

LLaDA-8B-Base-SliceGPT-20-LoRA es un adaptador LoRA entrenado sobre una versión podada al 20 % mediante SliceGPT del modelo de difusión de lenguaje LLaDA-8B-Base. Lo publica el usuario vanshnawander en Hugging Face como un checkpoint experimental orientado a la investigacion sobre compresion de modelos de difusion. El adaptador se ha fusionado en la arquitectura SliceGPT guardada, de modo que el repositorio contiene pesos listos para inferencia junto con los adaptadores intermedios y finales en la carpeta `adapters/`.

El modelo parte de LLaDA (Large Language Diffusion with mAsking), una arquitectura de difusion de texto de 8.000 millones de parametros que genera tokens mediante un proceso de denoising iterativo en lugar de decodificacion autoregresiva. Sobre esa base se aplica poda estructural SliceGPT (eliminacion del 20 % de las dimensiones internas) y un ajuste fino con LoRA secuencial sobre WikiText-2 y C4 para recuperar calidad tras la poda. El resultado es un checkpoint de aproximadamente 14,6 GB en formato safetensors con codigo personalizado (`custom_code`), pensado para pipelines de evaluacion de difusion estructurada.

Su relevancia radica en que documenta de forma reproducible el efecto combinado de poda estructural y LoRA sobre un modelo de difusion de lenguaje, con benchmarks completos (perplejidad, ARC, HellaSwag, PIQA, WinoGrande, BoolQ, OpenBookQA, tinyGSM8k) y ficheros JSON crudos por tarea. Es un artefacto de investigacion, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion de texto (LLaDA) con poda estructural SliceGPT al 20 % y adaptador LoRA fusionado |
| Parametros totales | 8B nominales en la base; tras poda SliceGPT del 20 % el recuento exacto no esta disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en BF16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible (la base LLaDA esta orientada principalmente a ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors con `custom_code`; requiere `load_checkpoint.py` incluido o el runner portable `structured-diffusion-eval` |
| Tamano del repositorio | 14,6 GB |
| Modelo base | vanshnawander/LLaDA-8B-Base-SliceGPT-20 |
| Descargas / likes | 42 / 1 |
| Fecha de creacion / actualizacion | 2026-10-20 / 2026-12-18 |

## Arquitectura y entrenamiento

La arquitectura subyacente es LLaDA, un modelo de difusion de lenguaje con enmascaramiento (masked diffusion) que genera texto mediante un proceso iterativo de denoising: parte de una secuencia enmascarada y va revelando tokens en pasos sucesivos. En la evaluacion publicada se emplean 512 pasos de denoising para generar 512 tokens en un unico bloque, lo que ilustra el regimen de generacion no autoregresivo.

Sobre el checkpoint LLaDA-8B-Base se aplica SliceGPT, una tecnica de poda estructural que reduce las dimensiones internas de las matrices de proyeccion eliminando componentes principales, en este caso un 20 % de la capacidad. Para compensar la perdida de calidad se entrena un adaptador LoRA de forma secuencial sobre los splits de entrenamiento en el orden WikiText-2 y luego C4. El adaptador final se fusiona en la arquitectura SliceGPT guardada, y los adaptadores intermedios y finales se conservan en `adapters/`. Los ajustes y las revisiones del codigo fuente se registran en `finetune_manifest.json`, y la verificacion de recarga y forward pass paso correctamente segun el autor.

## Capacidades

- Generacion de texto no autoregresiva mediante difusion con enmascaramiento (denoising iterativo por bloques).
- Razonamiento basico y respuesta a preguntas de opcion multiple (evaluado en ARC, HellaSwag, PIQA, WinoGrande, BoolQ, OpenBookQA).
- Aritmetica elemental y problemas de matematicas de primaria (evaluado en tinyGSM8k en modo 5-shot).
- Generacion de codigo: el benchmark HumanEval esta ejecutado pero con pass@1 = 0.0, por lo que la capacidad practica de codigo en este checkpoint podado es nula en la configuracion evaluada.
- Capacidades multilingues: no disponibles; el modelo base y los benchmarks son en ingles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Vision o audio: no disponible (modelo solo de texto).

## Casos de uso

- Investigacion sobre compresion de modelos de difusion de lenguaje: el checkpoint permite medir el impacto de una poda SliceGPT del 20 % combinada con LoRA sobre perplejidad y tareas zero-shot, usando los JSON crudos publicados como referencia reproducible.
- Reproduccion de experimentos de poda y adaptacion: al incluir los adaptadores intermedios en `adapters/` y el manifiesto `finetune_manifest.json`, sirve para replicar la secuencia WikiText-2 → C4 y comparar variantes de ajuste.
- Evaluacion de pipelines de difusion estructurada: el modelo esta integrado con el runner portable `structured-diffusion-eval`, util para validar generacion con 512 pasos de denoising y bloques de 512 tokens.
- Estudio de perplejidad en dominios concretos: con ppl de 9,90 en WikiText-2 y 19,74 en C4, es un punto de comparacion para analizar cuanto degrada la poda estructural respecto al LLaDA-8B-Base sin podar.
- Prototipado de generacion de texto en entornos de investigacion con GPU de 16-24 GB en BF16 o cuantizacion, para tareas de continuacion de texto y respuesta a preguntas sencillas en ingles.
- Analisis de sesgos y calidad en modelos podados: los resultados en BoolQ (0,64), WinoGrande (0,66) y OpenBookQA (0,29 acc) permiten estudiar que tipos de razonamiento se degradan mas tras la poda.

## Benchmarks y rendimiento

Evaluacion publicada por el autor con BF16, semilla 42, MC=128, batch size 32, zero-shot salvo GSM8K/tinyGSM8k (5-shot integrado). HumanEval y tinyGSM8k generan 512 tokens con 512 pasos de denoising. Pesos evaluados con revision `952143fb85df`.

| Benchmark | Metrica | Valor |
|---|---|---:|
| ppl:c4 | perplexity | 19,738818 |
| ppl:wikitext2 | perplexity | 9,895894 |
| arc_challenge | acc / acc_norm | 0,438567 / 0,469283 |
| arc_easy | acc / acc_norm | 0,742845 / 0,718434 |
| boolq | acc | 0,639755 |
| hellaswag | acc / acc_norm | 0,508564 / 0,682733 |
| humaneval | pass@1 (create_test) | 0,000000 |
| openbookqa | acc / acc_norm | 0,288000 / 0,388000 |
| piqa | acc / acc_norm | 0,730141 / 0,736126 |
| tinyGSM8k | exact_match strict / flexible | 0,381010 / 0,393139 |
| winogrande | acc | 0,662194 |

No se han publicado resultados de benchmarks comparativos frente a LLaDA-8B-Base sin podar ni frente a otros modelos en la informacion disponible. Los ficheros JSON crudos por tarea estan enlazados en la model card bajo `eval/952143fb85dfc207feae6cf2cccd8f38c87d9b82/fcd7a3a2c0cc/`.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 14,6 GB en BF16, por lo que se necesita aproximadamente 16-18 GB de VRAM para cargar los pesos completos con overhead de activaciones; con cuantizacion a 8 bits o 4 bits (no documentada por el autor) podria bajar a 8-10 GB y 5-6 GB respectivamente.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para evaluacion completa con batch 32; RTX 4090 (24 GB) o RTX A6000 (48 GB) para inferencia en BF16 con batch reducido.
- Cabe en GPU de consumo: si, en RTX 4090 24 GB en BF16 con batch pequeno; en GPUs de 16 GB solo con cuantizacion no oficial.
- Opciones de despliegue: no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. El autor indica cargar con `load_checkpoint.py` incluido o con el runner portable `structured-diffusion-eval`. El tag `custom_code` implica que la carga requiere `trust_remote_code` y el codigo del repositorio.
- Latencia y throughput: no disponibles. La generacion con 512 pasos de denoising para 512 tokens implica un coste computacional muy superior al de un modelo autoregresivo equivalente, pero no se publican cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLaDA-8B-Base-SliceGPT-20-LoRA (este) | 8B nominales, podado 20 % | no disponible | ppl WikiText-2 9,90; ARC-easy 0,74; HellaSwag 0,68 acc_norm | no disponible | Hugging Face, 42 descargas |
| LLaDA-8B-Base (original) | 8B | no disponible | no disponible en la informacion proporcionada | no disponible | Hugging Face |
| LLaDA-8B-Base-SliceGPT-20 (modelo base de este adaptador) | 8B nominales, podado 20 % | no disponible | no disponible en la informacion proporcionada | no disponible | Hugging Face |
| Otros modelos de difusion de texto de ~8B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de cifras de LLaDA-8B-Base sin podar ni de otros modelos de difusion comparables, por lo que no es posible cuantificar la perdida exacta atribuible a la poda SliceGPT del 20 % ni al ajuste LoRA.

## Limitaciones y advertencias

- Es un artefacto de investigacion con 42 descargas y 1 like; no hay evidencia de uso en produccion ni de validacion externa.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor y a la licencia del modelo base LLaDA.
- Idiomas no disponibles: la base LLaDA esta orientada al ingles y los benchmarks son en ingles; el rendimiento en castellano no esta evaluado.
- Riesgo de alucinacion: como modelo de difusion de texto sin ajuste de instrucciones documentado, no hay garantias de fidelidad factual ni de seguir instrucciones complejas.
- HumanEval pass@1 = 0,0: la generacion de codigo en la configuracion evaluada es practicamente nula; no usar para tareas de programacion.
- OpenBookQA acc = 0,288: el razonamiento sobre conocimiento cientifico basico es debil tras la poda.
- Requiere `trust_remote_code` y el codigo incluido (`custom_code`), lo que anade riesgo de seguridad y fragilidad en actualizaciones de dependencias.
- La generacion con 512 pasos de denoising por bloque de 512 tokens implica un coste de inferencia alto y latencia elevada frente a modelos autoregresivos.
- El checkpoint evaluado esta fijado a la revision `952143fb85df`; cambios posteriores en el repositorio no afectan a las cifras publicadas, pero si a los pesos descargados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanshnawander/LLaDA-8B-Base-SliceGPT-20-LoRA
- Modelo base del adaptador: https://huggingface.co/vanshnawander/LLaDA-8B-Base-SliceGPT-20
- Ficheros de evaluacion crudos (relativos al repo): `eval/952143fb85dfc207feae6cf2cccd8f38c87d9b82/fcd7a3a2c0cc/`
- Adaptadores intermedios y finales (relativos al repo): `adapters/`
- Manifiesto de ajuste fino (relativo al repo): `finetune_manifest.json`
- Script de carga incluido (relativo al repo): `load_checkpoint.py`
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios de codigo ni demos adicionales.
