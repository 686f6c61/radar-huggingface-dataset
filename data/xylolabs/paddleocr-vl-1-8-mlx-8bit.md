# Xylolabs/PaddleOCR-VL-1.8-MLX-8bit

## Resumen

PaddleOCR-VL-1.8-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo PaddleOCR-VL-1.8 de PaddlePaddle, publicada por Xylolabs para su ejecución en Apple Silicon mediante la librería `mlx-vlm`. El modelo original es un sistema de visión-lenguaje especializado en OCR y parsing de documentos (pipeline `image-text-to-text`), y esta versión cuantizada reduce el peso a 1,09 GB para facilitar su despliegue en equipos con memoria unificada limitada.

La relevancia de esta ficha radica en que ofrece una alternativa ligera y ejecutable localmente en Mac para tareas de extracción de texto y estructura de documentos, con una licencia Apache-2.0 permisiva y una calibración específica para el stack MLX. El autor reporta métricas de divergencia KL frente a BF16 medidas en una NVIDIA H200, lo que permite evaluar la pérdida de precisión introducida por la cuantización.

No se dispone de información detallada sobre la arquitectura interna, el número de parámetros ni la longitud de contexto del modelo base en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX); el autor publica tambien variantes 4-bit y 6-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, 8-bit) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base PaddleOCR-VL-1.8 (tipo de transformer, mecanismo de atención, componentes de visión, etc.). Se sabe que el modelo base pertenece a la familia PaddleOCR-VL de PaddlePaddle, orientada al parsing de documentos, y que la versión 1.8 se entrena partiendo de PaddleOCR-VL-1.6 según una nota interna del autor en la model card. Tampoco se especifican el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La aportación de esta ficha concreta es la cuantización a 8 bits en MLX, calibrada para `mlx-vlm` en Apple Silicon. El autor reporta que la cuantización se evaluó frente a BF16 en una NVIDIA H200 (PyTorch 2.15.0+cu132, TF32 desactivado) sobre WikiText-2 (40x512), chat (40x512) y texto held-out (40x512), obteniendo una divergencia KL media de 0,005431 y una tasa de acuerdo Top-1 del 94,68 %. No se mencionan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- OCR y extracción de texto a partir de imágenes de documentos.
- Parsing de documentos: interpretación de estructura y contenido en páginas escaneadas o fotografías.
- Pipeline `image-text-to-text` con modo conversacional.
- Ejecución local en Apple Silicon mediante MLX y `mlx-vlm`.
- Generación de texto condicionada a imagen (prompt + imagen).
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Modo de razonamiento (etiquetas think): no disponible.

## Casos de uso

- Digitalización de archivos administrativos en Mac: el modelo puede procesar imágenes de facturas, formularios y contratos escaneados para extraer texto y estructura, aprovechando su tamaño reducido (1,09 GB) para ejecutarse en portátiles con memoria unificada.
- Extracción de texto en pipelines de investigación documental: integrado vía `mlx-vlm`, permite procesar lotes de páginas escaneadas localmente sin depender de servicios en la nube, lo que resulta útil cuando hay restricciones de privacidad sobre los documentos.
- Prototipado rápido de aplicaciones OCR en Apple Silicon: al estar calibrado para `mlx-vlm` y ocupar poco espacio, es adecuado para desarrolladores que quieran validar flujos de parsing de documentos en un Mac antes de escalar a infraestructura mayor.
- Preprocesado de corpus para entrenamiento de modelos: el modelo puede convertir imágenes de documentos en texto plano para alimentar pipelines de datos, con la ventaja de ejecutarse offline.
- Automatización de lectura de recibos y comprobantes en aplicaciones de finanzas personales: su tamaño permite incluirlo en apps de escritorio para Mac que necesiten extraer importes y fechas de imágenes sin conexión.
- Evaluación comparativa de cuantizaciones: el autor publica métricas KL frente a BF16 para las variantes 4, 6 y 8 bits, lo que permite usar esta ficha como referencia al decidir el equilibrio entre tamaño y precisión en despliegues reales.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a BF16, medidas en NVIDIA H200 (PyTorch 2.15.0+cu132, TF32 off) sobre WikiText-2 (40x512), chat (40x512) y texto held-out (40x512):

| Variante | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 0,70 GB | 0,363060 | 0,610685 | 0,429683 | 0,467809 | 53,26 % |
| Xylolabs MLX 6-bit | 0,90 GB | 0,025840 | 0,111693 | 0,043137 | 0,060223 | 82,21 % |
| Xylolabs MLX 8-bit | 1,09 GB | 0,001888 | 0,004708 | 0,009697 | 0,005431 | 94,68 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card enlaza a `BENCHMARKS.md` y `accuracy-by-size.csv` para comparaciones completas frente a builds públicos de MLX, pero su contenido no está incluido en la documentación proporcionada.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repositorio ocupa 1,1 GB; con la cuantización de 8 bits y los buffers de ejecución, se estima un consumo de memoria unificado en torno a 1,5-2 GB, aunque no se proporciona una cifra oficial.
- GPU recomendadas: el modelo está pensado para Apple Silicon (MLX); no se especifican GPUs NVIDIA o AMD compatibles con esta build.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada (Mac con chip M1 o superior), dado su tamaño reducido.
- Opciones de despliegue: `mlx-vlm` (comando `python -m mlx_vlm.generate`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta build.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/PaddleOCR-VL-1.8-MLX-8bit | no disponible | no disponible | Mean KL 0,005431; Top-1 94,68 % frente a BF16 | Apache-2.0 | Hugging Face (MLX) |
| Xylolabs/PaddleOCR-VL-1.8-MLX-6bit | no disponible | no disponible | Mean KL 0,060223; Top-1 82,21 % | Apache-2.0 | Hugging Face (MLX) |
| Xylolabs/PaddleOCR-VL-1.8-MLX-4bit | no disponible | no disponible | Mean KL 0,467809; Top-1 53,26 % | Apache-2.0 | Hugging Face (MLX) |
| PaddlePaddle/PaddleOCR-VL-1.8 (base) | no disponible | no disponible | referencia BF16 | Apache-2.0 | Hugging Face |

No se dispone de datos sobre otros modelos OCR comparables (por ejemplo, familias de OCR multimodal de otros autores) en la información proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- La cuantización a 8 bits introduce una pérdida de fidelidad respecto a BF16 (Mean KL 0,005431, Top-1 94,68 %), aceptable para la mayoría de usos pero no idéntica al modelo original.
- La build está orientada exclusivamente a MLX y Apple Silicon; no es directamente portable a CUDA ni a otros backends sin reconversión.
- No se especifican los idiomas soportados, por lo que no se puede garantizar cobertura multilingüe más allá de lo que indique el modelo base.
- No hay información sobre sesgos, tasas de alucinación ni comportamiento en documentos de baja calidad o dominios específicos.
- El modelo está especializado en OCR y parsing de documentos; no debe asumirse capacidad general de razonamiento o generación de texto fuera de ese ámbito.
- La model card contiene notas internas del autor (`TODO`) que indican que la cadena de licencia y el `base_model` no están totalmente confirmados; conviene verificar la licencia del modelo base antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay validación comunitaria extensa.
- No se proporcionan requisitos de memoria oficiales ni benchmarks de tareas downstream.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-MLX-8bit
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Revisión del modelo base citada: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8/tree/7ce6ff8e4aac449e61f6086641912161b09216ae
- Variante 4-bit: https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-MLX-6bit
- Repositorio PaddleOCR en GitHub: https://github.com/PaddlePaddle/PaddleOCR
- Repositorio del autor (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper referenciado (arXiv:2612.04209): https://arxiv.org/abs/2612.04209
- Librería mlx-vlm: no disponible como enlace directo en la información proporcionada.
