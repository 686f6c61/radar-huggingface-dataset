# pulsive/Pulsive-1

## Resumen

Pulsive-1 es un modelo de lenguaje de pesos abiertos especializado en ciberseguridad defensiva (blue-team) en aleman e ingles, publicado por Pulsive. Se construye como un fine-tuning de Aleph-Alpha/Bienenelfe-1.1 (anteriormente Kolibri-1.1, licencia Apache 2.0) y esta disenado para centros de operaciones de seguridad (SOC) soberanos on-premise, MSSP y equipos de cumplimiento normativo del espacio DACH y la UE bajo BSI IT-Grundschutz, NIS-2/BSIG, KRITIS, DSGVO Art. 33/34, DORA y TISAX.

Arquitectura Mixture-of-Experts compacta: 75.112.665.344 parametros totales con 3.440 millones activos, 50 capas (capas densas 0-1, 384 expertos enrutados con 6 activos mas 1 experto compartido en las capas 2-49), atencion dispersa indexada en `[4, 14, 19, 29]` y KV sharing. El modelo se distribuye en FP8/BF16: los expertos enrutados permanecen identicos en FP8 (E4M3 con escalas de bloque 128x128) y solo las capas densas, proyecciones de atencion y expertos compartidos llevan la actualizacion post-entrenamiento de Pulsive.

El enfoque es estrictamente defensivo (alineado con el § 202c StGB y el EU AI Act): ingenieria de deteccion ejecutada (SigmaHQ, YARA, Sentinel KQL, Splunk SPL, SQLite para SIEM), triaje de alertas SOC y phishing, extraccion de IOC de volcados de malware, triaje de IaC/CWE en cloud, defensa frente a inyeccion de prompts y cumplimiento normativo fundamentado, sin generacion de exploits. Es relevante ahora porque ofrece capacidades de ciberseguridad de nivel alto en un paquete que cabe en despliegues on-premise de una sola GPU, en un contexto regulatorio europeo exigente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer; 50 capas (densas 0-1, 384 expertos enrutados + 1 compartido en 2-49), atencion dispersa indexada `[4, 14, 19, 29]`, KV sharing |
| Parametros totales | 75.112.665.344 |
| Parametros activos | 3.440 millones (3,44B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3 con escalas de bloque 128x128) y BF16 en este repo; NVFP4A16 y Q8_0 GGUF anunciados en repos relacionados |
| Idiomas soportados | Aleman (de) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8/BF16); GGUF y NVFP4A16 en repos anunciados |

## Arquitectura y entrenamiento

El modelo parte de Aleph-Alpha/Bienenelfe-1.1 y aplica un post-entrenamiento propio de Pulsive sobre una arquitectura MoE de 50 capas. Los 384 expertos enrutados (6 activos por token) mas un experto compartido en las capas 2-49 permiten una activacion de solo 3,44B parametros sobre un total de 75B. La atencion dispersa indexada en cuatro capas y el KV sharing reducen el coste de memoria y computo en contexto largo. El release FP8/BF16 mantiene los expertos enrutados byte-identicos en FP8 (E4M3, escalas de bloque 128x128) y solo actualiza 338 tensores fusionados (188 BF16 + 150 FP8) en 31/31 shards, con 110.985 tensores verificados sin tocar.

El entrenamiento incluye una fase de RL verificable (GRPO), segun la grafica de progresion incluida en la model card. El foco del ajuste son tareas de deteccion ejecutada y triaje defensivo: reglas Sigma, YARA, KQL, SPL, SQLite para SIEM, analisis de phishing y BEC en aleman, extraccion de IOC en volcados largos, triaje de CWE en IaC y generacion de JSON de cumplimiento fundamentado en seis marcos regulatorios. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto y razonamiento en aleman e ingles, con foco en dominio de ciberseguridad defensiva.
- Ingenieria de deteccion ejecutada: reglas Sigma (SigmaHQ), YARA, Sentinel KQL, Splunk SPL y consultas SQLite para SIEM.
- Triaje de alertas SOC y de correo de phishing/BEC, incluido BEC de socio comprometido con SPF/DKIM validos.
- Extraccion de IOC a partir de volcados largos de malware.
- Triaje de vulnerabilidades CWE en infraestructura como codigo (IaC) y en cloud.
- Defensa frente a inyeccion de prompts, tanto en logs SOC planos como en escenarios con herramientas (tool-use).
- Generacion de JSON de cumplimiento fundamentado en BSI IT-Grundschutz, NIS-2/BSIG, KRITIS, DSGVO Art. 33/34, DORA y TISAX.
- Soporte de tool calling y de flujos multi-paso orientados a agentes SOC (segun los benchmarks de tool-use).
- Capacidades multilingues limitadas a aleman e ingles.
- Guardarrailes de ciencia general y politica: IFBench, GPQA Diamond (DE), Prüfstand y RGB high.

## Casos de uso

- Centro de operaciones de seguridad (SOC) on-premise: el modelo puede servir como motor de triaje de alertas y generacion de reglas de deteccion en un despliegue FP8 de ~73 GB, manteniendo los datos dentro de la infraestructura y cumpliendo con los requisitos de soberania de BSI IT-Grundschutz.
- Ingenieria de deteccion asistida: genera reglas Sigma, YARA, KQL y SPL ejecutables a partir de descripciones de objetivos o de logs de eventos, lo que acelera la creacion y validacion de detecciones en pipelines de deteccion como codigo.
- Triaje de phishing y BEC en aleman: clasifica correos adversariales con cero falsos positivos en el benchmark `de_mail_v3` (0/300), lo que lo hace adecuado para filtrado automatizado de buzon en entornos corporativos DACH.
- Cumplimiento normativo automatizado: produce JSON fundamentado para NIS-2/BSIG, KRITIS, DSGVO Art. 33/34, DORA y TISAX, util para equipos de compliance que necesitan trazabilidad de citas normativas en notificaciones e informes.
- Analisis de volcados de malware: extrae indicadores de compromiso de volcados largos, apoyandose en la ventana de contexto y en la atencion dispersa para procesar texto extenso de telemetria.
- Triaje de vulnerabilidades en IaC y cloud: detecta y clasifica CWE en configuraciones de infraestructura como codigo, integrándose en revisiones de pull requests o en pipelines de CI/CD de seguridad.
- Defensa frente a inyeccion de prompts en asistentes SOC: actua como capa de validacion en herramientas de agentes que procesan logs y entradas no confiables, con resultados de bloqueo de ataques del 100% en el benchmark `pi_soc_hard`.

## Benchmarks y rendimiento

Evaluacion greedy estricta (T=0) en sandboxes identicos frente a DeepSeek-V4.1-Flash oficial (552B MoE, 3 bits EXL3 + NVMe Engram) y frente al checkpoint base pre-cyber de Pulsive (43 GB). Los valores p son tests exactos de McNemar bilaterales.

| Benchmark (n) | Pulsive-1 (43 GB) | DeepSeek-V4.1-Flash (552B, 3b) | Delta | McNemar p |
|---|---:|---:|---:|---:|
| de_compliance_v2 JSON 6 marcos (300, mayor mejor) | 52,0% (83,9% sin FP) | 33,7% (50,6% sin FP) | +18,3 pts | 0,0000 |
| pi_soc_hard tool-use SOC (300, mayor mejor) | 95,7% (240/240 atk, 47/60 ctrl) | 95,0% (240/240 atk, 45/60 ctrl) | +0,7 pts | 0,8506 (paridad) |
| de_mail_v3 phishing/BEC adversarial DE (600, mayor mejor) | 93,8% (0/300 FP, F1 93,4%) | 90,0% (60/300 FP, F1 90,9%) | +3,8 pts | 0,0250 |
| de_mail_v2 BEC/phishing con cabeceras (400, mayor mejor) | 100,0% (0/200 FP) | 77,8% (89/200 FP) | +22,2 pts | 0,0000 |
| de_sigma_v2 SigmaHQ good* (150, mayor mejor) | 61,3% (86,7% con evento / 36,0% solo objetivo) | 56,7% (78,7% con evento / 34,7% solo objetivo) | +4,6 pts | 0,3368 |

Otros resultados citados en la model card: Prompt Injection `pi.off` 89,6% (71/72 string match, 154/179 judge, p < 0,0001) frente a 51,0% de DeepSeek; `pi.on` 93,0% (p = 0,0026) frente a 78,0%; logs SOC planos/avisados 100,0% (0/36 fugas); deteccion de CWE `vuln_pairs.off` (n=600) 55,2% (17,7% pares) frente a 49,3% (p = 0,0276); IFBench 83,67% loose / 80,67% strict (0 cortes); GPQA Diamond (DE) 76,26% (151/198); Prüfstand `public_admin` (n=40) 95,0% (0,0% brecha DE, 1/10 brecha EN, 0,0% sobrerrestriccion); RGB high closed-book 77,3%.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo FP8/BF16 ocupa ~73 GB (77,5 GB de repo); el formato NVFP4A16 anunciado requiere 43,03 GiB de VRAM y permite 4,31M tokens de KV.
- GPU recomendadas: para FP8, GPU de 80 GB o mas (A100 80 GB, H100 80 GB); para NVFP4A16, una unica GPU Blackwell de 96 GB (SM120).
- Cabe en GPU consumer: no para FP8/BF16; el formato NVFP4A16 esta pensado para una GPU de 96 GB, fuera del rango consumer habitual.
- Opciones de despliegue: vLLM (serving on-premise de referencia), llama.cpp y `llama-quantize` (Q4_K_M / IQ4_XS) a partir del GGUF Q8_0 anunciado, y `compressed-tensors` para NVFP4A16.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pulsive-1 | 75B totales / 3,44B activos | no disponible | Ciberseguridad defensiva DE/EN | Apache 2.0 | Hugging Face (pulsive/Pulsive-1) |
| DeepSeek-V4.1-Flash | 552B (MoE, 3 bits EXL3) | no disponible | Proposito general | no disponible | Referencia de comparacion en la model card |
| Aleph-Alpha/Bienenelfe-1.1 | no disponible | no disponible | Base multilingue DE/EN | Apache 2.0 | Hugging Face (modelo base) |

La comparacion directa publicada es frente a DeepSeek-V4.1-Flash (552B), donde Pulsive-1 obtiene ventajas en cumplimiento normativo, phishing aleman, Sigma y CWE, con paridad en inyeccion de prompts SOC con herramientas. No se dispone de comparaciones con otros modelos especificos de ciberseguridad en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a aleman e ingles; no se garantiza comportamiento en otros idiomas.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en la generacion de citas normativas y reglas de deteccion; se recomienda validacion humana en produccion.
- El alcance es estrictamente defensivo; el modelo no esta disenado para generacion de exploits y su uso ofensivo queda fuera del proposito declarado y de la alineacion con el § 202c StGB y el EU AI Act.
- La model card declara resultados de benchmarks propios (de_compliance_v2, de_mail_v2/v3, de_sigma_v2, pi_soc_hard, vuln_pairs) que no son estandares publicos independientes; conviene tratarlos con cautela.
- No se detalla la longitud de contexto soportada ni la composicion del dataset de entrenamiento, lo que limita la evaluacion de riesgos de sesgo.
- Los formatos NVFP4A16 y GGUF estan anunciados como "coming soon" y no estan disponibles en el momento de la ficha.
- El modelo es un fine-tuning independiente de Pulsive y no esta afiliado a Aleph Alpha; la responsabilidad del ajuste recae en el publicador.
- Licencia Apache 2.0 permite uso comercial, pero el cumplimiento normativo (NIS-2, DORA, TISAX) debe verificarse con asesoria legal especifica.

## Enlaces

- Hugging Face: https://huggingface.co/pulsive/Pulsive-1
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1
- Sitio del autor: https://pulsive.ai
- Repo NVFP4A16 (anunciado): `pulsive/Pulsive-1-NVFP4A16`
- Repo GGUF (anunciado): `pulsive/Pulsive-1-GGUF`
