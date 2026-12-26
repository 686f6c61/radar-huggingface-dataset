# VeryBoringDataCo/NemoChonk-Nano-95B-A7B-Preview-oQ2.7e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-oQ2.7e-mtp es una cuantizacion MLX del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, creada por VeryBoringDataCo con el cuantizador de precision mixta oQ del proyecto oMLX (nivel oQ2.7e, variante enhanced con matriz de importancia). El checkpoint conserva la cabeza de prediccion multi-token (MTP) y la torre de vision del modelo base, y esta empaquetado en safetensors MLX para Apple silicon.

El modelo resuelve el problema de ejecutar un modelo de ~95B parametros en hardware de consumo Apple con una huella en disco de 44,0 GB y un promedio efectivo de 3,510 bits por peso. Frente a cuantizaciones uniformes de 2 bits, la asignacion mixta de precision mantiene un rendimiento competitivo en tareas de codigo: 72,0% en LiveCodeBench v6, frente al 73,7% de los niveles oQ3e y oQ4e, con un ahorro de entre 16 y 22 GB de almacenamiento.

Es relevante ahora porque permite ejecutar un modelo de clase 95B con vision y soporte MTP en un Mac equipado con Apple silicon de gama alta, y porque el autor publica la metodologia de evaluacion, la distribucion de bits por tensor y las cifras de velocidad y memoria medidas, lo que facilita decidir entre niveles de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun el sufijo A7B del modelo base; arquitectura interna concreta no disponible |
| Parametros totales | 100,162B logicos en el checkpoint (95,192B en el modelo de lenguaje, 1,670B en vision, 3,300B en la cabeza MTP) |
| Parametros activos | ~7B segun la nomenclatura A7B del modelo base; cifra exacta no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ2.7e (precision mixta MLX): afin 2 bits grupo 64, afin 3 bits grupo 64, MXFP4 grupo 32, afin 8 bits grupo 64, BF16 y FP32; promedio efectivo 3,510 bits/peso |
| Idiomas soportados | 48 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (misma que el modelo base) |
| Formato de pesos | Safetensors en formato MLX, para Apple silicon |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion de solo pesos del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview: no hay ajuste fino ni otros cambios. La comparativa de niveles de cuantizacion indica que el modelo base almacena los pesos de expertos enrutados en formato MXFP4 (4 bits), lo que explica que oQ no ofrezca niveles superiores a 4 para este modelo. La distribucion de bits del checkpoint oQ2.7e-mtp es: 48,240% de los pesos en afin 2 bits (grupo 64), 41,808% en afin 3 bits (grupo 64), 3,216% en MXFP4 (grupo 32), 4,989% en afin 8 bits (grupo 64), 1,747% en BF16 y 0,000% en FP32.

La cuantizacion se realizo con oMLX v0.8.6rc2 en modo enhanced, que emplea una matriz de importancia para decidir que pesos conservan mas precision. El conjunto de calibracion fue `oqe_code_multilingual` integrado en oMLX, con 128 muestras de 512 tokens y semilla por defecto, con tamano de grupo 64. La cabeza MTP se preservo y la torre de vision esta incluida. El proceso es determinista: reconstruir el nivel oQ2.7e-mtp con los mismos ajustes y la misma version de oMLX produjo pesos identicos bit a bit. La asignacion de bits por tensor queda registrada en `config.json`. Los datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multiturno (pipeline image-text-to-text).
- Procesamiento de imagenes y texto: el checkpoint incluye la torre de vision de 1,670B de parametros.
- Generacion de codigo con modo de razonamiento activado (thinking on), validada en LiveCodeBench v6.
- Prediccion multi-token (MTP): la cabeza MTP de 3,300B se conserva en el checkpoint, lo que permite decodificacion especulativa con el runtime adecuado.
- Multilingue: 48 idiomas, incluidos espanol, ingles, frances, aleman, portugues, japones, coreano, ruso, chino, arabe, hindi, tailandes, hebreo y una cobertura extensa de lenguas europeas y del subcontinente indio.
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente de codigo local en Apple silicon: el checkpoint alcanza 72,0% en LiveCodeBench v6 con 35 problemas cortados por limite de tokens, por lo que es adecuado para generar y revisar codigo en un Mac Studio con 49,4 GB de memoria pico, sin depender de la nube.
- Documentos con imagenes en escritorio: al incluir la torre de vision y el pipeline image-text-to-text, permite extraer informacion de capturas, diagramas o documentos escaneados combinados con texto en una aplicacion local.
- Atencion al cliente multilingue: la cobertura de 48 idiomas permite construir un asistente conversacional que atiende usuarios en espanol, ingles, frances, arabe, hindi o tailandes desde el mismo despliegue.
- Generacion acelerada con decodificacion especulativa: la cabeza MTP preservada permite reducir la latencia de generacion en runtimes que la aprovechan (oMLX), util en aplicaciones interactivas donde 101 tok/s a 8K de prompt puede ser insuficiente sin MTP.
- Procesamiento por lotes en local: con 4 peticiones en paralelo el modelo sostiene 171 tok/s de salida y 4.030 tok/s de prefill con 55,2 GB de memoria pico, un perfil razonable para clasificacion, resumen o generacion de informes por lotes en un equipo de 256 GB.
- Prototipado de agentes multimodales: la combinacion de vision, razonamiento con etiquetas think y 48 idiomas permite prototipar flujos que interpretan pantallas o imagenes y responden en el idioma del usuario antes de pasar a un despliegue en servidor.
- Evaluacion comparativa de cuantizaciones: al publicarse todos los niveles oQ con el mismo harness de evaluacion, es util como referencia para estudios de degradacion por cuantizacion en modelos MoE de gran tamano.

## Benchmarks y rendimiento

Evaluacion local con harness independiente en LiveCodeBench v6 (175 problemas), thinking on, muestreo determinista, 32768 tokens maximos de salida, 4 peticiones en paralelo, servido por oMLX. Mediana de tres ejecuciones:

| Nivel | Tamano en disco | LiveCodeBench v6 | Cortados por limite | Memoria pico |
|---|---|---|---|---|
| oQ2e-mtp | 38,7 GB | 69,1% | 46 de 175 | 45,0 GB |
| oQ2.5e-mtp | 42,4 GB | 72,6% | 35 de 175 | 48,0 GB |
| oQ2.7e-mtp (este repo) | 44,0 GB | 72,0% | 35 de 175 | 49,4 GB |
| oQ3e-mtp | 50,0 GB | 73,7% | 35 de 175 | 55,2 GB |
| oQ3.5e-mtp | 52,4 GB | 72,6% | 39 de 175 | 55,1 GB |
| oQ4e-mtp | 58,5 GB | 73,7% | 35 de 175 | 60,5 GB |

Las tres ejecuciones de este repo obtuvieron 72,0%, 72,0% y 71,4%. El autor advierte de que la puntuacion es sensible a la semilla de calibracion: reconstrucciones de oQ2.7e-mtp con otras semillas dieron 76,0%, 73,1%, 76,0% y 76,6%, frente al 72,0% de la version con semilla por defecto. Solo oQ2e-mtp queda claramente por debajo del resto.

Velocidad y memoria medidas en un Mac Studio (M5 Ultra, 256 GB) con oMLX v0.8.6rc2, prompt de 8K y 1024 tokens generados:

| Peticiones en paralelo | Prefill tok/s | Salida tok/s | Tiempo total | Memoria pico |
|---|---|---|---|---|
| 1 | 4.503 | 101 | 10,2 s | 48,3 GB |
| 2 | 4.061 | 117 | 17,5 s | 51,3 GB |
| 4 | 4.030 | 171 | 24,0 s | 55,2 GB |

No se han publicado resultados de benchmarks de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 44,0 GB en disco para este checkpoint (40,923 GiB de pesos en safetensors).
- Memoria pico en inferencia: 48,3 GB con 1 peticion a 8K de prompt; 51,3 GB con 2 peticiones; 55,2 GB con 4 peticiones; 49,4 GB durante la evaluacion de LiveCodeBench.
- Hardware de referencia del autor: Mac Studio con chip M5 Ultra y 256 GB de memoria unificada.
- GPU NVIDIA/AMD: no soportadas por el formato; el checkpoint es safetensors MLX para Apple silicon.
- Opciones de despliegue: oMLX (v0.8.6rc2 fue la version de cuantizacion y evaluacion); MLX como libreria subyacente. Otros runtimes como vLLM, llama.cpp, Ollama o TGI no estan referenciados en la informacion disponible.
- Throughput medido: 101 tok/s de salida con una peticion, 171 tok/s con cuatro peticiones en paralelo; 4.503 tok/s de prefill con una peticion.
- Alternativas de menor huella: oQ2e-mtp ocupa 38,7 GB y opera con 45,0 GB de memoria pico, a costa de 2,9 puntos en LiveCodeBench v6.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LiveCodeBench v6 | Licencia | Formato |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-oQ2.7e-mtp | 100,162B logicos, ~7B activos | No disponible | 72,0% | mistral-5-ecosystem-open-weight-license | MLX safetensors, 44,0 GB |
| NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp | 100,162B logicos, ~7B activos | No disponible | 69,1% | mistral-5-ecosystem-open-weight-license | MLX safetensors, 38,7 GB |
| NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp | 100,162B logicos, ~7B activos | No disponible | 73,7% | mistral-5-ecosystem-open-weight-license | MLX safetensors, 50,0 GB |
| NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp | 100,162B logicos, ~7B activos | No disponible | 73,7% | mistral-5-ecosystem-open-weight-license | MLX safetensors, 58,5 GB |

No se dispone de datos comparativos frente a modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La ordenacion entre niveles de cuantizacion es poco fiable: las diferencias de 2 a 4 puntos por debajo de oQ4e estan dentro de la variacion entre semillas de calibracion; con otras semillas, oQ2.7e-mtp llego a 76,6%, por encima de la mediana publicada de oQ4e.
- Las cifras de LiveCodeBench v6 son una ejecucion local con harness independiente, no una entrada oficial en leaderboard, y 35 de 175 problemas quedaron cortados en el limite de 32768 tokens, lo que penaliza la puntuacion.
- El recuento de parametros del repositorio no esta verificado; las cifras de tamano de pesos y VRAM de esta ficha provienen de la descomposicion de almacenamiento de la model card, no del campo de parametros de Hugging Face.
- El checkpoint solo funciona en Apple silicon con MLX; no es desplegable en GPU NVIDIA o AMD sin recompilar o reutilizar los pesos del modelo base.
- La cuantizacion a un promedio de 3,510 bits/peso degrada la precision respecto al modelo base completo; no se han publicado evaluaciones del modelo base en la informacion disponible para cuantificar la perdida.
- La licencia es mistral-5-ecosystem-open-weight-license, no una licencia estandar permisiva; es obligatorio revisar LICENSE.md y los terminos del ecosistema antes de cualquier uso comercial o redistribucion.
- Uso en produccion: la memoria pico de 48,3 a 55,2 GB exige equipos con 64 GB de memoria unificada como minimo, y la ejecucion con decodificacion especulativa MTP depende de que el runtime la implemente.
- Sesgos, riesgo de alucinacion, longitud de contexto real y rendimiento en idiomas distintos del ingles: no disponible en la informacion proporcionada.
- El estado Preview del modelo base sugiere que puede tratarse de una version no final.

## Enlaces

- Checkpoint: https://huggingface.co/VeryBoringDataCo/NemoChonk-Nano-95B-A7B-Preview-oQ2.7e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Cuantizador oMLX: https://github.com/jundot/omlx
- Nivel oQ2e-mtp: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp
- Nivel oQ2.5e-mtp: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ2.5e-mtp
- Nivel oQ3e-mtp: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp
- Nivel oQ3.5e-mtp: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp
- Nivel oQ4e-mtp: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp
- Licencia: LICENSE.md en el repositorio del checkpoint
