# Xylolabs/Muse-Glimmer-1.5-30B-MLX-6bit

## Resumen

Muse-Glimmer-1.5-30B-MLX-6bit es una cuantización de 6 bits en formato MLX del modelo multimodal Muse-Glimmer-1.5-30B, desarrollado por Meta Superintelligence Labs y cuantizado por Xylolabs. Se trata de un transformer causal denso de aproximadamente 29.600 millones de parámetros (incluyendo un codificador de percepción ViT-G/14 de unos 1.800 millones) que acepta texto, imagen y vídeo como entrada y produce texto como salida.

El modelo está orientado a flujos de trabajo agénticos, generación de código y razonamiento multi-paso, con una ventana de contexto de más de 1 millón de tokens y un énfasis explícito en el despliegue local eficiente. La cuantización de 6 bits con tamaño de grupo 64 y escalas en BF16 reduce el peso a 26,478 GB manteniendo los 809 pesos del codificador de visión, adaptador y proyección en BF16, con una divergencia KL media de 0,004168 y un 97,79 % de acuerdo top-1 frente al modelo BF16.

Es relevante ahora porque permite ejecutar un modelo multimodal de 30B con contexto de 1M+ tokens en Apple Silicon con 36 GB o más de memoria unificada, algo impensable en BF16, y porque la cuantización se ha validado con métricas de precisión publicadas frente a otras variantes de 3, 4 y 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepción (ViT-G/14) |
| Parametros totales | ~29,6B (incluye codificador de visión) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | 6 bits MLX, group size 64, escalas BF16; visión/adaptador/proyección en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (repo de 26,5 GB) |

Datos adicionales de arquitectura: dimensión oculta 6656, 52 capas, patrón de atención [Local, Local, Local, Global] repetido con ventana deslizante de 2048, atención con compuerta (gated attention), 32 cabezas Q y 2 KV (GQA 16:1), dimensión de cabeza 128, FFN SwiGLU con dimensión intermedia 19.968, RoPE con θ = 500.000 solo en capas locales, vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales), máximo de 4.096 tokens visuales por imagen y corte de conocimiento 2026-02-28.

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 52 capas con atención híbrida: tres capas locales con ventana deslizante de 2048 seguida de una capa global, lo que reduce el coste de atención en contextos largos manteniendo acceso global periódico. Usa GQA con ratio 16:1 (32 cabezas Q, 2 KV) y atención con compuerta. El codificador de percepción es un ViT-G/14 de 50 capas y anchura 1536 con patch size 14, que aporta unos 1,8B de parámetros y hasta 4.096 tokens visuales por imagen.

El entrenamiento combina contenido multimodal de fuentes públicas, datos de terceros e información de productos y servicios de Meta, curado y enriquecido por redes de proveedores externos y personal de Meta; el corte de conocimiento es el 28 de febrero de 2026. La versión 1.5 incorpora entrenamiento con contexto extendido para soportar 1M+ tokens, destilación con conciencia de cuantización (QAD) para las variantes cuantizadas y decodificación especulativa para acelerar la inferencia local. No se han publicado en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, con trazas de razonamiento más cortas y secuencias de llamadas a herramientas más concisas que la versión 1.0.
- Generación y edición de código, orientada a tareas complejas de programación.
- Comprensión multimodal: entrada de imagen y vídeo, salida de texto, con hasta 4.096 tokens visuales por imagen.
- Soporte de tool calling y uso de herramientas en flujos agénticos.
- Razonamiento agéntico de varios pasos y manejo de contexto largo (1M+ tokens) para tareas de larga duración.
- Capacidades multilingües: no disponible en la información proporcionada.
- Decodificación especulativa y destilación con conciencia de cuantización para inferencia local más rápida.

## Casos de uso

- Asistente de programación en local: el modelo puede mantener sesiones de desarrollo con repositorios completos en contexto gracias a la ventana de 1M+ tokens, y su soporte de tool calling permite invocar linters, ejecutar tests o consultar documentación desde un IDE en Apple Silicon.
- Agente autónomo de múltiples pasos: con razonamiento agéntico y trazas de razonamiento concisas, es adecuado para pipelines que encadenan búsqueda, ejecución de código y verificación de resultados con menor coste computacional.
- Análisis de documentos con imágenes: al aceptar imagen y texto, puede procesar capturas de pantalla, diagramas o páginas escaneadas junto a preguntas en lenguaje natural, extrayendo información estructurada.
- Comprensión de vídeo para resúmenes y anotación: la entrada de vídeo permite generar descripciones, transcripciones de eventos o etiquetas para archivos multimedia en flujos de catalogación.
- Automatización de soporte técnico con contexto largo: la ventana de 1M+ tokens permite arrastrar historiales de conversación extensos y documentación de producto sin truncar, manteniendo coherencia en conversaciones multi-turno.
- Revisión de código y auditoría de seguridad: el modelo puede analizar diffs y ficheros completos en contexto y generar informes con llamadas a herramientas de análisis estático.
- Prototipado de agentes en estaciones de trabajo Apple: la cuantización de 6 bits con 26,5 GB de pesos cabe en equipos con 36 GB de memoria unificada, lo que permite desarrollar y depurar agentes sin depender de GPU en la nube.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente al modelo BF16, medidas en NVIDIA GB10 sobre WikiText-2, chat y texto reservado (chunks de 512 tokens; la variante de 8 bits se evaluó en FP16 para coincidir con sus escalas FP16):

| Build | Pesos (GB) | KL media | Top-1 medio | Check de 7 prompts | Notas |
|---|---:|---:|---:|---:|---|
| Xylolabs MLX 3-bit | 16,033 | 0,124522 | 87,11 % | 7/7 | por debajo de 4,5 bpw; para entornos con memoria limitada |
| Xylolabs MLX 4-bit | 19,514 | 0,036091 | 93,13 % | 7/7 | |
| Xylolabs MLX 6-bit (este repo) | 26,478 | 0,004168 | 97,79 % | 7/7 | |
| Xylolabs MLX 8-bit | 33,441 | 0,001223 | 98,26 % | 7/7 | |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 26,478 GB de pesos en 6 bits; el autor recomienda Apple Silicon con 36 GB o más de memoria unificada.
- GPU recomendadas: Apple Silicon (serie M con memoria unificada de 36 GB o superior); la evaluación de precisión se realizó en NVIDIA GB10, pero el formato MLX está pensado para hardware Apple.
- Cabe en consumer GPU: sí, en equipos Apple Silicon de gama alta con 36 GB+ de memoria unificada; no está pensado para GPUs NVIDIA de consumo en este formato.
- Opciones de despliegue: mlx-vlm y mlx-lm (comando `python -m mlx_vlm.generate --model Xylolabs/Muse-Glimmer-1.5-30B-MLX-6bit --prompt "..."`). Hasta que llegue el soporte nativo de Muse Glimmer 1.5 a los motores upstream, el autor remite a la guía GETTING_STARTED del modelo base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MLX-6bit (este) | ~29,6B | 1M+ | texto + imagen + vídeo → texto | Apache-2.0 | Hugging Face, formato MLX 6 bits |
| Muse-Glimmer-1.5-30B (BF16) | ~29,6B | 1M+ | texto + imagen + vídeo → texto | Apache-2.0 | Hugging Face, pesos BF16 |
| Xylolabs MLX 4-bit | ~29,6B | 1M+ | texto + imagen + vídeo → texto | Apache-2.0 | Hugging Face, 19,514 GB, KL 0,036091 |
| Xylolabs MLX 8-bit | ~29,6B | 1M+ | texto + imagen + vídeo → texto | Apache-2.0 | Hugging Face, 33,441 GB, KL 0,001223 |

Las alternativas comparadas son variantes de cuantización del mismo modelo base; no se dispone de información sobre modelos de otros fabricantes comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; el entrenamiento usa datos públicos, de terceros y de productos de Meta, lo que puede introducir sesgos propios de esas fuentes.
- Riesgo de alucinación: no se han publicado tasas de alucinación; como modelo generativo de 30B, debe validarse en tareas críticas.
- Limitaciones de contexto o idioma: el contexto es de 1M+ tokens, pero no se detalla el rendimiento efectivo en el extremo superior; los idiomas soportados no están disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el repositorio incluye un USAGE_POLICY.md que debe revisarse antes de producción; los pesos upstream son Apache-2.0 y los checkpoints cuantizados llevan copyright de Jiyong Youn (hletrd) y Xylolabs Inc.
- Caveat de producción: el formato MLX solo es ejecutable en Apple Silicon; para otros entornos hay que usar el modelo base u otra cuantización. El soporte nativo en motores upstream aún no estaba disponible según la model card, y la cuantización de 6 bits introduce una divergencia KL media de 0,004168 frente a BF16, aceptable pero no nula.
- La cuantización mantiene visión, adaptador y proyección en BF16, por lo que el ahorro de memoria se concentra en el transformer de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-6bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guía de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Variante 3-bit: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-8bit
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper del codificador de percepción: https://arxiv.org/abs/2504.13181
- Paper adicional citado (arxiv:2609.19969): https://arxiv.org/abs/2609.19969
- Artículo sobre QAD: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
