# Wuli-art/Gemma4-for-MiniMax-H3-Prompt-Extend

## Resumen

Gemma4-for-MiniMax-H3-Prompt-Extend (también referido como MiniMax-H3 PE) es un modelo de mejora de prompts (prompt enhancement) especializado en la generación de audio y vídeo con MiniMax-H3. Lo desarrolla el usuario Wuli-art mediante ajuste fino (fine-tuning) de google/gemma-4-12B-it, un modelo de lenguaje de 12.000 millones de parámetros de Google. Su función es transformar instrucciones de usuario y contexto de tarea en descripciones audiovisuales estructuradas que MiniMax-H3 consume para generar vídeo y audio.

El modelo está entrenado conjuntamente para dos formatos de entrada de MiniMax-H3: FL2VA (texto a vídeo/audio, primer fotograma, último fotograma y ambos) y Ref2VA (generación condicionada por referencias). Un único conjunto de pesos de PE sirve para ambos flujos, que se distribuyen como dos workflows independientes de ComfyUI. El repositorio incluye versiones estándar en BF16 y cuantizadas en FP8/Int8, y ocupa 179,9 GB.

Es relevante porque la calidad de la generación de vídeo y audio con modelos como MiniMax-H3 depende críticamente de la calidad del prompt; un reescritor especializado permite obtener descripciones más coherentes en escenas, acciones, movimiento de cámara, evolución temporal y sonido sin que el usuario tenga que redactarlas manualmente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning de google/gemma-4-12B-it) |
| Parámetros totales | 12.000 millones (modelo base Gemma-4-12B-it) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (estándar), FP8, Int8 |
| Idiomas soportados | Chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repositorio de 179,9 GB); integración vía diffusers y ComfyUI |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it, un transformer decoder-only de 12.000 millones de parámetros, y se ajusta mediante fine-tuning supervisado sobre un dataset propio de prompts de mejora para MiniMax-H3. La model card indica que también se ajustó la variante Gemma-4-12B-it-Abliterated y, en una sección posterior, Gemma-4-E4B-IT, sobre el mismo dataset de entrenamiento, aunque el repositorio principal corresponde al ajuste de Gemma-4-12B-it.

El entrenamiento es conjunto para los dos formatos de entrada de MiniMax-H3 (FL2VA y Ref2VA) con un único conjunto de pesos de PE. El modelo recibe instrucciones de usuario y contexto de tarea y produce un prompt enriquecido que organiza escenas, acciones, movimiento de cámara, cambios temporales y descripciones de sonido, incorporando restricciones de fotogramas cuando se proporcionan. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación y reescritura de prompts audiovisuales estructurados para MiniMax-H3.
- Soporte de dos formatos de entrada: FL2VA (T2VA, I2VA, L2VA y FL2VA) y Ref2VA (generación condicionada por referencias).
- Organización de descripciones de escena, acción, movimiento de cámara, evolución temporal y sonido.
- Incorporación de restricciones de primer y último fotograma en el prompt generado.
- Definición de sujetos y relaciones de referencia en modo Ref2VA.
- Capacidades multilingües limitadas a chino e inglés.
- Integración con ComfyUI mediante dos workflows independientes y nodos cargadores de modelo.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento explícito.

## Casos de uso

- Generación de vídeo texto-a-vídeo (T2VA): el modelo reescribe una instrucción breve en una descripción detallada de escena, acción, cámara y sonido que MiniMax-H3 usa para generar el vídeo y el audio correspondientes.
- Generación condicionada por primer y último fotograma (FL2VA): el modelo incorpora las restricciones de los fotogramas proporcionados y organiza la evolución temporal entre ambos para que la generación respete los extremos.
- Generación condicionada por referencias (Ref2VA): el modelo estructura definiciones de sujetos, relaciones entre referencias y contenido a conservar, facilitando la coherencia de los elementos referenciados en el vídeo generado.
- Producción de vídeo publicitario o de contenido corto: el reescritor permite estandarizar prompts de campaña con descripciones de cámara y sonido consistentes antes de pasar por MiniMax-H3.
- Pipelines de generación por lotes en ComfyUI: los workflows FL2VA y Ref2VA permiten automatizar la mejora de prompts y la generación posterior dentro de un grafo de ComfyUI con versiones cuantizadas FP8/Int8 para reducir requisitos de memoria.
- Evaluación comparativa de reescritores de prompts: el modelo se emplea como componente en comparativas frente a MiniMax-H3 Official PE, lightx2v Rewriter y Gemma4 base, según la demo publicada por el autor.
- Prototipado de herramientas de autoría de prompts: integración en interfaces donde el usuario escribe una idea y el modelo devuelve un prompt enriquecido listo para el pipeline de H3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente referencia una demo comparativa interactiva con 9 casos seleccionados y 45 vídeos que compara Raw (sin PE), Gemma4 base, MiniMax-H3 Official PE, lightx2v Rewriter y el modelo propuesto, sin cifras numéricas de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 12.000 millones de parámetros en BF16 se requiere aproximadamente 24 GB de VRAM solo para pesos, y alrededor de 12-13 GB en FP8/Int8, sin contar activaciones ni caché KV.
- GPU recomendadas: no disponibles en la documentación; por tamaño, GPU de 24 GB o más (RTX 4090, A100, H100) para BF16 y GPU de 16 GB o más para cuantizaciones FP8/Int8.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 (24 GB) en BF16 y en GPU de 16 GB en cuantización, aunque el autor no lo confirma.
- Opciones de despliegue: ComfyUI con los workflows FL2VA y Ref2VA proporcionados; integración vía librería diffusers. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma4-for-MiniMax-H3-Prompt-Extend | 12.000 M (base Gemma-4-12B-it) | no disponible | Reescritura de prompts para MiniMax-H3 (FL2VA/Ref2VA) | Apache 2.0 | Hugging Face, ModelScope |
| Gemma-4-12B-it (base) | 12.000 M | no disponible | Modelo de lenguaje general | no disponible | Hugging Face |
| MiniMax-H3 Official PE | no disponible | no disponible | Reescritura de prompts para MiniMax-H3 | no disponible | Hugging Face (MiniMaxAI/MiniMax-H3) |
| lightx2v Rewriter | no disponible | no disponible | Reescritura de prompts | no disponible | no disponible |

La comparativa se limita a los modelos mencionados en la model card; no se dispone de datos de parámetros, contexto ni licencia de los reescritores alternativos.

## Limitaciones y advertencias

- El modelo está especializado en la reescritura de prompts para MiniMax-H3; no es un modelo de propósito general y su uso fuera de ese pipeline no está documentado.
- Idiomas soportados limitados a chino e inglés; no se garantiza calidad en castellano ni en otros idiomas.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo de lenguaje, existe riesgo de generar descripciones que no correspondan a la instrucción original.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma-4-12B-it tiene sus propias condiciones que deben verificarse.
- El repositorio ocupa 179,9 GB, lo que implica requisitos de almacenamiento considerables; las versiones cuantizadas FP8/Int8 reducen el peso pero no se detallan sus métricas de calidad.
- El modelo requiere los workflows de ComfyUI y nodos personalizados proporcionados; no se documenta un uso alternativo fuera de ese entorno.
- La model card menciona variantes ajustadas (Gemma-4-12B-it-Abliterated y Gemma-4-E4B-IT) sin detallar qué archivos concretos corresponden a cada una en el repositorio.
- No se dispone de información sobre longitud de contexto, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su rendimiento frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Wuli-art/Gemma4-for-MiniMax-H3-Prompt-Extend
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Variante base mencionada: https://huggingface.co/google/gemma-4-12B-it-Abliterated
- Variante base mencionada: https://huggingface.co/google/gemma-4-E4B-IT
- MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- ModelScope: https://modelscope.cn/models/Wuli-Art/Gemma4-for-Minimax-h3-Prompt-Extend
- Workflow FL2VA: https://huggingface.co/Wuli-art/Gemma4-for-MiniMax-H3-Prompt-Extend/blob/main/minimax_h3_gemma4_pe_fl2va.json
- Workflow Ref2VA: https://huggingface.co/Wuli-art/Gemma4-for-MiniMax-H3-Prompt-Extend/blob/main/minimax_h3_gemma4_pe_ref2va.json
- Demo comparativa: https://shark-console.oss-cn-shanghai.aliyuncs.com/wuli%2Fpublic%2Fopen_bench_20261109_fiveway_pick8_showcase.html
