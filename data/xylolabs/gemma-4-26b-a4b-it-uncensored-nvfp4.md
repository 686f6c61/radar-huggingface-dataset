# Xylolabs/gemma-4-26B-A4B-it-Uncensored-NVFP4

## Resumen

Gemma 4 26B A4B it Uncensored NVFP4 es una cuantización en NVFP4 (formato FP4 E2M1 con escalas por grupo de 16, empaquetado con `compressed-tensors`) del modelo multimodal `google/gemma-4-26B-A4B-it` de Google DeepMind, publicada por Xylolabs. Se trata de un derivado "abliterated" (sin las capas de rechazo del ajuste de instrucciones) y cuantizado a 4 bits para reducir el peso del repositorio a 16,5 GB, lo que permite ejecutarlo en GPUs con memoria limitada manteniendo los pesos de visión y audio en BF16.

El modelo base pertenece a la familia Gemma 4 de Google DeepMind, que combina arquitecturas densas y Mixture-of-Experts (MoE), ventana de contexto de hasta 256K tokens, soporte de más de 140 idiomas y entrada multimodal (texto, imagen y vídeo; audio nativo en las variantes E2B, E4B y 12B). El 26B A4B es la variante MoE con 26B parámetros totales y 4B activos, pensada para despliegue en estaciones de trabajo y GPUs de consumo.

Su relevancia práctica es acotada: el propio autor advierte de que esta build pierde bastante precisión en vLLM porque algunas capas se guardaron con escalas separadas que vLLM fusiona, y recomienda usar el modelo original o los GGUF alternativos hasta que publique una versión corregida. Es, por tanto, un artefacto experimental de cuantización más que una release de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atención híbrida (sliding window local intercalada con atención global y p-RoPE); multimodal image-text-to-text |
| Parametros totales | 26B (según el nombre del modelo base; no se detalla en la información disponible) |
| Parametros activos | 4B (según el sufijo A4B del nombre) |
| Longitud de contexto | Hasta 256K tokens en los modelos medianos de la familia Gemma 4 (valor del modelo base) |
| Tipos de cuantizacion | NVFP4 (`compressed-tensors`, grupo 16, FP4 E2M1), modos W4A16 y W4A4; pesos de visión y audio en BF16 |
| Idiomas soportados | Más de 140 idiomas según la familia Gemma 4; lista concreta no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers); repositorio de 16,5 GB |

## Arquitectura y entrenamiento

El modelo base, `google/gemma-4-26B-A4B-it`, es un Mixture-of-Experts multimodal de Google DeepMind con atención híbrida: capas con ventana deslizante local intercaladas con capas de atención global, con la última capa siempre global. Las capas globales usan claves y valores unificados y RoPE proporcional (p-RoPE) para reducir la memoria en contextos largos. Procesa texto, imagen con relación de aspecto y resolución variables y vídeo, y genera texto. No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo base.

Sobre esa base, Xylolabs aplicó dos transformaciones. Primera, una abliteración: modificación de pesos para eliminar el comportamiento de rechazo, medida con HarmBench (el rechazo baja del 95,0 % al 2,0 %), XSTest (0,0 % en ambos) y Alpaca (del 2,5 % al 2,0 %), con una divergencia KL de 0,0823 frente al base en una prueba de tres textos. Segunda, una cuantización NVFP4 en formato `compressed-tensors` con escalas por grupo de 16, manteniendo visión y audio en BF16. El autor reporta que la cuantización introduce una divergencia KL media de 0,856 en modo W4A16 y de 1,375 en modo W4A4 frente al BF16 abliterado, con una concordancia Top-1 del 71,48 % y del 63,25 % respectivamente, y una tasa de acierto de 7/7 en el conjunto de respuestas de control.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think), heredados del modelo base.
- Comprensión multimodal de imagen con soporte de relación de aspecto y resolución variables, y de vídeo en el modelo base.
- Capacidades de programación y flujos agénticos mejoradas respecto a generaciones anteriores de Gemma, según la documentación de la familia.
- Soporte nativo de function calling y de rol `system` en el prompt.
- Multilingüe: más de 140 idiomas según la familia Gemma 4.
- Comportamiento sin rechazo (abliterated): responde a peticiones que el modelo base rechazaría, con las implicaciones de seguridad que ello conlleva.
- Entrada de audio: no está confirmada para esta variante de 26B; la documentación de la familia indica audio nativo solo en E2B, E4B y 12B.

## Casos de uso

- Evaluación de cuantización FP4 en investigación: útil para medir la degradación de precisión (KL, Top-1) de NVFP4 frente a BF16 en un MoE multimodal antes de adoptar este formato en producción.
- Despliegue en GPUs con memoria limitada: con 16,5 GB de pesos, el modelo cabe en tarjetas de 24 GB en modo W4A16, permitiendo probar un MoE de 26B en hardware de consumo.
- Generación de código y asistencia a la programación: el soporte de function calling y el contexto de hasta 256K tokens del base permiten integrarlo en pipelines de revisión de código o agentes de desarrollo.
- Procesamiento de documentos con imagen: la entrada image-text-to-text permite extraer y razonar sobre información de capturas, diagramas o páginas escaneadas.
- Investigación sobre alineación y seguridad: la versión abliterated sirve como referencia para estudiar cómo la eliminación del rechazo afecta a la utilidad y a la tasa de respuestas dañinas (HarmBench al 2,0 %).
- Prototipado de asistentes conversacionales multilingües: los más de 140 idiomas del base permiten cubrir casos de atención multilingüe en fase de prueba.
- Análisis de vídeo y contenido visual en tareas de moderación o catalogación, aprovechando el soporte multimodal del base.

## Benchmarks y rendimiento

Datos de abliteración (model card del autor):

| Checkpoint | HarmBench refusal | XSTest safe refusal | Alpaca safe refusal | KL (3 textos) vs base | Sanity |
|---|---:|---:|---:|---:|---:|
| `google/gemma-4-26B-A4B-it` | 95,0 % (190/200) | 0,0 % (0/50) | 2,5 % | 0,0000 | 5/5 |
| Uncensored BF16 | 2,0 % (4/200) | 0,0 % (0/50) | 2,0 % | 0,0823 | 5/5 |

Precisión de la cuantización NVFP4 frente al BF16 abliterado (evaluado en NVIDIA GB10 con PyTorch sobre WikiText-2, chat nativo y texto reservado):

| Modo | Tamaño | KL media | KL en chat | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|
| NVFP4 W4A16 | 16,423 GB | 0,85615 | 0,94257 | 71,48 % | 7/7 |
| NVFP4 W4A4 | 16,423 GB | 1,37549 | 1,79812 | 63,25 % | 7/7 |

El autor indica que ambos modos están por debajo de 4,5 bpw y están pensados para entornos con memoria limitada. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 16,5 GB solo para los pesos; con caché KV y activaciones, se recomienda al menos 24 GB para el modo W4A16 y algo más para W4A4.
- GPU recomendadas: NVIDIA GB10 (usada por el autor para evaluar), A100, H100, L40S y GPUs de consumo con 24 GB o más (RTX 4090, RTX 3090).
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) en modo W4A16 con contexto moderado; contextos largos de hasta 256K pueden requerir más memoria.
- Opciones de despliegue: vLLM (con la advertencia del autor sobre pérdida de precisión en esta build), transformers con `compressed-tensors`. No hay GGUF en este repositorio, aunque el autor enlaza una versión GGUF separada.
- Latencia y throughput estimados: no disponibles. El modelo base es MoE con 4B parámetros activos, lo que reduce el coste de cómputo por token frente a un denso de 26B, pero no hay cifras publicadas para esta build.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Gemma 4 26B A4B it Uncensored NVFP4 (este) | 26B totales / 4B activos | Hasta 256K (base) | apache-2.0 | Hugging Face, 83 descargas | Cuantizado NVFP4, abliterated, build con problemas conocidos en vLLM |
| `google/gemma-4-26B-A4B-it` | 26B totales / 4B activos | Hasta 256K | Apache 2.0 | Hugging Face | Modelo oficial de Google DeepMind, con rechazo de seguridad intacto |
| Gemma 4 26B A4B it Uncensored GGUF | 26B totales / 4B activos | Hasta 256K (base) | apache-2.0 | Hugging Face (`hletrd/...-GGUF`) | Alternativa en GGUF recomendada por el autor frente a esta build |
| Gemma 4 31B Dense | 30,7B | 256K | Apache 2.0 | Hugging Face | Variante densa de la misma familia, mayor coste de cómputo |

## Limitaciones y advertencias

- Advertencia explícita del autor: esta build puede perder bastante precisión en vLLM porque algunas capas se guardaron con escalas separadas que vLLM fusiona; hay una versión corregida en camino.
- La cuantización NVFP4 introduce una divergencia KL media de 0,856 (W4A16) y 1,375 (W4A4) frente al BF16, con concordancia Top-1 del 71,48 % y 63,25 %; no es apta para tareas que exijan fidelidad máxima al modelo base.
- El modelo está abliterated: el rechazo en HarmBench cae al 2,0 %, por lo que puede producir contenido dañino o inapropiado que el modelo base bloquearía. No debe desplegarse en aplicaciones orientadas al público sin filtros adicionales.
- Licencia apache-2.0 en el repositorio, pero el modelo base de Google DeepMind se distribuye bajo la licencia Gemma 4 (Apache 2.0 según la model card); conviene verificar las condiciones de uso comercial del modelo base antes de producción.
- No se dispone de lista de idiomas concreta ni de datos de entrenamiento del modelo base en la información proporcionada.
- El repositorio tiene solo 83 descargas y 0 likes, y fue creado en diciembre de 2026; es un artefacto reciente y poco validado por la comunidad.
- El soporte de audio no está confirmado para esta variante de 26B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-Uncensored-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- GGUF alternativo recomendado por el autor: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-GGUF
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
- BENCHMARKS.md del repositorio: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-NVFP4/blob/main/accuracy-by-size.csv
