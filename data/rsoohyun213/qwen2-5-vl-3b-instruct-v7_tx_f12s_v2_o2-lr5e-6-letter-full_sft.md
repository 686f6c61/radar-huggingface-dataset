# rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F12s_v2_o2-lr5e-6-letter-full_SFT

## Resumen

Este repositorio contiene un ajuste fino (SFT) del modelo multimodal Qwen2.5-VL-3B-Instruct, desarrollado por Qwen (Alibaba) y entrenado por el usuario rsoohyun213 mediante la librería TRL de Hugging Face. El modelo base es un transformer multimodal de 3.000 millones de parámetros que acepta imagen y texto como entrada y genera texto, con capacidades de razonamiento visual, comprensión de documentos y generación de código.

El ajuste se ha realizado sobre un conjunto de datos aparentemente orientado a razonamiento espacial ("spatial_reasoning" en el enlace de Weights & Biases) y a tareas de tipo "letter" (posiblemente reconocimiento de caracteres o letras), con una tasa de aprendizaje de 5e-6 y el nombre del experimento sugiere ablaciones sobre bloques concretos del modelo (s2_exp, s4_exp2, s5_exp1_only_blocks). El repositorio tiene 75,1 GB, lo que indica que probablemente incluye múltiples checkpoints o pesos en varios formatos, no solo el modelo final.

Es relevante como ejemplo de fine-tuning comunitario de un VLM pequeño (3B) para tareas específicas de percepción visual y razonamiento espacial, un nicho donde los modelos de menos de 4.000 millones de parámetros permiten despliegue en GPU de consumo. No obstante, la información pública del repositorio es muy escasa: no hay licencia declarada, ni idiomas, ni métricas de evaluación, ni descripción del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL), vision encoder + LLM decoder |
| Parametros totales | 3B (heredados del modelo base Qwen2.5-VL-3B-Instruct; el recuento del repo no está verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Qwen2.5-VL-3B-Instruct soporta hasta 128K tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica "licence: license" sin especificar; el modelo base Qwen2.5-VL usa Apache 2.0 para la mayoría de tamaños, pero no se confirma aquí) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2.5-VL-3B-Instruct: un transformer multimodal compuesto por un codificador de visión y un decodificador de lenguaje, con mecanismos de atención estándar y soporte para entrada image-text-to-text. El ajuste fino se realizó con TRL 1.3.0, Transformers 4.57.6, PyTorch 2.8.0+cu128, Datasets 4.8.5 y Tokenizers 0.22.2, según la model card.

El entrenamiento fue supervisado (SFT), sin indicios de RLHF ni DPO en la información disponible. El nombre del experimento ("v7_tx_F12s_v2_o2-lr5e-6-letter-full_SFT") y el enlace a un run de Weights & Biases llamado "spatial_reasoning@SFT-full" sugieren que el dataset combina tareas de razonamiento espacial con tareas tipo "letter". No se especifica el número de tokens de entrenamiento, la composición del dataset ni si se congelaron bloques del modelo (el sufijo "only_blocks_ver7" apunta a que se entrenaron solo algunos bloques, pero es una inferencia no confirmada). No se documentan innovaciones técnicas adicionales más allá del propio ajuste.

## Capacidades

- Generación de texto condicionada a imagen (image-text-to-text): descripción de imágenes, respuesta a preguntas visuales y razonamiento sobre contenido visual.
- Razonamiento espacial, aparentemente reforzado por el ajuste (según el nombre del run de entrenamiento).
- Procesamiento de documentos y texto en imágenes (OCR y tareas tipo "letter", inferido del nombre del experimento).
- Conversación multi-turno en formato chat (el pipeline de ejemplo usa roles user/assistant).
- Generación de código y matemáticas: capacidades heredadas del modelo base Qwen2.5-VL-3B-Instruct, no verificadas tras el ajuste.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Reconocimiento de caracteres y letras en imágenes: el ajuste parece orientado a tareas "letter", por lo que sería adecuado para pipelines de OCR especializado o verificación de matrículas, etiquetas y códigos impresos, donde un VLM de 3B permite inferencia en GPU de consumo.
- Razonamiento espacial sobre escenas: útil en robótica de bajo coste o análisis de planos y mapas, donde el modelo debe responder preguntas sobre posiciones relativas y relaciones entre objetos.
- Atención al cliente con entrada visual: el modelo puede gestionar conversaciones multi-turno donde el usuario adjunta capturas o fotos, aunque la ventana de contexto efectiva tras el ajuste no está documentada.
- Extracción de información de documentos escaneados: al heredar las capacidades de Qwen2.5-VL, puede procesar facturas, formularios y recibos, integrándose en pipelines de automatización documental.
- Prototipado de asistentes visuales en local: con 3B parámetros y pesos safetensors, es viable desplegarlo en una RTX 4090 o incluso en GPUs de 24 GB con cuantización, para demos y pruebas de concepto.
- Evaluación comparativa de fine-tuning: el repositorio sirve como referencia para investigadores que quieran reproducir o comparar estrategias de SFT sobre Qwen2.5-VL-3B con TRL.
- Clasificación y moderación de imágenes con explicación textual: el modelo puede generar justificaciones en lenguaje natural sobre el contenido visual, útil en revisión de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa del modelo base de 3B parámetros, en fp16 requeriría aproximadamente 6-7 GB de VRAM (sin contar overhead del codificador de visión ni del runtime), pero este dato no está confirmado en la ficha.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño del modelo base, cabría en RTX 3090/4090 (24 GB) y en GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: previsiblemente sí (RTX 3090, 4090, 4080 con cuantización), aunque no hay confirmación en la información disponible.
- Opciones de despliegue: transformers (confirmado por la librería declarada), text-generation-inference (tag endpoints_compatible), y previsiblemente vLLM y llama.cpp si existen conversiones GGUF, aunque no se confirma.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F12s_v2_o2-lr5e-6-letter-full_SFT | 3B | no disponible | no disponible | Hugging Face (0 descargas) | Ajuste SFT comunitario, sin benchmarks |
| Qwen/Qwen2.5-VL-3B-Instruct | 3B | 128K (según documentación del modelo base) | Apache 2.0 (según documentación del modelo base) | Hugging Face, ampliamente usado | Modelo base oficial, con benchmarks publicados |
| Qwen/Qwen2.5-VL-7B-Instruct | 7B | 128K (según documentación del modelo base) | Apache 2.0 (según documentación del modelo base) | Hugging Face | Versión mayor del mismo family, mayor calidad a mayor coste |
| InternVL2-2B / InternVL2.5-2B | 2B | no disponible | MIT (según documentación del modelo) | Hugging Face | Alternativa VLM pequeña de OpenGVLab |

## Limitaciones y advertencias

- La licencia no está declarada de forma explícita en la información disponible ("licence: license" en la model card), lo que impide confirmar si el uso comercial está permitido. Hay que verificar la licencia del modelo base (Qwen2.5-VL-3B-Instruct) antes de usarlo en producción.
- No hay benchmarks ni métricas de evaluación publicadas; el rendimiento real del ajuste frente al modelo base es desconocido.
- El tamaño del repositorio (75,1 GB) es muy superior al de un modelo de 3B en fp16, lo que sugiere checkpoints intermedios o duplicados; hay que inspeccionar qué archivos componen el modelo final antes de descargarlo.
- El ajuste SFT puede degradar capacidades generales del modelo base (olvido catastrófico), especialmente si el dataset es pequeño o muy específico ("letter", "spatial_reasoning").
- Riesgo de alucinación en tareas visuales y de OCR, no cuantificado.
- No se especifican idiomas soportados; el ajuste podría haber sesgado el modelo hacia el idioma del dataset de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes, sin señales de validación por parte de la comunidad.
- El pipeline de ejemplo de la model card usa `model="None"`, lo que indica que la model card no está completamente configurada para uso directo.

## Enlaces

- Hugging Face: https://huggingface.co/rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F12s_v2_o2-lr5e-6-letter-full_SFT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- TRL (framework de entrenamiento): https://github.com/huggingface/trl
- Run de Weights & Biases del entrenamiento: https://forge.coreweave.com/wandb/joyhyun/spatial_reasoning%40SFT-full/runs/zzccttm1
