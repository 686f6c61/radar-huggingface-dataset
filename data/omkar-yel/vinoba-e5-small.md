# Omkar-Yel/vinoba-e5-small

## Resumen
Vinoba-e5-small es una version reducida del modelo de embeddings intfloat/multilingual-e5-small, publicada por el usuario Omkar-Yel. Se trata de un modelo BERT multilingue orientado a extraccion de caracteristicas (feature-extraction), es decir, a generar representaciones vectoriales de texto para tareas de recuperacion y similitud semantica. La modificacion consiste en conservar unicamente los word pieces necesarios para ingles, hindi y marati, manteniendo los mismos vectores para texto escrito en esos tres idiomas, con la mitad del tamano de descarga.

El modelo se distribuye en formato ONNX cuantizado a int8, listo para su uso con transformers.js, lo que facilita la ejecucion en navegador o en entornos con recursos limitados. El repositorio ocupa aproximadamente 0,1 GB. Es relevante porque demuestra una tecnica senzilla de poda del vocabulario que reduce el peso del modelo sin alterar las salidas para los idiomas seleccionados.

No se dispone de informacion sobre el numero exacto de parametros tras la poda, la longitud de contexto efectiva ni datos de entrenamiento especificos del modelo base en la informacion proporcionada.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), heredada de intfloat/multilingual-e5-small |
| Parametros totales | no disponible |
| Parametros activos | no aplicable (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | en, hi, mr |
| Licencia | MIT |
| Formato de pesos | ONNX (cuantizado int8) |

## Arquitectura y entrenamiento
El modelo parte de intfloat/multilingual-e5-small, un codificador BERT multilingue entrenado para tareas de embeddings de texto. La version publicada por Omkar-Yel toma el ONNX int8 que Xenova preparo para transformers.js y aplica una reduccion del vocabulario: elimina los word pieces que no pertenecen a ingles, hindi (devanagari) y marati (devanagari), conservando unicamente los tokens utiles para esos tres idiomas. Segun el autor, el texto en esos scripts produce exactamente los mismos vectores que el modelo completo, porque las filas eliminadas de la matriz de embeddings nunca se activan para esos idiomas.

No se detalla el proceso de entrenamiento original (numero de tokens, composicion del dataset, uso de contrastive learning o fine-tuning) en la informacion disponible, aunque por su origen en multilingual-e5-small se trata de un modelo de embeddings de oraciones entrenado con objetivos de contraste. No se menciona el uso de RLHF ni de datos sinteticos en la informacion proporcionada.

## Capacidades
- Extraccion de embeddings de texto (feature-extraction) para ingles, hindi y marati.
- Generacion de vectores de similitud semantica para busqueda y recuperacion densa.
- Ejecucion en navegador y entornos JavaScript mediante transformers.js y ONNX.
- Inferencia cuantizada en int8 para reducir requisitos de memoria.
- No se describen capacidades de generacion de texto, razonamiento, tool calling, agentes ni vision.
- El modelo no incorpora modo de pensamiento (thinking) ni etiquetas think.

## Casos de uso
- Busqueda semantica multilingue en aplicaciones web: el modelo permite indexar y consultar documentos en ingles, hindi y marati desde el navegador con transformers.js, sin enviar datos a un servidor.
- Sistemas de recomendacion de contenido por similitud: al generar embeddings de articulos o productos, se pueden calcular vecinos mas cercanos para sugerir elementos relacionados en los tres idiomas soportados.
- Clasificacion de texto por similitud a prototipos: en lugar de entrenar un clasificador, se compara el embedding del texto con vectores de referencia por categoria, util para moderacion o etiquetado rapido.
- Recuperacion aumentada (RAG) en entornos limitados: al ser un ONNX int8 de 0,1 GB, puede desplegarse en dispositivos de borde o en funciones serverless para embeber fragmentos de documentos en ingles, hindi y marati.
- Deduplicacion y agrupacion de documentos: calcular embeddings y agrupar por similitud coseno permite detectar duplicados o noticias relacionadas en corpus multilingues.
- Asistentes de busqueda dentro de aplicaciones moviles: al integrarse con transformers.js, puede ejecutarse en el cliente para consultas semanticas sin conexion, reduciendo la latencia y protegiendo la privacidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: al ser un modelo int8 ONNX de aproximadamente 0,1 GB en disco, la memoria necesaria para inferencia es muy baja; no se proporciona una cifra exacta de VRAM.
- GPU recomendadas: no disponible; al ser un modelo pequeno puede ejecutarse en CPU sin problema.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU moderna e incluso en CPU, aunque no se especifican modelos concretos.
- Opciones de despliegue: transformers.js (principal), y en general cualquier runtime compatible con ONNX como ONNX Runtime; no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Vinoba-e5-small | no disponible | no disponible | en, hi, mr | MIT | ONNX int8 |
| intfloat/multilingual-e5-small | no disponible en la informacion | no disponible | multilingue | MIT | safetensors / ONNX |
| Xenova/multilingual-e5-small | no disponible | no disponible | multilingue | MIT | ONNX int8 |

En la informacion disponible no se detallan parametros ni contexto de los modelos comparables; la diferencia principal de Vinoba-e5-small frente a ellos es la reduccion del vocabulario a tres idiomas y el menor tamano de descarga.

## Limitaciones y advertencias
- Solo soporta ingles, hindi y marati; el texto en otros idiomas no producira embeddings utiles porque los word pieces correspondientes se han eliminado.
- Al ser una poda del vocabulario, cualquier token fuera de esos tres idiomas se mapeara a tokens desconocidos o se eliminara, degradando la calidad de las representaciones.
- No se han publicado evaluaciones de rendimiento ni benchmarks, por lo que no hay evidencia cuantitativa de la calidad de los embeddings tras la poda.
- La licencia MIT permite uso comercial, pero se recomienda verificar las condiciones del modelo base y del ONNX de Xenova.
- El modelo es de extraccion de caracteristicas, no un generador de texto; no debe usarse para tareas de generacion ni de razonamiento.
- Riesgo de alucinacion no aplicable en sentido estricto, pero los embeddings pueden producir similitudes erroneas en dominios muy especializados.
- No se especifica la longitud maxima de secuencia; conviene consultar la del modelo base antes de usarlo con textos largos.

## Enlaces
- Hugging Face: https://huggingface.co/Omkar-Yel/vinoba-e5-small
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- ONNX de referencia: https://huggingface.co/Xenova/multilingual-e5-small
