# Odins0n/NemoChonk-Flash-422B-A24B-Preview-oQ3e-mtp

## Resumen

NemoChonk-Flash-422B-A24B-Preview-oQ3e-mtp es una cuantizacion mixta de 3 bits en formato MLX del modelo Mistral NemoChonk-Flash-422B-A24B-Preview (Mistral 5 Flash Preview), publicada por el usuario Odins0n. El objetivo es hacer viable en un unico Mac de 256 GB un modelo de 422.000 millones de parametros con vision, tool calling y hasta 1 millon de tokens de contexto. La cuantizacion la realiza la herramienta oQ (oMLX) y conserva tanto el codificador de vision como la cabeza de prediccion multi-token (MTP).

El modelo base es un Mixture-of-Experts de Mistral con 422B parametros totales y 24B activos (segun el nombre del checkpoint), disenado para cargas de razonamiento, codigo y agentes. La version cuantizada ocupa 204,8 GB en disco (190,8 GiB) y unos 215 GB en memoria una vez cargada, con una precision media de 3,763 bits por peso. Segun el autor, alcanza entre 49 y 72 tok/s en un M5 Ultra con MTP activado, y ha procesado prompts de hasta 999.000 tokens sin perder hechos ocultos.

Es relevante ahora porque demuestra que un modelo frontier de clase 400B puede ejecutarse localmente en hardware Apple Silicon de gama alta sin GPU dedicada, algo impensable hace unos meses. La contrapartida es que se trata de una cuantizacion agresiva (3 bits en los expertos enrutados), con perdida de calidad esperable frente al original y dependiente de un runtime especifico (oMLX).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, con cabeza MTP y codificador de vision (etiqueta mistral_large5) |
| Parametros totales | 422B (435,472B en pesos logicos tras cuantizacion, segun desglose del autor) |
| Parametros activos | 24B (segun nombre del checkpoint) |
| Longitud de contexto | Hasta 1.000.000 de tokens (999k probados) |
| Tipos de cuantizacion | 3-bit mixta (oQ3e): expertos enrutados en 3-bit afine grupo 64; expertos enrutados de la cabeza MTP en MXFP4 grupo 32; proyecciones de atencion, expertos compartidos, capas densas, embeddings y cabeza de salida en 8-bit; codificador de vision y resto en BF16/FP32 |
| Idiomas soportados | no disponible (la model card no los enumera) |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" de Mistral) |
| Formato de pesos | MLX safetensors, mixed-precision, 3-bit |
| Tamano del repo | 204,9 GB (190,8 GiB de almacenamiento de tensores) |
| Memoria en carga | Aproximadamente 215 GB |
| Precision media | 3,763 bits/peso |
| Runtime | oMLX v0.8.7 (Mistral 5 soportado desde v0.8.6) |
| Modelo base | mistralai/NemoChonk-Flash-422B-A24B-Preview |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de Mistral con 422B parametros totales y 24B activos, perteneciente a la familia Mistral 5 (etiqueta mistral_large5). Incluye un codificador de vision que lo habilita para tareas image-text-to-text, y una cabeza de multi-token prediction (MTP) que acelera la decodificacion especulativa. La cuantizacion oQ3e realizada por Odins0n aplica precision mixta guiada por una matriz de importancia construida a partir de 128 muestras de codigo y multilingues que activaron el 98,6% de los expertos. Los expertos enrutados (93,2% de los pesos) se reducen a 3 bits afine con grupo 64, mientras que las partes mas sensibles (proyecciones de atencion cuantizadas, expertos compartidos, capas MLP densas, embeddings y cabeza de salida) se mantienen en 8 bits. El codificador de vision y los pesos restantes quedan sin cuantizar, casi todos en BF16. Los expertos enrutados de la cabeza MTP se conservan en el formato nativo MXFP4 de Mistral.

No se dispone de detalles sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, si hubo RLHF/DPO) en la informacion proporcionada. La model card del cuantizador solo documenta el proceso de cuantizacion y remite a la model card de Mistral para los datos de entrenamiento y benchmarks del modelo original.

## Capacidades

- Generacion de texto y razonamiento con modo de esfuerzo configurable (reasoning_effort: high por defecto, low para tareas rapidas, max para las mas dificiles).
- Generacion de codigo, con pruebas informales del autor que resuelven 6 de 6 tareas de programacion (cinco de un solo prompt y una de correccion de bug agentica con herramientas).
- Vision: pipeline image-text-to-text, con codificador de vision incluido sin cuantizar; el autor verifico descripcion de imagenes sencilla.
- Tool calling y function calling, incluido tool calling en paralelo.
- Soporte de agentes y razonamiento multi-paso, con modo de razonamiento que consume tokens dentro de max_tokens.
- Salida JSON estricta.
- Traduccion y capacidades multilingues (segun pruebas informales del autor; la lista de idiomas no esta publicada).
- Contexto muy largo: hasta 1M tokens, con recuperacion correcta de hechos ocultos en pruebas hasta 999k.
- Decodificacion especulativa mediante cabeza MTP (activable en oMLX).
- API compatible con OpenAI a traves de oMLX.

## Casos de uso

- Agentes de codigo locales en Mac: con 1M de contexto y tool calling, el modelo puede ejecutar sesiones agenticas largas (refactorizaciones, correccion de bugs con herramientas) sin salir del equipo. El autor recomienda auto-compactacion al 40% de la ventana (unos 400k tokens) para mantener velocidades de 36 tok/s o superiores.
- Analisis de repositorios completos: la ventana de 1M tokens permite cargar codebases extensos y hacer preguntas transversales, con recuperacion fiable de hechos segun las pruebas del autor hasta 999k tokens.
- Asistente de programacion en produccion: la salida JSON estricta y el tool calling en paralelo lo hacen adecuado para integrarse en pipelines de CI/CD o en IDE con API compatible OpenAI, aunque la velocidad (49-72 tok/s) limita su uso interactivo frente a modelos mas pequenos.
- Procesamiento de documentos e imagenes: el pipeline image-text-to-text con codificador de vision sin cuantizar permite describir imagenes, extraer informacion de capturas o documentos escaneados y combinarlo con razonamiento de contexto largo.
- Razonamiento profundo offline: el modo reasoning_effort max con hasta 65.536 tokens de salida sirve para problemas matematicos o de planificacion que requieren cadenas de razonamiento extensas, sin depender de APIs externas.
- Traduccion y tareas multilingues: segun las pruebas del autor, la traduccion funciona correctamente; util para procesar contenido multilingue en local con privacidad de datos.
- Prototipado de investigacion en Apple Silicon: permite experimentar con un modelo de clase 400B en un solo equipo, util para evaluar tecnicas de cuantizacion, MTP o contextos largos sin infraestructura de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta cuantizacion. El autor indica explicitamente que sus comprobaciones (6/6 tareas de codigo, JSON estricto, tool calling paralelo, traduccion, descripcion de imagen) son pruebas informales y no un benchmark, y que no se ejecutaron contra el modelo original. Para resultados del modelo sin cuantizar remite a la model card de Mistral.

Rendimiento medido por el autor en un M5 Ultra de 256 GB con oMLX 0.8.7 y MTP activado:

| Escenario | Velocidad |
|---|---|
| Prosa | 49 tok/s |
| Codigo | 62 tok/s |
| Texto muy repetitivo | 72 tok/s |
| Cuatro peticiones simultaneas | 88 tok/s combinados |

| Contexto | Tokens anadidos | Tiempo hasta primer token | Velocidad de generacion |
|---|---|---|---|
| 50k | 50k | 30 s | 50 tok/s |
| 100k | 50k | 32 s | 46 tok/s |
| 200k | 100k | 66 s | 41 tok/s |
| 400k | 200k | 142 s | 36 tok/s |
| 699k | 299k | 251 s | 33 tok/s |
| 999k | 300k | 306 s | 23 tok/s |

Nota: cada prompt extendia el anterior, por lo que oMLX reutilizaba la parte en cache; un prompt en frio del mismo tamano tarda mas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 215 GB en carga; descarga de 204,8 GB (190,8 GiB).
- Hardware objetivo: Mac con Apple Silicon y 256 GB de memoria unificada (probado en M5 Ultra). No es viable en GPUs consumer de 24 GB ni en Mac de 128 GB.
- Ajuste del sistema: es necesario elevar el limite de memoria wired de la GPU con `sudo sysctl iogpu.wired_limit_mb=249036` (se reinicia al reiniciar el equipo).
- Margen de memoria: en las pruebas quedaba al menos un 10% de memoria libre, sin swapping y sin otros modelos cargados.
- Despliegue: exclusivamente oMLX v0.8.7 o superior (soporte de Mistral 5 desde v0.8.6), con API compatible OpenAI en localhost:8000. No hay soporte documentado para llama.cpp, vLLM, Ollama ni TGI en esta cuantizacion MLX.
- Latencia y throughput: 49-72 tok/s en generacion; tiempo hasta primer token de 30 s para 50k tokens y 306 s para 999k tokens (con cache parcial).
- Alternativa con mas memoria: la version oQ4e (mlx-community) ocupa 38 GB mas y conserva los expertos en MXFP4 nativo, con calidad mas cercana al original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-oQ3e-mtp (este) | 422B totales / 24B activos | 1M tokens | MLX 3-bit mixta, 204,8 GB | mistral-5-ecosystem-open-weight-license | Hugging Face, solo oMLX en Apple Silicon |
| NemoChonk-Flash-422B-A24B-Preview-oQ4e-mtp | 422B totales / 24B activos | 1M tokens | MLX 4-bit mixta (expertos MXFP4), 38 GB mas | mistral-5-ecosystem-open-weight-license | Hugging Face (mlx-community), solo oMLX |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (original) | 422B totales / 24B activos | 1M tokens | Pesos sin cuantizar (BF16/MXFP4) | mistral-5-ecosystem-open-weight-license | Hugging Face, requiere infraestructura de datacenter |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada; el autor indica que oQ4e deberia quedar mas cerca del original y que en 3 bits cabe esperar cierta perdida de calidad.

## Limitaciones y advertencias

- Perdida de calidad esperable por la cuantizacion a 3 bits en los expertos enrutados (93% de los pesos); el autor lo advierte explicitamente y no hay benchmarks que cuantifiquen la degradacion.
- Las pruebas de calidad son informales (6 tareas de codigo, JSON, tool calling, traduccion, descripcion de imagen) y no se ejecutaron contra el modelo original.
- Dependencia de un runtime concreto: requiere oMLX v0.8.7 o superior; no hay soporte documentado en llama.cpp, vLLM, Ollama o TGI.
- Requisitos de memoria extremos: 256 GB de memoria unificada en Apple Silicon; inviable en GPUs consumer o Mac de menor capacidad.
- El ajuste `iogpu.wired_limit_mb` deja poca memoria para el resto del sistema; el autor recomienda bajarlo si el Mac se vuelve inestable y cerrar aplicaciones pesadas antes de prompts muy largos.
- El modo de razonamiento consume tokens dentro de max_tokens; con limites bajos el modelo puede cortarse antes de responder (se recomienda 65.536).
- Los tiempos hasta primer token en prompts muy largos son elevados (306 s para 999k tokens en las pruebas), y en frio son mayores.
- Lista de idiomas soportados no publicada; la cobertura multilingue solo esta respaldada por pruebas informales.
- Licencia mistral-5-ecosystem-open-weight-license: es una licencia "other" de Mistral cuyos terminos concretos no se detallan en la informacion disponible; deben revisarse antes de uso comercial.
- Riesgo de alucinacion y sesgos: no hay informacion especifica para esta cuantizacion; son riesgos generales de los LLM de este tamano.
- El recuento de parametros de la model card no esta verificado por la plataforma; el tamano de pesos y la VRAM se basan en los datos declarados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Odins0n/NemoChonk-Flash-422B-A24B-Preview-oQ3e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Benchmarks del modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview#benchmarks
- Version oQ4e: https://huggingface.co/mlx-community/NemoChonk-Flash-422B-A24B-Preview-oQ4e-mtp
- Herramienta oQ / oMLX (repositorio): https://github.com/jundot/omlx
- Releases de oMLX: https://github.com/jundot/omlx/releases
