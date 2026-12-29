# netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-4bit

## Resumen
`gemma-4-31B-it-LayerFit-TCQ-MLX-4bit` es una compilación cuantizada a 4 bits del modelo multimodal denso `google/gemma-4-31B-it`, publicado por el usuario netprojects para su ejecución en Apple Silicon mediante MLX-VLM. El modelo base, desarrollado por Google DeepMind, tiene 31.000 millones de parámetros y resuelve tareas de generación de texto, razonamiento, codificación y comprensión de imágenes, incluyendo llamadas a herramientas.

La compilación aplica cuantización con códigos de trellis (TCQ, del trabajo QTIP, arXiv:2406.11235) en todas las capas del lenguaje a 4 bits por peso, con ajuste de escalas sobre las respuestas del modelo original (método LayerFit). El repositorio ocupa 16,7 GB, de los cuales 15,5 GB corresponden al modelo de texto. El modelo está pensado para Macs con chip Apple Silicon y al menos 32 GB de memoria unificada.

Es relevante porque muestra una alternativa de cuantización más fiel que el redondeo uniforme clásico para modelos multimodales grandes: la tarjeta reporta una tasa de coincidencia del siguiente token del 96,5% y una KL de 0,026 sobre las respuestas propias del modelo BF16, con un decodificador personalizado que debe cargarse con `trust_remote_code`.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto e imagen) de Gemma 4, adaptado a MLX |
| Parámetros totales | 31B (modelo base); recuento no verificado en el repositorio |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit LayerFit TCQ en capas de lenguaje y embeddings; torre de visión en bfloat16 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | safetensors con decodificador propio en `gemma_trellis.py` (MLX) |

## Arquitectura y entrenamiento
El modelo base `gemma-4-31B-it` es un transformer denso multimodal de 31B de Google DeepMind que procesa texto e imágenes y produce texto. Esta compilación conserva la torre de visión en bfloat16 y cuantiza las capas de lenguaje a 4 bits mediante TCQ: en lugar de codificar cada peso de forma independiente por redondeo, los pesos de cada capa se codifican conjuntamente como una ruta por una tabla de trellis, de modo que el mismo número de bits describe los pesos con mayor precisión. La idea procede del artículo QTIP (arXiv:2406.11235).

El proceso parte de la revisión `842da379` de los pesos de Google. Tras la codificación TCQ a 4 bits por peso, se ajustan las escalas finas contra las respuestas del modelo original (LayerFit, basado en DWQ de mlx-lm), y se aplica un peso extra al token de inicio cuando se cuantizan las matrices de clave y valor de atención. Los embeddings y la cabeza de salida están también a 4 bits. El decodificador descomprime los pesos dentro de la multiplicación en la GPU. La receta detallada está en `layerfit-recipe.json`. No se indica en la información disponible el número de tokens de entrenamiento ni si hubo RLHF o DPO en el modelo base.

## Capacidades
- Generación de texto, razonamiento, codificación y matemáticas heredadas del modelo base.
- Comprensión de imágenes y entrada multimodal (pipeline `image-text-to-text`).
- Llamada a herramientas y funciones (tool calling), según la tarjeta.
- Conversación multi-turno con plantilla de chat de Gemma.
- Modo de razonamiento ("thinking mode") disponible en el modelo base, según la tarjeta original.
- Capacidades multilingües: no detalladas en la información disponible.
- Decodificación con cuantización TCQ integrada en MLX-VLM y oMLX.

## Casos de uso
- **Asistente local en Mac para programación**: se puede integrar en MLX-VLM para generar funciones y explicar código sin conexión, con 24-27 tokens/s de generación en un M5 Max.
- **Procesamiento de documentos con imágenes**: al admitir entrada de imagen, sirve para extraer información de capturas, tablas o diagramas dentro de un flujo de trabajo local en macOS.
- **Agentes con tool calling**: el soporte de llamadas a herramientas permite construir flujos de agente de varios pasos que consulten APIs locales o scripts en una máquina Apple Silicon.
- **Análisis de texto y código en lote**: con 385-640 tokens de prompt por segundo, es adecuado para resumir o clasificar documentos extensos en local sin coste de API.
- **Evaluación de cuantizaciones**: al incluir receta (`layerfit-recipe.json`) y cifras de fidelidad, sirve como referencia para investigadores que comparen métodos de cuantización en modelos multimodales.
- **Servidor compatible con OpenAI**: el modo `mlx_vlm server` o la API de oMLX (`/v1`) permiten conectar el modelo a clientes que hablan el protocolo OpenAI en una red local.
- **Razonamiento matemático verificado**: el modelo obtiene 194/200 en GSM8K con decodificación greedy según las pruebas del autor, útil para prototipos de resolución de problemas paso a paso.

## Benchmarks y rendimiento

Datos publicados por el autor (medidos en un MacBook Pro M5 Max, 128 GB, diciembre de 2026, frente a la versión BF16 de Google en MLX):

| Métrica | Valor |
|---|---|
| Coincidencia del siguiente token, respuestas propias (4.955 tokens) | 96,5% |
| KL, respuestas propias | 0,026 |
| Coincidencia del siguiente token, documentos (16.409 posiciones) | 85,3% |
| KL, documentos | 0,234 |
| GSM8K (200 preguntas, greedy) | 194/200 |
| QuantMark (210 filas públicas) | KL 0,034, fidelidad 96,7% |
| Velocidad de generación | 24-27 tokens/s |
| Velocidad de lectura de prompt | 385-640 tokens/s |
| Memoria pico | 17,1 GB (prompt de 64 tokens); 20,6 GB (prompt de 4.096 tokens) |

Comparación con otras compilaciones del mismo autor:

| Compilación | Tamaño | Coincidencia (propias) | KL (propias) | KL (documentos) | GSM8K | Memoria pico |
|---|---|---|---|---|---|---|
| 4-bit LayerFit TCQ (esta) | 16,6 GB | 96,5% | 0,026 | 0,234 | 194/200 | 18,7 GB |
| 3-bit LayerFit TCQ | 13,0 GB | 93,4% | 0,101 | 0,391 | 194/200 | 15,1 GB |
| 2,5-bit LayerFit TCQ | 11,1 GB | 90,2% | 0,216 | 0,582 | 194/200 | 13,3 GB |
| 2,5-bit LayerFit | 14,1 GB | 88,4% | 0,289 | 1,087 | 194/200 | 16,1 GB |
| 4-bit LayerFit (sin TCQ) | 18,4 GB | no disponible | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware
- **Memoria**: la tarjeta recomienda un Mac con Apple Silicon y 32 GB o más de memoria unificada; 24 GB es "ajustado". La memoria pico medida fue de 18,7 GB en las pruebas del autor.
- **GPU recomendadas**: chips Apple Silicon (M-series). Solo se ha probado explícitamente en MacBook Pro M5 Max de 128 GB.
- **GPU consumer NVIDIA/AMD**: no se indica compatibilidad; el decodificador TCQ es específico de MLX y no funciona en LM Studio, Ollama ni llama.cpp.
- **Opciones de despliegue**: MLX-VLM (`mlx-vlm>=0.8.6`) con `--trust-remote-code`; servidor compatible con OpenAI de MLX-VLM; oMLX con Trust Remote Code activado; para LM Studio se sugiere la variante 4-bit LayerFit sin TCQ.
- **Latencia y throughput**: 24-27 tokens/s de generación y 385-640 tokens/s de lectura de prompt en M5 Max.
- **Formato de cómputo**: decodificación TCQ descomprimida en GPU dentro de la multiplicación; torre de visión en bfloat16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 4-bit LayerFit TCQ (esta) | 31B denso | no disponible | KL 0,026 (propias); GSM8K 194/200 | Apache 2.0 | Hugging Face, MLX-VLM, oMLX |
| 3-bit LayerFit TCQ | 31B denso | no disponible | KL 0,101 (propias); GSM8K 194/200 | Apache 2.0 | Hugging Face, MLX-VLM, oMLX |
| 2,5-bit LayerFit TCQ | 31B denso | no disponible | KL 0,216 (propias); GSM8K 194/200 | Apache 2.0 | Hugging Face, MLX-VLM, oMLX |
| 4-bit LayerFit (sin TCQ) | 31B denso | no disponible | no disponible | Apache 2.0 | Hugging Face, cualquier app MLX compatible con Gemma 4 |
| `google/gemma-4-31B-it` (BF16) | 31B denso | no disponible | referencia de fidelidad | Apache 2.0 con enlace a licencia Gemma 4 | Hugging Face |

No se dispone de datos de otros modelos multimodales de 30B comparables en la información proporcionada.

## Limitaciones y advertencias
- **Compatibilidad restringida**: solo se ejecuta en MLX-VLM y oMLX con `trust_remote_code`. No funciona en LM Studio, Ollama ni llama.cpp. Requiere activar la ejecución de código remoto (`gemma_trellis.py`).
- **Higiene de código**: el decodificador propio es código personalizado no evaluado por el equipo de Hugging Face; auditar antes de uso en entornos de producción.
- **Idiomas**: no se detallan los idiomas soportados; la了小 model card no incluye esta información.
- **Sesgos y alucinaciones**: no se documentan sesgos específicos en la información disponible; como todo modelo generativo, existe riesgo de alucinación, mayor con cuantización agresiva (KL 0,234 en documentos frente a 0,026 en respuestas propias).
- **Restricciones de licencia**: la licencia es Apache 2.0 pero apunta a la licencia de Gemma 4, que puede imponer condiciones adicionales de uso; revisar antes de uso comercial.
- **Memoria**: 24 GB de memoria unificada es el mínimo justo; con prompts largos la memoria pico medida llega a 20,6 GB, lo que puede provocar swap.
- **Recuento de parámetros**: el tamaño de 31B corresponde al modelo base, no verificado sobre los pesos del repositorio; no inferir VRAM a partir de él.
- **Recencia**: compilación creada el 29 de diciembre de 2026, sin validación independiente más allá de QuantMark (no publicada en el tablero).
- **Velocidad**: 24-27 tokens/s es inferior a lo que ofrecen GPU NVIDIA con vLLM para modelos de tamaño equivalente.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Artículo QTIP (TCQ): https://arxiv.org/abs/2406.11235
- Herramienta Sushi: https://github.com/beamivalice/sushi
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- oMLX: https://github.com/jundot/omlx
- MLX-LM: https://github.com/ml-explore/mlx-lm
- QuantMark: https://kindlingai.github.io/quantmark/models/gemma4-31b/
- Variante 3-bit TCQ: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-3bit
- Variante 2,5-bit TCQ: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-2.5bit
- Variante 2,5-bit LayerFit: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-2.5bit
- Variante 4-bit LayerFit: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-4bit
