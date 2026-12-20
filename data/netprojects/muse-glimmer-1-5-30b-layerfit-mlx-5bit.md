# netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit

## Resumen

Muse Glimmer 1.5 30B es un modelo denso de 30.000 millones de parametros desarrollado por Meta, orientado a programacion y tareas de agente, con razonamiento ajustable y una ventana de contexto de hasta 1 millon de tokens. Esta ficha corresponde a una cuantizacion comunitaria publicada por netprojects: una build MLX de 5 bits con la receta LayerFit v3, pensada para ejecutarse en Apple Silicon, con soporte de entrada de imagen y llamadas a herramientas.

El modelo base es multimodal (image-text-to-text): acepta texto e imagenes y genera texto. La build ocupa 20,9 GB en disco, lo que la situa en el escalon recomendado para Macs de 36 GB de memoria unificada. El codificador de vision conserva los pesos de 4 y 8 bits originales de Meta sin modificar, y el conjunto funciona sobre MLX-VLM y, para solo texto, sobre mlx-lm estandar, sin runtime personalizado.

La relevancia de esta build radica en la relacion entre tamano y fidelidad: segun las mediciones del autor, a 20,9 GB mantiene un 97,1% de coincidencia de siguiente token con el modelo BF16 en las propias respuestas del modelo y un 92,9% en documentos, con una divergencia KL de 0,042 y 193/200 aciertos en GSM8K. Es una alternativa practica para llevar un modelo de 30B con vision y tool calling a equipos Apple sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 30B (segun nombre y model card del modelo base); desglose no disponible |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1.000.000 de tokens (segun model card) |
| Tipos de cuantizacion | 5 bits (LayerFit v3) en esta build; el autor publica builds de 3, 4, 6 y 8 bits; codificador de vision en 4 y 8 bits originales de Meta |
| Idiomas soportados | No disponibles (la model card menciona documentos en "otros idiomas" sin listarlos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), tamano de repo 20,9 GB |
| Libreria | mlx (MLX-VLM para vision; mlx-lm para solo texto) |
| Revision del modelo base | `4bc2b40` de meta-models/Muse-Glimmer-1.5-30B |
| Hardware objetivo | Apple Silicon (memoria unificada) |

## Arquitectura y entrenamiento

La informacion disponible describe el modelo base como un transformer denso de 30B de Meta para programacion y trabajo de agente, con razonamiento ajustable mediante el parametro `reasoning_effort` (valores `low`, `medium`, `high` y `xhigh`, siendo `xhigh` el valor por defecto). El modelo escribe primero su razonamiento privado y despues la respuesta, por lo que en los niveles altos conviene reservar un `max_tokens` amplio. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de esta build es la receta LayerFit v3 de NetProjects: busca el rango de redondeo de cada grupo de pesos ponderando la importancia de cada entrada sobre texto de muestra, redondea y despues evalua si asignar mas bits a determinadas capas mejora el resultado. En Muse Glimmer 1.5, segun el autor, el reparto uniforme de bits por capa resulto mejor en 3 y 4 bits, de modo que esta build usa 5 bits en todas las capas. El autor reporta que, al mismo tamano, LayerFit reduce la KL de 0,057 a 0,042 en documentos frente al redondeo independiente de cada peso. El codificador de vision usa los pesos cuantizados de 4 y 8 bits de Meta sin cambios.

## Capacidades

- Generacion de texto y razonamiento con nivel de esfuerzo configurable (`low`, `medium`, `high`, `xhigh`).
- Generacion de codigo y resolucion de problemas matematicos (GSM8K evaluado en la model card).
- Comprension de imagenes: pipeline image-text-to-text, con soporte de preguntas sobre capturas de pantalla y documentos visuales.
- Soporte de tool calling / function calling, indicado en los tags y en las pruebas del autor sobre prompts de llamadas a herramientas.
- Orientado a flujos de agente y razonamiento multi-paso, segun la descripcion del modelo base.
- Capacidades multilingues: la model card menciona documentos en otros idiomas en la evaluacion, pero no se listan los idiomas soportados.
- Compatibilidad con servidor compatible con OpenAI mediante `python -m mlx_vlm server`.
- Ejecucion en modo solo texto con mlx-lm (probado con 0.32.2), que devuelve razonamiento y respuesta juntos.

## Casos de uso

- Asistente de programacion local en Mac: con 1M de tokens de contexto y tool calling, el modelo puede mantener el codigo de un repositorio mediano en contexto y responder preguntas sobre el sin salir del equipo, usando mlx-lm o MLX-VLM segun se necesite vision.
- Revision de capturas de pantalla y errores: el pipeline image-text-to-text permite pasar una captura de un stack trace o de una interfaz y pedir un diagnostico, un caso documentado en la propia model card.
- Agentes de automatizacion con herramientas: el soporte de function calling y el razonamiento multi-paso lo hacen apto para orquestar llamadas a APIs y ejecutar tareas encadenadas en local, con el nivel de `reasoning_effort` ajustado al coste de latencia aceptable.
- Analisis de documentos largos: la ventana de hasta 1M de tokens permite procesar contratos, informes o bases de codigo extensas en una sola pasada, aunque en la practica el rendimiento decayera con contextos muy largos y conviene validar la calidad en el caso concreto.
- Prototipado de aplicaciones multimodales en Apple Silicon: al exponerse como servidor compatible con OpenAI, se puede conectar a clientes y frameworks existentes para probar flujos de vision y texto sin infraestructura de GPU.
- Tutorizacion de matematicas y razonamiento paso a paso: los 193/200 de GSM8K con decodificacion voraz indican fiabilidad alta en problemas aritmeticos de nivel escolar; el modo de razonamiento explicito permite mostrar el desarrollo.
- Generacion de codigo en pipelines de desarrollo: integrable en scripts y herramientas CLI de un Mac para autocompletado, generacion de tests o refactorizaciones, siempre con revision humana en produccion.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantizacion, medidos en un MacBook Pro M5 Max (128 GB) el 19 y 20 de diciembre de 2026, comparando todas las builds con la release BF16 de Meta ejecutada en MLX. "Propias respuestas" son 5.142 tokens generados por el modelo BF16 para 32 prompts de chat; "Documentos" son 13.845 posiciones de token de prosa, codigo, matematicas y otros idiomas no usados para construir la build. GSM8K se ejecuto con decodificacion voraz y respuesta directa, sin razonamiento privado.

| Build | Tamano | Coincidencia siguiente token (propias respuestas) | Coincidencia siguiente token (documentos) | KL en documentos | GSM8K (200 preguntas) | Memoria pico |
|---|---|---|---|---|---|---|
| 8 bits | 33,4 GB | 99,1% | 97,1% | 0,011 | 193/200 | 34,6 GB |
| 6 bits LayerFit | 24,3 GB | 98,1% | 95,4% | 0,021 | 193/200 | 25,6 GB |
| 5 bits LayerFit (esta build) | 20,9 GB | 97,1% | 92,9% | 0,042 | 193/200 | 22,1 GB |
| 4 bits LayerFit | 17,4 GB | 93,1% | 87,9% | 0,100 | 194/200 | 18,8 GB |
| 4 bits INT4 de Meta | 16,5 GB | 93,3% | 84,4% | 0,133 | 194/200 | 17,9 GB |
| 3 bits LayerFit | 13,9 GB | 85,5% | 79,3% | 0,247 | 190/200 | 15,3 GB |

No se han publicado en la informacion disponible resultados de benchmarks estandar del modelo base (MMLU, HumanEval y similares) ni comparativas con modelos de otros fabricantes.

## Requisitos de hardware

- Memoria: la build ocupa 20,9 GB en disco y el autor reporta una memoria pico de 22,1 GB en sus pruebas, por lo que el escalon recomendado es un Mac con 36 GB de memoria unificada.
- Alternativas segun memoria: 24 GB con la build de 3 bits (13,9 GB, pico 15,3 GB); 32 GB con la de 4 bits LayerFit (17,4 GB, pico 18,8 GB); 48 GB con la de 6 bits (24,3 GB, pico 25,6 GB); 64 GB o mas con la de 8 bits (33,4 GB, pico 34,6 GB).
- GPU: el modelo esta empaquetado para Apple Silicon (MLX) y no se distribuye en este repositorio para CUDA. Para GPUs NVIDIA habria que acudir a los GGUF del autor para llama.cpp o al modelo base.
- Despliegue: MLX-VLM (version concreta del commit `fe418e09cfbade5e3629ef0c4b3961571c6c8ebf` de Blaizzy/mlx-vlm, necesaria porque Muse Glimmer 1.5 lee las posiciones de imagen en un orden distinto a la 1.0), mlx-lm 0.32.2 para solo texto, y servidor compatible con OpenAI con `python -m mlx_vlm server`. Existe tambien una publicacion GGUF para llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La informacion disponible solo permite comparar esta build con otras cuantizaciones del mismo modelo. No se aportan datos de modelos de otros fabricantes de tamano o tarea comparable.

| Modelo / build | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B LayerFit MLX 5 bits (esta build) | 30B denso | Hasta 1M tokens | 97,1% coincidencia en respuestas propias, KL 0,042 | Apache 2.0 | Hugging Face, MLX |
| Muse Glimmer 1.5 30B LayerFit MLX 4 bits | 30B denso | Hasta 1M tokens | 93,1% coincidencia, KL 0,100 | Apache 2.0 | Hugging Face, MLX |
| Muse Glimmer 1.5 30B MLX 8 bits | 30B denso | Hasta 1M tokens | 99,1% coincidencia, KL 0,011 | Apache 2.0 | Hugging Face, MLX |
| Muse Glimmer 1.5 30B GGUF | 30B denso | Hasta 1M tokens | No disponible | Apache 2.0 | Hugging Face, llama.cpp |
| Modelos comparables de otros fabricantes | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La cuantizacion a 5 bits introduce perdida medible: un 2,9% de divergencia de siguiente token en las respuestas propias del modelo y un 7,1% en documentos respecto al BF16, con KL de 0,042. Para tareas sensibles a la fidelidad exacta conviene usar la build de 6 u 8 bits.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de fidelidad factual en la informacion disponible.
- El modelo escribe razonamiento privado antes de la respuesta en los niveles `medium`, `high` y `xhigh`; con `max_tokens` insuficiente la respuesta puede quedar truncada. En mlx-lm el razonamiento y la respuesta se devuelven juntos.
- Idiomas soportados no documentados; no hay garantia de calidad fuera de los idiomas no listados en la model card.
- La ventana de 1M de tokens es una capacidad nominal: la calidad en contextos muy largos no esta evaluada en la informacion disponible.
- Requiere una version concreta de MLX-VLM (commit `fe418e09cfbade5e3629ef0c4b3961571c6c8ebf`) por el cambio en el orden de lectura de posiciones de imagen; versiones anteriores pueden fallar con imagenes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado y actualizado el mismo dia; es una publicacion reciente sin validacion comunitaria independiente.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Meta y de los pesos de vision originales.
- El recuento de parametros de la plataforma esta sin verificar; el dato de 30B procede del nombre y de la model card del modelo base.
- LayerFit es una marca registrada de NetProjects; la receta esta publicada en GitHub, pero su reproducibilidad no ha sido auditada de forma independiente en la informacion disponible.

## Enlaces

- Repositorio de esta build: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Build de 3 bits: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit
- Build de 4 bits LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit
- Build de 6 bits LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- Build de 4 bits INT4 de Meta: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-4bit
- GGUF para llama.cpp: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF
- Receta LayerFit: https://github.com/internet-projects/layerfit
- MLX-VLM: https://github.com/Blaizzy/mlx-vlm
- Catalogo de builds para Mac de netprojects: https://huggingface.co/netprojects
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
