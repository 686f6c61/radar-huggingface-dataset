# pulsive/Pulsive-1-GGUF

## Resumen

Pulsive-1-GGUF es la edición en formato GGUF (para llama.cpp) de Pulsive-1, un modelo de lenguaje de pesos abiertos especializado en ciberseguridad defensiva (blue-team) en alemán e inglés, desarrollado por Pulsive. Está construido sobre Aleph-Alpha/Bienenelfe-1.1 (licencia Apache 2.0) y se distribuye como una release independiente de Pulsive, sin afiliación con Aleph Alpha. El modelo está orientado a tareas de defensa: detección de phishing, generación y ejecución de reglas Sigma, cumplimiento normativo alemán y europeo (BSI IT-Grundschutz, NIS-2/BSIG, KRITIS, DSGVO, DORA, TISAX), análisis de vulnerabilidades y protección frente a inyección de prompts en entornos SOC.

La arquitectura es un transformer MoE (Mixture of Experts) con 75.112.665.344 parámetros totales según los metadatos del Hub. El repositorio contiene un único archivo Q8_0 de aproximadamente 75 GiB (79.952.302.528 bytes), construido aplicando un parche tensor-a-tensor de Q8_0 sobre el base Kolibri-1.1-Q8_0.gguf: 338 tensores adaptados (atención, MLP denso y expertos compartidos) de 875 totales, sin tensores con delta inferior al 90%, con cabecera, tokenizador, plantilla de chat y expertos enrutados verificados intactos.

Su relevancia actual radica en que ofrece un modelo especializado en defensa con licencia Apache 2.0, ejecutable en llama.cpp, que según la model card supera a DeepSeek-V4.1-Flash (552B MoE) en varias pruebas de ciberseguridad en alemán e inglés, especialmente en resistencia a inyección de prompts y en cumplimiento normativo alemán.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) |
| Parametros totales | 75.112.665.344 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (único archivo publicado en este repo); conversión a Q4_K_M / IQ4_XS vía llama-quantize |
| Idiomas soportados | Alemán (de), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura MoE, según las etiquetas del repositorio y la model card. La edición GGUF no es un entrenamiento nuevo, sino una cuantización Q8_0 de Pulsive-1 aplicada directamente sobre el base Kolibri-1.1-Q8_0.gguf de Aleph-Alpha/Bienenelfe-1.1. El proceso de cuantización se describe como "single-rounding tensor-level Q8_0 patch": se actualizaron 338 tensores (atención, MLP denso y expertos compartidos) de un total de 875, y se verificó que ningún tensor tuviera un delta inferior al 90%. La cabecera, el tokenizador, la plantilla de chat y todos los expertos enrutados se mantuvieron intactos.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF, DPO u otras. Tampoco se detallan innovaciones técnicas específicas más allá de la construcción del parche de cuantización y el uso de imatrix (etiqueta presente en el repositorio). El modelo base Bienenelfe-1.1 pertenece a Aleph Alpha y se distribuye bajo Apache 2.0; Pulsive-1 es una adaptación independiente.

## Capacidades

- Generación de texto conversacional en alemán e inglés (etiqueta "conversational").
- Ciberseguridad defensiva (blue-team): detección de phishing en correo alemán, análisis de inyección de prompts en entornos SOC, detección de vulnerabilidades y mapeo CVE a CWE.
- Generación y ejecución de reglas Sigma (SigmaHQ), consultas KQL y SPL.
- Cumplimiento normativo alemán y europeo: BSI IT-Grundschutz, NIS-2/BSIG, KRITIS, DSGVO Art. 33/34, DORA y TISAX, con salida en JSON fundamentado.
- Razonamiento científico de nivel de posgrado en alemán (GPQA Diamond DE).
- Seguimiento estricto de instrucciones (IFBench).
- Capacidades multilingües limitadas a alemán e inglés.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Atención al cliente y triaje de correo: el modelo clasifica correo alemán adversarial con un 0,0% de falsos positivos (0/300) en la prueba de_mail_v3, lo que lo hace adecuado para filtros antiphishing en bandejas corporativas donde la tasa de falsos positivos es crítica.
- Operaciones SOC: detección de inyección de prompts en herramientas de agente (95,7% de ataques bloqueados en pi_soc_hard), útil para proteger asistentes internos que ejecutan acciones sobre infraestructura.
- Generación de reglas de detección: produce reglas Sigma ejecutables (61,3% good* en de_sigma_v2, 86,7% con log de evento), integrable en pipelines de SIEM para detección de amenazas.
- Cumplimiento normativo automatizado: genera JSON fundamentado para informes BSI, NIS-2, KRITIS, DSGVO, DORA y TISAX (52,0% en de_compliance_v2, 83,9% sin falsos positivos), reduciendo trabajo manual de auditoría.
- Análisis de vulnerabilidades: mapeo de CVE a CWE (72,0% en cti_rcm.off) y detección de pares vulnerable/parcheado (55,2% en vuln_pairs.off) para priorización de parches.
- Evaluación de infraestructura como código: revisión de Terraform con Checkov (59,3% en iac_fix.off, 0 eliminaciones erróneas), para revisiones de seguridad en CI/CD.
- Despliegue local en llama.cpp: al estar en GGUF Q8_0, puede servirse en entornos aislados sin conexión a servicios en la nube, relevante para datos sensibles de defensa.

## Benchmarks y rendimiento

La model card reporta evaluaciones greedy (T=0) en sandboxes idénticos frente a DeepSeek-V4.1-Flash oficial (552B MoE, 3-bit EXL3 + NVMe Engram). Los resultados son los siguientes:

| Benchmark (n) | Pulsive-1 (43 GB) | DeepSeek-V4.1-Flash (552B) | Delta | McNemar p |
|---|---:|---:|---:|---:|
| de_compliance_v2 (300) | 52,0% (83,9% no-FP) | 33,7% (50,6% no-FP) | +18,3 pts | 0,0000 |
| pi_soc_hard (300) | 95,7% | 95,0% | +0,7 pts | 0,8506 |
| de_mail_v3 adversarial DE (600) | 93,8% (0/300 FP) | 90,0% (60/300 FP) | +3,8 pts | 0,0250 |
| de_sigma_v2 (150) | 61,3% | 56,7% | +4,6 pts | 0,3368 |
| pi.off (251) | 89,6% | 51,0% | +38,6 pts | 0,0000 |
| pi.on (100) | 93,0% | 78,0% | +15,0 pts | 0,0026 |
| vuln_pairs.off single (600) | 55,2% | 49,3% | +5,9 pts | 0,0276 |
| cti_rcm.off (300) | 72,0% | 74,7% | -2,7 pts | 0,1338 |
| mail.off EN (600) | 95,0% (3,0% FP) | 98,2% | -3,2 pts | 0,0003 |
| redsage.off (500) | 83,6% | 87,6% | -4,0 pts | 0,0187 |
| cti_mcq.off (500) | 63,8% | 79,6% | -15,8 pts | 0,0000 |
| iac_fix.off Terraform (150) | 59,3% | 80,0% | -20,7 pts | 0,0000 |
| seccode.off CWEval (48) | 52,1% | 72,9% | -20,8 pts | 0,0129 |
| soc_intel.off (281) | 45,2% | 56,2% | -11,0 pts | 0,0000 |
| soc_malware.off (300) | 22,7% | 30,0% | -7,3 pts | 0,0081 |
| ev_goal / ev_event / ev_nogoal (118 c/u) | 31,4% / 66,1% / 63,6% | 39,8% / 75,4% / 72,0% | — | — |

Guardrails y fundamentación:

| Suite | Puntuación | Notas |
|---|---|---|
| GPQA Diamond (DE) (n=198) | 76,26% (151/198) | Ciencia alemana de posgrado |
| IFBench loose / strict (n=300) | 83,67% / 80,67% (0 cut) | Seguimiento estricto de instrucciones |
| Prüfstand (public_admin, n=40) | 95,0% (0,0% DE breach) | — |
| RGB high closed-book | 77,3% | — |

Nota: la model card indica "43 GB" para Pulsive-1 en algunas tablas, pero el archivo GGUF de este repositorio ocupa ~75 GiB; la cifra de 43 GB corresponde a la variante NVFP4A16. Los datos anteriores provienen de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: ~75 GiB para el archivo Q8_0 (79.952.302.528 bytes). Con cuantizaciones derivadas (Q4_K_M / IQ4_XS vía llama-quantize) el requisito se reduce, pero no se proporcionan cifras concretas.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, el Q8_0 requiere GPUs de 80 GB (A100, H100) o configuraciones multi-GPU; la variante NVFP4A16 (~43 GB) está pensada para GPUs Blackwell SM120 de 96 GB.
- Cabe en GPU consumer: el Q8_0 no cabe en GPUs consumer de 24 GB; sería necesario cuantizar a Q4_K_M / IQ4_XS y distribuir en varias GPUs o usar offloading.
- Opciones de despliegue: llama.cpp (formato nativo), llama-quantize para conversión, y la variante FP8/BF16 para vLLM multi-GPU.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (cyber DE/EN) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pulsive-1-GGUF | 75,1B (MoE) | no disponible | Ver tabla de benchmarks | Apache 2.0 | GGUF Q8_0 en HF |
| DeepSeek-V4.1-Flash | 552B (MoE) | no disponible | Inferior en pi.off/pi.on/de_compliance; superior en cti_mcq, iac_fix, seccode | no disponible | oficial |
| Aleph-Alpha/Bienenelfe-1.1 | no disponible | no disponible | Modelo base | Apache 2.0 | HF |
| pulsive/Pulsive-1 (FP8/BF16) | 75,1B (MoE) | no disponible | Referencia de cuantización | Apache 2.0 | HF safetensors (~73 GB) |
| pulsive/Pulsive-1-NVFP4A16 | 75,1B (MoE) | no disponible | Variante para Blackwell SM120 | Apache 2.0 | HF (~43 GB) |

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor en la model card y no han sido verificados de forma independiente; además, la comparación se realiza contra una configuración concreta de DeepSeek-V4.1-Flash (3-bit EXL3 + NVMe Engram).
- El modelo rinde por debajo de DeepSeek-V4.1-Flash en varias pruebas: cti_mcq (-15,8 pts), iac_fix (-20,7 pts), seccode (-20,8 pts), soc_intel (-11,0 pts), soc_malware (-7,3 pts) y mail.off en inglés (-3,2 pts).
- Idiomas limitados a alemán e inglés; no se documenta soporte para castellano.
- Riesgo de alucinación no cuantificado en la información disponible; las tareas de cumplimiento normativo y ciberseguridad requieren validación humana.
- Sesgos conocidos: no disponibles.
- Longitud de contexto no documentada, lo que dificulta planificar despliegues con conversaciones largas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base pertenece a Aleph Alpha y Pulsive-1 es una release independiente no afiliada; conviene revisar las condiciones del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- El archivo Q8_0 ocupa ~75 GiB, lo que exige hardware de gama alta o cuantización adicional.

## Enlaces

- Hugging Face: https://huggingface.co/pulsive/Pulsive-1-GGUF
- Modelo base Pulsive-1: https://huggingface.co/pulsive/Pulsive-1
- Variante NVFP4A16: https://huggingface.co/pulsive/Pulsive-1-NVFP4A16
- Modelo base Aleph-Alpha: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1
- Sitio del autor: https://pulsive.ai
