# Platoverse/pplx-embed-v2-context-0.6b-onnx-int8

## Resumen

`Platoverse/pplx-embed-v2-context-0.6b-onnx-int8` es una exportación a ONNX Runtime en precisión mixta INT8/FP16 del modelo de embeddings `perplexity-ai/pplx-embed-v2-context-0.6b` de Perplexity, con 595,4 M de parámetros. El modelo genera un unico vector de 1.024 dimensiones por fragmento de texto, calculado teniendo en cuenta el contexto del documento circundante, y proyecta imágenes de páginas de documentos al mismo espacio vectorial, lo que permite recuperación visual de documentos sin necesidad de infraestructura de centro de datos.

La relevancia de esta ficha radica en que el paquete ejecuta la inferencia completamente en local sobre CPU o WebGPU mediante ONNX Runtime, sin PyTorch ni código remoto, con licencia MIT tanto para los pesos originales como para la exportación. Según la model card del autor de la exportación, el modelo alcanza 80,44 en ConTEB y 58,31 en ViDoRe-V3 Markdown medido de extremo a extremo a través de estos grafos ONNX, resultados que sitúan a un modelo de 0,6 B al nivel de servicios alojados y de modelos de 8 B en tareas de recuperación contextual y visual.

La propuesta está orientada a investigadores individuales, estudiantes de doctorado y laboratorios con hardware modesto: un portátil con GPU de 6 GiB, una Tesla T4 o incluso la CPU de un portátil. El índice resultante ocupa 1 KiB por fragmento de texto y 8 KiB por imagen de página con 8 bandas, y puede servirse con búsqueda coseno estándar sobre motores ANN convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `pplx_contextual_qwen3_5` (transformer con capas de atención lineal y completa, torre de visión y tabla de vocabulario multilingüe) |
| Parametros totales | 595,4 M (aprox. 254 M en la tabla de vocabulario multilingüe, aprox. 100 M en la torre de visión) |
| Parametros activos | No es MoE. Cómputo activo aprox. 240 M por token de texto y aprox. 340 M por imagen de página |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Precisión mixta: INT8 para la tabla de embeddings de vocabulario y las proyecciones de atención lineal; FP16 para atención completa, MLP y capas de visión |
| Idiomas soportados | Multilingüe (etiqueta `multilingual`; no se detalla la lista de idiomas) |
| Licencia | MIT (pesos originales y exportación ONNX) |
| Formato de pesos | ONNX (runtime ONNX Runtime 1.32.0) |

## Arquitectura y entrenamiento

El modelo base es `perplexity-ai/pplx-embed-v2-context-0.6b`, una revisión `91073e9a` con 595,4 M de parámetros de arquitectura `pplx_contextual_qwen3_5`. Combina capas de atención lineal y de atención completa, una torre de visión y una tabla de vocabulario multilingüe que concentra aproximadamente 254 M parámetros, con acceso O(1) sin aritmética por token. La model card indica que de los 595,4 M totales, unos 240 M intervienen en el cómputo por token de texto y unos 340 M por imagen de página, lo que explica la viabilidad en hardware de gama baja.

La exportación de Platoverse emplea precisión mixta: INT8 en la tabla de embeddings de vocabulario y las proyecciones de atención lineal, y FP16 en atención completa, MLP y capas de visión. Incorpora pooling y proyección dentro de los propios grafos, de modo que la salida es directamente un vector de 1.024 dimensiones en int8. Según los datos de la model card, frente a ejecuciones de referencia en PyTorch FP64/FP32 (texto, torre de visión y páginas encadenadas de 8 bandas), las similitudes coseno son ≥ 0,999955, y las puntuaciones de extremo a extremo en ONNX Runtime WebGPU difieren de las de PyTorch FP32 en 0,04, 0,025 y 0,015 puntos de nDCG@10 en ConTEB, ViDoRe-V3 Markdown y ViDoRe-V3 Image respectivamente. No se detallan el número de tokens de entrenamiento, la composición del corpus ni el uso de técnicas de RLHF o DPO.

## Capacidades

- Extracción de características para búsqueda semántica y similitud de frases (pipeline `feature-extraction`, `sentence-similarity`).
- Embeddings contextuales: cada fragmento de texto se embebe con la ventana del documento circundante, no de forma aislada.
- Recuperación visual de documentos: las imágenes de páginas se proyectan al mismo espacio de 1.024 dimensiones que los fragmentos de texto.
- Salida en vectores int8 de 1.024 dimensiones, compatible con búsqueda coseno estándar.
- Multilingüe, según la etiqueta `language: multilingual` de la model card.
- Ejecución offline en CPU o WebGPU con ONNX Runtime, sin PyTorch ni código remoto.
- Compatible con motores ANN convencionales como `sqlite-vec`, `usearch` y `FAISS`.
- No se mencionan capacidades de generación de texto, tool calling, agentes, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- Reindexación de corpus de tesis doctoral: al tener el modelo en local y sin coste por token, se puede reconstruir el índice completo tras cada cambio en la estrategia de troceado y repetir ablaciones de recuperación tantas veces como requiera el experimento.
- Recuperación sobre manuscritos no publicados y colecciones de laboratorio: el proceso ocurre íntegramente en la máquina local, por lo que material sensible o no publicado no sale del entorno del investigador.
- Búsqueda visual sobre escaneos de archivo: la proyección conjunta de imágenes de página y texto permite recuperar páginas escaneadas con el mismo motor de similitud coseno, sin un pipeline OCR intermedio.
- Recuperación aumentada (RAG) en un portátil: con 1 KiB por fragmento de texto y 8 KiB por imagen de página (8 bandas), se puede mantener un índice SQLite con `sqlite-vec` y un runtime ONNX de un solo paquete para prototipar RAG sobre documentación propia en CPU.
- Despliegue en una Tesla T4 o GPU de 6 GiB: el tamaño de 0,9 GB del repositorio y el uso de INT8/FP16 permiten servir el extractor de embeddings dentro de un servicio existente sin añadir dependencias de PyTorch.
- Recuperación multilingüe en aplicaciones web mediante WebGPU: el paquete soporta Windows Direct3D 12, Linux Vulkan y macOS Metal con ONNX Runtime 1.32.0, permitiendo ejecutar la búsqueda semántica en el navegador o en el cliente sin backend de inferencia.
- Evaluación comparativa de calidad de recuperación: la suite de verificación del repositorio (`SHA256SUMS`, `verify_release.py`) y los registros de benchmarks por tarea en `benchmarks/` permiten reproducir puntuaciones en el mismo hardware.

## Benchmarks y rendimiento

Resultados publicados en la model card de la exportación, medidos de extremo a extremo a través de los grafos ONNX en ONNX Runtime WebGPU:

| Benchmark | Conjunto de evaluacion | Resultado (este export ONNX) | Referencia citada |
|---|---|---|---|
| ConTEB | 8 tareas, 19.974 consultas | 80,44 | `voyage-context-4` alojado: 80,4 |
| ViDoRe-V3 Markdown | 8 splits × 6 idiomas, 14.514 consultas | 58,31 | `Qwen3-Embedding-8B`: 51,5 |
| ViDoRe-V3 Image | 8 splits × 6 idiomas, 19.252 imagenes de pagina | 60,28 (8 vectores por pagina) | `Qwen3-VL-Embedding-8B`: 58,3 |

Fidelidad numérica frente a PyTorch FP32: diferencias de 0,04, 0,025 y 0,015 puntos de nDCG@10 en ConTEB, ViDoRe-V3 Markdown y ViDoRe-V3 Image respectivamente. Similitud coseno frente a la referencia en FP64/FP32: ≥ 0,999955 en texto y visión de 8 bandas, y ≥ 0,999967 en texto dentro del grafo.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo es un extractor de embeddings y no un modelo generativo.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,9 GB. La model card cita ejecución en portátil con GPU de 6 GiB, en una Tesla T4 y en la CPU de un portátil, sin especificar cifras exactas de VRAM por componente.
- GPU recomendadas según la model card: Tesla T4, GPU de portátil con 6 GiB de memoria.
- Cómodo en GPU de consumo: sí, categoría de 6 GiB (equivalente a una RTX 3060 o una GPU integrada moderna con memoria compartida, aunque la model card no nombra modelos de consumo concretos).
- Cómputo real: unos 240 M de parámetros activos por token de texto y unos 340 M por imagen de página, gracias al acceso O(1) a la tabla de vocabulario de aproximadamente 254 M.
- Opciones de despliegue: ONNX Runtime 1.32.0 con WebGPU en Windows Direct3D 12, Linux Vulkan y macOS Metal, además de ejecución en CPU. Otros ports del Hub a fecha 2026-12-25 son solo texto en GGUF o exclusivos de Apple Silicon (MLX, Core ML).
- Índice: 1 KiB por fragmento de texto (vector int8 de 1.024 dimensiones) y 8 KiB por imagen de página con 8 bandas (1 KiB con 1 banda), frente a aproximadamente 147 KiB por página (~600 vectores fp16, MaxSim) de `granite-embedding-748m-vision-r2`.
- Latencia y throughput: en CPU se indica que es 2,1× más rápido que `pplx-embed-context-v1-0.6b`; no se proporcionan cifras absolutas de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento citado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Platoverse/pplx-embed-v2-context-0.6b-onnx-int8` | 595,4 M | No disponible | ConTEB 80,44; ViDoRe-V3 MD 58,31; ViDoRe-V3 Image 60,28 | MIT | Hub de Hugging Face, 92 descargas, 3 likes |
| `voyage-context-4` | No disponible | No disponible | ConTEB 80,4 | No disponible | Servicio alojado de pago |
| `Qwen3-Embedding-8B` | 8 B | No disponible | ViDoRe-V3 Markdown 51,5 | No disponible | Hub de Hugging Face |
| `Qwen3-VL-Embedding-8B` | 8 B | No disponible | ViDoRe-V3 Image 58,3 | No disponible | Hub de Hugging Face |
| `granite-embedding-748m-vision-r2` | 748 M | No disponible | No disponible | No disponible | Hub de Hugging Face |
| `pplx-embed-context-v1-0.6b` | 0,6 B | No disponible | Referencia de velocidad (CPU, 2,1× más lento) | No disponible | Hub de Hugging Face |

La ventaja diferencial es de tamaño y coste de índice: el export ONNX de 0,6 B iguala o supera a servicios alojados y a modelos de 8 B en recuperación contextual y visual, con un índice de 1 KiB por fragmento frente a decenas de KiB por página en aproximaciones MaxSim.

## Limitaciones y advertencias

- Es un modelo de extracción de características, no un generador: no produce texto, no soporta tool calling ni agentes, y no debe usarse como LLM.
- No se documentan sesgos conocidos ni la composición de los datos de entrenamiento, por lo que la evaluación de sesgos y cobertura idiomática real queda fuera del alcance de la información disponible.
- La ficha no detalla la longitud máxima de contexto; el requisito de "ventana de contexto del documento" es cualitativo y depende de la ventana que se use al construir los fragmentos (las puntuaciones de benchmarks solo son comparables "donde ambas ejecuciones usan ventanas idénticas", según la model card).
- La cuantización INT8 en la tabla de vocabulario y en las proyecciones de atención lineal introduce desviaciones respecto a FP32 de hasta 0,04 puntos de nDCG@10 en ConTEB; en aplicaciones sensibles a la recuperación exacta debe verificarse localmente.
- Los vínculos a los papers (arXiv:2610.38854 y arXiv:2610.29523) y el resto de resultados se basan en la model card de la exportación, no en una replicación independiente; la model card pide verificar con `verify_release.py` y con los logs de `benchmarks/`.
- El soporte de GPU se limita a lo documentado en ONNX Runtime 1.32.0 (Direct3D 12, Vulkan, Metal) y CPU; no se mencionan kernels CUDA específicos para esta exportación.
- La licencia MIT no impone restricciones de uso comercial: es la licencia declarada tanto para los pesos originales de Perplexity como para la exportación de Platoverse.
- El modelo tiene un número muy reducido de descargas (92) y likes (3) a fecha 2026-12-25, por lo que la validación por la comunidad es escasa.

## Enlaces

- [Hugging Face: Platoverse/pplx-embed-v2-context-0.6b-onnx-int8](https://huggingface.co/Platoverse/pplx-embed-v2-context-0.6b-onnx-int8)
- [Modelo base: perplexity-ai/pplx-embed-v2-context-0.6b](https://huggingface.co/perplexity-ai/pplx-embed-v2-context-0.6b)
- [arXiv:2610.38854](https://arxiv.org/abs/2610.38854)
- [arXiv:2610.29523](https://arxiv.org/abs/2610.29523)
