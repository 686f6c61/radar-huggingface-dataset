# VeryBoringDataCo/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp es una cuantizacion MLX del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por VeryBoringDataCo y generada con el cuantizador de precision mixta oMLX en nivel oQ3e (nivel 3, variante enhanced con matriz de importancia). El modelo conserva la cabeza de prediccion multi-token (MTP) y la torre de vision del modelo original, por lo que mantiene el pipeline image-text-to-text y las capacidades multimodales del base. El checkpoint ocupa 50,0 GB en disco (46,548 GiB) y esta pensado para ejecutarse en Apple silicon mediante MLX.

El modelo base es un Mixture-of-Experts de 95,192B parametros en el lenguaje, con 3,300B adicionales en la cabeza MTP y 1,670B en la torre de vision, lo que da un total logico de 100,162B parametros. La nomenclatura A7B indica aproximadamente 7B parametros activos por token. La cuantizacion reduce el peso efectivo a 3,992 bits por parametro de media, con un 90,048% de los pesos almacenados en 3 bits afines con grupo 64.

Su relevancia practica radica en que permite ejecutar un MoE de ~100B parametros totales en un equipo Apple con 64 GB o mas de memoria unificada, manteniendo el 73,7% en LiveCodeBench v6, un resultado identico al de la cuantizacion oQ4e (58,5 GB) y solo 1,1 puntos por debajo de la variante de mayor calidad medida. Ademas, el modelo cubre 46 idiomas y acepta entrada de imagen y texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (base mistral_large5) con cabeza MTP y torre de vision |
| Parametros totales | 100,162B logicos (95,192B lenguaje + 3,300B MTP + 1,670B vision) |
| Parametros activos | ~7B (segun nomenclatura A7B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ3e (precision mixta: 3-bit afin grupo 64, MXFP4 grupo 32, 8-bit afin grupo 64, BF16); media efectiva 3,992 bits/peso |
| Idiomas soportados | 46 (en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or) |
| Licencia | mistral-5-ecosystem-open-weight-license (misma que el modelo base) |
| Formato de pesos | MLX safetensors (Apple silicon) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion pura de pesos: no hay fine-tuning ni modificacion del modelo base. La arquitectura subyacente es un Mixture-of-Experts de tipo mistral_large5 con 95,192B parametros en el modelo de lenguaje, de los cuales aproximadamente 7B se activan por token. Se anaden una cabeza de prediccion multi-token (MTP) de 3,300B parametros, orientada a decodificacion especulativa, y una torre de vision de 1,670B parametros que habilita el procesamiento image-text-to-text.

La cuantizacion se realizo con oMLX v0.8.6rc2 en modo oQ3e (enhanced), que emplea una matriz de importancia para asignar mayor precision a los pesos mas sensibles. La calibracion uso el conjunto integrado oqe_code_multilingual, con 128 muestras de 512 tokens y semilla por defecto, y tamano de grupo 64. La distribucion resultante es: 90,048% de los pesos en 3 bits afines (grupo 64), 3,216% en MXFP4 (grupo 32), 4,989% en 8 bits afines (grupo 64) y 1,747% en BF16. La asignacion de bits por tensor queda registrada en config.json. El proceso es determinista: reconstruir el nivel oQ2.7e-mtp con los mismos ajustes produjo pesos identicos bit a bit. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno en 46 idiomas.
- Razonamiento con modo thinking activable (etiquetas think).
- Generacion y resolucion de codigo: el modelo obtiene 73,7% en LiveCodeBench v6 ejecutando los programas generados contra tests publicos y ocultos.
- Procesamiento multimodal image-text-to-text gracias a la torre de vision incluida.
- Prediccion multi-token (MTP) para acelerar la decodificacion mediante especulacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente de codigo local en Apple silicon: con 50 GB en disco y 55,2 GB de memoria pico en inferencia, el modelo cabe en un Mac Studio de 64 GB o superior y resuelve problemas de programacion competitiva con un 73,7% de acierto en LiveCodeBench v6, lo que lo hace apto para revision de codigo y generacion de pruebas sin depender de la nube.
- Analisis de documentos con imagenes: la torre de vision permite procesar capturas de pantalla, diagramas o formularios junto con texto, por ejemplo para extraer informacion estructurada de facturas o tickets en un flujo local.
- Atencion al cliente multilingue: los 46 idiomas soportados permiten atender consultas en espanol, ingles, arabe, hindi o tailandes con un unico despliegue, manteniendo la conversacion en el idioma del usuario.
- Generacion de codigo en pipelines de CI/CD: el modo thinking y la cabeza MTP permiten ejecutar tareas de generacion y verificacion de codigo con latencia controlada; en un Mac Studio M5 Ultra con prompts de 8K y 4 peticiones en paralelo se miden 175 tok/s de salida.
- Servicio de inferencia por lotes en estacion de trabajo: con 8 peticiones paralelas a 8K de prompt se alcanzan 229 tok/s de salida con 67,3 GB de memoria pico, adecuado para procesar lotes de evaluaciones o resumenes documentales.
- Prototipado de agentes multimodales: la combinacion de vision, MTP y modo thinking permite experimentar con agentes que razonan sobre imagenes y texto antes de desplegar en infraestructura mayor.
- Traduccion y localizacion automatica: la cobertura de 46 idiomas, incluidos varios de bajos recursos como nepalí, urdu u oriya, permite construir flujos de traduccion tecnica con un solo modelo.

## Benchmarks y rendimiento

Evaluacion local con LiveCodeBench v6 (175 problemas), thinking activado, muestreo determinista, 32.768 tokens maximos de salida, 4 peticiones en paralelo y servido con oMLX. Mediana de tres ejecuciones; una respuesta que alcanza el limite de tokens sin terminar cuenta como fallo.

| Nivel | Tamano | LiveCodeBench v6 | Cortados por limite | Minutos por ejecucion | Memoria pico | Tokens de salida |
|---|---|---|---|---|---|---|
| oQ2e-mtp | 38,7 GB | 69,1% | 46 de 175 | 184 | 45,0 GB | 2.603.539 |
| oQ2.5e-mtp | 42,4 GB | 72,6% | 35 de 175 | 162 | 48,0 GB | 2.278.574 |
| oQ2.7e-mtp | 44,0 GB | 72,0% | 35 de 175 | 159 | 49,4 GB | 2.209.259 |
| oQ3e-mtp (este repo) | 50,0 GB | 73,7% | 35 de 175 | 152 | 55,2 GB | 2.222.377 |
| oQ3.5e-mtp | 52,4 GB | 72,6% | 39 de 175 | 151 | 55,1 GB | 2.265.703 |
| oQ4e-mtp | 58,5 GB | 73,7% | 35 de 175 | 152 | 60,5 GB | 2.121.184 |

Las tres ejecuciones de este repositorio dieron 73,7%, 73,7% y 73,1%. El autor advierte que diferencias de pocos puntos entre niveles estan dentro de la variacion entre builds: reconstruir oQ2.7e-mtp con otras semillas de calibracion produjo 76,0% y 73,1% frente al 72,0% de la build por defecto. Solo oQ2e-mtp queda claramente por debajo.

Rendimiento medido en un Mac Studio (M5 Ultra, 256 GB) con oMLX v0.8.6rc2, prompts de 8K y 16K con generacion de 1.024 tokens:

| Prompt | Peticiones en paralelo | Prefill tok/s | Salida tok/s | Tiempo total | Memoria pico |
|---|---|---|---|---|---|
| 8K | 1 | 4.396 | 104 | 9,9 s | 54,9 GB |
| 8K | 2 | 3.995 | 119 | 17,2 s | 57,2 GB |
| 8K | 4 | 3.979 | 175 | 23,4 s | 60,4 GB |
| 8K | 8 | 3.910 | 229 | 35,8 s | 67,3 GB |
| 16K | 1 | 4.408 | 89 | 11,5 s | 53,7 GB |
| 16K | 2 | 4,12 (valor truncado en la informacion disponible) | no disponible | no disponible | no disponible |

## Requisitos de hardware

- Memoria unificada: 55,2 GB de pico en la evaluacion de LiveCodeBench con 4 peticiones en paralelo; 53,7 a 54,9 GB con una sola peticion; hasta 67,3 GB con 8 peticiones concurrentes de 8K. Se recomienda un equipo con 64 GB o mas, y 96 GB o 128 GB para concurrencia alta.
- GPU recomendadas: Apple silicon con MLX (Mac Studio M5 Ultra, 256 GB, es la plataforma de las mediciones). No hay datos de ejecucion en GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada de 64 GB o superior; no hay datos para GPU de consumo NVIDIA.
- Opciones de despliegue: MLX y oMLX (libreria declarada en el repo). No se ha publicado compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: prefill de 3.910 a 4.408 tok/s; salida de 89 a 229 tok/s segun longitud de prompt y concurrencia (8K: 104 tok/s con 1 peticion, 229 tok/s con 8; 16K: 89 tok/s con 1 peticion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LiveCodeBench v6 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp (este repo) | 100,162B logicos, ~7B activos | no disponible | 73,7% | mistral-5-ecosystem-open-weight-license | MLX safetensors, 50,0 GB |
| NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp | 100,162B logicos, ~7B activos | no disponible | 69,1% | mistral-5-ecosystem-open-weight-license | MLX safetensors, 38,7 GB |
| NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp | 100,162B logicos, ~7B activos | no disponible | 73,7% | mistral-5-ecosystem-open-weight-license | MLX safetensors, 58,5 GB |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 100,162B logicos, ~7B activos | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | safetensors sin cuantizar |

No se dispone de datos de benchmarks ni de especificaciones de contexto para modelos comparables de otros proveedores en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia mistral-5-ecosystem-open-weight-license es de tipo "other" y no equivale a una licencia permisiva; es necesario revisar LICENSE.md antes de cualquier uso comercial.
- El checkpoint esta en formato MLX y solo es ejecutable en Apple silicon; no hay pesos GGUF ni safetensors estandar para otras plataformas.
- La cuantizacion a 3,992 bits/peso puede degradar tareas distintas de las evaluadas; la unica evaluacion publicada es LiveCodeBench v6.
- La puntuacion en LiveCodeBench v6 es sensible a la semilla de calibracion: se observaron variaciones de hasta 4 puntos entre builds del mismo nivel, por lo que diferencias pequenas entre niveles no son concluyentes.
- El modelo base ya almacena los pesos de expertos enrutados en MXFP4, lo que limita la precision maxima alcanzable en esos tensores.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; se recomienda validar en produccion.
- La longitud de contexto no esta documentada en la ficha; las mediciones solo cubren prompts de 8K y 16K.
- El pipeline image-text-to-text depende de la torre de vision incluida (1,670B parametros, 3,339 GB); desactivarla reduce el uso de memoria.
- No hay informacion sobre soporte de tool calling ni de agentes; no debe asumirse en produccion sin verificacion.
- El recuento de parametros del repo figura como no verificado por Hugging Face; los datos de la model card son la unica fuente disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VeryBoringDataCo/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Cuantizador oMLX: https://github.com/jundot/omlx
- Licencia: https://huggingface.co/VeryBoringDataCo/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp/blob/main/LICENSE.md
- Variante oQ2e-mtp: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp
- Variante oQ2.5e-mtp: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ2.5e-mtp
- Variante oQ2.7e-mtp: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ2.7e-mtp
- Variante oQ3.5e-mtp: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp
- Variante oQ4e-mtp: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp
