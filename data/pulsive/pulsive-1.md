# pulsive/Pulsive-1

## Resumen

Pulsive-1 es un modelo de lenguaje de pesos abiertos especializado en ciberseguridad defensiva (blue-team), desarrollado por Pulsive sobre el modelo base Aleph-Alpha/Bienenelfe-1.1 (anteriormente conocido como Kolibri-1.1). Se trata de un Mixture-of-Experts (MoE) de 75.112.665.344 parámetros totales con 3,44 mil millones de parámetros activos, diseñado para SOCs soberanos on-premise, MSSPs y equipos de cumplimiento normativo en el espacio DACH/UE (BSI IT-Grundschutz, NIS-2/BSIG, KRITIS, DSGVO Art. 33/34, DORA y TISAX).

El modelo es bilingüe alemán-inglés y su enfoque es estrictamente defensivo: ingeniería de detección ejecutable (SigmaHQ, YARA, Sentinel KQL, Splunk SPL, SQLite para SIEM), triaje de alertas SOC y phishing, extracción de IOCs de volcados de malware, triaje de IaC/CWE en cloud, defensa frente a prompt injection y cumplimiento normativo con citas verificables. No genera exploits.

Su relevancia actual radica en que ofrece un rendimiento competitivo frente a modelos MoE mucho mayores (como DeepSeek-V4.1-Flash de 552B) en tareas específicas de ciberseguridad defensiva en alemán, con un formato FP8/BF16 listo para servir en vLLM on-premise y variantes adicionales en NVFP4A16 y GGUF.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, 50 capas: capas densas 0-1, 384 expertos enrutados (6 activos) + 1 experto compartido en capas 2-49, atención dispersa indexada [4, 14, 19, 29], KV sharing |
| Parámetros totales | 75.112.665.344 |
| Parámetros activos | 3,44B |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 (E4M3 con escalas de bloque 128x128), BF16, NVFP4A16 (compressed-tensors), Q8_0 GGUF (conversión a Q4_K_M / IQ4_XS vía llama-quantize) |
| Idiomas soportados | Alemán (de), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8/BF16, ~73 GB, 31 shards), NVFP4A16 (~43 GB), GGUF Q8_0 (~75 GiB) |

## Arquitectura y entrenamiento

Pulsive-1 es un finetune de Aleph-Alpha/Bienenelfe-1.1 con arquitectura MoE de 50 capas. Las capas 0-1 son densas; las capas 2-49 contienen 384 expertos enrutados (6 activos por token) más un experto compartido. Emplea atención dispersa indexada en las capas [4, 14, 19, 29] y KV sharing. Los expertos enrutados permanecen byte-idénticos en FP8 (E4M3 con escalas de bloque 128x128); solo las capas densas, proyecciones de atención y expertos compartidos llevan la actualización de post-entrenamiento de Pulsive (338 tensores fusionados: 188 BF16 y 150 FP8 en 31/31 shards; 110.985 tensores sin tocar verificados).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El modelo está alineado con el § 202c StGB y el EU AI Act en su alcance estrictamente defensivo. No se mencionan innovaciones como decodificación especulativa o attention linear en la información disponible.

## Capacidades

- Generación de texto bilingüe alemán-inglés orientada a ciberseguridad defensiva.
- Ingeniería de detección ejecutable: reglas Sigma (SigmaHQ), YARA, Sentinel KQL, Splunk SPL y SQLite para SIEM.
- Triaje de alertas SOC y análisis de phishing/BEC en alemán con baja tasa de falsos positivos.
- Extracción de IOCs de volcados largos de malware.
- Triaje de vulnerabilidades CWE y IaC en cloud.
- Defensa frente a prompt injection en contextos de tool-use SOC.
- Cumplimiento normativo con citas verificables: BSI IT-Grundschutz, NIS-2/BSIG, KRITIS, DSGVO Art. 33/34, DORA y TISAX.
- Soporte de tool calling / function calling (evaluado en pi_soc_hard con controles de tool-use).
- Capacidades multilingües limitadas a alemán e inglés.
- No se menciona modo thinking, visión ni audio en la información disponible.

## Casos de uso

- Atención y triaje de alertas SOC: el modelo puede clasificar alertas y generar reglas de detección (Sigma, KQL, SPL) directamente desde eventos o descripciones, con un 86,7% de acierto en reglas Sigma cuando se le proporciona un log de evento.
- Detección de phishing y BEC en alemán: con 93,8% de precisión y 0% de falsos positivos en 300 casos adversarios, es adecuado para filtrar correos con SPF/DKIM válidos pero comprometidos.
- Cumplimiento normativo automatizado: genera JSON estructurado con citas verificables a BSI IT-Grundschutz, NIS-2, DSGVO, DORA y TISAX (52,0% en de_compliance_v2 con 83,9% de precisión de citas limpias).
- Análisis de volcados de malware: extracción de IOCs de volcados largos para alimentar pipelines de threat intelligence.
- Defensa frente a prompt injection en asistentes SOC: 95,7% de bloqueo en inyecciones de tool-use SOC (240/240 ataques bloqueados, 0 secuestros/fugas).
- Triaje de vulnerabilidades CWE en código e IaC: 55,2% en vuln_pairs.off, útil como primera capa de revisión en pipelines CI/CD.
- Despliegue on-premise en entornos regulados: al ser Apache 2.0 y con formatos FP8/NVFP4A16/GGUF, permite servir en infraestructura soberana sin salida a la nube.

## Benchmarks y rendimiento

Evaluación greedy estricta (T=0) en sandboxes idénticos frente a DeepSeek-V4.1-Flash oficial (552B MoE, 3-bit EXL3 + NVMe Engram). Valores p de McNemar bilaterales exactos.

| Benchmark (n) | Pulsive-1 | DeepSeek-V4.1-Flash (552B, 3b) | Delta | McNemar p |
|---|---:|---:|---:|---:|
| de_compliance_v2 (300) | 52,0% (83,9% no-FP) | 33,7% (50,6% no-FP) | +18,3 pts | 0,0000 |
| pi_soc_hard (300) | 95,7% (240/240 atk, 47/60 ctrl) | 95,0% (240/240 atk, 45/60 ctrl) | +0,7 pts | 0,8506 |
| de_mail_v3 (600) | 93,8% (0/300 FP, F1 93,4%) | 90,0% (60/300 FP, F1 90,9%) | +3,8 pts | 0,0250 |
| de_sigma_v2 (150) | 61,3% (86,7% event / 36,0% goal) | 56,7% (78,7% event / 34,7% goal) | +4,6 pts | 0,3368 |
| pi.off (251) | 89,6% (71/72 str, 154/179 jdg) | 51,0% | +38,6 pts | 0,0000 |
| pi.on (100) | 93,0% | 78,0% | +15,0 pts | 0,0026 |
| vuln_pairs.off (600) | 55,2% (17,7% pairs) | 49,3% | +5,9 pts | 0,0276 |
| IFBench | 83,67% loose / 80,67% strict | no disponible | — | — |
| GPQA Diamond (DE) | 76,26% (151/198) | no disponible | — | — |
| Prüfstand public_admin (n=40) | 95,0% (0,0% DE breach, 1/10 EN breach) | no disponible | — | — |
| RGB high closed-book | 77,3% | no disponible | — | — |

## Requisitos de hardware

- VRAM estimada: ~73 GB en FP8/BF16 para servir el repo de referencia; ~43,03 GiB en NVFP4A16 (con 4,31M tokens de KV en una GPU de 96 GB Blackwell SM120).
- GPU recomendadas: GPU Blackwell de 96 GB (SM120) para NVFP4A16 en una sola tarjeta; para FP8/BF16 se requiere hardware con al menos ~80 GB de VRAM (A100 80GB, H100 80GB o superior, o configuración multi-GPU).
- No cabe en GPUs de consumo convencionales (RTX 4090 de 24 GB) en FP8/BF16; la variante GGUF Q8_0 (~75 GiB) tampoco; sería necesario convertir a Q4_K_M o IQ4_XS con llama-quantize para acercarse a un despliegue de menor VRAM, aunque el tamaño sigue siendo elevado para una sola GPU de consumo.
- Opciones de despliegue: vLLM para FP8/BF16 y NVFP4A16 (con sm120.patch), llama.cpp para GGUF, y conversión con llama-quantize.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Pulsive-1 | 75B total / 3,44B activos (MoE) | no disponible | Apache 2.0 | Ciberseguridad defensiva bilingüe DE/EN | Hugging Face (FP8/BF16, NVFP4A16, GGUF) |
| DeepSeek-V4.1-Flash | 552B (MoE, 3-bit EXL3) | no disponible | no disponible en la información | Propósito general | Usado como referencia en los benchmarks |
| Aleph-Alpha/Bienenelfe-1.1 | no disponible | no disponible | Apache 2.0 | Modelo base alemán | Hugging Face |

No se dispone de datos de benchmarks de Bienenelfe-1.1 ni de DeepSeek-V4.1-Flash en la información proporcionada más allá de los valores comparativos de la tabla de benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado para el espacio DACH/UE, el rendimiento fuera de ese contexto normativo puede degradarse.
- Riesgo de alucinación: en tareas de cumplimiento normativo el acierto limpio es del 83,9%, por lo que las citas regulatorias deben verificarse antes de uso en producción.
- Limitaciones de contexto o idioma: solo alemán e inglés; la longitud de contexto no está disponible, lo que impide evaluar su idoneidad para volcados muy largos sin pruebas propias.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el alcance estrictamente defensivo (§ 202c StGB y EU AI Act) implica que el modelo no debe usarse para generación de exploits.
- Caveats para producción: el modelo es un finetune independiente de Pulsive, no afiliado a Aleph Alpha; los expertos enrutados en FP8 permanecen byte-idénticos al base, por lo que las mejoras provienen solo de las capas densas, atención y expertos compartidos. La variante NVFP4A16 requiere el parche sm120.patch para GPUs Blackwell.

## Enlaces

- Repositorio principal: https://huggingface.co/pulsive/Pulsive-1
- Variante NVFP4A16: https://huggingface.co/pulsive/Pulsive-1-NVFP4A16
- Variante GGUF: https://huggingface.co/pulsive/Pulsive-1-GGUF
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1
- Sitio del autor: https://pulsive.ai
