# Xylolabs/Hy4-MLX-8bit

## Resumen

Hy4-MLX-8bit es una conversión cuantizada a 8 bits del modelo Hy4 de Tencent, empaquetada en formato MLX para su uso con la librería `mlx-lm` en hardware Apple Silicon. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 770.000 millones de parámetros totales y 49.000 millones activos por token, y está orientado a tareas de imagen-texto a texto y conversación. La conversión la firma Xylolabs, que publica el repositorio con los pesos cuantizados, el código de carga y un drafter de decodificación especulativa (DFly2) en archivos separados.

La relevancia de esta ficha radica en que permite ejecutar un modelo de escala frontera en equipos con memoria unificada de Apple, algo que no es posible con los pesos en BF16 en configuraciones de consumo. El repositorio ocupa 828,681 GB en disco, por lo que el despliegue exige máquinas con memoria unificada muy alta (Mac Studio con 512 GB o superiores, o clústeres MLX). El modelo soporta inglés y chino, y se distribuye bajo la licencia Tencent Hy License, versión 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), según etiquetas del repositorio y model card |
| Parametros totales | 770.000 millones (según model card) |
| Parametros activos | 49.000 millones (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); el autor publica también una variante de 4 bits |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Tencent Hy License, versión 1.0 (etiqueta `tencent-hy-license`) |
| Formato de pesos | safetensors en formato MLX; incluye torre de visión y drafter DFly2 en archivos separados |

## Arquitectura y entrenamiento

El modelo base Hy4 de Tencent emplea una arquitectura transformer con mezcla de expertos: 770.000 millones de parámetros totales con 49.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño. La model card de esta conversión no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO; esos datos no están disponibles en la información proporcionada.

La innovación técnica destacable de esta conversión es doble. Por un lado, la cuantización a 8 bits en MLX con métricas de fidelidad frente a BF16 publicadas por el autor: KL de 0,038634 y top-1 del 94,118 % en WikiText-2, KL de 0,119845 y top-1 del 93,565 % en Chat, y KL de 0,016506 y top-1 del 96,088 % en held-out. Por otro, la inclusión de un drafter DFly2 para decodificación especulativa mediante el módulo `speculative_v4`, que acelera la generación manteniendo la distribución del modelo principal.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y chino.
- Procesamiento de imagen y texto como entrada (pipeline `image-text-to-text`), con torre de visión distribuida en archivos separados.
- Razonamiento y respuesta a instrucciones, según el pipeline conversacional declarado.
- Decodificación especulativa con el drafter DFly2 incluido en el repositorio.
- Ejecución local en Apple Silicon mediante `mlx-lm` (generación, chat y servidor).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking): no disponible en la información proporcionada.
- Capacidades de audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac de alta gama: con `mlx_lm.chat` y `--trust-remote-code`, el modelo gestiona diálogos multi-turno en inglés y chino sin salir del equipo, aprovechando la memoria unificada de un Mac Studio de 512 GB o más.
- Servidor de inferencia privado en infraestructura Apple: `mlx_lm.server` expone una API compatible con el flujo de `mlx-lm`, adecuada para entornos donde los datos no pueden salir a la nube y se dispone de hardware Apple de gran memoria.
- Análisis de documentos con imágenes: al ser un modelo `image-text-to-text` con torre de visión separada, puede recibir capturas, diagramas o páginas escaneadas junto a una pregunta en texto y devolver una descripción o extracción estructurada.
- Generación de código asistida en local: el modelo base de 770B con 49B activos tiene capacidad suficiente para completar y explicar código; se integraría en un flujo de edición con `mlx_lm.generate` o mediante el servidor local, siempre que el equipo soporte los 828,681 GB de pesos.
- Aceleración de latencia con decodificación especulativa: en aplicaciones interactivas donde el tiempo hasta el primer token y el throughput importan, el drafter DFly2 cargado con `load_drafter` y `stream_generate` reduce el coste de generación respecto a la decodificación autoregresiva estándar.
- Evaluación comparativa de cuantizaciones: el repositorio publica métricas KL y top-1 frente a BF16 para 8 y 4 bits, lo que permite a un equipo de investigación medir el impacto de la cuantización en sus propias tareas antes de elegir variante.
- Despliegue en pipelines de investigación multilingüe inglés-chino: para tareas de traducción, resumen o generación bilingüe, el soporte declarado de en y zh cubre el caso sin necesidad de modelos auxiliares.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a BF16, no benchmarks de tareas estándar como MMLU o HumanEval.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 828,681 GB | 0,038634 | 94,118 % | 0,119845 | 93,565 % | 0,016506 | 96,088 % |
| Xylolabs MLX 4-bit | 456,630 GB | 0,142528 | 88,55 % | 0,193011 | 90,13 % | 0,066185 | 92,36 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos en 8 bits ocupan 828,681 GB en disco; la inferencia requiere memoria unificada suficiente para cargar los pesos más el estado de ejecución, la torre de visión y el drafter. No se dispone de una cifra oficial de memoria pico en la información proporcionada.
- GPU recomendadas: hardware Apple Silicon con memoria unificada muy alta (Mac Studio de 512 GB o superior); no es viable en GPUs NVIDIA de consumo ni en A100/H100 individuales por el tamaño de los pesos.
- Cabe en GPU de consumo: no, con 828,681 GB de pesos en 8 bits no cabe en ninguna GPU de consumo actual.
- Opciones de despliegue: `mlx-lm` 0.32.2 con `--trust-remote-code` (`mlx_lm.generate`, `mlx_lm.chat`, `mlx_lm.server`); decodificación especulativa con los módulos `dfly_v4` y `speculative_v4` incluidos en el repositorio. No se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Hy4-MLX-8bit | 770B totales, 49B activos (MoE) | no disponible | KL 0,038634 / top-1 94,118 % en WikiText-2 frente a BF16 | Tencent Hy License 1.0 | Hugging Face, formato MLX |
| Xylolabs/Hy4-MLX-4bit | 770B totales, 49B activos (MoE) | no disponible | KL 0,142528 / top-1 88,55 % en WikiText-2 frente a BF16 | Tencent Hy License 1.0 | Hugging Face, formato MLX |
| tencent/Hy4 (BF16) | 770B totales, 49B activos (MoE) | no disponible | referencia BF16 de las métricas anteriores | Tencent Hy License 1.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; el modelo solo declara soporte para inglés y chino, lo que limita su uso en otros idiomas.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de alucinación en la información disponible.
- Limitaciones de contexto: la longitud de contexto no está declarada en la model card de esta conversión.
- Restricciones de licencia: Tencent Hy License, versión 1.0; es una licencia "other" con términos propios que deben revisarse en el archivo `LICENSE` antes de cualquier uso comercial.
- Requisito de confianza en código remoto: el flujo de `mlx-lm` exige `--trust-remote-code`, lo que implica ejecutar código del repositorio (`hy_v4.py`, `dfly_v4`, `speculative_v4`); conviene auditar ese código antes de desplegarlo en producción.
- Tamaño de despliegue: 828,681 GB de pesos en 8 bits hacen inviable la ejecución en hardware convencional; el uso queda restringido a equipos Apple con memoria unificada muy alta.
- Dependencia de versión: el quickstart fija `mlx-lm==0.32.2`; versiones distintas pueden romper la carga del modelo o de los módulos auxiliares.
- Cuantización: la variante de 8 bits pierde fidelidad frente a BF16 (KL de 0,038634 en WikiText-2 y 0,119845 en Chat); para tareas sensibles a la precisión debe considerarse el modelo base en BF16 si el hardware lo permite.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Hy4-MLX-8bit
- Modelo base: https://huggingface.co/tencent/Hy4
- Variante de 4 bits: https://huggingface.co/Xylolabs/Hy4-MLX-4bit
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/hy4-mlx-8bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- MLX: https://github.com/ml-explore/mlx
- Repositorio de assets y código de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
