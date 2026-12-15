# zrone/A3RP-7B-Extended

## Resumen

A3RP-7B-Extended es un modelo multimodal de vision-lenguaje desarrollado por el usuario zrone, especializado en el analisis y parseo de diagramas de reacciones quimicas. Se construye como un ajuste fino (fine-tune) del modelo base Qwen2.5-VL-7B-Instruct de Alibaba Qwen, adaptado especificamente para convertir diagramas de reacciones quimicas en representaciones estructuradas: una lista ordenada de flechas seguida de reacciones, donde cada reaccion agrupa las cajas delimitadoras (bounding boxes) de reactivos, condiciones y productos.

El modelo resuelve un problema concreto y poco cubierto por los modelos generalistas: la extraccion automatica de informacion estructurada a partir de figuras de articulos cientificos y patentes quimicas. Para ello, el autor combino datos sinteticos con diagramas reales procesados mediante RxnScribe y RobustRDP, segun indica la model card. El checkpoint incluye el codificador visual, el modelo de lenguaje, el procesador y el tokenizador completos, y se distribuye bajo licencia Apache 2.0.

Con aproximadamente 8.290 millones de parametros y un tamano de repositorio de 16,6 GB, el modelo hereda la arquitectura y las capacidades del Qwen2.5-VL-7B-Instruct, pero con un entrenamiento orientado a la tarea de reaction parsing. Es relevante para equipos de quimica computacional, mineria de literatura cientifica y digitalizacion de bases de datos de reacciones, donde la extraccion manual de diagramas es un cuello de botella costoso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (derivada de Qwen2.5-VL) |
| Parametros totales | 8.292.166.656 (~8,29 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base admite cuantizacion habitual GPTQ/AWQ/GGUF, pero no se confirma para este checkpoint) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen2.5-VL-7B-Instruct, un transformer multimodal que combina un codificador visual con un modelo de lenguaje de 7B parametros. El checkpoint A3RP-7B-Extended conserva el codificador visual, el modelo de lenguaje, el procesador y el tokenizador del modelo base, y ajusta el conjunto para la tarea de parseo de diagramas de reacciones quimicas.

Segun la model card, el entrenamiento combino diagramas sinteticos con diagramas reales procesados mediante RxnScribe y RobustRDP. El dataset asociado es zrone/A3RP y el trabajo cuenta con un paper (arXiv:2612.09038) y un repositorio de codigo (ZroneWu/A3RP-Code). La tarea de salida es una lista ordenada de flechas seguida de reacciones, donde cada reaccion agrupa las bounding boxes de reactivos, condiciones y productos. El proceso de inferencia recomendado usa una instruccion de "arrow self-prompting" y decodificacion greedy, y al decodificar directamente con Transformers se debe configurar `skip_special_tokens=False` para conservar la estructura de la salida. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Parseo de diagramas de reacciones quimicas: convierte una imagen de diagrama en una lista ordenada de flechas y reacciones con bounding boxes de reactivos, condiciones y productos.
- Generacion de texto y conversacion multimodal (heredadas del modelo base Qwen2.5-VL-7B-Instruct).
- Comprension de imagen y texto (pipeline image-text-to-text).
- Salida estructurada en coordenadas de imagen, pensada para post-procesado programatico.
- Capacidad de seguir instrucciones especificas de la tarea ("arrow self-prompting") con decodificacion greedy.
- Capacidades de tool calling, agentes, razonamiento multi-paso o thinking mode: no disponibles en la informacion proporcionada para este checkpoint (aunque el modelo base Qwen2.5-VL las soporta, no se confirma su preservacion tras el ajuste).
- Capacidades multilingues: no disponible.

## Casos de uso

- Digitalizacion de literatura quimica: extraer automaticamente reacciones de figuras en articulos cientificos y patentes, generando datos estructurados con bounding boxes para alimentar bases de datos de reacciones sin transcripcion manual.
- Mineria de patentes farmaceuticas: procesar diagramas de sintesis en patentes para identificar reactivos, condiciones y productos, acelerando la busqueda de rutas sinteticas y la vigilancia competitiva.
- Construccion de datasets de reacciones para entrenamiento de modelos quimicos: usar las salidas estructuradas (flechas y reacciones con coordenadas) como etiquetas para entrenar o validar modelos de prediccion de reacciones.
- Asistencia en revision sistematica: integrar el modelo en pipelines que extraen y normalizan reacciones de cientos de figuras, reduciendo el tiempo de revision manual en estudios de sintesis.
- Control de calidad de bases de datos quimicas: comparar las reacciones extraidas de diagramas con registros existentes para detectar discrepancias en reactivos o condiciones.
- Herramientas de escritorio o web para quimicos: incorporar el modelo en una interfaz que permita subir una imagen de diagrama y obtener un JSON con la reaccion parseada, usando el flujo `a3rp.predict` seguido de `a3rp.convert` del repositorio del autor.
- Extraccion de condiciones de reaccion para optimizacion: recuperar las condiciones (temperatura, catalizador, disolvente) asociadas a cada flecha para analisis estadistico de rutas sinteticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 16-17 GB solo para pesos, mas overhead de activaciones y del codificador visual; se recomienda al menos 24 GB de VRAM para inferencia comoda.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para precision completa con margen limitado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bf16 con margen ajustado; en GPUs de 16 GB requeriria cuantizacion (no confirmada para este checkpoint).
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y el flujo propio del repositorio A3RP-Code (`python -m a3rp.predict` y `python -m a3rp.convert`). No se confirma soporte de vLLM, llama.cpp u Ollama para este checkpoint.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| A3RP-7B-Extended | ~8,29B | no disponible | Parseo de diagramas de reacciones quimicas | Apache 2.0 | Hugging Face (zrone/A3RP-7B-Extended) |
| Qwen2.5-VL-7B-Instruct (modelo base) | ~8,29B | no disponible en esta ficha | Vision-lenguaje generalista | Apache 2.0 | Hugging Face (Qwen/Qwen2.5-VL-7B-Instruct) |
| RxnScribe (herramienta citada en el entrenamiento) | no disponible | no disponible | Extraccion de reacciones de diagramas | no disponible | no disponible |

El modelo se diferencia del Qwen2.5-VL-7B-Instruct base por su especializacion en reaction parsing con salida estructurada en coordenadas, a costa de perder (presumiblemente) generalidad en otras tareas visuales. RxnScribe aparece como componente del pipeline de entrenamiento, no como modelo directamente comparable en esta ficha. No se dispone de datos de benchmarks para una comparacion cuantitativa.

## Limitaciones y advertencias

- El modelo esta especializado en diagramas de reacciones quimicas; su rendimiento en otras tareas visuales o de texto puede degradarse respecto al Qwen2.5-VL-7B-Instruct original.
- Riesgo de alucinacion en la identificacion de reactivos, condiciones o productos cuando el diagrama tiene baja resolucion, solapamientos o notacion no estandar.
- La salida depende de la instruccion de "arrow self-prompting" y de la decodificacion greedy; usos fuera de ese flujo pueden producir estructuras invalidas.
- Al decodificar con Transformers directamente es necesario `skip_special_tokens=False` para conservar la estructura; omitirlo rompe el formato de salida.
- No hay informacion sobre sesgos, cobertura idiomatica ni evaluacion en diagramas fuera del dominio de entrenamiento (sinteticos + RxnScribe/RobustRDP).
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion y las condiciones del modelo base Qwen2.5-VL-7B-Instruct.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta; es un checkpoint reciente y poco validado por la comunidad, por lo que se recomienda evaluacion propia antes de usarlo en produccion.
- No se dispone de datos de contexto maximo, cuantizaciones soportadas ni benchmarks publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zrone/A3RP-7B-Extended
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Dataset: https://huggingface.co/datasets/zrone/A3RP
- Paper: https://arxiv.org/abs/2612.09038
- Codigo: https://github.com/ZroneWu/A3RP-Code
