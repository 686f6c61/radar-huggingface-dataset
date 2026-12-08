# XinchengTan/nsdl-3b-sft-viki

## Resumen

NSDL 3B (SFT) es un checkpoint de investigacion publicado por Xincheng Tan (junto con Ke Wang, Yining Di y Minfeng Zhu) como parte del articulo "NSDL: Neuro-Symbolic Division of Labor for Multi-Robot Task Planning" (arXiv:2611.16671). Se trata de un ajuste fino supervisado (SFT) del modelo multimodal Qwen2.5-VL-3B-Instruct, orientado especificamente a la planificacion de tareas en entornos multi-robot. El modelo combina percepcion visual y razonamiento linguistico para descomponer objetivos de alto nivel en secuencias de acciones ejecutables por distintos robots.

El checkpoint corresponde a la fila "NSDL 3B (SFT)" de la Tabla I del articulo y se distribuye en bfloat16, el tipo de dato que utiliza el cargador de evaluacion. Los pesos suman 4.065.787.904 parametros (aproximadamente 4,07 mil millones, por encima de los 3B nominales del nombre comercial) y ocupan 8,1 GB en el repositorio, repartidos en dos ficheros safetensors.

Es relevante porque ejemplifica el uso de modelos vision-lenguaje pequenos como nucleo linguistico de un sistema neuro-simbolico de planificacion multi-robot: el modelo actua como componente de razonamiento dentro de una arquitectura mayor (NSDL) que combina el LLM con un planificador simbolico. Su licencia Qwen Research limita el uso a investigacion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (Qwen2.5-VL), ajuste fino SFT sobre Qwen2.5-VL-3B-Instruct |
| Parametros totales | 4.065.787.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-VL-3B-Instruct; consultar model card del modelo base) |
| Tipos de cuantizacion | pesos publicados en bfloat16; no se documentan otras variantes (GGUF, AWQ, GPTQ) en el repositorio |
| Idiomas soportados | no disponible |
| Licencia | Qwen Research License (uso no comercial de investigacion), heredada del modelo base |
| Formato de pesos | safetensors (2 shards, bfloat16) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) del Qwen2.5-VL-3B-Instruct, un transformer multimodal que procesa imagenes y texto para generar respuestas. La componente visual y el tokenizador (con `preprocessor_config.json` y `video_preprocessor_config.json`) se conservan del modelo base, de modo que el checkpoint mantiene la capacidad de recibir entradas image-text-to-text. El ajuste se orienta a la tarea de planificacion multi-robot dentro del marco NSDL (Neuro-Symbolic Division of Labor), donde el modelo linguistico propone y estructura planes que un componente simbolico valida o ejecuta.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de SFT ni si se aplicaron tecnicas de RLHF o DPO adicionales. El articulo (arXiv:2611.16671) es la referencia para los detalles del procedimiento; el repositorio de codigo (github.com/Xincheng-Tan/NSDL) contiene los scripts de evaluacion (`nsdl/` y `scripts/eval_lnsdl_agentic_viki_l2.py`) y las flags de evaluacion. Los pesos se almacenan en bfloat16 para coincidir con el dtype del cargador de evaluacion del articulo.

## Capacidades

- Generacion de texto y razonamiento linguistico sobre instrucciones de planificacion.
- Percepcion visual: entrada image-text-to-text heredada de Qwen2.5-VL (imagenes y, segun la configuracion del modelo base, video).
- Planificacion de tareas multi-robot: descomposicion de objetivos en subtareas y asignacion entre robots, objetivo central del ajuste.
- Razonamiento agentico de multiples pasos en el contexto del marco NSDL (el modelo actua como agente dentro de un bucle de planificacion).
- Soporte de tool calling / function calling: no documentado explicitamente para este checkpoint en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito (thinking): no documentado.

## Casos de uso

- Planificacion de misiones multi-robot en investigacion: el modelo recibe una descripcion del entorno (posiblemente con imagenes) y un objetivo de alto nivel, y genera un plan de subtareas que el planificador simbolico de NSDL valida y distribuye entre robots.
- Evaluacion comparativa de sistemas neuro-simbolicos: sirve como linea base "NSDL 3B (SFT)" de la Tabla I del articulo para medir la contribucion del ajuste fino frente a otros componentes.
- Reproducibilidad de resultados academicos: cargar el checkpoint con el codigo del repositorio permite replicar exactamente los experimentos del articulo con el dtype bfloat16 previsto.
- Prototipado de asistentes de coordinacion de flotas: en laboratorio, el modelo puede generar borradores de asignacion de tareas para validar arquitecturas de coordinacion antes de invertir en modelos mayores.
- Investigacion en grounding visual para robotica: al conservar la torre visual de Qwen2.5-VL, permite estudiar como el modelo interpreta escenas e instrucciones para derivar acciones.
- Docencia y experimentacion con modelos VLM pequenos: sus ~4,07 mil millones de parametros y 8,1 GB en bfloat16 lo hacen manejable en entornos de laboratorio con una sola GPU de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El articulo referencia una Tabla I con la fila "NSDL 3B (SFT)", pero los valores numericos no se incluyen en la informacion proporcionada; deben consultarse en arXiv:2611.16671.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8-9 GB solo para pesos, mas memoria para activaciones y cache KV; en la practica, 16-24 GB de VRAM resultan holgados para contexto moderado.
- Cuantizacion a 8 bits: alrededor de 4-5 GB de pesos; a 4 bits, alrededor de 2,5-3 GB (no se distribuyen variantes cuantizadas oficiales; habria que generarlas).
- GPU recomendadas: A100 40/80 GB o H100 para evaluacion por lotes y contexto largo; RTX 4090 (24 GB) o RTX A6000 (48 GB) para inferencia interactiva en bfloat16.
- GPU de consumo: cabe en RTX 4090, RTX 3090 (24 GB) y, con cuantizacion, en GPUs de 12-16 GB como RTX 4070 Ti o RTX 4080.
- Opciones de despliegue: transformers (libreria indicada en el repositorio), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y potencialmente vLLM o llama.cpp si se generan pesos compatibles; el flujo oficial de evaluacion es el codigo de github.com/Xincheng-Tan/NSDL.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NSDL 3B (SFT) | 4,07 B | no disponible | imagen-texto | Qwen Research (no comercial) | Hugging Face, 40 descargas |
| Qwen2.5-VL-3B-Instruct (base) | ~3,75 B | no disponible aqui | imagen-texto | Qwen Research | Hugging Face, ampliamente usado |
| Qwen2.5-VL-7B-Instruct | ~8 B | no disponible aqui | imagen-texto | Qwen Research / Apache segun variante | Hugging Face |

La comparacion cuantitativa de rendimiento con alternativas no esta disponible en la informacion proporcionada. Frente al modelo base, NSDL 3B (SFT) anade el ajuste especifico para planificacion multi-robot, pero hereda sus limitaciones y su licencia.

## Limitaciones y advertencias

- Licencia Qwen Research: uso exclusivamente no comercial de investigacion; cualquier uso comercial requiere autorizacion aparte de Qwen/Alibaba.
- Modelo de investigacion con 40 descargas y 0 likes: ecosistema minimo, poca validacion externa y sin garantias de mantenimiento.
- Especificamente ajustado para planificacion multi-robot dentro del marco NSDL; su rendimiento fuera de ese dominio (chat general, codigo, matematicas) puede degradarse respecto al modelo base.
- No se documentan idiomas soportados; el comportamiento multilingue es incierto y debe validarse empiricamente.
- Riesgo de alucinacion inherente a los modelos de ~4B, especialmente en la generacion de planes con restricciones fisicas o de seguridad; el componente simbolico del sistema NSDL mitiga pero no elimina este riesgo.
- No se distribuyen pesos cuantizados oficiales; generar variantes GGUF/AWQ queda a cargo del usuario y puede alterar el comportamiento evaluado en el articulo.
- La evaluacion oficial requiere el codigo del repositorio y el dtype bfloat16; usar otra configuracion puede invalidar la reproducibilidad de los resultados del articulo.
- No se detallan sesgos conocidos ni composicion del dataset de entrenamiento, lo que dificulta auditar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XinchengTan/nsdl-3b-sft-viki
- Articulo: https://arxiv.org/abs/2611.16671
- Codigo: https://github.com/Xincheng-Tan/NSDL
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct/blob/main/LICENSE
