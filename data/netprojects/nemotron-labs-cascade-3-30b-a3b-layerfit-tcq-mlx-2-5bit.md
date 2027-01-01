# netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-2.5bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-2.5bit es una cuantización de 2,5 bits (efectivos ~2,4 bits por peso) del modelo Nemotron-Labs-Cascade-3-30B-A3B de NVIDIA, publicada por el usuario netprojects para su ejecución en Macs con Apple Silicon mediante MLX. El modelo base es un mixture-of-experts (MoE) de 30.000 millones de parámetros totales con unos 3.000 millones activos por token, diseñado por NVIDIA para programación agéntica, uso de herramientas (tool calling) y razonamiento, con una ventana de contexto de 1 millón de tokens.

El build emplea una técnica propia denominada LayerFit TCQ (trellis-coded quantization), que codifica los pesos de cada experto de forma conjunta a lo largo de una estructura de trellis, en lugar de cuantizarlos uno a uno. El resultado es un repositorio de 11,5 GB (11,4 GB de descarga) que, según el autor, conserva mejor la fidelidad respecto a los pesos BF16 originales que un build previo de 2 bits de tamaño similar. Requiere el decodificador personalizado incluido en el repositorio (`cascade_trellis.py`) y, por tanto, `trust_remote_code` en mlx-lm, o bien el paquete mlx-tcq.

Es relevante ahora porque permite ejecutar un MoE de 30B con contexto de 1M en hardware consumer de Apple Silicon con una huella de unos 11,4 GB y un rendimiento reportado de ~140 tokens/s en generación y ~3.500 tokens/s en prefill de 4.096 tokens sobre un MacBook Pro M5 Max (128 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida con capas Mamba y atención (familia `nemotron_h`); 128 expertos en cada una de las 23 capas de expertos |
| Parametros totales | 30B (modelo base); recuento de parámetros del build sin verificar |
| Parametros activos | ~3B por token (A3B) |
| Longitud de contexto | 1M tokens (heredada del modelo base) |
| Tipos de cuantizacion | 2,5 bits LayerFit TCQ (~2,4 bits por peso efectivos) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiqueta `license: other`) |
| Formato de pesos | safetensors (MLX), con código personalizado (`custom_code`) |

## Arquitectura y entrenamiento

El modelo base Cascade 3 es un transformer con mezcla de expertos (MoE) que integra capas Mamba y atención dentro de la arquitectura `nemotron_h`: 23 capas de expertos con 128 expertos por capa y unos 3B parámetros activos de 30B totales. NVIDIA lo concibió para cargas agénticas de programación, tool use y razonamiento, con un límite de contexto de 1M tokens. La model card no detalla el número de tokens de entrenamiento ni la composición del dataset, por lo que esos datos no están disponibles.

Esta versión es una cuantización de los pesos BF16 de NVIDIA (revisión `69f8b672`). LayerFit aplica trellis-coded quantization (TCQ): los pesos de cada experto se codifican de forma conjunta sobre un trellis, ajustado sobre el texto que realmente llega enrutado a ese experto, a ~2,4 bits por peso. El decodificador (`cascade_trellis.py`) descomprime en la GPU solo los expertos que cada prompt necesita. El autor recomienda `temperature=1.0` y `top_p=0.95`, y señala que el modo thinking está activado por defecto (la respuesta comienza con razonamiento que termina en etiqueta think; puede desactivarse con `enable_thinking=False`).

## Capacidades

- Generación de texto conversacional en inglés (idiomas adicionales no documentados).
- Razonamiento con modo thinking activado por defecto (etiquetas think).
- Generación de código y matemáticas (verificado en la model card con GSM8K).
- Tool calling / function calling, incluido en servidor compatible con OpenAI.
- Razonamiento multi-paso y flujos agénticos (objetivo de diseño declarado por NVIDIA para el modelo base).
- Contexto largo de hasta 1M tokens.
- Integración en pipelines de MLX (`mlx-tcq`, `mlx-lm`, oMLX).

## Casos de uso

- Asistente de programación local en Mac: ejecutar un MoE de 30B cuantizado a 11,4 GB permite autocompletar, revisar y escribir código en local sin GPU NVIDIA, con ~140 tokens/s reportados en un M5 Max.
- Agente de tool calling en entorno de escritorio: la arquitectura MoE activa solo ~3B parámetros por token, e incluye soporte de tool calls y servidor compatible con OpenAI vía `mlx_lm.server`, útil para orquestar herramientas locales.
- Análisis de documentación técnica extensa: con contexto de hasta 1M tokens puede procesar manuales o repositorios completo en una única ventana, y la model card reporta 86,8 % de coincidencia en el siguiente token sobre documentos técnicos.
- Razonamiento matemático asistido (GSM8K): sirve para resolver problemas aritméticos escolares, con 47/50 aciertos en 50 preguntas y 187/200 en el conjunto ampliado.
- Prototipado de asistentes conversacionales en español/inglés para investigación: permite evaluar la calidad de Cascade 3 antes de invertir en infraestructura GPU, usando el servidor HTTP compatible con OpenAI.
- Educación y demostraciones en Apple Silicon: su tamaño cabe en un MacBook Pro M5 Max (128 GB), lo que lo hace adecuado para docencia o demos sin servidor dedicado.

## Benchmarks y rendimiento

| Metric | Valor | Comparación |
|---|---|---|
| Coincidencia en siguiente token (respuestas propias, 200 preguntas) | 94,1 % | Builds de 2,5 bits: 93,7 %; 2 bits: 91,2 %; 1,75 bits: 91,8 % |
| Coincidencia en siguiente token (documentos) | 86,8 % | 2 bits: 81,9 %; 1,75 bits: 82,4 % |
| KL en respuestas propias | 0,036 | Menor es mejor; 2,5 bits base: 0,046; 2 bits: 0,090 |
| KL en documentos | 0,114 | 2 bits: 0,221; 1,75 bits: 0,208 |
| GSM8K (50 preguntas) | 47/50 | Igual en todos los builds LayerFit comparados |
| GSM8K (200 preguntas) | 187/200 | No disponible para los otros builds |
| QuantMark (210 textos, benchmarking público) | KL 0,1299 (fidelidad 87,8 %) | Resultado Community, no verificado por QuantMark |

Medidas realizadas por el autor en un MacBook Pro M5 Max (128 GB) entre el 19 y el 21 de diciembre de 2026 contra los pesos BF16 de NVIDIA en MLX. El benchmark QuantMark se ejecutó el 31 de diciembre de 2026.

## Requisitos de hardware

- Descarga del repositorio: 11,5 GB.
- Memoria unificada estimada para inferencia: no disponible como número confirmado; el build tiene 11,4 GB de pesos, por lo que se necesita esa cifra más la caché KV y los buffers de ejecución (para 1M tokens de contexto la caché escala considerablemente).
- GPUs recomendadas: Apple Silicon con suficiente memoria unificada (el autor lo midió en un MacBook Pro M5 Max con 128 GB). No se han documentado requisitos mínimos ni tiempos en Macs de menos memoria.
- Opciones de despliegue: `mlx-tcq` (cliente y servidor OpenAI-compatible), `mlx-lm` con `--trust-remote-code`, oMLX (activando Trust Remote Code).
- Latencia y throughput estimados: ~140 tokens/s en generación y ~3.500 tokens/s en prefill de un prompt de 4.096 tokens, en un MacBook Pro M5 Max.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento relativo |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-2.5bit (este) | 30B MoE (~3B activos) | 1M | openmdw-1.1 | MLX (Apple Silicon) | 94,1 % coincidencia; KL 0,036 |
| Mismo modelo, LayerFit 2 bits | 30B MoE (~3B activos) | 1M | openmdw-1.1 | MLX | 91,2 % coincidencia; KL 0,090 |
| Mismo modelo, LayerFit 2,5 bits (sin TCQ) | 30B MoE (~3B activos) | 1M | openmdw-1.1 | MLX | 93,7 % coincidencia; KL 0,046 |
| Mismo modelo, GGUF (para NVIDIA/AMD, Ollama, llama.cpp) | 30B MoE (~3B activos) | 1M | openmdw-1.1 | GGUF | No disponible |

## Limitaciones y advertencias

- Es una cuantización agresiva (2,5 bits): las métricas del autor muestran pérdida de fidelidad respecto al BF16 (coincidencia 86,8 % en documentos técnicos).
- Requiere código personalizado (`cascade_trellis.py`): sin `trust_remote_code=True` (mlx-lm) o mlx-tcq no carga.
- El build está orientado exclusivamente a Apple Silicon (MLX); para NVIDIA/AMD u Ollama/llama.cpp hay que usar los GGUF del autor.
- Idiomas soportados no documentados; la model card solo muestra ejemplos y evaluaciones en inglés.
- No se conocen sesgos concretos más allá de los del modelo base; no hay evaluación publicada de alucinación más allá de los benchmarks de fidelidad.
- Licencia openmdw-1.1: hay que revisar los términos exactos del modelo base antes de uso comercial.
- El resultado en QuantMark es "Community" y no está verificado oficialmente.
- El modo thinking está activado por defecto; hay que desactivarlo expresamente si no se desea.
- El recuento de parámetros del repositorio no está verificado; no se debe inferir tamaño de pesos o VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-2.5bit
- Modelo base NVIDIA: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Explicación de LayerFit TCQ: https://github.com/internet-projects/layerfit#layerfit-tcq-175-to-4-bits
- Paquete mlx-tcq: https://github.com/internet-projects/mlx-tcq
- GGUF del mismo modelo: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Construcción 3-bit LayerFit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-3bit
- Construcción 2,5-bit LayerFit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2.5bit
- Construcción 2-bit LayerFit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2bit
- Construcción 1,75-bit LayerFit TCQ: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-1.75bit
- QuantMark: https://kindlingai.github.io/quantmark/models/cascade3-30b/
- oMLX: https://github.com/jundot/omlx
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
