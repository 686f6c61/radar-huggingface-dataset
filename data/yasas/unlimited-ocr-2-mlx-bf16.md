# yasas/Unlimited-OCR-2-MLX-bf16

## Resumen

Unlimited-OCR-2-MLX-bf16 es una conversión a MLX del modelo Unlimited-OCR-2 de Baidu (equipo ERNIE), realizada de forma independiente por el usuario yasas para su ejecución en Macs con Apple Silicon. El modelo original es un sistema de visión-lenguaje especializado en OCR y parsing de documentos: convierte páginas de documentos en texto estructurado, incluyendo tablas, fórmulas y las coordenadas de cada bloque de contenido. Esta versión mantiene los pesos en bfloat16, con 3.343.978.240 parámetros y un repositorio de 6,7 GB.

La relevancia de esta conversión radica en que permite ejecutar el modelo localmente en hardware Apple Silicon mediante la librería mlx-vlm, con un pico de memoria medido de 8,1 GB en un M4 Pro. El autor ofrece también variantes cuantizadas a 8 bits (4,1 GB de ficheros, 5,5 GB de pico) y 4 bits (2,7 GB, 4,1 GB de pico), lo que facilita el despliegue en equipos con memoria unificada más limitada. El modelo está publicado bajo licencia MIT y no se realizó ningún entrenamiento adicional durante la conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (image-text-to-text); el codificador visual sigue a DeepSeek-OCR, según la model card |
| Parametros totales | 3.343.978.240 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (esta versión); el autor publica además variantes 8bit y 4bit |
| Idiomas soportados | multilingüe (sin lista concreta); la model card advierte que no lee sinhala |
| Licencia | MIT |
| Formato de pesos | safetensors en layout MLX (bfloat16) |

## Arquitectura y entrenamiento

Se trata de un modelo de visión-lenguaje orientado a OCR y parsing de documentos. Según la model card, el codificador visual sigue la arquitectura de DeepSeek-OCR (MIT). El modelo procesa una o varias imágenes de páginas y genera una salida estructurada con marcadores especiales: cada página comienza con una etiqueta `PAGE`, y cada bloque se representa como `BLOCK` seguido del tipo, las coordenadas `[x1, y1, x2, y2]` en una escala de 0 a 999 relativa a la página, la etiqueta `FORK` y el contenido del bloque. Esta representación permite extraer texto, tablas, fórmulas y la posición de cada elemento en la página.

No se realizó entrenamiento durante esta conversión: los pesos provienen de la revisión `cb16b920ec2249c4b280f3aa67942e00b5099122` del modelo original de Baidu, verificada por SHA-256, y se almacenan en bfloat16 en el layout de MLX. Se eliminó `auto_map` de `config.json` porque los ficheros Python de Baidu no se incluyen ni son necesarios. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo original.

## Capacidades

- OCR de documentos: convierte páginas de documentos en texto con estructura, incluyendo tablas y fórmulas.
- Localización de bloques: devuelve las coordenadas de cada bloque en una escala de 0 a 999 relativa a la página.
- Parsing multipágina: permite procesar varias páginas como un único documento concatenando etiquetas `PAGE` e imágenes en el prompt.
- Generación de texto estructurado con marcadores especiales (`PAGE`, `BLOCK`, `FORK`).
- Capacidad multilingüe declarada, aunque sin lista de idiomas verificada; la model card indica que no lee sinhala.
- Inferencia local en Apple Silicon mediante mlx-vlm (probado con la versión 0.8.5).
- No se mencionan soporte de tool calling, modo de razonamiento ni capacidades de audio.

## Casos de uso

- Digitalización de archivos PDF en local: el modelo puede procesar páginas de un PDF real y extraer el texto con una tasa de error de caracteres del 0,4% medida en un PDF inglés de 15 páginas, lo que lo hace adecuado para digitalizar documentación en equipos Apple sin enviar datos a la nube.
- Extracción de tablas y fórmulas: la salida estructurada con tipos de bloque y coordenadas permite reconstruir tablas y fórmulas matemáticas de documentos técnicos o científicos, manteniendo la posición de cada elemento en la página.
- Procesamiento de documentos multipágina: la API de mlx-vlm permite pasar varias imágenes en un solo prompt con etiquetas `PAGE`, útil para contratos, informes o expedientes que se analizan como una unidad.
- Pipeline de indexación documental para RAG: al devolver texto y coordenadas por bloque, la salida puede alimentar un sistema de búsqueda o recuperación que necesite referenciar la página y la posición exacta de cada fragmento.
- Despliegue en estaciones de trabajo Mac: con un pico de memoria de 8,1 GB en bf16 (y 4,1 GB en 4bit), el modelo cabe en Macs con Apple Silicon de gama media-alta, lo que permite ejecutar OCR de forma privada y sin GPU dedicada.
- Evaluación y prototipado de OCR: las variantes 8bit y 4bit permiten comparar precisión y consumo de memoria en el mismo hardware; según el autor, la 8bit produce casi las mismas palabras que la bf16 y es una buena primera opción.

## Benchmarks y rendimiento

La model card incluye mediciones de precisión comparando la salida con el código PyTorch original de Baidu en float32, ejecutado en un M4 Pro:

| Metrica | bf16 | 8bit | 4bit |
|---|---|---|---|
| Cuatro documentos sintéticos de hasta diez páginas (mlx-vlm) | mismas palabras | mismas palabras | mismas palabras |
| Coordenadas de bloque que difieren, de 284 | 20 | 82 | 119 |
| Diferencia máxima en la escala 0-999 | 3 | 3 | 5 |
| Cuatro páginas de un PDF real: caracteres que difieren, de 10.751 | 0 | 11 (un símbolo de fórmula) | 19 |
| Tasa de error de caracteres en un PDF inglés de 15 páginas | 0,4% | 0,4% | 0,4% |

Las dos últimas filas se midieron con el runtime MLX propio del conversor en lugar de mlx-vlm, y la tasa de error cubre solo bloques de texto, no tablas, fórmulas ni imágenes. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 8,1 GB de pico en bf16, 5,5 GB en 8bit y 4,1 GB en 4bit (medidos en un M4 Pro).
- Hardware objetivo: Macs con Apple Silicon (la librería MLX no funciona en GPU NVIDIA).
- No cabe en GPUs consumer NVIDIA mediante esta versión; para CUDA habría que usar el modelo original de Baidu en PyTorch.
- Despliegue: mlx-vlm (probado con 0.8.5), tanto por línea de comandos (`python -m mlx_vlm.generate`) como desde Python (`load`, `stream_generate`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Unlimited-OCR-2-MLX-bf16 (esta ficha) | 3.343.978.240 | no disponible | safetensors MLX bf16 | MIT | Conversión independiente para Apple Silicon |
| baidu/Unlimited-OCR-2 | no disponible en la información | no disponible | no disponible | MIT | Modelo original en PyTorch; referencia de precisión float32 |
| Unlimited-OCR-2-MLX-8bit | no disponible | no disponible | MLX 8bit | MIT | 4,1 GB de ficheros, 5,5 GB de pico; casi las mismas palabras |
| Unlimited-OCR-2-MLX-4bit | no disponible | no disponible | MLX 4bit | MIT | 2,7 GB de ficheros, 4,1 GB de pico; alguna palabra distinta ocasional |

No se dispone de datos de otros modelos de OCR comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo puede leer mal o inventar palabras; según la model card, el original de Baidu comete el mismo tipo de errores. Conviene verificar contra la página cualquier contenido crítico.
- Al procesar juntas varias páginas casi vacías, una página puede recibir el texto de otra.
- No puede leer sinhala: tres páginas reales se generaron en otros sistemas de escritura.
- No se midieron escaneos, fotografías, escritura manuscrita ni la mayoría de idiomas.
- La tasa de error de caracteres del 0,4% cubre solo bloques de texto, no tablas, fórmulas ni imágenes.
- Es una conversión independiente, no una publicación de Baidu; los ficheros Python originales no se incluyen y `auto_map` se eliminó de `config.json`.
- La licencia MIT permite uso comercial, pero se recomienda citar el trabajo original de Baidu (paper arXiv:2610.39308).
- Solo funciona en Apple Silicon mediante MLX; no es desplegable en GPU NVIDIA en este formato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yasas/Unlimited-OCR-2-MLX-bf16
- Variante 8bit: https://huggingface.co/yasas/Unlimited-OCR-2-MLX-8bit
- Variante 4bit: https://huggingface.co/yasas/Unlimited-OCR-2-MLX-4bit
- Modelo base: https://huggingface.co/baidu/Unlimited-OCR-2
- Paper: https://arxiv.org/abs/2610.39308
- Código de Baidu: https://github.com/baidu/Unlimited-OCR
- DeepSeek-OCR (codificador visual de referencia): https://github.com/deepseek-ai/DeepSeek-OCR
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
