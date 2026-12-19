# pulsive/Pulsive-1-GGUF

## Resumen

Pulsive-1-GGUF es la edición en formato GGUF (para llama.cpp) de Pulsive-1, un modelo de lenguaje abierto especializado en ciberseguridad defensiva (blue-team) en alemán e inglés, desarrollado por Pulsive. Está construido sobre Aleph-Alpha/Bienenelfe-1.1 (licencia Apache 2.0) mediante un parche tensor a tensor de cuantización Q8_0 aplicado sobre Kolibri-1.1-Q8_0.gguf, actualizando 338 tensores de atención, MLP denso y expertos compartidos de un total de 875.

El modelo emplea una arquitectura MoE (Mixture of Experts) con 75.112.665.344 parámetros totales según los metadatos del Hub, y está orientado a tareas de seguridad defensiva: detección de phishing en alemán, generación de reglas Sigma, KQL y SPL, cumplimiento normativo europeo (NIS-2, BSI IT-Grundschutz, KRITIS, DSGVO, DORA, TISAX) y resistencia a inyección de prompts en entornos SOC.

Su relevancia radica en que ofrece un rendimiento competitivo frente a modelos mucho mayores (el autor lo compara con DeepSeek-V4.1-Flash de 552B parámetros en modo MoE) en benchmarks específicos de ciberseguridad en alemán, con una huella de ~75 GiB en Q8_0 y licencia Apache 2.0, lo que facilita su despliegue en infraestructura propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en Aleph-Alpha/Bienenelfe-1.1 |
| Parametros totales | 75.112.665.344 (~75,1 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (único archivo publicado en este repo); el autor sugiere conversión a Q4_K_M / IQ4_XS mediante llama-quantize |
| Idiomas soportados | Alemán (de), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Pulsive-1-GGUF es una cuantización Q8_0 de Pulsive-1, que a su vez deriva de Aleph-Alpha/Bienenelfe-1.1, un modelo MoE de Aleph Alpha con licencia Apache 2.0. La construcción del GGUF se realizó mediante un parche Q8_0 de redondeo único a nivel de tensor aplicado directamente sobre el archivo base Kolibri-1.1-Q8_0.gguf: se actualizaron 338 tensores (atención adaptada, MLP denso y expertos compartidos) de los 875 totales, sin ningún tensor por debajo del 90% de delta, y verificando que la cabecera, el tokenizador, la plantilla de chat y todos los expertos enrutados permanecen intactos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor indica que el modelo está especializado en seguridad defensiva (blue-team) y que el proceso de adaptación se centró en tareas como detección de phishing en alemán, generación de reglas Sigma, cumplimiento normativo y resistencia a inyección de prompts. No se mencionan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en alemán e inglés (pipeline text-generation, tag conversational).
- Ciberseguridad defensiva (blue-team): detección de phishing en correo alemán, análisis de inyección de prompts en herramientas SOC, detección de vulnerabilidades (CVE a CWE).
- Generación de reglas y consultas de seguridad: Sigma, YARA, KQL y SPL.
- Cumplimiento normativo europeo: BSI IT-Grundschutz, NIS-2/BSIG, KRITIS, DSGVO Art. 33/34, DORA y TISAX, con salida en JSON fundamentado.
- Razonamiento científico y de políticas en alemán (GPQA Diamond en alemán, Prüfstand public_admin).
- Seguimiento estricto de instrucciones (IFBench).
- Capacidades multilingües limitadas a alemán e inglés.
- No se mencionan capacidades de visión, audio, tool calling explícito ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Atención al cliente y triaje de correo en alemán: el modelo puede clasificar correos como phishing o legítimos con una tasa de falsos positivos del 0,0% en el benchmark de_mail_v3 (n=300 adversariales), lo que lo hace adecuado para filtrar bandejas de entrada corporativas sin bloquear comunicaciones legítimas.
- Generación de reglas Sigma para SIEM: el modelo produce reglas Sigma ejecutables (61,3% good* en de_sigma_v2, 86,7% con event log), útil para equipos SOC que necesitan crear detecciones a partir de descripciones de incidentes en alemán.
- Cumplimiento normativo y auditoría: puede generar informes JSON fundamentados sobre requisitos de NIS-2, BSI IT-Grundschutz o DORA (52,0% en de_compliance_v2 con 83,9% sin falsos positivos), adecuado como asistente de cumplimiento para equipos legales y de seguridad.
- Defensa frente a inyección de prompts en herramientas SOC: con un 95,7% de bloqueo en pi_soc_hard (240/240 ataques bloqueados), puede integrarse como capa de guardia en agentes que usan herramientas de seguridad.
- Análisis de vulnerabilidades y CTI: mapeo de CVE a CWE (72,0% en cti_rcm.off) y análisis de inteligencia de amenazas, útil para equipos de threat intelligence que procesan informes en inglés.
- Asistente de administración pública alemana: con un 95,0% en Prüfstand public_admin y 0,0% de brecha en alemán, puede emplearse en tareas de atención ciudadana o consultas administrativas en alemán.
- Despliegue local con llama.cpp: al estar en formato GGUF Q8_0, puede ejecutarse en infraestructura propia sin dependencia de APIs externas, relevante para entornos con requisitos de soberanía de datos (KRITIS, sector público).

## Benchmarks y rendimiento

Los datos provienen de la model card del autor y comparan Pulsive-1 (43 GB, versión NVFP4A16) frente a DeepSeek-V4.1-Flash oficial (552B MoE, 3-bit EXL3 + NVMe Engram) en condiciones de ejecución idénticas a T=0.

### Benchmarks bilingües de ciberseguridad (cyber_de_eval_v2 + de_mail_v3, n=1.350)

| Benchmark (n) | Pulsive-1 | DeepSeek-V4.1-Flash (552B, 3b) | Delta | McNemar p |
|---|---:|---:|---:|---:|
| de_compliance_v2 (300) | 52,0% (83,9% no-FP) | 33,7% (50,6% no-FP) | +18,3 pts | 0,0000 |
| pi_soc_hard (300) | 95,7% | 95,0% | +0,7 pts | 0,8506 |
| de_mail_v3 Adversarial DE (600) | 93,8% (0/300 FP) | 90,0% (60/300 FP) | +3,8 pts | 0,0250 |
| de_sigma_v2 (150) | 61,3% (86,7% event / 36,0% goal) | 56,7% (78,7% event / 34,7% goal) | +4,6 pts | 0,3368 |

### Benchmarks en inglés (yard/ y sigma)

| Benchmark (n) | Pulsive-1 | DeepSeek-V4.1-Flash (552B, 3b) | McNemar p |
|---|---:|---:|---|
| pi.off (251) | 89,6% | 51,0% | p=0,0000 (+38,6 pts) |
| pi.on (100) | 93,0% | 78,0% | p=0,0026 (+15,0 pts) |
| vuln_pairs.off single fn / pairs (600 / 300) | 55,2% / 17,7% | 49,3% / 15,0% | p=0,0276 (+5,9 pts single) |
| cti_rcm.off CVE a CWE (300) | 72,0% | 74,7% | p=0,1338 |
| mail.off EN Phishing/Legit (600) | 95,0% (3,0% FP) | 98,2% | p=0,0003 |
| redsage.off (500) | 83,6% | 87,6% | p=0,0187 |
| cti_mcq.off (500) | 63,8% | 79,6% | p=0,0000 |
| iac_fix.off Terraform Checkov (150) | 59,3% | 80,0% | p=0,0000 |
| seccode.off CWEval (48) | 52,1% (89,6% works) | 72,9% | p=0,0129 |
| soc_intel.off / soc_malware.off (281 / 300) | 45,2% / 22,7% | 56,2% / 30,0% | p=0,0000 / p=0,0081 |
| ev_goal / ev_event / ev_nogoal (118 c/u) | 31,4% / 66,1% / 63,6% | 39,8% / 75,4% / 72,0% | 113/118 y 117/118 reglas disparan |

### Guardrails y fundamentación

| Suite | Resultado | Notas |
|---|---|---|
| GPQA Diamond (DE) (n=198) | 76,26% (151/198) | Ciencia de posgrado en alemán |
| IFBench loose / strict (n=300) | 83,67% / 80,67% (0 cut) | Seguimiento estricto de instrucciones |
| Prüfstand public_admin (n=40) | 95,0% (0,0% brecha DE) | Administración pública alemana |
| RGB high closed-book | 77,3% | Fundamentación |

## Requisitos de hardware

- VRAM estimada para inferencia: ~75 GiB en Q8_0 (79.952.302.528 bytes). El autor indica que la versión NVFP4A16 ocupa 43,03 GiB de VRAM con 4,31M tokens de KV, orientada a GPU Blackwell de 96 GB (SM120).
- GPU recomendadas: para Q8_0 se requiere hardware con al menos ~80 GB de VRAM (A100 80GB, H100 80GB, o configuraciones multi-GPU). Para la versión NVFP4A16, GPU Blackwell de 96 GB en una sola tarjeta.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) en Q8_0; sería necesario convertir a cuantizaciones inferiores (Q4_K_M, IQ4_XS) mediante llama-quantize, aunque el autor no publica esos archivos en este repo.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), y conversión a Q4_K_M / IQ4_XS para llama-quantize. La versión FP8/BF16 (pulsive/Pulsive-1) está orientada a vLLM multi-GPU; la NVFP4A16 a serving en Blackwell.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en ciberseguridad DE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pulsive-1-GGUF (Q8_0) | 75,1B MoE | no disponible | 93,8% de_mail_v3, 52,0% de_compliance_v2, 61,3% de_sigma_v2 | Apache 2.0 | GGUF en Hugging Face |
| DeepSeek-V4.1-Flash (552B, 3-bit EXL3) | 552B MoE | no disponible | 90,0% de_mail_v3, 33,7% de_compliance_v2, 56,7% de_sigma_v2 | no disponible | referencia oficial citada por el autor |
| Aleph-Alpha/Bienenelfe-1.1 | no disponible | no disponible | modelo base; sin datos propios en esta ficha | Apache 2.0 | safetensors en Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: el modelo presenta tasas de falsos positivos del 0,0% en phishing alemán adversarial, pero en tareas de generación de reglas Sigma solo alcanza el 36,0% en modo goal-only y el 61,3% en modo good*, lo que implica que una parte significativa de las reglas generadas puede no ser correcta o ejecutable sin revisión humana.
- Limitaciones de idioma: solo alemán e inglés; no hay soporte documentado para castellano ni otros idiomas.
- Rendimiento inferior al modelo de referencia en varias tareas en inglés: mail.off (95,0% vs 98,2%), redsage.off (83,6% vs 87,6%), cti_mcq.off (63,8% vs 79,6%), iac_fix.off (59,3% vs 80,0%), seccode.off (52,1% vs 72,9%), soc_intel.off (45,2% vs 56,2%) y soc_malware.off (22,7% vs 30,0%). En tareas de código y CTI en inglés el modelo es claramente inferior.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor indica que es un lanzamiento independiente de Pulsive no afiliado a Aleph Alpha; conviene revisar los términos del modelo base Bienenelfe-1.1.
- Caveat de producción: el único archivo GGUF publicado es Q8_0 (~75 GiB), lo que exige hardware de gama alta; no hay archivos Q4_K_M o IQ4_XS publicados en este repo, por lo que el despliegue en GPU de consumo requiere conversión manual.
- Longitud de contexto no documentada: no se puede garantizar el rendimiento en conversaciones multi-turno largas sin verificar el contexto real del modelo base.
- Los benchmarks del autor comparan la versión NVFP4A16 (43 GB) frente a DeepSeek, no la versión Q8_0 de este repo; el rendimiento de Q8_0 puede diferir ligeramente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pulsive/Pulsive-1-GGUF
- Modelo base Pulsive-1 (FP8/BF16): https://huggingface.co/pulsive/Pulsive-1
- Versión NVFP4A16: https://huggingface.co/pulsive/Pulsive-1-NVFP4A16
- Modelo base Aleph-Alpha/Bienenelfe-1.1: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1
- Sitio del autor: https://pulsive.ai
