# Xylolabs/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw

## Resumen

DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw es un empaquetado cuantizado del modelo multimodal deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por Xylolabs el 15 de diciembre de 2026. Se trata de una cuantización de tipo STQ (Sushi Trellis Quantization) a una tasa media de 2,7 bits por peso (bpw), pensada específicamente para ejecutarse con la herramienta sushi en Apple Silicon.

El modelo base es un modelo de DeepSeek del linaje V4.1-Flash, con pipeline image-text-to-text, es decir, capaz de procesar entradas de texto e imagen y generar texto. Su objetivo es permitir desplegar un modelo de gran tamaño en hardware de memoria unificada (Mac de 256 GB), reduciendo el peso total a 399,68 GB e incluyendo un componente Engram que debe residir en SSD.

La relevancia de este empaquetado está en su equilibrio entre compresión y fidelidad: el autor reporta una divergencia KL media de 0,0748 y una tasa de coincidencia Top-1 del 90,3 % frente a la referencia FP8/MXFP4, mejorando ligeramente los 0,0792 de otro paquete público de la misma tasa. La licencia es MIT.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base DeepSeek-V4.1-Flash-1214; cuantización STQ/Trellis) |
| Parametros totales | no disponible (recuento sin verificar; no inferir tamaño de pesos a partir de él) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ (Sushi Trellis Quantization) a 2,7 bpw; referencia del autor: FP8/MXFP4 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `trellis`); repositorio de 196,6 GB más los shards Engram descargados aparte (203,07 GB) |

Datos adicionales del paquete: pipeline `image-text-to-text`, total del paquete 399,68 GB, RAM estimada 183,1 GiB, descargas 15.609, creado el 2026-12-15 y actualizado el 2026-12-28.

## Arquitectura y entrenamiento

La arquitectura del modelo base no está documentada en la información disponible. El empaquetado de Xylolabs aplica una cuantización Trellis (STQ) a 2,7 bits por peso, ejecutable con la herramienta sushi. Incluye dos shards adicionales denominados Engram (model-00047 y model-00048 de 00048 del modelo base, con checksums SHA-256 publicados), que el autor indica deben mantenerse en SSD.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni métodos de alineación (RLHF, DPO) del modelo base. Tampoco se detallan innovaciones técnicas de atención ni decodificación especulativa.

## Capacidades

- Generación de texto a partir de entradas de texto e imagen (pipeline image-text-to-text).
- Conversación multirrondo (etiqueta `conversational` en el repositorio).
- Capacidades multimodales de entrada: el pipeline declarado admite imágenes junto con texto; el alcance exacto no está detallado.
- Capacidades de razonamiento, código, matemáticas o tool calling: no disponibles en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponibles.
- Soporte multilingüe: no disponible.
- Modo de razonamiento especial (p. ej., etiquetas think): no disponible.

## Casos de uso

- Prototipado multimodal en un Mac de 256 GB: permite ejecutar un modelo image-text-to-text de gran tamaño en memoria unificada, usando sushi para servir el paquete STQ-2.7bpw y dejando los shards Engram en SSD.
- Evaluación de cuantizaciones en investigación: comparar la fidelidad del paquete STQ-2.7bpw con la referencia FP8/MXFP4 usando las métricas de divergencia KL y coincidencia Top-1 publicadas (WikiText-2, chat y texto held-out).
- Reproducción de resultados: el autor publica checksums SHA-256 de los shards Engram y un run guide de Model Zoo para reproducir la ejecución paso a paso.
- Desarrollo de pipelines de cuantización: servir como caso de estudio para implementar cuantización Trellis/STQ con la librería trellis y la herramienta sushi.
- Análisis de conversaciones largas: el pipeline `conversational` indica soporte de diálogo; útil para experimentos de chat siempre que se conozca la ventana de contexto efectiva (no documentada).
- Integración en flujos de desarrollo asistido por agentes: la model card propone un prompt para que un agente de código descargue y ejecute el paquete en sushi, lo que facilita la automatización de entornos de prueba.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización frente a la referencia FP8/MXFP4:

| Quant | Total (GB) | RAM (GiB) | WikiText-2 KL | Wiki Top-1 | Chat KL | Chat Top-1 | Held-out KL | Held-out Top-1 | Mean KL | Mean Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs STQ-2.7bpw | 399,68 | 183,1 | 0,0952 | 90,8 % | 0,0536 | 90,9 % | 0,0755 | 89,2 % | 0,0748 | 90,3 % |

Según la model card, la KL media de este paquete (0,0748) mejora los 0,0792 de otro paquete público de la misma tasa. Las métricas se calculan sobre WikiText-2, chat y texto held-out; KL menor es mejor y Top-1 mide la coincidencia de token elegido.

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Memoria: RAM estimada de 183,1 GiB para ejecución; el autor recomienda un Mac de 256 GB de memoria unificada.
- Gráfica recomendada: Apple Silicon con 256 GB de memoria unificada (no se especifica el chip concreto).
- Shards Engram: 203,07 GB que deben mantenerse en SSD; forman parte del proceso de carga descrito por el autor.
- Tamaño total del paquete: 399,68 GB más los shards del modelo base; el repositorio ocupa 196,6 GB.
- GPU NVIDIA/AMD: no disponible; el paquete está orientado a Apple Silicon (`apple-silicon` en las etiquetas). El autor publica alternativas GGUF, NVFP4 y MLX para otros formatos.
- Opciones de despliegue: `sushi serve` sobre sushi (librería `trellis`); el autor referencia variantes GGUF, NVFP4 y MLX en repositorios separados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Paquete | Tasa | Mean KL | Mean Top-1 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Xylolabs Sushi-STQ-2.7bpw | 2,7 bpw | 0,0748 | 90,3 % | MIT | público en HF |
| Otro paquete público de la misma tasa (no identificado) | 2,7 bpw | 0,0792 | no disponible | no disponible | público en HF |
| Xylolabs Sushi-STQ-1.75bpw | 1,75 bpw | no disponible | no disponible | MIT | público en HF |
| Xylolabs NVFP4 / GGUF / MLX-4bit / MLX-3bit / Basalt | varía | no disponible | no disponible | MIT | público en HF |

No se dispone de comparativas con modelos de otros autores fuera de los datos recogidos en la model card.

## Limitaciones y advertencias

- El recuento de parámetros del repositorio está sin verificar; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- La cuantización a 2,7 bpw introduce degradación respecto a la referencia FP8/MXFP4 (KL media 0,0748, Top-1 medio 90,3 %); no es equivalente al modelo en precisión completa.
- Requiere descargar los shards Engram del modelo base desde otro repositorio (revisión `8108c1f4...`) y verificar su SHA-256; un error en ese paso impide la carga.
- Está orientado a Apple Silicon con 256 GB y a la herramienta sushi; su uso en otros entornos no está documentado en esta ficha.
- No hay información sobre sesgos, idiomas soportados, longitud de contexto efectiva ni riesgo de alucinación en la documentación disponible.
- La licencia MIT se aplica al paquete; las condiciones del modelo base deben verificarse en su repositorio (la model card reproduce la licencia MIT del base).
- Los `ENG RAM`/Engram en SSD implican dependencia de almacenamiento local y de su velocidad de lectura.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- DeepSeek-V4.1-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Herramienta sushi: https://github.com/beamivalice/sushi
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/deepseek-v4.1-flash-1214-sushi-stq-2.7bpw/
- Variante GGUF: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-NVFP4
- Variante MLX-4bit: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-3bit
- Variante Sushi-STQ-1.75bpw: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw
- Variante Basalt: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Basalt
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Web de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Organización DeepSeek en Hugging Face: https://huggingface.co/deepseek-ai
- Twitter/X de DeepSeek: https://twitter.com/deepseek_ai
