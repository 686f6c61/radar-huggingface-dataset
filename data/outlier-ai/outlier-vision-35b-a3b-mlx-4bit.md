# Outlier-Ai/Outlier-Vision-35B-A3B-MLX-4bit

## Resumen

Outlier Vision 35B-A3B (MLX 4-bit) es una conversión cuantizada del modelo multimodal Qwen/Qwen3.6-35B-A3B, distribuida por Outlier-Ai para su ejecución local en Apple Silicon mediante la librería MLX. Se trata de un modelo de mezcla de expertos (MoE) con 35.107.181.936 parámetros totales y aproximadamente 3.600 millones de parámetros activos por token, que acepta entradas de imagen y texto y genera texto. Su propósito es ofrecer análisis visual y conversación multimodal sin conexión a la nube en equipos Mac con chip M1, M2, M3 o M4.

El modelo hereda la arquitectura y los pesos del Qwen3.6-35B-A3B y añade una cuantización de 4 bits pensada para reducir el espacio en disco (el repositorio ocupa 20,4 GB) y el uso de memoria unificada, de modo que pueda ejecutarse en un MacBook o Mac mini. La model card lo describe explícitamente como un checkpoint de investigación, no incluido en la aplicación comercial Outlier, y recomienda otros niveles (Core o Code) para tareas de generación de código.

Su relevancia actual radica en la combinación de tres factores: capacidades multimodales (image-text-to-text y respuesta a preguntas visuales), un tamaño MoE que mantiene un coste de inferencia relativamente bajo por token, y un formato MLX listo para usar en hardware de consumo de Apple. La licencia Apache 2.0 facilita su reutilización, aunque los pesos subyacentes siguen rigiéndose por la licencia del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal (visión + texto); etiqueta de arquitectura qwen3_5_moe |
| Parámetros totales | 35.107.181.936 |
| Parámetros activos | Aproximadamente 3.600 millones por token (según la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits (MLX); el repositorio contiene únicamente la variante 4-bit |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors, formato MLX (librería mlx) |

## Arquitectura y entrenamiento

El modelo es una conversión del Qwen3.6-35B-A3B, un transformer con mezcla de expertos en el que solo se activan alrededor de 3.600 millones de parámetros por token, lo que reduce el coste computacional de la inferencia frente a un modelo denso del mismo tamaño total. La variante multimodal acepta imágenes y texto como entrada (pipeline image-text-to-text) y está orientada al análisis visual, la respuesta a preguntas sobre imágenes y la conversación. La cuantización a 4 bits se ha realizado con las herramientas de MLX para Apple Silicon, lo que permite cargar los pesos en memoria unificada de los chips de Apple.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base, ya que la model card no detalla el proceso de entrenamiento del Qwen3.6-35B-A3B. Tampoco se documentan innovaciones técnicas específicas de esta conversión más allá de la propia cuantización 4-bit y el uso de MLX como runtime. La model card califica el checkpoint como de investigación y advierte de que las cifras publicadas proceden de experimentos internos, no de las pruebas de lanzamiento del producto.

## Capacidades

- Generación de texto conversacional multi-turno en modo chat e instruct.
- Análisis de imágenes y respuesta a preguntas visuales (VQA): descripción de imágenes, extracción de información y razonamiento sobre contenido visual.
- Entrada multimodal image-text-to-text e image-to-text.
- Razonamiento con modo thinking (etiquetas think) según las etiquetas de la model card.
- Soporte de tool calling y function calling.
- Uso en agentes y razonamiento multi-paso (etiqueta tool-use).
- Capacidades multilingües en 13 idiomas: inglés, chino, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, árabe, vietnamita y tailandés.
- Ejecución local sin conexión (offline, no-cloud) orientada a privacidad.
- Optimizado para Apple Silicon mediante Metal y MLX.

## Casos de uso

- Análisis de capturas de pantalla y documentos escaneados: el modelo puede recibir una imagen y responder preguntas sobre su contenido, útil para extraer datos de facturas, formularios o interfaces sin enviar información a la nube.
- Asistente de accesibilidad en local: descripción de imágenes y lectura de contenido visual para usuarios con discapacidad visual, ejecutándose íntegramente en el Mac.
- Respuesta a preguntas visuales en investigación: análisis de figuras, gráficos y diagramas en artículos científicos, aprovechando la ventana de contexto del modelo base y su capacidad de razonamiento.
- Chat multilingüe privado: conversación en español, francés, alemán u otros idiomas soportados sin salida de datos, adecuado para entornos con requisitos de confidencialidad.
- Automatización con tool calling: integración en flujos de trabajo locales donde el modelo invoca funciones o APIs internas a partir de instrucciones en lenguaje natural e imágenes.
- Prototipado de agentes multimodales: desarrollo y prueba de pipelines de agentes que combinan percepción visual y razonamiento multi-paso en un equipo de desarrollo con Mac.
- Moderación y clasificación de contenido visual: etiquetado y análisis de imágenes en lotes locales, con la ventaja de no depender de servicios externos.

## Benchmarks y rendimiento

Los resultados declarados por el autor en el model-index de la model card son los siguientes (no verificados):

| Benchmark | Métrica | Valor |
|---|---|---|
| MMLU (5-shot, n=14042) | accuracy | 0,8352 |
| HumanEval (test) | pass@1 | 0,6098 |

La model card indica que las cifras proceden de experimentos internos y no de las pruebas de lanzamiento, y remite a outlier.host/benchmarks para resultados con procedencia completa (fichero fuente, comando, n, error estándar y fecha). No se han publicado en la información disponible resultados de benchmarks adicionales ni comparativas directas con otros modelos.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 20,4 GB en cuantización 4-bit, por lo que se necesita al menos esa cantidad de memoria unificada disponible para cargar los pesos, más margen para el contexto y las activaciones.
- Hardware objetivo: Apple Silicon exclusivamente (M1, M2, M3, M4), incluyendo MacBook Air, MacBook Pro, Mac mini y Mac Studio; la model card menciona explícitamente estos equipos.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este artefacto, que está empaquetado para MLX y Metal; para CUDA sería necesario usar el modelo base en otro formato.
- Cabe en GPU de consumo de Apple: sí, en configuraciones con memoria unificada suficiente (los modelos de 24 GB o más son los candidatos naturales, dado el tamaño del repo).
- Opciones de despliegue: MLX (mlx-lm y mlx_vlm), la aplicación Outlier para macOS (instalable con brew install --cask outlier-host/tap/outlier) y ejecución directa con python -m mlx_lm.generate. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en este artefacto.
- Latencia y throughput: no disponibles en la información proporcionada; la model card remite a outlier.host/benchmarks para cifras de velocidad de inferencia en Mac.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Outlier Vision 35B-A3B MLX 4-bit | 35,1B totales, ~3,6B activos | no disponible | MLX safetensors 4-bit | Apache 2.0 | Hugging Face, app Outlier |
| Qwen/Qwen3.6-35B-A3B (base) | 35,1B totales, ~3,6B activos | no disponible | safetensors originales | Apache 2.0 | Hugging Face |
| Outlier Quick 26B-A4B MoE | 26B (MoE) | no disponible | MLX 4-bit | Apache 2.0 | Hugging Face, app Outlier |
| Outlier Core 27B | 27B | no disponible | MLX 4-bit | Apache 2.0 | Hugging Face, app Outlier |

La comparación principal es con el modelo base Qwen3.6-35B-A3B, del que esta ficha es una conversión cuantizada: comparten arquitectura y capacidades, pero difieren en formato (MLX 4-bit frente a safetensors completos) y en el público objetivo (Apple Silicon frente a cualquier hardware). Frente a los otros niveles de Outlier, Vision es el único multimodal de la gama descrita; Quick es un MoE de menor tamaño y Core un modelo denso de 27B orientado a uso general. No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación: la model card indica explícitamente que no se distribuye en la aplicación Outlier y que las cifras publicadas son de experimentos internos, no de pruebas de lanzamiento.
- Orientado a análisis de imagen y texto, no a generación de código: la propia model card recomienda usar Core o Code para flujos de programación, pese al resultado de HumanEval declarado.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en descripciones de imágenes ambiguas o de baja calidad; no hay datos específicos de mitigación en la información disponible.
- Sesgos conocidos: no documentados en la model card; al heredar los pesos del modelo base, arrastra los sesgos de sus datos de entrenamiento, que no se detallan.
- Limitaciones de contexto e idioma: la longitud de contexto no está especificada; los 13 idiomas listados no implican el mismo nivel de calidad en todos ellos, y no se aportan evaluaciones por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los pesos subyacentes se rigen por la licencia del modelo base Qwen3.6-35B-A3B; conviene verificar sus términos antes de un despliegue comercial.
- Dependencia de hardware: solo funciona en Apple Silicon con MLX; no es portable a CUDA ni a otras plataformas sin reconvertir el modelo base.
- El artefacto es una conversión, no un modelo entrenado por Outlier-Ai; la calidad final depende del modelo base y del proceso de cuantización a 4 bits, que puede introducir degradación frente a los pesos originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Vision-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Aplicación Outlier: https://outlier.host/
- Benchmarks con procedencia: https://outlier.host/benchmarks
- Captura del selector de niveles: https://outlier.host/screenshots/tier-picker.png
- Outlier Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier Code 27B: https://huggingface.co/Outlier-Ai/Outlier-Code-27B-MLX-4bit
