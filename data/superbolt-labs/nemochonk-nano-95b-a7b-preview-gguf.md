# superbolt-labs/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-GGUF es la familia de cuantizaciones dinámicas GGUF publicada por SuperBolt Labs a partir del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Se trata de un transformer multimodal híbrido con arquitectura Latent-MoE de aproximadamente 95.000 millones de parámetros totales y unos 7.000 millones activos por token, lo que permite servir un modelo de gran escala con un coste de cómputo por token propio de un modelo de ~7B.

La relevancia de esta publicación reside en el método de cuantización: SuperBolt Labs aplica su procedimiento "Model X-Ray v2", que escanea los tensores estáticos del modelo, identifica bloques con valores atípicos (outliers) y eleva la precisión en esas zonas concretas, manteniendo routers MoE, capas SSM e indexadores en BF16/F32. Cada nivel de cuantización se valida frente al profesor nativo MXFP4-BF16 mediante divergencia KL en cinco dominios, con una puerta de calidad de 0,20 nats.

El resultado son cuatro niveles publicados (de IQ4_XS a Q2_K_XL) con tamaños de entre 37,13 y 50,14 GiB para el texto, más acompañantes multimodales (proyector de visión y cabezal MTP) de 7,91 GiB. El nivel IQ2_M se ha retenido por superar la puerta de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal híbrido Latent-MoE (32 subcapas Gated DeltaNet SSM + 8 subcapas Sparse Attention DSA) |
| Parametros totales | 95.192.439.439 (~95B) |
| Parametros activos | ~7B (MoE con 512 expertos enrutados, 10 activos + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens (1M) configurados |
| Tipos de cuantizacion | MXFP4-BF16 (referencia), SB-IQ4_XS, SB-Q3_K_XL, SB-IQ3_XXS, SB-Q2_K_XL; SB-IQ2_M evaluado pero retenido |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal híbrido de 40 bloques GGUF que combina 72 subcapas Megatron: 32 subcapas Gated DeltaNet (SSM) y 8 subcapas de Sparse Attention DSA situadas en los bloques 3, 7, 12, 17, 22, 27, 32 y 36. El bloque MoE emplea 512 expertos enrutados con 10 activos más 1 compartido, dimensión latente de 768, intermedio de 4.096 y activación squared-ReLU. La anchura oculta es de 3.072, con 16 cabezas de consulta, 1 cabeza KV, dimensión de cabeza 256, NoPE y DSA top-k de 2.048 (4 cabezas de indexador × 128 dimensiones).

Incluye un codificador de visión ViT/14 de 30 capas con patch_merge 2×2, 2.048 de dimensión oculta y resolución de hasta 1540×1540, además de un drafter MTP (Multi-Token Prediction) de 1 capa MoE DSA con profundidad 3 y 1 cabeza KV de 256 dimensiones, orientado a decodificación especulativa. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación principal de esta publicación no está en el entrenamiento sino en la cuantización: el escaneo X-Ray v2 identificó 517 tensores estáticos y marcó 32 tensores con colas pesadas, con picos en `blk.22.indexer.proj.weight` (crest 52,37, curtosis 921,2) y `blk.27.indexer.proj.weight` (crest 42,85, curtosis 711,3). Los bloques 17, 22, 27, 28, 34 y 36 se elevan a Q4_K en las FFN enrutadas, mientras indexadores, hiperconexiones `hc_*`, `ffn_latent_*`, `ssm_*` y routers MoE se mantienen en BF16/F32, y atención, expertos compartidos y cabeza de salida en Q6_K. La calibración usa una importance matrix on-policy de 120 chunks y cinco dominios disjuntos de validación con ventanas de 512 tokens.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto de hasta 1M tokens.
- Procesamiento de imagen y texto (`image-text-to-text`): el pipeline del Hub confirma entrada multimodal con codificador ViT/14.
- Razonamiento de largo alcance favorecido por el contexto de 1M tokens y la combinación SSM + atención dispersa.
- Decodificación especulativa mediante cabezal MTP de profundidad 3, que acelera la generación en llama.cpp.
- Ejecución en llama.cpp con soporte de cuantizaciones GGUF de 2 a 4 bits.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: con 1M tokens de contexto configurado, el modelo puede mantener conversaciones multi-turno con historial extenso y documentos de soporte adjuntos sin truncar, y el coste por token se mantiene en el orden de un modelo de ~7B activos.
- Análisis de documentos largos con imágenes: el pipeline image-text-to-text permite procesar informes, contratos o expedientes con figuras y tablas escaneadas, combinando el codificador ViT/14 con la ventana de 1M tokens.
- Asistentes de código en IDE: la variante SB-IQ4_XS (50,14 GiB de texto, KLD 0,02569 nats y 95,28% de top-1 match frente al profesor) es el nivel más fiel y adecuado para autocompletado y revisión de código en entornos con GPU de 80 GB.
- Despliegue en estaciones de trabajo con VRAM limitada: SB-Q2_K_XL (37,13 GiB de texto, 45,03 GiB con acompañantes) permite servir el modelo en GPUs de 48 GB con una degradación medida de 0,10672 nats de KLD y 89,49% de top-1 match.
- Procesamiento batch de corpus multimodales: la combinación de SSM (Gated DeltaNet) y atención dispersa reduce el coste de atención en secuencias muy largas, lo que resulta adecuado para clasificación y resumen de grandes volúmenes de documentos.
- Investigación sobre cuantización: la publicación incluye métricas KLD por dominio, top-1 match y PPL para cada nivel, lo que la convierte en una referencia para estudiar el compromiso entre tamaño y fidelidad en modelos MoE híbridos.
- Evaluación comparativa de decodificación especulativa: el cabezal MTP incluido permite medir ganancias de throughput en llama.cpp frente a decodificación autoregresiva estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí publica métricas de fidelidad de cuantización frente al profesor nativo MXFP4-BF16 (54,04 GiB):

| Nivel | Texto (GiB) | Con acompañantes (GiB) | KLD medio (nats) | Top-1 match | PPL media | Estado |
|---|---:|---:|---:|---:|---:|---|
| MXFP4-BF16 (ref.) | 54,04 | 61,95 | 0,00000 | 100,00% | no disponible | Disponible |
| SB-IQ4_XS | 50,14 | 58,04 | 0,02569 | 95,28% | 3,191 | Disponible |
| SB-Q3_K_XL | 47,55 | 55,45 | 0,03695 | 94,21% | 3,249 | Disponible |
| SB-IQ3_XXS | 40,03 | 47,94 | 0,06143 | 91,77% | 3,367 | Disponible |
| SB-Q2_K_XL | 37,13 | 45,03 | 0,10672 | 89,49% | 3,592 | Disponible |
| SB-IQ2_M | 33,74 | 41,65 | 0,65650 | 73,57% | 6,781 | Retenido |

Mejora de X-Ray v1 a v2 en KLD: SB-IQ4_XS de 0,02959 a 0,02569 (-13,2%); SB-Q3_K_XL de 0,04691 a 0,03695 (-21,2%); SB-IQ3_XXS de 0,07791 a 0,06143 (-21,2%); SB-Q2_K_XL de 0,18094 a 0,10672 (-41,0%); SB-IQ2_M de 0,79872 a 0,65650 (-17,8%).

## Requisitos de hardware

- VRAM estimada para inferencia: entre 37,13 y 50,14 GiB solo para pesos de texto según el nivel; entre 45,03 y 58,04 GiB añadiendo los acompañantes multimodal y MTP (7,91 GiB). A esto hay que sumar KV cache y buffers de contexto, dimensionables según la longitud de secuencia.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para los niveles IQ4_XS y Q3_K_XL con contexto amplio; A100 40 GB o L40S 48 GB para IQ3_XXS y Q2_K_XL con contexto moderado.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en tarjetas de 32 GB en ninguno de los niveles publicados, dado que el checkpoint más pequeño con acompañantes ocupa 45,03 GiB. Sería necesario repartir entre varias GPU o usar offload a RAM/SSD, con la penalización de latencia correspondiente.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama y servidores compatibles con endpoints GGUF; el tag `endpoints_compatible` del Hub indica compatibilidad con endpoints gestionados. vLLM y TGI no aparecen mencionados en la información disponible.
- Latencia y throughput: no disponibles. La decodificación especulativa vía MTP de profundidad 3 está soportada y debería reducir la latencia por token, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de tareas del modelo base ni de alternativas comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, contexto, licencia y disponibilidad.

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (GGUF SuperBolt) | ~95B | ~7B | 1M | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | ~95B | ~7B | 1M | no disponible | Modelo base en Hugging Face |
| Alternativas de ~7B activos con contexto largo | no disponible | no disponible | no disponible | no disponible | no disponible |

Alternativas de otros proveedores de modelos MoE de gran tamaño con pocos parámetros activos no están documentadas en la información disponible; no se ofrecen cifras para evitar comparaciones sin respaldo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada. Al ser un modelo derivado de Mistral, cabe esperar sesgos heredados del entrenamiento del base, pero no hay documentación al respecto en la model card.
- Riesgo de alucinación: no cuantificado en la información disponible; los niveles de cuantización bajos (Q2_K_XL, IQ3_XXS) degradan la fidelidad frente al profesor y pueden aumentar la tasa de errores.
- El nivel SB-IQ2_M se ha retenido por superar la puerta de calidad (0,65650 nats frente a 0,20), lo que indica que por debajo de ~37 GiB la degradación es severa en este modelo.
- El modelo está marcado como "Preview" en su nombre y el modelo base también; no hay garantía de estabilidad de API ni de continuidad de la serie.
- La cuantización X-Ray v2 solo se valida con métricas de KLD y PPL en cinco dominios y ventanas de 512 tokens; no hay validación publicada en tareas downstream, por lo que la fidelidad en razonamiento complejo, código o visión no está medida.
- Restricciones de licencia: la licencia `mistral-5-ecosystem-open-weight-license` es de tipo "open weight" con condiciones; es necesario revisar `LICENSE.md` antes de uso comercial y respetar la atribución a Mistral indicada en la model card.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingüe sin verificación.
- El tamaño del repositorio (310,5 GB) incluye todas las variantes; descargar solo el GGUF y los acompañantes necesarios.
- La decodificación especulativa MTP requiere usar los archivos `mtp-*` y compatibilidad del runtime con esa función; sin ellos el modelo funciona en modo autoregresivo estándar.
- Los acompañantes "Compact quantized companions" y "Native BF16 companions" aparecen descritos con el mismo nombre de archivo y el mismo tamaño (7,91 GiB) en la model card, lo que constituye una inconsistencia documental a verificar antes de descargar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/superbolt-labs/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/superbolt-labs/NemoChonk-Nano-95B-A7B-Preview-GGUF/blob/main/LICENSE.md
- Imagen de resumen (oscuro): https://huggingface.co/superbolt-labs/NemoChonk-Nano-95B-A7B-Preview-GGUF/resolve/main/assets/overview_dark.png
- Imagen de resumen (claro): https://huggingface.co/superbolt-labs/NemoChonk-Nano-95B-A7B-Preview-GGUF/resolve/main/assets/overview_light.png
- Gráfica de fidelidad KLD/top-1: https://huggingface.co/superbolt-labs/NemoChonk-Nano-95B-A7B-Preview-GGUF/resolve/main/assets/fidelity_light.png
- Gráfica Pareto KLD vs tamaño: https://huggingface.co/superbolt-labs/NemoChonk-Nano-95B-A7B-Preview-GGUF/resolve/main/assets/pareto_light.png
- Gráfica de memoria de pesos: https://huggingface.co/superbolt-labs/NemoChonk-Nano-95B-A7B-Preview-GGUF/resolve/main/assets/memory_light.png
