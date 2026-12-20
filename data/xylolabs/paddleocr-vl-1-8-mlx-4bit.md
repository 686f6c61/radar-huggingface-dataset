# Xylolabs/PaddleOCR-VL-1.8-MLX-4bit

## Resumen
PaddleOCR-VL-1.8-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo PaddleOCR-VL-1.8, desarrollado originalmente por PaddlePaddle (equipo de Baidu) y convertido por Xylolabs para su ejecución en Apple Silicon mediante la librería `mlx-vlm`. El modelo base es un modelo multimodal de tipo image-text-to-text especializado en OCR y análisis de documentos (document parsing), capaz de recibir una imagen de página y devolver texto estructurado o respuestas conversacionales sobre su contenido.

La relevancia de esta variante concreta es práctica: reduce el peso del repositorio a 0,70 GB en un único conjunto de pesos safetensors cuantizados, lo que permite desplegar un modelo de OCR de última generación en portátiles y equipos Mac con memoria unificada limitada, sin depender de GPU dedicadas ni de servicios en la nube. La cuantización está calibrada específicamente para `mlx-vlm` y se publica con métricas de divergencia KL frente a BF16, lo que facilita decidir entre las variantes de 4, 6 y 8 bits según la restricción de memoria.

El modelo se distribuye bajo licencia Apache-2.0, igual que el modelo base, y está etiquetado con el pipeline `image-text-to-text` y el tag `conversational`. No se dispone de datos públicos de descargas ni de validación de la comunidad en el momento de redactar esta ficha (0 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; el autor no detalla la arquitectura interna en la información proporcionada) |
| Parametros totales | no disponible (el recuento de parámetros no está verificado y no debe inferirse del tamaño de los pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX, por debajo de 4,5 bpw); el autor publica también variantes de 6-bit y 8-bit |
| Idiomas soportados | no disponible (el campo de idiomas no está informado en el Hub; el modelo base se describe como con "broader language coverage" sin detallar) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX, librería `mlx`) |

Datos adicionales del repositorio: tamaño del repo 0,70 GB, librería `mlx`, pipeline `image-text-to-text`, modelo base `PaddlePaddle/PaddleOCR-VL-1.8` (revisión `7ce6ff8e4aac`), relación `quantized`, código personalizado (`custom_code`), referencia a arXiv:2612.04209.

## Arquitectura y entrenamiento
La información proporcionada no detalla la arquitectura interna del modelo base (no se especifica si es un transformer denso, un modelo híbrido visión-lenguaje ni el número de capas o cabezas). Lo que sí se indica es que PaddleOCR-VL-1.8 es la versión 1.8 de la familia PaddleOCR-VL de PaddlePaddle, orientada a "higher accuracy, faster inference and broader language coverage for document parsing", y que, según el paper citado, el entrenamiento de la versión 1.8 parte de PaddleOCR-VL-1.6. No se dispone del número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

En cuanto a la cuantización, el trabajo de Xylolabs consiste en una conversión a 4 bits en MLX calibrada para `mlx-vlm` sobre Apple Silicon. El autor publica métricas de fidelidad frente a BF16 medidas en una NVIDIA H200 (PyTorch 2.15.0+cu132, TF32 desactivado) sobre WikiText-2 (40×512), chat (40×512) y texto reservado (held-out, 40×512). Para la variante de 4 bits, la divergencia KL media es 0,467809 y la coincidencia Top-1 es 53,26%, valores notablemente peores que las variantes de 6 bits (KL medio 0,060223, Top-1 82,21%) y 8 bits (KL medio 0,005431, Top-1 94,68%). El propio autor describe la variante de 4 bits como "for memory-limited setups", es decir, un compromiso explícito entre tamaño y fidelidad.

## Capacidades
- Reconocimiento óptico de caracteres (OCR) sobre imágenes de páginas y documentos.
- Análisis y parseo de documentos (document parsing): extracción de texto y estructura a partir de imágenes.
- Generación de texto condicionada por imagen (pipeline image-text-to-text).
- Modo conversacional: el modelo está etiquetado como `conversational`, por lo que admite interacción multi-turno con imágenes como entrada.
- Soporte multilingüe: el modelo base anuncia una cobertura de idiomas más amplia que versiones anteriores, aunque no se detalla la lista de idiomas.
- No se documenta en la información disponible soporte de tool calling, function calling, agentes, modo de razonamiento explícito (thinking), audio o visión general más allá del OCR y el parseo de documentos.

## Casos de uso
- Digitalización de archivo en equipos Mac: procesar lotes de páginas escaneadas (facturas, actas, expedientes) ejecutando `mlx_vlm.generate` localmente en un Mac con memoria unificada, sin enviar documentos sensibles a servicios externos.
- Extracción de datos en aplicaciones de escritorio: integrar el modelo en una app macOS que permita al usuario arrastrar un PDF o una imagen y obtener el texto reconocido, aprovechando que el peso de 0,70 GB cabe en el presupuesto de memoria de un portátil.
- Prototipado rápido de pipelines de document parsing: usar la variante de 4 bits para validar la lógica de extracción y el formato de salida antes de pasar a la variante de 8 bits o al modelo BF16 en producción, donde la fidelidad (Top-1 94,68% en 8 bits) sea prioritaria.
- Asistente conversacional sobre documentos: gracias al tag `conversational`, plantear preguntas sobre el contenido de una página escaneada en una conversación multi-turno (por ejemplo, "¿cuál es el importe total?" y después "desglosa los conceptos").
- Procesamiento en el borde (edge) sin conectividad: escenarios de campo o entornos aislados donde no hay acceso a la nube y se requiere OCR local en hardware Apple Silicon.
- Evaluación comparativa de cuantizaciones: emplear las métricas publicadas (KL y Top-1) para elegir entre 4, 6 y 8 bits según la memoria disponible y el error tolerable en la tarea de OCR, ya que el autor proporciona `BENCHMARKS.md` y `accuracy-by-size.csv`.

## Benchmarks y rendimiento
El autor publica métricas de fidelidad de la cuantización frente a BF16 (no benchmarks de tareas como MMLU o HumanEval). Se midieron en NVIDIA H200 con PyTorch 2.15.0+cu132 y TF32 desactivado, sobre WikiText-2 (40×512), chat (40×512) y texto reservado (40×512):

| Variante | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit (esta ficha) | 0,70 GB | 0,363060 | 0,610685 | 0,429683 | 0,467809 | 53,26% |
| Xylolabs MLX 6-bit | 0,90 GB | 0,025840 | 0,111693 | 0,043137 | 0,060223 | 82,21% |
| Xylolabs MLX 8-bit | 1,09 GB | 0,001888 | 0,004708 | 0,009697 | 0,005431 | 94,68% |

No se han publicado resultados de benchmarks de tareas (OCR, MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM/memoria estimada para inferencia: el repositorio de pesos ocupa 0,70 GB; a ello hay que sumar la memoria del runtime MLX y de las activaciones, que no se detalla en la información disponible.
- GPU recomendadas: el modelo está pensado para Apple Silicon (MLX); el autor no publica requisitos de GPU NVIDIA u otras.
- Compatibilidad con GPU de consumo: al ser un formato MLX, está orientado a chips Apple M-series con memoria unificada; no se indica compatibilidad con GPU consumer NVIDIA o AMD.
- Opciones de despliegue: `mlx-vlm` (comando `python -m mlx_vlm.generate --model Xylolabs/PaddleOCR-VL-1.8-MLX-4bit --image page.png --prompt "OCR:" --max-tokens 1024`). No se documentan opciones para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/PaddleOCR-VL-1.8-MLX-4bit | no disponible | no disponible | Top-1 53,26% vs BF16 (KL medio 0,467809) | Apache-2.0 | Hugging Face, formato MLX 4-bit |
| Xylolabs/PaddleOCR-VL-1.8-MLX-6bit | no disponible | no disponible | Top-1 82,21% vs BF16 (KL medio 0,060223) | Apache-2.0 | Hugging Face, formato MLX 6-bit |
| Xylolabs/PaddleOCR-VL-1.8-MLX-8bit | no disponible | no disponible | Top-1 94,68% vs BF16 (KL medio 0,005431) | Apache-2.0 | Hugging Face, formato MLX 8-bit |
| PaddlePaddle/PaddleOCR-VL-1.8 (base) | no disponible | no disponible | referencia BF16 | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos OCR comparables (por ejemplo, de otras familias) en la información proporcionada.

## Limitaciones y advertencias
- La variante de 4 bits presenta una fidelidad baja frente a BF16 (Top-1 53,26%, KL medio 0,467809); el propio autor la recomienda solo para entornos con memoria limitada. Para producción con requisitos de precisión en OCR conviene evaluar la de 6 u 8 bits.
- Riesgo de alucinación y de errores de reconocimiento: no se han publicado evaluaciones específicas de OCR (tasa de caracteres erróneos, precisión por campo) para esta cuantización.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: la longitud de contexto y la lista de idiomas no están informadas; el modelo base anuncia mayor cobertura lingüística, pero sin detalle verificable.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y conservación de avisos; el autor incluye un fichero NOTICE con la revisión de origen y las modificaciones.
- Caveats de producción: el modelo requiere `custom_code` y la librería `mlx`, por lo que no es portable a runtimes estándar de PyTorch o a servidores Linux con GPU sin conversión adicional. El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria. Existen comentarios TODO en la model card del autor sobre la confirmación de la cadena de licencia y del modelo base, lo que aconseja verificar esos extremos antes de un despliegue crítico.

## Enlaces
- Hugging Face (esta cuantización): https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-MLX-4bit
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Variante 6-bit: https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-MLX-8bit
- Repositorio PaddleOCR en GitHub: https://github.com/PaddlePaddle/PaddleOCR
- Paper citado en los tags: arXiv:2612.04209
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Ficheros de referencia en el repo: BENCHMARKS.md, accuracy-by-size.csv, LICENSE, NOTICE
