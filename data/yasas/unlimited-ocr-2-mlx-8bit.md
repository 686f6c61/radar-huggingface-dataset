# yasas/Unlimited-OCR-2-MLX-8bit

## Resumen

Unlimited-OCR-2-MLX-8bit es una conversión cuantizada a 8 bits del modelo Unlimited-OCR 2 de Baidu, empaquetada en formato MLX para su ejecución en Macs con Apple Silicon. El modelo original convierte páginas de documentos en texto estructurado, incluyendo tablas, fórmulas y la posición de cada bloque en la página. Esta conversión, realizada por el usuario yasas, no es un lanzamiento oficial de Baidu: es una adaptación independiente que mantiene la licencia MIT del original.

La relevancia de esta versión radica en que reduce el peso del modelo de 6,7 GB (bf16) a 4,1 GB, con un pico de memoria de 5,5 GB, lo que permite ejecutar OCR de documentos de varias páginas en hardware de consumo Apple. Según las mediciones del autor, la cuantización a 8 bits introduce diferencias mínimas frente a la versión bf16: las mismas palabras en documentos sintéticos y 11 caracteres distintos de 10.751 en un PDF real, con una tasa de error de caracteres del 0,4% en un PDF inglés de 15 páginas.

El pipeline es image-text-to-text, con soporte multilingüe declarado y una ventana de contexto no especificada. El modelo base es `baidu/Unlimited-OCR-2`, y esta conversión no implica ningún entrenamiento adicional: solo cuantización de pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal image-text-to-text; el codificador visual sigue a DeepSeek-OCR) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 8 bits (afín, grupos de 64) en embeddings y proyecciones del decodificador; codificador visual, routers y cabeza de salida en bfloat16 |
| Idiomas soportados | Multilingüe (sin lista detallada; el sinhala no está soportado según el autor) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base Unlimited-OCR 2 es un modelo multimodal de tipo image-text-to-text desarrollado por el equipo ERNIE de Baidu, cuyo codificador visual sigue el diseño de DeepSeek-OCR (MIT). El modelo procesa páginas de documentos y genera texto estructurado con marcado explícito: cada página comienza con `<PAGE>` y cada bloque se representa como `<BLOCK>type[x1, y1, x2, y2]<FORK>content`, con coordenadas de caja de 0 a 999 relativas a la página. Esta representación permite extraer simultáneamente contenido y layout de la página.

Esta conversión concreta no realizó entrenamiento alguno. Los pesos provienen de la revisión `cb16b920ec2249c4b280f3aa67942e00b5099122` del modelo original, verificada por SHA-256. La cuantización se aplicó a los embeddings y a las proyecciones del decodificador (8 bits, afín, grupos de 64), mientras que el codificador visual, los routers y la cabeza de salida permanecen en bfloat16. Se eliminó `auto_map` de `config.json` porque los archivos Python de Baidu no se incluyen ni son necesarios. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Conversión de páginas de documentos a texto estructurado, con detección de bloques y coordenadas de layout.
- Extracción de tablas y fórmulas matemáticas como parte del contenido parseado.
- Procesamiento multipágina: varias páginas pueden leerse como un único documento pasando múltiples imágenes con el prefijo `<PAGE>`.
- Salida con marcado estructurado (`<PAGE>`, `<BLOCK>`, `<FORK>`) que facilita el postprocesado programático.
- Soporte multilingüe declarado en los metadatos, aunque sin lista de idiomas verificada.
- Integración con `mlx-vlm` (probado con la versión 0.8.5) para generación en streaming desde Python o desde línea de comandos.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explícito.

## Casos de uso

- Digitalización de archivos administrativos en Mac: el modelo procesa páginas escaneadas y devuelve texto con layout y coordenadas, lo que permite reconstruir la estructura del documento en un pipeline local sin depender de servicios en la nube.
- Extracción de tablas de informes financieros: la salida incluye bloques tipificados y cajas delimitadoras, de modo que un script posterior puede aislar las tablas y convertirlas a CSV o JSON.
- Procesamiento de artículos científicos con fórmulas: el modelo reconoce fórmulas como bloques diferenciados, útil para pipelines de indexación de literatura técnica donde las fórmulas deben preservarse.
- OCR multipágina en lote: la API de `mlx-vlm` permite pasar varias imágenes en una sola llamada con el prefijo `<PAGE>`, adecuada para digitalizar documentos completos de hasta diez páginas en una pasada.
- Integración en aplicaciones de escritorio para Apple Silicon: al ocupar 4,1 GB en disco y 5,5 GB de pico de memoria, puede embeberse en herramientas locales de gestión documental en equipos con 16 GB de RAM unificada o más.
- Validación de calidad de digitalizaciones: las coordenadas de bloque permiten comparar el layout extraído con el original y detectar páginas mal parseadas antes de enviarlas a un sistema downstream.
- Prototipado de pipelines de document parsing: al ser una conversión MIT con runtime MLX, sirve para evaluar el modelo base de Baidu en desarrollo local antes de decidir un despliegue en producción con PyTorch.

## Benchmarks y rendimiento

El autor publica mediciones de fidelidad frente a la salida del código PyTorch original de Baidu en float32, ejecutadas en un M4 Pro:

| Métrica | bf16 | 8bit | 4bit |
|---|---|---|---|
| Cuatro documentos sintéticos de hasta diez páginas (mlx-vlm) | mismas palabras | mismas palabras | mismas palabras |
| Coordenadas de caja distintas de 284 | 20 | 82 | 119 |
| Diferencia máxima en escala 0-999 | 3 | 3 | 5 |
| Caracteres distintos de 10.751 en cuatro páginas de PDF real | 0 | 11 (un símbolo de fórmula) | 19 |
| Tasa de error de caracteres en PDF inglés de 15 páginas | 0,4% | 0,4% | 0,4% |

Las dos últimas filas se midieron con el runtime MLX del conversor en lugar de mlx-vlm. La tasa de error cubre solo bloques de texto, no tablas, fórmulas ni imágenes. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Pico de memoria medido: 5,5 GB para la versión 8 bits (8,1 GB en bf16, 4,1 GB en 4 bits).
- Tamaño en disco: 4,1 GB para esta versión.
- Hardware objetivo: Macs con Apple Silicon; el autor midió en un M4 Pro.
- Cabe en equipos de consumo Apple con memoria unificada de 16 GB o superior; no se documenta compatibilidad con GPU NVIDIA ni CUDA.
- Despliegue mediante `mlx-vlm` (probado con 0.8.5), tanto por línea de comandos como desde Python con `stream_generate`.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI, al ser un formato MLX específico de Apple.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño | Pico de memoria | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-OCR-2-MLX-8bit (este) | MLX, 8 bits | 4,1 GB | 5,5 GB | MIT | Hugging Face (yasas) |
| Unlimited-OCR-2-MLX-bf16 | MLX, bf16 | 6,7 GB | 8,1 GB | MIT | Hugging Face (yasas) |
| Unlimited-OCR-2-MLX-4bit | MLX, 4 bits | 2,7 GB | 4,1 GB | MIT | Hugging Face (yasas) |
| baidu/Unlimited-OCR-2 | PyTorch (original) | No disponible | No disponible | MIT | Hugging Face (baidu) |

No se dispone de datos de benchmarks comparativos con otros modelos de OCR en la información proporcionada.

## Limitaciones y advertencias

- El modelo puede leer mal o inventar palabras; el original de Baidu comete el mismo tipo de errores, por lo que conviene verificar contra la página cualquier contenido crítico.
- Al leer juntas varias páginas casi vacías, una puede recibir el texto de otra.
- No puede leer sinhala: tres páginas reales salieron en otros alfabetos según el autor.
- No se han medido escaneos, fotografías, escritura manuscrita ni la mayoría de idiomas.
- La cuantización a 8 bits introduce 82 coordenadas de caja distintas de 284 frente a la referencia float32, con una diferencia máxima de 3 en la escala 0-999; aceptable para la mayoría de usos, pero relevante si se necesita precisión de layout exacta.
- La tasa de error de caracteres del 0,4% solo cubre bloques de texto en un PDF inglés; no incluye tablas, fórmulas ni imágenes.
- Es una conversión independiente, no un lanzamiento oficial de Baidu; los archivos Python originales no se incluyen y `auto_map` fue eliminado de `config.json`.
- Licencia MIT, sin restricciones documentadas para uso comercial, pero se recomienda citar el trabajo original de Baidu ERNIE Team.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/yasas/Unlimited-OCR-2-MLX-8bit
- Versión bf16: https://huggingface.co/yasas/Unlimited-OCR-2-MLX-bf16
- Versión 4bit: https://huggingface.co/yasas/Unlimited-OCR-2-MLX-4bit
- Modelo base: https://huggingface.co/baidu/Unlimited-OCR-2
- Paper: https://arxiv.org/abs/2610.39308
- Código: https://github.com/baidu/Unlimited-OCR
- DeepSeek-OCR (codificador visual): https://github.com/deepseek-ai/DeepSeek-OCR
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
