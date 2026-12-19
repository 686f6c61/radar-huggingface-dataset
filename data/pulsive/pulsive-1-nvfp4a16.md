# pulsive/Pulsive-1-NVFP4A16

## Resumen

Pulsive-1-NVFP4A16 es una edición cuantizada en NVFP4A16 del modelo Pulsive-1, publicado por Pulsive y desarrollado de forma independiente sobre Aleph-Alpha/Bienenelfe-1.1 (licencia Apache 2.0). Se trata de un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 75.000 millones de parámetros totales y 3.440 millones activos por token, especializado en ciberseguridad defensiva (blue-team) en alemán e inglés, con foco en normativa europea (NIS-2, BSI IT-Grundschutz, KRITIS, DSGVO, DORA, TISAX) y en artefactos operativos de detección como reglas Sigma, YARA, KQL y SPL.

La relevancia de esta variante concreta es de despliegue: mediante cuantización `compressed-tensors` NVFP4A16 (W4A16 E2M1 en expertos enrutados, con pesos de atención, router, embeddings y `lm_head` en BF16/FP32), el modelo completo cabe en unos 43 GiB de VRAM en una única GPU Blackwell de 96 GB (RTX PRO 6000, SM120), dejando espacio para 4,31 millones de tokens de caché KV con una ventana máxima de 262.144 tokens. Incluye un parche `sm120.patch` para `aleph-alpha-inference`.

El modelo está pensado para tareas de SOC: clasificación de correo malicioso en alemán, generación de reglas Sigma ejecutables, extracción de cumplimiento normativo en JSON y resistencia a inyección de prompts en flujos con uso de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, con expertos enrutados en capas 2..49 y expertos compartidos |
| Parametros totales | 75B (según model card; recuento de parámetros del repo sin verificar) |
| Parametros activos | 3,44B |
| Longitud de contexto | 262.144 tokens (máximo) |
| Tipos de cuantizacion | NVFP4A16 (`nvfp4-pack-quantized`, W4A16, E2M1 empaquetado en `uint8`, escala de grupo E4M3 cada 16 elementos, escala global FP32 compartida entre `gate_proj` y `up_proj` por experto); pesos de precisión en BF16/FP32 |
| Idiomas soportados | Alemán (de) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (librería vLLM); existen variantes FP8/BF16 y GGUF Q8_0 en repos separados |

## Arquitectura y entrenamiento

El modelo es un MoE de 75B parámetros totales con 3,44B activos por token, heredado de Aleph-Alpha/Bienenelfe-1.1. La cuantización NVFP4A16 se aplica únicamente a los expertos enrutados de las capas 2 a 49; el resto de componentes (proyecciones de atención, MLP denso de las capas 0 y 1, expertos compartidos, gates y biases del router, layer norms, embeddings y `lm_head`) permanecen en BF16 o FP32 según `quantization_config.ignore`. La verificación reportada por el autor indica que los 338 parámetros actualizados se fusionaron en BF16 con un error relativo máximo de 0,001665 y que los 221.577 tensores no modificados son idénticos byte a byte.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre si se aplicaron técnicas de RLHF o DPO en la información proporcionada. El autor indica que el modelo se construye sobre Bienenelfe-1.1 y que esta publicación es independiente de Aleph Alpha.

## Capacidades

- Generación de texto conversacional en alemán e inglés.
- Ciberseguridad defensiva (blue-team): clasificación de phishing en alemán con énfasis en correo BEC con SPF/DKIM válidos, detección de vulnerabilidades y mapeo CVE a CWE.
- Generación de reglas Sigma ejecutables (evaluadas con `de_sigma_v2` sobre reglas SigmaHQ no vistas), y soporte declarado para YARA, KQL y SPL en las etiquetas del modelo.
- Extracción de cumplimiento normativo en JSON para BSI IT-Grundschutz, NIS-2/BSIG, KRITIS, DSGVO Art. 33/34, DORA y TISAX.
- Resistencia a inyección de prompts, incluidos escenarios de SOC con uso de herramientas.
- Razonamiento general y conocimiento científico en alemán (GPQA Diamond en alemán, IFBench, Prüfstand para administración pública).
- Ventana de contexto de 262.144 tokens con capacidad de caché KV de 4,31 millones de tokens en una GPU de 96 GB.
- No se documenta soporte explícito de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Filtrado de phishing en correo corporativo alemán: el modelo clasifica correos adversariales con una tasa de falsos positivos del 0,0 % (0/300) en `de_mail_v3`, lo que permite integrarlo en gateways de correo sin bloquear comunicaciones legítimas de socios.
- Generación de reglas Sigma para SIEM: a partir de descripciones de incidentes o logs de eventos, el modelo produce reglas Sigma ejecutables (86,7 % de acierto con log de evento en `de_sigma_v2`), reduciendo el tiempo de creación de detecciones en un SOC.
- Asistencia en cumplimiento NIS-2 y BSI: extracción estructurada en JSON de requisitos y evidencias para auditorías (52,0 % de acierto con 83,9 % sin falsos positivos en `de_compliance_v2`), útil como borrador para equipos de GRC.
- Defensa frente a inyección de prompts en agentes SOC: con un 95,7 % de bloqueo en 240/240 ataques en `pi_soc_hard`, el modelo puede actuar como capa de validación en flujos donde un LLM invoca herramientas con datos no confiables.
- Triaje de vulnerabilidades: mapeo de CVE a CWE (72,0 % en `cti_rcm.off`) y detección de pares vulnerables (55,2 % en `vuln_pairs.off`) para priorizar parches en pipelines de gestión de exposición.
- Despliegue en una única GPU para equipos con requisitos de soberanía de datos: al caber en 43 GiB de VRAM en una RTX PRO 6000 Blackwell, permite ejecutar un modelo de 75B en infraestructura on-premise sin exponer datos de seguridad a la nube.
- Análisis de documentos y políticas públicas en alemán: el rendimiento en Prüfstand (`public_admin`, 95,0 %) y GPQA Diamond en alemán (76,26 %) lo hace apto para resúmenes y control de calidad normativa en administración pública.

## Benchmarks y rendimiento

Evaluación greedy estricta (`T=0`) en sandboxes idénticos frente a DeepSeek-V4.1-Flash oficial (552B MoE, 3-bit EXL3 + NVMe Engram).

| Benchmark (n) | Pulsive-1 (43 GB) | DeepSeek-V4.1-Flash (552B, 3b) | Delta | McNemar p |
|---|---:|---:|---:|---:|
| de_compliance_v2 (300, ↑) | 52,0 % (83,9 % no-FP) | 33,7 % (50,6 % no-FP) | +18,3 pts | 0,0000 |
| pi_soc_hard (300, ↑) | 95,7 % (240/240 atk, 47/60 ctrl) | 95,0 % (240/240 atk, 45/60 ctrl) | +0,7 pts | 0,8506 |
| de_mail_v3 adversarial DE (600, ↑) | 93,8 % (0/300 FP) | 90,0 % (60/300 FP) | +3,8 pts | 0,0250 |
| de_sigma_v2 (150, ↑) | 61,3 % (86,7 % event / 36,0 % goal) | 56,7 % (78,7 % event / 34,7 % goal) | +4,6 pts | 0,3368 |
| pi.off (251, ↑) | 89,6 % | 51,0 % | +38,6 pts | 0,0000 |
| pi.on (100, ↑) | 93,0 % | 78,0 % | +15,0 pts | 0,0026 |
| vuln_pairs.off single fn / pairs (600 / 300, ↑) | 55,2 % / 17,7 % | 49,3 % / 15,0 % | +5,9 pts single | 0,0276 |
| cti_rcm.off CVE → CWE (300, ↑) | 72,0 % | 74,7 % | -2,7 pts | 0,1338 |
| mail.off EN phishing/legit (600, ↑) | 95,0 % (3,0 % FP) | 98,2 % | -3,2 pts | 0,0003 |
| redsage.off (500, ↑) | 83,6 % | 87,6 % | -4,0 pts | 0,0187 |
| cti_mcq.off (500, ↑) | 63,8 % | 79,6 % | -15,8 pts | no disponible |

Resultados adicionales reportados por el autor: IFBench 83,67 % loose / 80,67 % strict; GPQA Diamond (DE) 76,26 %; Prüfstand (`public_admin`, n=40) 95,0 % con 0,0 % de brecha en alemán; RGB high closed-book 77,3 %.

## Requisitos de hardware

- VRAM de inferencia: 43,03 GiB cargados en GPU para la variante NVFP4A16; el repo ocupa 46,1 GB en disco.
- GPU objetivo: una única NVIDIA Blackwell RTX PRO 6000 de 96 GB (SM120). El parche `sm120.patch` es necesario para `aleph-alpha-inference`.
- No cabe en GPU de consumo (RTX 4090 de 24 GB, RTX 5090 de 32 GB) en esta cuantización; para esos entornos habría que recurrir a la variante GGUF Q8_0 (~75 GiB) y cuantizaciones adicionales como Q4_K_M o IQ4_XS, que tampoco caben completas en 24 GB.
- Capacidad de caché KV: 4.311.393 tokens, equivalente a 16,45× concurrencia máxima a 262K de contexto.
- Tiempo de carga: 21,4 s.
- Opciones de despliegue: vLLM con `compressed-tensors` (formato principal); `aleph-alpha-inference` con el parche SM120; la variante GGUF Q8_0 permite `llama.cpp` y conversión con `llama-quantize`.
- Latencia y throughput en tokens por segundo: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / disponibilidad | Rendimiento destacado |
|---|---|---|---|---|---|
| Pulsive-1-NVFP4A16 | 75B totales / 3,44B activos | 262.144 | Apache 2.0 | safetensors NVFP4A16, vLLM, single-GPU 96 GB | pi.off 89,6 %; de_mail_v3 93,8 % con 0 % FP; de_compliance_v2 52,0 % |
| Pulsive-1 (FP8/BF16) | 75B / 3,44B activos | 262.144 | Apache 2.0 | safetensors FP8/BF16, ~73 GB, multi-GPU | Referencia para cuantización posterior; mismos benchmarks de precisión completa |
| Pulsive-1-GGUF (Q8_0) | 75B / 3,44B activos | no disponible | Apache 2.0 | GGUF ~75 GiB, `llama.cpp` | Pensado para servir y para convertir a Q4_K_M / IQ4_XS |
| DeepSeek-V4.1-Flash (3-bit EXL3) | 552B MoE | no disponible | no disponible | 3-bit EXL3 + NVMe Engram | Mejor en cti_mcq.off (79,6 %), mail.off (98,2 %) y redsage.off (87,6 %); peor en inyección de prompts (51,0 % en pi.off) |
| Aleph-Alpha/Bienenelfe-1.1 | no disponible | no disponible | Apache 2.0 | safetensors | Modelo base; Pulsive-1 se construye sobre él |

## Limitaciones y advertencias

- El modelo está optimizado para alemán e inglés; no se declara soporte de otros idiomas y el rendimiento fuera de esos dos idiomas es desconocido.
- En benchmarks en inglés de conocimiento general de ciberseguridad, DeepSeek-V4.1-Flash supera a Pulsive-1 (cti_mcq.off 79,6 % frente a 63,8 %; redsage.off 87,6 % frente a 83,6 %; mail.off 98,2 % frente a 95,0 %), por lo que no es la mejor opción para tareas generales en inglés.
- El rendimiento en generación de reglas Sigma sin log de evento es bajo (36,0 % en modo goal-only), por lo que conviene proporcionar contexto de eventos.
- La cuantización NVFP4A16 está ligada a hardware Blackwell SM120; en GPUs anteriores no es utilizable directamente y requiere las variantes FP8/BF16 o GGUF.
- El recuento de parámetros del repo está marcado como no verificado; el tamaño de 75B/3,44B activos proviene de la model card del autor.
- Riesgo de alucinación en la generación de reglas, JSON de cumplimiento y mapeos CVE-CWE: los porcentajes de acierto (52,0 % en de_compliance_v2, 72,0 % en cti_rcm.off) implican que una parte sustancial de las salidas requiere revisión humana antes de su uso en producción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial con atribución; el autor declara que la publicación es independiente de Aleph Alpha, por lo que las condiciones del modelo base deben verificarse por separado.
- El modelo está orientado a seguridad defensiva; su uso ofensivo no está avalado por la documentación y los benchmarks reportados son exclusivamente blue-team.
- El repositorio tiene 66 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/pulsive/Pulsive-1-NVFP4A16
- Modelo base (Pulsive-1, FP8/BF16): https://huggingface.co/pulsive/Pulsive-1
- Variante GGUF: https://huggingface.co/pulsive/Pulsive-1-GGUF
- Modelo base original: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1
- Sitio del autor: https://pulsive.ai
