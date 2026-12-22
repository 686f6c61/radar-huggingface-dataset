# netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3bit

## Resumen

Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3bit es una cuantizacion a 3 bits del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por el usuario netprojects para ejecucion en Apple Silicon mediante la libreria MLX. El modelo base es un transformer denso de 30.000 millones de parametros disenado para tareas de programacion y agentes, con una ventana de contexto de 1 millon de tokens y un esfuerzo de razonamiento ajustable.

La particularidad de esta build es el uso de TCQ (trellis-coded quantization): un formato LayerFit que codifica los pesos de todas las capas del lenguaje a lo largo de un trellis a 3 bits por peso y despues ajusta las escalas contra las respuestas del modelo original. Incluye su propio decodificador (`glimmer_trellis.py`) y requiere `--trust-remote-code` para funcionar en MLX-VLM. El repositorio ocupa 12,7 GB y conserva entrada de imagen y tool calling.

Su relevancia radica en que permite ejecutar un modelo de 30B con capacidad de vision y agentes en Macs con memoria unificada moderada, reduciendo el peso de 33,4 GB (8-bit) a 12,7 GB con una fidelidad medida del 92,5 % en coincidencia de siguiente token sobre las propias respuestas del modelo BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Muse-Glimmer 1.5 de Meta) |
| Parametros totales | 30B (modelo base, denso) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | 3-bit LayerFit TCQ (embeddings y output head a 4-bit; encoder de vision con pesos 4-bit y 8-bit propios de Meta) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX / safetensors con codigo personalizado (`glimmer_trellis.py`) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B parametros orientado a codigo y flujos de agentes. Admite entrada de imagen (pipeline `image-text-to-text`), tool calling y un parametro `reasoning_effort` ajustable entre `low`, `medium`, `high` y `xhigh` (este ultimo por defecto). La model card menciona etiquetas think internas para el modo de razonamiento privado, que no se solicitan cuando se pide la respuesta de forma directa.

Esta build concreta se genero a partir de la revision `4bc2b40` de los pesos de Meta. El proceso LayerFit TCQ codifica los pesos de todas las capas del lenguaje conjuntamente a lo largo de un trellis a 3 bits por peso y posteriormente ajusta las escalas contra las respuestas del modelo original. El decodificador desempaqueta los pesos en la GPU dentro de la propia operacion de multiplicacion; en Macs con chip M5 aprovecha las unidades matriciales de la GPU y en el resto de Macs emplea una segunda ruta que produce los mismos resultados. El formato trellis y su herramienta de redondeo provienen del proyecto Sushi (MIT); el decodificador MLX, el texto de muestra y el ajuste son del autor de la build. Los detalles del proceso estan en `layerfit-recipe.json`.

## Capacidades

- Generacion de texto en modo conversacional multi-turno.
- Razonamiento con esfuerzo ajustable (`low`, `medium`, `high`, `xhigh`), usando etiquetas think internas.
- Generacion y edicion de codigo.
- Razonamiento matematico (evaluado con GSM8K).
- Entrada de imagen: procesamiento vision-lenguaje mediante el encoder de vision incluido.
- Tool calling / function calling.
- Flujos de agente y razonamiento multi-paso.
- Ventana de contexto de hasta 1M tokens.
- Capacidades multilingues: no disponible.
- Servidor compatible con la API de OpenAI mediante `python -m mlx_vlm server`.

## Casos de uso

- Asistente de programacion local en Mac: el modelo puede generar y revisar codigo en un entorno sin nube gracias a su cuantizacion de 12,7 GB, con tool calling para ejecutar comandos o consultar ficheros del repositorio.
- Agente de automatizacion de tareas multi-paso: el soporte de function calling y el modo de razonamiento configurable permiten encadenar llamadas a herramientas con distintos niveles de profundidad segun la complejidad de la tarea.
- Analisis de documentos extensos: la ventana de 1M tokens permite procesar repositorios completos, contratos o libros en una sola pasada sin troceado agresivo.
- Procesamiento de imagenes con preguntas en lenguaje natural: capturas de pantalla, diagramas o documentos escaneados se pueden enviar al modelo a traves de MLX-VLM para extraccion de informacion o resumen.
- Prototipado de aplicaciones de vision-lenguaje en Apple Silicon: el servidor OpenAI-compatible permite integrar el modelo en aplicaciones existentes sin adaptar el cliente.
- Evaluacion y comparacion de tecnicas de cuantizacion: la model card publica metricas de fidelidad para 12 builds distintas (de 8 bits a 2 bits), lo que permite elegir el compromiso entre tamano y calidad segun la memoria disponible.
- Resolucion de problemas matematicos y razonamiento estructurado en local: el modelo obtiene 192/200 en GSM8K con decodificacion greedy en esta build, adecuado para tareas de calculo y verificacion sin conexion.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad frente al modelo BF16 de Meta ejecutado en MLX, medidas en un MacBook Pro M5 Max (128 GB) el 21 de diciembre de 2026. "Propias respuestas" son 5.142 tokens generados por el modelo BF16 para 32 prompts de chat; "documentos" son 13.845 posiciones de tokens de prosa, codigo, matematicas y otros idiomas no usados para construir la build. KL mas bajo indica mayor cercania al original. GSM8K se ejecuto con decodificacion greedy y respuesta directa sin razonamiento privado.

| Build | Tamano | Coincidencia siguiente token (propias respuestas) | Coincidencia siguiente token (documentos) | KL en documentos | GSM8K (200 preguntas) | Memoria pico |
|---|---|---|---|---|---|---|
| 8-bit | 33,4 GB | 99,1 % | 97,1 % | 0,011 | 193/200 | 34,6 GB |
| 6-bit LayerFit | 24,3 GB | 98,1 % | 95,4 % | 0,021 | 193/200 | 25,6 GB |
| 5-bit LayerFit | 20,9 GB | 97,1 % | 92,9 % | 0,042 | 193/200 | 22,1 GB |
| 4-bit LayerFit | 17,4 GB | 94,0 % | 88,4 % | 0,086 | 193/200 | 18,8 GB |
| 4-bit INT4 de Meta | 16,5 GB | 93,3 % | 84,4 % | 0,133 | 194/200 | 17,9 GB |
| 4-bit LayerFit TCQ | 16,2 GB | 96,0 % | 91,3 % | 0,061 | 194/200 | 18,2 GB |
| 3-bit LayerFit | 13,9 GB | 88,2 % | 80,7 % | 0,220 | 195/200 | 15,3 GB |
| **3-bit LayerFit TCQ (esta build)** | **12,7 GB** | **92,5 %** | **85,6 %** | **0,129** | **192/200** | **14,2 GB** |
| 2,5-bit LayerFit TCQ | 10,8 GB | 89,0 % | 81,3 % | 0,207 | 192/200 | 12,1 GB |
| 2-bit LayerFit TCQ | 9,2 GB | 83,5 % | 76,6 % | 0,322 | 187/200 | 10,6 GB |

Segun el autor, esta build TCQ de 3 bits se acerca mas al original que la build 3-bit LayerFit estandar, ocupa 1,2 GB menos y escribe a velocidad similar; a cambio, requiere codigo adicional (`--trust-remote-code`) y es compatible con menos aplicaciones.

## Requisitos de hardware

- VRAM / memoria unificada estimada: 12,7 GB de descarga y 14,2 GB de memoria pico medidas en las pruebas del autor.
- Plataforma: exclusivamente Apple Silicon (MLX). No es ejecutable en GPU NVIDIA/AMD sin reconversion del formato.
- GPU recomendadas: chips de la familia M de Apple con al menos 16 GB de memoria unificada; el autor midio en un MacBook Pro M5 Max de 128 GB.
- Cabe en Macs consumer: si, en equipos Apple Silicon con 16 GB o mas de memoria unificada. En Macs M5 la ruta de decodificacion usa las unidades matriciales de la GPU.
- Opciones de despliegue: MLX-VLM (libreria principal, con `trust_remote_code=True`), servidor OpenAI-compatible de MLX-VLM (`python -m mlx_vlm server`), oMLX (activando Trust Remote Code). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Dependencias: `pip install "git+https://github.com/Blaizzy/mlx-vlm@fe418e09cfbade5e3629ef0c4b3961571c6c8ebf" torch torchvision` (PyTorch y torchvision solo se usan en el procesador de imagen).
- Latencia y throughput: el autor indica que la velocidad de escritura es similar a la de la build 3-bit LayerFit estandar, pero no se publican cifras de tokens por segundo.
- Variantes text-only: existen builds de 2,5-bit (9,1 GB) y 2-bit (7,5 GB) que ejecutan texto y tool calls en mlx-lm con menos memoria; para imagenes se carga un complemento de vision de 1,7 GB bajo demanda.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Fidelidad vs BF16 | Licencia |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3bit (esta build) | 30B denso | 1M tokens | MLX 3-bit TCQ, Apple Silicon | 92,5 % / KL 0,129 | Apache 2.0 |
| Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit | 30B denso | 1M tokens | MLX 3-bit, Apple Silicon | 88,2 % / KL 0,220 | Apache 2.0 |
| Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit | 30B denso | 1M tokens | MLX 4-bit TCQ, Apple Silicon | 96,0 % / KL 0,061 | Apache 2.0 |
| Muse-Glimmer-1.5-30B-MLX-8bit | 30B denso | 1M tokens | MLX 8-bit, Apple Silicon | 99,1 % / KL 0,011 | Apache 2.0 |
| Muse-Glimmer-1.5-30B (BF16 original) | 30B denso | 1M tokens | BF16, multiplataforma | referencia | Apache 2.0 |

No se dispone de datos sobre modelos de otras familias comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere `trust_remote_code=True` porque el decodificador TCQ (`glimmer_trellis.py`) es codigo personalizado incluido en el repositorio; esto implica ejecutar codigo del autor de la build.
- Compatibilidad limitada: solo funciona en aplicaciones MLX que soporten el modelo y permitan cargar codigo remoto (MLX-VLM y oMLX); no funciona en el resto de apps MLX sin ese soporte.
- Perdida de fidelidad frente al BF16: 92,5 % de coincidencia en las propias respuestas y 85,6 % en documentos, con KL de 0,129. Puede degradarse en tareas sensibles a matices.
- Riesgo de alucinacion inherente a un modelo de 30B cuantizado a 3 bits; la cuantizacion agresiva puede amplificar errores en contextos largos o dominios especializados.
- Idiomas soportados no documentados; no se garantiza calidad multilingue.
- La build se probo con una revision concreta de MLX-VLM (`fe418e09`); versiones distintas pueden no ser compatibles.
- La model card indica que los resultados de GSM8K se obtuvieron sin razonamiento privado, por lo que no reflejan el rendimiento completo con el modo `xhigh`.
- El recuento de parametros del repositorio no esta verificado; el tamano de 30B procede del modelo base.
- Uso comercial permitido por la licencia Apache 2.0, sin restricciones adicionales documentadas.

## Enlaces

- Repositorio de esta build: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Build 8-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- Build 6-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit
- Build 5-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit
- Build 4-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit
- Build 4-bit INT4 de Meta: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-4bit
- Build 4-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit
- Build 3-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit
- Build 2,5-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit
- Build 2-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit
- Build 2,5-bit text-only: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit-text
- Build 2-bit text-only: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text
- Complemento de vision: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-Vision-MLX
- Proyecto Sushi (formato trellis, MIT): https://github.com/beamivalice/sushi
- MLX-VLM (revision probada): https://github.com/Blaizzy/mlx-vlm
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
