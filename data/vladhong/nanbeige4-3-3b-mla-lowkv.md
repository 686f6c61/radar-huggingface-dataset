# VladHong/Nanbeige4.3-3B-MLA-LowKV

## Resumen

Nanbeige4.3-3B-MLA-LowKV es una conversión del modelo Nanbeige4.3-3B, desarrollado originalmente por Nanbeige, a una arquitectura de atención Multi-head Latent Attention (MLA) de estilo DeepSeek. La conversión la firma VladHong y no implica reentrenamiento: se mantienen los pesos funcionales del modelo base, su plantilla de chat y su esqueleto de 22 capas con dos pasadas en bucle. El objetivo es reducir el coste de la caché KV y, sobre todo, hacer que la atención sea compatible con los kernels CUDA de flash-attention de llama.cpp.

El modelo resuelve un problema muy concreto de despliegue: la conversión anterior con dimensiones 448+128 generaba una forma de atención (K=576, V=448) que no está en la tabla de soporte de llama.cpp, lo que forzaba el cálculo de atención a CPU y degradaba la decodificación a unos 14 tokens/s en GPUs tipo RTX 4090 o 4050. Esta versión usa kv_lora_rank=512 y qk_rope_head_dim=64, de modo que la forma presentada al kernel es K=576 y V=512, exactamente la combinación que llama.cpp soporta de forma nativa, manteniendo toda la atención en GPU.

Con 4.416.347.136 parámetros según los metadatos del Hub (4,61 B según la model card), licencia Apache 2.0 y soporte para inglés y chino, es una opción interesante para quienes quieran ejecutar un modelo de ~3-4 B con caché KV reducida y atención acelerada en llama.cpp, a costa de una conversión con pérdida y de requerir una build parcheada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Multi-head Latent Attention (MLA) estilo DeepSeek, esqueleto de 22 capas con dos pasadas en bucle |
| Parametros totales | 4.416.347.136 (metadatos Hub); 4,61 B según model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF disponible en repo separado (VladHong/Nanbeige4.3-3B-MLA-LowKV-GGUF); niveles concretos no disponibles |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers, custom_code); GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo parte de Nanbeige4.3-3B, un transformer de 22 capas con dos pasadas en bucle, y sustituye su atención GQA original (48 cabezas Q, 8 cabezas KV, head_dim 128) por MLA con kv_lora_rank=512 y qk_rope_head_dim=64. La forma de atención efectiva es K = kv_lora + rope = 576 y V = kv_lora = 512, que coincide con la combinación que los kernels CUDA de flash-attention de llama.cpp soportan nativamente. La caché KV por token en bf16 baja de 180.224 B a 95.744 B, un 53 % de la original.

La conversión sigue el método TransMLA del proyecto de fxmeng, adaptado a este modelo: selección de base RoPE parcial (freqfold=4, collapse=2, conservando 32 de las 64 frecuencias originales, elegidas como cada segunda del espacio rotado, para encajar con la tabla n_rot=64 de llama.cpp), rotación PCA del latente KV a rango 512, absorción de la parte rope de K en Q, y calibración sobre un corpus mixto (40 % tool-call, 25 % matemáticas, 20 % inglés, 15 % chino) renderizado con la plantilla de chat del propio modelo. No hay fine-tuning. La model card documenta dos defectos corregidos en las herramientas upstream: un desajuste en las llamadas rotatorias (que devolvían [bs, seq, dim] en lugar de [seq, dim]) y la reinicialización de inv_freq como buffer no persistente bajo el camino de meta-init de transformers ≥ 5.20, que desactivaba silenciosamente toda la rotación.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y matemáticas, reforzados por la composición del corpus de calibración (25 % matemáticas).
- Soporte de tool calling / function calling, presente en el 40 % del corpus de calibración y en el tag agent del modelo.
- Capacidad de agentes y razonamiento multi-paso, heredada del modelo base Nanbeige4.3-3B.
- Inferencia con caché KV explícita mediante NanbeigeMLAPastCache (no compatible con DynamicCache de HF).
- Ejecución en llama.cpp con build parcheada para la arquitectura nanbeige_mla.
- No se documentan capacidades de visión, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Despliegue de un LLM de ~4 B en GPU de consumo con llama.cpp: gracias a la forma de atención compatible con los kernels CUDA, toda la atención se queda en GPU y se evita la caída a ~14 tokens/s de la conversión anterior, lo que permite decodificación interactiva en tarjetas tipo RTX 4090 o 4050.
- Asistentes conversacionales multi-turno con memoria de contexto: la caché KV reducida un 53 % por token permite mantener conversaciones más largas dentro de la misma VRAM, útil en chatbots de atención al cliente en inglés o chino.
- Pipelines de tool calling en producción: el modelo se calibró con un 40 % de datos de tool-call y está etiquetado como agent, por lo que encaja en orquestadores que necesiten invocar funciones y APIs desde el modelo.
- Razonamiento matemático asistido: la calibración con un 25 % de matemáticas y la preservación del idioma de razonamiento del modelo base lo hacen apto para resolución de problemas paso a paso en entornos educativos o de análisis.
- Prototipado e investigación sobre MLA: sirve como banco de pruebas para estudiar el impacto de la conversión GQA→MLA en la distribución de siguiente token y en el drift de generaciones largas, con un modelo pequeño y desplegable en una sola GPU.
- Evaluación comparativa de kernels de atención: al presentar exactamente la forma K=576/V=512, es útil para medir rendimiento de flash-attention en llama.cpp frente a alternativas con formas no soportadas.
- Inferencia en local con GGUF: la disponibilidad de pesos GGUF en un repo separado permite integrarlo en flujos de llama.cpp/Ollama (con la build parcheada) para aplicaciones de escritorio o edge con requisitos moderados de VRAM.

## Benchmarks y rendimiento

La model card solo reporta perplejidad en wikitext-2 bajo teacher forcing. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Metrica | Original (GQA) | Convertido (MLA) |
|---|---|---|
| Perplejidad wikitext-2 (teacher forcing) | ~45 | ~44-45 |
| KV cache por token (bf16) | 180.224 B | 95.744 B (53 %) |
| Parametros | 4,17 B | 4,61 B |
| Atención en llama.cpp (GPU) | Forma no soportada (fallback a CPU en la conversión 448+128) | Soportada nativamente (K=576, V=512) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~4,4 B de parámetros, en bf16 el peso ronda los 8,8 GB (tamaño del repo), y en cuantizaciones GGUF de 4-8 bits sería sustancialmente menor.
- GPU recomendadas: la model card cita mediciones en RTX 4090 y RTX 4050; para bf16 completo conviene una GPU con al menos 12-16 GB de VRAM. A100/H100 no se mencionan pero son compatibles.
- Cabe en GPU de consumo: sí, especialmente en cuantización GGUF; la RTX 4090 y la RTX 4050 se usan como referencia de rendimiento en la model card.
- Opciones de despliegue: transformers con trust_remote_code=True (config y clase NanbeigeMLAForCausalLM incluidas), y llama.cpp con build parcheada para la arquitectura nanbeige_mla (repo GGUF separado). No se documenta soporte para vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: la model card indica que la conversión anterior caía a ~14 tokens/s en GPU tipo 4090/4050 por el fallback a CPU; esta versión mantiene toda la atención en GPU, pero no se publica una cifra concreta de tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Atención | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-MLA-LowKV | ~4,4 B | No disponible | MLA (K=576, V=512) | Apache 2.0 | HF (safetensors + GGUF) |
| Nanbeige4.3-3B (base) | 4,17 B | No disponible | GQA (48 Q / 8 KV, head_dim 128) | Apache 2.0 | HF |
| Conversión 448+128 (anterior) | ~4,6 B | No disponible | MLA (K=576, V=448) | Apache 2.0 | No disponible en la información |
| DeepSeek (familia MLA) | No disponible | No disponible | MLA (forma de referencia) | No disponible | No disponible |

## Limitaciones y advertencias

- La conversión es con pérdida: aunque la perplejidad se mantiene (~44-45 frente a ~45 del original), la distribución de siguiente token es más plana, por lo que las generaciones largas derivan antes que en el modelo original.
- Requiere llama.cpp parcheado para la arquitectura nanbeige_mla; las builds estándar no cargarán el modelo.
- El modelo se distribuye con use_cache=False en su configuración; es necesario pasar explícitamente un NanbeigeMLAPastCache (vía build_past_cache()) y DynamicCache de Hugging Face no es compatible.
- Requiere trust_remote_code=True, lo que implica ejecutar código del autor del modelo.
- Solo soporta inglés y chino; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente a los LLM de este tamaño; no se documentan evaluaciones de sesgo ni de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Nanbeige4.3-3B por si añaden restricciones adicionales.
- La fecha de creación del repo (2026-12-14) y el uso de transformers ≥ 5.20 sugieren un ecosistema muy reciente; verificar compatibilidad de versiones antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VladHong/Nanbeige4.3-3B-MLA-LowKV
- Repo GGUF: https://huggingface.co/VladHong/Nanbeige4.3-3B-MLA-LowKV-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Herramienta TransMLA: https://github.com/fxmeng/TransMLA
