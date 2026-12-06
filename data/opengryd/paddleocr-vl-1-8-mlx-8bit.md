# OpenGryd/PaddleOCR-VL-1.8-MLX-8bit

## Resumen

PaddleOCR-VL-1.8-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo PaddlePaddle/PaddleOCR-VL-1.8, un modelo de visión-lenguaje de 0,9 mil millones de parámetros especializado en el análisis de documentos. El modelo original lo desarrolla PaddlePaddle (equipo de Baidu) y está construido sobre la base de ERNIE-4.5. Esta versión concreta la publica el usuario OpenGryd y está pensada para ejecutarse localmente en Apple Silicon (chips de la serie M) mediante la librería mlx-vlm.

El modelo resuelve el problema del OCR y el parseo estructurado de documentos: convierte imágenes de páginas en Markdown o JSON, reconoce tablas, fórmulas en LaTeX, gráficos, sellos y hace text spotting (detección más reconocimiento). Su relevancia radica en que permite pipelines de OCR completamente en local, sin que los datos salgan de la máquina, con un tamaño reducido (unos 1,09 GB en disco) y una ventana de contexto de hasta 131.072 tokens.

La cuantización afecta solo al modelo de lenguaje (8 bits afines, tamaño de grupo 64), mientras que la torre de visión se mantiene en bf16. El repositorio requiere `trust_remote_code=True` porque incluye código de modelado propio con el tipo de modelo `paddleocr_vl`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (`PaddleOCRVLForConditionalGeneration`, tipo `paddleocr_vl`), basada en ERNIE-4.5 |
| Parametros totales | 905.601.648 (~0,9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 131.072 tokens |
| Tipos de cuantizacion | 8 bits afines (MLX), grupo 64, solo en el modelo de lenguaje; vision tower en bf16 |
| Idiomas soportados | en, zh, multilingue |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), ~1,09 GB en disco |

## Arquitectura y entrenamiento

El modelo es un vision-lenguaje transformer con un codificador de visión y un modelo de lenguaje basado en ERNIE-4.5. El codificador de visión usa parches de 14 px y agrupa 784 px por token fusionado, lo que da una rejilla de 28 px por token (14 de parche × 2 de fusión). La cuantización de esta versión no altera el tokenizador, la plantilla de chat ni el código de procesamiento, que son copias idénticas del modelo base; solo se reescriben `config.json` (bloque de cuantización) y `tokenizer_config.json`.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en la información proporcionada. El presupuesto de resolución de visión se mantiene sin cambios respecto al original: `max_pixels` = 1.003.520 (unos 1.280 tokens de visión fusionados) y `min_pixels` = 112.896. Los autores advierten explícitamente de que elevar ese tope por encima de 1.003.520 provoca que el modelo cambie intermitentemente de OCR a su formato de spotting, intercalando tokens de localización tras las líneas de texto, y en algunas páginas nunca emite token de parada.

## Capacidades

- OCR de página completa en formatos Markdown y JSON.
- Análisis de maquetación (layout analysis).
- Reconocimiento de tablas (estructura).
- Reconocimiento de fórmulas en LaTeX.
- Reconocimiento de gráficos y sellos.
- Text spotting (detección más reconocimiento).
- Procesamiento multilingüe (inglés, chino y otros).
- Ejecución local en Apple Silicon mediante mlx-vlm, con servidor compatible con la API de OpenAI (`mlx_vlm.server`).

## Casos de uso

- Digitalización de facturas y recibos: el modelo lee el documento y devuelve Markdown o JSON estructurado, adecuado para extraer importes y líneas de detalle en un pipeline contable que no puede enviar datos a la nube.
- Extracción de tablas de informes financieros: reconoce la estructura de la tabla y la convierte en formato tabular, útil para alimentar hojas de cálculo o bases de datos.
- Conversión de artículos científicos a texto: reconoce fórmulas en LaTeX y las integra en el Markdown resultante, lo que facilita la reutilización en publicaciones o wikis.
- Procesamiento de formularios y certificados: con el análisis de maquetación y el reconocimiento de sellos, permite clasificar y validar documentos administrativos escaneados.
- OCR en dispositivos de Apple Silicon: al ocupar unos 1,09 GB y ejecutarse con mlx-vlm, cabe en portátiles de la serie M para procesar documentos sin conexión.
- Digitalización de menús, directorios y cartas comerciales: el modelo maneja páginas con texto denso y maquetación variada, devolviendo el contenido en orden de lectura.
- Servicio interno de OCR: desplegado con `mlx_vlm.server` en el puerto 8120, expone un endpoint compatible con OpenAI para integrarlo en aplicaciones existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card incluye una medición propia del presupuesto de resolución sobre 20 páginas sintéticas renderizadas a unos 200 DPI, con decodificación greedy y penalización de repetición 1,1:

| Etapa | max_pixels | Tokens de prompt por página (media) | Páginas probadas | Páginas en formato spotting | Páginas sin token de parada |
|---|---|---|---|---|---|
| 3×3 (este repo) | 1.003.520 | 1.244 | 20 | 0 | 0 |
| 4×4 | 1.806.336 | 2.179 | 20 | 1 | 0 |
| 5×5 | 2.822.400 | 3.343 | 20 | 5 | 0 |
| 6×6 | 4.064.256 | 4.632 | 12 | 2 | 1 |

## Requisitos de hardware

- VRAM/unificada estimada: unos 1,09 GB de pesos en disco; en memoria unificada de Apple Silicon se necesita espacio adicional para el codificador de visión en bf16 y las activaciones, por lo que conviene reservar al menos 3-4 GB.
- GPU recomendadas: chips de Apple de la serie M (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No está pensado para GPU NVIDIA ni AMD, ya que usa el framework MLX.
- Cabe en equipos de consumo: cualquier Mac con Apple Silicon y memoria unificada suficiente puede ejecutarlo.
- Opciones de despliegue: mlx-vlm (API de Python) y `mlx_vlm.server` para endpoints compatibles con OpenAI. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PaddleOCR-VL-1.8-MLX-8bit (este) | ~0,9B | 131.072 | apache-2.0 | Hugging Face, MLX |
| PaddlePaddle/PaddleOCR-VL-1.8 (base) | ~0,9B | 131.072 | apache-2.0 | Hugging Face, transformers |
| OpenGryd/PaddleOCR-VL-1.6-MLX-8bit | ~0,9B (versión 1.6) | no disponible | apache-2.0 | Hugging Face, MLX |
| mlx-community/PaddleOCR-VL-1.8-bf16 | ~0,9B | 131.072 | apache-2.0 | Hugging Face, MLX |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización de 8 bits introduce una pequeña pérdida de precisión frente al modelo base en bf16/fp16.
- Requiere `trust_remote_code=True`, ya que el repositorio incluye código de modelado propio; conviene revisarlo antes de ejecutarlo en producción.
- No se debe elevar `max_pixels` por encima de 1.003.520: el modelo cambia intermitentemente a formato de spotting y puede no emitir token de parada. El fallo no es monótono en resolución y afecta también a la implementación oficial en transformers con bf16.
- Los prompts deben tener la forma exacta `OCR:`; sufijos libres pueden hacer que el modelo entre en modo spotting con coordenadas inline.
- Es necesario incluir la imagen mediante `apply_chat_template(...)`; un prompt sin marcador de imagen produce una respuesta vacía.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible, pero son inherentes a los modelos de lenguaje.
- La licencia apache-2.0 permite uso comercial, pero el código de modelado personalizado y las dependencias de mlx-vlm deben cumplir sus propias licencias.
- El modelo está orientado a Apple Silicon; no es portable directamente a otras plataformas sin reconversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenGryd/PaddleOCR-VL-1.8-MLX-8bit
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Versión bf16 en MLX: https://huggingface.co/mlx-community/PaddleOCR-VL-1.8-bf16
- Versión anterior 1.6 en MLX: https://huggingface.co/OpenGryd/PaddleOCR-VL-1.6-MLX-8bit
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
