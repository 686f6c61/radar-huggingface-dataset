# randomllama/DeepSeek-V4.1-Flash-EAQ216-HotBP-TP2

## Resumen

DeepSeek-V4.1-Flash-EAQ216-HotBP-TP2 es un repositorio de artefactos de calibración y perfiles de reproducción para el modelo DeepSeek-V4.1-Flash, publicado por el usuario randomllama bajo licencia Apache-2.0. No contiene pesos del modelo: su tamaño total es inferior a 3 MiB y se compone de ficheros JSON de calibración, un whitepaper de 15 páginas, kernels CUDA `sm_121a`, parches de código y recetas de despliegue.

El objetivo del repositorio es documentar y permitir reproducir un pipeline de cuantización EXL3 (EAQ216, 2.9–3.0 bits por peso) con decodificación especulativa y enrutamiento MoE disperso sobre dos NVIDIA DGX Spark (`2 x GB10`, límite físico de 546 GB/s en LPDDR5x), alcanzando entre 1.151 y 1.272 GB/s en C1 y entre 2.188 y 2.326 GB/s en C8 de ancho de banda efectivo de clúster. Los pesos base deben obtenerse por separado desde `deepseek-ai/DeepSeek-V4.1-Flash` (MIT) y los packs EXL3 de `Mia-AiLab`, y transcodificarse localmente en unos 15 minutos.

Su relevancia radica en que documenta con detalle empírico (rankings de energía por experto, sondas de supervivencia para especulación en capa 15, auditorías de perturbación de logits) cómo exprimir hardware Blackwell de gama de escritorio para servir un MoE de gran escala, incluyendo resultados negativos y problemas abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts disperso (sparse MoE), 40 capas x 384 expertos segun los artefactos de ranking |
| Parametros totales | no disponible |
| Parametros activos | no disponible (top-64 expertos citados en el ranking de energia, 16,7 % del total) |
| Longitud de contexto | 1M (pool de contexto citado en la model card) |
| Tipos de cuantizacion | EXL3 EAQ216 a 2,9–3,0 bpw; atencion a 5,0 bpw; `lm_head` 4,0 bpw (`HeadK4`) frente a 6,0 bpw exacto; sombra draft de 64 expertos a 2 bits |
| Idiomas soportados | en, code |
| Licencia | Apache-2.0 (artefactos); pesos base MIT |
| Formato de pesos | No incluidos en el repo (artefactos JSON, PDF, CUDA, parches); los pesos base se obtienen de los repos upstream |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de tipo Mixture-of-Experts disperso con 40 capas y 384 expertos por capa, según los ficheros `expert_energy_ranking_25841tok.json` y `p18_expert_ranking_384.json`. El repositorio no describe el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO): esa información no está disponible en la documentación proporcionada.

Las innovaciones técnicas documentadas se centran en la inferencia y la cuantización: enrutamiento MoE acoplado con seis primitivas (`dsv41_coupled_moe_routing.cuh`), transcodificación EAQ216 (`k2_transcode_eaq216.cu`), decodificación especulativa con una sonda de supervivencia entrenada en la capa 15 (AUROC 0,8012 en held-out frente a 0,7851 solo con confianza), un manifiesto de precisión adaptativo por capa con reasignación a 3 bits que reduce el NLL ABBA en 0,05856 nats (de 0,90267 a 0,84411), y una auditoría de perturbación de 64,64 M de logits sobre `HeadK4` con coseno 0,9959 y SQNR de 20,84 dB. El ranking empírico de energía muestra que el top-64 de expertos (16,7 %) concentra el 69,63 % de la energía de enrutamiento (mínimo 61,49 %, máximo 77,14 %).

## Capacidades

- Generación de texto en inglés y código, según los idiomas declarados.
- Razonamiento y matemáticas: no hay evidencia específica en la documentación proporcionada; no disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el contexto de 1M y la decodificación especulativa lo hacen viable.
- Capacidades multilingües: limitadas a inglés y código.
- Capacidad especial: decodificación especulativa con sonda de supervivencia en capa 15 y sombra draft de 64 expertos a 2 bits; cuantización adaptativa por capa con reasignación a 3 bits.
- No se mencionan capacidades de visión ni audio.

## Casos de uso

- Servicio de inferencia MoE en clúster de dos DGX Spark: el repositorio incluye perfiles de lanzamiento TP=2 saneados (`T5` Balanced, `T2` Pros) para reproducir 1.151–1.272 GB/s en C1 y 2.188–2.326 GB/s en C8 con 0 Xids, adecuado para equipos que quieran servir el modelo en hardware Blackwell de gama de escritorio.
- Investigación en cuantización extrema: los rankings de energía por experto y los manifiestos de precisión permiten estudiar reasignación de bits por capa y validar el impacto en NLL (reducción de 0,05856 nats) antes de desplegar.
- Decodificación especulativa en producción: la sonda de supervivencia de capa 15 (AUROC 0,8012) sirve para decidir cuándo aceptar borradores y reducir latencia en generación de código.
- Auditoría de calidad de cuantización: el bundle `head_k4_margin_calibration.json` permite verificar que `HeadK4` a 4,0 bpw mantiene coseno 0,9959 y SQNR 20,84 dB frente al `lm_head` exacto de 6,0 bpw.
- Reproducción de resultados científicos: el whitepaper (DOI Zenodo 10.5281/zenodo.25069232) y los bundles `.rbz` firmados con Ed25519 (28/28 válidos en ReceiptBench) permiten replicar las mediciones de ancho de banda efectivo.
- Integración en motores de inferencia: los parches de 26 ficheros (+7.146 / -467 líneas) y la guía de portabilidad para vLLM, SGLang, ExLlamaV3 y TRT-LLM facilitan adaptar las primitivas de enrutamiento acoplado a otros runtimes.
- Análisis de coste energético de enrutamiento: el ranking de 25.841 tokens sin fuga permite estimar qué expertos dominan el consumo y planificar sombras draft o políticas de caché.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Ancho de banda efectivo C1 | 1.151–1.272 GB/s | 2 x GB10, límite físico 546 GB/s LPDDR5x |
| Ancho de banda efectivo C8 | 2.188–2.326 GB/s | 2 x GB10 |
| NLL ABBA (antes / después reasignación 3-bit) | 0,90267 -> 0,84411 nats | Reducción de 0,05856 nats |
| AUROC sonda capa 15 | 0,8012 (held-out) vs 0,7851 conf-only | Decodificación especulativa |
| Coseno `HeadK4` vs `lm_head` exacto | 0,9959 | Auditoría de 64,64 M logits |
| SQNR `HeadK4` | 20,84 dB | Delta_max 1,4127, max_mism_margin 0,8054 |
| Concentración de energía top-64 expertos | 69,63 % (min 61,49 %, max 77,14 %) | 25.841 tokens sin fuga |
| RigMark / needles / C4 | 15/15, 24/24, 150,7 | Manifiesto de precisión Phase 18.3 |
| ReceiptBench Harness | 28/28 válidos | Bundles `c849587b` y `bcaa79a4` |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el manifiesto de precisión indica 100,64 GiB por rango; el layout de RankCache reporta 95,24 GB/rango base más 3,74 GB de overlays, con 14–16 GiB libres por Spark tras 972K de contexto.
- GPU recomendadas: dos NVIDIA DGX Spark (`2 x GB10`, arquitectura Blackwell, `sm_121a`); el repositorio está optimizado para este clúster.
- Cabe en GPU de consumo: no hay datos para RTX 4090 u otras; el despliegue documentado requiere el clúster de dos GB10.
- Opciones de despliegue: guía de portabilidad para vLLM, SGLang, ExLlamaV3 y TRT-LLM; kernels CUDA `sm_121a` propios; playbook turnkey `dgx-spark-dsv41-1000gbs-recipe`.
- Latencia y throughput: ancho de banda efectivo de 1.151–1.272 GB/s en C1 y 2.188–2.326 GB/s en C8; latencia por token no disponible.
- Transcodicación local de pesos base: aproximadamente 15 minutos en 2x GB10.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-EAQ216-HotBP-TP2 (este repo) | no disponible (MoE 40x384) | 1M | EXL3 EAQ216 2,9–3,0 bpw | Apache-2.0 (artefactos) | Solo artefactos de calibración, sin pesos |
| deepseek-ai/DeepSeek-V4.1-Flash | no disponible | no disponible | pesos base | MIT | Modelo base upstream |
| Mia-AiLab/DeepSeek-V4.1-Flash-EXL3-3.0bpw | no disponible | no disponible | EXL3 3,0 bpw | MIT | Pack EXL3 upstream |
| Mia-AiLab/DeepSeek-V4.1-Flash-1017-EXL3-EAQ-v1.1-2.9-bpw | no disponible | no disponible | EXL3 EAQ v1.1 2,9 bpw | MIT | Pack EXL3 upstream |

No se dispone de datos de benchmarks comparativos frente a modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es imprescindible obtener los modelos base y los packs EXL3 de sus repos upstream y transcodificarlos localmente.
- Idiomas limitados a inglés y código; no hay soporte multilingüe declarado.
- La cuantización a 2,9–3,0 bpw y la sombra draft a 2 bits introducen pérdida de precisión medible (NLL ABBA de 0,84411 nats tras optimización); no es equivalente al modelo en precisión completa.
- La auditoría de `HeadK4` muestra Delta_max de 1,4127 y max_mism_margin de 0,8054, lo que implica posibles discrepancias en logits frente al `lm_head` exacto.
- Riesgo de alucinación: no evaluado en la documentación proporcionada; no disponible.
- Sesgos conocidos: no documentados; no disponible.
- Restricciones de licencia: los artefactos son Apache-2.0, pero los pesos base y packs EXL3 son MIT; verificar el cumplimiento de ambas licencias en uso comercial.
- Problemas abiertos reconocidos por el autor: bloqueo de smem en HBP-3, techo de prosa en MTP, fusión de epílogo CX7 y alineación MTP de `Mia-1017`.
- Hardware muy específico: los kernels `sm_121a` y los perfiles TP=2 están orientados a DGX Spark/GB10; la portabilidad a otras GPU no está validada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; la madurez comunitaria es baja.

## Enlaces

- Hugging Face: https://huggingface.co/randomllama/DeepSeek-V4.1-Flash-EAQ216-HotBP-TP2
- DOI Hugging Face: https://doi.org/10.57967/hf/12356
- Whitepaper en Zenodo: https://doi.org/10.5281/zenodo.25069232
- Repositorio GitHub de código y whitepaper: https://github.com/random-llama/spark-1000gbs-moe
- Playbook turnkey: https://github.com/random-llama/dgx-spark-dsv41-1000gbs-recipe
- ReceiptBench comparativa: https://receiptbench.dev/compare?a=c849587b-a8e8-435c-9eb6-d2122078442e&b=bcaa79a4-d745-4582-9a17-88d3e8607397
- Issue upstream relacionado: https://github.com/ashhart/TensorFold/issues/7504
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Modelo base 1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Pack EXL3 3.0 bpw: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-EXL3-3.0bpw
- Pack EXL3 EAQ v1.1 2.9 bpw: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1017-EXL3-EAQ-v1.1-2.9-bpw
