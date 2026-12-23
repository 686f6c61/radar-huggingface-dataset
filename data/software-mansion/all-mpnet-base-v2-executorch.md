# software-mansion/all-mpnet-base-v2-ExecuTorch

## Resumen

`software-mansion/all-mpnet-base-v2-ExecuTorch` es la exportación del modelo de embeddings de frases `all-mpnet-base-v2` (originalmente de sentence-transformers) a programas `.pte` del runtime ExecuTorch, preparados para ejecutarse en dispositivo dentro de la librería React Native ExecuTorch. El modelo resuelve tareas de similitud semántica y recuperación de pasajes: convierte textos en vectores densos comparables mediante producto escalar o similitud coseno.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino un empaquetado optimizado para inferencia on-device en móviles y dispositivos con recursos limitados, con variantes para los backends Vulkan y XNNPACK en precisiones fp32, fp16, int8 y 8da4w. El repositorio ocupa 3,0 GB e incluye cinco artefactos `.pte` junto con los ficheros de tokenizador y configuración necesarios.

La arquitectura subyacente es MPNet (transformer encoder preentrenado con modelado de permutaciones), con aproximadamente 109 millones de parámetros y una ventana de contexto de 384 tokens en la versión original. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder MPNet (base) |
| Parametros totales | ~109 M (modelo base all-mpnet-base-v2; no se detalla en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 384 tokens (valor del modelo upstream; no se indica en la model card) |
| Tipos de cuantizacion | fp32, fp16, int8 (8da8w), 8da4w (int4 con grupo 32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ExecuTorch `.pte` (variantes Vulkan y XNNPACK) |

## Arquitectura y entrenamiento

El modelo upstream `all-mpnet-base-v2` es un encoder MPNet de tipo base entrenado con objetivos de modelado de permutaciones y enmascaramiento, y posteriormente ajustado para generar embeddings de frases mediante entrenamiento contrastivo con pares de oraciones. Esta exportación no modifica la arquitectura: genera programas ExecuTorch con las capas Linear cuantizadas y una tabla de embeddings de palabras en int8 en las variantes cuantizadas.

La model card detalla las variantes disponibles: Vulkan en fp16 (208 MB) e int8 (127 MB); XNNPACK en fp32 (416 MB), int8 (105 MB, 8da8w: activaciones int8 dinámicas y pesos int8 por canal) y 8da4w (69,1 MB: pesos int4 con grupo 32). Los ficheros se publican para ExecuTorch v1.4.1, sin garantía de compatibilidad hacia adelante con runtimes anteriores. No se proporcionan datos sobre el dataset de entrenamiento, número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de embeddings de frases y pasajes para similitud semántica.
- Recuperación de pasajes (passage retrieval) mediante producto escalar o similitud coseno.
- Búsqueda semántica y agrupamiento (clustering) de textos.
- Detección de duplicados y paráfrasis.
- Ejecución on-device en React Native mediante React Native ExecuTorch.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento.
- Capacidades multilingües: no disponibles según la información del repositorio.

## Casos de uso

- Búsqueda semántica local en aplicaciones móviles: indexar notas o documentos del usuario en el dispositivo y recuperar los más relevantes con el modelo int8 de 105 MB, sin enviar datos a servidores.
- Detección de duplicados en una app de notas o correo: calcular embeddings de cada entrada y marcar como duplicadas las que superen un umbral de similitud coseno, usando la variante 8da4w de 69,1 MB para minimizar el espacio en disco.
- Recomendación de contenido offline: comparar el embedding de la consulta o del artículo leído con un catálogo precalculado de embeddings para sugerir elementos relacionados en una app de lectura o noticias.
- Clasificación zero-shot de tickets o mensajes: comparar el embedding del texto entrante con embeddings de etiquetas predefinidas y asignar la categoría más cercana, con la variante XNNPACK int8 para mantener latencia baja en CPU.
- Moderación o filtrado de contenido en el cliente: comparar mensajes con una lista de frases de referencia para señalar contenido similar antes de enviarlo a un backend.
- Recuperación de pasajes en asistentes de documentación: usar la variante Vulkan fp16 en dispositivos con GPU compatible para responder consultas sobre un corpus local de manuales, aprovechando el backend acelerado.
- Deduplicación de catálogos en pipelines de datos: generar embeddings por lotes con la variante fp32 en servidor o escritorio y agrupar registros casi idénticos antes de la carga en base de datos.

## Benchmarks y rendimiento

La model card incluye una evaluación de recuperación de pasajes sobre SQuAD v1.1 dev (2000 preguntas contra sus 315 párrafos, producto escalar):

| Variante | Top-1 | MRR |
|---|---|---|
| fp32 | 65,05 | 0,7631 |
| int8 | 65,00 | 0,7633 |
| 8da4w | 64,60 | 0,7606 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 69,1 MB (XNNPACK 8da4w) y 416 MB (XNNPACK fp32) de tamaño de artefacto; el consumo en tiempo de ejecución es del mismo orden más el overhead del runtime ExecuTorch.
- GPU recomendadas: la variante Vulkan fp16/int8 está pensada para GPUs móviles con soporte Vulkan; no se especifican modelos concretos de GPU de escritorio.
- Cabe en cualquier dispositivo móvil moderno, incluidos teléfonos de gama media, con la variante 8da4w o int8.
- Opciones de despliegue: React Native ExecuTorch (librería npm) y runtime ExecuTorch v1.4.1; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| all-mpnet-base-v2-ExecuTorch | ~109 M | 384 tokens | `.pte` (ExecuTorch) | Apache 2.0 | Hugging Face |
| sentence-transformers/all-mpnet-base-v2 | ~109 M | 384 tokens | safetensors/PyTorch | Apache 2.0 | Hugging Face |
| all-MiniLM-L6-v2 | ~22 M | 256 tokens | safetensors/PyTorch | Apache 2.0 | Hugging Face |
| BGE-base-en-v1.5 | ~109 M | 512 tokens | safetensors/PyTorch | MIT | Hugging Face |

La ventaja diferencial de esta exportación frente a los modelos originales es el formato `.pte` optimizado para on-device con cuantización int8/8da4w y backends Vulkan/XNNPACK; los modelos comparables requieren runtimes de escritorio o servidor salvo que se exporten también a ExecuTorch. No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo es un encoder de embeddings, no un generador de texto: no admite generación, razonamiento ni instrucciones en lenguaje natural.
- La ventana de contexto de 384 tokens limita la longitud de los textos indexados; pasajes más largos deben trocearse.
- No se especifican los idiomas soportados; el modelo upstream está orientado principalmente a inglés.
- Compatibilidad limitada a ExecuTorch v1.4.1: runtimes más antiguos pueden fallar al cargar los `.pte` y no hay garantía de compatibilidad futura.
- La cuantización 8da4w reduce ligeramente la calidad (top-1 de 64,60 frente a 65,05 en fp32 en la evaluación de SQuAD), por lo que conviene validar el umbral de similitud en cada aplicación.
- Riesgo de alucinación no aplica directamente al ser un modelo de embeddings, pero los umbrales de similitud mal calibrados pueden producir recuperaciones irrelevantes.
- El repositorio ocupa 3,0 GB; en producción conviene descargar solo la variante necesaria.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones adicionales destacadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/software-mansion/all-mpnet-base-v2-ExecuTorch
- Modelo upstream all-mpnet-base-v2: https://huggingface.co/sentence-transformers/all-mpnet-base-v2/tree/main
- Librería React Native ExecuTorch (npm): https://www.npmjs.com/package/react-native-executorch
- Documentación de descarga de modelos: https://docs.swmansion.com/react-native-executorch/docs/fundamentals/downloading-models
- Nota de compatibilidad de ExecuTorch: https://github.com/pytorch/executorch/blob/main/runtime/COMPATIBILITY.md
