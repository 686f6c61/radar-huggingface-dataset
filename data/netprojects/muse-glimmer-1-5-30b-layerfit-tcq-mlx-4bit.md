# netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo denso Muse-Glimmer-1.5-30B de Meta, orientada a Macs con Apple Silicon. El modelo base tiene 30.000 millones de parametros, una ventana de contexto de 1 millon de tokens y esta disenado para tareas de programacion y flujos de trabajo con agentes, con un esfuerzo de razonamiento ajustable. La cuantizacion la publica el usuario netprojects y emplea LayerFit TCQ (trellis-coded quantization), un esquema que codifica los pesos de todas las capas del lenguaje de forma conjunta a lo largo de un trellis, con retroalimentacion de error entre capas.

El repositorio ocupa 16,2 GB e incluye un decodificador propio (`glimmer_trellis.py`) que se carga con `trust_remote_code=True` en MLX-VLM. Respecto a la version BF16 de Meta ejecutada en MLX, esta build conserva el 96,0 % del siguiente token en las respuestas propias del modelo y el 91,3 % en documentos, con una KL de 0,061 y 194/200 en GSM8K. Es relevante porque permite ejecutar un modelo multimodal de 30B con soporte de tool calling y vision en hardware de consumo Apple, con un pico de memoria medido de 18,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia muse_glimmer, multimodal image-text-to-text) |
| Parametros totales | 30B (modelo base Muse-Glimmer-1.5-30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | 4 bits por peso (LayerFit TCQ); embeddings y cabeza de salida en 5 bits; encoder de vision con pesos propios de Meta en 4 y 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), con codigo personalizado `glimmer_trellis.py` |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B parametros de Meta, entrenado para programacion y trabajo con agentes, con esfuerzo de razonamiento configurable (`low`, `medium`, `high`, `xhigh`) y una ventana de contexto de 1M tokens. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion de esta build es la cuantizacion LayerFit TCQ: los pesos de cada capa del lenguaje se codifican conjuntamente a lo largo de un trellis a 4 bits por peso, con retroalimentacion de error de una capa a la siguiente. El decodificador desempaqueta los pesos en la GPU dentro de la propia multiplicacion; en Macs M5 usa las unidades matriciales de la GPU y en el resto de Macs emplea una segunda ruta con los mismos resultados. La build se genero a partir de la revision `4bc2b40` de los pesos de Meta. El formato trellis y su herramienta de redondeo proceden del proyecto Sushi (MIT); el decodificador MLX y el texto de muestra son de NetProjects, cuya receta esta en el repositorio layerfit.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo ajustable (`low`, `medium`, `high`, `xhigh`).
- Generacion de codigo, con enfasis declarado del modelo base en programacion.
- Vision: entrada de imagenes en pipeline image-text-to-text mediante MLX-VLM.
- Tool calling / function calling.
- Flujos de agentes y razonamiento multi-paso.
- Contexto largo de hasta 1M tokens.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento privado: la model card menciona que las pruebas de GSM8K se hicieron sin razonamiento privado, lo que sugiere soporte de etiquetas think.

## Casos de uso

- Asistente de programacion local en Mac: el modelo puede generar y revisar codigo en un entorno MLX-VLM con contexto de 1M tokens, util para repositorios grandes donde el contexto amplio evita trocear el codigo.
- Agentes con tool calling en escritorio: el soporte de function calling y razonamiento multi-paso permite construir agentes que invocan APIs locales o remotas sin salir del equipo, con un pico de memoria de 18,2 GB.
- Analisis de documentos e imagenes: al aceptar entrada de imagen, se puede usar para extraer informacion de capturas, diagramas o documentos escaneados combinados con texto largo.
- Servidor compatible con OpenAI: `python -m mlx_vlm server` expone el modelo en el puerto 8000, lo que facilita integrarlo en aplicaciones existentes que hablan la API de OpenAI en una red local.
- Procesamiento de documentos extensos: la ventana de 1M tokens permite resumir o consultar manuales, expedientes o bases de codigo completas en una sola pasada.
- Prototipado de investigacion en Apple Silicon: investigadores sin acceso a GPUs de datacenter pueden evaluar un modelo de 30B con vision y tool calling en un MacBook Pro M5 Max.
- Razonamiento matematico con control de coste: el parametro `reasoning_effort` permite bajar el esfuerzo en tareas simples y subirlo en problemas complejos, ajustando latencia y consumo.

## Benchmarks y rendimiento

Resultados publicados por el autor de la cuantizacion, medidos el 21 de diciembre de 2026 en un MacBook Pro M5 Max (128 GB) frente a la version BF16 de Meta ejecutada en MLX. "Respuestas propias" son 5.142 tokens generados por el modelo BF16 para 32 prompts de chat; "Documentos" son 13.845 posiciones de token de prosa, codigo, matematicas y otros idiomas no usados para crear la build. KL mas baja indica mayor fidelidad. GSM8K con decodificacion greedy y respuesta directa, sin razonamiento privado.

| Build | Tamano | Mismo siguiente token (respuestas propias) | Mismo siguiente token (documentos) | KL en documentos | GSM8K (200 preguntas) | Memoria pico |
|---|---|---|---|---|---|---|
| 8-bit | 33,4 GB | 99,1 % | 97,1 % | 0,011 | 193/200 | 34,6 GB |
| 6-bit LayerFit | 24,3 GB | 98,1 % | 95,4 % | 0,021 | 193/200 | 25,6 GB |
| 5-bit LayerFit | 20,9 GB | 97,1 % | 92,9 % | 0,042 | 193/200 | 22,1 GB |
| 4-bit LayerFit | 17,4 GB | 94,0 % | 88,4 % | 0,086 | 193/200 | 18,8 GB |
| 4-bit INT4 de Meta | 16,5 GB | 93,3 % | 84,4 % | 0,133 | 194/200 | 17,9 GB |
| 4-bit LayerFit TCQ (esta build) | 16,2 GB | 96,0 % | 91,3 % | 0,061 | 194/200 | 18,2 GB |
| 3-bit LayerFit | 13,9 GB | 88,2 % | 80,7 % | 0,220 | 195/200 | 15,3 GB |
| 3-bit LayerFit TCQ | 12,7 GB | 92,5 % | 85,6 % | 0,129 | 192/200 | 14,2 GB |
| 2,5-bit LayerFit TCQ | 10,8 GB | 89,0 % | 81,3 % | 0,207 | 192/200 | 12,1 GB |
| 2-bit LayerFit TCQ | 9,2 GB | 83,5 % | 76,6 % | 0,322 | 187/200 | 10,6 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria pico medida en inferencia: 18,2 GB con esta build de 4 bits TCQ (la 4-bit LayerFit sin TCQ requiere 18,8 GB; la de 8 bits, 34,6 GB).
- Hardware de referencia: MacBook Pro M5 Max con 128 GB de memoria unificada; en Macs M5 el decodificador usa las unidades matriciales de la GPU.
- Al ser un formato MLX, el despliegue esta restringido a Apple Silicon; no hay builds GGUF ni para CUDA en la informacion proporcionada.
- Opciones de despliegue: MLX-VLM (con `--trust-remote-code`), servidor compatible con OpenAI de MLX-VLM (`python -m mlx_vlm server`) y, para las builds solo texto, mlx-lm. Requiere instalar MLX-VLM desde un commit concreto de GitHub mas `torch` y `torchvision` para el procesador de imagenes.
- El add-on de vision (`netprojects/Muse-Glimmer-1.5-30B-Vision-MLX`, 1,7 GB) se descarga y carga al enviar la primera imagen.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Build | Tamano | Mismo siguiente token (documentos) | KL en documentos | GSM8K | Memoria pico | Codigo extra |
|---|---|---|---|---|---|---|
| 4-bit LayerFit TCQ (esta build) | 16,2 GB | 91,3 % | 0,061 | 194/200 | 18,2 GB | Si (`glimmer_trellis.py`) |
| 4-bit LayerFit | 17,4 GB | 88,4 % | 0,086 | 193/200 | 18,8 GB | No |
| 4-bit INT4 de Meta | 16,5 GB | 84,4 % | 0,133 | 194/200 | 17,9 GB | No |
| 3-bit LayerFit TCQ | 12,7 GB | 85,6 % | 0,129 | 192/200 | 14,2 GB | Si |

Frente a las otras builds de 4 bits, esta version TCQ ofrece mayor fidelidad (91,3 % frente a 88,4 % y 84,4 %) con 1,2 GB menos que la 4-bit LayerFit, a cambio de requerir `trust_remote_code` y un MLX-VLM concreto. La 4-bit LayerFit funciona en mas aplicaciones sin codigo adicional. Comparativas con modelos de otros autores: no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere `trust_remote_code=True` para cargar `glimmer_trellis.py`; esto implica ejecutar codigo del repositorio y reduce la compatibilidad con aplicaciones MLX genericas.
- Depende de una version concreta de MLX-VLM (commit `fe418e09cfbade5e3629ef0c4b3961571c6c8ebf`); versiones distintas pueden no soportar el formato.
- Restringido a Apple Silicon: no hay ruta de despliegue en CUDA ni en CPU generica documentada.
- La cuantizacion introduce perdida de fidelidad: 96,0 % de coincidencia en respuestas propias y 91,3 % en documentos, con KL de 0,061; en tareas sensibles conviene validar frente a la version BF16 o a la de 8 bits.
- Riesgo de alucinacion propio de los modelos de lenguaje: no hay datos especificos publicados para esta build.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; la evaluacion de documentos menciona "otros idiomas" pero sin detallar cuales.
- Licencia Apache 2.0 en el repositorio, heredada del modelo base; el formato trellis de Sushi es MIT y LayerFit es marca registrada de NetProjects.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM.
- El modelo se creo en diciembre de 2026 y tiene 50 descargas y 0 likes en el momento de la consulta; el ecosistema de pruebas de terceros es minimo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Build 8-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- Build 6-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit
- Build 5-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit
- Build 4-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit
- Build 4-bit INT4 de Meta: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-4bit
- Build 3-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit
- Build 3-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3bit
- Build 2,5-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit
- Build 2-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit
- Build 2,5-bit solo texto: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit-text
- Build 2-bit solo texto: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text
- Add-on de vision: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-Vision-MLX
- Receta LayerFit: https://github.com/internet-projects/layerfit
- MLX-VLM: https://github.com/Blaizzy/mlx-vlm
- Proyecto Sushi (formato trellis): https://github.com/beamivalice/sushi
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
