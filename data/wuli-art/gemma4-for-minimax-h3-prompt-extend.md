# Wuli-art/Gemma4-for-MiniMax-H3-Prompt-Extend

## Resumen

MiniMax-H3 PE es un modelo de mejora de prompts (prompt enhancement, PE) desarrollado por Wuli-art, un fine-tune del modelo google/gemma-4-12B-it orientado especificamente a la generacion de audio y video con MiniMax-H3. Su funcion no es generar video directamente, sino transformar instrucciones de usuario y contexto de tarea en descripciones audiovisuales estructuradas que el pipeline de MiniMax-H3 utiliza como entrada. Se distribuye bajo licencia Apache 2.0 y esta entrenado conjuntamente para cubrir los formatos de entrada FL2VA (texto, primer frame, ultimo frame o ambos) y Ref2VA (generacion condicionada por referencias) con un unico conjunto de pesos.

El modelo resuelve un problema concreto en pipelines de generacion de video: la calidad del prompt condiciona fuertemente el resultado, y escribir prompts audiovisuales detallados (escenas, acciones, movimiento de camara, evolucion temporal y descripciones de sonido) es costoso para el usuario. Este fine-tune automatiza esa reescritura y organiza la informacion segun las convenciones que espera MiniMax-H3, incorporando las restricciones de frames o referencias cuando se proporcionan.

Con 12.000 millones de parametros heredados de Gemma 4 12B IT, el repositorio ocupa 50 GB e incluye versiones en BF16 y cuantizadas FP8/Int8, junto con dos workflows independientes para ComfyUI (FL2VA y Ref2VA). Es relevante porque demuestra un patron de especializacion de un LLM generalista como componente auxiliar de un sistema generativo multimodal, y porque su integracion en ComfyUI lo hace accesible sin infraestructura propia de servidores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (fine-tune de google/gemma-4-12B-it) |
| Parametros totales | 12 000 millones (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (estandar), FP8 e Int8 (cuantizadas) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 50 GB; se mencionan ficheros BF16, FP8 e Int8, sin detallar safetensors/GGUF) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 12B IT, un transformer decoder-only de 12.000 millones de parametros, y se ha sometido a un fine-tune especifico para la tarea de reescritura de prompts audiovisuales. El entrenamiento conjunto para FL2VA y Ref2VA con un unico conjunto de pesos es la decision de diseno mas destacable: en lugar de mantener dos modelos separados por formato de entrada, el modelo recibe instrucciones y contexto de tarea y decide que estructura de descripcion aplicar (escenas y movimiento de camara en FL2VA; definicion de sujetos y relaciones de referencia en Ref2VA).

La informacion disponible no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales sobre el modelo base. Tampoco se especifican innovaciones de inferencia como decodificacion especulativa. El autor agradece explicitamente al equipo de Gemma el modelo base y al equipo de MiniMax el modelo H3 y sus guias de escritura de prompts, lo que sugiere que parte del entrenamiento se apoya en esas guias como referencia de estilo.

## Capacidades

- Reescritura de prompts para generacion de video y audio: transforma instrucciones breves en descripciones organizadas de escena, accion, movimiento de camara, evolucion temporal y sonido.
- Soporte de dos formatos de entrada de MiniMax-H3: FL2VA (T2VA, I2VA, L2VA y FL2VA) y Ref2VA (generacion condicionada por referencias).
- Incorporacion de restricciones de frames: cuando se proporcionan primer y ultimo frame, el prompt generado refleja esas restricciones.
- Organizacion de definiciones de sujetos y relaciones de referencia en el modo Ref2VA, incluyendo que contenido debe conservarse.
- Capacidades multilingues limitadas a chino e ingles.
- Integracion en ComfyUI mediante dos workflows JSON independientes con nodos cargadores de modelo.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, razonamiento multi-paso agentico, vision directa ni modo thinking.

## Casos de uso

- Generacion de video texto-a-video con prompts enriquecidos: el usuario escribe una idea breve, el modelo la expande en una descripcion audiovisual estructurada y MiniMax-H3 la usa para generar el clip; es adecuado porque el PE conoce las convenciones de formato que espera H3.
- Interpolacion entre primer y ultimo frame: en el workflow FL2VA se cargan ambos frames y el modelo redacta un prompt que describe la evolucion temporal y el movimiento de camara coherentes con esas restricciones, reduciendo el ensayo y error manual.
- Generacion condicionada por referencias de personaje u objeto: en el workflow Ref2VA el modelo organiza definiciones de sujetos y relaciones de referencia, lo que facilita mantener consistencia visual entre generaciones.
- Produccion de contenido audiovisual para redes sociales: un equipo puede estandarizar la escritura de prompts delegando en el PE la estructura de escena y sonido, obteniendo descripciones homogeneas en lugar de depender del estilo de cada operador.
- Prototipado rapido en ComfyUI: investigadores y creadores pueden importar los workflows JSON y probar variantes de prompt sin escribir infraestructura de inferencia propia, comparando el resultado con el prompt en bruto.
- Evaluacion comparativa de reescritores de prompt: el demo interactivo del autor (Raw, Gemma4 base, PE oficial de MiniMax, lightx2v Rewriter y este modelo sobre 9 casos y 45 videos) sirve como referencia para decidir que reescritor integrar en un pipeline.
- Automatizacion de pipelines de generacion por lotes: al ser un modelo de 12B con versiones FP8/Int8, puede ejecutarse como etapa de preprocesado de prompts antes de encolar generaciones en un servicio de video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor ofrece una comparacion cualitativa interactiva (Raw sin PE, Gemma4 base, PE oficial de MiniMax-H3, lightx2v Rewriter y este modelo) sobre 9 casos y 45 videos, pero sin metricas numericas publicadas en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, un modelo de 12B requiere aproximadamente 24 GB solo para pesos, mas memoria para el contexto; en FP8/Int8, el requisito de pesos baja a unos 12-13 GB.
- GPU recomendadas: A100 40/80 GB o H100 para BF16 con margen amplio; RTX 4090 (24 GB) puede ejecutar la version FP8/Int8 con comodidad y la BF16 al limite.
- Cabe en GPU de consumo: si, en GPUs de 16-24 GB usando las versiones cuantizadas FP8/Int8; en 12 GB o menos no hay datos que confirmen viabilidad.
- Opciones de despliegue: ComfyUI mediante los workflows JSON proporcionados con nodos cargadores compatibles; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3 PE (este modelo) | 12B | no disponible | Reescritura de prompts para H3 (FL2VA/Ref2VA) | Apache 2.0 | Hugging Face, ModelScope, workflows ComfyUI |
| google/gemma-4-12B-it | 12B | no disponible | LLM generalista (modelo base) | no disponible en esta ficha | Hugging Face |
| PE oficial de MiniMax-H3 | no disponible | no disponible | Reescritura de prompts para H3 | no disponible | Referenciado en el demo comparativo del autor |
| lightx2v Rewriter | no disponible | no disponible | Reescritura de prompts | no disponible | Referenciado en el demo comparativo del autor |

La comparacion cuantitativa con el PE oficial de MiniMax y con lightx2v Rewriter solo esta disponible en forma de demo cualitativo; no se han publicado metricas numericas que permitan una comparativa rigurosa.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta entrenado exclusivamente para reescribir prompts de MiniMax-H3; su uso como LLM generalista no esta validado y probablemente degradado respecto al Gemma 4 12B IT original.
- Idiomas limitados a chino e ingles; no hay soporte documentado de castellano ni de otras lenguas.
- No se documentan sesgos conocidos, pero al derivar de un LLM generalista y entrenarse sobre guias de estilo de un proveedor concreto, puede reproducir sesgos de esos datos.
- Riesgo de alucinacion: al expandir prompts puede introducir elementos visuales o sonoros no solicitados por el usuario; conviene revisar el prompt enriquecido antes de generar.
- Dependencia de terceros: requiere MiniMax-H3 y ComfyUI con nodos personalizados; los requisitos exactos de los nodos no se detallan en la model card.
- El orden de assets y la numeracion de referencias deben coincidir con el workflow elegido; un uso incorrecto produce prompts incoherentes.
- Licencia Apache 2.0 permite uso comercial, pero deben verificarse las condiciones del modelo base Gemma 4 y de MiniMax-H3, que no se detallan en la informacion disponible.
- No hay datos publicados de contexto maximo, latencia ni benchmarks numericos, lo que dificulta dimensionar un despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Wuli-art/Gemma4-for-MiniMax-H3-Prompt-Extend
- Modelo en ModelScope: https://modelscope.cn/models/Wuli-Art/Gemma4-for-Minimax-h3-Prompt-Extend
- Modelo base Gemma 4 12B IT: https://huggingface.co/google/gemma-4-12B-it
- MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Workflow FL2VA: https://huggingface.co/Wuli-art/Gemma4-for-MiniMax-H3-Prompt-Extend/blob/main/minimax_h3_gemma4_pe_fl2va.json
- Workflow Ref2VA: https://huggingface.co/Wuli-art/Gemma4-for-MiniMax-H3-Prompt-Extend/blob/main/minimax_h3_gemma4_pe_ref2va.json
- Demo interactivo comparativo: https://shark-console.oss-cn-shanghai.aliyuncs.com/wuli%2Fpublic%2Fopen_bench_20261109_fiveway_pick8_showcase.html
