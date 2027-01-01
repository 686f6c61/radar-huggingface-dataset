# SLM-Records/fromziro__ZeroS-v0.1-150M

## Resumen

ZeroS-v0.1-150M es un modelo de lenguaje causal de 151,6 millones de parámetros desarrollado por fromziro (distribuido en el Hub bajo la cuenta SLM-Records) como primer checkpoint beta de la familia Zero. Se trata de un transformer híbrido con atención completa, RoPE parcial, QK-norm y SwiGLU, etiquetado con el tipo de arquitectura `qwen3_5_text`, aunque con las 34 capas configuradas como atención completa (0 capas DeltaNet).

El modelo se ha entrenado con 69.601.930.240 tokens y alcanza una pérdida de validación de 2,5434 y una perplejidad de validación de 12,72. Su relevancia es principalmente experimental: el propio autor advierte de que el rendimiento queda por detrás de referencias pequeñas comparables como SmolLM2, MobileLLM, GPTX-2 y GPTX-2.5, por lo que sirve como línea base reproducible de una arquitectura híbrida en fase temprana más que como modelo de producción.

Con una ventana máxima de 2048 tokens, vocabulario de 32.770 entradas, embeddings atados y licencia Apache 2.0, el modelo está pensado para entrenamiento e inferencia en hardware muy modesto (incluso CPU o GPU de gama de entrada) y únicamente para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido (etiquetado `qwen3_5_text`), 34 capas de atención completa, GQA (18 cabezas de query, 6 de KV, head_dim 32), RoPE parcial (factor 0,25), QK-norm, SwiGLU |
| Parametros totales | 151.638.208 (151,638M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (longitud máxima de secuencia) |
| Tipos de cuantizacion | No disponible en la información proporcionada (pesos publicados en safetensors de precisión completa; se puede cuantizar externamente) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers `AutoModelForCausalLM`) |

Detalles adicionales de arquitectura declarados en la model card:

| Parametro | Valor |
|---|---|
| Hidden size | 576 |
| Intermediate size | 1555 |
| Capas Full / Linear (DeltaNet) | 34 / 0 |
| DeltaNet conv kernel | 4 |
| DeltaNet kv heads | 8/16 |
| Vocab size | 32770 |
| Tied embeddings | True |
| Pipeline en el Hub | No disponible |

## Arquitectura y entrenamiento

El modelo es un decoder causal de 34 capas con hidden size 576 y dimensión intermedia 1555, normalización QK-norm y activación SwiGLU. La atención usa Grouped Query Attention con 18 cabezas de consulta, 6 de clave/valor y dimensión de cabeza 32, con RoPE parcial aplicado a un factor de 0,25 de las dimensiones. Aunque los tags del Hub mencionan `gated-deltanet` y `hybrid-attention`, la configuración real del checkpoint declara 34 capas de atención completa y 0 capas DeltaNet, lo que sugiere que la rama lineal híbrida está desactivada en esta versión. Los embeddings están atados y el vocabulario cubre 32.770 tokens con secuencia máxima de 2048 posiciones.

El entrenamiento consumió 69.601.930.240 tokens, con una pérdida de validación final de 2,5434 y perplejidad de validación de 12,72. La model card no detalla la composición del dataset, si hubo etapas de SFT, RLHF o DPO, ni la distribución de fases de preentrenamiento. Se trata por tanto de un checkpoint de preentrenamiento en idioma inglés, sin confirmación de alineamiento por preferencias.

## Capacidades

- Generación de texto autoregresiva en inglés, con contexto máximo de 2048 tokens y embeddings atados.
- Modelado causal de secuencias y finalización de texto (`AutoModelForCausalLM`).
- Vocabulario de 32.770 entradas y atención GQA con RoPE parcial, que reduce el coste de clave/valor frente a MHA con la misma profundidad.
- No hay evidencia en la model card de soporte de tool calling ni function calling.
- No hay evidencia de comportamiento de agente, planificación multietapa ni razonamiento explícito con etiquetas think.
- No hay soporte multilingüe declarado: el campo `language` es únicamente `en`.
- No se declara visión, audio, código especializado, matemáticas avanzadas ni modos de razonamiento extendido. Los tags `qwen3_5`, `gated-deltanet` y `hybrid-attention` describen la familia arquitectónica, no capacidades verificadas en este checkpoint.

## Casos de uso

- Línea base de entrenamiento e iteración: el modelo sirve para validar infraestructura de preentrenamiento (batching, precisión mixta, tokenización con vocabulario de 32.770) y medir pérdida y perplejidad contra los 69.601.930.240 tokens de referencia antes de escalar el tamaño.
- Investigación de arquitecturas: con 34 capas de atención completa, 18 cabezas GQA, QK-norm y RoPE parcial factor 0,25, permite experimentar cambios que luego se exportan a variantes con capas DeltaNet activadas.
- Experimentos de eficiencia de atención en hardware pequeño: al caber en GPU de gama de entrada con cuantización de 8 bits (≈150 MB de pesos), se puede correr en un portátil para medir latencia y pico de memoria de configuraciones GQA concretas.
- Docencia y prototipado de tokenización: la combinación de embeddings atados y vocabulario de 32.770 tokens lo hace práctico para demostrar cómo afecta el vocabulario al coste de la matriz de embeddings y a la perplejidad en corpus pequeños en inglés.
- Evaluación reproducible de benchmarks pequeños: con resultados publicados en HellaSwag (37,02%), PIQA (66,76%), ARC-Easy (48,70%), ARC-Challenge (28,84%) y arithmark-3.0 (35,80%), sirve como referencia interna para comparar checkpoints intermedios de la misma familia.
- Generación de texto corto en contextos locales: dado su tamaño (151,6 M de parámetros) y licencia Apache 2.0, es desplegable en CPU sin dependencias de servicio externo para pruebas de llenado de plantillas en inglés con prompts de menos de 2048 tokens.
- Sanity check de pipelines de inferencia: útil para verificar integraciones de vLLM, llama.cpp u Ollama con una arquitectura `qwen3_5_text` de dimensión reducida antes de mover los mismos scripts a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card:

| Tarea | Metrica | Resultado |
|---|---|---|
| HellaSwag | acc_norm | 37,02% |
| PIQA | acc_norm | 66,76% |
| ARC-Easy | acc_norm | 48,70% |
| ARC-Challenge | acc_norm | 28,84% |
| arithmark-3.0 | acc_norm | 35,80% |

No hay tabla comparativa con otros modelos en la información proporcionada, aunque el autor afirma explícitamente que el modelo queda por detrás de SmolLM2, MobileLLM, GPTX-2 y GPTX-2.5 en tareas de escala comparable. Tampoco se publican métricas de validación adicionales a pérdida (2,5434) y perplejidad (12,72).

## Requisitos de hardware

- VRAM estimada en FP32: 151,6 M de parámetros × 4 bytes ≈ 607 MB de pesos, más activaciones y caché KV para 2048 tokens (18 cabezas de query, 6 de KV, head_dim 32, 34 capas), lo que deja el uso total típico por debajo de 1 GB.
- VRAM estimada en BF16/FP16: ≈ 303 MB de pesos; con INT8 ≈ 152 MB; con INT4 ≈ 76 MB, siempre sumando la caché KV y el overhead del runtime.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090 o incluso iGPU con memoria unificada, y es ejecutable en CPU.
- GPU de datacenter (A100, H100) no son necesarias salvo para entrenamiento o para servidos de altísimo throughput con muchos batch concurrentes; el modelo no aprovecharía tensor cores de forma intensiva por su tamaño.
- Opciones de despliegue: compatible con `transformers` mediante `AutoModelForCausalLM` y `AutoTokenizer`; por arquitectura y formato safetensors es candidato a conversión a GGUF para llama.cpp/Ollama y a servir con vLLM o TGI, aunque no hay documentación oficial de esas integraciones en la información disponible.
- Latencia y throughput estimados: no disponible en la información proporcionada; no se publican mediciones de tokens/s para ninguna GPU.

## Comparativa con modelos similares

Los modelos citados por el autor como referencias no incluyen datos numéricos en la información disponible, por lo que la comparación se limita a los parámetros y contexto declarados.

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZeroS-v0.1-150M | 151,638M | 2048 | HellaSwag 37,02%; PIQA 66,76%; ARC-Easy 48,70%; ARC-Challenge 28,84% | Apache 2.0 | Hugging Face (SLM-Records) |
| SmolLM2 | No disponible | No disponible | No disponible | No disponible | No disponible |
| MobileLLM | No disponible | No disponible | No disponible | No disponible | No disponible |
| GPTX-2 | No disponible | No disponible | No disponible | No disponible | No disponible |
| GPTX-2.5 | No disponible | No disponible | No disponible | No disponible | No disponible |

El autor indica que las cuatro referencias rinden por encima de ZeroS-v0.1-150M, sin desglose de cifras comparable en la información disponible.

## Limitaciones y advertencias

- Es una versión beta inicial (v0.1); el propio autor reconoce que el rendimiento está por detrás de referencias del mismo orden de tamaño (SmolLM2, MobileLLM, GPTX-2, GPTX-2.5).
- Contexto máximo corto (2048 tokens), insuficiente para tareas de documento largo o conversaciones extensas sin resumen intermedio.
- Solo inglés: no hay soporte multilingüe declarado, por lo que no se recomienda su uso con prompts en castellano u otros idiomas.
- No hay información sobre sesgos, composición del corpus de entrenamiento ni filtrado de datos; el riesgo de sesgo y de alucinación en dominios factuales no está cuantificado.
- No se documenta SFT, RLHF ni DPO, así que no hay garantías de alineamiento, seguimiento de instrucciones ni formato estructurado de salida en producción.
- Licencia Apache 2.0: permisiva y compatible con uso comercial, siempre que se conserven las atribuciones y avisos de la licencia; no hay cláusulas de restricción adicional observadas.
- La model card usa el identificador `fromziro/ZeroS-v0.1-150M` en el ejemplo de código, distinto del ID del repositorio en el Hub (`SLM-Records/fromziro__ZeroS-v0.1-150M`); conviene verificar la ruta correcta al cargarlo.
- Discrepancia de configuración: los tags declaran `gated-deltanet` y `hybrid-attention`, pero el checkpoint tiene 34/0 capas Full/Linear, es decir, sin capas DeltaNet activas; no asumir componentes lineales operativos.
- No hay pipeline declarado en el Hub ni documentación de integración oficial con vLLM, llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/fromziro__ZeroS-v0.1-150M
- Repositorio de referencia del autor citado en la model card: https://huggingface.co/fromziro/ZeroS-v0.1-150M
- Paper, blog, demo o repositorio de código adicionales: no disponibles en la información proporcionada.
