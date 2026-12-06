# Wolkyen/Neptun3-One

## Resumen

Neptun3 One es un modelo de lenguaje compacto de aproximadamente 350 millones de parámetros desarrollado por Wolkyen, distribuido en formato GGUF a través de Hugging Face. Está construido sobre la arquitectura `Lfm2ForCausalLM`, un diseño híbrido de 16 capas que intercala bloques de convolución corta con bloques de atención con query agrupadas (GQA), lo que reduce el crecimiento de la caché KV y acelera el prefill en CPU y GPU. Su ventana de contexto nativa alcanza los 128.000 tokens, un valor poco habitual en modelos de este tamaño.

El modelo se orienta explícitamente a despliegues en dispositivos de borde, inferencia en CPU y escenarios de latencia ultrabaja, con un espectro completo de cuantizaciones GGUF que van desde BF16/FP16 hasta IQ2_XS, incluyendo variantes IQ calibradas con una importance matrix real derivada de WikiText-2. Incorpora soporte nativo de tool calling mediante formato ChatML con etiquetas específicas para listas de herramientas y respuestas de herramientas.

Su relevancia actual reside en la combinación de tamaño reducido, contexto muy largo y cuantizaciones agresivas que permiten ejecutarlo en menos de 400 MB de RAM o VRAM, lo que lo sitúa en la categoría de modelos de borde para asistentes locales, clasificación de texto y automatización ligera donde no es viable desplegar modelos de miles de millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Lfm2ForCausalLM` híbrida: 16 capas (10 de convolución corta + 6 de atención completa), GQA con 16 cabezas de query y 8 de KV, hidden size 1024, FFN 6656 (SwiGLU), embeddings atados |
| Parametros totales | 354.483.968 (~350M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (`max_position_embeddings: 128000`, `rope_theta: 1.000.000`) |
| Tipos de cuantizacion | BF16, FP16, Q8_0, Q4_K_M, Q4_0, IQ3_M, IQ3_XS, IQ3_XXS, IQ2_M, IQ2_XS (las IQ calibradas con imatrix real de WikiText-2) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería `gguf`); repositorio de 3,3 GB con múltiples variantes |

## Arquitectura y entrenamiento

La arquitectura `Lfm2ForCausalLM` combina bloques de convolución corta con bloques de atención completa en una proporción de 10 a 6 sobre 16 capas totales. Esta intercalación reduce el coste computacional del prefill y limita el crecimiento de la caché KV, que con solo 8 cabezas KV y 1024 de dimensión oculta resulta especialmente compacta. El vocabulario es de 65.536 tokens con embeddings atados, y la atención usa RoPE con `theta` de 1.000.000, lo que habilita la ventana de 128.000 tokens. El modelo se distribuye con cuantizaciones calibradas mediante una importance matrix real generada a partir de la variante FP16 del propio modelo sobre WikiText-2.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF, DPO o ajuste por instrucciones. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal más allá del diseño híbrido conv/attention. Toda esa información debe considerarse no disponible.

## Capacidades

- Generación de texto conversacional en inglés con formato ChatML (`<|im_start|>` / `<|im_end|>`).
- Soporte nativo de tool calling mediante las etiquetas `<|tool_list_start|>` y `<|tool_response_start|>`.
- Instrucciones de un solo turno y conversaciones multi-turno dentro de la ventana de contexto.
- Manejo de contexto largo de hasta 128.000 tokens (con el coste de memoria asociado según la cuantización y la longitud real).
- Razonamiento básico y respuesta a preguntas generales, con limitaciones propias de su escala.
- Ejecución en CPU, ARM y GPU de gama baja gracias a las cuantizaciones de 2 y 3 bits.
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni modo de razonamiento extendido.

## Casos de uso

- Asistentes locales en dispositivos de borde: con la variante IQ3_XS (~176 MB) el modelo cabe en routers, Raspberry Pi o mini-PC con 360 MB de RAM, permitiendo un asistente conversacional sin conexión y con latencia baja.
- Clasificación y enrutado de texto en pipelines: su tamaño permite ejecutarlo como primer filtro para categorizar tickets, correos o consultas antes de derivar a un modelo mayor, reduciendo coste por petición.
- Tool calling en agentes ligeros: el soporte nativo de ChatML con etiquetas de herramientas permite integrarlo en flujos de automatización que invocan APIs sencillas (clima, calendario, consultas a bases de datos) en entornos con recursos limitados.
- Autocompletado y generación en editores o IDEs locales: la variante Q4_0 decodifica rápido en CPU sin aceleración IQ, adecuada para sugerencias de texto en tiempo real en máquinas sin GPU dedicada.
- Procesamiento de documentos largos con contexto de 128k: resumen o extracción de entidades en contratos o informes extensos usando la variante Q8_0 (~379 MB) con caché KV en q8_0 para mantener el uso de memoria por debajo de 800 MB a 8k de contexto.
- Servidor compatible con OpenAI para pruebas y prototipado: `llama-server` con `--jinja` expone una API compatible con OpenAI, útil para validar integraciones antes de migrar a modelos mayores en producción.
- Moderación y filtrado de contenido en el borde: etiquetas como `safety` en el repositorio sugieren uso para clasificación rápida de texto en dispositivos sin backend centralizado.

## Benchmarks y rendimiento

La model card incluye únicamente un benchmark de velocidad de contexto de 16k medido en una NVIDIA GeForce RTX 3060 de 12 GB, pero el contenido de esa sección está truncado en la información disponible, por lo que no se pueden reproducir las cifras.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM mínima según cuantización (contexto 2k / 8k):
  - BF16 y FP16: ~900 MB / ~1,1 GB.
  - Q8_0: ~600 MB / ~800 MB.
  - Q4_K_M: ~420 MB / ~620 MB (recomendado por el autor como equilibrio calidad/tamaño).
  - Q4_0: ~400 MB / ~600 MB (el más rápido en CPU sin aceleración IQ).
  - IQ3_M: ~380 MB / ~580 MB.
  - IQ3_XS: ~360 MB / ~560 MB (recomendado como ultracompacto).
  - IQ3_XXS: ~350 MB / ~550 MB.
  - IQ2_M: ~330 MB / ~530 MB.
  - IQ2_XS: ~320 MB / ~520 MB (pérdida de calidad notable).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; el autor midió velocidad en una RTX 3060 de 12 GB. Cabe sobradamente en GTX 1650, RTX 3050, RTX 4060 y similares, así como en iGPU con memoria compartida.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer de los últimos años, e incluso en CPU y dispositivos ARM.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y por extensión cualquier frontend compatible con GGUF (Ollama, LM Studio, text-generation-webui). El servidor de llama.cpp expone API compatible con OpenAI con `--jinja`.
- Latencia y throughput: no se han publicado cifras concretas en la información disponible más allá de la referencia al benchmark de 16k en RTX 3060, cuyo contenido no está accesible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Neptun3 One | ~350M | 128.000 | Apache-2.0 | GGUF | Híbrido conv/atención, tool calling nativo, cuantizaciones IQ con imatrix |
| Qwen2.5-0.5B | ~500M | 32.768 | Apache-2.0 | safetensors, GGUF | Mayor tamaño, contexto menor, sin arquitectura híbrida |
| SmolLM2-360M | ~360M | 8.192 | Apache-2.0 | safetensors, GGUF | Tamaño comparable, contexto muy inferior |
| Llama-3.2-1B | ~1.200M | 128.000 | Llama 3.2 Community | safetensors, GGUF | Mayor calidad esperada, requiere más memoria y licencia con restricciones |

La comparación se basa en características públicas de cada familia; no se dispone de benchmarks de calidad del modelo en la información proporcionada, por lo que no se puede establecer una comparación de rendimiento objetiva.

## Limitaciones y advertencias

- Con ~350M de parámetros, el modelo puede fallar en razonamiento multi-paso, matemáticas avanzadas, recuperación de hechos poco frecuentes y tareas de horizonte largo, tal como advierte el propio autor.
- Las cuantizaciones de 2 y 3 bits (IQ3_XXS, IQ2_M, IQ2_XS) degradan de forma significativa la coherencia y la precisión factual; conviene verificar las salidas cuando la exactitud es crítica.
- Solo soporta inglés según la model card; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación inherente a su escala, especialmente en preguntas factuales y en contextos largos donde la información relevante queda diluida.
- No se documentan sesgos específicos ni la composición del dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantías sobre el comportamiento en producción.
- El contexto de 128k es nominal; el rendimiento real en ventanas muy largas no está validado con benchmarks publicados.
- El modelo tiene muy poca tracción en Hugging Face (241 descargas, 1 like en el momento de la consulta), lo que implica escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Wolkyen/Neptun3-One
- Sitio web del autor: https://wolkyen.grok.me
- Repositorio de llama.cpp (runtime recomendado): https://github.com/ggerganov/llama.cpp
