# xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GGUF es una cuantizacion GGUF de terceros del modelo DeepSeek V4.1 Flash 1214, publicada por el usuario xiaobaiyuan666 (XBY) el 15 de diciembre de 2026. Se trata de una variante "uncensored" (sin las capas de rechazo habituales) del modelo base, cuantizada en formato UD-IQ2_XXS con un peso total de 301,6 GB en el repositorio. El modelo tiene 748.494.643.824 parametros segun los metadatos del Hub y pipeline `image-text-to-text`, lo que indica capacidad multimodal de entrada de imagen y texto.

La relevancia de esta ficha radica en que es una cuantizacion agresiva (UD-IQ2_XXS, aproximadamente 2 bits por peso) de un modelo de casi 750.000 millones de parametros, lo que permite ejecutarlo en hardware mucho mas modesto que el modelo original en BF16, aunque con perdida de precision. El autor reporta pruebas funcionales en un servidor AMD EPYC 9575F con 16 hilos de CPU, obteniendo 12,95 tokens/s tras la primera respuesta y 10,51 tokens/s de extremo a extremo en generacion corta (64 tokens).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 748.494.643.824 (~748,5 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; las pruebas del autor usan 4096 tokens |
| Tipos de cuantizacion | GGUF UD-IQ2_XXS; proyecciones XBY en Q8_0; proyector de vision en BF16; expertos enrutados en precision mixta heredada del modelo base |
| Idiomas soportados | no disponible (la model card menciona pruebas de extraccion en chino) |
| Licencia | MIT |
| Formato de pesos | GGUF (multiples shards) + mmproj-BF16.gguf para vision |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo original DeepSeek V4.1 Flash 1214. Los metadatos indican que es un modelo multimodal de tipo image-text-to-text con aproximadamente 748,5 mil millones de parametros. La cuantizacion conserva los expertos enrutados en precision mixta del modelo base y el proyector de vision en BF16, lo que sugiere una arquitectura con componentes tipo mixture-of-experts (MoE) y un encoder/proyector de vision separado, aunque no se confirma explicitamente.

El proceso de cuantizacion es de terceros: XBY parte de su propia variante "uncensored" (xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored) y de la cuantizacion comunitaria de Unsloth (unsloth/DeepSeek-V4.1-Flash-1214-GGUF). La model card indica que 54 proyecciones de XBY usan Q8_0, incluidas 20 que originalmente estaban en Q5_K o Q6_K, y que el cuarto shard GGUF fue reempaquetado con offsets actualizados. Se menciona el uso de imatrix en los tags. No se dispone de informacion sobre el dataset de entrenamiento ni sobre el proceso de ajuste (RLHF/DPO) del modelo original.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag `conversational`).
- Entrada multimodal image-text-to-text: procesamiento de imagenes junto con texto mediante el proyector de vision BF16.
- Razonamiento aritmetico y resolucion de problemas matematicos (segun las pruebas del autor).
- Extraccion de informacion en chino y tareas de recuperacion/retrieval.
- Analisis de parametros de herramientas (tool parameter parsing), lo que sugiere soporte de function calling.
- Reconocimiento de imagenes (image recognition), segun las pruebas reportadas.
- Variante "uncensored": el autor advierte que el modelo aun puede rechazar peticiones y producir respuestas incorrectas o inseguras.
- No se dispone de informacion sobre modo de razonamiento explicito (etiquetas think), soporte de audio ni capacidades de agentes multi-paso.

## Casos de uso

- Procesamiento de documentos con imagenes: el modelo puede recibir capturas, escaneos o diagramas junto con instrucciones de texto para extraer datos estructurados, aprovechando su pipeline image-text-to-text y el proyector de vision en BF16.
- Asistencia en entornos con restricciones de censura: al ser una variante "uncensored", puede emplearse en investigacion sobre seguridad de modelos, evaluacion de sesgos o generacion de contenido creativo sin filtros, siempre bajo responsabilidad del operador.
- Analisis de imagenes en servidores sin GPU: la cuantizacion UD-IQ2_XXS permite ejecutar el modelo en CPU (el autor lo probo en un AMD EPYC 9575F con 16 hilos), lo que facilita despliegues en infraestructura sin aceleradores.
- Extraccion de informacion multilingue: las pruebas del autor incluyen extraccion en chino, por lo que puede usarse en pipelines de procesamiento de documentos en ese idioma.
- Generacion de codigo y parsing de herramientas: el soporte de tool parameter parsing permite integrarlo en flujos de function calling y automatizacion de tareas.
- Prototipado de asistentes conversacionales: con 4096 tokens de contexto en las pruebas del autor, es adecuado para dialogos cortos y tareas de retrieval en entornos de desarrollo.
- Evaluacion comparativa de cuantizaciones: sirve como caso de estudio para medir el impacto de la cuantizacion a ~2 bits en un modelo de ~748,5 mil millones de parametros.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). El autor reporta unicamente metricas de rendimiento de inferencia en su servidor (AMD EPYC 9575F, 16 hilos de CPU, contexto de 4096 tokens, un slot, peticiones cortas de 64 tokens, mediana de 3 ejecuciones):

| Metrica | Valor |
|---|---|
| Primera respuesta | 1173,60 ms |
| Tasa estimada tras la primera respuesta | 12,95 tokens/s |
| Generacion de extremo a extremo | 10,51 tokens/s |

El autor indica que las 5 pruebas funcionales (aritmetica, extraccion en chino, retrieval, parsing de parametros de herramientas y reconocimiento de imagenes) fueron superadas, pero no se aportan puntuaciones cuantitativas de calidad.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio ocupa 301,6 GB en GGUF UD-IQ2_XXS; se necesita al menos esa cantidad de memoria (RAM del sistema o VRAM) mas el proyector de vision BF16 y el overhead de contexto. No se dispone de cifras oficiales de VRAM minima.
- GPU recomendadas: no disponibles en la informacion proporcionada. Dado el tamano (~302 GB), no cabe en GPUs de consumo individuales (RTX 4090 con 24 GB, etc.) ni en configuraciones de dos GPUs de 24 GB; requeriria configuraciones multi-GPU de gran capacidad (por ejemplo, varias A100/H100 de 80 GB) o ejecucion en CPU con mucha RAM.
- Cabe en consumer GPU: no, salvo con offloading parcial muy agresivo y rendimiento muy reducido; no se dispone de datos de pruebas en ese escenario.
- Opciones de despliegue: llama.cpp (el autor indica cargar el primer split y el mmproj-BF16.gguf con una build compatible de llama.cpp); el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: en CPU AMD EPYC 9575F con 16 hilos, 10,51 tokens/s de extremo a extremo y 12,95 tokens/s tras la primera respuesta (peticiones de 64 tokens, contexto 4096). No hay datos para GPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la informacion proporcionada. La unica referencia disponible son los modelos base de los que deriva:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF (este) | ~748,5 mil millones | no disponible (pruebas a 4096) | MIT | GGUF UD-IQ2_XXS (~301,6 GB) | Cuantizacion de terceros, variante uncensored |
| xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored | no disponible | no disponible | no disponible | no disponible | Modelo base de la variante uncensored |
| unsloth/DeepSeek-V4.1-Flash-1214-GGUF | no disponible | no disponible | no disponible | GGUF | Cuantizacion comunitaria de Unsloth |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | no disponible | Modelo original de DeepSeek |

## Limitaciones y advertencias

- La cuantizacion UD-IQ2_XXS (~2 bits por peso) implica una perdida de precision notable frente al modelo original en BF16; el autor no publica evaluaciones de calidad comparativas.
- El autor advierte explicitamente que el modelo "aun puede rechazar peticiones" y que "las respuestas incorrectas y la salida insegura siguen siendo posibles".
- Al ser una variante "uncensored", puede producir contenido no filtrado; el operador debe aplicar sus propias politicas de seguridad y moderacion.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados oficialmente ni longitud de contexto maxima del modelo original.
- No se dispone de datos de benchmarks estandar que permitan validar el rendimiento frente a modelos comparables.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- La licencia MIT se aplica al paquete de cuantizacion; no se dispone de informacion sobre la licencia del modelo original DeepSeek V4.1 Flash 1214 ni sobre posibles restricciones adicionales.
- El despliegue requiere hardware con al menos ~302 GB de memoria y una build de llama.cpp compatible con el formato GGUF y el proyector de vision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF
- Modelo base uncensored: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/tree/235ae66309a0371858760a95bf97a6f946a053df
- Cuantizacion comunitaria de Unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF/tree/d84dcdef7b153330554f89c54070152486b12b8f
- Modelo original DeepSeek V4.1 Flash 1214: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Informe de rendimiento (referenciado en la model card): benchmarks/report.md
- Muestras (referenciado en la model card): benchmarks/results.json
- Sumas de verificacion (referenciado en la model card): SHA256SUMS
