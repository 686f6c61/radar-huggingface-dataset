# synthetic0x/Nemotron-Labs-Cascade-3-30B-A3B-Heretic-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-Heretic-GGUF es una suite de cuantizaciones GGUF del modelo Nemotron-Labs-Cascade-3-30B-A3B-Heretic, una variante "abliterated" (sin rechazos) del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B. El modelo original es un transformer híbrido MoE con arquitectura nemotron_h, que combina 23 capas recurrentes Mamba-2 con capas de atención y 128 expertos enrutados con top_k=6. Cuenta con 31.577.940.288 parámetros totales (~3B activos por token) y fue publicado por NVIDIA.

La relevancia de esta ficha radica en su enfoque de cuantización: el repositorio ofrece 14 cuantizaciones nativas en bloque de 32/64 (sin los fallbacks silenciosos de llama.cpp que producen archivos mal etiquetados), incluyendo variantes `_L`/`_XL` que mantienen el 7% del backbone no enrutado (Mamba-2, atención, expertos compartidos, embeddings) en Q8_0 mientras cuantizan el 93% de los expertos MoE. Esto reduce la KLD entre 1,6× y 5,0× respecto a cuantizaciones convencionales del mismo tamaño.

El repositorio incluye una matriz de importancia (imatrix) calibrada, benchmarks de KLD sobre WikiText-2, pruebas de velocidad con llama-bench y sumas de verificación SHA256, lo que permite evaluar el compromiso entre tamaño, calidad y rendimiento de forma reproducible. La licencia es OpenMDW-1.1 y el pipeline es text-generation.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido nemotron_h: 52 capas (23 Mamba-2 SSM + atención + MoE), 128 expertos enrutados con top_k=6, routed_scaling_factor=2.5 |
| Parámetros totales | 31.577.940.288 (~31,58B) |
| Parámetros activos | ~3B (según la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 14 cuantizaciones nativas en bloque 32/64: Q2_0, Q2_0_XL, MXFP4_MOE, IQ4_NL, IQ4_NL_L, Q4_0_L, Q4_1, Q4_1_L, Q5_0, Q5_0_L, Q5_1, Q5_1_L, Q8_0, más BF16 dividido en 2 partes |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (other) |
| Formato de pesos | GGUF (safetensors en el modelo base; este repo es solo GGUF) |

## Arquitectura y entrenamiento

El modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B emplea la arquitectura nemotron_h, un diseño híbrido que combina 23 capas recurrentes Mamba-2 (SSM) con capas de atención y capas MoE de 128 expertos enrutados mediante top_k=6 y un factor de escalado de enrutamiento de 2,5. El 93% de los parámetros corresponden a expertos MoE enrutados (`ffn_up_exps`, `ffn_down_exps`), mientras que el 7% restante constituye el backbone no enrutado (SSM, atención, expertos compartidos, embeddings y lm_head). Las dimensiones internas (2688, 1856, 3712) son divisibles por 64 y 32, pero no por QK_K=256, lo que motiva el uso de cuantizaciones nativas en bloque 32/64.

La variante Heretic es una derivación "abliterated" generada mediante ablación euclidiana protegida (configuración `C2_L10_51_r2_d100_r085`) sobre el modelo base, con un arnés de verificación disponible en el repositorio synthetic0x/heretic-nemotron-cascade3. La cuantización se realizó con llama.cpp (commit `bdcde33a58b4`, arquitectura `nemotron_h_moe`), y la matriz de importancia se calculó directamente sobre el GGUF BF16 abliterated con 100 fragmentos × 512 tokens (dataset `calibration_datav3.txt`). No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el modelo original.

## Capacidades

- Generación de texto conversacional y razonamiento (el tag `reasoning` está presente en el repositorio).
- Capacidad de razonamiento multi-paso, inferida del tag `reasoning` y del pipeline text-generation.
- Soporte de arquitectura MoE con 128 expertos y top_k=6, lo que permite un rendimiento por token equivalente a un modelo de ~3B activos.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles (pipeline text-generation).
- Modo "thinking" o etiquetas de razonamiento: no confirmado explícitamente en la model card; el tag `reasoning` sugiere soporte, pero no se detalla.
- Efecto de la abliteración: el modelo Heretic elimina los mecanismos de rechazo del modelo base, lo que permite respuestas sin restricciones de contenido.

## Casos de uso

- Generación de texto en producción con presupuesto de memoria ajustado: la cuantización IQ4_NL_L (17,60 GiB) ofrece un punto dulce de 4 bits con KLD de 0,0555 y Top-1 del 90,55%, adecuada para despliegues en GPUs de 24 GB o servidores con memoria limitada.
- Servicio de inferencia en CPU: el repositorio incluye benchmarks en CPU Xeon de 44 hilos (pp512 y tg128), lo que permite planificar despliegues sin GPU usando llama.cpp con cuantizaciones como Q5_1_L o IQ4_NL_L.
- Evaluación de cuantizaciones en pipelines de investigación: la suite incluye 14 cuantizaciones nativas con KLD, PPL y velocidades medidas, útil para estudios comparativos de cuantización en arquitecturas híbridas Mamba-2 + MoE.
- Aplicaciones conversacionales sin restricciones de contenido: la variante abliterated está orientada a casos donde se requiere eliminar los rechazos del modelo base, como investigación de seguridad o generación creativa sin filtros.
- Despliegue con vLLM o llama.cpp en entornos de agentes: el formato GGUF y la compatibilidad con endpoints permiten integrar el modelo en stacks de inferencia estándar, aunque la longitud de contexto no está documentada.
- Prototipado de modelos MoE con expertos compartidos: la arquitectura nemotron_h y las cuantizaciones `_L` que preservan el backbone en Q8_0 sirven como referencia para estudiar el impacto de la cuantización en el backbone no enrutado.

## Benchmarks y rendimiento

Los benchmarks publicados en la model card corresponden a la evaluación de las 14 cuantizaciones frente al GGUF BF16 abliterated de referencia, medidos con llama-perplexity (WikiText-2, 20 × 512 = 10.240 tokens) y llama-bench (`-p 512 -n 128 -r 3`) en un Intel Xeon de 44 hilos a 2,60 GHz. La tabla completa de 14 cuantizaciones no está íntegramente disponible en la información proporcionada; se muestran los datos confirmados:

| Cuantización | Tamaño | PPL WikiText-2 (ΔPPL vs BF16) | KLD medio vs BF16 | Top-1 igual | pp512 (tok/s) | tg128 (tok/s) | Tensores con fallback |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 (2 partes) | 58,84 GiB | 10,6011 (+0,0000) | 0,0000 | 100,00% | 154,7 | 18,1 | 0 |
| IQ4_NL_L | 17,60 GiB | no disponible | 0,0555 ± 0,0017 | 90,55% | no disponible | no disponible | no disponible |
| MXFP4_MOE | 16,75 GiB | no disponible | 0,0929 ± 0,0025 | 87,43% | no disponible | no disponible | no disponible |
| Q2_0_XL | no disponible | 58,89 | 1,89 | no disponible | no disponible | no disponible | no disponible |
| Q2_0 | no disponible | 58.560 | 8,74 | 0,92% | no disponible | no disponible | no disponible |

Datos adicionales de la model card: IQ4_NL_L domina a Q4_1_L (19,31 GiB, KLD 0,0569) y Q5_1 (22,19 GiB, KLD 0,0581); las variantes `_L` reducen la KLD entre 1,6× y 5,0× respecto a las versiones sin `_L` (Q4_0: 0,3268 → 0,0660; Q5_0: 0,1506 → 0,0472; IQ4_NL: 0,1162 → 0,0555). Las cuantizaciones de 2 bits (Q2_0_XL, Q2_0) degradan severamente y no se recomiendan para uso práctico.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~16,75 GiB (MXFP4_MOE) y ~58,84 GiB (BF16), pasando por ~17,60 GiB (IQ4_NL_L) y ~22,19 GiB (Q5_1).
- GPU recomendadas: no especificadas en la información; por tamaño, IQ4_NL_L y MXFP4_MOE caben en GPUs de 24 GB (RTX 4090, A5000) y en GPUs de datacenter como A100 40/80 GB o H100 para cuantizaciones mayores.
- Cabe en GPU de consumo: sí, las cuantizaciones de ~16-18 GiB (MXFP4_MOE, IQ4_NL_L) caben en RTX 4090 (24 GB); las de 22+ GiB requieren GPUs de 24 GB con margen ajustado o GPUs de datacenter.
- Opciones de despliegue: llama.cpp (formato GGUF nativo, commit `bdcde33a58b4` o posterior), Ollama, y servidores compatibles con GGUF; vLLM y TGI no están confirmados para esta arquitectura nemotron_h_moe.
- Latencia y throughput: medidos en CPU Xeon de 44 hilos a 2,60 GHz; el BF16 alcanza 154,7 tok/s en pp512 y 18,1 tok/s en tg128. No se publican cifras para GPU en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-Heretic-GGUF | 31,58B totales / ~3B activos | no disponible | KLD 0,0555 en IQ4_NL_L; PPL 10,6011 en BF16 | OpenMDW-1.1 | GGUF en Hugging Face |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (base) | 31,58B totales / ~3B activos | no disponible | referencia BF16 PPL 10,6011 | OpenMDW-1.1 | safetensors en Hugging Face |
| synthetic0x/Nemotron-Labs-Cascade-3-30B-A3B-Heretic (BF16) | 31,58B totales / ~3B activos | no disponible | referencia de la abliteración | OpenMDW-1.1 | safetensors en Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos de otros fabricantes en la información proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- La abliteración elimina los mecanismos de rechazo del modelo base, lo que puede producir contenido no filtrado y requiere controles adicionales en producción.
- Las cuantizaciones de 2 bits (Q2_0, Q2_0_XL) están colapsadas o severamente degradadas (PPL 58.560 y 58,89 respectivamente); no deben usarse en aplicaciones reales.
- La longitud de contexto no está documentada en la información disponible, lo que impide planificar cargas de trabajo con ventanas largas.
- Los idiomas soportados no están especificados; no se puede asumir cobertura multilingüe.
- La licencia OpenMDW-1.1 es una licencia "other" con términos específicos que deben revisarse antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica que no ha sido ampliamente validado por la comunidad.
- Los benchmarks de velocidad se midieron únicamente en CPU Xeon; no hay datos de rendimiento en GPU.
- La arquitectura nemotron_h_moe requiere una versión de llama.cpp con soporte específico (commit `bdcde33a58b4` o posterior); versiones antiguas pueden no cargar el modelo correctamente.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de alucinación para esta variante abliterated.

## Enlaces

- Repositorio GGUF: https://huggingface.co/synthetic0x/Nemotron-Labs-Cascade-3-30B-A3B-Heretic-GGUF
- Modelo BF16 abliterated: https://huggingface.co/synthetic0x/Nemotron-Labs-Cascade-3-30B-A3B-Heretic
- Modelo base NVIDIA: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Arnés de abliteración y verificación: https://github.com/synthetic0x/heretic-nemotron-cascade3
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Benchmarks y checksums (en el repo): `gguf_pareto_benchmarks.json`, `SHA256SUMS.txt`, `quant_manifest.json`
