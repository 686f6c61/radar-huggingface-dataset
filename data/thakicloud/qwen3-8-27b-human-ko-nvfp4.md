# ThakiCloud/Qwen3.8-27B-Human-KO-NVFP4

## Resumen
Qwen3.8-27B-Human-KO-NVFP4 es un checkpoint cuantizado en formato NVFP4 del modelo Qwen3.8-27B-Human-KO, publicado por ThakiCloud. Se trata de una versión de un modelo de 27B parámetros afinado para alineamiento de estilo en coreano (estilo de respuesta humano, registro conversacional corto y educado), y el checkpoint cuantizado busca reducir el peso en disco y memoria hasta unos 22,9 GB manteniendo el comportamiento observable del original en BF16. El modelo declara soporte de entrada image-text-to-text en sus etiquetas, aunque la model card se centra en la generación de texto y el pipeline declarado es text-generation. La cuantización combina W4A4 (NVFP4) solo en las capas lineales del MLP, FP8 dinámico en las proyecciones de atención y BF16 en embeddings, `lm_head`, `in_proj_a/b` y la torre de visión. Su relevancia práctica es que permite servir una ventana nativa de 262 144 tokens (256k) en una única GPU Blackwell (SM100+, p. ej. B200) con kernels FP4 nativos, manteniendo la licencia Apache-2.0 del modelo base.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención (proyecciones FP8) y un componente recurrente (proyecciones `in_proj_a`/`in_proj_b`), torre de visión incluida; etiqueta de arquitectura `qwen3_5` |
| Parametros totales | 27,36 B en este checkpoint; el original tiene 27,78 B (incluye una cabeza de multi-token-prediction de 0,42 B que no se incluye aquí) |
| Parametros activos | no disponible (no se documenta que sea MoE) |
| Longitud de contexto | 262 144 tokens (ventana nativa) |
| Tipos de cuantizacion | NVFP4 W4A4 en lineales MLP, FP8 dinámico en proyecciones de atención, BF16 en embeddings, `lm_head`, `in_proj_a/b` y torre de visión; ~6,70 bits por peso en este checkpoint |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, compressed-tensors (reconocido por vLLM), repo de 22,9 GB (22 902 598 656 bytes) |

## Arquitectura y entrenamiento
El modelo parte de Qwen3.8-27B-Human-KO, con arquitectura tipo Qwen3.5/Qwen3_5 de 27,78 B parámetros que incluye una torre de visión y proyecciones recurrentes de entrada (`in_proj_a`/`in_proj_b`), más una cabeza de multi-token-prediction de 0,42 B que no se conserva en esta versión cuantizada. El ajuste de estilo (style-alignment) en coreano es el rasgo diferencial: el modelo fue entrenado para producir respuestas de registro cortés, conversacionales y de longitud moderada. El paper asociado (arXiv:2609.11291) documenta que este alineamiento de estilo produjo efectos colaterales no buscados en el comportamiento de emisión del modelo: cambió la tasa de abstención en preguntas sociales ambiguas (KoBBQ) y la divulgación no solicitada en orientación sobre valores, principalmente variando la frecuencia con la que el modelo responde y cuánto dice, no el contenido cuando responde. El entrenamiento se realizó en un modelo base Qwen3.8 con posterior alineamiento de estilo; no se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La cuantización fue realizada con llm-compressor GPTQ en formato compressed-tensors. Las capas MLP se cuantizan a FP4 (W4A4), las proyecciones de atención a FP8 dinámico y el resto se mantiene en BF16. Según el autor, una comparación emparejada frente al original BF16 (mismo conjunto de ítems) no muestra diferencias estadísticamente detectables en KMMLU (Δ−1,0 pp, z=1,09) ni en HAE-RAE (Δ+1,0 pp, z=0,41), y la respuesta de anclaje a T=0 es idéntica. La tasa de listas con viñetas en generación libre se mantiene en 2,0 % (n=200); la longitud mediana cambia de 220 a 249 caracteres, una observación direccional sin test de significación de dispersión de muestra.

## Capacidades
- Generación de texto en coreano con registro conversacional cortés y longitud moderada (estilo alineado a respuestas humanas).
- Conversación multi-turno con ventana de contexto de 262 144 tokens.
- Razonamiento y respuesta a preguntas tipo benchmark coreano (KMMLU, HAE-RAE, KoBBQ).
- Capacidad de entrada image-text-to-text (etiqueta `image-text-to-text` y torre de visión conservada en BF16); la model card no detalla el uso de visión.
- Posible soporte de multi-step reasoning y tool calling heredado del modelo base Qwen3.8; no documentado explícitamente en la model card.
- Servido compatible con vLLM de forma nativa (formato compressed-tensors) y `endpoints_compatible`.
- No se documenta modo de razonamiento explícito ni soporte de audio.

## Casos de uso
- Atención al cliente en coreano: el modelo genera respuestas cortas, corteses y con registro apropiado, y puede mantener conversaciones multi-turno largas gracias a su ventana de 262 144 tokens.
- Asistente conversacional para usuarios coreanos en aplicaciones de chat o banca: el estilo alineado reduce respuestas largas y formulaicas y la cuantización NVFP4 permite desplegar en una sola GPU Blackwell.
- Clasificación y respuesta sobre documentos extensos en coreano: con 256k de contexto se puede pasar un expediente completo y responder preguntas sin troceado.
- Evaluación de sesgo y comportamiento de abstención en preguntas sociales ambiguas (KoBBQ): el propio paper documenta que el alineamiento de estilo modula la tasa de respuesta, útil para investigar efectos colaterales en sistemas de IA.
- Servicio de inferencia de alto rendimiento en producción: en 1x B200 con vLLM 0.28 y gpu-mem-util 0.90 se mide una caché KV de 2 143 277 tokens y una concurrencia máxima de 8,18x con peticiones de 262 144 tokens, lo que permite atender muchas conversaciones simultáneas con contexto largo.
- Despliegue en entornos con presupuesto de memoria reducido: el checkpoint ocupa ~22,9 GB frente a los pesos BF16 del original, lo que facilita alojarlo en una única GPU de数据中心 de gama Blackwell.
- Integración en flujos de evaluación de modelos coreanos (KMMLU/HAE-RAE) como referencia de comportamiento tras cuantización.

## Benchmarks y rendimiento
El autor publica comparaciones emparejadas frente al modelo BF16 original, no puntuaciones absolutas de benchmarks:

| Metrica | BF16 original | NVFP4 (este modelo) | Delta emparejado | z |
|---|---|---|---|---|
| KMMLU (n=500, mismos ítems) | — | — | −1,0 pp (8 vs 13 ítems) | 1,09 |
| HAE-RAE (n=199, mismos ítems) | — | — | +1,0 pp (13 vs 11 ítems) | 0,41 |
| Respuesta de anclaje T=0 | corta, registro cortés | idéntica | — | — |
| Tasa de listas con viñetas (n=200) | 2,0 % | 2,0 % | 0,0 pp | — |
| Longitud mediana (generación libre) | 220 caracteres | 249 caracteres | +29 caracteres | sin test |

Medidas de servicio publicadas: en 1x B200, vLLM 0.28, gpu-mem-util 0.90, caché KV de 2 143 277 tokens y concurrencia máxima de 8,18x con tamaño de petición de 262 144 tokens. No se han publicado valores absolutos de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el repo pesa 22,90 GB (~21,3 GiB) en pesos; a ello se suma la caché KV, que en Pruebas del autor alcanza los 2 143 277 tokens con gpu-mem-util 0.90 en B200. No se dispone de una estimación cerrada por número de usuarios concurrentes más allá de la cifra publicada.
- GPU recomendadas: NVIDIA Blackwell (SM100+, p. ej. B200) por los kernels FP4 nativos NVFP4. En arquitecturas anteriores el modelo puede fallar al cargar o ejecutarse mucho más lento en un kernel de respaldo.
- GPU consumer: no disponible; el formato NVFP4 está orientado a SM100+ y no se documenta soporte en RTX 4090 u otras consumer.
- Opciones de despliegue: vLLM (recomendado, reconocido de forma nativa por compressed-tensors), ejemplo en la model card con `LLM(model=..., max_model_len=262144, trust_remote_code=True)`. No se documenta soporte de llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no se publican medidas de latencia individual; sí la concurrencia máxima de 8,18x y la caché KV de 2 143 277 tokens en una B200.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThakiCloud/Qwen3.8-27B-Human-KO-NVFP4 (este) | 27,36 B (cuantizado) | 262 144 | NVFP4/FP8/BF16, safetensors compressed-tensors | Apache-2.0 | Hugging Face |
| ThakiCloud/Qwen3.8-27B-Human-KO (base original) | 27,78 B | 262 144 (heredado; no confirmado en la ficha del original) | BF16 | Apache-2.0 | Hugging Face |
| Otros modelos coreanos ~27B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos: no se documentan sesgos específicos; el modelo hereda los del modelo base Qwen3.8, y el alineamiento de estilo introduce efectos colaterales medidos en la tasa de abstención (KoBBQ) y en la divulgación no solicitada en orientación sobre valores.
- Riesgo de alucinación: no se ha medido específicamente; heredado del modelo base y del pipeline de alineamiento.
- "No distinguible" no significa "sin pérdida": con n=500/199, una pérdida fina del orden de 1-2 pp queda por debajo del límite de detección.
- La variación de longitud mediana (220 → 249 caracteres) es una observación direccional sin test de significación de dispersión de muestra.
- No se ha medido la dispersión entre dos ejecuciones de la misma receta de cuantización.
- La cuantización NVFP4 solo aplica a los MLP; las proyecciones de atención son FP8 y el resto BF16, por lo que el "W4A4" del nombre es parcial.
- Restricciones de hardware: requiere GPU Blackwell (SM100+) para los kernels NVFP4; en arquitecturas anteriores el rendimiento o la carga pueden degradarse o fallar.
- Restricciones de licencia: Apache-2.0 permite uso comercial; NOTICE y DATA_PROVENANCE.md conservan el contenido del modelo base.
- Idioma: el entrenamiento de estilo y los benchmarks están orientados a coreano; el soporte multilingüe no está documentado.
- El checkpoint no incluye la cabeza de multi-token-prediction del original (0,42 B), por lo que no puede usarse decodificación especulativa basada en esa cabeza.
- El juez de evaluación no está calibrado y la seguridad heredada es "tal cual" del modelo base, según el propio autor.

## Enlaces
- Hugging Face: https://huggingface.co/ThakiCloud/Qwen3.8-27B-Human-KO-NVFP4
- Modelo base: https://huggingface.co/ThakiCloud/Qwen3.8-27B-Human-KO
- Paper (arXiv:2609.11291): https://arxiv.org/abs/2609.11291
