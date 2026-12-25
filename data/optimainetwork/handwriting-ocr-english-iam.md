# optimainetwork/handwriting-ocr-english-iam

## Resumen

El modelo `optimainetwork/handwriting-ocr-english-iam` es un conjunto de checkpoints de reconocimiento de escritura manuscrita inglesa obtenidos mediante ajuste fino completo (todos los pesos) de dos modelos visión-lenguaje pequeños: PaddleOCR-VL-1.6 y Qwen3-VL-2B-Instruct. Lo publica el usuario de Hugging Face `optimainetwork` y su tarea es convertir una imagen de una línea manuscrita en su transcripción de texto exacta.

El interés técnico del repositorio no está en una arquitectura nueva, sino en la metodología experimental: cada checkpoint se entrena con una mitad de escritores (`a` o `b`) de un split aleatorio (`split0`, `split1`) para evaluar en la otra mitad, evitando fugas de identidad de escritor. El repositorio agrupa cinco carpetas (`paddleocr-vl-1.6-split0a`, `-split0b`, `-split1a`, `-split1b` y `qwen3-vl-2b-split0a`, `-split0b`) con los pesos completos.

Es relevante para investigadores que trabajan en OCR de escritura manuscrita y quieran comparar el rendimiento de un VLM especializado en OCR frente a un VLM generalista de 2B de parámetros sobre el IAM Handwriting Database. La licencia es de solo uso en investigación no comercial, derivada de las restricciones del propio dataset IAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (image-text-to-text) basado en PaddleOCR-VL-1.6 y Qwen3-VL-2B-Instruct |
| Parametros totales | No disponible de forma explícita; el repo ocupa 1,8 GB en safetensors (bfloat16), compatible con modelos de ~2B de parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors en bfloat16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `other` / `research-use-only` (solo investigación no comercial) |
| Formato de pesos | safetensors |
| Modelo base | PaddlePaddle/PaddleOCR-VL-1.6 y Qwen/Qwen3-VL-2B-Instruct |
| Tarea | Reconocimiento de escritura manuscrita por línea (OCR) |
| Entrenamiento | Ajuste fino completo con transformers 5.20.2 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

Se parte de dos modelos visión-lenguaje: PaddleOCR-VL-1.6 (especializado en OCR) y Qwen3-VL-2B-Instruct (VLM generalista de 2B). Sobre ambos se realiza un ajuste fino completo de todos los pesos para la tarea de transcripción de líneas manuscritas en inglés extracídas de la base IAM Handwriting Database. El procesador y el tokenizador se heredan del modelo base.

Los prompts empleados durante el entrenamiento fueron distintos según la familia base: `OCR:` para los checkpoints derivados de PaddleOCR-VL y `Transcribe the handwritten text in this image exactly as written. Output only the transcription, with no explanation.` para los derivados de Qwen3-VL. La estrategia de partición es por mitad de escritores (`a`/`b`) dentro de splits aleatorios (`split0`, `split1`), de modo que cada checkpoint pueda evaluarse en la otra mitad de escritores sin solapamiento de identidad. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO.

## Capacidades

- OCR de líneas individuales de escritura manuscrita en inglés.
- Transcripción literal de texto a partir de imagen, con el prompt adecuado.
- Soporte natural para pipeline `image-text-to-text` de transformers, cargando el modelo con `AutoModelForImageTextToText` y `AutoProcessor`.
- Capacidad de evaluación controlada por escritor gracias al diseño de splits (`split0`/`split1` × `a`/`b`).
- No se documenta soporte de tool calling, agentes o razonamiento multi-paso.
- No se documentan capacidades de visión general más allá de OCR de texto manuscrito.
- Multilingüe: no; solo inglés.

## Casos de uso

- Investigación en reconocimiento de escritura manuscrita: evaluación comparativa de VLMs especializados (PaddleOCR-VL) frente a VLMs generalistas de 2B (Qwen3-VL) sobre líneas del IAM con particiones controladas por escritor.
- Benchmarking de robustez al cambio de escritor: uso de los checkpoints entrenados con escritores `a` para testear sobre escritores `b` y viceversa, midiendo generalización real y no memorización de estilos.
- Digitalización de formularios manuscritos en entornos de investigación: transcripción de campos de texto manuscrito en inglés con un modelo ligero (~2B) desplegable en una GPU consumer.
- Extracción de texto de cuadernos y apuntes escaneados: transcripción de líneas sueltas tras un paso previo de detección/seccionado.
- Análisis de colecciones históricas o académicas en inglés bajo un marco de proyecto de investigación no comercial.
- Pipeline de preprocesado de datos para entrenar o validar otros modelos OCR: generación de pseudoetiquetas sobre escritura manuscrita inglesa.
- Comparación de prompts OCR (`OCR:` frente a una instrucción natural) como línea de trabajo metodológica en VLMs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 1,8 GB en safetensors bfloat16; con overhead de activaciones, entorno de inferencia de imagen y KV cache, se estima ~4-6 GB de VRAM para modelos de ~2B en bfloat16. Cuantización a 8 bits o 4 bits reduce el requisito a ~2-3 GB, aunque los checkpoints no se publican en esos formatos.
- GPU recomendadas: RTX 4090, RTX 3090, A10, L4 o superiores para inferencia cómoda; A100/H100 no son necesarias.
- GPU consumer: sí, cabe en una RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o cualquier GPU con ≥8 GB.
- Despliegue: no se documentan scripts de vLLM, TGI, llama.cpp u Ollama; el autor proporciona un snippet de carga con `transformers` (versión 5.20.2) y `safetensors`, descargando los pesos de cada carpeta con `hf_hub_download` y aplicando `load_state_dict(..., strict=False)`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optimainetwork/handwriting-ocr-english-iam | ~2B (repos 1,8 GB) | No disponible | OCR manuscrito inglés | research-use-only | Hugging Face (0 descargas) |
| PaddlePaddle/PaddleOCR-VL-1.6 | No disponible | No disponible | OCR visión-lenguaje | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-2B-Instruct | ~2B | No disponible | VLM generalista | Apache 2.0 | Hugging Face |
| TrOCR (Microsoft, modelos handwriting) | No disponible | No disponible | OCR de líneas | MIT/otros según checkpoint | Hugging Face |

La principal diferencia frente a los bases es la especialización en escritura manuscrita inglesa y la partición por escritor; frente al modelo base, la licencia se restringe a uso en investigación no comercial por la naturaleza del dataset IAM.

## Limitaciones y advertencias

- Licencia `research-use-only`: no se permite uso comercial, ya que el IAM Handwriting Database solo admite fines de investigación no comercial.
- Solo inglés: el modelo no está entrenado ni evaluado en castellano ni en otros idiomas.
- Entrenado únicamente para líneas manuscritas aisladas; no se documenta rendimiento sobre páginas completas, texto impreso o formularios con múltiples campos.
- Los splits no son los oficiales de IAM (`split0`/`split1` aleatorios), por lo que los resultados no son comparables directamente con la literatura que usa los splits oficiales.
- Riesgo de alucinación inherente a modelos generativos de texto: puede producir transcripciones plausibles pero incorrectas en escritura ambigua o degradada.
- Solo se publican pesos en bfloat16; el usuario debe gestionar la cuantización si la necesita.
- No se ofrecen métricas (CER/WER) ni comparativas publicadas, por lo que la calidad real debe validarse por cuenta propia.
- La carga depende de transformers 5.20.2 y del emparejamiento con el procesador del modelo base; posibles desajustes si se usan versiones antiguas.
- Requiere citar la base de datos en trabajos derivados: Marti y Bunke, *The IAM-database: an English sentence database for offline handwriting recognition*, IJDAR 5, 2002.

## Enlaces

- Hugging Face: https://huggingface.co/optimainetwork/handwriting-ocr-english-iam
- Modelo base PaddleOCR-VL-1.6: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.6
- Modelo base Qwen3-VL-2B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Referencia del dataset IAM: Marti y Bunke, IJDAR 5, 2002 (no se proporciona URL en la información disponible)
