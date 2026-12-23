# VeryBoringDataCo/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp es una cuantizacion MLX del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por VeryBoringDataCo y generada con el cuantizador de precision mixta oQ de oMLX (nivel oQ4e, modo enhanced con matriz de importancia). Conserva la cabeza de prediccion multi-token (MTP) y la torre de vision del modelo base, y esta pensada para ejecutarse en Apple silicon mediante la libreria MLX.

El modelo base es un modelo de lenguaje multimodal (image-text-to-text) de arquitectura mistral_large5 con 95.192B parametros logicos en el language model, 1.670B en vision y 3.300B en la cabeza MTP (100.162B en total). El checkpoint cuantizado ocupa 58.5 GB en disco, con un promedio efectivo de 4.667 bits por peso, y soporta 47 idiomas segun los metadatos de la model card.

Su relevancia practica es que permite ejecutar un modelo de ~100B parametros en un Mac Studio con 256 GB de memoria unificada a velocidades de prefill de ~4.500 tok/s y generacion de ~107-225 tok/s, con una evaluacion local en LiveCodeBench v6 del 73.7%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mistral_large5 (transformer; detalles internos no disponibles) |
| Parametros totales | 100.162B (95.192B language model + 1.670B vision + 3.300B MTP head) |
| Parametros activos | no disponible (el nombre del base "A7B" sugiere ~7B activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e (oQ nivel 4 enhanced con matriz de importancia), grupo 64; expertos enrutados en MXFP4 grupo 32; capas en affine 8-bit y BF16 |
| Idiomas soportados | 47: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | MLX safetensors (Apple silicon) |

Distribucion de bits por peso: MXFP4 grupo 32 (93.416B pesos, 46.219 GiB, 4.25 bits/peso), affine 8-bit grupo 64 (4.997B pesos, 4.945 GiB, 8.50 bits/peso), BF16 (1.750B pesos, 3.259 GiB, 16 bits/peso). Total: 54.423 GiB almacenados, 58.436 GB en disco.

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del base mistralai/NemoChonk-Nano-95B-A7B-Preview, sin fine-tuning ni otros cambios: solo se han recuantizado los pesos. La cuantizacion se realizo con oMLX v0.8.6rc2 usando el cuantizador oQ en nivel 4 enhanced (oQ4e), que emplea una matriz de importancia para decidir que pesos conservan mayor precision. El conjunto de calibracion fue oqe_code_multilingual (128 muestras de 512 tokens, semilla por defecto), con tamano de grupo 64.

Los pesos de expertos enrutados se conservan en el formato MXFP4 original del modelo base (grupo 32) en lugar de recuantizarse; oQ no ofrece niveles superiores a 4 para este modelo precisamente porque el release base ya almacena esos pesos en 4 bits. La cabeza MTP (multi-token-prediction) se preserva, lo que habilita decodificacion especulativa. La cuantizacion es determinista: reconstruir el nivel oQ2.7e-mtp con los mismos ajustes produjo pesos identicos bit a bit. La asignacion de bits por tensor esta registrada en config.json. No hay informacion sobre datos de entrenamiento, tokens vistos, RLHF/DPO ni innovaciones del modelo base.

## Capacidades

- Generacion de texto multimodal (image-text-to-text): procesa imagenes y texto de entrada.
- Razonamiento y generacion de codigo: evaluado en LiveCodeBench v6 con modo thinking activado.
- Modo thinking: la evaluacion se ejecuta con "thinking on" y hasta 32.768 tokens de salida.
- Decodificacion especulativa mediante cabeza MTP preservada.
- Multilingue: 47 idiomas declarados, incluyendo espanol, ingles, frances, aleman, chino, japones, coreano, arabe, hindi y varios idiomas indios y europeos.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente de programacion local en Mac Studio: el modelo obtiene 73.7% en LiveCodeBench v6 con thinking activado, por lo que puede resolver problemas de codigo competitivo y generacion de funciones en un entorno sin GPU dedicada, con 4 peticiones en paralelo a ~173 tok/s de salida.
- Analisis de imagenes y documentos con texto: al ser image-text-to-text, sirve para describir capturas, extraer informacion de diagramas o responder preguntas sobre imagenes en flujos de trabajo de escritorio, aprovechando la torre de vision incluida (1.670B parametros).
- Atencion al cliente multilingue: los 47 idiomas soportados permiten atender consultas en espanol, ingles, frances, aleman, arabe o hindi desde un unico despliegue local, sin depender de APIs externas.
- Procesamiento por lotes en local con memoria unificada: con 8 peticiones paralelas y prompts de 8K se alcanzan 225 tok/s de salida con 75 GB de pico de memoria, adecuado para tareas batch de resumen o clasificacion en un Mac Studio de 256 GB.
- Evaluacion e investigacion de cuantizacion: el repo documenta seis niveles oQ (2e a 4e) con puntuaciones y tamanos, lo que lo convierte en un banco de pruebas para estudiar el impacto de la cuantizacion mixta en modelos de ~100B.
- Prototipado de agentes de razonamiento con thinking mode: los 32.768 tokens de salida maxima permiten cadenas de razonamiento largas en tareas de matematicas o analisis, utiles para experimentar con decodificacion especulativa MTP.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en Apple silicon con MLX, los datos no salen de la maquina, lo que encaja en escenarios con datos sensibles.

## Benchmarks y rendimiento

Evaluacion local en LiveCodeBench v6 (175 problemas, thinking on, muestreo determinista, 32.768 tokens maximos de salida, 4 peticiones en paralelo, servido por oMLX; mediana de tres ejecuciones). No es una entrada oficial de leaderboard.

| Nivel | Puntuacion | Cortados en limite | Minutos por ejecucion | Memoria pico | Tokens de salida |
|---|---|---|---|---|---|
| oQ2e-mtp | 69.1% | 46 de 175 | 184 | 45.0 GB | 2.603.539 |
| oQ2.5e-mtp | 72.6% | 35 de 175 | 162 | 48.0 GB | 2.278.574 |
| oQ2.7e-mtp | 72.0% | 35 de 175 | 159 | 49.4 GB | 2.209.259 |
| oQ3e-mtp | 73.7% | 35 de 175 | 152 | 55.2 GB | 2.222.377 |
| oQ3.5e-mtp | 72.6% | 39 de 175 | 151 | 55.1 GB | 2.265.703 |
| oQ4e-mtp (este repo) | 73.7% | 35 de 175 | 152 | 60.5 GB | 2.121.184 |

Las tres ejecuciones de este repo dieron 73.1%, 73.7% y 73.7%. El autor advierte que las diferencias de pocos puntos entre niveles estan dentro de la variacion entre builds: reconstruir oQ2.7e-mtp con otras semillas de calibracion dio 76.0% y 73.1% frente al 72.0% publicado; solo oQ2e-mtp es claramente inferior.

Rendimiento medido en Mac Studio (M5 Ultra, 256 GB) con oMLX v0.8.6rc2, prompt de 8K y 1.024 tokens generados:

| Prompt | Peticiones en paralelo | Prefill tok/s | Salida tok/s | Tiempo total | Memoria pico |
|---|---|---|---|---|---|
| 8K | 1 | 4.568 | 107 | 9.6 s | 61.6 GB |
| 8K | 2 | 4.272 | 118 | 17.4 s | 64.7 GB |
| 8K | 4 | 4.260 | 173 | 23.7 s | 68.4 GB |
| 8K | 8 | 4.128 | 225 | 36.4 s | 75.0 GB |

## Requisitos de hardware

- VRAM/memoria: el checkpoint ocupa 58.5 GB en disco; la memoria pico medida es de 60.5 GB en evaluacion y de 61.6 GB con prompt de 8K y una peticion, subiendo a 75.0 GB con 8 peticiones en paralelo.
- Plataforma: exclusivamente Apple silicon (formato MLX safetensors). No hay versiones GGUF ni para CUDA en este repo.
- GPU recomendadas: Mac Studio con M5 Ultra y 256 GB de memoria unificada segun las mediciones del autor. Cualquier Mac con al menos ~64-80 GB de memoria unificada podria alojar el modelo, aunque no hay mediciones en otros equipos.
- Cabe en consumer GPU: no en el sentido habitual (RTX 4090 con 24 GB no es viable); si en Mac de gama alta con memoria unificada.
- Despliegue: oMLX v0.8.6rc2 (el cuantizador y runtime usado por el autor). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: prefill de 4.128-4.568 tok/s y salida de 107-225 tok/s segun paralelismo, en M5 Ultra de 256 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LiveCodeBench v6 | Licencia | Formato |
|---|---|---|---|---|---|
| oQ4e-mtp (este repo) | 100.162B logicos (4.667 bits/peso) | no disponible | 73.7% | mistral-5-ecosystem-open-weight-license | MLX safetensors, 58.5 GB |
| oQ2e-mtp | 100.162B logicos | no disponible | 69.1% | misma | MLX safetensors, 38.7 GB |
| oQ3e-mtp | 100.162B logicos | no disponible | 73.7% | misma | MLX safetensors, 50.0 GB |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 100.162B | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | safetensors sin cuantizar |

No hay datos en la informacion proporcionada sobre otros modelos comparables de terceros (mismo tamano o misma tarea). La comparativa se limita a los niveles oQ del mismo modelo base y al base sin cuantizar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion.
- Riesgo de alucinacion: no cuantificado en la model card; como en cualquier LLM, existe, especialmente en modo thinking con salidas largas (hasta 32.768 tokens).
- Limitaciones de contexto o idioma: la longitud de contexto no se indica; los 47 idiomas declarados provienen de metadatos y no de evaluaciones publicadas en este repo.
- Restricciones de licencia: mistral-5-ecosystem-open-weight-license (etiqueta "other"); hay que revisar LICENSE.md antes de uso comercial, ya que las condiciones no se detallan en la informacion.
- Exclusividad de plataforma: el formato MLX safetensors solo funciona en Apple silicon; no hay pesos GGUF ni CUDA en este repo.
- Variabilidad de la cuantizacion: la puntuacion depende de la semilla de calibracion; diferencias de pocos puntos entre niveles pueden ser ruido de build (se observaron 76.0% y 73.1% con otras semillas en oQ2.7e-mtp).
- El modelo base esta marcado como "Preview" y el recuento de parametros figura como no verificado por la plataforma; el autor indica que no se infiera tamano de pesos ni VRAM a partir de ese dato.
- Repo con muy poca traccion (47 descargas, 0 likes en el momento de la consulta), lo que reduce la validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VeryBoringDataCo/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Cuantizador oMLX: https://github.com/jundot/omlx
- Licencia: LICENSE.md dentro del repositorio
- Niveles alternativos oQ2e-mtp: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp
- Niveles alternativos oQ2.5e-mtp: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ2.5e-mtp
- Niveles alternativos oQ2.7e-mtp: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ2.7e-mtp
- Niveles alternativos oQ3e-mtp: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp
- Niveles alternativos oQ3.5e-mtp: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp
- Niveles alternativos oQ4e-mtp: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp
