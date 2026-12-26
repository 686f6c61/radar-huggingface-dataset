# VeryBoringDataCo/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp es una cuantizacion en formato MLX del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por VeryBoringDataCo el 20 de diciembre de 2026. Se trata de una version cuantizada a nivel oQ3e (oQ nivel 3 en modo enhanced, con matriz de importancia) generada con el cuantizador oMLX v0.8.6rc2, que conserva la cabeza de prediccion multi-token (MTP) y la torre de vision del modelo base. El checkpoint ocupa 50,0 GB en disco (46,548 GiB) y esta pensado para ejecutarse en hardware Apple Silicon mediante MLX.

El modelo base es un Mixture-of-Experts (MoE) de la familia Mistral Large 5, con 95B parametros totales y 7B activos por token, segun la nomenclatura del identificador (A7B). La cuantizacion mantiene 100,162B de pesos logicos distribuidos en formatos mixtos: 90,194B en 3 bits afines (grupo 64), 3,221B en MXFP4 (grupo 32), 4,997B en 8 bits afines (grupo 64) y 1,750B en BF16, con una media efectiva de 3,992 bits por peso. Incluye 1,670B de pesos de vision y 3,300B de la cabeza MTP.

Su relevancia reside en que permite ejecutar un MoE multimodal de ~95B en equipos de escritorio con memoria unificada, con un rendimiento medido de 73,7% en LiveCodeBench v6 y velocidades de 89-229 tokens/s segun el paralelismo, a cambio de una perdida de precision respecto al modelo original en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal; arquitectura del modelo base no detallada en la informacion disponible |
| Parametros totales | 95B en el modelo de lenguaje; 100,162B logicos en el checkpoint completo (95,192B LM + 1,670B vision + 3,300B cabeza MTP) |
| Parametros activos | 7B (segun el identificador A7B del modelo base) |
| Longitud de contexto | No disponible (el modelo card solo muestra pruebas con prompts de 8K y 16K) |
| Tipos de cuantizacion | oQ3e (3 bits afines grupo 64 con matriz de importancia, MXFP4 grupo 32, 8 bits afines grupo 64, BF16); media efectiva 3,992 bits/peso |
| Idiomas soportados | 50 idiomas, entre ellos en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (la misma que el modelo base) |
| Formato de pesos | Safetensors MLX (omlx), para Apple Silicon; cuantizaciones alternativas oQ2e a oQ4e disponibles |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura Mixture-of-Experts (MoE) de la serie Mistral Large 5 con 95B de parametros totales y 7B activos, segun la nomenclatura del identificador. Esta cuantizacion conserva la cabeza de prediccion multi-token (MTP), que permite proponer varios tokens futuros por paso para acelerar la decodificacion, y la torre de vision de 1,670B de parametros que habilita el pipeline image-text-to-text. El checkpoint usa una asignacion de precision heterogenea por tensor: el grueso de los pesos de expertos enrutados se almacena en 3 bits afines (grupo 64) y MXFP4 (grupo 32), mientras que las capas criticas quedan en 8 bits afines o BF16. El reparto por tensor esta registrado en `config.json`.

Esta version es una cuantizacion pura: solo modifica pesos, sin reentrenamiento ni ajuste adicional. Se genero con oMLX v0.8.6rc2, calibrando con el conjunto `oqe_code_multilingual` (128 muestras de 512 tokens, semilla por defecto) y grupo de cuantizacion de 64. El proceso es determinista: reconstruir el nivel oQ2.7e-mtp con las mismas configuraciones produjo pesos identicos bit a bit. La evaluacion del autor indica que la puntuacion en LiveCodeBench v6 varia varios puntos segun la semilla de calibracion (de 72,0% a 76,6% en reconstrucciones de oQ2.7e-mtp), por lo que las diferencias de hasta unos puntos entre niveles deben interpretarse como ruido de construccion. El autor no ofrece niveles superiores a oQ4 para este modelo porque el lanzamiento base ya almacena los pesos de expertos enrutados en MXFP4 (4 bits).

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline conversational).
- Comprension de imagenes y texto combinados (image-text-to-text) gracias a la torre de vision incluida.
- Generacion de codigo, con 73,7% en LiveCodeBench v6 mediante ejecucion de tests publicos y ocultos.
- Modo de razonamiento (thinking) activado en la evaluacion; la model card no detalla el mecanismo.
- Decodificacion especulativa mediante la cabeza MTP conservada.
- Multilingue en 50 idiomas, con enfasis en ingles, chino, arabe, coreano, japones, hindi y lenguas europeas, entre otros.
- Adecuado para tareas de agentes y razonamiento multi-paso implicitamente (generacion de codigo con thinking), aunque la model card no documenta tool calling ni function calling.
- No se documenta soporte de audio ni de otras modalidades distintas de imagen y texto.

## Casos de uso

- Asistencia de programacion local: con 3,992 bits/peso y 50 GB de disco, el modelo se ejecuta en un Mac Studio y puede generar codigo en modo thinking, validado contra tests, como en la evaluacion de LiveCodeBench v6.
- Analisis de capturas de pantalla y documentos: el pipeline image-text-to-text permite describir imagenes, extraer informacion de capturas o revisar interfaces de usuario dentro de un flujo de trabajo local.
- Generacion de codigo en CI/CD y revision de pull requests: el modo thinking y la buena puntuacion en LiveCodeBench permiten proponer parches y tests que se ejecutan de forma automatica en un entorno Apple Silicon.
- Chatbot multilingue para equipos distribuidos: los 50 idiomas soportados permiten atender conversaciones en espanol, aleman, chino, arabe o hindi sin modelos adicionales.
- Perfilado de aplicaciones Python/JavaScript locales: con 32.768 tokens de salida maximos observados en evaluacion, puede reescribir modulos completos y explicar cambios.
- Prototipado rapido de aplicaciones MoE en investigacion: la cuantizacion es reproducible (identica bit a bit en reconstrucciones) y permite comparar el efecto de cada nivel de bits sobre tareas de codigo reales.
- Documentacion tecnica automatizada: combinar descripcion de diagramas (vision) con generacion de texto en varios idiomas, a traves de la API MLX en Python.

## Benchmarks y rendimiento

| Metrica | oQ2e-mtp | oQ2.5e-mtp | oQ2.7e-mtp | oQ3e-mtp (este repo) | oQ3.5e-mtp | oQ4e-mtp |
|---|---|---|---|---|---|---|
| Tamano en disco | 38,7 GB | 42,4 GB | 44,0 GB | 50,0 GB | 52,4 GB | 58,5 GB |
| LiveCodeBench v6 | 69,1% | 72,6% | 72,0% | 73,7% | 72,6% | 73,7% |
| Tiempo por ejecucion (min) | 184 | 162 | 159 | 152 | 151 | 152 |
| Memoria pico | 45,0 GB | 48,0 GB | 49,4 GB | 55,2 GB | 55,1 GB | 60,5 GB |
| Respuestas sin terminar (de 175) | 46 | 35 | 35 | 35 | 39 | 35 |
| Tokens generados | 2.603.539 | 2.278.574 | 2.209.259 | 2.222.377 | 2.265.703 | 2.121.184 |

Evaluacion de LiveCodeBench v6 (175 problemas, thinking activado, muestreo determinista, 32.768 tokens de salida maximos, 4 peticiones en paralelo, servido por oMLX). Es una ejecucion local con arnes independiente, no una entrada oficial de leaderboard. Tres ejecuciones de oQ3e-mtp dieron 73,7%, 73,7% y 73,1%.

Rendimiento medido en Mac Studio (M5 Ultra, 256 GB) con oMLX v0.8.6rc2, generando 1.024 tokens:

| Prompt | Peticiones en paralelo | Prefill tok/s | Output tok/s | Tiempo de pared | Memoria pico |
|---|---|---|---|---|---|
| 8K | 1 | 4.396 | 104 | 9,9 s | 54,9 GB |
| 8K | 2 | 3.995 | 119 | 17,2 s | 57,2 GB |
| 8K | 4 | 3.979 | 175 | 23,4 s | 60,4 GB |
| 8K | 8 | 3.910 | 229 | 35,8 s | 67,3 GB |
| 16K | 1 | 4.408 | 89 | 11,5 s | 53,7 GB |

## Requisitos de hardware

- VRAM (memoria unificada) estimada: 53,7-67,3 GB segun longitud de prompt y paralelismo en las pruebas del autor; con 8 peticiones simultaneas y prompt de 8K se alcanzan 67,3 GB pico.
- GPU recomendadas: Apple Silicon con memoria unificada elevada (Mac Studio M5 Ultra con 256 GB en las pruebas); no hay datos para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no es directamente usable en tarjetas NVIDIA de consumo, porque los pesos estan en formato MLX y requieren memoria unificada de al menos ~55-70 GB; un Mac con 64 GB estaria en el limite.
- Opciones de despliegue: oMLX (servidor y API) v0.8.6rc2, el runtime MLX de Apple y Python; llama.cpp, Ollama, vLLM y TGI no estan documentados para este checkpoint.
- Latencia y throughput: 104-229 tokens/s de salida segun paralelismo (prompt 8K); 89 tokens/s con prompt 16K y 1 peticion; prefill entre 3.910 y 4.408 tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp | 95B totales, 7B activos | No disponible | 73,7% LiveCodeBench v6 | mistral-5-ecosystem-open-weight-license | MLX safetensors (50 GB) |
| NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales, 7B activos | No disponible | No disponible | mistral-5-ecosystem-open-weight-license | Safetensors (BF16/MXFP4) |
| oQ4e-mtp (misma serie) | 95B totales, 7B activos | No disponible | 73,7% LiveCodeBench v6 | misma licencia | MLX safetensors (58,5 GB) |
| oQ2e-mtp (misma serie) | 95B totales, 7B activos | No disponible | 69,1% LiveCodeBench v6 | misma licencia | MLX safetensors (38,7 GB) |

No hay datos en la informacion disponible para comparar con modelos de otros autores (mismo tamano o misma tarea); la unica comparativa documentada es frente a otros niveles de cuantizacion del mismo base model.

## Limitaciones y advertencias

- Las diferencias de hasta varios puntos en LiveCodeBench entre niveles oQ estan dentro de la variacion por semilla de calibracion (72,0% a 76,6% en reconstrucciones de oQ2.7e-mtp), por lo que las cifras son orientativas.
- La cuantizacion a 3,992 bits/peso media implica perdida de precision respecto al modelo BF16; no se han publicado evaluaciones de seguridad, alucinacion ni de tareas fuera de codigo.
- Requiere Apple Silicon con memoria unificada alta: el pico medido es de 53,7-67,3 GB, por lo que un Mac de 64 GB apenas puede ejecutar 1 peticion.
- No hay informacion sobre longitud de contexto nativa ni sobre soporte de tool calling, function calling o agentes multi-paso.
- La licencia mistral-5-ecosystem-open-weight-license impone condiciones especificas (consultar `LICENSE.md` del repo); no es una licencia permisiva tipo Apache/MIT.
- Los datos de velocidad pertenecen a oMLX en Mac Studio M5 Ultra; no se ha verificado su rendimiento en otros Mac ni en MLX vanilla.
- El modelo esta marcado como Preview y el checkpoint tiene pocas descargas (103) y 1 like: no es una version estable.
- El modo thinking puede consumir hasta 32.768 tokens de salida; los cortes al llegar a ese limite cuentan como fallo en la evaluacion (35 de 175).
- El repo no desglosa con detalle los sesgos del modelo base, por lo que deben considerarse desconocidos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VeryBoringDataCo/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Cuantizador oMLX: https://github.com/jundot/omlx
- Licencia: https://huggingface.co/VeryBoringDataCo/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp/blob/main/LICENSE.md
- Nivel oQ2e-mtp: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp
- Nivel oQ2.5e-mtp: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ2.5e-mtp
- Nivel oQ2.7e-mtp: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ2.7e-mtp
- Nivel oQ3.5e-mtp: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp
- Nivel oQ4e-mtp: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp
