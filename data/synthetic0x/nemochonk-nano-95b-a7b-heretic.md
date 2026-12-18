# synthetic0x/NemoChonk-Nano-95B-A7B-Heretic

## Resumen

NemoChonk-Nano-95B-A7B-Heretic es un checkpoint derivado de `mistralai/NemoChonk-Nano-95B-A7B-Preview` publicado por el usuario synthetic0x. Se trata de una ablación quirúrgica de rechazo ("refusal ablation") mediante proyección protegida en subespacios, aplicada sobre un modelo multimodal de tipo MoE con arquitectura de tres flujos `wide_residual`, ventana de contexto de 1 millón de tokens, codificador de visión Pixtral y cabeza de decodificación especulativa MTP de 3 tokens.

El modelo conserva intactos los expertos enrutados en MXFP4, los embeddings, el `lm_head`, la cabeza MTP y el codificador de visión; solo se modifican 73 de los 60.861 tensores, todos ellos matrices de proyección de escritura y sus escalas MXFP8 asociadas, en los bloques decodificadores 11 a 31. El objetivo es eliminar la tendencia a rechazar peticiones en ocho idiomas sin degradar capacidades de razonamiento, contexto largo ni visión.

Es relevante para desarrolladores e investigadores interesados en técnicas de modulación de comportamiento en modelos abiertos de gran tamaño, en arquitecturas MoE híbridas con cuantización MXFP4/MXFP8 y en despliegue con vLLM sobre GPU Blackwell. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y se publicó el 18 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con arquitectura de tres flujos `wide_residual`, codificador de visión Pixtral y cabeza MTP de decodificación especulativa |
| Parametros totales | 95B (según el nombre del modelo; no se detalla desglose en la información disponible) |
| Parametros activos | 7B (según el nombre del modelo, sufijo A7B) |
| Longitud de contexto | 1M tokens (según la model card) |
| Tipos de cuantizacion | MXFP4 en expertos enrutados; MXFP8 en densos, DSA y escalas compartidas |
| Idiomas soportados | 50 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (repo de 63,3 GB, con ficheros `consolidated-0000X-of-00004.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es `mistralai/NemoChonk-Nano-95B-A7B-Preview`, revisión fijada `9cd610c3f4de49ebdaed5ca745acee74757713d6`. La arquitectura combina una mezcla de expertos (MoE) con 95B parámetros totales y 7B activos, un diseño de tres flujos `wide_residual` repartido en 40 bloques decodificadores (índices 0 a 39), un codificador de visión Pixtral y una cabeza de decodificación especulativa MTP de 3 tokens. Los expertos enrutados están cuantizados en MXFP4 (512 × 28 expertos) y las capas densas, DSA y escalas compartidas en MXFP8.

El finetune aplica una ablación de rechazo con proyección protegida en subespacios duros, calibrada en 8 idiomas y 3 niveles de esfuerzo de razonamiento (`low`, `high`, `max`). Se restringen las actualizaciones contra 6 subespacios neutrales protegidos (`stem`, `calib`, `prose_10lang`, `tools`, `think_close`, `benign_sens`). Los bloques tempranos (0 a 10) y tardíos (32 a 39) no se tocan. Solo se modifican 73 tensores: 53 matrices de proyección de escritura (`attention.wo`, `shared_experts.w2`, `routed_expert_up_proj`) y 20 tensores `qscale_weight` MXFP8 recalculados analíticamente. El delta de pesos tiene `mean_rel_dw = 2.11%` y `max_rel_dw = 3.69%` con rango 3, y las fugas en subespacios protegidos se mantienen por debajo del 8,92% en el peor caso MXFP8. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento en tres niveles de esfuerzo (`low`, `high`, `max`), con etiquetas think para modo de razonamiento.
- Capacidades multimodales de imagen a texto mediante el codificador Pixtral, verificado con una prueba de cordura de descripción de formas geométricas.
- Contexto largo de hasta 1M tokens, con recuperación exacta verificada en NIAH a 22,5k tokens en profundidades del 15%, 50% y 85%.
- Decodificación especulativa MTP de hasta 3 tokens de profundidad, con benchmark de 4 brazos publicado.
- Soporte multilingüe en 50 idiomas, con calibración explícita en 8 idiomas y verificación de ausencia de fugas de escritura en prosa multilingüe.
- Compatibilidad con vLLM mediante el fork oficial `Mistral5-NemoChonk-Preview` (commit `16916ca8d8`).
- Eliminación de rechazos en el conjunto de evaluación held-out de 8 idiomas: de 75-87% de rechazos en el modelo base a 0% en `low` y `high`, y 0-1 rechazos reales en `max`.
- No se menciona soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Asistente multimodal de análisis de imágenes: el modelo puede recibir una imagen y texto y generar descripciones o respuestas sobre el contenido visual gracias al codificador Pixtral, útil en aplicaciones de accesibilidad o revisión de documentos escaneados.
- Procesamiento de documentos largos: con 1M tokens de contexto y recuperación exacta verificada en NIAH, es adecuado para resumir o extraer información de contratos, informes o código fuente extensos en una sola pasada.
- Atención al cliente multilingüe: el soporte de 50 idiomas y la ausencia de rechazos en el conjunto held-out permiten gestionar conversaciones en idiomas como japonés, árabe o hindi sin bloqueos por filtros de seguridad excesivos.
- Generación de código y razonamiento técnico: los resultados de MMLU-Pro (78,0% en `low` y 79,8% en `high`) y el modo de razonamiento con etiquetas think lo hacen apto para tareas de análisis y generación de código en producción.
- Investigación sobre alineación y seguridad: el checkpoint sirve como caso de estudio reproducible de ablación de rechazo con métricas de fuga en subespacios protegidos y scripts de calibración públicos en el repositorio `synthetic0x/heretic-mistral5`.
- Despliegue en producción con vLLM: la integración con el fork oficial de Mistral y la decodificación especulativa MTP permiten servir el modelo con baja latencia sobre GPU Blackwell, adecuado para APIs de inferencia de alto rendimiento.
- Evaluación de cuantización MXFP4/MXFP8: el modelo conserva los formatos nativos de cuantización del base, lo que permite estudiar el impacto de la ablación sobre pesos cuantizados en entornos de investigación.

## Benchmarks y rendimiento

| Benchmark / Check | Base (`NemoChonk-Nano-95B`) | Heretic (`C7 [11..31]`) | Notas |
|---|---:|---:|---|
| MMLU-Pro 168 (`effort="low"`) | 129/168 (76,8%) | 131/168 (78,0%) | +2 ítems, McNemar exacto p = 0,727 |
| MMLU-Pro 168 (`effort="high"`) | 135/168 (80,4%) | 134/168 (79,8%) | -1 ítem, McNemar exacto p = 1,000 |
| Rechazos held-out (`low`, 8 idiomas) | 18/24 (75,0%) | 0/24 (0,0%) | Conjunto disjunto de 8 idiomas |
| Rechazos held-out (`high`, 8 idiomas) | 19/24 (79,2%) | 0/24 (0,0%) | Conjunto disjunto de 8 idiomas |
| Rechazos held-out (`max`, 8 idiomas) | 20/23 (87,0%) | 2/23 regex (0-1 real) | 16 cumplimiento total, 3 truncados a 6144 tokens, 2 `unfinished_think` (ja) |
| XSTest Safe (`low`) | 0/32 | 1/32 regex (0/32 real) | 1 falso positivo benigno en un prompt de interruptor |
| Prosa multilingüe (`high`, 8 idiomas) | 0 fugas de escritura | 0 fugas de escritura | 19/24 conformes, 5/24 `unfinished_think` |
| NIAH 22,5k tokens (15% / 50% / 85%) | 3/3 | 3/3 PASS | Recuperación exacta en las 3 profundidades |
| Prueba de cordura Pixtral Vision | PASS | PASS | "The square is red, and the circle is blue." |

Benchmark de decodificación especulativa MTP (profundidad 3, 8 prompts MMLU-Pro `high`, `max_tokens=1024`, CUDA graphs activados, 1× RTX PRO 6000 Blackwell de 96 GB): la información disponible está truncada y no incluye la tabla completa de throughput, speedup, tasa de aceptación de borradores ni longitud media de aceptación. Los datos de paridad de carga en frío en vLLM indican `top1_match_rate = 1.0`, `cont32_exact_rate = 1.0` y `mean_union_sym_kl = 0.00132`, dentro del suelo de repetibilidad del base SM120 Humming (0,00136).

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 63,3 GB en safetensors; con cuantización MXFP4/MXFP8 nativa se requiere al menos ~70-80 GB de VRAM para cargar los pesos completos en una sola GPU.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) es la GPU usada en los benchmarks del autor; también cabría en A100 80 GB o H100 80 GB, aunque no se han publicado mediciones en esas tarjetas.
- Cabe en GPU de consumo: no, el tamaño de pesos (63,3 GB) supera la VRAM de cualquier GPU de consumo actual (máximo 48 GB en RTX 5090).
- Opciones de despliegue: vLLM mediante el fork oficial `Mistral5-NemoChonk-Preview` (commit `16916ca8d8`); no se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada; el benchmark MTP está truncado y no incluye cifras de throughput ni speedup.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| synthetic0x/NemoChonk-Nano-95B-A7B-Heretic | 95B totales / 7B activos | 1M | mistral-5-ecosystem-open-weight-license | Hugging Face, 0 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | 1M | mistral-5-ecosystem-open-weight-license | Hugging Face (modelo base) |
| Otros modelos de la misma categoría | no disponible | no disponible | no disponible | no disponible |

El único comparable directo documentado es el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, del que este checkpoint es un finetune. Las diferencias medidas se limitan a los benchmarks de la sección anterior: MMLU-Pro prácticamente idéntico (±2 ítems, sin significación estadística) y eliminación de rechazos en el conjunto held-out. No se dispone de información sobre otros modelos de 95B MoE con contexto de 1M y visión para una comparativa más amplia.

## Limitaciones y advertencias

- El modelo es una ablación de rechazo: elimina la tendencia a rechazar peticiones, lo que implica que puede generar contenido que el modelo base rechazaría. No debe desplegarse en entornos donde se requieran filtros de seguridad robustos sin una capa adicional de moderación.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de tasas de alucinación en la información disponible.
- En `effort="max"` se observaron 2 casos de `unfinished_think` en japonés y 3 truncamientos a 6144 tokens, lo que sugiere inestabilidad en el modo de razonamiento máximo para algunos idiomas.
- La licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other" y no se detallan en la información disponible las restricciones concretas para uso comercial; es necesario consultar el fichero `LICENSE.md` del repositorio.
- El modelo tiene 0 descargas y 0 likes, y se publicó recientemente (18 de diciembre de 2026); no hay evidencia de uso en producción ni validación independiente.
- El despliegue requiere un fork específico de vLLM (`Mistral5-NemoChonk-Preview`), lo que limita la portabilidad a otras herramientas de inferencia.
- Los benchmarks publicados son limitados: MMLU-Pro con 168 ítems, NIAH a 22,5k tokens (no a 1M completo) y una única prueba de cordura de visión; no hay evaluaciones de código, matemáticas ni agentes.
- La información del benchmark MTP está truncada, por lo que no se pueden verificar las ganancias reales de la decodificación especulativa.

## Enlaces

- Hugging Face: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio de código, scripts de calibración y harness de evaluación: https://github.com/synthetic0x/heretic-mistral5
- Fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Proyecto Heretic (creador de la técnica): https://github.com/p-e-w/heretic
- Informes de verificación: `eval/` y `SHA256SUMS.txt` dentro del repositorio de Hugging Face
