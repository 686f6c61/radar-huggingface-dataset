# Xylolabs/Hy4.1-flash-MLX-3bit

## Resumen
Hy4.1-flash-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo multimodal Hy4.1-flash de Tencent, publicada por Xylolabs el 25 de diciembre de 2026. El modelo base es un transformer MoE de 220.000 millones de parámetros totales (incluidos 64.000 millones de parámetros Engram) con 12.000 millones de parámetros activos por token, que acepta entradas de texto e imagen y genera texto con una ventana de contexto de hasta 1 millón de tokens.

Esta versión cuantizada ocupa 113,2 GB en disco (18,6 GB menos que la variante de 4 bits del mismo autor) y está pensada para ejecutarse con oMLX 0.8.9 o superior, tanto en Apple Silicon (MLX) como en GPU NVIDIA mediante MLX CUDA. La motivación principal es reducir el requisito de memoria de un modelo de 220B a un tamaño desplegable en estaciones de trabajo de gama alta, manteniendo una divergencia KL de 0,0637 frente al modelo BF16 y un 94,8 % de coincidencia top-1 en la selección de token.

Su relevancia actual radica en que habilita inferencia multimodal con razonamiento de un MoE de gran escala en hardware local, algo que las cuantizaciones de 4 y 6 bits (131,8 GB y 184,7 GB respectivamente) no consiguen en configuraciones con menos de 128 GB de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (42 capas: 1 capa dense feed-forward y 41 capas MoE) con identity Hyper-Connections (iHC) y encoder de visión adaptado de SigLIP2-S |
| Parametros totales | 220B (incluidos 64B parámetros Engram), según la model card del modelo base |
| Parametros activos | 12B por token |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | 3-bit (esta versión); el autor publica además 4-bit, 6-bit, GGUF, NVFP4, INT4, EXL3-3.0bpw, Sushi-STQ-4bpw, Basalt y Strata |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Tencent Hy License, Version 1.0 (licencia "other" de Hugging Face) |
| Formato de pesos | Safetensors cuantizados en 3 bits, librería MLX |

## Arquitectura y entrenamiento
El backbone lingüístico tiene 42 capas: una capa densa feed-forward y 41 capas de mezcla de expertos (MoE), con identity Hyper-Connections (iHC) que permiten el flujo de información entre capas. El modelo incorpora 220.000 millones de parámetros totales, de los cuales 64.000 millones pertenecen a los parámetros Engram, y activa 12.000 millones por token. La parte multimodal se apoya en un encoder de visión adaptado de SigLIP2-S, lo que permite procesar imágenes junto con texto (pipeline image-text-to-text).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF, DPO u otros métodos de alineamiento. Entre las innovaciones técnicas documentadas del modelo base destaca la integración de Engram (un módulo de memoria o conocimiento escalable que eleva el total de parámetros sin encarecer la inferencia) y el soporte nativo de decodificación especulativa mediante DFly2.1, mencionado en la model card como técnica de despliegue. La cuantización a 3 bits de Xylolabs se ha evaluado mediante divergencia KL frente al modelo BF16, con resultados de 0,0637 en respuestas propias, 0,1027 en WikiText-2, 0,0928 en conjunto held-out y 0,0612 en modo razonamiento.

## Capacidades
- Generación de texto y razonamiento multimodal: acepta texto e imagen como entrada y produce texto.
- Modo razonamiento ("thinking") activable por defecto; puede desactivarse enviando `"chat_template_kwargs": {"reasoning_effort": "no_think"}`.
- Comprensión de imágenes, incluyendo tareas de image-text-to-text (descripción, preguntas sobre imágenes, extracción de información visual).
- Ventana de contexto de hasta 1.000.000 de tokens para documentos extensos o conversaciones de largo alcance.
- Conversación multi-turno.
- Soporte de agentes y "computer use" (uso de ordenador), según las mejoras clave documentadas del modelo base.
- Desarrollo frontend y conocimiento general ("everyday knowledge work") entre las áreas destacadas por Tencent.
- Capacidades multilingües limitadas a inglés y chino.
- Uso a través de API compatible con OpenAI en oMLX (`http://localhost:8000/v1`).

## Casos de uso
- Análisis de documentos extensos con imágenes: el modelo puede ingerir informes, contratos o manuales de hasta 1M de tokens combinando texto y capturas, y responder preguntas de seguimiento gracias a la ventana de contexto completa.
- Automatización de atención al cliente: conversaciones multi-turno con historial largo e imágenes adjuntas (capturas de errores, recibos) usando la API compatible con OpenAI de oMLX.
- Agentes de uso de ordenador: automatización de tareas de interfaz gráfica o navegación, aprovechando las capacidades de computer use señaladas en la model card del modelo base.
- Desarrollo frontend asistido: generación y revisión de componentes de interfaz a partir de mockups o capturas de pantalla, ya que el modelo es multimodal y admite entradas de imagen.
- Investigación reproducible en cuantización: comparación de 3-bit frente a 4-bit y 6-bit mediante KL frente a BF16, con métricas ya publicadas (0,0637 / 0,0182 / 0,0039) y scripts de evaluación en `BENCHMARKS.md`.
- Despliegue local en estaciones de trabajo Apple Silicon: ejecución de un MoE de 220B en equipos con memoria unificada suficiente, usando MLX y oMLX para entornos sin GPU NVIDIA.
- Procesamiento por lotes con contexto largo en inglés o chino: resumen y extracción estructurada sobre corpus largos, con la opción de desactivar el modo razonamiento para reducir latencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card del modelo base sí documenta las áreas de mejora del modelo sin cifras. La cuantización de Xylolabs publica métricas de fidelidad frente al BF16:

| Cuantización | Tamaño | KL, respuestas propias | KL, WikiText-2 | KL, held-out | KL, modo thinking | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit (este modelo) | 113,2 GB | 0,0637 | 0,1027 | 0,0928 | 0,0612 | 94,8 % |
| Xylolabs MLX 4-bit | 131,8 GB | 0,0182 | 0,0344 | 0,0395 | 0,0177 | 97,2 % |
| Xylolabs MLX 6-bit | 184,7 GB | 0,0039 | 0,0083 | 0,0134 | 0,0037 | 98,7 % |

## Requisitos de hardware
- Memoria: 113,2 GB para los pesos cuantizados, más el espacio adicional para la caché de contexto (la model card no cifra este extra; con 1M de tokens puede ser considerable).
- GPU recomendadas: no se especifican modelos concretos. La model card menciona uso con Apple Silicon (MLX) y con GPU NVIDIA mediante MLX CUDA 0.32.5 y 0.33.0.
- ¿Cabe en consumer GPU? No en GPU de consumo convencionales: 113,2 GB de pesos superan la VRAM de una RTX 4090 (24 GB). En Apple Silicon solo cabe en configuraciones con memoria unificada muy alta (por encima de 128 GB), sin contar la caché de contexto.
- Opciones de despliegue: oMLX 0.8.9 o superior (`omlx serve --model-dir ~/models`), con API compatible con OpenAI en `http://localhost:8000/v1` y nombre de modelo `Hy4.1-flash-MLX-3bit`. El modelo base soporta además vLLM, SGLang y Transformers, así como decodificación especulativa con DFly2.1.
- Ajustes en NVIDIA: añadir `--max-concurrent-requests 1`, porque MLX CUDA 0.32.5 y 0.33.0 mezcla peticiones concurrentes. En CUDA 0.32.5 hay que reducir los chunks de prompt de oMLX de 4.096 a 2.048 tokens.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se dispone de datos de rendimiento de otros modelos comparables en la información proporcionada. La única comparación disponible es entre cuantizaciones del mismo modelo base:

| Modelo | Parámetros | Contexto | Licencia | Formato | Tamaño |
|---|---|---|---|---|---|
| Xylolabs MLX 3-bit | 220B totales / 12B activos | 1M | Tencent Hy License 1.0 | Safetensors MLX | 113,2 GB |
| Xylolabs MLX 4-bit | 220B / 12B | 1M | Tencent Hy License 1.0 | Safetensors MLX | 131,8 GB |
| Xylolabs MLX 6-bit | 220B / 12B | 1M | Tencent Hy License 1.0 | Safetensors MLX | 184,7 GB |
| Xylolabs GGUF (versión alternativa) | 220B / 12B | 1M | Tencent Hy License 1.0 | GGUF | no disponible |
| Xylolabs NVFP4 / INT4 / EXL3 / Sushi / Basalt / Strata | 220B / 12B | 1M | Tencent Hy License 1.0 | no disponible | no disponible |

## Limitaciones y advertencias
- Solo se documentan idiomas en inglés y chino; no hay evidencia de calidad en otros idiomas.
- La licencia Tencent Hy License, Version 1.0 es una licencia "other" no estándar: revisar `LICENSE` y `NOTICE` antes de cualquier uso comercial.
- La cuantización de 3 bits degrada la fidelidad frente al BF16: Top-1 del 94,8 % y KL de 0,1027 en WikiText-2, valores mucho peores que en 4-bit y 6-bit. Si la memoria lo permite, las variantes superiores son preferibles.
- Riesgo de alucinación propio de un modelo de 220B en contexto de 1M de tokens; no hay evaluaciones de factibilidad publicadas en la información disponible.
- La ejecución en NVIDIA con MLX CUDA requiere limitar la concurrencia a una petición; no es una ruta de despliegue escalable.
- Es una cuantización no oficial: Xylolabs no es el autor del modelo base, y no se documentan validaciones funcionales fuera de las métricas de divergencia KL.
- Requiere oMLX 0.8.9 o superior; no es compatible con llama.cpp ni con GGUF directamente (para ello existe la versión GGUF del autor).
- A pesar de la ventana declarada de 1M tokens, no se documentan pruebas de calidad en contextos extremos ni el coste de memoria de la caché KV.
- El recuento de parámetros indicado por la plataforma Hugging Face aparece sin verificar; no debe usarse para inferir el tamaño de los pesos ni la VRAM.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy4.1-flash-MLX-3bit
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- README en chino del modelo base: https://huggingface.co/tencent/Hy4.1-flash/blob/main/README_CN.md
- Modelo en ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash
- Modelo en AtomGit: https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash
- Web oficial: https://hy.tencent.ai/research/hy4-flash
- Repositorio GitHub del modelo base: https://github.com/Tencent-Hunyuan/Hy4.1-flash
- oMLX: https://github.com/jundot/omlx
- Guía de ejecución en el Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/hy4.1-flash-mlx-3bit/
- Repositorio de Xylolabs de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Métricas y método de la cuantización: https://huggingface.co/Xylolabs/Hy4.1-flash-MLX-3bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Hy4.1-flash-MLX-3bit/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Hy4.1-flash-MLX-3bit/blob/main/NOTICE
- MLX 4-bit: https://huggingface.co/Xylolabs/Hy4.1-flash-MLX-4bit
- MLX 6-bit: https://huggingface.co/Xylolabs/Hy4.1-flash-MLX-6bit
- GGUF: https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF
- NVFP4: https://huggingface.co/Xylolabs/Hy4.1-flash-NVFP4
- INT4: https://huggingface.co/Xylolabs/Hy4.1-flash-INT4
- EXL3-3.0bpw: https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-3.0bpw
- Sushi-STQ-4bpw: https://huggingface.co/Xylolabs/Hy4.1-flash-Sushi-STQ-4bpw
- Basalt: https://huggingface.co/Xylolabs/Hy4.1-flash-Basalt
- Strata: https://huggingface.co/Xylolabs/Hy4.1-flash-Strata
