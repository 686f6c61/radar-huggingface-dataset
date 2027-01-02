# nicolasramos/MiniCPM-o-5_5-MLX-4bit

## Resumen

MiniCPM-o 5.5 MLX 4-bit es la conversion cuantizada en 4 bits, para Apple MLX, del modelo omnicanal `openbmb/MiniCPM-o-5_5`, un MoE de 35B parametros totales con 3B activos que cubre texto, vision y audio (incluida conversacion de voz full-duplex). La conversion la firma nicolasramos y se apoya en un adaptador de mlx-vlm desarrollado por Xylolabs (Jiyong Youn), empaquetado como wheel en el propio repositorio.

El interes practico esta en que permite ejecutar localmente en Apple Silicon un modelo de clase 35B-A3B con capacidades multimodales, manteniendo en BF16 los codificadores de vision (siguiendo el modelo base), el encoder de audio Whisper, el stack TTS, los embeddings y las normas, y cuantizando solo los pesos del modelo de lenguaje. El repositorio ocupa 22,45 GB y se publica bajo Apache 2.0.

Es relevante ahora porque ofrece, sin salir del ecosistema MLX, un adaptador funcional (probado con `mlx 0.33.0` y `mlx-vlm 0.8.6`) para un MoE multimodal cuya tarjeta oficial reporta 79,1 de media en su bateria de benchmarks de lenguaje, con resultados destacados en IFEval (89,7), AIME 2025 (70,8) y BFCL V4 (63,8).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (omnimodal: texto, vision y audio) |
| Parametros totales | 35B (denominacion del modelo base; recuento no verificado) |
| Parametros activos | 3B (denominacion 35B-A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Afina, group size 64: expertos MoE enrutados en 4 bits; resto de pesos 2-D del LM en 8 bits; router en 8 bits; vision, Whisper, TTS, embeddings y normas en BF16 |
| Idiomas soportados | no disponible (la model card solo acredita respuestas coherentes en castellano en la prueba de humo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con `model.safetensors.index.json`; adapter en Python + wheel |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B parametros totales con 3B activos por token, de arquitectura omnimodal: atiende texto, imagenes y audio grabado, y en su version original tambien genera voz y soporta interaccion full-duplex (texto, vision, audio y speech). No se han facilitado el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, por lo que esos datos quedan como no disponibles.

La conversion MLX aplica cuantizacion afin con group size 64 de forma selectiva: los expertos MoE enrutados pasan a 4 bits, el resto de matrices 2-D del modelo de lenguaje y los pesos del router a 8 bits, y se conservan en BF16 la torre de vision, el encoder de audio Whisper, el stack TTS, los embeddings y las normas. El adaptador de mlx-vlm acepta texto, imagenes y audio grabado, pero no produce salida de voz ni interaccion full-duplex: el stack TTS y los modos duplex del modelo base no forman parte del adaptador.

## Capacidades

- Generacion de texto en modo instructivo y modo razonamiento (la plantilla de chat expone el conmutador `enable_thinking`, equivalente a las etiquetas think del modelo base).
- Comprension de imagenes y de audio grabado como entrada; la salida es siempre texto.
- Razonamiento y matematicas: la tarjeta oficial reporta 70,8 en AIME 2025 y 98,4 en MATH-500 en modo instructivo.
- Generacion de codigo: 93,3 en HumanEval y 57,0 en LiveCodeBench v6 segun el modelo base.
- Uso de herramientas y agentes: BFCL V4 63,8 y tau2-Bench 78,2 en el modelo base.
- Capacidades multilingues parciales: MMMLU 77,2 y MMLU-ProX 53,6 en el modelo base; la conversion no publica evaluacion propia de idiomas.
- Capacidad especial del modelo base no trasladada al adaptador: salida de voz y conversacion full-duplex.
- No disponible: soporte concreto de function calling en la ruta MLX, ventana de contexto y cobertura de idiomas del adaptador.

## Casos de uso

- Asistente multimodal local en un Mac: cargando el repositorio con `mlx_vlm.load`, se puede interrogar sobre capturas de pantalla y fotos adjuntas sin enviar datos a la nube, aprovechando que la torre de vision se mantiene en BF16.
- Analisis de reuniones grabadas y audios de voz: el adaptador acepta audio registrado y devuelve transcripcion, resumen o extraccion de acciones, aunque sin generacion de voz ni modo conversacional duplex.
- Prototipado de agentes y automatizacion de tareas con herramientas: el modelo base obtiene 63,8 en BFCL V4 y 78,2 en tau2-Bench, de modo que sirve para validar flujos de llamadas a funciones antes de llevarlos a produccion, siempre que la ruta de despliegue de produccion no sea este adaptador MLX.
- Evaluacion comparativa en estacion de trabajo Apple: al ocupar 22,45 GB, permite probar un MoE de 35B-A3B en un solo equipo para estudios de calidad frente a modelos densos mas pequenos.
- Generacion y revision de codigo asistida con capturas de errores: combinando HumanEval 93,3 y entrada de imagen, es util para explicar trazas de error capturadas y proponer parches.
- Investigacion academica reproducible: los pesos en safetensors mas el adaptador permiten documentar exactamente la cuantizacion (4 bits en expertos, 8 bits en router y resto de matrices) en experimentos de ablacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios de esta conversion 4-bit. Los datos disponibles corresponden a la tarjeta oficial del modelo base en modo instructivo:

| Tarea | Benchmark | MiniCPM-o 5.5 | MiniCPM-V 4.7 35B-A3B | Qwen3.5-Omni-Flash | Gemini 3.5 Flash-Lite |
|---|---|---:|---:|---:|---:|
| Conocimiento | CMMLU | 89,6 | 90,1 | 86,2 | 82,5 |
| Conocimiento | MMLU | 91,0 | 91,5 | 89,2 | 91,7 |
| Conocimiento | MMLU-Pro | 82,8 | 83,3 | 79,9 | 83,8 |
| Conocimiento | MMLU-Redux | 92,4 | 92,8 | 90,0 | 92,8 |
| Conocimiento | C-Eval | 92,0 | 91,2 | 86,0 | 88,9 |
| Conocimiento | SuperGPQA | 60,0 | 61,2 | 54,9 | 62,8 |
| Instrucciones | IFEval (PLS) | 89,7 | 88,0 | 85,2 | 86,7 |
| Instrucciones | IFBench (PLL) | 46,7 | 39,7 | 38,4 | 39,3 |
| Razonamiento | BBH | 90,4 | 90,8 | 82,2 | 91,3 |
| Razonamiento | GPQA Diamond | 76,1 | 75,3 | 76,4 | 75,7 |
| Matematicas | AIME 2025 | 70,8 | 66,5 | 56,5 | 44,6 |
| Matematicas | AIME 2026 | 75,0 | 78,1 | 59,0 | 59,2 |
| Matematicas | MATH-500 | 98,4 | 96,8 | 94,2 | 95,2 |
| Matematicas | GSM8K | 96,4 | 96,8 | 96,1 | 96,7 |
| Codigo | HumanEval | 93,3 | 94,5 | 90,2 | 97,0 |
| Codigo | MBPP | 87,9 | 86,8 | 82,5 | 88,3 |
| Codigo | LiveCodeBench v6 | 57,0 | 58,3 | 56,6 | 56,8 |
| Multilingue | MMMLU | 77,2 | 77,9 | 81,4 | 76,2 |
| Multilingue | MMLU-ProX | 53,6 | 65,5 | 49,1 | 75,3 |
| Herramientas | BFCL V4 | 63,8 | 60,1 | 55,3 | 55,9 |
| Herramientas | tau2-Bench | 78,2 | 84,7 | 78,0 | 46,4 |
| Media | AVG | 79,1 | 79,5 | 74,6 | 75,6 |

En interaccion full-duplex, el modelo base reporta Omni-StreamingEval 76,6, FDB v1.5 86,4 y FDB v3 60,0, capacidades que este adaptador no reproduce. La tarjeta oficial incluye ademas tablas de vision (media 70,7), omnimodal (media 56,2) y audio/speech.

## Requisitos de hardware

- Tamano en disco: 22,45 GB, segun la model card; no se infiere el peso de los tensores a partir del recuento de parametros ni del tamano del repositorio.
- Requiere Apple Silicon (MLX) y `mlx-vlm==0.8.6`; el adaptador tambien se ha probado en Linux CPU solo como prueba de humo.
- VRAM unificada: no disponible como cifra medida; como referencia practica, el tamano de los pesos (22,45 GB) mas margen para el contexto y activaciones determina la memoria unificada necesaria, pero necesita hardware con mas de 22,45 GB disponibles.
- GPU recomendadas: no disponible; MLX no soporta GPUs NVIDIA (A100, H100, RTX 4090).
- Cabida en GPU de consumo: no disponible de forma verificada; en GPUs NVIDIA, este adaptador no es una opcion de despliegue.
- Opciones de despliegue: `mlx-vlm` (ruta soportada) y oMLX; segun la model card, a fecha 2027-01-01 oMLX fija una version anterior de mlx-vlm y no soporta la arquitectura MiniCPM-o 5.5. vLLM, llama.cpp, Ollama y TGI no se mencionan para estos pesos MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 MLX 4-bit (esta conversion) | 35B-A3B (denominacion del base) | no disponible | Sin benchmarks propios; base con AVG 79,1 | Apache 2.0 | Hugging Face, solo MLX |
| MiniCPM-o 5.5 (base, openbmb) | 35B-A3B | no disponible | AVG 79,1 en la tarjeta oficial | Apache 2.0 | Hugging Face, pesos completos para PyTorch o mlx-vlm |
| MiniCPM-V 4.7 35B-A3B | 35B-A3B | no disponible | AVG 79,5 | no disponible | no disponible |
| Qwen3.5-Omni-Flash | no disponible | no disponible | AVG 74,6 | no disponible | no disponible |
| Gemini 3.5 Flash-Lite | no disponible (propietario) | no disponible | AVG 75,6 | propietario | API |

## Limitaciones y advertencias

- El adaptador no genera voz ni soporta modo full-duplex: el stack TTS del modelo base no se expone, solo texto y audio/imagen como entrada.
- Los benchmarks publicados son del modelo base sin cuantizar; la cuantizacion 4-bit de los expertos MoE puede degradar calidad y no existe evaluacion de esta conversion.
- No se documentan sesgos conocidos, numero de tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO).
- Riesgo de alucinacion no medido en esta version cuantizada; en modelos de conocimiento (MMLU-Pro 82,8, SuperGPQA 60,0) la tarjeta muestra margen de mejora.
- La longitud de contexto soportada no esta indicada; no debe asumirse una ventana concreta para cargas de trabajo de contexto largo.
- La cobertura de idiomas no esta documentada; la unica evidencia es la prueba de humo con respuestas coherentes en castellano.
- La licencia Apache 2.0 permite uso comercial, pero conviene reproducir las atribuciones: pesos base de openbmb y adaptador `minicpmo55_mlx` de Xylolabs (ver `LICENSE` y `NOTICE`).
- La integracion oMLX no es viable a fecha 2027-01-01; debe usarse la ruta `mlx-vlm` con la wheel del repositorio y `trust_remote_code=True`.
- El repositorio tiene 0 descargas y 0 likes a la fecha de creacion, por lo que la validacion por la comunidad es nula.
- No sirve para despliegue en GPUs NVIDIA ni para servicios de alto rendimiento tipo vLLM.

## Enlaces

- Repositorio de esta conversion: https://huggingface.co/nicolasramos/MiniCPM-o-5_5-MLX-4bit
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Adaptador MLX de referencia (Xylolabs): https://huggingface.co/Xylolabs/MiniCPM-o-5_5-MLX-4bit
- Libreria de inferencia: https://github.com/Blaizzy/mlx-vlm
- Framework MLX: https://github.com/ml-explore/mlx
