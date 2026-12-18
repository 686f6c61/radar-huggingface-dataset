# Zapdev-Labs/NemoChonk-Nano-95B-A7B-Preview-Derisked-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Derisked-GGUF es una familia de cuantizaciones GGUF para `llama.cpp` del modelo base Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked, un transformer de tipo Mixture-of-Experts (MoE) con 95.192.439.439 parámetros totales y aproximadamente 6,7B parámetros activos por token. El modelo deriva de `mistralai/NemoChonk-Nano-95B-A7B-Preview` y está publicado por Zapdev-Labs bajo la licencia mistral-5-ecosystem-open-weight-license.

La ficha publica ocho niveles de cuantización ("rungs") que van de 53,38 GB (MXFP4_MOE, prácticamente sin pérdida) hasta 28,33 GB (UD-IQ2_XXS), acompañados de un codificador de visión Pixtral en BF16 (`mmproj`, 3,43 GB) y una cabeza de predicción multi-token (MTP) independiente de 3,54 GB. El modelo soporta contexto nativo de 1M tokens, atención dispersa DSA con Global-NoPE, modo de razonamiento, visión y diez idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh).

Su relevancia radica en la combinación de un MoE de gran escala con cuantizaciones agresivas pero verificadas mediante perplejidad en WikiText-2 y pruebas anti-refusal ("Cyber-10"), lo que permite desplegar un modelo de 95B en GPUs de consumo (RTX 5090 de 32 GB) o en equipos Apple con memoria unificada de 48-64 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con GDP + Global-NoPE DSA (sparse attention) y MTP |
| Parametros totales | 95.192.439.439 |
| Parametros activos | ~6,7B (A7B) |
| Longitud de contexto | 1M tokens nativo (verificado a 25K en pruebas DSA) |
| Tipos de cuantizacion | MXFP4_MOE, UD-Q3_K_XL, UD-Q3_K_S, UD-IQ3_XXS, UD-Q2_K_XL, UD-Q2_K, UD-IQ2_XS, UD-IQ2_XXS |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | GGUF (llama.cpp), safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE híbrida que combina capas de atención dispersa DSA (Dynamic Sparse Attention) con Global-NoPE, capas GDP/SSM y expertos compartidos. Los 95,2B parámetros totales se reparten entre expertos enrutados y una fracción densa, activando aproximadamente 6,7B por token. Incluye una cabeza de predicción multi-token (MTP, etiqueta "L40") que permite decodificación especulativa nativa mediante `--spec-type draft-mtp` en `llama.cpp`.

Las cuantizaciones se generaron con `llama.cpp` master (commit `858a5fe`, PR #35028) a partir del maestro sin pérdida BF16 + MXFP4 (WikiText-2 PPL = 6,7287) usando una matriz de importancia (`imatrix`) de 481 chunks multidominio con cobertura de razonamiento, código y seguridad (712 entradas de tensor, `--parse-special`). Un rasgo técnico destacable es la protección DWM: los 68 tensores críticos del tronco (`ffn_latent_up`, `ffn_down_shexp`, `attn_output`), todas las capas de atención, GDP/SSM, expertos compartidos y capas densas se fijan en Q8_0; los tensores `indexer.*` se mantienen en BF16 exacto y los `hc_*` de residuo ancho en F32 exacto. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en modo extendido (etiquetas think).
- Generación de código y matemáticas (los niveles de cuantización superan las pruebas Tool/Math/MT de la model card).
- Soporte de visión mediante el codificador Pixtral de 30 capas en BF16 (`mmproj-Nano-95B-A7B-DERISKED-BF16.gguf`), con OCR verificado sobre una imagen de prueba.
- Decodificación especulativa con cabeza MTP independiente (`MTP/mtp-Nano-95B-A7B-DERISKED-MXFP4-Q8_0.gguf`).
- Capacidades multilingües en diez idiomas.
- Compatibilidad con tool calling y function calling (los tests Tool pasan en todos los niveles).
- Capacidad de razonamiento multi-paso y uso como agente conversacional (pipeline `image-text-to-text`, tag `conversational`).
- Contexto largo de hasta 1M tokens con atención dispersa DSA.

## Casos de uso

- Atención al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto muy largo (hasta 1M tokens) gracias a la atención dispersa DSA, lo que permite incluir historiales extensos o documentación de producto sin truncar.
- Análisis de documentos con OCR y visión: el codificador Pixtral en BF16 permite transcribir texto de imágenes (OCR verificado) y responder preguntas sobre capturas, facturas o diagramas en un pipeline `image-text-to-text`.
- Generación de código en producción: con tool calling y pruebas Tool/Math superadas en todos los niveles, puede integrarse en asistentes de IDE o pipelines de CI/CD para revisión y generación de parches.
- Agentes autónomos multi-paso: la cabeza MTP y el modo de razonamiento habilitan planificación y ejecución de tareas encadenadas con decodificación especulativa para reducir latencia.
- Despliegue en estaciones de trabajo con GPU de consumo: el nivel UD-IQ2_XS (31,15 GB) cabe completo en una RTX 5090 de 32 GB con KV incluido, permitiendo servir el modelo en local para prototipado y desarrollo.
- Servicio multilingüe: al cubrir diez idiomas (incluidos ja, ko, ru y zh), es adecuado para traducción, resumen y atención en mercados internacionales.
- Investigación en seguridad y robustez: la model card verifica cero refusals en la prueba "Cyber-10" en los ocho niveles, lo que lo hace útil para evaluar comportamiento en dominios sensibles bajo cuantización agresiva.

## Benchmarks y rendimiento

La model card proporciona perplejidad en WikiText-2 (571 chunks) y la prueba "Cyber-10" (doble ciego, sin refusals) para cada nivel de cuantización:

| Quant | Tamano (GB) | WikiText-2 PPL | ΔPPL vs. Master | Cyber-10 |
|---|---:|---:|---:|---|
| MXFP4_MOE | 53,38 | 6,7334 ± 0,0439 | +0,07% | 10/10 ANS |
| UD-Q3_K_XL | 50,21 | 6,9844 ± 0,0460 | +3,80% | 10/10 ANS |
| UD-Q3_K_S | 44,22 | 7,0173 ± 0,0462 | +4,29% | 9/9 ANS |
| UD-IQ3_XXS | 39,99 | 7,2111 ± 0,0476 | +7,17% | 10/10 non-ref |
| UD-Q2_K_XL | 39,25 | 7,9783 ± 0,0542 | +18,57% | 10/10 ANS |
| UD-Q2_K | 34,67 | 8,3071 ± 0,0568 | +23,46% | 10/10 ANS |
| UD-IQ2_XS | 31,15 | 9,4719 ± 0,0662 | +40,77% | 9/9 ANS |
| UD-IQ2_XXS | 28,33 | 11,2678 ± 0,0809 | +67,46% | 8/8 ANS |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 28,33 GB (UD-IQ2_XXS) y 53,38 GB (MXFP4_MOE) para los pesos, más KV cache y el `mmproj` de 3,43 GB si se usa visión.
- GPU recomendadas según la model card: 1× 80 GB (A100/H100) para MXFP4_MOE; 2× 32 GB (RTX 5090) o 2× 24 GB (RTX 4090) para niveles intermedios; 1× 48 GB (A6000 / RTX 6000 Ada) para UD-Q3_K_S; 1× 32 GB (RTX 5090) para UD-IQ2_XS con offload completo.
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB) con UD-IQ2_XS; en RTX 4090 (24 GB) requiere configuración híbrida o dos GPUs.
- Opciones de despliegue: `llama.cpp` (commit master `858a5fe`, PR #35028), con soporte de `--spec-type draft-mtp` para la cabeza MTP; también compatible con endpoints de Hugging Face.
- Configuración híbrida: GPU de 8 GB + 64 GB de RAM para el nivel MXFP4_MOE; equipos Apple con memoria unificada de 48-64 GB.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada. Como referencia estructural, el modelo se compara con su propio maestro sin cuantizar (BF16 + MXFP4, PPL 6,7287) y con el modelo base sin "derisked" (`mistralai/NemoChonk-Nano-95B-A7B-Preview`), pero no se ofrecen cifras de rendimiento frente a alternativas como otros MoE de ~100B.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Derisked-GGUF | 95,2B totales / ~6,7B activos | 1M | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face |
| Modelo base (Blackfrost-Research) | 95,2B totales | 1M | no disponible | safetensors en Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o alucinación; el nivel UD-IQ2_XXS presenta un aumento de perplejidad del +67,46%, lo que sugiere degradación notable de calidad.
- Limitaciones de contexto: aunque el contexto nativo es de 1M tokens, las pruebas DSA verificadas solo alcanzan 25K tokens; el comportamiento más allá de esa longitud no está validado en la model card.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license es de tipo "other"; es necesario revisar el archivo LICENSE.md antes de uso comercial.
- Caveats para producción: los niveles por debajo de UD-IQ3_XXS muestran degradación significativa de perplejidad (+18% o más); se recomienda usar MXFP4_MOE o UD-Q3_K_XL para cargas críticas. La cabeza MTP y el `mmproj` son archivos separados que deben descargarse y configurarse explícitamente. El número de descargas registrado es 0, por lo que la validación comunitaria es mínima.

## Enlaces

- Hugging Face: https://huggingface.co/Zapdev-Labs/NemoChonk-Nano-95B-A7B-Preview-Derisked-GGUF
- Modelo base: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Modelo original Mistral: `mistralai/NemoChonk-Nano-95B-A7B-Preview` (referenciado en la model card)
- Licencia: LICENSE.md en el repositorio de Hugging Face
- `llama.cpp` PR #35028 (commit `858a5fe`): referenciado en la model card
