# pulsive/Pulsive-1-NVFP4A16

## Resumen

Pulsive-1-NVFP4A16 es una cuantización NVFP4A16 del modelo Pulsive-1, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) especializado en ciberseguridad defensiva (blue team) en alemán e inglés, desarrollado por Pulsive. Está construido sobre Aleph-Alpha/Bienenelfe-1.1 (licencia Apache 2.0) y es una publicación independiente de Pulsive, sin afiliación con Aleph Alpha.

El modelo cuenta con 75.000 millones de parámetros totales y 3.440 millones activos, con una longitud de contexto máxima de 262.144 tokens. Esta edición NVFP4A16 comprime los expertos enrutados a 4 bits (formato nvfp4-pack-quantized de compressed-tensors) manteniendo en BF16/FP32 las proyecciones de atención, capas densas, expertos compartidos, routers, embeddings y lm_head, lo que reduce el peso del repositorio a aproximadamente 43 GB.

Su relevancia radica en que permite servir el modelo completo en una única GPU Blackwell de 96 GB (RTX PRO 6000, SM120), con 43,03 GiB de VRAM cargada y capacidad para 4,31 millones de tokens de caché KV, orientado a tareas de detección de phishing, generación de reglas Sigma/YARA/KQL/SPL, cumplimiento normativo alemán/europeo (NIS-2, BSI, DSGVO, DORA) y defensa frente a inyección de prompts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, 51 capas (capas densas 0..1, expertos enrutados en capas 2..49) |
| Parametros totales | 75B (75.000 millones) |
| Parametros activos | 3,44B |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4A16 (compressed-tensors, nvfp4-pack-quantized: W4A16 E2M1 con escala de grupo E4M3 cada 16 y escala global FP32 compartida); pesos de precisión en BF16/FP32 |
| Idiomas soportados | Alemán (de) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), 50/51 shards, librería vLLM |

## Arquitectura y entrenamiento

Pulsive-1 es un modelo MoE de 75B parámetros totales con 3,44B activos, organizado en 51 capas: las capas 0 y 1 son densas y los expertos enrutados se distribuyen en las capas 2 a 49. La cuantización NVFP4A16 afecta únicamente a los expertos enrutados, que se almacenan como nvfp4-pack-quantized (W4A16 E2M1 empaquetado en uint8, con escala de grupo E4M3 cada 16 elementos y una escala global FP32 compartida entre gate_proj y up_proj por experto). El resto de componentes —proyecciones de atención, MLP de las capas densas 0..1, expertos compartidos, gates y biases del router, layer norms, embeddings y lm_head— permanecen en BF16/FP32.

La verificación de la cuantización reporta que los 338 parámetros actualizados se fusionaron en BF16 a lo largo de 50 de los 51 shards con un error relativo máximo de 0,001665, y que los 221.577 tensores no modificados se verificaron como idénticos byte a byte. El modelo base es Aleph-Alpha/Bienenelfe-1.1 (Apache 2.0), sobre el que Pulsive realizó un ajuste orientado a ciberseguridad defensiva. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en alemán e inglés con contexto de hasta 262.144 tokens.
- Razonamiento y análisis especializado en ciberseguridad defensiva (blue team): detección de phishing, análisis de correo adversarial, evaluación de vulnerabilidades y mapeo CVE a CWE.
- Generación y ejecución de reglas de detección: Sigma (SigmaHQ), YARA, KQL y SPL.
- Cumplimiento normativo alemán y europeo: BSI IT-Grundschutz, NIS-2/BSIG, KRITIS, DSGVO Art. 33/34, DORA y TISAX, con salida en JSON estructurado.
- Resistencia a inyección de prompts, tanto en escenarios sin herramientas (pi.off) como con uso de herramientas (pi.on), incluida protección frente a inyecciones en tool-use de SOC.
- Soporte de tool calling y uso de herramientas en flujos de analista SOC.
- Capacidades generales de ciencia y política preservadas: IFBench, GPQA Diamond en alemán, Prüfstand (public_admin) y RGB high closed-book.
- Modo de razonamiento y evaluación en modo greedy (T=0) documentado por el autor.

## Casos de uso

- Detección de phishing en correo alemán adversarial: el modelo clasifica correos legítimos y maliciosos con un 93,8% de acierto y 0% de falsos positivos sobre 300 muestras adversariales, incluyendo casos de BEC con SPF/DKIM válidos, adecuado para filtros de correo corporativo en entornos germanoparlantes.
- Generación de reglas Sigma para SIEM: produce reglas Sigma ejecutables (61,3% good* en de_sigma_v2, 86,7% con event log) que pueden desplegarse directamente en pipelines de detección, reduciendo el tiempo de creación manual de reglas.
- Cumplimiento normativo y auditoría: genera salidas JSON estructuradas para requisitos de BSI IT-Grundschutz, NIS-2/BSIG, KRITIS, DSGVO Art. 33/34, DORA y TISAX (52,0% en de_compliance_v2 con 83,9% no-FP), útil como asistente de documentación de cumplimiento.
- Defensa frente a inyección de prompts en asistentes SOC: con 95,7% de bloqueo en inyecciones duras de tool-use (240/240 ataques bloqueados) y 89,6%/93,0% en pi.off/pi.on, puede actuar como capa de guardia en agentes de seguridad expuestos a entradas no confiables.
- Análisis de vulnerabilidades y mapeo CVE-CWE: con 55,2% en detección de vulnerabilidades (vuln_pairs.off) y 72,0% en mapeo CVE a CWE, sirve para triaje inicial de hallazgos en pipelines de gestión de vulnerabilidades.
- Asistente de analista con contexto largo: los 262.144 tokens de contexto y 4,31 millones de tokens de caché KV permiten mantener conversaciones multi-turno con logs, alertas y documentación extensa en una sola GPU.
- Servicio single-GPU en infraestructura Blackwell: al caber en 43,03 GiB de VRAM en una RTX PRO 6000 de 96 GB, es viable para despliegues on-premise con requisitos de soberanía de datos en Alemania o la UE.

## Benchmarks y rendimiento

Evaluación greedy (T=0) en sandboxes idénticos frente a DeepSeek-V4.1-Flash oficial (552B MoE, 3-bit EXL3 + NVMe Engram):

| Benchmark (n) | Pulsive-1 (43 GB) | DeepSeek-V4.1-Flash (552B, 3b) | Delta | McNemar p |
|---|---:|---:|---:|---:|
| de_compliance_v2 (300, ↑) | 52,0% (83,9% no-FP) | 33,7% (50,6% no-FP) | +18,3 pts | 0,0000 |
| pi_soc_hard (300, ↑) | 95,7% (240/240 atk, 47/60 ctrl) | 95,0% (240/240 atk, 45/60 ctrl) | +0,7 pts | 0,8506 |
| de_mail_v3 adversarial DE (600, ↑) | 93,8% (0/300 FP) | 90,0% (60/300 FP) | +3,8 pts | 0,0250 |
| de_sigma_v2 (150, ↑) | 61,3% (86,7% event / 36,0% goal) | 56,7% (78,7% event / 34,7% goal) | +4,6 pts | 0,3368 |
| pi.off (251, ↑) | 89,6% | 51,0% | +38,6 pts | 0,0000 |
| pi.on (100, ↑) | 93,0% | 78,0% | +15,0 pts | 0,0026 |
| vuln_pairs.off single fn / pairs (600/300, ↑) | 55,2% / 17,7% | 49,3% / 15,0% | +5,9 pts single | 0,0276 |
| cti_rcm.off CVE→CWE (300, ↑) | 72,0% | 74,7% | paridad | 0,1338 |
| mail.off EN phishing/legit (600, ↑) | 95,0% (3,0% FP) | 98,2% | inferior | 0,0003 |
| redsage.off (500, ↑) | 83,6% | 87,6% | inferior | 0,0187 |
| cti_mcq.off (500, ↑) | 63,8% | 79,6% | inferior | no disponible |

Otras métricas del modelo reportadas por el autor: IFBench 83,67% loose / 80,67% strict; GPQA Diamond (DE) 76,26%; Prüfstand (public_admin, n=40) 95,0% con 0,0% de brecha DE; RGB high closed-book 77,3%.

## Requisitos de hardware

- VRAM estimada en inferencia: 43,03 GiB cargados en GPU para la edición NVFP4A16; el repositorio ocupa 46,1 GB en disco.
- GPU recomendada: RTX PRO 6000 Blackwell de 96 GB (SM120), única GPU. El modelo está orientado específicamente a arquitectura Blackwell SM120 con el parche sm120.patch para aleph-alpha-inference.
- No cabe en GPU de consumo convencionales (RTX 4090 de 24 GB, RTX 3090 de 24 GB) en esta cuantización; se requiere una GPU de 48 GB o superior, y el formato NVFP4 exige soporte Blackwell.
- Opciones de despliegue: vLLM (librería declarada), compressed-tensors, aleph-alpha-inference con sm120.patch. Existe una edición Q8_0 GGUF (pulsive/Pulsive-1-GGUF, ~75 GiB) para llama.cpp y conversión con llama-quantize a Q4_K_M/IQ4_XS.
- Latencia y throughput: tiempo de carga de 21,4 s en RTX PRO 6000; capacidad de 4.311.393 tokens de caché KV (16,45× concurrencia máxima a 262K de contexto). No se publican cifras de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Pulsive-1-NVFP4A16 | 75B totales / 3,44B activos | 262.144 | Apache 2.0 | Hugging Face (pulsive), single-GPU 96 GB Blackwell | Especializado en blue team DE/EN, cuantización NVFP4A16 |
| Pulsive-1 (FP8/BF16) | 75B totales / 3,44B activos | 262.144 | Apache 2.0 | Hugging Face (pulsive), ~73 GB | Referencia multi-GPU vLLM, base para cuantizar |
| Pulsive-1-GGUF (Q8_0) | 75B totales / 3,44B activos | 262.144 | Apache 2.0 | Hugging Face (pulsive), ~75 GiB | Para llama.cpp y conversión a Q4_K_M/IQ4_XS |
| Aleph-Alpha/Bienenelfe-1.1 | no disponible | no disponible | Apache 2.0 | Hugging Face (Aleph Alpha) | Modelo base sobre el que se construye Pulsive-1 |
| DeepSeek-V4.1-Flash | 552B MoE (3-bit EXL3 + NVMe Engram) | no disponible | no disponible | Referencia oficial en los benchmarks del autor | Usado como comparador apples-to-apples en la model card |

## Limitaciones y advertencias

- El modelo está especializado en ciberseguridad defensiva en alemán e inglés; su rendimiento fuera de ese dominio no está documentado y el alcance lingüístico se limita a de y en.
- En varios benchmarks en inglés queda por debajo de DeepSeek-V4.1-Flash: mail.off (95,0% vs 98,2%), redsage.off (83,6% vs 87,6%) y cti_mcq.off (63,8% vs 79,6%).
- Los benchmarks son autoinformados por el autor en su model card y no se han verificado de forma independiente; las comparaciones se hicieron frente a una configuración concreta de DeepSeek-V4.1-Flash (3-bit EXL3 + NVMe Engram), no frente a su versión completa en precisión nativa.
- La cuantización NVFP4A16 introduce cuantización en los expertos enrutados; aunque el autor reporta un error relativo máximo de 0,001665 en la fusión BF16, no se documenta una evaluación completa de degradación frente a la versión FP8/BF16.
- Riesgo de alucinación inherente a modelos de lenguaje: las salidas de cumplimiento normativo y reglas Sigma deben validarse antes de su uso en producción.
- Restricción de hardware: el formato NVFP4 y el parche sm120.patch requieren GPU Blackwell (SM120); no es desplegable en GPUs anteriores sin recurrir a otras ediciones (FP8/BF16 o GGUF).
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Aleph-Alpha/Bienenelfe-1.1 debe cumplir también sus propios términos; Pulsive declara no estar afiliado a Aleph Alpha.
- El recuento de parámetros está marcado como no verificado por Hugging Face; no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pulsive/Pulsive-1-NVFP4A16
- Modelo base Pulsive-1 (FP8/BF16): https://huggingface.co/pulsive/Pulsive-1
- Edición GGUF: https://huggingface.co/pulsive/Pulsive-1-GGUF
- Modelo base Aleph-Alpha/Bienenelfe-1.1: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1
- Sitio del autor: https://pulsive.ai
