# NukeTorch/Qwen4-35B-A3B-4bit

## Resumen

NukeTorch/Qwen4-35B-A3B-4bit es un paquete de inferencia local para macOS en Apple Silicon que combina los pesos del modelo Qwen4 35B A3B (en cuantizacion oQ4e de MLX) con un motor propio escrito en C++ y Metal, un servidor compatible con las API de OpenAI y Anthropic, y un modelo draft entrenado por NukeTorch para decodificacion especulativa. El modelo subyacente es un transformer de tipo Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos, de ahi la denominacion A3B, desarrollado por el equipo Qwen.

El problema que resuelve es la ejecucion de modelos de razonamiento y codigo de gran tamano en un Mac sin GPU dedicada, con velocidades declaradas de 258 a 450 tokens por segundo en un M5 Max con 64 GB de memoria unificada (media de 356,1 tok/s sobre 40 tareas de codigo). Segun la model card, el servidor expone tool calling, streaming, peticiones concurrentes, entrada de imagenes y un contexto de hasta 1M de tokens limitado por la memoria disponible.

Su relevancia actual es acotada: no es un modelo nuevo ni un fine-tune de pesos, sino un runtime propietario con licencia restrictiva (gratuita solo para uso personal, educativo y organizaciones de menos de 10 millones de dolares de ingresos y 250 empleados). El repositorio de Hugging Face no contiene pesos (tamano 0,0 GB) y registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Qwen4 35B A3B); motor de inferencia propio en C++ y Metal con decodificacion especulativa |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | Hasta 1.000.000 de tokens (limitado por la memoria del equipo; configurable con `--max-context`) |
| Tipos de cuantizacion | 4 bits, formato oQ4e de MLX (pesos base `mlx-community/Qwen4-35B-A3B-oQ4e-mtp`) |
| Idiomas soportados | No disponible |
| Licencia | `nuketorch-qwen4-edition-1.0` (motor); Apache 2.0 (servidor, libreria cliente y modelo draft); Apache 2.0 (pesos Qwen4, no incluidos en la descarga) |
| Formato de pesos | Pesos MLX descargados por separado desde `mlx-community/Qwen4-35B-A3B-oQ4e-mtp`; el paquete distribuido es un archivo `.tar.gz` con binarios y modelo draft |

## Arquitectura y entrenamiento

El modelo base es Qwen4 35B A3B, un transformer con capas de mezcla de expertos: de los 35.000 millones de parametros totales solo se activan 3.000 millones por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. El checkpoint utilizado esta cuantizado a 4 bits en formato oQ4e de MLX, una representacion pensada para memoria unificada de Apple Silicon.

NukeTorch no entrena el modelo principal: segun la model card, utiliza unicamente los pesos del equipo Qwen y anade un modelo draft propio, entrenado a partir de `incoai/Qwen4-35B-A3B-DFlash2` (Apache 2.0), para decodificacion especulativa. El motor de ejecucion, escrito en C++ y Metal, implementa una arquitectura nueva orientada a Apple Silicon, con reutilizacion de prefijos en conversaciones largas ("recuerda prompts anteriores"), procesamiento de multiples peticiones simultaneas mediante lanes (8 por defecto, configurable) y niveles de esfuerzo de razonamiento (`reasoning_effort`: xhigh, high, low, off). La model card no publica numero de tokens de entrenamiento, composicion del dataset ni detalles de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (`reasoning_effort` xhigh, high, low, off; por defecto high).
- Generacion y correccion de codigo, con benchmarks propios sobre 40 tareas de programacion.
- Entrada de imagenes (pipeline `image-text-to-text`): PNG, JPEG y WebP, hasta 8 imagenes por peticion.
- Tool calling y function calling, con streaming y peticiones concurrentes.
- Integracion con agentes de codigo: compatible con Claude Code (API Anthropic en `/v1/messages`) y OpenCode (API compatible con OpenAI).
- API OpenAI: `/v1/chat/completions`, `/v1/completions`, `/v1/responses`, `/v1/models`.
- Contexto largo de hasta 1M de tokens, sujeto a la memoria disponible y al parametro `--max-context`.
- Muestreo por defecto recomendado por Qwen para modo thinking: temperature 1.0, top_p 0.95, top_k 20.
- Ejecucion completamente local y privada en el Mac del usuario.

## Casos de uso

- Asistente de codigo en local para desarrolladores en Mac: el servidor expone una API compatible con OpenAI y Anthropic, de modo que herramientas como Claude Code o OpenCode pueden apuntar a `http://127.0.0.1:8080` sin enviar codigo a la nube; adecuado por su privacidad y por las velocidades declaradas de 311 a 417 tok/s en tareas de codigo.
- Correccion y refactorizacion de codigo en un repositorio existente: con 1M de tokens de contexto y reutilizacion de prefijos, el modelo puede mantener archivos completos y conversaciones largas sin reprocesar el prompt en cada turno.
- Agente autonomo con herramientas (tool calling): las 8 lanes por defecto permiten atender varias peticiones simultaneas, util en bucles de agente que lanzan busquedas, ejecuciones de tests y ediciones de ficheros.
- Analisis de capturas y diagramas tecnicos: la entrada de imagenes via API OpenAI permite pasar hasta 8 imagenes por peticion, por ejemplo capturas de errores, diagramas de arquitectura o esquemas de UI para generar codigo asociado.
- Prototipado de aplicaciones con API OpenAI sin coste de tokens: util para equipos pequenos o entornos educativos que quieran desarrollar contra el esquema de OpenAI con un backend local.
- Evaluacion comparativa de runtimes en Apple Silicon: el paquete incluye un informe de benchmark con 40 prompts y comparativa frente a Splash 1.9.1 y oMLX 0.8.8, util para decidir el motor de inferencia en un M5 Max o M4 Max.
- Procesamiento de documentos largos con preguntas y respuestas: el contexto de hasta 1M de tokens permite cargar manuales o bases de codigo extensas, siempre que el equipo tenga memoria suficiente (48 GB minimo recomendado).

## Benchmarks y rendimiento

La model card publica un benchmark propio de velocidad (no de calidad) sobre 40 tareas de codigo en un M5 Max de 40 nucleos de GPU y 64 GB, un usuario, thinking activado, temperature 1.0, tres ejecuciones:

| Media de tokens por segundo | NukeTorch Qwen4 Edition 1.0 | Splash 1.9.1 | oMLX 0.8.8 |
|---|---:|---:|---:|
| Tareas cortas de codigo | 358,3 | 312,9 | 242,4 |
| Correccion de codigo | 417,8 | 366,6 | 275,6 |
| Trabajo de agente con herramientas | 337,4 | 272,6 | 215,9 |
| Programas largos | 311,0 | 297,5 | 244,8 |
| Media de las 40 tareas | 356,1 | 312,4 | 244,7 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: la model card exige 48 GB de memoria o mas; el modelo cargado en 4 bits ocupa aproximadamente 37 GB de disco junto con NukeTorch, y existe un parametro `--max-memory` para abortar el arranque si el modelo requiere mas GB de los permitidos.
- GPU: exclusivamente Apple Silicon con Metal; probado en M5 Max (40 nucleos de GPU, 64 GB) y M4 Max. No hay soporte para GPU NVIDIA, AMD ni CPU x86.
- Sistema operativo: macOS 27.2 o posterior.
- No cabe en GPU de consumo tipo RTX 4090 ni en Mac con menos de 48 GB de memoria unificada.
- Despliegue: servidor propio `nuketorch-server` incluido en el paquete `.tar.gz`, lanzado con `run.zsh`; expone API OpenAI y Anthropic en el puerto 8080 por defecto. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 258 a 450 tok/s en M5 Max segun la model card, con media de 356,1 tok/s en las 40 tareas de codigo; no se publican datos para M4 Max ni para contextos largos.

## Comparativa con modelos similares

| Aspecto | NukeTorch Qwen4 Edition 1.0 | Splash 1.9.1 | oMLX 0.8.8 |
|---|---|---|---|
| Modelo ejecutado | Qwen4 35B A3B (oQ4e, 4 bits) | No disponible | No disponible |
| Parametros | 35B totales / 3B activos | No disponible | No disponible |
| Contexto | Hasta 1M de tokens | No disponible | No disponible |
| Velocidad media (40 tareas, M5 Max) | 356,1 tok/s | 312,4 tok/s | 244,7 tok/s |
| Licencia | NukeTorch License, Qwen4 Edition (gratuita solo para uso personal, educativo y empresas pequenas) | No disponible | No disponible |
| Plataforma | Apple Silicon, macOS 27.2+ | Apple Silicon (segun la comparativa) | Apple Silicon (segun la comparativa) |

No se dispone de informacion sobre modelos comparables de pesos abiertos con la misma combinacion de 35B totales, 3B activos y contexto de 1M en la documentacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: el motor NukeTorch es gratuito solo para uso personal, escuelas y universidades, y organizaciones con menos de 10 millones de dolares de ingresos y menos de 250 personas; el resto solo puede evaluarlo durante 30 dias. El uso comercial requiere licencia de pago (contacto: contact@nuketorch.ai).
- El repositorio de Hugging Face no contiene los pesos (tamano 0,0 GB); hay que descargar por separado `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` con una revision concreta.
- Dependencia de plataforma: solo Apple Silicon con macOS 27.2 o superior y al menos 48 GB de memoria unificada; no es desplegable en servidores Linux con GPU NVIDIA.
- Los benchmarks publicados miden velocidad, no calidad; no hay datos de MMLU, HumanEval ni similares, ni comparativas de calidad frente a otros modelos.
- El contexto de 1M de tokens es teorico y queda limitado por la memoria disponible del equipo; no se documenta el rendimiento en contextos muy largos.
- NukeTorch no esta afiliado al equipo Qwen; la licencia de los pesos Qwen4 (Apache 2.0) es independiente de la del motor.
- No se documentan sesgos, tasas de alucinacion ni idiomas soportados; la model card indica explicitamente que los idiomas no estan disponibles.
- El proyecto declara patentes pendientes y un copyright de 2026; la revision de pesos fijada en la model card (`1818a053...`) debe respetarse para reproducir los resultados.
- El modelo draft procede de `incoai/Qwen4-35B-A3B-DFlash2` (Apache 2.0) y fue reentrenado por NukeTorch; no se detalla el metodo ni el volumen de datos de ese reentrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NukeTorch/Qwen4-35B-A3B-4bit
- Pesos base (MLX, oQ4e): https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Modelo draft de origen: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Repositorio GitHub del proyecto: https://github.com/NukeTorch/Qwen4-35B-A3B-4bit
- Informe de benchmark (PDF): https://huggingface.co/NukeTorch/Qwen4-35B-A3B-4bit/blob/main/benchmark/qwen4_35b_M5.pdf
- Prompts del benchmark: https://huggingface.co/NukeTorch/Qwen4-35B-A3B-4bit/blob/main/benchmark/standard_bench_40_prompts.md
- Contacto para licencia comercial: contact@nuketorch.ai
