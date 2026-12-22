# Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit

## Resumen

MedGemma 2 26B (A4B) es la variante Mixture-of-Experts de la colección MedGemma 2 de Google, construida sobre la arquitectura Gemma 4 sin modificaciones estructurales del modelo base. Con 26.000 millones de parámetros totales y aproximadamente 4.000 millones activos por token, está orientada a despliegues en servidores hospitalarios on-premise y nubes privadas, con una ventana de contexto de hasta 256K tokens. El modelo es multimodal: procesa texto e imagen (pipeline `image-text-to-text`) para tareas de comprensión médica.

La ficha que nos ocupa, `Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit`, es una cuantización a 4 bits en formato MLX del checkpoint oficial `google/medgemma-2-26B-A4B-it`, publicada por Xylolabs para su uso con `mlx-lm` y `mlx-vlm` en hardware Apple Silicon. El proceso de cuantización emplea OBS (Optimal Brain Surgeon) en dos pasadas con reajuste de escalas y sesgos, y preserva los codificadores de visión (SigLIP) y audio en BF16 sin cuantizar. El repositorio ocupa 15,4 GB.

Su relevancia radica en que permite ejecutar un modelo médico MoE de 26B en equipos con memoria unificada de Apple, manteniendo una fidelidad declarada frente al BF16 del 80,50 % de acuerdo Top-1 en WikiText-2 y del 83,30 % en datos de chat, según las métricas publicadas por el autor de la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4) con Mixture-of-Experts en la variante 26B (A4B) |
| Parametros totales | 26B (variante 26B MoE A4B del modelo base) |
| Parametros activos | Aproximadamente 4B por token |
| Longitud de contexto | Hasta 256K tokens (modelo base MedGemma 2 26B A4B) |
| Tipos de cuantizacion | 4 bits (MLX); el autor publica tambien builds de 3, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (HAI-DEF Terms of Use) |
| Formato de pesos | safetensors (MLX), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Gemma 4 decoder-only, con diseño Mixture-of-Experts para la variante 26B (A4B): 26B parámetros totales con aproximadamente 4B activos por token. Incluye codificadores multimodales de visión (SigLIP) y audio, que en esta cuantización permanecen en BF16 sin cuantizar. El componente LLM de MedGemma 2 parte de Gemma 4 y se somete a post-entrenamiento con datos médicos desidentificados; la model card upstream no detalla el número de tokens de entrenamiento ni la composición completa del dataset en la información disponible.

La cuantización de Xylolabs aplica OBS (Optimal Brain Surgeon) en dos pasadas con reajuste posterior de escalas y sesgos, técnica que minimiza la divergencia KL respecto al modelo BF16 en lugar de usar cuantización uniforme naive. Los pesos cuantizados se distribuyen en formato MLX para su carga con `mlx-lm` y `mlx-vlm`.

## Capacidades

- Generación de texto y razonamiento clínico en dominios médicos.
- Comprensión de imagen médica (image-text-to-text) mediante el codificador SigLIP.
- Procesamiento de audio (codificador de audio preservado en BF16 en esta cuantización).
- Razonamiento multi-paso orientado a flujos de trabajo clínicos, según la model card upstream.
- Conversación multi-turno con ventana de contexto de hasta 256K tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Etiquetas think para modo de razonamiento: no disponible en la información proporcionada.

## Casos de uso

- Resumen de hallazgos de imagen médica: el modelo puede recibir una radiografía o imagen y generar un resumen estructurado de hallazgos (por ejemplo, signos de neumonía), tal como ilustra el ejemplo de uso de la model card con el prompt "Summarize key imaging findings for pneumonia".
- Asistente clínico on-premise en entorno hospitalario: con 26B totales y 4B activos, el modelo cabe en servidores privados y permite desplegar un asistente de consulta sobre historiales y guías clínicas sin salida de datos a la nube, gracias a la ventana de 256K tokens para documentos extensos.
- Triage y clasificación de informes: uso del modelo para extraer entidades y clasificar informes radiológicos o de laboratorio en pipelines de procesamiento documental médico.
- Apoyo a la decisión con razonamiento multi-paso: la orientación de MedGemma 2 hacia modelos con capacidad de razonamiento permite encadenar preguntas clínicas complejas con contexto de paciente.
- Prototipado en Apple Silicon: la versión MLX 4-bit (15,4 GB) permite a desarrolladores e investigadores ejecutar el modelo en Mac con memoria unificada para evaluar casos de uso antes de escalar a infraestructura GPU.
- Investigación en IA médica multimodal: evaluación de modelos MoE médicos en tareas de visión-lenguaje y comparación de fidelidad de cuantizaciones (3, 4, 6 y 8 bits) publicadas por el mismo autor.
- Educación médica y generación de material: elaboración de explicaciones y resúmenes de casos a partir de texto e imágenes en entornos de formación.

## Benchmarks y rendimiento

El autor de la cuantización publica métricas de fidelidad (divergencia KL y acuerdo Top-1 frente al modelo BF16), medidas en NVIDIA H200 con PyTorch, no benchmarks de tareas médicas:

| Build | Tamano | WikiText-2 KL (Top-1) | Chat KL (Top-1) | Held-out KL (Top-1) |
|---|---:|---:|---:|---:|
| Xylolabs 4bit | 15.346 GB | 0.239316 (80.50%) | 0.286998 (83.30%) | 0.212312 (83.40%) |
| Xylolabs MLX 3-bit | 12.953 GB | 0.262191 (79.31%) | 0.318644 (82.16%) | 0.223417 (82.44%) |
| Xylolabs MLX 6-bit | 21.651 GB | 0.133846 (86.24%) | 0.101730 (90.50%) | 0.110569 (88.30%) |
| Xylolabs MLX 8-bit | 27.957 GB | 0.113084 (87.44%) | 0.071283 (92.26%) | 0.097301 (89.24%) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros médicos) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repositorio pesa 15,4 GB en pesos de 4 bits; se necesita memoria adicional para el contexto KV y los codificadores en BF16, por lo que un equipo con 24 GB de memoria unificada o más es el mínimo práctico.
- Hardware objetivo: Apple Silicon (MLX). El autor midió la fidelidad de la cuantización en NVIDIA H200 con PyTorch, pero los pesos distribuidos son MLX.
- GPU recomendadas: no disponible para esta build MLX; para el modelo base en PyTorch, el autor de la cuantización usó H200 como referencia de evaluación.
- Cabe en GPU de consumo: en Mac con memoria unificada de 24-32 GB sí; en GPU NVIDIA de consumo no está soportado directamente por MLX.
- Opciones de despliegue: `mlx-lm` y `mlx-vlm` (comando `python -m mlx_vlm.generate --model Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit`). vLLM, llama.cpp, Ollama o TGI no están indicados para esta build MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs medgemma-2-26B-A4B-it MLX 4-bit | 26B totales / ~4B activos | 256K | MLX 4-bit, safetensors | HAI-DEF | Hugging Face, 712 descargas |
| Xylolabs medgemma-2-26B-A4B-it MLX 3-bit | 26B totales / ~4B activos | 256K | MLX 3-bit | HAI-DEF | Hugging Face |
| Xylolabs medgemma-2-26B-A4B-it MLX 6-bit | 26B totales / ~4B activos | 256K | MLX 6-bit | HAI-DEF | Hugging Face |
| Xylolabs medgemma-2-26B-A4B-it MLX 8-bit | 26B totales / ~4B activos | 256K | MLX 8-bit | HAI-DEF | Hugging Face |
| google/medgemma-2-26B-A4B-it (base) | 26B totales / ~4B activos | 256K | BF16 | HAI-DEF | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Licencia HAI-DEF (Health AI Developer Foundations Terms of Use): restringe el uso; es necesario revisar los términos antes de cualquier despliegue comercial o clínico.
- Modelo médico: no está destinado a diagnóstico autónomo sin supervisión de profesionales sanitarios; los resultados deben validarse clínicamente.
- Riesgo de alucinación inherente a modelos generativos, especialmente crítico en contexto médico.
- La cuantización a 4 bits introduce degradación medible: 80,50 % de acuerdo Top-1 en WikiText-2 y 83,30 % en chat frente al BF16; para aplicaciones sensibles puede ser preferible la build de 6 u 8 bits.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingüe más allá de lo que indique la documentación del modelo base.
- La build es específica de MLX: no es directamente portable a ecosistemas CUDA sin reconvertir pesos.
- El recuento de parámetros del repositorio no está verificado por Hugging Face; no se debe inferir el tamaño real de los pesos a partir de él.
- La model card upstream no detalla la composición completa del dataset de post-entrenamiento ni el número de tokens.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/medgemma-2-26b-a4b-it-mlx-4bit/
- Repositorio mlx-vlm de Neywa-Labs: https://github.com/Neywa-Labs/mlx-vlm
- Model Garden de Google: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Colección MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- GitHub de Google Health: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentación HAI-DEF: https://developers.google.com/health-ai-developer-foundations/medgemma
- Términos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Model card de Gemma 4: https://gemma.ai/models/gemma-4/model-card/
- Builds alternativas de Xylolabs: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit, https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-6bit, https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit
- Repositorio de cuantización Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
