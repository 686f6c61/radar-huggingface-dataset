# Twu31/MOBIUS-1-30B-INT4-W4A16-G64-LowLatency

## Resumen
MOBIUS-1-30B-INT4-W4A16-G64-LowLatency (receta R7 de LowLatency) es una cuantización post-entrenamiento en INT4 con grupo de 64 (W4A16) del modelo multimodal vllm-sr/mobius-1, publicada por el usuario Twu31. Se trata de un "decision model" orientado a tareas de clasificación y enrutamiento de opciones: dado un texto o una imagen, devuelve una puntuación sobre un conjunto de alternativas en una sola pasada de forward, con la etiqueta de pipeline zero-shot-classification.

La receta cuantiza las 416 proyecciones textuales a INT4 (pesos) manteniendo activaciones en BF16, la torre de visión original y la cabeza de decisión en FP32. El repositorio ocupa 19,9 GB, reduciendo un 65 % el almacenamiento frente a los 56,87 GB del original en BF16. Incluye un kernel opcional en Triton que fusiona el desempaquetado INT4 con la multiplicación matricial.

Su relevancia reciente radica en la latencia: con el kernel Triton, sobre una RTX 6000 Ada y batch 1, el tiempo mediano de decisión baja de 1.707 a 323 ms en enrutamiento corto (5,28x) y de 1.785 a 468 ms en QA sobre imagen (3,82x). La receta también publica los ficheros para reconstruir el checkpoint desde BF16 y un kit de evaluación con 328 entradas de texto reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No detallada en la ficha; el modelo base usa el tipo muse_glimmer, con torre de vision y cabeza de decision FP32 |
| Parametros totales | 30B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible; la evaluacion cubre entradas de hasta 32.768 tokens |
| Tipos de cuantizacion | INT4 W4A16 con grupo de 64 aplicado a 416 proyecciones de texto; activaciones en BF16; vision y cabeza en precision original (BF16/FP32); compatible con compressed-tensors |
| Idiomas soportados | No disponibles; los ejemplos y las evaluaciones publicadas usan entradas en chino |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers, con codigo personalizado) |

## Arquitectura y entrenamiento
El modelo base vllm-sr/mobius-1 se clasifica como muse_glimmer, un modelo multimodal de entrada imagen-texto que produce decisiones (clasificación de opciones) en lugar de texto generativo libre. Esta publicacion es una cuantizacion post-entrenamiento: no se describe un reentrenamiento, sino una receta de calibracion que fija para cada una de las 416 proyecciones del bloque de texto un grupo de cuantizacion de 64 elementos. Las proyecciones se dividen en dos conjuntos: 320 proyecciones heredadas de una receta previa (R3) ponderada hacia vision, y 96 proyecciones de capas intermedias calibradas con una mezcla equilibrada de peticiones cortas, ejemplos de enrutamiento, imagenes y texto largo.

La novedad tecnica principal es el kernel opcional en Triton, que desactiva por defecto y que fusiona el desempaquetado INT4 y la multiplicacion matricial. El repositorio incluye tambien los ficheros de receta para reconstruir el checkpoint desde el snapshot BF16 original sin partir de otro INT4, y un kit de evaluacion con 328 entradas de texto para comparar checkpoints en el propio hardware.

## Capacidades
- Clasificacion y enrutamiento de opciones en una sola pasada: la API `model.decide()` devuelve la probabilidad de cada alternativa (por ejemplo, decidir entre "consulta de meteorologia" y "reproducir musica").
- Entrada multimodal: acepta texto o imagen y responde a preguntas de eleccion sobre imagenes.
- Manejo de contextos largos: la evaluacion publicada incluye entradas de 8.192 y 32.768 tokens para tareas de tipo registro contable (ledgers) y decision sobre saldos.
- Clasificacion zero-shot: puntua criterios definidos en tiempo de inferencia, sin reentrenar la cabeza.
- Salida de probabilidades por opcion, util para umbralizar decisiones y encadenar con logica de aplicacion.
- Idoneidad para decisiones encadenadas de agentes: la salida de la decision define la siguiente llamada de herramienta, aunque el modelo no verifica que la herramienta se ejecute correctamente.
- Multilingue: no disponible como dato oficial; las evaluaciones y el ejemplo de uso estan en chino.

## Casos de uso
- Enrutamiento de intenciones en asistentes conversacionales: el modelo puntua alternativas como "agenda", "busqueda web" o "control de dispositivo" en una sola pasada; con el kernel Triton y entradas cortas responde en torno a 323 ms medianos en una RTX 6000 Ada, lo que permite servir como router en tiempo cuasi real por delante de un LLM generativo.
- Atencion al cliente automatizada: la evaluacion "spoken-style intent" obtiene 138/160 aciertos, adecuada para pre-clasificar conversaciones en chino antes de derivarlas a una cola o a un modelo generativo.
- Clasificacion de imagenes con criterios definidos en inferencia: la evaluacion "image QA" obtiene 147/160 en INT4 oficial y 145/160 en la receta R2; util para triaje visual o seleccion de la vista que corresponde a una pregunta.
- Procesamiento de registros contables o inventarios extensos: con entradas de 8.000 a 32.000 tokens, el modelo puede calcular saldos sobre listas de movimientos; el fabricante reporta 48/48 aciertos cuando un preprocesado reordena cinco registros activos al final, y 10/48 en orden original a 8K, lo que lo hace apto solo con preprocesado.
- Verificacion sobre imagenes en pipelines documentales: la torre de vision completada ayuda a decidir entre opciones ante escaneos o fotos, con la cabeza FP32 para mantener la calibracion de las probabilidades.
- Agentes con seleccion de herramienta: dado un mensaje de usuario, elegir entre varias funciones expuestas; la salida se usa como condicion para llamar a la API correspondiente, manteniendo la logica fuera del modelo.
- Seleccion entre respuestas de varios modelos (juez ligero): el modelo puede puntuar alternativas textuales definiendo cada una como un criterio; las 328 entradas del kit de evaluacion sirven para medir estabilidad de esa decision en el propio hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La tabla que sigue resume los resultados de tareas internas del autor, no benchmarks estandar como MMLU o HumanEval. Se incluyen como contexto de la receta:

| Checkpoint | Intencion hablada /160 | Ambas correctas /80 | 8K /24 | 32K /24 | QA sobre imagen /160 | Intencion corta /72 |
|---|---:|---:|---:|---:|---:|---:|
| INT4 oficial (G128) | 139 | 59 | 6 | 3 | 147 | 59 |
| G64 R1 | 135 | 55 | 6 | 3 | 146 | 58 |
| G64 R2 | 138 | 58 | 8 | 4 | 145 | 58 |
| G64 R3 | 137 | 57 | 5 | 4 | 145 | 58 |
| G64 R4 | 138 | 58 | 3 | 3 | 145 | 58 |
| G64 R5 | 136 | 56 | 7 | 3 | 145 | 58 |
| G64 R6 | 137 | no disponible | no disponible | no disponible | no disponible | no disponible |
| G64 R7 (esta) | 138 | no disponible | 10 | no disponible | no disponible | no disponible |

El autor indica que en R7 con un selector de preprocesado que reordena cinco registros al final se alcanza 48/48 en la tarea de registros a 8K y 32K.

Latencia medida por el autor (batch 1, RTX 6000 Ada, R7 frente a INT4 oficial):

| Entrada | Implementacion | INT4 oficial P50 / P95 (ms) | R7 P50 / P95 (ms) |
|---|---|---:|---:|
| Enrutamiento corto | Por defecto | 1.704,6 / 1.706,8 | 1.707,5 / 1.708,8 |
| QA sobre imagen | Por defecto | 1.781,9 / 1.819,8 | 1.784,7 / 1.829,6 |
| Inventario 8K | Por defecto | 6.437,1 / 6.456,0 | 6.463,3 / 6.485,8 |
| Inventario 32K | Por defecto | 25.332,5 / 25.381,7 | 25.382,3 / 25.444,5 |
| Enrutamiento corto | Triton | 317,8 / 330,1 | 323,3 / 337,4 |
| QA sobre imagen | Triton | 469,2 / 521,6 | 467,6 / 535,1 |

## Requisitos de hardware
- VRAM estimada: el repo pesa 19,9 GB en safetensors; en la practica hay que anadir la cache KV del contexto, la torre de vision y la cabeza FP32. El autor no publica cifras de VRAM; como referencia, 24 GB son insuficientes para el peor caso con contexto largo y 40-48 GB son un margen razonable.
- GPU recomendadas por el autor: RTX 6000 Ada (usada para las mediciones); el kernel Triton requiere CUDA y una GPU compatible con Triton. No se enumeran otras tarjetas.
- Cabe en consumer GPU: no disponible como afirmacion del autor. El peso en disco de 19,9 GB sugiere que con 24 GB de VRAM puede caber en inferencia limitada con contexto corto, pero no esta verificado ni se recomienda.
- Opciones de despliegue: transformers con `trust_remote_code` y `device_map="cuda"`, `dtype=torch.bfloat16` y `extensions=False`; el paquete incluye el modulo `runtime.fused_decide` con `selftest()` e `install()` para activar el kernel Triton. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 323 ms medianos en enrutamiento corto con Triton; 468 ms en QA sobre imagen; 1.707 ms sin Triton en enrutamiento corto; 25,4 s medianos en inventarios de 32K. Medidas con batch 1, un cliente caliente y sin incluir carga, red, cola ni ejecucion de herramientas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Twu31/MOBIUS-1-30B-INT4-W4A16-G64-LowLatency | 30B (sin verificar) | Hasta 32K en evaluacion (maximo no disponible) | INT4 W4A16 grupo 64 | No disponible | Kernel Triton opcional; foco en baja latencia |
| vllm-sr/mobius-1-INT4 | 30B (sin verificar) | Igual que el modelo base | INT4 G128 | No disponible | Mismo rendimiento similar, sin kernel Triton; ligeramente mas preciso en intencion hablada (139/160) |
| vllm-sr/mobius-1 (BF16) | 30B (sin verificar) | Igual que el modelo base | BF16 | No disponible | 56,87 GB; referencia de calidad sin perdida |

No se dispone de datos publicados de otros modelos comparables para esta entrada, y el pipeline zero-shot-classification con decision en una pasada no encaja en la categoria de LLM generativos.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; no se ha publicado informacion sobre composicion del corpus de calibracion ni sesgos del modelo base.
- Riesgo de alucinacion: en tareas de decision sobre registros extensos la precision cae drasticamente; el autor reporta 10/48 en orden original a 8K y 48/48 solo tras un preprocesado. Las decisiones sobre saldos no deben tomarse como verificadas.
- Contexto y idioma: la evaluacion se limita a chino y no se ha validado en otros idiomas; el contexto maximo no esta documentado, y las entradas de 32K tardan decenas de segundos sin el kernel.
- Licencia no disponible: el uso comercial no puede asumirse; hay que consultar la licencia del modelo base vllm-sr/mobius-1 y confirmarla con el autor.
- Requiere codigo personalizado: el uso exige `trust_remote_code=True`, con codigo Python propio del repo; hay que revisarlo antes de habilitarlo.
- La precision del checkpoint INT4 oficial es ligeramente superior a esta receta en algunas tareas (139/160 frente a 138/160 en intencion hablada); la ganancia de R7 esta en latencia con Triton y en el rendimiento en registros largos con preprocesado.
- El kernel Triton esta desactivado por defecto, requiere calentar el modelo antes de servir y cambiar la probabilidad de opciones hasta 0,0105; hay que revisar los umbrales de decision.
- El modelo puntua alternativas; no verifica que la accion derivada se ejecute ni que una herramienta haya tenido exito. La logica de aplicacion debe asumir esa comprobacion.
- Las latencias son de un unico cliente, batch 1 y una RTX 6000 Ada; el rendimiento a mayor concurrencia o en otras GPU no esta publicado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Twu31/MOBIUS-1-30B-INT4-W4A16-G64-LowLatency
- Modelo base: https://huggingface.co/vllm-sr/mobius-1/tree/e8a96166e1260f4b3fde02396505a7c369d44ea6
- Checkpoint INT4 oficial: https://huggingface.co/vllm-sr/mobius-1-INT4/tree/29f113073eb92b5894312f5a044946994edd5ed9
- Documentacion de runtime: runtime/README.md (en el repositorio)
- Documentacion de receta: recipe/USAGE.md (en el repositorio)
- Kit de evaluacion: evaluation/README.md (en el repositorio)
