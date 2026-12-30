# ZefanCai/LastKV-H3

## Resumen

LastKV-H3 es un modelo de generación de vídeo texto-a-vídeo de tipo Diffusion Transformer (DiT) causal y autorregresivo, desarrollado por ZefanCai. Cuenta con 33.120 millones de parámetros (33,12B) distribuidos en 50 capas de transformer, con un tamaño oculto de 5.376 y dimensión FFN de 14.336 (SwiGLU). Su propuesta principal es la compresión del caché KV histórico mediante la técnica LastKV: solo la última capa del transformer (capa 49) escribe los estados KV históricos, y las 49 capas consumidoras atienden a ese único caché compartido.

El modelo aborda el problema del coste de memoria del caché KV en generación de vídeo autorregresiva de horizonte largo. Según la model card, consigue una compresión de hasta 33,3× (reducción del 96,6 % de memoria KV a 60 s: 7,34 GiB frente a 216,1 GiB de un transformer completo de 50 capas), manteniendo fidelidad visual y consistencia temporal. Se publica en el paso 30.000 con pesos EMA y licencia MIT, lo que lo hace relevante para desarrolladores que necesiten generación de vídeo de larga duración en hardware con VRAM limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) de vídeo causal autorregresivo (`LastKVH3Model`) |
| Parámetros totales | 33.122.998.384 (33,12B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como tokens; generación por chunks de 5 latentes (horizonte largo mediante caché KV histórico) |
| Tipos de cuantización | no disponible (pesos publicados en BF16, FP32 en proyecciones de frontera, timestep y RoPE) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | 15 shards `.safetensors` (736 tensores: 638 base DiT + 98 parámetros LastKV consumidores; 66,28 GB / 61,73 GiB) |

Otros datos de arquitectura: 50 capas de transformer (49 consumidoras + 1 donante de KV en la capa 49), 2 capas de Token Refiner, 56 cabezas de atención de 128 dimensiones, RoPE de 3 ejes con theta = 10000,0, y tamaño de parche latente `[1, 2, 2]` con 24 canales de vídeo y 5 frames latentes por chunk.

## Arquitectura y entrenamiento

La arquitectura es un Diffusion Transformer de vídeo causal y autorregresivo con chunks de 5 frames latentes. El mecanismo LastKV asigna la escritura del caché KV histórico únicamente a la capa 49 (donante), mientras que las capas 0–48 (consumidoras) atienden a ese caché compartido mediante Key-Regain en tiempo de ejecución con proyección RoPE de 3 ejes, escalado de valor por cabeza (`hist_v_log_scale`) y un contexto local pre-mezclado de 1 chunk (`hist_prev_alpha_logit`).

El entrenamiento emplea condicionamiento híbrido limpio/ruidoso (`clean_t = 0.999`), un schedule de difusión de flow matching con `shift = 8.0`, optimizador AdamW (betas 0,9 y 0,98, weight decay 0,01, gradient clipping 1,0) y una tasa de aprendizaje con pico de 1e-5, warmup lineal de 1.000 pasos y decaimiento coseno. Los parámetros de adaptación LastKV usan multiplicadores de LR más altos (`hist_v_log_scale` 30×, `hist_prev_alpha_logit` 100×). Se aplica EMA con decaimiento 0,998; el repositorio publica los pesos EMA del paso 30.000. No se indican el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de vídeo a partir de texto (pipeline `text-to-video`), con generación autorregresiva por chunks y horizonte largo mediante caché KV histórico.
- Compresión de caché KV de hasta 33,3× (−96,6 % de memoria a 60 s), con fidelidad visual y consistencia temporal equiparables a un transformer completo de 50 capas según la model card.
- Inferencia paralelizada: soporte de Tensor Parallel con `tp_size` de 1, 2, 4 y 8 mediante el motor `lastkv` (PyTorch + Triton), sin dependencia de `diffusers`.
- Modos de inferencia `akv_fast` y extensión de caché mediante `extend_cache`.
- No se documentan capacidades de tool calling, function calling, agentes, visión aparte de la generación de vídeo, audio ni idiomas concretos.

## Casos de uso

- Generación de vídeo de larga duración (hasta 60 s) en una sola GPU: la reducción de memoria KV de 216,1 GiB a 7,34 GiB permite mantener horizonte prolongado sin memoria de caché creciente.
- Creación de contenido publicitario y clips promocionales a partir de descripciones textuales: el pipeline `text-to-video` con condicionamiento textual y chunks de 5 frames latentes facilita prototipado rápido.
- Investigación en compresión de caché KV para modelos de difusión: LastKV-H3 sirve como referencia reproducible (pesos EMA en el paso 30.000) para comparar estrategias de compartición de KV.
- Despliegue en clúster con Tensor Parallel: `tp_size` de 2, 4 u 8 permite repartir los 33,12B parámetros entre varias GPU para reducir la VRAM por dispositivo.
- Prototipado de generación autorregresiva de vídeo en pipelines propios: el motor `lastkv` desacopla la inferencia de `diffusers` y expone `forward_cached`/`extend_cache` para integrarlo en flujos personalizados.
- Estudio de coherencia temporal en escenas largas: la atención a un caché KV histórico compartido permite analizar cómo se mantiene la consistencia entre chunks consecutivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica cuantitativa reportada es la memoria de caché KV: 7,34 GiB frente a 216,1 GiB (33,3× de compresión) a 60 s.

## Requisitos de hardware

- VRAM para pesos: los 15 shards `.safetensors` ocupan 66,28 GB (61,73 GiB) en BF16, por lo que no caben en GPU de consumo (RTX 4090 de 24 GB) sin cuantización, que no se documenta.
- Memoria KV a 60 s: 7,34 GiB con LastKV frente a 216,1 GiB sin compresión.
- GPU recomendadas: no disponibles en la model card; por tamaño, se requiere hardware de clase A100/H100 de 80 GB o reparto con Tensor Parallel (`tp_size=2, 4, 8`).
- Opciones de despliegue: motor `lastkv` (PyTorch + Triton) con `tp_size` de 1 a 8; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/horizonte | Memoria KV a 60 s | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LastKV-H3 | 33,12B | chunks de 5 latentes; horizonte largo con caché KV | 7,34 GiB | MIT | Hugging Face `ZefanCai/LastKV-H3` |
| Transformer DiT de 50 capas con Full-KV (referencia de la model card) | 50 capas | mismo horizonte | 216,1 GiB | no disponible | referencia interna del paper |
| Otros modelos texto-a-vídeo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo recién publicado (creado el 29 de diciembre de 2026, actualizado el 30 de diciembre de 2026) con 0 descargas y 0 likes; no hay evidencia de uso en producción.
- No se documentan el número de tokens de entrenamiento, la composición del dataset ni el origen de los datos, lo que impide evaluar sesgos y riesgos de memorización.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe del condicionamiento textual.
- Riesgo de alucinación visual y artefactos temporalmente inconsistentes: no hay benchmarks públicos que lo cuantifiquen.
- Los pesos ocupan aproximadamente 62 GiB en BF16 y no cabe en GPU de consumo; el despliegue requiere hardware de centro de datos o Tensor Parallel.
- No se documenta soporte para cuantización, por lo que no hay una vía oficial para reducir la huella de memoria de los pesos.
- Licencia MIT: permite uso comercial y modificación, pero se recomienda revisar los términos del motor `lastkv` y de las dependencias (PyTorch, Triton), cuyo licenciamiento no se detalla en la model card.
- No se documentan límites de resolución ni de duración máxima distintos del horizonte de 60 s reportado en la métrica de caché KV.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZefanCai/LastKV-H3
- Project Page: https://zefan-cai.github.io/LastKV.github.io/
- Paper (PDF): https://zefan-cai.github.io/LastKV.github.io/assets/paper/lastkv.pdf
- Checkpoint info (referenciado en la model card): `checkpoint_info.json` en el repositorio del modelo
