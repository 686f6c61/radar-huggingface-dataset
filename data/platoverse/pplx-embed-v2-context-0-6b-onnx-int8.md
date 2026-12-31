# Platoverse/pplx-embed-v2-context-0.6b-onnx-int8

## Resumen

`pplx-embed-v2-context-0.6b-onnx-int8` es una exportación a ONNX Runtime en precisión mixta (INT8/FP16) del modelo de embeddings contextuales `pplx-embed-v2-context-0.6b` de Perplexity AI, publicada por Platoverse. Se trata de un modelo de extracción de características de 595,4 millones de parámetros que genera un único vector de 1.024 dimensiones por fragmento de texto, calculado teniendo en cuenta el contexto del documento completo que lo rodea, y que además proyecta imágenes de páginas de documentos al mismo espacio vectorial.

Su relevancia radica en que consigue resultados de recuperación de nivel estado del arte (80,44 en ConTEB, comparable a `voyage-context-4` gestionado con 80,4, y 58,31 en ViDoRe-V3 Markdown, por encima de `Qwen3-Embedding-8B` con 51,5) ejecutándose íntegramente en local sobre hardware modesto: una GPU de portátil con 6 GiB, una Tesla T4 o incluso CPU, sin necesidad de PyTorch, servidores de modelos ni cuentas de API.

La arquitectura subyacente es `pplx_contextual_qwen3_5`, con mecanismos de atención lineal y completa combinados, y una torre de visión que solo se carga cuando se indexan imágenes de páginas. El paquete ocupa 0,9 GB en el repositorio y se distribuye bajo licencia MIT, lo que facilita su uso en investigación y producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `pplx_contextual_qwen3_5` (transformador con atención lineal y atención completa, más torre de visión) |
| Parámetros totales | 595,4 M |
| Parámetros activos | No aplica (no es MoE). Desglose aproximado: ~254 M en la tabla de vocabulario multilingüe, ~100 M en la torre de visión, ~240 M de cómputo efectivo para texto y ~340 M para imagen de página |
| Longitud de contexto | No disponible (la model card describe ventanas contextuales por documento, sin cifra explícita) |
| Tipos de cuantización | Mixta: INT8 para proyecciones de vocabulario y atención lineal, FP16 para atención completa, MLP y capas de visión; salida en vectores `int8` de 1.024 dimensiones |
| Idiomas soportados | Multilingüe (sin listado explícito de idiomas) |
| Licencia | MIT |
| Formato de pesos | ONNX (ejecutable con ONNX Runtime 1.32.0; sin PyTorch ni código remoto) |

## Arquitectura y entrenamiento

El modelo base es un codificador de tipo transformador híbrido que combina capas de atención lineal con capas de atención completa. La tabla de embeddings de vocabulario, de aproximadamente 254 millones de parámetros, domina el recuento total pero no implica coste aritmético por token al tratarse de una búsqueda O(1). La torre de visión añade unos 100 millones de parámetros que solo se activan al procesar imágenes de páginas.

La exportación de Platoverse utiliza precisión mixta: INT8 para las proyecciones de vocabulario y de atención lineal, y FP16 para atención completa, MLP y visión. El pooling y la proyección están integrados en el propio grafo ONNX. Los pesos originales son de Perplexity AI bajo licencia MIT y la exportación, el cargador de fichero único y la batería de verificación son de Platoverse, también bajo MIT. No se han detallado en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de embeddings de texto por fragmento, donde cada vector se calcula teniendo en cuenta el contexto del documento circundante.
- Embeddings de imágenes de páginas de documentos en el mismo espacio vectorial de 1.024 dimensiones, lo que habilita recuperación visual de documentos.
- Búsqueda de similitud semántica mediante búsqueda coseno estándar (compatible con `sqlite-vec`, `usearch` y `FAISS`).
- Soporte multilingüe declarado en las etiquetas del repositorio.
- Ejecución en ONNX Runtime sobre CPU, WebGPU (Windows Direct3D 12, Linux Vulkan, macOS Metal) sin dependencia de PyTorch.
- Indexación compacta: 1 KiB por fragmento de texto y 8 KiB por imagen de página con 8 bandas (1 KiB con 1 banda).
- No se han documentado en la información disponible capacidades de tool calling, agentes o modos de razonamiento extendido, al tratarse de un modelo puramente de extracción de características.

## Casos de uso

- Recuperación aumentada en corpus académicos: un investigador o estudiante de doctorado puede indexar tesis, manuscritos no publicados y artículos propios y reindexar el corpus tras cada cambio de fragmentación sin coste por token, aprovechando los embeddings contextuales para que cada fragmento se represente junto a su documento de origen.
- Recuperación visual de documentos escaneados: digitalizaciones de archivo y documentos administrativos se indexan como imágenes de página en el mismo espacio que el texto, lo que permite búsquedas por consulta textual sobre documentos que nunca pasaron por OCR.
- Búsqueda semántica en entornos con requisitos de privacidad: al ejecutarse íntegramente en local sobre una GPU de 6 GiB o una CPU, los corpus confidenciales de laboratorio o clínica no abandonan la máquina y no requieren cuenta de proveedor ni conexión externa.
- Evaluación de sistemas RAG en iteración rápida: los equipos pueden ejecutar ablaciones de recuperación tantas veces como necesiten sobre hardware propio, con registros de benchmark incluidos en el repositorio y verificación de integridad mediante `SHA256SUMS` y `verify_release.py`.
- Búsqueda de similitud en aplicaciones web cliente: la ejecución con ONNX Runtime WebGPU permite incrustar la extracción de embeddings directamente en el navegador para búsqueda local sobre colecciones pequeñas o medianas sin servidor.
- Sistemas de soporte con base de conocimiento: un servicio de atención puede indexar manuales y documentación técnica en un índice ANN estándar (FAISS o sqlite-vec) con 1 KiB por fragmento, reduciendo el almacenamiento en aproximadamente dos órdenes de magnitud frente a esquemas de múltiples vectores por página.
- Sistemas de recomendación de contenido documental: similitud entre consultas y páginas indexadas a coste de 8 KiB por página, adecuado para catálogos de bibliotecas, repositorios de patentes o portales de normativa.

## Benchmarks y rendimiento

| Benchmark | Resultado (ONNX Runtime WebGPU) | Referencia | Resultado de la referencia |
|---|---|---|---|
| ConTEB (8 tareas, 19.974 consultas) | 80,44 | `voyage-context-4` (gestionado) | 80,4 |
| ViDoRe-V3 Markdown (8 particiones × 6 idiomas, 14.514 consultas) | 58,31 | `Qwen3-Embedding-8B` | 51,5 |
| ViDoRe-V3 Image (8 particiones × 6 idiomas, 19.252 imágenes de página, 8 bandas) | 60,28 | `Qwen3-VL-Embedding-8B` | 58,3 |

Fidelidad numérica frente a PyTorch FP32: similitud coseno ≥ 0,999955 en texto, torre de visión e imágenes de página encadenadas de 8 bandas; diferencias de nDCG@10 de 0,04 (ConTEB), 0,025 (ViDoRe-V3 Markdown) y 0,015 (ViDoRe-V3 Image) en ventanas idénticas. En CPU, el modelo es 2,1 veces más rápido que `pplx-embed-context-v1-0.6b`.

## Requisitos de hardware

- VRAM mínima estimada: cabe en una GPU de portátil con 6 GiB; también se ejecuta en una Tesla T4.
- Cómputo activo: aproximadamente 240 M de parámetros para la ruta de texto y 340 M para las imágenes de página, excluyendo la tabla de vocabulario y la torre no cargada.
- Cabe en GPU de consumo: sí, en GPUs de portátil con 6 GiB o superiores; el modelo funciona también en CPU.
- Opciones de despliegue: ONNX Runtime 1.32.0 con ejecución en WebGPU (Direct3D 12 en Windows, Vulkan en Linux, Metal en macOS) o CPU; el pooling y la proyección están dentro del grafo.
- Latencia y throughput: no disponibles cifras absolutas; se conoce el 2,1× de mejora en CPU frente a `pplx-embed-context-v1-0.6b`.
- No requiere PyTorch ni servidor de modelos, lo que reduce el tamaño del despliegue.

## Comparativa con modelos similares

| Modelo | Parámetros | Representación por página | Resultado en ViDoRe-V3 Image | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pplx-embed-v2-context-0.6b-onnx-int8` | 595,4 M | 8 KiB (8 bandas) o 1 KiB (1 banda) | 60,28 | MIT | ONNX multi-plataforma (CPU, WebGPU) |
| `Qwen3-Embedding-8B` | ~8 B | — | — (51,5 en ViDoRe-V3 Markdown) | No disponible en la información | ONNX GGUF de solo texto o MLX/Core ML en Apple Silicon según la model card |
| `Qwen3-VL-Embedding-8B` | ~8 B | — | 58,3 | No disponible en la información | No disponible en la información |
| `voyage-context-4` | No disponible (gestionado) | No disponible | No disponible | Servicio de pago | API |

Observaciones: este export iguala o supera a modelos hasta diez veces mayores con un coste de almacenamiento del índice notablemente menor. El tamaño del repo es de 0,9 GB.

## Limitaciones y advertencias

- Al ser un modelo de embeddings, no genera texto ni responde instrucciones; cualquier caso de uso requiere un modelo generativo adicional.
- La model card no documenta la longitud máxima efectiva de contexto ni la lista explícita de idiomas, por lo que en documentos muy largos conviene medir el comportamiento real de la ventana contextual.
- Los resultados de benchmark se han medido con ventanas y protocolos específicos; variaciones en el tamaño de fragmento o en el número de bandas pueden alterar los valores de nDCG@10.
- La cuantización mixta INT8/FP16 introduce diferencias medibles (hasta 0,04 puntos de nDCG@10 en ConTEB); aplicaciones sensibles a la igualdad exacta de vectores deben verificar con la batería de pruebas incluida.
- La tabla de vocabulario concentra ~254 M de parámetros; en clasificaciones con vocabularios reducidos, pese a la búsqueda O(1), puede existir coste de memoria residente.
- La torre de visión (~100 M de parámetros) solo se carga para imágenes; desactivarla en flujos de solo texto reduce el consumo, pero requiere gestión explícita en el despliegue.
- No se han registrado riesgos específicos de sesgo ni de alucinación porque la tarea de recuperación no genera contenido; los sesgos del codificador base de Perplexity AI reflejan los datos de entrenamiento no documentados.
- El modelo depende de ONNX Runtime y de opciones de red como WebGPU; en sistemas sin esos backends, se recurre a ejecución en CPU con mayor latencia.
- La licencia MIT cubre tanto los pesos como la exportación; no se declaran restricciones adicionales para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Platoverse/pplx-embed-v2-context-0.6b-onnx-int8
- Modelo base: https://huggingface.co/perplexity-ai/pplx-embed-v2-context-0.6b
- Artículo arXiv:2610.38854: https://arxiv.org/abs/2610.38854
- Artículo arXiv:2610.29523: https://arxiv.org/abs/2610.29523
- Ficheros de verificación: `SHA256SUMS`, `verify_release.py` y registros en `benchmarks/` dentro del repositorio
