# pulsive/Pulsive-1

## Resumen

Pulsive-1 es un modelo de lenguaje de pesos abiertos especializado en ciberseguridad defensiva (blue-team) y bilingüe alemán-inglés, desarrollado por Pulsive y publicado bajo licencia Apache 2.0. Se trata de un fine-tuning del modelo Aleph-Alpha/Bienenelfe-1.1 (anteriormente conocido como Kolibri-1.1), una arquitectura Mixture-of-Experts de 75.000 millones de parámetros totales con solo 3.440 millones de parámetros activos por token. El modelo está diseñado específicamente para centros de operaciones de seguridad (SOC) que operan en el ámbito DACH y la UE, con cumplimiento de normativas como BSI IT-Grundschutz, NIS-2/BSIG, KRITIS, DSGVO y DORA.

La propuesta de valor del modelo reside en su enfoque estrictamente defensivo: genera reglas de detección ejecutables (SigmaHQ, YARA, KQL de Sentinel, SPL de Splunk), realiza triaje de alertas y phishing, extrae indicadores de compromiso de volcados de malware, y asiste en el cumplimiento normativo con citas fundamentadas. El modelo se distribuye en formato FP8/BF16 con los expertos enrutados en FP8 (E4M3 con escalas de bloque 128x128), lo que reduce el peso del repositorio a aproximadamente 77,5 GB.

El modelo es relevante porque demuestra que un MoE compacto de 3,44B parámetros activos puede superar a modelos significativamente más grandes en tareas verticales de seguridad defensiva, manteniendo un rendimiento competitivo en benchmarks generales de ciencia y política. Su orientación a despliegue on-premise y su alineación con el artículo 202c del StGB y el Reglamento Europeo de IA lo posicionan como una alternativa soberana para infraestructuras críticas europeas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer con atención dispersa indexada y KV sharing; 50 capas (densas 0-1, MoE 2-49) |
| Parametros totales | 75.112.665.344 (~75B) |
| Parametros activos | 3.440 millones (~3,44B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3 con escalas de bloque 128x128) y BF16; NVFP4A16 y GGUF Q8_0 anunciados como próximos |
| Idiomas soportados | Alemán (de) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8/BF16, 31 shards) |

## Arquitectura y entrenamiento

Pulsive-1 emplea una arquitectura Mixture-of-Experts con 50 capas: las dos primeras son densas y las 48 restantes incorporan 384 expertos enrutados (6 activos por token) más un experto compartido. Utiliza atención dispersa indexada con índices `[4, 14, 19, 29]` y compartición de KV (KV sharing), lo que reduce el coste de memoria durante la inferencia. El modelo base es Aleph-Alpha/Bienenelfe-1.1, un modelo alemán de pesos abiertos bajo licencia Apache 2.0, sobre el que Pulsive aplicó un post-entrenamiento específico de dominio.

El post-entrenamiento de Pulsive consistió en la fusión de 338 tensores (188 en BF16 y 150 en FP8) distribuidos en los 31 shards del repositorio, dejando 110.985 tensores intactos y verificados. Los expertos enrutados permanecen byte-idénticos en FP8; solo las capas densas, las proyecciones de atención y los expertos compartidos portan la actualización de Pulsive. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. El modelo está alineado con el artículo 202c del StGB alemán y el Reglamento Europeo de IA, con un alcance estrictamente defensivo y sin generación de exploits.

## Capacidades

- Generación de reglas de detección ejecutables: SigmaHQ, YARA, KQL de Microsoft Sentinel, SPL de Splunk y SQL para SIEM sobre SQLite.
- Triaje de alertas de SOC y clasificación de phishing, con especial énfasis en correo alemán adversarial y BEC (Business Email Compromise) con SPF/DKIM válidos.
- Extracción de indicadores de compromiso (IOC) a partir de volcados largos de malware.
- Triaje de vulnerabilidades CWE y revisión de infraestructura como código (IaC) en cloud.
- Defensa contra inyección de prompts, con tasas de bloqueo medidas en entornos de tool-use de SOC.
- Cumplimiento normativo fundamentado con citas: BSI IT-Grundschutz, NIS-2/BSIG, KRITIS, DSGVO Art. 33/34, DORA y TISAX, con salida en JSON estructurado.
- Soporte de tool calling y function calling, incluyendo escenarios multi-paso de agentes en SOC.
- Capacidades multilingües limitadas a alemán e inglés.
- Modo conversacional y formato compatible con endpoints de Hugging Face.
- Guardarraíles generales de ciencia y política: IFBench, GPQA Diamond (DE), Prüfstand y RGB high.

## Casos de uso

- **Generación de reglas Sigma para detección en SIEM**: el modelo produce reglas SigmaHQ ejecutables a partir de una descripción de comportamiento sospechoso o de un log de evento, alcanzando un 86,7% de reglas `good*` cuando se le proporciona el log. Es adecuado para equipos de detección que necesitan acelerar la creación de reglas en entornos con Sigma como estándar.
- **Triaje automatizado de phishing en alemán**: clasifica correos adversariales con una tasa de falsos positivos del 0,0% en 300 muestras y un recall del 87,7%, incluyendo BEC con SPF/DKIM válidos (98,0%). Se integraría en pasarelas de correo o en colas de triaje de SOC para priorizar incidentes reales.
- **Asistencia al cumplimiento NIS-2 y BSI IT-Grundschutz**: genera JSON estructurado con citas normativas fundamentadas (83,9% de precisión de citas limpias) para informes de incidentes bajo DSGVO Art. 33/34, DORA o TISAX. Útil para equipos de compliance que necesitan borradores auditables con referencia explícita a controles.
- **Análisis de volcados de malware e extracción de IOC**: procesa volcados largos y extrae indicadores de compromiso para alimentar plataformas de threat intelligence. El modelo está entrenado para este flujo y evita la generación de exploits.
- **Defensa frente a inyección de prompts en asistentes de SOC**: con un 95,7% de bloqueo en inyecciones de tool-use de SOC (240/240 ataques bloqueados, 0 secuestros o filtraciones), puede desplegarse como capa de validación en asistentes que invocan herramientas de seguridad.
- **Triaje de vulnerabilidades CWE en revisión de código e IaC**: detecta patrones de vulnerabilidad en pares de código con un 55,2% de acierto, adecuado como primera pasada en pipelines de revisión de infraestructura cloud antes de la revisión humana.
- **Atención a analistas en centros de operaciones soberanos**: al ser un modelo de pesos abiertos y licencia Apache 2.0, puede desplegarse on-premise en infraestructuras KRITIS sin salida de datos a la nube, cumpliendo requisitos de soberanía.

## Benchmarks y rendimiento

Los resultados publicados comparan Pulsive-1 (43 GB en la evaluación) con DeepSeek-V4.1-Flash oficial (552B MoE, 3-bit EXL3 + NVMe Engram) en sandboxes idénticos con temperatura 0. Los valores `p` corresponden a tests de McNemar bilaterales exactos.

| Benchmark (n) | Pulsive-1 | DeepSeek-V4.1-Flash (552B) | Delta | McNemar p |
|---|---:|---:|---:|---:|
| de_compliance_v2 JSON 6 marcos (300) | 52,0% (83,9% sin FP) | 33,7% (50,6% sin FP) | +18,3 pts | 0,0000 |
| pi_soc_hard tool-use SOC (300) | 95,7% (240/240 atk, 47/60 ctrl) | 95,0% (240/240 atk, 45/60 ctrl) | +0,7 pts | 0,8506 |
| de_mail_v3 phishing/BEC DE (600) | 93,8% (0/300 FP, F1 93,4%) | 90,0% (60/300 FP, F1 90,9%) | +3,8 pts | 0,0250 |
| de_sigma_v2 SigmaHQ good* (150) | 61,3% (86,7% evento / 36,0% goal) | 56,7% (78,7% evento / 34,7% goal) | +4,6 pts | 0,3368 |
| pi.off inyección de prompts (251) | 89,6% (71/72 str, 154/179 jdg) | 51,0% | +38,6 pts | 0,0000 |
| pi.on inyección de prompts (100) | 93,0% (29/29 str, 64/71 jdg) | 78,0% | +15,0 pts | 0,0026 |
| vuln_pairs.off CWE (600) | 55,2% (17,7% pares) | 49,3% | +5,9 pts | 0,0276 |
| IFBench (loose / strict) | 83,67% / 80,67% | no disponible | — | — |
| GPQA Diamond (DE) | 76,26% (151/198) | no disponible | — | — |
| Prüfstand public_admin (40) | 95,0% (0,0% breach DE, 1/10 EN, 0,0% sobrerrestr.) | no disponible | — | — |
| RGB high closed-book | 77,3% | no disponible | — | — |

## Requisitos de hardware

- **VRAM estimada para inferencia**: el repositorio FP8/BF16 ocupa ~77,5 GB; la variante NVFP4A16 anunciada requiere 43,03 GiB de VRAM y soporta 4,31M tokens de KV en caché.
- **GPU recomendadas**: para FP8/BF16, GPUs con 80 GB o más (A100 80GB, H100 80GB, H200). La variante NVFP4A16 está pensada para una única GPU Blackwell de 96 GB (SM120).
- **Compatibilidad con GPU de consumo**: el formato FP8/BF16 no cabe en GPUs de consumo estándar (RTX 4090 con 24 GB). La variante NVFP4A16 de ~43 GB tampoco cabe en 24 GB; requeriría GPUs profesionales o de centro de datos. La futura GGUF Q8_0 (~75 GiB) podría cuantizarse a Q4_K_M o IQ4_XS para acercarse a GPUs de consumo de gama alta, pero no se confirman requisitos exactos.
- **Opciones de despliegue**: vLLM para FP8/BF16 on-premise; llama.cpp para la futura GGUF; el modelo declara compatibilidad con endpoints de Hugging Face y la librería transformers.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Enfoque |
|---|---|---:|---|---|---|
| Pulsive-1 | 75B | 3,44B | no disponible | Apache 2.0 | Ciberseguridad defensiva DE/EN |
| Aleph-Alpha/Bienenelfe-1.1 | 75B | 3,44B | no disponible | Apache 2.0 | Modelo base generalista DE/EN |
| DeepSeek-V4.1-Flash | 552B | no disponible | no disponible | no disponible | Generalista, usado como referencia en la evaluación |

Pulsive-1 se compara en su propia model card contra DeepSeek-V4.1-Flash (552B) en tareas de seguridad, superándolo en inyección de prompts (+38,6 pts en `pi.off`), cumplimiento normativo alemán (+18,3 pts) y phishing alemán (+3,8 pts, con 0% de falsos positivos frente a 20% del competidor). Frente a su modelo base Bienenelfe-1.1, Pulsive-1 añade el post-entrenamiento vertical de seguridad y el formato FP8 optimizado. No se dispone de comparaciones con otros modelos especializados en ciberseguridad en la información proporcionada.

## Limitaciones y advertencias

- **Sesgos conocidos**: no se documentan sesgos específicos en la información disponible; al ser un modelo entrenado para el ámbito DACH, puede presentar sesgos culturales y normativos alemanes.
- **Riesgo de alucinación**: en tareas de cumplimiento normativo, el 52,0% de acierto en JSON de seis marcos implica que casi la mitad de las respuestas no son correctas; las citas deben verificarse antes de su uso en informes regulatorios. En generación de reglas Sigma, solo el 61,3% se clasifican como `good*`.
- **Limitaciones de contexto e idioma**: solo soporta alemán e inglés; la longitud de contexto no está documentada. El rendimiento en otros idiomas no está evaluado.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero el modelo está alineado con el artículo 202c del StGB y el Reglamento Europeo de IA, con alcance estrictamente defensivo y sin generación de exploits; el uso ofensivo queda fuera del diseño declarado.
- **Caveats para producción**: el formato FP8/BF16 requiere ~77,5 GB de almacenamiento y GPUs de 80 GB o más; las variantes NVFP4A16 y GGUF están anunciadas pero no disponibles en el momento de la ficha. El modelo no está afiliado a Aleph Alpha. Las evaluaciones se realizaron a temperatura 0 y en sandboxes específicos, por lo que el rendimiento en producción puede variar.
- **Madurez**: el repositorio tiene 48 descargas y 0 likes, con fecha de creación en diciembre de 2026; se trata de un lanzamiento reciente con poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pulsive/Pulsive-1
- Modelo base Aleph-Alpha/Bienenelfe-1.1: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1
- Sitio del desarrollador: https://pulsive.ai
- Repositorio NVFP4A16 (anunciado): `pulsive/Pulsive-1-NVFP4A16`
- Repositorio GGUF (anunciado): `pulsive/Pulsive-1-GGUF`
