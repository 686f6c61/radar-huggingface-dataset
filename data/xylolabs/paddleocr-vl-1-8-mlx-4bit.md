# Xylolabs/PaddleOCR-VL-1.8-MLX-4bit

## Resumen

PaddleOCR-VL-1.8-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo PaddleOCR-VL-1.8, un modelo multimodal de tipo image-text-to-text especializado en OCR y análisis de documentos. Lo publica Xylolabs, que toma el modelo base de PaddlePaddle (versión `7ce6ff8e4aac`) y lo calibra para `mlx-vlm` en Apple Silicon. El repositorio ocupa 0,7 GB, lo que permite ejecutar OCR de documentos en equipos con memoria unificada limitada.

El modelo resuelve el problema de extraer texto, estructura y contenido de imágenes de documentos (páginas escaneadas, capturas, tablas, formularios) mediante un único modelo de visión y lenguaje, en lugar de pipelines separados de detección de texto, reconocimiento y reconstrucción de layout. Su relevancia actual radica en que el modelo base PaddleOCR-VL-1.8 se presenta como una versión con mayor precisión, inferencia más rápida y cobertura de idiomas más amplia para el análisis de documentos, y esta variante cuantizada lo hace viable en portátiles Mac.

La cuantización a 4 bits (por debajo de 4,5 bits por peso) implica una degradación medible de la fidelidad respecto al BF16 original: la divergencia KL media es 0,467809 y la coincidencia Top-1 es del 53,26 %, frente al 94,68 % de la variante de 8 bits. Es, por tanto, una opción orientada a entornos con restricciones de memoria, no a máxima precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; el repositorio declara `paddleocr_vl` y `custom_code`) |
| Parametros totales | no disponible (el recuento del Hub es sin verificar y no debe usarse para inferir tamaño) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits MLX (por debajo de 4,5 bpw); existen variantes de 6 bits y 8 bits del mismo autor |
| Idiomas soportados | no disponible (la model card del base menciona cobertura de idiomas más amplia, sin listado) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX), librería `mlx` |
| Tamaño del repositorio | 0,7 GB |
| Modelo base | PaddlePaddle/PaddleOCR-VL-1.8 (revisión `7ce6ff8e4aac`) |
| Pipeline | image-text-to-text |
| Librería / runtime | mlx, mlx-vlm |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base en la información proporcionada (tipo de encoder visual, backbone de lenguaje, número de capas o mecanismo de atención). El repositorio declara la etiqueta `custom_code`, lo que indica que la carga requiere código personalizado y no una clase estándar de transformers. El modelo es de tipo conversacional y multimodal: recibe imagen y texto y genera texto.

Respecto al entrenamiento, la información disponible solo indica que el modelo base PaddleOCR-VL-1.8 se entrena partiendo de PaddleOCR-VL-1.6, según el artículo asociado (arXiv:2612.04209), y que la versión 1.8 se presenta con mayor precisión, inferencia más rápida y mayor cobertura lingüística. No hay datos sobre número de tokens, composición del dataset, ni si se empleó RLHF o DPO. La cuantización de Xylolabs está calibrada para `mlx-vlm` en Apple Silicon; la medición de precisión se realizó en una NVIDIA H200 con PyTorch 2.15.0+cu132 y TF32 desactivado, comparando contra BF16 sobre WikiText-2 (40x512), chat (40x512) y texto reservado (40x512).

## Capacidades

- OCR de imágenes y páginas de documentos, con salida de texto en formato conversacional.
- Análisis de documentos (document parsing): extracción de contenido y estructura de páginas escaneadas o capturas.
- Entrada multimodal imagen + texto con prompts libres (el ejemplo de la model card usa el prompt `OCR:`).
- Generación de texto condicionada a imagen, con hasta 1024 tokens en el ejemplo de arranque rápido.
- Ejecución local en Apple Silicon mediante `mlx-vlm`.
- No se documentan en la información disponible: soporte de tool calling o function calling, modo agente, razonamiento multi-paso, modo thinking, audio ni visión general fuera del ámbito de documentos.

## Casos de uso

- Digitalización de archivo administrativo en Mac: procesar lotes de páginas escaneadas (facturas, expedientes, actas) con el prompt `OCR:` y volcar el texto a un índice de búsqueda. El tamaño de 0,7 GB permite ejecutarlo en un portátil sin GPU dedicada.
- Extracción de texto de capturas de pantalla en flujos de soporte: convertir imágenes enviadas por usuarios en texto para clasificación posterior, ejecutando el modelo en local para no enviar documentos sensibles a la nube.
- Preprocesado de corpus para investigación: generar transcripciones de documentos históricos o técnicos escaneados antes de aplicar modelos de lenguaje de mayor tamaño, aprovechando la inferencia local y la licencia Apache-2.0.
- Automatización de entrada de datos en macOS: integrar el modelo en un script con `mlx-vlm` que lea formularios y devuelva el texto para validación con reglas o expresiones regulares.
- Prototipado de pipelines de document parsing en equipos de desarrollo con memoria unificada de 8-16 GB, donde las variantes de 6 u 8 bits no caben junto al resto del entorno.
- Evaluación comparativa de cuantizaciones: usar esta variante de 4 bits como referencia de mínima huella frente a las de 6 y 8 bits del mismo autor, midiendo el impacto en la calidad de extracción sobre un conjunto propio de documentos.
- Procesamiento por lotes en servidores Apple Silicon (Mac Studio): desplegar el modelo con `mlx-vlm` para tareas de OCR de baja concurrencia donde no se justifica una GPU NVIDIA.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente a BF16 (no benchmarks de tareas como MMLU o HumanEval). Medido en NVIDIA H200 con PyTorch 2.15.0+cu132, TF32 desactivado, sobre WikiText-2 (40x512), chat (40x512) y texto reservado (40x512):

| Variante | Tamaño | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit (esta) | 0,70 GB | 0,363060 | 0,610685 | 0,429683 | 0,467809 | 53,26 % |
| Xylolabs MLX 6-bit | 0,90 GB | 0,025840 | 0,111693 | 0,043137 | 0,060223 | 82,21 % |
| Xylolabs MLX 8-bit | 1,09 GB | 0,001888 | 0,004708 | 0,009697 | 0,005431 | 94,68 % |

No se han publicado resultados de benchmarks de tareas (precisión de OCR, MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repositorio de pesos ocupa 0,70 GB; el consumo real en memoria unificada será superior por el estado de MLX y el contexto, pero no se proporciona una cifra medida.
- Hardware objetivo: Apple Silicon (MLX), dado que los pesos están calibrados para `mlx-vlm`. La medición de precisión se hizo en NVIDIA H200, pero esa cifra corresponde a la evaluación, no al despliegue previsto.
- GPU consumer: cabe en equipos Apple Silicon con memoria unificada moderada; no se especifica el mínimo recomendado.
- Opciones de despliegue: `mlx-vlm` (comando `python -m mlx_vlm.generate`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tamaño | Cuantización | Mean KL vs BF16 | Top-1 | Licencia |
|---|---:|---|---:|---:|---|
| Xylolabs PaddleOCR-VL-1.8-MLX-4bit | 0,70 GB | 4 bits MLX | 0,467809 | 53,26 % | Apache-2.0 |
| Xylolabs PaddleOCR-VL-1.8-MLX-6bit | 0,90 GB | 6 bits MLX | 0,060223 | 82,21 % | Apache-2.0 |
| Xylolabs PaddleOCR-VL-1.8-MLX-8bit | 1,09 GB | 8 bits MLX | 0,005431 | 94,68 % | Apache-2.0 |
| PaddlePaddle/PaddleOCR-VL-1.8 (BF16) | no disponible | sin cuantizar | referencia | referencia | Apache-2.0 |

No hay datos en la información proporcionada sobre modelos comparables de otros autores (parámetros, contexto o rendimiento en tareas de OCR).

## Limitaciones y advertencias

- La cuantización de 4 bits degrada notablemente la fidelidad: Mean KL de 0,467809 y Top-1 del 53,26 % frente a BF16. Para extracción de documentos donde los errores de carácter importan, las variantes de 6 u 8 bits son preferibles si la memoria lo permite.
- Riesgo de alucinación y de omisión de texto en OCR: no se han publicado métricas de precisión de extracción sobre documentos reales en la información disponible.
- Longitud de contexto no disponible; el ejemplo de la model card limita la generación a 1024 tokens, lo que puede truncar páginas densas.
- Idiomas soportados no disponibles; aunque el modelo base anuncia mayor cobertura lingüística, no hay listado verificable.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial, con obligación de conservar avisos de licencia y el archivo NOTICE del repositorio.
- Requiere código personalizado (`custom_code`) y la librería `mlx`; no es un checkpoint portable a otros runtimes sin conversión.
- La model card incluye notas internas del autor sin resolver (confirmación de cadena de licencia y de modelo base), lo que indica documentación incompleta.
- El recuento de parámetros del Hub está sin verificar; no debe usarse para estimar tamaño ni memoria.
- El modelo está calibrado para Apple Silicon; su uso en GPU NVIDIA no está documentado como soportado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-MLX-4bit
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Revisión del modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8/tree/7ce6ff8e4aac449e61f6086641912161b09216ae
- Variante 6 bits: https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-MLX-8bit
- Guía de ejecución: https://modelzoo.xylolabs.com/m/paddleocr-vl-1.8-mlx-4bit/
- Runtime mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Artículo citado: arXiv:2612.04209
- Repositorio de herramientas de cuantización del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
