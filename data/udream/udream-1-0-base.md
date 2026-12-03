# UDream/UDream-1.0-Base

## Resumen

UDream 1.0 Base es un modelo de lenguaje de tipo base (pretrained, sin ajuste conversacional) desarrollado por UDream, un proyecto independiente centrado en modelos de código abierto para el ucraniano. Se trata de un transformer decoder-only con arquitectura de mezcla de expertos dispersa (sparse MoE) entrenado desde cero ("from-scratch") sobre 63,73 mil millones de tokens, con una ventana de contexto de 32.768 tokens y un tokenizador propio de 64.128 entradas. El modelo totaliza 4.201,5 millones de parámetros, de los cuales aproximadamente 1,50 mil millones están activos por token, lo que lo sitúa en la categoría de modelos compactos de alto rendimiento por parámetro activo.

Su relevancia radica en dos factores: por un lado, es un modelo "Ukrainian-first" que prioriza el ucraniano y cinco idiomas adicionales (inglés, ruso, polaco, checo y bielorruso), con una compresión de bytes por token notablemente alta para el ucraniano (7,40-7,81 B/token, frente a 5,17-5,65 de Gemma-4 o Qwen3.5). Por otro, demuestra que es posible entrenar un MoE de 4B parámetros en una única estación de trabajo con 2× NVIDIA RTX 5090, lo que reduce drásticamente la barrera de entrada para investigación en lenguas de bajos recursos.

La arquitectura combina atención híbrida 5:1 (capas locales de ventana deslizante con RoPE y capas globales sin posición, NoPE), 32 expertos enrutados con top-6 más un experto compartido siempre activo, y un subsistema de condicionamiento hormonal de 8 dimensiones orientado a la futura versión conversacional. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only Sparse MoE Transformer (`UDreamForCausalLM`), híbrida SWA+NoPE 5:1 |
| Parametros totales | 4.201.540.616 (4,20B; backbone 4,14B) |
| Parametros activos | 1,50B completos (1,44B backbone; 1,31B sin embeddings) |
| Longitud de contexto | 32.768 tokens (puente de contexto largo de 32k) |
| Tipos de cuantizacion | no disponible (solo se documenta bf16 en la model card) |
| Idiomas soportados | ucraniano (uk), inglés (en), ruso (ru), polaco (pl), checo (cs), bielorruso (be) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 8,4 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con 26 capas y `d_model=2048`. Cuatro capas son densas (índices 0, 1, 24 y 25, con `d_ff=5632`) y las 22 restantes son capas MoE con 32 expertos enrutados (`d_ff=768`, `top_k=6`) más un experto compartido siempre activo (`d_ff=2048`), en configuración "dropless" (sin descarte de tokens). La atención es híbrida en proporción 5:1: 22 capas locales con ventana deslizante de 512 tokens y RoPE de base 10k, y 4 capas globales sin codificación posicional (NoPE) en los índices 5, 11, 17 y 23. Usa GQA con 16 cabezas de consulta y 4 de clave/valor (`head_dim=128`) y QK-RMSNorm. El caché KV en bf16 a 32k ocupa 278 MB.

El entrenamiento se realizó desde cero sobre 63,73 mil millones de tokens de corpus públicos de web, noticias y wiki, más un puente de contexto largo de 32,8 millones de tokens para extender la ventana hasta 32k. Los documentos se prefijan con etiquetas `<doc><lang:xx>` y no se usa `<bos>`. El tokenizador `udream-64k` es ByteLevel BPE con 64.128 entradas e incluye normalización integrada de siete variantes del apóstrofo ucraniano. La model card indica que la alineación conversacional (DPO on-policy) está en curso y se publicará por separado como `UDream-1.0-Chat`. No se documentan detalles sobre RLHF, DPO aplicado a esta versión base ni composición exacta del dataset más allá de las categorías mencionadas.

## Capacidades

- Generación de texto autoregresiva en ucraniano, inglés, ruso, polaco, checo y bielorruso, con especial énfasis en ucraniano.
- Modelado de lenguaje base: no está ajustado para instrucciones ni diálogo; requiere prompts de continuación de documento con prefijo `<doc><lang:xx>`.
- Compresión de tokens eficiente para ucraniano (7,40-7,81 B/token), lo que reduce coste de inferencia en esa lengua.
- Recuperación de contexto largo: 100% de recall en la prueba NIAH en texto plano ucraniano entre 4k y 28,7k tokens.
- Capacidad de retención de conocimiento in-domain (Meme Probe v1: 60,2% de acierto sobre 259 hechos del subcorpus de memes de preentrenamiento).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo "thinking".
- Capacidades multilingües limitadas a los seis idiomas listados; no se declara soporte de otros.
- Subsistema de condicionamiento 8D (hormonal) presente en la arquitectura pero orientado a la futura versión Chat; su uso en Base no está documentado.

## Casos de uso

- Investigación en lenguas de bajos recursos: servir como base preentrenada para fine-tuning en ucraniano y lenguas eslavas orientales, aprovechando su tokenizador específico y su alta compresión de bytes para reducir coste de entrenamiento posterior.
- Modelado de lenguaje y evaluación lingüística: medir perplejidad, compresión y cobertura léxica en corpus ucranianos, con un modelo de referencia reproducible entrenado en hardware de consumo.
- Generación de texto ucraniano en dominios web, noticias y enciclopédico: continuar documentos con prefijo `<doc><lang:uk>` para tareas de aumento de datos o generación de borradores periodísticos.
- Recuperación aumentada con contexto largo: procesar documentos de hasta 32k tokens en ucraniano con recall verificado en NIAH, útil para resumen extractivo o respuesta a preguntas sobre corpus largos (previa adaptación).
- Base para ajuste supervisado (SFT) en tareas específicas: al ser un checkpoint base con licencia Apache 2.0, puede adaptarse a clasificación, extracción de entidades o generación controlada en los seis idiomas soportados.
- Despliegue en hardware de consumo: con 4,2B parámetros totales y 1,5B activos, es viable en GPUs consumer (RTX 4090/5090) para experimentación e inferencia en bf16, facilitando prototipado sin infraestructura de datacenter.
- Estudio de arquitecturas MoE eficientes: referencia reproducible de un MoE con atención híbrida SWA+NoPE entrenado en 2× RTX 5090, útil para comparar estrategias de enrutamiento y atención en modelos pequeños.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados en la misma RTX 5090 en bf16 con `<bos>` verificado y padding a la derecha:

| Modelo | Params (M) | B/tok (Bel/News) | News BPB ↓ | Belebele-uk (Clz/0s/5s) | ZNO-uk (0s/5s) | G-MMLU CS (Clz/0s/5s) | Meme Facts (259) | Catch BPB ↓ (90) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **UDream 1.0 Base** | 4.201,5 | **7,46 / 7,81** | 0,4057 | 33,2 / 24,4 / 22,6 | 22,6 / 20,0 | 24,9 / 23,5 / 24,8 | 60,2% | **0,7841** |
| Gemma-4-E2B Base | 5.104,3 | 5,65 / 5,56 | 0,4114 | 44,2 / 56,1 / 72,0 | 33,8 / 38,9 | 31,9 / 45,2 / 49,1 | 54,0% | 1,0317 |
| Qwen3.5-4B Base | 4.539,3 | 5,17 / 5,14 | 0,4700 | 49,2 / 86,2 / 88,0 | 46,9 / 45,4 | 35,1 / 65,7 / 66,9 | 51,7% | 1,1781 |
| Gemma-4-E4B Base | 7.941,1 | 5,65 / 5,56 | **0,3866** | **50,3 / 80,2 / 86,7** | **50,7 / 50,2** | **35,6 / 57,5 / 64,4** | **68,0%** | 0,9351 |
| MamayLM-12B-v2 (IT) | 12.187,3 | 5,65 / 5,56 | **0,3634** | **60,9 / 89,8 / 91,2** | **63,6 / 63,5** | **47,3 / 70,5 / 73,9** | **74,1%** | 0,8460 |

Fortalezas declaradas: mayor compresión de bytes en ucraniano (+32-52% frente a Gemma-4 y Qwen3.5 con un vocabulario 4× menor), menor BPB en noticias ucranianas no vistas (0,4057) que Gemma-4-E2B (0,4114) y Qwen3.5-4B (0,4700), menor BPB en Catch (0,7841) de los nueve modelos evaluados y 100% de recall en NIAH en texto plano ucraniano entre 4k y 28,7k tokens. Limitaciones declaradas: al ser un modelo especializado de 63,73B tokens (~28B en ucraniano), no está pensado para exámenes académicos formales, razonamiento STEM ni generación de código; Belebele-uk, ZNO-uk y Global-MMLU-uk quedan cerca del azar.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: ~8,4 GB de pesos (4,2B parámetros) más caché KV de 278 MB a 32k tokens, más activaciones; en la práctica, cabe en GPUs con 12-16 GB.
- VRAM en cuantización de 8 bits: ~4,2 GB de pesos; en 4 bits: ~2,1 GB (no documentado oficialmente, estimación a partir del recuento de parámetros).
- GPU recomendadas: RTX 5090 (usada en el entrenamiento), RTX 4090, A100 40/80 GB, H100 80 GB. En consumer, cabe en RTX 3090, 4080, 4090 y 5090.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por la arquitectura híbrida personalizada y los hooks de condicionamiento 8D). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; la arquitectura MoE híbrida con atención personalizada probablemente requiera implementación específica.
- Latencia y throughput: no disponibles en la información proporcionada.
- Entrenamiento: 2× NVIDIA RTX 5090 en una única estación de trabajo.

## Comparativa con modelos similares

| Modelo | Params totales / activos | Contexto | Licencia | Idiomas | Fortaleza principal |
|---|---|---|---|---|---|
| UDream 1.0 Base | 4,20B / 1,50B | 32.768 | Apache 2.0 | uk, en, ru, pl, cs, be | Compresión y BPB en ucraniano; NIAH 100% |
| Qwen3.5-4B Base | 4,54B / no disponible | no disponible | no disponible | multilingüe amplio | Rendimiento general y razonamiento (Belebele 86-88) |
| Gemma-4-E2B Base | 5,10B / no disponible | no disponible | no disponible | multilingüe amplio | Equilibrio tamaño/rendimiento |
| Gemma-4-E4B Base | 7,94B / no disponible | no disponible | no disponible | multilingüe amplio | Mejor BPB en noticias (0,3866) y Meme Facts (68,0%) |
| MamayLM-12B-v2 (IT) | 12,19B / no disponible | no disponible | no disponible | ucraniano | Mejor rendimiento global en ucraniano (IT) |

UDream 1.0 Base se posiciona como el modelo más pequeño de la comparativa con la mejor compresión de bytes en ucraniano, pero queda por detrás en tareas de conocimiento y razonamiento (Belebele-uk, ZNO-uk, G-MMLU) frente a todos los alternativas evaluadas. MamayLM-12B-v2, ya ajustado para instrucciones, obtiene los mejores resultados absolutos en ucraniano a costa de triplicar los parámetros.

## Limitaciones y advertencias

- Es un modelo base: no está ajustado para instrucciones, diálogo ni seguimiento de comandos; requiere prompts de continuación con prefijo `<doc><lang:xx>` y no usa `<bos>`.
- Rendimiento cercano al azar en Belebele-uk, ZNO-uk y Global-MMLU-uk: no es adecuado para exámenes académicos, razonamiento STEM ni generación de código.
- Riesgo de alucinación inherente a un modelo de 63,73B tokens de entrenamiento; no se documentan mitigaciones específicas.
- Sesgos: el corpus es web, noticias y wiki públicos; no se documenta análisis de sesgos ni filtrado. La inclusión de ruso y bielorruso puede introducir sesgos lingüísticos y geopolíticos en el contenido generado.
- Meme Probe v1 mide retención in-domain (los 259 temas y 90 frases aparecen en el subcorpus de memes de preentrenamiento), por lo que no debe interpretarse como conocimiento general.
- El subsistema de condicionamiento 8D ("hormonal") está presente en la arquitectura pero su uso y efectos no están documentados para esta versión Base; la versión Chat con alineación DPO está pendiente de publicación.
- No se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ); el despliegue en producción requeriría validar la compatibilidad de la arquitectura personalizada con los motores de inferencia habituales.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está validado para producción en tareas de razonamiento o código.
- El contexto de 32k está soportado por un puente de 32,8M tokens; el rendimiento más allá de 28,7k tokens no está verificado en NIAH.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UDream/UDream-1.0-Base
- Informe técnico (Zenodo, DOI 10.5281/zenodo.24653108): https://doi.org/10.5281/zenodo.24653108
- Página del proyecto: https://udream.com.ua
- Repositorio de scripts de evaluación: referenciado en la model card como `eval/bench_official_suite.py` (no se proporciona URL directa)
- Tokenizador `udream-64k`: incluido en el repositorio del modelo
