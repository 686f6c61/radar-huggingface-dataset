# withstaticTai/ADOPD

## Resumen

ADOPD es un modelo multimodal de tipo imagen-texto a texto obtenido por ajuste fino (fine-tuning) de Qwen/Qwen3-VL-4B-Instruct, publicado por el usuario withstaticTai. Acompana al articulo "ADOPD: Reference-Privileged On-Policy Distillation for MLLM-Based Industrial Anomaly Detection" (arXiv:2608.09789), cuyo objetivo es la deteccion de anomalias industriales (IAD) mediante modelos de lenguaje multimodal de gran tamano (MLLM).

La idea central del trabajo es que las imagenes de referencia que normalmente se recuperan y procesan en tiempo de inferencia pueden utilizarse como informacion privilegiada durante el entrenamiento: el estudiante genera rollouts que se evaluan frente a una referencia coincidente y frente a un control no coincidente, de modo que la comparacion con la referencia actua a la vez como direccion de destilacion y como senal de fiabilidad. El resultado es un modelo que, en despliegue, solo necesita la imagen de consulta, sin recuperacion adicional de referencias.

El modelo tiene 4.826.771.968 parametros y se distribuye en formato safetensors bajo licencia Apache-2.0. Su relevancia practica reside en que reduce la infraestructura necesaria para inspeccion visual automatizada: un unico modelo de ~4,8 mil millones de parametros que compara implicitamente contra patrones normales aprendidos, en lugar de un pipeline con recuperacion de referencias y un MLLM separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3-VL, base Qwen/Qwen3-VL-4B-Instruct) |
| Parametros totales | 4.826.771.968 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (segun la model card; el resto no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamano del repositorio: 19,3 GB) |

## Arquitectura y entrenamiento

ADOPD parte de Qwen/Qwen3-VL-4B-Instruct, un modelo de vision-lenguaje de aproximadamente 4,8 mil millones de parametros, y lo ajusta mediante un marco de destilacion on-policy con referencias privilegiadas. En este esquema, las imagenes de referencia no forman parte de la entrada en inferencia: se usan solo durante el entrenamiento para evaluar los rollouts generados por el estudiante. Cada rollout se contrasta con una referencia coincidente (matched) y con un control no coincidente (mismatched), lo que permite derivar simultaneamente una direccion de aprendizaje y una ponderacion de la fiabilidad de esa direccion.

El articulo describe el metodo como "Calibrated Reference-Privileged On-Policy Distillation". No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon etapas de RLHF o DPO. Si se referencia un conjunto de datos de entrenamiento publico, ADOPD-Dataset-6K, alojado en Hugging Face, cuyo nombre sugiere del orden de 6.000 ejemplos, aunque el contenido y la composicion no estan descritos en la informacion proporcionada.

## Capacidades

- Generacion de texto e imagen-texto a texto: el pipeline declarado es image-text-to-text y el modelo acepta mensajes con imagenes y texto combinados.
- Razonamiento visual orientado a inspeccion: deteccion de desviaciones finas respecto a patrones visuales normales, que es la tarea objetivo del ajuste.
- Deteccion de anomalias industriales en modo solo consulta (query-only): no requiere recuperar ni adjuntar imagenes de referencia en el momento de la inferencia.
- Conversacion multi-turno: etiquetado como "conversational" en los metadatos del Hub.
- Compatibilidad con plantillas de chat de Qwen: el ejemplo de uso emplea `apply_chat_template` con contenido multimodal.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: la model card declara unicamente ingles; no se documentan otros idiomas.
- Modo "thinking" o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Inspeccion visual en linea de produccion: el modelo recibe la imagen de una pieza o producto y devuelve una descripcion o etiqueta indicando si presenta una desviacion respecto a la apariencia normal. Es adecuado porque el ajuste ADOPD internaliza la comparacion con referencias, de modo que la linea de produccion no necesita mantener un banco de imagenes de referencia ni un paso de recuperacion por cada consulta.
- Control de calidad en fabricacion discreta: en celdas con variabilidad de iluminacion y angulo, el modelo puede usarse como primer filtro para marcar piezas sospechosas y derivar solo esas a inspeccion humana o a un sistema de vision dedicado.
- Analisis de defectos superficiales en materiales: rayaduras, manchas, abolladuras o discontinuidades de textura que requieren comparar contra un patron; el modelo puede generar una descripcion textual del defecto que alimente un sistema de trazabilidad o de ticket automatico.
- Clasificacion y triaje de imagenes en almacen: revision de embalajes, etiquetas o precintos para detectar danos o ausencias, con salida en lenguaje natural que se integra en un ERP o en un panel de operaciones.
- Asistente de inspeccion para operarios: interfaz conversacional en la que el operario sube una foto de la pieza y pregunta por posibles anomalias; el etiquetado "conversational" y el soporte de plantilla de chat permiten mantener el contexto de la conversacion.
- Generacion de informes de no conformidad: a partir de la imagen y de la respuesta del modelo, construir borradores de informe con la descripcion de la desviacion observada, reduciendo el trabajo manual de documentacion.
- Investigacion en destilacion on-policy multimodal: el modelo y el dataset asociado sirven como referencia reproducible para estudiar como incorporar informacion privilegiada en el entrenamiento de MLLM sin coste en inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas especificas de deteccion de anomalias (por ejemplo AUROC o PRO), y el resumen del articulo tampoco aporta cifras numericas en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): aproximadamente 9,7 GB solo para pesos, mas el coste de activaciones y del procesador de vision; en la practica, del orden de 11-13 GB para lotes pequenos.
- VRAM estimada con cuantizacion de 8 bits: del orden de 5-6 GB de pesos, mas overhead.
- VRAM estimada con cuantizacion de 4 bits: del orden de 3 GB de pesos, mas overhead; no hay variantes GGUF publicadas por el autor, por lo que habria que generarlas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para servicio concurrente; tambien es viable en GPU de consumo con 24 GB (RTX 3090, RTX 4090) en BF16 con lotes pequenos.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o superiores en BF16 con cuidado en el tamano de lote; en 12 GB seria necesario cuantizar.
- Opciones de despliegue: Transformers con `AutoModelForMultimodalLM` y `device_map="auto"` (metodo documentado en la model card); vLLM, TGI, llama.cpp u Ollama no estan documentados para este modelo en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ADOPD (withstaticTai) | 4,83 B | no disponible | MLLM ajustado para deteccion de anomalias industriales | Apache-2.0 | Hugging Face (63 descargas, 0 likes) |
| Qwen/Qwen3-VL-4B-Instruct | ~4 B | no disponible | MLLM generalista de vision-lenguaje | Apache-2.0 | Hugging Face |
| Qwen3-VL-4B (base) | ~4 B | no disponible | MLLM generalista, sin ajuste instruccional | Apache-2.0 | Hugging Face |
| Otros MLLM de ~4 B para IAD | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa mas directa es con su modelo base Qwen/Qwen3-VL-4B-Instruct: misma familia y tamano, pero ADOPD incorpora el ajuste especifico para deteccion de anomalias con referencias privilegiadas. No se dispone de datos de rendimiento comparativo entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy especifico: el ajuste esta orientado a deteccion de anomalias industriales; el rendimiento en tareas generales de vision-lenguaje puede degradarse respecto al modelo base y no se documenta.
- Idioma: la model card declara unicamente ingles; no hay evidencia de soporte para castellano ni para otros idiomas.
- Riesgo de alucinacion: como MLLM, puede describir defectos inexistentes o pasar por alto desviaciones sutiles; en un contexto industrial conviene acompanarlo de umbrales y verificacion humana.
- Ausencia de metricas: no se publican benchmarks ni tasas de falsos positivos/negativos en la informacion disponible, lo que dificulta justificar su uso en produccion sin evaluacion propia.
- Contexto no documentado: se desconoce la longitud maxima de contexto, relevante para conversaciones multi-turno o imagenes de alta resolucion.
- Licencia Apache-2.0: permite uso comercial, pero no se documentan terminos adicionales del autor ni del modelo base; conviene revisar la licencia de Qwen3-VL-4B-Instruct por si impone condiciones adicionales.
- Madurez del proyecto: el modelo tiene 63 descargas y 0 likes, y el repositorio ocupa 19,3 GB; no hay senales de mantenimiento ni de comunidad que respalden su estabilidad.
- Referencias no disponibles en despliegue: por diseno, el modelo no recibe imagenes de referencia en inferencia; si el dominio cambia mucho respecto a los patrones vistos en entrenamiento, no hay mecanismo para corregirlo en caliente sin reentrenar.
- No se documentan cuantizaciones oficiales, lo que anade riesgo al desplegar en hardware limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/withstaticTai/ADOPD
- Articulo: https://arxiv.org/abs/2608.09789
- Codigo: https://github.com/withTai/ADOPD
- Dataset de entrenamiento: https://huggingface.co/datasets/withstaticTai/ADOPD-Dataset-6K
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
