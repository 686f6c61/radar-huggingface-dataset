# superbolt-labs/LFM3-Omni-2B-GGUF

## Resumen

LFM3-Omni-2B es un modelo fundacional multimodal (texto, visión y audio) de 2B parámetros desarrollado por Liquid AI, empaquetado en formato GGUF por superbolt-labs bajo el sello "SuperBolt Dynamic". Esta ficha cubre la cuantización SuperBolt Dynamic de llama.cpp, que incluye un proyector multimodal BF16 sin pérdida (`mmproj-LFM3-Omni-2B-BF16.gguf`, 906 MiB) junto a la ladder de cuantizaciones GGUF.

El modelo base pertence a la familia Liquid Foundation Model 3 (LFM3), la arquitectura híbrida de Liquid AI que combina capas de atención completa GQA con capas convolucionales/lineales y capas de "sliding window" (w=256). La cuantización incluye una importance matrix de 5 dominios disjunta y verificación mediante KL divergence exacta en FP64 contra la referencia BF16, con umbral de calidad de 0.20 nats KLD.

La relevancia de esta ficha es práctica: proporciona una ladder de cuantizaciones lista para producción con métricas de fidelidad (KLD, Top-1%) y rendimiento medido en GB10, además de una receta de despliegue con `llama-server` y soporte multimodal opcional. Es un punto de entrada directo para ejecutar un omni-modelo de 2B en hardware de consumidor o en un nodo GB10.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 6 capas de atención completa GQA + 13 capas conv/lineal + 5 capas sliding window (w=256) (según la model card) |
| Parametros totales | 1.728.801.600 (según metadatos del Hub) ≈ 1,7B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | nativa máxima 125K tokens en una sola petición; KV cache con Q8_0: 6.38 KiB/tok; capacidad KV agregada 783K–914K tokens (8G) o 3.32M–3.45M tokens (24G) según cuantización |
| Tipos de cuantizacion | SB-Q8_0 (2.32 GiB), SB-Q6_K_XL (2.06 GiB), SB-Q5_K_XL (1.94 GiB), SB-Q4_K_XL (1.82 GiB), SB-IQ4_XS (1.74 GiB), SB-Q3_K_XL (1.60 GiB), SB-IQ3_XXS (1.50 GiB). Q2_K_XL e IQ2_M descartadas por superar el límite de 0.20 nats KLD |
| Idiomas soportados | no disponibles (no se detallan en la model card) |
| Licencia | other (heredada del modelo base LiquidAI/LFM3-Omni-2B) |
| Formato de pesos | GGUF + mmproj BF16 + importance matrix GGUF |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer híbrido de Liquid AI con capas mixtas: atención completa GQA, capas conv/lineales y capas de sliding window con ventana de 256 tokens. Esta mezcla reduce el coste del KV cache (6.38 KiB/tok en Q8_0 frente a 12.00 KiB/tok en BF16) y permite contexto efectivo largo con menor huella de memoria. El modelo es multimodal ("Omni"): acepta texto, visión y audio, y requiere el proyector `mmproj-LFM3-Omni-2B-BF16.gguf` para las modalidades no textuales.

El proceso de cuantización de SuperBolt Dynamic es sensible a la sensibilidad de pesos: calibra una importance matrix sobre un conjunto de 5 dominios disjuntos y verifica la fidelidad con KL divergence exacta en FP64 contra la referencia BF16. Los resultados de la ladder reportan "mean KLD" y "Top-1% match": SB-Q8_0 obtiene 0.0013 KLD / 98.33% Top-1%, SB-Q4_K_XL obtiene 0.0209 KLD / 94.29% Top-1%, y la cuantización más agresiva incluida, SB-IQ3_XXS, obtiene 0.1585 KLD / 84.28% Top-1%. Las variantes SB-Q2_K_XL (0.2530) e SB-IQ2_M (0.2737) fueron excluidas por superar el umbral de 0.20 nats.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Capacidades multimodales omni: texto, visión y audio, mediante el proyector `mmproj-LFM3-Omni-2B-BF16.gguf`.
- Codificación y matemáticas: no hay benchmarks explícitos en la información proporcionada; se infiere por el uso conversacional pero no se documenta.
- Tool calling / function calling: no se menciona explícitamente en la model card.
- Soporte de agentes y razonamiento multi-paso: no se documenta explícitamente.
- Multilingüe: no disponible (no se listan idiomas).
- Capacidad especial: cuantizaciones con importance matrix de 5 dominios y verificación KLD; proyector multimodal BF16 sin pérdida; decodificación especulativa probada con `ngram-mod` en la tabla de rendimiento.
- Compatible con endpoints (`endpoints_compatible` en tags) y con `--jinja` en llama-server.

## Casos de uso

- Inferencia local multimodal en hardware de consumidor: con SB-Q4_K_XL (1.82 GiB) o SB-IQ4_XS (1.74 GiB) el modelo cabe en GPUs de gama media y en nodos con 8G de memoria, gestionando texto, imagen y audio mediante el proyector BF16.
- Atención al cliente conversacional multi-turno: la ventana nativa de 125K tokens y el KV cache Q8_0 (6.38 KiB/tok) permiten mantener historiales largos de conversación a bajo coste de memoria.
- Despliegue de bajo consumo en edge / GB10: la cuantización SB-Q8_0 reporta 59.3 tok/s en GB10 Base (tg128) y 50.1 tok/s con especulación `ngram-mod`, adecuado para servir en nodos de borde.
- Experimentación en verificación de cuantizaciones: el repositorio incluye `model.imatrix.gguf`, `gguf_5domain_kld.json` y `SHA256SUMS.txt`, útil para reproducir los resultados KLD y validar réplicas de cuantización.
- Pipelines de visión + lenguaje en el propio servidor: `llama-server --mmproj` sirve texto y visión desde una única instancia, por ejemplo para describir imágenes en flujos de moderación o catalogación.
- Evaluación comparativa de tolerancia a cuantización: la ladder con 7 niveles permite medir el impacto de la cuantización en precisión (KLD, Top-1%) y rendimiento (tok/s) para elegir el punto de operación.
- Prototipado de aplicaciones de audio a texto: el componente "Omni" incluye audio, aunque la model card no detalla métricas específicas de ASR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí publica métricas de fidelidad de cuantización y rendimiento medido en GB10:

| GGUF | Size | Mean KLD | Top-1% | GB10 Base (tg128) | GB10 Spec (ngram-mod) | KV disponible (8G / 24G, Q8_0) |
|---|---:|---:|---:|---:|---:|---|
| SB-Q8_0 | 2.32 GiB | 0.0013 | 98.33% | 59.3 tok/s | 50.1 tok/s | 4.9G (783K) / 20.2G (3.32M) |
| SB-Q6_K_XL | 2.06 GiB | 0.0028 | 97.89% | 65.7 tok/s | — | 5.1G (824K) / 20.4G (3.36M) |
| SB-Q5_K_XL | 1.94 GiB | 0.0079 | 96.63% | 69.8 tok/s | — | 5.3G (843K) / 20.6G (3.38M) |
| SB-Q4_K_XL | 1.82 GiB | 0.0209 | 94.29% | 73.5 tok/s | 64.0 tok/s | 5.4G (863K) / 20.7G (3.40M) |
| SB-IQ4_XS | 1.74 GiB | 0.0327 | 93.00% | 77.5 tok/s | 62.6 tok/s | 5.5G (876K) / 20.8G (3.41M) |
| SB-Q3_K_XL | 1.60 GiB | 0.0808 | 88.89% | 75.2 tok/s | 63.1 tok/s | 5.6G (898K) / 20.9G (3.44M) |
| SB-IQ3_XXS | 1.50 GiB | 0.1585 | 84.28% | 77.1 tok/s | — | 5.7G (914K) / 21.0G (3.45M) |

Nota: el prefill (`pp2048`) se indica como `—` en todas las entradas. El KV cache Q8_0 es de 6.38 KiB/tok; el límite de contexto por petición es 125K tokens nativos.

## Requisitos de hardware

- VRAM estimada: desde ~1.5 GiB (SB-IQ3_XXS) hasta ~2.32 GiB (SB-Q8_0) solo para los pesos; suma el proyector BF16 (906 MiB) si se usa multimodalidad y el KV cache Q8_0 a 6.38 KiB/tok.
- GPU recomendadas: la model card solo mide en GB10 (Base y con decodificación especulativa). No se citan A100, H100 ni RTX 4090 en la información disponible.
- Cabe en GPU de consumidor: sí, con amplio margen, dado el tamaño de pesos (1.5–2.32 GiB); con 8G de memoria quedan 4.9G–5.7G disponibles para KV cache según cuantización.
- Opciones de despliegue: `llama.cpp` (llama-server), con flags documentados: `-ngl 99 -fa 1 -c 131072 -ctk q8_0 -ctv q8_0 --jinja --mmproj mmproj-LFM3-Omni-2B-BF16.gguf`.
- Latencia y throughput: en GB10, 59.3–77.5 tok/s en Base (tg128) y 50.1–64.0 tok/s con especulación `ngram-mod`, según la cuantización. No hay datos de latencia en otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM3-Omni-2B (SuperBolt Dynamic GGUF) | 1.73B | 125K nativos | other | Hugging Face (3.8K descargas) | Cuantizaciones GGUF con verificación KLD y proyector BF16 |
| LiquidAI/LFM3-Omni-2B | ~2B (modelo base) | 125K (heredado) | other | Hugging Face | Referencia BF16 del modelo base |
| Otros omni de 2B (p. ej. alternativas con audio/visión) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos verificables en la información proporcionada |

No se dispone de comparativas con benchmarks de rendimiento de modelos similares en la información proporcionada; la única comparación verificable es frente a su propio modelo base (BF16) mediante KLD.

## Limitaciones y advertencias

- Licencia `other`: hay que revisar los términos de LiquidAI/LFM3-Omni-2B antes de uso comercial; no se especifican restricciones concretas en la model card.
- Fidelidad de cuantización variable: las variantes por debajo de Q4_K_XL (sobre todo IQ3_XXS, 0.1585 KLD / 84.28% Top-1%) pueden degradar tareas sensibles; se recomienda Q4_K_XL o superior para uso general.
- Contexto: 125K tokens nativos por petición; los tokens agregados de KV (783K–914K en 8G) se reparten entre peticiones concurrentes, no son una ventana única.
- Multimodalidad: requiere cargar `mmproj-LFM3-Omni-2B-BF16.gguf`; sin él solo funciona texto.
- Sin benchmarks públicos: no hay MMLU, HumanEval ni GSM8K en la información, por lo que la calidad relativa frente a otros modelos no es verificable con datos.
- Idiomas y sesgos: no se documentan; asumir el comportamiento del modelo base LiquidAI.
- Riesgo de alucinación: no se cuantifica en la model card; aplican las precauciones habituales de modelos de 2B.
- El tag `conversational` y el pipeline `text-generation` no implican soporte verificado de tool calling ni de agentes.

## Enlaces

- Hugging Face: https://huggingface.co/superbolt-labs/LFM3-Omni-2B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Colección SuperBolt Labs: https://huggingface.co/collections/superbolt-labs/lfm3-omni-2b-6b32c9133720958fd53d37ee
- Recetas y lanzadores: https://github.com/superbolt-labs/recipes
- Recursos internos del repo (según la model card): `mmproj-LFM3-Omni-2B-BF16.gguf`, `model.imatrix.gguf`, `gguf_5domain_kld.json`, `SHA256SUMS.txt`
