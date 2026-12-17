# samcharles93/d1-2B-MCF

## Resumen

d1-2B-MCF es una compilación en formato MCF (Model Container Format) del modelo base LiquidAI/d1-2B, publicada por el usuario samcharles93 para su uso con el runtime Mantle. El modelo original es un "decision model" de tipo System One desarrollado por LiquidAI, orientado a tareas de clasificación, extracción estructurada y calibración de decisiones, no a generación libre de texto. La compilación cuantiza los pesos BF16 originales a formatos q8 y nq4-32 (GPTQ) para reducir el espacio en disco y la VRAM necesaria en despliegues edge.

La relevancia de esta ficha radica en que documenta una variante cuantizada con verificación de integridad (manifiestos BLAKE3), calibración embebida y métricas de paridad frente al oráculo float32 oficial. El modelo conserva 100% de exactitud en decisiones, spans y rutas JSON pointer en la suite de evaluación del autor, con latencias de 18 a 72 ms por forward pass en una GPU consumer de 4 GiB. La arquitectura subyacente combina bloques de atención con convoluciones cortas depthwise (herencia de la familia LFM3 de LiquidAI) y un tower de visión, con 2B parámetros totales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención y convoluciones cortas depthwise (familia LFM3), más tower de visión |
| Parametros totales | 2B (modelo base LiquidAI/d1-2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (8-bit simétrico por bloques), nq4-32 (4-bit no uniforme de 16 niveles con escalas BF16 por grupo de 32, GPTQ con damp 0.3 y act-order), bf16 keep para normas, biases y kernels depthwise |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16 idiomas) |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | MCF (Model Container Format), contenedores alineados a 64 bytes con manifiesto integrity.v1 y calibration.json embebido en AuxData |

Variantes publicadas:

| Fichero | Tamano | Bytes | bpw medio | Asignacion |
|---|---:|---:|---:|---|
| d1-2B.q8.mcf | 1.92 GiB | 2.056.528.512 | 8.58 | q8 uniforme en los 239 tensores 2-D |
| d1-2B.nq4-32-q8.mcf | 1.38 GiB | 1.477.187.928 | 6.16 | GPTQ nq4-32 en FFN/conv + q8 en embeddings, toda la atención y tower de visión |

## Arquitectura y entrenamiento

El modelo base LiquidAI/d1-2B pertenece a la familia LFM3 de LiquidAI y combina bloques de atención multi-cabeza con convoluciones cortas depthwise (los tensores conv.in_proj, conv.out_proj y conv.conv presentes en el mapa de precisión confirman esta arquitectura híbrida). El modelo incluye además un vision_tower y un multi_modal_projector, lo que indica capacidad multimodal de entrada visual. Los pesos originales están en BF16 (3.59 GiB, 424 tensores) y la compilación MCF los reorganiza en 239 tensores 2-D cuantizados más 185 tensores BF16 preservados (normas RMSNorm, biases y kernels depthwise de convolución, 977 KiB en total).

La cuantización nq4-32 se calibró con GPTQ sobre 8.192 tokens de mezcla de matemáticas, código, documentación y chat, con damp 0.3 y act-order, bajo un presupuesto de 1.200 MiB para el backbone de lenguaje. La asignación mantiene en q8 todos los bloques de atención (55 proyecciones q/k/v/o/gate), los embeddings atados, 12 de 13 conv.out_proj, 5 de 13 conv.in_proj, 5 de 24 feed_forward.w2 y los 85 tensores 2-D del tower de visión y del proyector multimodal. Los pares w1/w3 de las 24 capas FFN se mantienen emparejados en nq4-32 para la ruta fusionada gate+up+act+quant. No se dispone de información sobre el dataset de entrenamiento original, número de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Clasificación de texto y decisiones calibradas mediante el endpoint nativo POST /v1/decisions de Mantle.
- Extracción estructurada de spans, números, fechas y rutas JSON pointer (RFC 6901) sin decodificación autoregresiva (forward pass único con atención completa enmascarada por set).
- Modos de decisión: noul (sin etiqueta), choice (selección múltiple), score (puntuación) y estimate (cuadrícula numérica con intervalo).
- Procesamiento empaquetado de múltiples preguntas en un solo pase (set pass), con máscara de atención por conjunto.
- Capacidad multimodal de entrada gracias al vision_tower y multi_modal_projector incluidos en los pesos.
- Soporte multilingüe en 16 idiomas (en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl).
- Calibración de probabilidades verificada frente al oráculo float32 oficial (diferencia máxima de 8,20e-3 en el peor caso del suite de paridad).
- No se menciona soporte de tool calling, function calling ni razonamiento multi-paso agéntico en la información disponible.

## Casos de uso

- Clasificación de documentos en pipelines de ingesta: el modelo puede asignar etiquetas (modo choice) a fragmentos de texto en un solo forward pass de 18 a 36 ms, adecuado para clasificación de alta frecuencia en servidores edge con GPU de 4 GiB.
- Extracción de campos estructurados de contratos o formularios: mediante el modo set con múltiples lecturas pointer (text/number/date), extrae hasta 4 campos por pase con rutas JSON pointer verificadas, útil para digitalización documental.
- Enrutamiento de consultas en atención al cliente: el modo noul permite decidir la categoría de una consulta entrante en 19 ms, integrándose como primer filtro antes de un LLM generativo.
- Estimación de valores numéricos con intervalo de confianza: el modo estimate con cuadrícula numérica sirve para tareas de scoring de riesgo o priorización donde se necesita una probabilidad calibrada, no texto libre.
- Evaluación de calidad o moderación de contenido: la calibración de logits (paridad float32 con deriva máxima de 8,20e-3) permite usar el modelo como clasificador de seguridad con umbrales fiables.
- Procesamiento multimodal en edge: el vision_tower incluido permite clasificar o extraer información de imágenes combinadas con texto en dispositivos con presupuesto de VRAM reducido (1,38 GiB en nq4-32-q8).
- Verificación de integridad en despliegues regulados: los manifiestos BLAKE3 embebidos (integrity.v1) permiten auditar que los pesos no han sido alterados mediante mantle verify --require-integrity.

## Benchmarks y rendimiento

Paridad System One frente al oráculo float32 oficial de LiquidAI/d1-2B (RTX 3050 Laptop 4 GiB, backend CUDA):

| Variante | Tamano | Decisiones/spans/rutas/intervalos exactos | Diff max single_noul | Diff max set 3Q | Diff max multi + 4 lecturas | Diff grid estimate |
|---|---:|---:|---:|---:|---:|---:|
| d1-2B.q8.mcf | 1.92 GiB | 4/4 (100%) | 1,71e-5 | 4,97e-3 | 8,20e-3 | 0,00e0 |
| d1-2B.nq4-32-q8.mcf | 1.38 GiB | 4/4 (100%) | 2,58e-5 | 4,84e-3 | 6,26e-2 | 0,00e0 |

KL de siguiente token en held-out (1.023 posiciones, PPL de referencia 15,6308):

| Variante | Tamano | KL media | KL mediana | KL p99 | KL max | Top-1 agree | PPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| d1-2B.q8.mcf | 1.92 GiB | 0,00167 | 0,00104 | 0,01146 | 0,03451 | 97,17% | 15,6026 |
| d1-2B.nq4-32-q8.mcf | 1.38 GiB | 0,03210 | 0,01564 | 0,24573 | 1,35269 | 90,32% | 15,4351 |

Latencia mediana de servidor (5 ejecuciones en caliente, RTX 3050 Laptop 4 GiB, forward pass único sin decodificación):

| Caso | Tokens | d1-2B.q8.mcf | d1-2B.nq4-32-q8.mcf |
|---|---:|---:|---:|
| Single noul | 42 | 19,17 ms | 18,24 ms |
| Estimate grid (number + interval) | 55 | 21,27 ms | 19,52 ms |
| Set empaquetado 3 preguntas (noul + choice + score) | 125 | 35,24 ms | 35,81 ms |
| Multi-label choice + 4 lecturas pointer (text/number/date) | 256 | 71,60 ms | 71,10 ms |

## Requisitos de hardware

- VRAM estimada: 1,92 GiB para d1-2B.q8.mcf y 1,38 GiB para d1-2B.nq4-32-q8.mcf (tamaño de los contenedores; la VRAM efectiva incluye overhead del runtime).
- GPU recomendadas: cualquier GPU con al menos 4 GiB de VRAM; el autor midió latencias en una NVIDIA RTX 3050 Laptop de 4 GiB.
- Cabe en GPU consumer: sí, en GPUs de gama media y baja con 4 GiB o más (RTX 3050, RTX 3060, RTX 4060, etc.).
- Opciones de despliegue: exclusivamente el runtime Mantle (repositorio samcharles93/mantle, commit 5d30b41 o posterior) con soporte nativo D1/System One; endpoints POST /v1/systemone y POST /v1/decisions. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 18-72 ms por forward pass según el caso (42 a 256 tokens) en RTX 3050 Laptop 4 GiB; el modelo no decodifica tokens, por lo que el throughput se mide en decisiones por segundo (aproximadamente 14-55 decisiones/s según el caso).
- Verificación de integridad: mantle verify ./d1-2B.q8.mcf --require-integrity.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la información proporcionada. La única comparación interna disponible es entre las dos variantes cuantizadas (q8 frente a nq4-32-q8), donde q8 ofrece menor deriva de calibración (KL media 0,00167 frente a 0,03210) a cambio de 552 MiB adicionales de disco y VRAM.

| Variante | Tamano | Paridad exacta | KL media | Latencia single noul | Licencia |
|---|---:|---:|---:|---:|---|
| d1-2B.q8.mcf | 1.92 GiB | 4/4 | 0,00167 | 19,17 ms | lfm1.0 |
| d1-2B.nq4-32-q8.mcf | 1.38 GiB | 4/4 | 0,03210 | 18,24 ms | lfm1.0 |
| Modelos externos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está diseñado como decision model (System One) y no como generador de texto libre; no debe usarse para generación autoregresiva de respuestas largas.
- La cuantización nq4-32 introduce mayor deriva en probabilidades (diff máxima de 6,26e-2 en el caso multi + 4 lecturas frente a 8,20e-3 del q8) y menor acuerdo top-1 (90,32% frente a 97,17%); para aplicaciones sensibles a calibración se recomienda la variante q8.
- La licencia LFM Open License v1.0 impone restricciones de uso comercial; es necesario revisar el texto completo de LICENSE antes de desplegar en producción.
- No se dispone de información sobre sesgos del modelo base, riesgo de alucinación en tareas de extracción, ni límites de contexto documentados.
- El despliegue requiere el runtime Mantle en una versión específica (commit 5d30b41 o posterior); no hay compatibilidad documentada con ecosistemas estándar como Hugging Face Transformers, vLLM o llama.cpp.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación es 2026-12-17; se trata de una publicación reciente sin validación comunitaria.
- El autor de la compilación (samcharles93) no es LiquidAI; los pesos originales proceden del commit 8d1a2371d74692795ed438fef5c425f2978c80f0 de LiquidAI/d1-2B, pero la cuantización y el empaquetado MCF son responsabilidad del publicador.
- La longitud de contexto no está documentada en la información disponible; los casos medidos llegan a 256 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samcharles93/d1-2B-MCF
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Repositorio Mantle: https://github.com/samcharles93/mantle
- Especificación del formato MCF: https://github.com/samcharles93/mantle/blob/main/model-container-file.md
