# nxtlvltech/NemoChonk-Nano-95B-A7B-B-Line

## Resumen

NemoChonk-Nano-95B-A7B-B-Line es una colección unificada de pesos cuantizados y complementos opcionales para el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario `nxtlvltech` (Mark Abass). Se trata de un modelo MoE multimodal de Mistral con 95B parámetros totales y 7B activos, que combina una arquitectura híbrida GDP, atención dispersa DSA y una capa MoE de 28 capas con 512 expertos y activación ReLU², además de una torre de visión Pixtral de 30 capas.

La publicación no es un modelo nuevo, sino una distribución de cuantizaciones y adaptadores optimizados para GPUs Intel Arc Pro B70 y B60 mediante el motor B-Line (Apache-2.0). Incluye packs MXFP4-Q8 y 2xB60-Mixed, una torre de visión Q8, un borrador de decodificación especulativa DFlash2 (DBlaze-V2) y un injerto de memoria factual dispersa Engram-L1-Graft-V3.

Su relevancia radica en ofrecer despliegue de un modelo de 95B parámetros en hardware Intel Arc de consumo profesional, con métricas de fidelidad frente a BF16 (KL de 0,00467 en el pack MXFP4-Q8) y soporte multilingüe en diez idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida GDP + DSA Sparse Attention, 28 capas con 512 expertos y activación ReLU²; torre de visión Pixtral de 30 capas |
| Parametros totales | 95B (modelo base); 709.260.544 según metadatos del Hub para los pesos del repositorio |
| Parametros activos | 7B |
| Longitud de contexto | Hasta 1M tokens (NIAH 4/4 a 1M en 2× B70); 128K–256K en configuraciones menores |
| Tipos de cuantizacion | MXFP4-Q8, Q8_0, IQ3_S, IQ2_S, mixed por capas (2xB60-Mixed), BF16 (DBlaze-V2 y Vision-Q8 parcial) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (modelo base y Vision-Q8); Apache-2.0 para B-Line, DBlaze-V2 y Engram-L1-Graft-V3 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mixture-of-Experts híbrida con 95B parámetros totales y 7B activos por token, combinando GDP (gated deltanet/state-space híbrido) con atención dispersa DSA. La capa MoE consta de 28 capas con 512 expertos y activación ReLU². La torre de visión Pixtral tiene 30 capas y se distribuye en cuantización Q8-g128 con 9 tensores BF16 y 62 F32 para proteger valores atípicos.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. Los complementos publicados incluyen DBlaze-V2, un borrador DFlash2 de 0,709B entrenado con 48K trayectorias on-policy con etiquetas think y auditoría de contaminación superada, y Engram-L1-Graft-V3, un injerto de memoria factual dispersa de 72,05 MiB en la capa 1 con interruptor alpha=0.0 bit-exacto.

## Capacidades

- Generación de texto conversacional en diez idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh).
- Razonamiento multi-paso con modo de pensamiento (etiquetas think) evidenciado en las trayectorias de entrenamiento de DBlaze-V2.
- Capacidades multimodales de visión mediante la torre Pixtral opcional (Vision-Q8), con 3/3 aciertos en Q&A visual y 0,0% de regresión en texto.
- Decodificación especulativa sin pérdida mediante DBlaze-V2 (paridad LL10 10/10).
- Memoria factual aumentada mediante Engram-L1-Graft-V3, con mejora de Strict EM de 71,67% a 82,50% en QA.
- Contexto largo verificado con NIAH 4/4 a 1M tokens en configuración 2× B70.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente multilingüe: el modelo gestiona conversaciones multi-turno en diez idiomas con ventanas de hasta 1M tokens, lo que permite mantener historiales extensos y documentación de producto en contexto sin truncamiento.
- Procesamiento de documentos largos con visión: combinando el modelo con Vision-Q8 se pueden analizar contratos, informes o capturas con texto e imágenes en una sola pasada, aprovechando el contexto de 128K–1M tokens.
- Despliegue en infraestructura Intel Arc: el pack MXFP4-Q8 cabe en 2× o 4× Arc Pro B70 (32 GB) con 15–28 GB de VRAM por tarjeta, ofreciendo 176–238 tok/s en decodificación y prefill de 6.369–7.128 tok/s, adecuado para entornos con GPUs Intel en lugar de NVIDIA.
- Generación aumentada por recuperación (RAG) con memoria factual: el injerto Engram-L1-Graft-V3 mejora la precisión en QA factual (Strict EM de 71,67% a 82,50%) con solo 0,22 GiB adicionales, útil para asistentes de conocimiento interno.
- Inferencia de baja latencia con decodificación especulativa: DBlaze-V2 acelera la generación sin pérdida de calidad (paridad LL10 10/10) y se distribuye también en GGUF para llama.cpp, lo que permite servir el modelo en pipelines de producción con presupuesto de latencia ajustado.
- Evaluación e investigación de cuantización: el repositorio publica métricas de KL frente a BF16 (0,00467 en MXFP4-Q8 y 0,05681 en 2xB60-Mixed) y sumas SHA256, lo que facilita reproducir estudios de compresión de modelos MoE de 95B.

## Benchmarks y rendimiento

| Metrica | MXFP4-Q8 (2×/4× B70) | 2xB60-Mixed (2× B60) |
|---|---|---|
| Mean KL vs BF16 | 0,00467 | 0,05681 |
| VRAM pico por tarjeta | 15,21–15,81 GiB (4× B70) / 27,69–28,84 GiB (2× B70) | 21,95–22,03 GiB |
| Decodificación T=1.0, p=0.95 | 238,0 tok/s (4× B70) / 176,4 tok/s (2× B70) | 119,6 tok/s |
| Prefill 4K → máx. | 6.369 → 4.691 tok/s (4× B70) / 7.128 → 5.075 tok/s (2× B70) | 4.450 → 3.596 tok/s (4K–128K) |
| NIAH contexto largo | 1M: 4/4 @ 2.013 (2× B70) | 128K: PASS |
| Vision-Q8 (coseno) | 0,9974 en GPU / 0,9997 en CPU | — |
| Engram-L1-Graft-V3 (Strict EM QA) | 71,67% → 82,50% | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 15,21–15,81 GiB por tarjeta en 4× Arc Pro B70 (32 GB) con MXFP4-Q8; 27,69–28,84 GiB por tarjeta en 2× B70; 21,95–22,03 GiB por tarjeta en 2× Arc Pro B60 (24 GB) con el pack mixto.
- GPUs recomendadas: Intel Arc Pro B70 (32 GB) en configuraciones 2× o 4× y Intel Arc Pro B60 (24 GB) en 2×. No se mencionan GPUs NVIDIA (A100, H100, RTX 4090) en la documentación.
- Consumer GPU: no cabe en GPUs de consumo convencionales; el pack más compacto requiere 41,42 GiB distribuidos en dos tarjetas de 24 GB.
- Opciones de despliegue: motor B-Line v1.4.4+ / v1.5+ con SYCL sobre Intel Arc; DBlaze-V2 incluye GGUF (bf16, q8_0, q4_k_m) para llama.cpp; Engram-L1-Graft-V3 incluye scripts PyTorch y sidecar Basalt #3932.
- Latencia y throughput: decodificación de 119,6 a 238,0 tok/s según configuración; prefill de 3.596 a 7.128 tok/s; Vision-Q8 añade 84,1 ms en caliente y +1,71 GiB en reposo en la tarjeta 0, o 0 GiB de VRAM con descarga a CPU.
- Tamaño de descarga: 51,34 GiB (MXFP4-Q8), 41,42 GiB (2xB60-Mixed), 3,78 GiB (DBlaze-V2), 1,68 GiB (Vision-Q8), 0,22 GiB (Engram-L1-Graft-V3); repositorio completo de 105,7 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-B-Line | 95B totales / 7B activos | Hasta 1M | mistral-5-ecosystem-open-weight-license (base); Apache-2.0 (complementos) | Hugging Face, cuantizaciones para Intel Arc |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | No disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (modelo base upstream) |
| NemoChonk-Nano-95B-A7B-B-Line-DBlaze-V2 | 0,709B (borrador) | No disponible | Apache-2.0 | Hugging Face, GGUF para llama.cpp |
| NemoChonk-Nano-95B-A7B-Engram-L1-Graft-V3 | Adaptador de 72,05 MiB | No disponible | Apache-2.0 | Hugging Face, PyTorch y Basalt |

No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La ficha describe cuantizaciones y complementos de un modelo base de terceros; los pesos originales no han sido entrenados por el autor del repositorio.
- El pack 2xB60-Mixed presenta una divergencia mayor frente a BF16 (KL 0,05681 frente a 0,00467 del MXFP4-Q8), lo que puede degradar la calidad en tareas sensibles.
- El despliegue documentado está orientado a GPUs Intel Arc con SYCL y el motor B-Line; el soporte en otras plataformas no está verificado salvo los GGUF de DBlaze-V2.
- La licencia del modelo base (mistral-5-ecosystem-open-weight-license) impone restricciones de uso comercial que deben revisarse en el archivo LICENSE.md antes de producción.
- No hay datos publicados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni de sesgos conocidos en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria amplia.
- El contexto de 1M tokens solo se ha verificado en la configuración 2× B70 con MXFP4-Q8; en 2× B60 el máximo verificado es 128K.
- Riesgo de alucinación: no cuantificado en la documentación; el injerto Engram mejora QA factual pero no elimina el riesgo general.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nxtlvltech/NemoChonk-Nano-95B-A7B-B-Line
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor B-Line: https://github.com/nxtlvlyt/b-line
- Release B-Line v1.4.4: https://github.com/nxtlvlyt/b-line/releases/tag/v1.4.4
- DBlaze-V2 (mirror independiente): https://huggingface.co/nxtlvltech/NemoChonk-Nano-95B-A7B-B-Line-DBlaze-V2
- Engram-L1-Graft-V3 (mirror independiente): https://huggingface.co/nxtlvltech/NemoChonk-Nano-95B-A7B-Engram-L1-Graft-V3
