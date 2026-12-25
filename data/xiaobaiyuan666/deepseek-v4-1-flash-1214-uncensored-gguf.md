# xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GGUF es una cuantización GGUF publicada por el usuario xiaobaiyuan666 (bajo la etiqueta "XBY") del modelo DeepSeek V4.1 Flash 1214 en su variante sin censura. Se distribuye como un pack de 301,6 GB con pesos completos repartidos en varios shards GGUF, junto a un proyector de visión en BF16 (`mmproj-BF16.gguf`), y está pensada para su uso con builds compatibles de llama.cpp en pipelines de imagen-texto a texto (pipeline `image-text-to-text`).

El modelo subyacente es un modelo multimodal de DeepSeek con 748.494.643.824 parámetros totales según los metadatos del Hub, lo que lo sitúa en la categoría de modelos de más de 700.000 millones de parámetros. La cuantización emplea una mezcla de precisión heredada del pack comunitario de unsloth (expertos enrutados en precisión mixta, 54 proyecciones en Q8_0, 20 de ellas repasadas desde Q5_K/Q6_K) y el formato `UD-IQ2_XXS` indicado en la model card, con matriz de importancia (imatrix).

Su relevancia práctica es doble: por un lado, es una de las primeras distribuciones cuantizadas públicas de una variante "uncensored" de DeepSeek V4.1 Flash con soporte de visión; por otro, el autor publica mediciones concretas de velocidad en CPU (16 hilos, contexto de 4096 tokens) que permiten estimar el coste de despliegue en entornos sin GPU. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal de tipo transformer con expertos enrutados, segun la referencia a "routed experts"; detalles no publicados en la informacion disponible) |
| Parametros totales | 748.494.643.824 |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens en la configuracion de prueba; maxima no disponible |
| Tipos de cuantizacion | GGUF UD-IQ2_XXS, Q8_0, Q5_K, Q6_K y precision mixta en expertos; proyector de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (multiples shards) + mmproj-BF16.gguf |

## Arquitectura y entrenamiento

No se han publicado detalles de arquitectura ni del proceso de entrenamiento del modelo base en la informacion disponible. La model card indica que el pack conserva los expertos enrutados en precisión mixta del modelo original y el proyector de visión en BF16, lo que confirma una arquitectura con mezcla de expertos (MoE) y un codificador visual acoplado a un modelo de lenguaje. De los 54 módulos/proyecciones que el autor repackeó, 20 se encontraban originalmente en Q5_K o Q6_K y se reescribieron en Q8_0; el cuarto shard GGUF se reconstruyó con offsets actualizados.

El autor no documenta número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF/DPO) ni innovaciones técnicas del modelo base. Tampoco se detalla el procedimiento de cuantización más allá de la mención a una matriz de importancia (imatrix) y a la mezcla de precisiones. La variante "uncensored" procede de un checkpoint intermedio del propio autor (xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored), del que no se publican en esta ficha las técnicas de desalineación aplicadas.

## Capacidades

- Generación de texto conversacional en modo multi-turno (`conversational`), según los tags del repositorio.
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`), con reconocimiento de imágenes validado por el autor en sus pruebas.
- Extracción de contenido en chino e ingestión de texto según las pruebas del autor ("extracción en chino", "recuperación").
- Análisis aritmético básico y razonamiento matemático elemental, según las pruebas funcionales del autor.
- Análisis y parseo de argumentos de herramientas (tool/function calling), validado en las pruebas del autor.
- Capacidad de respuesta sin filtros de contenidos en la variante "uncensored", con la advertencia explícita de que el modelo aún puede rechazar peticiones o producir salidas incorrectas o inseguras.
- Multimodalidad: reconocimiento de imágenes mediante el proyector BF16 cargado junto al modelo.
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Análisis de documentos escaneados con OCR y extracción estructurada: el modelo combina visión (proyector BF16) y texto, por lo que puede procesar facturas, formularios o capturas y devolver campos en JSON. Adecuado por su capacidad de extracción en chino documentada por el autor.
- Asistencia en atención al cliente multilingüe o especializada: los tags de conversación y el entrenamiento sin filtros permiten respuestas en dominios sensibles (salud, legal, seguridad) donde otros asistentes aplican restricciones editoriales.
- Procesamiento de imágenes en entornos sin GPU: las mediciones en CPU (16 hilos AMD EPYC 9575F, 10,51 tokens/s end-to-end a 4096 de contexto) permiten desplegar el modelo en servidores de cómputo con llama.cpp para tareas de baja concurrencia.
- Generación y revisión de código en pipelines con tool calling: el modelo puede ser integrado en agentes y sistemas de CI/CD que requieran llamadas a herramientas; no obstante, no hay benchmarks de código específicos publicados.
- Investigación en seguridad de IA: el checkpoint sin censura sirve para estudiar tasas de rechazo, sesgos y comportamiento de modelos sin alineación, comparando con el baseline DeepSeek V4.1 Flash 1214.
- Creación de asistentes internos para documentación técnica en organizaciones que necesitan procesar repositorios propietarios: la licencia MIT y el formato GGUF permiten ejecución local sin dependencias de API.
- Generación de descripciones y metadata para catálogos de imágenes a escala moderada, aprovechando el soporte de imagen-texto y el bajo requisito de paralelismo.

## Benchmarks y rendimiento

El autor publica una tabla de rendimiento de inferencia en CPU (AMD EPYC 9575F, 16 hilos, contexto 4096, un slot, mediana de 3 ejecuciones con 64 tokens generados):

| Metrica | Valor |
| --- | ---: |
| Primera respuesta (latencia a primer token) | 1173,60 ms |
| Tasa estimada tras la primera respuesta | 12,95 tokens/s |
| Generacion end-to-end | 10,51 tokens/s |

Las pruebas funcionales cubren cinco areas (aritmetica, extraccion en chino, recuperacion, parseo de argumentos de herramientas y reconocimiento de imagenes) y todas resultaron superadas segun la model card.

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible para este modelo ni para el modelo base.

## Requisitos de hardware

- VRAM estimada: con pesos de 301,6 GB en el pack GGUF UD-IQ2_XXS, se requiere aproximadamente 310-330 GB de memoria total para cargar el modelo completo en una unica instancia, dependiendo del backend y del contexto configurado. El proyector de vision BF16 anade un componente adicional significativo.
- GPU recomendadas: configuraciones multi-GPU con un total de 320 GB o mas, como 4x H100 80GB, 4x A100 80GB, 4x H200 141GB o 2x H200 141GB con cuantizacion UD-IQ2_XXS y carga distribuida. No se documentan configuraciones de referencia en la informacion disponible.
- Consumer GPU: no cabe en GPU consumer individual (RTX 4090 24 GB, RTX 5090 32 GB) ni en configuraciones habituales de 48-96 GB; requiere offload parcial a RAM o ejecucion en CPU.
- Despliegue: llama.cpp (build compatible necesario para cargar el primer split y el `mmproj-BF16.gguf`). El modelo esta marcado como `endpoints_compatible`, por lo que puede servirse con backends compatibles; no se detallan vLLM, Ollama ni TGI.
- CPU: ejecucion CPU-only validada en AMD EPYC 9575F con 16 hilos, contexto 4096 y un slot, con las tasas indicadas arriba (10,51 tokens/s end-to-end).
- Latencia y throughput en GPU: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Cuantizacion GGUF | Vision | Notas |
|---|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-GGUF (este) | 748,5 B | 4096 en pruebas; max. no disponible | MIT | Si (UD-IQ2_XXS y mixta) | Si (proyector BF16) | Variante sin censura |
| unsloth/DeepSeek-V4.1-Flash-1214-GGUF | no disponible | no disponible | no disponible | Si | no disponible | Cuantizacion comunitaria de referencia |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | no disponible | no disponible | Modelo base original |
| xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored | no disponible | no disponible | no disponible | no disponible (safetensors presumiblemente) | no disponible | Variante sin censura pre-GGUF |

No se dispone de comparativas cuantitativas (benchmarks) frente a otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- El modelo puede rechazar peticiones, producir respuestas incorrectas y generar contenido inseguro a pesar de la etiqueta "uncensored"; el autor lo advierte explicitamente.
- Riesgo elevado de alucinación en tareas de recuperación o razonamiento complejo: no hay benchmarks publicados que cuantifiquen su fiabilidad fuera de las cinco pruebas funcionales basicas del autor.
- La etiqueta "uncensored" implica que el modelo puede generar contenido sensible sin filtros de seguridad; su despliegue en produccion requiere controles externos de moderacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles. Las pruebas del autor citan chino como caso de extraccion, pero no se enumera el conjunto completo de idiomas.
- Contexto: las mediciones se realizaron con 4096 tokens; la longitud maxima real del modelo no se documenta en el repositorio.
- Restricciones de licencia: la licencia declarada es MIT, pero el modelo hereda del modelo base DeepSeek V4.1 Flash 1214 y de los checkpoints intermedios, cuyas condiciones no se detallan en la informacion disponible. Verificar la compatibilidad de la cadena de licencias antes de uso comercial.
- Requiere llama.cpp en una build especifica compatible con el proyector BF16 y los shards repackeados; el cuarto shard fue modificado manualmente, lo que puede introducir incompatibilidades con versiones antiguas del runtime.
- Tamaño de 301,6 GB en repositorio: las descargas son costosas y el almacenamiento local debe estar dimensionado en consecuencia.
- Modelo no probado por terceros independientes: la unica validacion disponible es la del propio autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF
- Modelo base uncensored: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/tree/235ae66309a0371858760a95bf97a6f946a053df
- Cuantizacion comunitaria de referencia (unsloth): https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF/tree/d84dcdef7b153330554f89c54070152486b12b8f
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Licencia: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF/blob/main/LICENSE
- Sumas SHA256: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF/blob/main/SHA256SUMS
