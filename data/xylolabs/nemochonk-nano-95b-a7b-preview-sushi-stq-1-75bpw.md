# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-1.75bpw

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-1.75bpw es un empaquetado cuantizado a 1,75 bits por peso (bpw) del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, realizado por Xylolabs. El modelo base es un MoE de la familia Mistral 5 Nano, preentrenado conjuntamente con NVIDIA dentro de la Nemotron Coalition, con 95,2B parámetros totales y 6,7B activos por token, ventana de contexto de 1M tokens y entrada de texto e imagen con salida de texto.

La relevancia de este empaquetado concreto es su huella de memoria: los pesos en safetensors ocupan 26,74 GB (24,91 GiB) y el pack completo 26,78 GB, lo que permite ejecutar un modelo de 95B parámetros en Macs Apple Silicon de 32 a 36 GB de memoria unificada mediante el runtime `sushi`. Incluye además el drafter MTP (multi-token prediction) y la torre de visión Pixtral de 30 capas.

El formato STQ (Sushi trellis quantization) a 1,75 bpw está por debajo de 4,5 bits por peso y se orienta explícitamente a entornos con memoria limitada, sacrificando precisión frente a los formatos GGUF, NVFP4, MLX (4, 3 y 2 bits), Strata y Sushi sin STQ que el mismo autor publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (familia Mistral 5 Nano / NemoChonk), con torre de visión Pixtral de 30 capas y drafter MTP |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | STQ 1,75 bpw (trellis, formato `mistral5_stq_v1`); el autor publica tambien GGUF, NVFP4, MLX-4bit, MLX-3bit, MLX-2bit, Strata y Sushi sin STQ |
| Idiomas soportados | Aproximadamente 50 idiomas segun la model card del modelo base; no se detalla la lista ni se indica cobertura especifica del pack cuantizado |
| Licencia | Mistral 5 Ecosystem Open-Weight License (con atribucion en NOTICE) |
| Formato de pesos | safetensors (pack Sushi STQ; 26,74 GB de pesos, 26,78 GB de pack completo) |

Otros datos de la ficha del modelo base: tokenizador `n4-v6` con vocabulario de ~262k, precision de referencia MXFP4, esfuerzo de razonamiento configurable en tres niveles (Low / High / Max, por defecto High) y modalidades de entrada texto e imagen con salida solo texto.

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 95,2B parámetros totales y 6,7B activos por token, lo que reduce el coste de inferencia respecto a un denso de tamaño equivalente. Combina una torre de visión Pixtral de 30 capas para el procesamiento de imágenes con un cabezal de predicción multi-token (MTP) que actúa como drafter para decodificación especulativa. La ventana de contexto alcanza 1M tokens y la precisión de entrenamiento/publicación del checkpoint upstream es MXFP4.

El preentrenamiento se realizó de forma conjunta entre Mistral y NVIDIA en el marco de la Nemotron Coalition, primera colaboración de este tipo anunciada por Mistral. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La cuantización de este pack es una compresión trellis (STQ) a 1,75 bpw desarrollada por Xylolabs, aplicada sobre el checkpoint upstream (`734979ee6f`) y pensada para ejecución en Apple Silicon con el runtime `sushi` (macOS 26.2 o posterior). El propio autor advierte que el pack está por debajo de 4,5 bits por peso y se destina a configuraciones con memoria limitada.

## Capacidades

- Generación de texto y razonamiento con esfuerzo configurable (Low, High, Max), lo que permite ajustar latencia frente a precisión por petición.
- Procesamiento de imágenes como entrada (image-text-to-text) con salida exclusivamente de texto, gracias a la torre de visión Pixtral de 30 capas.
- Contexto de 1M tokens, adecuado para documentos muy largos y sesiones agénticas extensas.
- Soporte multilingüe de aproximadamente 50 idiomas según el modelo base.
- Uso previsto en tareas de código, resumen, traducción, chat y copilotos, según la model card upstream.
- Capacidad de decodificación especulativa mediante el drafter MTP incluido en el pack.
- La model card no detalla de forma explícita soporte de tool calling, function calling ni agentes multi-paso; estas capacidades quedan cubiertas solo por la referencia genérica a flujos agénticos del modelo base.

## Casos de uso

- Ejecución local de un modelo de 95B en Macs Apple Silicon de 32 a 36 GB: el pack de 26,78 GB cabe en memoria unificada y se sirve con `sushi serve`, lo que permite trabajar con un MoE de frontera sin GPU dedicada.
- Análisis de documentos largos: la ventana de 1M tokens permite ingerir contratos, informes o bases de código completas en una sola petición sin troceado ni recuperación externa.
- Asistentes de código en local: el modelo base está orientado a generación de código y el pack incluye el drafter MTP, que acelera la generación autoregresiva en un entorno sin conexión.
- Resumen y traducción multilingüe: los ~50 idiomas soportados y el contexto largo permiten resumir o traducir documentos extensos en una pasada.
- Prototipado de aplicaciones visión-lenguaje: la torre Pixtral permite describir capturas, diagramas o documentos escaneados desde un portátil con Apple Silicon.
- Investigación y ajuste fino en local: el tamaño reducido del pack facilita experimentar con un modelo de frontera en hardware de escritorio antes de escalar a GPU.
- Flujos agénticos de sesión larga: el contexto de 1M tokens admite mantener el estado de una sesión agéntica extensa, ajustando el esfuerzo de razonamiento a High o Max en los pasos críticos.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización medidas en NVIDIA H200 frente al checkpoint upstream MXFP4 + BF16, sobre ventanas de 512 tokens, WikiText-2, chat de Mistral v15 y texto inglés/coreano reservado, con 12 prompts greedy:

| Pack | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs STQ-1.75bpw | 26,74 GB | 0,146733 | 83,78% | 0,111171 | 87,12% | 0,207559 | 83,60% | 12/12 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) para este pack ni para el modelo base. Las cifras anteriores miden divergencia respecto al checkpoint original, no calidad absoluta de tarea.

## Requisitos de hardware

- Memoria: 26,78 GB de pack completo; el autor lo orienta a Macs Apple Silicon de 32 a 36 GB de memoria unificada.
- GPU: el pack está pensado para Apple Silicon; el modelo base en precisión original requiere 1x H100 o 1x H200 en FP8.
- Consumer GPU: no está indicado para GPU de consumo NVIDIA; el formato STQ es específico del runtime `sushi` en macOS 26.2 o posterior.
- Despliegue: `sushi serve` con soporte de `mistral5_stq_v1`; el mismo autor ofrece alternativas GGUF, NVFP4 y MLX (4, 3 y 2 bits) para otros entornos.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota: las métricas de precisión se midieron en H200; el rendimiento en Apple Silicon no se cuantifica en la ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-1.75bpw | 95,2B totales / 6,7B activos | 1M | Sushi STQ 1,75 bpw, 26,74 GB | Mistral 5 Ecosystem Open-Weight | Hugging Face (Xylolabs) |
| NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B / 6,7B activos | 1M | MXFP4, 1x H100/H200 | Mistral 5 Ecosystem Open-Weight | Hugging Face (mistralai) |
| NemoChonk-Nano-95B-A7B-Preview-GGUF | 95,2B / 6,7B activos | 1M | GGUF (tamano no disponible) | Mistral 5 Ecosystem Open-Weight | Hugging Face (Xylolabs) |
| NemoChonk-Nano-95B-A7B-Preview-NVFP4 | 95,2B / 6,7B activos | 1M | NVFP4 (tamano no disponible) | Mistral 5 Ecosystem Open-Weight | Hugging Face (Xylolabs) |
| NemoChonk-Nano-95B-A7B-Preview-MLX-2bit / 3bit / 4bit | 95,2B / 6,7B activos | 1M | MLX (tamanos no disponibles) | Mistral 5 Ecosystem Open-Weight | Hugging Face (Xylolabs) |

No se dispone de datos en la información proporcionada para comparar con modelos de otras familias de tamaño o tarea equivalentes.

## Limitaciones y advertencias

- La cuantización a 1,75 bpw está por debajo de 4,5 bits por peso y el propio autor la describe como destinada a configuraciones con memoria limitada; implica pérdida de precisión frente al checkpoint original (KL de 0,147 en WikiText-2 y 0,208 en texto reservado).
- Los benchmarks publicados miden fidelidad respecto al modelo base, no calidad absoluta; no hay MMLU, HumanEval ni GSM8K para este pack.
- La model card del modelo base indica que no está diseñado para diagnóstico médico, asesoramiento legal ni decisiones de alto riesgo sin revisión humana.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Cobertura de idiomas: ~50 idiomas según el modelo base, sin lista detallada ni evaluación del pack cuantizado por idioma; las métricas de held-out solo cubren inglés y coreano.
- Compatibilidad restringida: requiere el runtime `sushi` con soporte de `mistral5_stq_v1` y macOS 26.2 o posterior; no funciona con vLLM, llama.cpp ni Ollama.
- Licencia: Mistral 5 Ecosystem Open-Weight License; conviene revisar `LICENSE.md` y `NOTICE` antes de uso comercial, ya que la información disponible no detalla las restricciones concretas.
- El modelo base se distribuye como «Preview» y su rendimiento puede cambiar en versiones posteriores.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-1.75bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante GGUF: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-NVFP4
- Variante MLX-4bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-3bit
- Variante MLX-2bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-2bit
- Variante Strata: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Strata-tt-model
- Variante Sushi: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Sushi
- Runtime sushi: https://github.com/beamivalice/sushi
- Repositorio de Xylolabs (assets y herramientas): https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia (LICENSE.md): https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-1.75bpw/blob/main/LICENSE.md
- Benchmarks detallados (BENCHMARKS.md): https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-1.75bpw/blob/main/BENCHMARKS.md
- Grafico Accuracy by size: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-1.75bpw/blob/main/accuracy-by-size.csv
