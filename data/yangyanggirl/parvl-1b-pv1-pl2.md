# YangYangGirl/ParVL-1B-Pv1-Pl2

## Resumen

ParVL-1B-Pv1-Pl2 es un checkpoint multimodal de visión-lenguaje desarrollado por YangYangGirl, derivado por fine-tuning de OpenGVLab/InternVL3_5-1B-Pretrained. Forma parte de la suite de asignación de cómputo ParVL descrita en el paper "ParVL: Parallel Scaling and Expandable Compute Allocation for Multimodal LLMs". El modelo implementa una arquitectura de escalado paralelo con una rama visual y dos ramas de lenguaje sobre un backbone compartido, con prefijos KV específicos por rama y agregación token-wise aprendida.

El modelo resuelve el problema de asignar cómputo de forma flexible entre percepción visual y razonamiento lingüístico en modelos multimodales pequeños. En lugar de escalar un único transformer de forma uniforme, ParVL replica ramas de lenguaje que comparten parámetros del backbone pero mantienen estados KV independientes, permitiendo que el modelo procese la información visual a través de múltiples "flujos" de razonamiento que luego se agregan mediante un MLP por token.

Con 1.068.503.042 parámetros totales (BF16, 717 tensores), un tamaño de repositorio de 2,1 GB y licencia Apache-2.0, es un modelo compacto orientado a investigación en eficiencia computacional multimodal. Soporta inglés y chino, y se distribuye como checkpoint completo (no adaptador) con código personalizado (`internvl_parscale_chat`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal InternVL (vision encoder + LLM), con escalado paralelo ParVL: 1 rama visual y 2 ramas de lenguaje sobre backbone compartido |
| Parametros totales | 1.068.503.042 |
| Parametros activos | no disponible (no es MoE; las ramas comparten backbone) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16; no se documentan GGUF/AWQ/GPTQ) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (un único archivo, 2.137.094.420 bytes, BF16, 717 tensores) |

## Arquitectura y entrenamiento

El modelo se basa en InternVL3.5-1B-Pretrained, que combina un encoder visual con un LLM (con componentes Qwen3 según la model card). Sobre esta base, ParVL introduce escalado paralelo: la configuración `P_v=1, P_l=2` significa una rama visual y dos ramas de lenguaje que comparten los parámetros del backbone pero mantienen prefijos KV independientes (longitud de prefijo KV del lado del lenguaje: 48 tokens; del lado visual: no aplicable). La agregación entre ramas se realiza mediante un MLP token-wise en el lado del lenguaje. La implementación codifica la rama única original como `0`, lo que corresponde a `P=1` en el paper.

El entrenamiento consistió en un SFT de parámetros completos durante una época, usando una submuestra de 1/20 de la colección SFT de InternVL3.5 (aproximadamente 13B tokens y 4,6M instancias). El checkpoint publicado corresponde al paso 7000 (época 0,7801). No se documenta RLHF ni DPO. La innovación principal es la asignación expandible de cómputo: al compartir el backbone pero replicar ramas con KV propios, se incrementa la capacidad de razonamiento sin multiplicar los parámetros del modelo base, a costa de mayor memoria de activaciones y KV-cache en inferencia.

## Capacidades

- Generación de texto e image-text-to-text conversacional (pipeline `image-text-to-text`).
- Razonamiento multimodal sobre imágenes: descripción, respuesta a preguntas visuales y razonamiento matemático visual.
- Comprensión de documentos y OCR (evaluado en DocVQA, TextVQA, ChartQA y OCRBench).
- Razonamiento matemático y lógico sobre contenido visual (MathVista, MathVision, LogicVista, WeMath).
- Extracción de características (`feature-extraction` como tag de pipeline).
- Capacidades multilingües limitadas a inglés y chino.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión adicional o audio: no disponible (solo se documenta visión).

## Casos de uso

- Investigación en eficiencia multimodal: el modelo sirve como banco de pruebas para estudiar el escalado paralelo de cómputo (P_v/P_l) en modelos visión-lenguaje pequeños; se puede comparar el checkpoint P_v=1, P_l=2 con otras configuraciones de la suite ParVL para medir el impacto de la asignación de cómputo en precisión.
- Descripción y etiquetado automático de imágenes: con 1B parámetros y soporte image-text-to-text, puede generar descripciones y metadatos para catalogación de imágenes en pipelines de bajo coste, ejecutándose en una sola GPU de consumo.
- Extracción de información de documentos: sus resultados en DocVQA (82,4) y OCRBench (75,2) lo hacen adecuado para tareas de lectura de facturas, formularios o recibos en inglés y chino, integrado en un pipeline de digitalización.
- Respuesta a preguntas sobre gráficos y tablas: ChartQA de 73,2 sugiere utilidad para interpretar gráficos en informes y responder preguntas sobre ellos en herramientas de análisis de datos.
- Prototipado de asistentes visuales conversacionales: al ser un checkpoint completo Apache-2.0 de 2,1 GB, permite iterar rápidamente en demos de chat multimodal multi-turno con imágenes.
- Evaluación comparativa de benchmarks multimodales: útil como baseline en VLMEvalKit para experimentos académicos que requieran un modelo pequeño con licencia permisiva.
- Educación y tutoría visual básica: resolución de problemas matemáticos elementales sobre imágenes (MathVista 44,4), con la advertencia de que el rendimiento en matemáticas visuales complejas es limitado (MathVision 22,0).

## Benchmarks y rendimiento

Resultados obtenidos con VLMEvalKit bajo el protocolo de nueve benchmarks del paper:

| Benchmark | ParVL-1B-Pv1-Pl2 |
|---|---:|
| MMMU | 40,8 |
| MathVista | 44,4 |
| MathVision | 22,0 |
| LogicVista | 28,2 |
| WeMath | 11,7 |
| ChartQA | 73,2 |
| TextVQA | 71,3 |
| DocVQA | 82,4 |
| OCRBench | 75,2 |

| Agregado | Valor |
|---|---:|
| General | 40,8 |
| Math (media de 4 benchmarks) | 26,6 |
| OCR (media de 4 benchmarks) | 75,5 |
| All (media equiponderada de los 9) | 49,9 |

No se han publicado en la información disponible resultados comparativos con otros modelos de la misma categoría.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,2 GB solo para pesos, más memoria de activaciones y KV-cache. La inferencia multi-rama (2 ramas de lenguaje) incrementa la memoria de activaciones y KV-cache aunque el backbone esté compartido, por lo que el consumo real supera al de un modelo denso de 1B parámetros.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM en BF16 debería ser suficiente para inferencia de una sola imagen; para lotes mayores o contexto largo se recomienda 16-24 GB (RTX 4090, A10, L4).
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares, dado el tamaño de pesos de 2,1 GB.
- Opciones de despliegue: Transformers (entorno de referencia PyTorch 2.6 y Transformers 4.55.0) con el código personalizado `internvl_parscale_chat`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| ParVL-1B-Pv1-Pl2 | 1,07B | no disponible | Apache-2.0 | en, zh | 2 ramas de lenguaje, benchmarks propios |
| InternVL3.5-1B-Pretrained (base) | ~1B | no disponible | no disponible en la información | no disponible | Modelo base del que deriva; sin benchmarks de ParVL publicados aquí |
| Otros modelos de ~1B multimodal | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de resultados de benchmarks de los modelos alternativos en la información proporcionada, por lo que no es posible una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- El modelo puede alucinar y heredar sesgos de su modelo base (InternVL3.5) y de los datos de SFT.
- Puede producir respuestas inseguras o incorrectas; no ha sido validado para toma de decisiones de alto riesgo.
- La inferencia multi-rama aumenta el cómputo y la memoria de activaciones y KV-cache, aunque los parámetros del backbone estén compartidos.
- Solo soporta inglés y chino; no se documenta cobertura de otros idiomas.
- Rendimiento débil en matemáticas visuales complejas (MathVision 22,0, WeMath 11,7) y razonamiento lógico (LogicVista 28,2), lo que limita su uso en tareas STEM exigentes.
- Requiere código personalizado (`internvl_parscale_chat`) y versiones específicas de PyTorch/Transformers; no se documenta compatibilidad con runtimes de inferencia estándar como vLLM o llama.cpp.
- Licencia Apache-2.0 permite uso comercial, pero el modelo incluye componentes Qwen3 e InternVL3.5; deben revisarse las condiciones de `LICENSE` y citarse el paper de ParVL e InternVL3.5.
- Los datos de entrenamiento no se incluyen en el paquete, lo que dificulta auditar la composición del dataset.
- Longitud de contexto no documentada, lo que impide garantizar ventanas largas en producción.

## Enlaces

- Hugging Face: https://huggingface.co/YangYangGirl/ParVL-1B-Pv1-Pl2
- Repositorio ParVL (código y logs de entrenamiento): https://github.com/YangYangGirl/ParVL
- Logs de entrenamiento del checkpoint: https://github.com/YangYangGirl/ParVL/tree/main/training_logs/ParVL-1B-Pv1-Pl2/
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-1B-Pretrained
- VLMEvalKit: https://github.com/open-compass/VLMEvalKit
