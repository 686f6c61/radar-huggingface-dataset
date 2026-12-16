# yasas/Unlimited-OCR-2-MLX-4bit

## Resumen

Unlimited-OCR-2-MLX-4bit es una conversión independiente a MLX en cuantización de 4 bits del modelo Unlimited-OCR 2, desarrollado por el equipo ERNIE de Baidu. Está pensado para ejecutarse en Macs con Apple Silicon y convierte páginas de documentos en texto estructurado, incluyendo tablas, fórmulas y la posición de cada bloque. No es un lanzamiento oficial de Baidu, sino una conversión realizada por el usuario yasas.

El modelo base es un sistema image-text-to-text orientado al parseo de documentos, con soporte multilingüe y una arquitectura que sigue el codificador visual de DeepSeek-OCR. Esta versión cuantizada reduce el repositorio a 2,7 GB con un pico de memoria medido de 4,1 GB en un M4 Pro, lo que la hace viable en equipos de consumo con memoria unificada.

Su relevancia radica en que permite ejecutar localmente un OCR de documentos avanzado en hardware Apple sin depender de servicios en la nube, con una tasa de error de caracteres del 0,4 % medida sobre un PDF en inglés de 15 páginas y un formato de salida que incluye coordenadas de bloque normalizadas de 0 a 999.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal image-text-to-text; el codificador visual sigue DeepSeek-OCR) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado y no se debe inferir el tamaño a partir de él) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (afín, grupos de 64) en embeddings y proyecciones del decodificador; el codificador visual, los routers y la cabeza de salida permanecen en bfloat16 |
| Idiomas soportados | Multilingüe (sin listado explícito; el sinhala no está soportado) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de que es un modelo multimodal image-text-to-text cuyo codificador visual sigue el diseño de DeepSeek-OCR. El modelo está orientado al parseo de documentos: recibe una o varias imágenes de páginas y genera texto con marcas estructurales. Cada página se introduce con la etiqueta `<PAGE>` y cada bloque se emite con el formato `<BLOCK>type[x1, y1, x2, y2]<FORK>content`, donde las coordenadas van de 0 a 999 relativas a la página.

Esta conversión no implicó entrenamiento alguno. Los pesos proceden de la revisión `cb16b920ec2249c4b280f3aa67942e00b5099122` del modelo base, verificada por SHA-256. Se cuantizaron a 4 bits (afín, grupos de 64) los embeddings y las proyecciones del decodificador, mientras que el codificador visual, los routers y la cabeza de salida se mantuvieron en bfloat16. Se eliminó `auto_map` de `config.json` porque los archivos Python de Baidu no se incluyen ni son necesarios. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Conversión de páginas de documentos a texto con estructura preservada: tablas, fórmulas y posición de cada bloque mediante coordenadas normalizadas de 0 a 999.
- Procesamiento multipágina: varias páginas pueden leerse como un único documento concatenando las etiquetas `<PAGE>` y las imágenes correspondientes.
- Salida con marcas estructurales explícitas (`<PAGE>`, `<BLOCK>`, `<FORK>`) que facilitan el postprocesado y la reconstrucción del layout.
- Soporte multilingüe declarado, aunque sin listado explícito de idiomas.
- Generación en streaming mediante `mlx-vlm`, con control de temperatura y tokens máximos.
- Capacidad de ejecución local en Apple Silicon con MLX.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- Digitalización de facturas y albaranes en Mac: el modelo extrae texto y coordenadas de bloque de cada página, lo que permite reconstruir tablas de importes y campos clave sin servicios en la nube, con un pico de memoria de 4,1 GB.
- Parseo de artículos científicos con fórmulas: al preservar fórmulas y posiciones de bloque, resulta adecuado para convertir PDFs de papers en texto estructurado que luego se indexa o se convierte a Markdown/LaTeX.
- Procesamiento por lotes de documentos multipágina: la API de Python permite cargar varias páginas como un solo documento, útil para digitalizar contratos o informes completos en local.
- Extracción de tablas para análisis posterior: las coordenadas de bloque permiten separar celdas y filas y alimentar pipelines de análisis de datos o ETL.
- Archivado y búsqueda en corpus documentales: la salida estructurada con posiciones facilita la indexación y la reconstrucción del layout original en visores.
- Prototipado de pipelines de OCR en investigación: al ser una conversión MLX ligera (2,7 GB), es adecuada para experimentar en portátiles Apple Silicon sin GPU dedicada.
- Verificación de calidad documental: la tasa de error de caracteres del 0,4 % en inglés la hace apta para tareas de control de calidad donde se revisa el texto extraído frente a la página.

## Benchmarks y rendimiento

Los datos disponibles comparan la salida de esta conversión con la del código PyTorch en float32 de Baidu, medidos en un M4 Pro:

| Metrica | bf16 | 8bit | 4bit |
|---|---|---|---|
| Cuatro documentos sintéticos de hasta diez páginas (mlx-vlm) | mismas palabras | mismas palabras | mismas palabras |
| Coordenadas de bloque que difieren, de 284 | 20 | 82 | 119 |
| Diferencia máxima en escala 0-999 | 3 | 3 | 5 |
| Cuatro páginas de un PDF real: caracteres que difieren, de 10 751 | 0 | 11 (un símbolo de fórmula) | 19 |
| Tasa de error de caracteres en PDF inglés de 15 páginas | 0,4 % | 0,4 % | 0,4 % |

Las dos últimas filas se midieron con el runtime MLX propio del conversor en lugar de mlx-vlm, y la tasa de error cubre solo bloques de texto, no tablas, fórmulas ni imágenes. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 4,1 GB de pico medido en un M4 Pro para la versión 4 bits; la versión 8 bits requiere 5,5 GB y la bf16 8,1 GB.
- GPU recomendadas: Apple Silicon (medido en M4 Pro); no hay datos para GPU NVIDIA.
- Cabe en equipos de consumo Apple Silicon con memoria unificada suficiente (a partir de 8 GB en la práctica, aunque no se especifica un mínimo oficial).
- Opciones de despliegue: `mlx-vlm` (probado con la versión 0.8.5) mediante CLI `python -m mlx_vlm.generate` o la API de Python `load`/`stream_generate`. No se documentan vLLM, llama.cpp, Ollama ni TGI para esta conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yasas/Unlimited-OCR-2-MLX-4bit | No disponible | No disponible | CER 0,4 % en PDF inglés de 15 páginas (medido por el conversor) | MIT | Hugging Face, MLX |
| yasas/Unlimited-OCR-2-MLX-8bit | No disponible | No disponible | CER 0,4 %; 82 de 284 coordenadas difieren | MIT | Hugging Face, MLX |
| yasas/Unlimited-OCR-2-MLX-bf16 | No disponible | No disponible | CER 0,4 %; 20 de 284 coordenadas difieren | MIT | Hugging Face, MLX |
| baidu/Unlimited-OCR-2 | No disponible | No disponible | Referencia en float32 PyTorch | MIT | Hugging Face, PyTorch |

No se dispone de datos de parámetros ni de contexto para ninguno de los modelos comparados, por lo que la comparativa se limita a cuantización, memoria, fidelidad de salida y licencia.

## Limitaciones y advertencias

- El modelo puede leer mal o inventar palabras; el original de Baidu comete el mismo tipo de errores. Conviene verificar contra la página cualquier contenido crítico.
- Al leer juntas varias páginas casi vacías, una puede recibir el texto de otra.
- No puede leer sinhala: tres páginas reales salieron en otros sistemas de escritura.
- No se han medido escaneos, fotos, escritura manuscrita ni la mayoría de idiomas.
- La cuantización a 4 bits introduce diferencias en coordenadas de bloque (119 de 284 frente a 20 en bf16) y en caracteres (19 de 10 751 en un PDF real), aunque la tasa de error de caracteres se mantiene en 0,4 %.
- La tasa de error de caracteres medida solo cubre bloques de texto, no tablas, fórmulas ni imágenes.
- Es una conversión independiente, no un lanzamiento oficial de Baidu; no incluye los archivos Python originales y se eliminó `auto_map` de `config.json`.
- La licencia MIT permite uso comercial, pero se recomienda citar el trabajo original de Baidu ERNIE Team.
- No hay datos sobre sesgos, latencia ni throughput en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yasas/Unlimited-OCR-2-MLX-4bit
- Modelo base: https://huggingface.co/baidu/Unlimited-OCR-2
- Versión bf16: https://huggingface.co/yasas/Unlimited-OCR-2-MLX-bf16
- Versión 8 bits: https://huggingface.co/yasas/Unlimited-OCR-2-MLX-8bit
- Paper: https://arxiv.org/abs/2610.39308
- Código de Baidu: https://github.com/baidu/Unlimited-OCR
- DeepSeek-OCR (referencia del codificador visual): https://github.com/deepseek-ai/DeepSeek-OCR
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
