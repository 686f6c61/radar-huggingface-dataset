# prithivMLmods/Xiaomi-OCR-0-GGUF

## Resumen

Xiaomi-OCR-0 es un modelo de lenguaje y visión (VLM) compacto de 0,8B parámetros desarrollado por Xiaomi, publicado en septiembre de 2026 (arXiv:2609.36136) y especializado en parsing unificado de documentos, OCR y respuesta visual a preguntas (VQA) orientada a documentos, además de extracción estructurada de información clave (KIE). La versión aquí descrita es la cuantización GGUF realizada por prithivMLmods a partir del modelo base xiaomi-research/Xiaomi-OCR-0.

El modelo se post-entrenó a partir de Qwen/Qwen3.5-0.8B-Base sobre un corpus de aproximadamente 170 millones de muestras, mediante un proceso en tres fases que combina anclaje espacial de texto (Q-Mask), preentrenamiento continuo centrado en OCR y aprendizaje por refuerzo verificable de tareas mixtas (Mix-RL). Es relevante porque ofrece capacidades de parsing documental de alto rendimiento en un tamaño muy reducido, lo que permite ejecutarlo en hardware de consumo, y porque la versión GGUF integra cabezas de predicción multi-token (MTP) para decodificación especulativa local sin necesidad de un modelo borrador separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (transformer multimodal) basado en Qwen/Qwen3.5-0.8B-Base, con cabezas de predicción multi-token (MTP) para decodificación especulativa |
| Parametros totales | 0,8B (según model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, F16, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q4_0, Q4_1, Q4_K_M, Q4_K_S, Q4_K_XL, Q5_0 (tamaños entre 416 MB y 1,56 GB) |
| Idiomas soportados | Inglés (en) y chino (zh) según la model card; el campo de idioma de la ficha HF solo indica en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (versión cuantizada); el modelo base está en formato transformers/safetensors |

## Arquitectura y entrenamiento

Xiaomi-OCR-0 es un modelo de visión y lenguaje multimodal construido sobre Qwen/Qwen3.5-0.8B-Base. El entrenamiento se realizó en tres etapas: anclaje espacial de texto mediante Q-Mask, preentrenamiento continuo centrado en OCR (CPT) y aprendizaje por refuerzo de tareas mixtas verificable (Mix-RL). El corpus de entrenamiento, de aproximadamente 170 millones de muestras, fue curado mediante Ensemble Triplet Consensus (ETC) y verificación guiada por renderizado.

La versión GGUF de prithivMLmods incorpora una extensión del formato GGUF denominada MTP (Multi-Token Prediction) que integra la decodificación especulativa directamente en los pesos del modelo. A diferencia de la decodificación especulativa tradicional, que requiere un modelo borrador independiente, los archivos MTP GGUF incluyen cabezas de salida adicionales que predicen varios tokens futuros en un único forward pass, acelerando la inferencia local. Las cuantizaciones se generaron con calibración mediante matriz de importancia (imatrix).

## Capacidades

- Parsing unificado de documentos: convierte documentos estándar, escaneados, deformados (warped) y manuscritos en Markdown respetando el orden de lectura, con tablas en formato OTSL y fórmulas en LaTeX.
- OCR de alta precisión en múltiples dominios, incluyendo caligrafía histórica (benchmark Chronicles-OCR).
- Respuesta visual a preguntas (OCR-VQA) sobre documentos.
- Extracción estructurada de información clave (KIE).
- Generación de texto y conversación multimodal (pipeline image-text-to-text).
- Decodificación especulativa integrada mediante cabezas MTP en los archivos GGUF.
- Capacidades multilingües limitadas a inglés y chino.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión y audio: visión sí (es un VLM); modo thinking y audio no disponibles en la información proporcionada.

## Casos de uso

- Digitalización de archivos históricos: el modelo obtiene 73 puntos en Chronicles-OCR, lo que lo hace adecuado para transcribir caligrafía histórica a texto estructurado en proyectos de patrimonio documental.
- Extracción de datos de facturas y formularios: mediante KIE, puede convertir documentos escaneados o deformados en campos estructurados (importes, fechas, nombres) para pipelines de contabilidad y back office.
- Parsing de artículos científicos: su capacidad para generar LaTeX y tablas OTSL permite convertir PDFs de papers en Markdown con fórmulas y tablas reproducibles, útil en bases de conocimiento técnicas.
- Procesamiento de documentos en el borde (edge): con cuantizaciones de 416-547 MB (IQ3_XXS a Q4_K_M), puede ejecutarse en dispositivos con poca RAM para digitalizar documentos localmente sin enviar datos a la nube, relevante por privacidad.
- VQA documental en atención al cliente: responder preguntas sobre contratos, pólizas o recibos adjuntos en inglés o chino, con un modelo pequeño que cabe en una GPU de consumo.
- Pipeline de OCR en CI/CD o servidores ligeros: la decodificación especulativa MTP acelera la inferencia en llama.cpp/Ollama, permitiendo procesar lotes de documentos en máquinas sin GPU dedicada de gama alta.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Real5-OmniDocBench | 95,24 | Ranking #1 según la model card |
| OmniDocBench v1.6 | 96,83 | Ranking #2 según la model card |
| Wild-OmniDocBench | 87,94 | Ranking #2 según la model card |
| UniMER-Test | 97,84 | — |
| PubTabNet | 92,27 | — |
| Chronicles-OCR | 73 | Caligrafía histórica |
| Media en 5 benchmarks OCR-VQA | 83,2 | Supera a Qwen3.5-2B (80,9) según la model card |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-0,6 GB con cuantizaciones de 4 bits (Q4_K_M: 547 MB; IQ4_NL: 532 MB), y 1,56 GB en BF16/F16, más overhead de contexto y del codificador visual.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para cuantizaciones de 4 bits; A100, H100 o RTX 4090 no son necesarias dado el tamaño del modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, etc.) e incluso en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama (builds experimentales según la model card), Transformers (versión 5.17.0), text-generation-inference (tag incluido).
- Latencia y throughput estimados: no disponible; la model card indica que las cabezas MTP aceleran la inferencia local mediante decodificación especulativa, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xiaomi-OCR-0 | 0,8B | no disponible | Real5-OmniDocBench 95,24; OmniDocBench v1.6 96,83; media OCR-VQA 83,2 | Apache 2.0 | GGUF en HF; Transformers 5.17.0 |
| Qwen3.5-2B | 2B | no disponible | Media OCR-VQA 80,9 (según la model card) | no disponible en la información proporcionada | no disponible en la información proporcionada |
| Alternativas OCR/VLM de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card solo compara explícitamente con Qwen3.5-2B en la media de OCR-VQA (83,2 frente a 80,9). No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: la model card declara inglés y chino; el campo de idioma de la ficha de Hugging Face solo lista inglés, por lo que el soporte de chino debe verificarse en la práctica.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de alucinación; en tareas de OCR y KIE conviene validar la salida estructurada en producción.
- Longitud de contexto: no disponible; documentos muy largos pueden requerir troceado previo.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; el modelo base es de Xiaomi y la cuantización GGUF es de prithivMLmods.
- Caveats para producción: la versión GGUF depende de builds experimentales de Ollama y de llama.cpp con soporte MTP; la librería Transformers requiere la versión 5.17.0. El recuento de parámetros de la ficha HF no está verificado y no debe usarse para inferir tamaño de pesos o VRAM.
- El tamaño del repositorio (17,1 GB) incluye todas las cuantizaciones; cada archivo individual ocupa entre 416 MB y 1,56 GB.

## Enlaces

- Hugging Face (versión GGUF): https://huggingface.co/prithivMLmods/Xiaomi-OCR-0-GGUF
- Modelo base: https://huggingface.co/xiaomi-research/Xiaomi-OCR-0
- Paper: arXiv:2609.36136 (https://arxiv.org/abs/2609.36136)
- Archivos GGUF: https://huggingface.co/prithivMLmods/Xiaomi-OCR-0-GGUF/tree/main
- Dataset de entrenamiento: custom-ocr-centric-corpus (referenciado en la model card; sin enlace directo disponible)
