# netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit

## Resumen

Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit es una cuantizacion de 3 bits del modelo denso Muse Glimmer 1.5 30B de Meta Superintelligence Labs, preparada por NetProjects para su ejecucion en Apple Silicon mediante la libreria MLX. El modelo base esta disenado para tareas de programacion y trabajo con agentes, con razonamiento ajustable y una ventana de contexto de hasta 1 millon de tokens. Esta build ocupa 13,9 GB en disco y anade entrada de imagen y soporte de tool calling.

La relevancia de esta version concreta esta en la tecnica de cuantizacion: LayerFit v3, una receta de NetProjects que combina busqueda del rango de redondeo por grupo de pesos, redondeo con retroalimentacion de error (GPTQ) y evaluacion de asignacion de bits por capa. El resultado es una build que cabe en un Mac de 24 GB de memoria unificada con una perdida de fidelidad medida (KL de 0,247 frente al BF16) y un 85,5% de coincidencia en el siguiente token sobre las respuestas del propio modelo.

Al estar empaquetada como safetensors para MLX, no requiere runtime personalizado: funciona con mlx-vlm y expone un servidor compatible con la API de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto e imagen), segun el modelo base Muse Glimmer 1.5 |
| Parametros totales | 30B (segun el nombre del modelo base; no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1M tokens (segun la model card) |
| Tipos de cuantizacion | 3 bits en todas las capas (LayerFit v3 con GPTQ); el codificador de vision usa pesos de 4 y 8 bits de Meta sin modificar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0, con la Usage Policy de Meta incluida |
| Formato de pesos | safetensors (MLX), repo de 13,9 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B parametros de Meta Superintelligence Labs, orientado a programacion y flujos de agente, con razonamiento privado ajustable mediante el parametro `reasoning_effort` (valores `low`, `medium`, `high` y `xhigh`, este ultimo por defecto). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion de esta build es la cuantizacion LayerFit v3: se busca el rango de redondeo de cada grupo de pesos ponderando la importancia de cada entrada sobre texto de muestra, se redondea con retroalimentacion de error GPTQ (el error de redondeo de un peso se corrige en los pesos posteriores) y se comprueba si asignar mas bits a algunas capas mejora el resultado. En Muse Glimmer 1.5 la asignacion uniforme de 3 bits por capa fue la mejor, por lo que la build usa esa configuracion (`layerfit-recipe.json`). Segun la model card, a igual tamano esto reduce la KL de 0,330 a 0,247 frente al redondeo independiente de cada peso. El codificador de vision conserva los pesos INT4 e INT8 originales de Meta.

## Capacidades

- Generacion de texto conversacional y razonamiento con esfuerzo ajustable (`low`, `medium`, `high`, `xhigh`).
- Generacion de codigo y resolucion de problemas matematicos (GSM8K evaluado en la model card).
- Entrada de imagen: pipeline `image-text-to-text`, con soporte de preguntas sobre capturas de pantalla y documentos visuales.
- Tool calling / function calling, segun las etiquetas del repositorio y las pruebas mencionadas en la model card.
- Flujos de agente y razonamiento multi-paso, apoyados en el contexto de hasta 1M tokens.
- Modo de razonamiento privado: el modelo escribe primero su razonamiento interno, por lo que conviene ampliar `max_tokens` en los niveles altos.
- Capacidades multilingues: no disponibles como dato explicito, aunque la evaluacion de documentos incluye "otros idiomas".

## Casos de uso

- Asistente de programacion local en Mac: el modelo puede generar funciones y revisar codigo desde mlx-vlm con `reasoning_effort` bajo para respuestas rapidas o alto para depuracion compleja, sin salir del equipo.
- Analisis de capturas de pantalla y errores: con entrada de imagen, se le puede pedir que identifique el error mostrado en un screenshot y proponga una correccion, un flujo habitual en soporte tecnico.
- Agentes con tool calling en local: el soporte de function calling y el contexto de hasta 1M tokens permiten encadenar llamadas a herramientas sobre repositorios o documentacion extensa.
- Procesamiento de documentos largos: la ventana de 1M tokens hace viable resumir o consultar manuales, expedientes o bases de codigo completas en una sola pasada.
- Servidor compatible con OpenAI para desarrollo: `python -m mlx_vlm server` expone el modelo en el puerto 8000, lo que permite integrarlo en prototipos que ya usan la API de OpenAI.
- Razonamiento matematico asistido: con un 190/200 en GSM8K en esta build, es adecuado para resolver problemas aritmeticos y explicar el procedimiento en un entorno educativo o de validacion.
- Evaluacion de calidad de cuantizacion: la propia model card documenta metricas (KL, coincidencia de siguiente token, GSM8K) que sirven de referencia para comparar builds de 3, 4 y 8 bits en el mismo hardware.

## Benchmarks y rendimiento

Datos publicados en la model card de esta build y de las builds hermanas, medidos en un MacBook Pro M5 Max (128 GB) el 19 de diciembre de 2026, comparados con la release BF16 de Meta ejecutada en MLX:

| Build | Tamano | Mismo siguiente token (respuestas propias) | Mismo siguiente token (documentos) | KL en documentos | GSM8K (200 preguntas) | Memoria pico |
|---|---|---|---|---|---|---|
| 8-bit | 33,4 GB | 99,1% | 97,1% | 0,011 | 193/200 | 34,6 GB |
| 4-bit LayerFit | 17,4 GB | 93,1% | 87,9% | 0,100 | 194/200 | 18,8 GB |
| 4-bit INT4 de Meta | 16,5 GB | 93,3% | 84,4% | 0,133 | 194/200 | 17,9 GB |
| 3-bit LayerFit (esta build) | 13,9 GB | 85,5% | 79,3% | 0,247 | 190/200 | 15,3 GB |

Las "respuestas propias" son 5.142 tokens generados por el modelo BF16 para 32 prompts de chat; los "documentos" son 13.845 posiciones de token de prosa, codigo, matematicas y otros idiomas no usados para construir la build. GSM8K se ejecuto con decodificacion greedy y respuesta directa, sin razonamiento privado. No hay datos de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria: la build ocupa 13,9 GB; la model card la recomienda para Mac de 24 GB de memoria unificada. La memoria pico medida en las pruebas fue de 15,3 GB.
- Hardware objetivo: Apple Silicon exclusivamente (MLX). La model card menciona MacBook Pro M5 Max (128 GB) como equipo de medida; no se detallan otros chips.
- No cabe en GPU consumer NVIDIA: el formato es MLX, no GGUF ni safetensors para CUDA.
- Despliegue: mlx-vlm (version concreta del commit `fe418e09cfbade5e3629ef0c4b3961571c6c8ebf`), con servidor compatible con OpenAI mediante `python -m mlx_vlm server`. Requiere PyTorch y torchvision solo para el procesador de imagen.
- Latencia y throughput: no disponibles.
- Alternativas segun memoria: 4-bit LayerFit (17,4 GB) para Mac de 32 y 48 GB; 8-bit (33,4 GB) para 64 GB o mas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit (esta build) | 30B denso | Hasta 1M | MLX, Apple Silicon, 13,9 GB | Apache 2.0 | KL 0,247; 190/200 en GSM8K |
| Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit | 30B denso | Hasta 1M | MLX, Apple Silicon, 17,4 GB | Apache 2.0 | KL 0,100; 194/200 en GSM8K; requiere 32 GB |
| Muse-Glimmer-1.5-30B-MLX-8bit | 30B denso | Hasta 1M | MLX, Apple Silicon, 33,4 GB | Apache 2.0 | KL 0,011; 193/200 en GSM8K; requiere 64 GB |
| Muse-Glimmer-1.5-30B (BF16 de Meta) | 30B denso | Hasta 1M | MLX / BF16 | Apache 2.0 | Referencia de calidad; no cabe en Mac de 24 GB |

No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada la fidelidad: 85,5% de coincidencia en el siguiente token sobre respuestas propias y KL de 0,247 frente al BF16. Para tareas sensibles a la precision conviene usar la build de 4 u 8 bits.
- El modelo escribe razonamiento privado antes de responder; con `reasoning_effort` alto o `xhigh` hay que reservar `max_tokens` suficientes o las respuestas quedaran truncadas.
- Solo funciona en Apple Silicon con MLX; no es desplegable en GPU NVIDIA ni con llama.cpp, vLLM u Ollama.
- Requiere una version concreta de mlx-vlm (commit `fe418e09cfbade5e3629ef0c4b3961571c6c8ebf`) porque Muse Glimmer 1.5 lee las posiciones de imagen en un orden distinto al de la version 1.0.
- Riesgo de alucinacion y sesgos: no hay datos publicados en la informacion disponible.
- Idiomas soportados: no disponibles; la evaluacion de documentos incluye otros idiomas, pero no se detalla cuales.
- Licencia Apache 2.0 con la Usage Policy de Meta incluida; ambas aplican a esta build. El proyecto no esta afiliado a Meta.
- El recuento de parametros de 30B procede del nombre del modelo base y no esta verificado; no debe inferirse VRAM a partir de el.
- La build tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Build 4-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit
- Build 4-bit INT4 de Meta: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-4bit
- Build 8-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- Catalogo de builds de NetProjects: https://huggingface.co/netprojects
- Web de NetProjects: https://netprojects.com/
- Paper de GPTQ (Frantar et al., ICLR 2023): https://arxiv.org/abs/2210.17323
- Codigo original de GPTQ: https://github.com/IST-DASLab/gptq
- mlx-vlm (commit probado): https://github.com/Blaizzy/mlx-vlm/tree/fe418e09cfbade5e3629ef0c4b3961571c6c8ebf
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
