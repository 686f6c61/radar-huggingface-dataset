# Xylolabs/Muse-Glimmer-1.5-30B-MLX-3bit

## Resumen

Muse-Glimmer-1.5-30B-MLX-3bit es la cuantización en 3 bits para MLX del modelo multimodal Muse Glimmer 1.5 de 30.000 millones de parámetros, desarrollado por Meta Superintelligence Labs y publicado por el usuario Xylolabs (Jiyong Youn / Xylolabs Inc.). El modelo original es un transformer causal denso con un codificador de percepción dedicado que acepta texto, imagen y vídeo como entrada y genera texto, pensado para flujos agénticos, programación y despliegue local eficiente. Esta variante concreta reduce el peso del modelo a 16,033 GB mediante cuantización de grupo de 64 con escalas en BF16, manteniendo los 809 pesos del codificador visual, adaptador y proyección en BF16 sin cuantizar.

El modelo base destaca por su ventana de contexto de más de 1 millón de tokens, su arquitectura de atención híbrida local/global con ventana deslizante de 2.048 tokens, y características orientadas a la inferencia local como la destilación con conciencia de cuantización y la decodificación especulativa. La variante MLX-3bit está dirigida específicamente a equipos Apple Silicon con 24 GB o más de memoria unificada, donde una precisión de 3 bits (menos de 4,5 bits por peso) permite cargar un modelo de 30B en memoria limitada.

Su relevancia actual radica en que ofrece una ruta práctica para ejecutar localmente un modelo multimodal de 30B con capacidades agénticas y de contexto largo en hardware de consumo, con métricas de fidelidad publicadas frente al modelo BF16 original (KL media de 0,124522 y concordancia top-1 del 87,11% sobre WikiText-2, chat y texto retenido).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B (incluye codificador visual de ~1,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | 3-bit MLX con group size 64 y escalas BF16; codificador visual, adaptador y proyeccion en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso con 52 capas, dimension oculta de 6656 y FFN de tipo SwiGLU con dimension intermedia de 19.968. La atención sigue un patrón repetido [Local, Local, Local, Global] con ventana deslizante de 2048 tokens, atención con compuerta (gated attention) y 32 cabezas de consulta frente a 2 de clave/valor (GQA con ratio 16:1), con dimensión de cabeza de 128. La codificación posicional es RoPE con theta de 500.000, aplicada solo en las capas locales. El vocabulario es de 202.048 tokens (200.000 tokens BPE más 2.048 tokens especiales).

El codificador de percepción es un ViT-G/14 de ~1,8B parámetros, 50 capas, ancho 1536 y tamaño de parche 14, con un máximo de 4.096 tokens visuales por imagen. La model card indica que los datos de entrenamiento son contenido multimodal procedente de fuentes públicas, pero el detalle de composición y número total de tokens no está disponible en la información proporcionada. Tampoco se detallan en la información disponible los métodos de alineación (RLHF/DPO). Destacan como innovaciones técnicas la destilación con conciencia de cuantización y la decodificación especulativa mediante una cabeza MTP propia del modelo, orientadas a acelerar la inferencia local.

En esta variante MLX-3bit, los pesos se cuantizan a 3 bits con group size 64 y escalas en BF16, mientras que los 809 pesos del codificador visual, adaptador y proyección permanecen íntegramente en BF16.

## Capacidades

- Generación de texto en un modelo de 30B con contexto de más de 1M de tokens.
- Comprensión multimodal: entrada de imagen y vídeo, salida de texto.
- Razonamiento y programación para tareas complejas de código.
- Flujos agénticos multi-paso con uso de herramientas (tool calling), con trazas de razonamiento y secuencias de llamadas más concisas que la versión 1.0.
- Decodificación especulativa mediante cabeza MTP propia para acelerar la inferencia.
- Capacidades multilingües: no disponible (no se especifican idiomas en la información proporcionada).
- Modo de razonamiento extendido: no disponible en detalle.

## Casos de uso

- Agentes de programación en local: el modelo puede actuar como agente de código multi-paso en un Mac con 24 GB o más de memoria unificada gracias a su ventana de 1M+ tokens, que permite mantener el estado de un repositorio completo en contexto entre iteraciones.
- Asistencia sobre documentos largos: análisis, resumen y preguntas sobre bases de documentación o contratos de decenas de miles de tokens, aprovechando el contexto extendido y las capas de atención local/global.
- Comprensión de imágenes en flujos internos: transcripción y análisis de capturas, diagramas o páginas escaneadas mediante el codificador ViT-G/14 con hasta 4.096 tokens visuales por imagen.
- Análisis de vídeo de corta duración: extracción de información de fragmentos de vídeo en tareas de supervisión o clasificación documental, con salida de texto.
- Refactorización y revisión de código: revisión de cambios y generación de parches en pipelines de integración continua locales, usando tool calling para invocar linters, tests o scripts.
- Prototipado de asistentes conversacionales multimodales en producto: integración mediante `mlx-vlm` en aplicaciones de escritorio para Mac, con conversaciones multi-turno sobre imagen y texto.
- Evaluación de cuantización en investigación: comparación de la variante 3-bit frente a 4, 6 y 8 bits con las métricas publicadas (KL media y concordancia top-1) para estudiar el compromiso memoria/fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card publica, en cambio, métricas de fidelidad de la cuantización frente al modelo BF16, medidas en NVIDIA GB10 sobre WikiText-2, chat y texto retenido (fragmentos de 512 tokens):

| Build | Pesos (GB) | KL media | Top-1 medio | Check de 7 prompts | Notas |
|---|---:|---:|---:|---:|---|
| Xylolabs MLX 3-bit | 16,033 | 0,124522 | 87,11% | 7/7 | Este repositorio; menos de 4,5 bpw |
| Xylolabs MLX 4-bit | 19,514 | 0,036091 | 93,13% | 7/7 | |
| Xylolabs MLX 6-bit | 26,478 | 0,004168 | 97,79% | 7/7 | |
| Xylolabs MLX 8-bit | 33,441 | 0,001223 | 98,26% | 7/7 | Evaluado en FP16 por tener escalas FP16 |

Como referencia de rendimiento del modelo base (no de esta cuantización), un informe de usuario en llamaperf indica 74,7 tok/s con Muse Glimmer 30B en BF16 sobre una RTX PRO 6000 Blackwell con vLLM y la cabeza MTP propia.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 16,1 GB en disco; la model card recomienda Apple Silicon con 24 GB o más de memoria unificada para esta build de menos de 4,5 bpw.
- GPU Apple Silicon: chip M-series con 24 GB o más de memoria unificada (requisito de librería MLX).
- GPU NVIDIA: no es el objetivo de esta variante; la medición de precisión se realizó en NVIDIA GB10, pero el despliegue de la cuantización MLX está pensado para MLX.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon de 24 GB o más; no aplica a GPU NVIDIA de consumo para esta build MLX.
- Opciones de despliegue: `mlx-vlm` (imagen/texto) y `mlx-lm`; el modelo base BF16 tiene soporte en vLLM con cabeza MTP.
- Latencia y throughput: no disponible para esta variante MLX-3bit. Referencia del modelo BF16 en vLLM sobre RTX PRO 6000 Blackwell: 74,7 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MLX-3bit (esta ficha) | ~29,6B denso | 1M+ tokens | KL media 0,124522; top-1 87,11% frente a BF16 | Apache-2.0 | Hugging Face, librería MLX |
| Muse-Glimmer-1.5-30B-MLX-4bit | ~29,6B denso | 1M+ tokens | KL media 0,036091; top-1 93,13% | Apache-2.0 | Hugging Face, librería MLX |
| Muse-Glimmer-1.5-30B-MLX-8bit | ~29,6B denso | 1M+ tokens | KL media 0,001223; top-1 98,26% | Apache-2.0 | Hugging Face, librería MLX |
| Muse-Glimmer-1.5-30B (BF16, base) | ~29,6B denso | 1M+ tokens | Referencia de fidelidad | Apache-2.0 | Hugging Face, BF16 |

No se dispone de datos de modelos de otros fabricantes para comparar en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3 bits introduce una pérdida notable de fidelidad: KL media de 0,124522 y concordancia top-1 del 87,11% frente al 93,13% del 4-bit o el 98,26% del 8-bit. Para tareas sensibles a la precisión, como programación compleja o razonamiento largo, puede ser preferible la build de 4 bits o superior.
- La ficha del repositorio advierte de que se trata de una build para entornos con memoria limitada (menos de 4,5 bpw), no una build de máxima precisión.
- Solo se ha validado y documentado para MLX y Apple Silicon; no hay garantías de funcionamiento ni de precisión en otros motores (vLLM, llama.cpp, Ollama, TGI).
- No se especifican idiomas soportados en la información disponible; la calidad multilingüe no puede garantizarse sin validación.
- Riesgo de alucinación: no cuantificado en la información disponible; es un riesgo inherente a modelos de lenguaje de este tipo.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Aunque la licencia del modelo base es Apache-2.0, el repositorio incluye un `USAGE_POLICY.md` y una nota de licencia adicional (Copyright 2026 Jiyong Youn / Xylolabs Inc.) que deben revisarse antes de uso comercial.
- La cuenta de parámetros del repositorio no está verificada; no se debe inferir el tamaño del modelo a partir del recuento de parámetros de Hugging Face.
- El modelo base todavía carece de soporte nativo en los motores upstream según la guía de inicio de la model card; la ejecución depende de `mlx-vlm` y `mlx-lm` y de las guías de inicio temporal.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-3bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guía de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Build MLX 4-bit: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-4bit
- Build MLX 6-bit: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-6bit
- Build MLX 8-bit: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-8bit
- Repositorio de código: https://github.com/Neywa-Labs/mlx-vlm
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/muse-glimmer-1.5-30b-mlx-3bit/
- Paper del codificador de percepción: https://arxiv.org/abs/2504.13181
- Segundo paper citado (arXiv:2609.19969): no disponible como URL verificada en la información proporcionada
- Informe de rendimiento en RTX PRO 6000 Blackwell: https://llamaperf.com/gpu/rtx-pro-6000-blackwell
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
