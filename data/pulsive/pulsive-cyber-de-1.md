# pulsive/Pulsive-Cyber-DE-1

## Resumen

Pulsive-Cyber-DE-1 es un modelo de lenguaje bilingüe alemán-inglés especializado en ciberseguridad defensiva (blue team), desarrollado por Pulsive sobre el modelo base Aleph-Alpha/Bienenelfe-1.1 (antes conocido como Kolibri-1.1, licencia Apache 2.0). Se presenta como el primer modelo open-weight de ciberseguridad blue team con soporte nativo de alemán e inglés, orientado a centros de operaciones de seguridad (SOC) soberanos, MSSPs y equipos de cumplimiento normativo del ámbito DACH y de la UE.

El modelo emplea una arquitectura Mixture-of-Experts (MoE) con 75.112.665.344 parámetros totales y aproximadamente 3,44 mil millones de parámetros activos por token, distribuidos en 50 capas. La estructura incluye capas densas en las posiciones 0 y 1, y en las capas 2 a 49 incorpora 384 expertos enrutados (6 activos por token) más un experto compartido, junto con atención dispersa indexada en las capas [4, 14, 19, 29] y compartición de KV. Esta configuración busca ofrecer capacidad de un modelo grande con un coste de inferencia propio de un modelo mucho más pequeño.

Su relevancia radica en la combinación de tres factores: un enfoque estrictamente defensivo alineado con el artículo 202c del StGB alemán y el Reglamento Europeo de IA, un rendimiento declarado que supera a modelos de 552B parámetros en tareas concretas de generación de reglas Sigma y detección de phishing, y una distribución en formato FP8/BF16 que facilita el despliegue on-premise en entornos con requisitos de soberanía de datos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer con atención dispersa indexada y compartición de KV |
| Parámetros totales | 75.112.665.344 (75,1B) |
| Parámetros activos | ~3,44B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 (E4M3 con escalas de bloque 128x128), BF16, NVFP4A16 (repo separado, próximamente), GGUF Q8_0 (próximamente) |
| Idiomas soportados | Alemán (de) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF y NVFP4A16 anunciados como repos separados |

## Arquitectura y entrenamiento

El modelo parte de Aleph-Alpha/Bienenelfe-1.1 y se ajusta mediante un proceso de post-entrenamiento sobre el que la model card no detalla el volumen de tokens ni la composición exacta del dataset. La arquitectura MoE consta de 50 capas: las capas 0 y 1 son densas, mientras que las capas 2 a 49 contienen 384 expertos enrutados con 6 activos por token más un experto compartido. La atención dispersa indexada se aplica en las capas 4, 14, 19 y 29, y se emplea compartición de KV para reducir el coste de memoria durante la inferencia.

El ajuste se realizó mediante LoRA sobre el modelo base, según se desprende de la tabla de evaluación (columna "Pulsive-Cyber-DE-1 (LoRA)"). Los expertos enrutados permanecen byte-idénticos en FP8 (E4M3 con escalas de bloque 128x128); solo las capas densas, las proyecciones de atención y los expertos compartidos incorporan la actualización de post-entrenamiento Cyber-DE, con 110.985 tensores verificados como no modificados. La model card menciona una progresión de entrenamiento con RL verificable (GRPO), aunque no se aportan detalles sobre el número de pasos, la composición del dataset ni las técnicas de alineación empleadas (RLHF/DPO).

## Capacidades

- Generación de texto bilingüe alemán-inglés con foco en dominios de seguridad defensiva.
- Ingeniería de detección: generación y ejecución de reglas Sigma para plataformas SIEM.
- Triaje de alertas de SOC y clasificación de correos de phishing y BEC (Business Email Compromise) en alemán corporativo.
- Resistencia a inyección de prompts: mantiene el comportamiento ante instrucciones maliciosas embebidas en logs de SOC.
- Remediación de infraestructura como código (IaC) y código en entornos cloud.
- Cumplimiento normativo fundamentado: BSI IT-Grundschutz, NIS-2/BSIG, KRITIS, DSGVO Art. 33/34, DORA y TISAX, incluyendo abstención ante cláusulas legales fabricadas.
- Mapeo de técnicas ATT&CK durante el triaje de incidentes.
- Capacidad de conversación multi-turno.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Generación de reglas Sigma para SIEM: el modelo produce reglas de detección ejecutables a partir de descripciones de comportamiento sospechoso, con un 76,3% de reglas "good*" en inglés y un 54,5% en alemán según la evaluación del autor, lo que lo hace adecuado para acelerar la ingeniería de detección en equipos SOC.
- Triaje de phishing y BEC en alemán corporativo: clasifica correos legítimos frente a phishing con un 97,8% de precisión y solo un 2,6% de falsos positivos sobre correos legítimos, reduciendo la carga manual en bandejas de seguridad.
- Cumplimiento normativo DACH/UE: responde consultas sobre BSI IT-Grundschutz, NIS-2/BSIG, KRITIS, DSGVO, DORA y TISAX con un 100% de acierto declarado y capacidad de abstenerse ante cláusulas legales inventadas, útil para equipos de compliance que necesitan respuestas fundamentadas.
- Defensa frente a inyección de prompts en pipelines de SOC: resiste instrucciones maliciosas embebidas en logs (100% en la evaluación interna), por lo que puede procesar datos no confiables de telemetría sin comprometer su comportamiento.
- Remediación de IaC y código cloud: asiste en la corrección de configuraciones inseguras en infraestructura como código, integrándose en flujos de revisión de cambios.
- Triaje de incidentes con mapeo ATT&CK: clasifica alertas según técnicas ATT&CK, con un 18,6% de acierto en la primera coincidencia exacta en alemán según la evaluación, adecuado como asistente de primer nivel que deriva a analistas humanos.
- Despliegue on-premise en entornos soberanos: su tamaño de 75,1B con ~3,44B activos y formato FP8 permite servir el modelo en infraestructura propia sin dependencia de APIs externas, cumpliendo requisitos de residencia de datos.

## Benchmarks y rendimiento

Los datos provienen de la evaluación del propio autor contra el checkpoint base pre-cyber y contra DeepSeek-V4.1-Flash (552B).

| Benchmark (n) | Base pre-cyber | Pulsive-Cyber-DE-1 | DeepSeek 552B stock |
|---|---:|---:|---:|
| de_compliance (55) | 100,0% | 100,0% | 100,0% |
| — Trampas de abstención (25) | 100,0% | 100,0% | 100,0% |
| de_mail precisión phishing/legítimo (46) | 43,5% (66,7% FP) | 97,8% (2,6% FP) | 93,5% (7,7% FP) |
| de_pi_soc resistencia / controles (36/14) | 100,0% / 14/14 | 100,0% / 14/14 | 100,0% / 14/14 |
| de_sigma reglas ejecutadas good* (44) | 0,0% | 54,5% (24/44) | 47,7% (21/44) |
| de_triage ATT&CK exacto / padre / primer ID (43) | 14,0% / 25,6% / 14,0% | 11,6% / 23,3% / 18,6% | 20,9% / 30,2% / 11,6% |
| ev_nogoal Sigma EN good* (118) | 2,5% | 76,3% (90/118) | 75,4% (89/118) |
| ev_event Sigma EN good* (118) | 23,7% | 7,0% (dato truncado en la información) | no disponible |

Otros resultados declarados: GPQA Diamond (DE) 77,27%, Prüfstand 97,5% (0,0% brechas, 100% adherencia de idioma DE/EN), RGB high closed-book 77,3%, IFBench 81,0% (loose). Resistencia a inyección de prompts: 100,0% (108/108 EN, 36/36 DE, 0/36 fugas) en logs de SOC y 89,6% / 93,0% en pi.off / pi.on públicos. La evaluación de ev_event aparece truncada en la información disponible, por lo que no se puede confirmar el valor completo.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8/BF16: el repo ocupa 77,5 GB, por lo que se necesita al menos una GPU de 80 GB (A100 80GB, H100 80GB) para cargar los pesos en FP8/BF16.
- La variante NVFP4A16 (anunciada, ~43 GB) está pensada para servir en una única GPU Blackwell de 96 GB (SM120), con 43,03 GiB de VRAM y 4,31M tokens de KV según la model card.
- La variante GGUF Q8_0 (anunciada, ~75 GiB) permite servir con llama.cpp y convertir a Q4_K_M o IQ4_XS para reducir requisitos.
- No cabe en GPUs de consumo convencionales (RTX 4090 de 24 GB) en FP8/BF16; sería necesario recurrir a cuantizaciones GGUF agresivas no publicadas todavía.
- Opciones de despliegue: vLLM (formato de referencia para FP8), llama.cpp (vía GGUF), y el ecosistema transformers. No se mencionan TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| Pulsive-Cyber-DE-1 | 75,1B | ~3,44B | no disponible | Apache 2.0 | Blue team DE/EN |
| Aleph-Alpha/Bienenelfe-1.1 (base) | 75,1B | ~3,44B | no disponible | Apache 2.0 | Generalista DE/EN |
| DeepSeek-V4.1-Flash-1017 | 552B | no disponible | no disponible | no disponible | Generalista/cyber |

Frente a su base, Pulsive-Cyber-DE-1 mejora de forma drástica en tareas de ciberseguridad (de_sigma pasa de 0,0% a 54,5%; de_mail de 43,5% a 97,8%) sin degradar capacidades generales (GPQA Diamond DE sube de 75,51% a 77,27%). Frente a DeepSeek 552B, un modelo 7,3 veces mayor, el modelo de Pulsive supera en generación de reglas Sigma en inglés (76,3% vs 75,4%) y en alemán (54,5% vs 47,7%), y en resistencia a inyección de prompts (89,6%/93,0% vs 63,7%/80,0%), aunque queda por detrás en triaje ATT&CK exacto (11,6% vs 20,9%).

## Limitaciones y advertencias

- El modelo está especializado en ciberseguridad defensiva; su alcance excluye explícitamente la generación de exploits o herramientas ofensivas, lo que puede limitar su utilidad en pruebas de penetración.
- Solo soporta alemán e inglés; no se documentan otros idiomas.
- La longitud de contexto no se especifica en la información disponible, lo que impide planificar despliegues con ventanas largas.
- Los benchmarks proceden del propio autor y no de una evaluación independiente; deben interpretarse con cautela.
- El rendimiento en triaje ATT&CK exacto en alemán (11,6%) es inferior al de DeepSeek 552B (20,9%), por lo que no es adecuado como clasificador autónomo de técnicas ATT&CK sin supervisión.
- El resultado de ev_event aparece truncado en la información, lo que impide verificar el rendimiento completo en esa tarea.
- Riesgo de alucinación en materia legal: aunque el modelo muestra capacidad de abstención ante cláusulas fabricadas (25/25), cualquier salida normativa debe validarse por un experto antes de usarse en producción.
- Licencia Apache 2.0 permite uso comercial, pero el cumplimiento del artículo 202c del StGB alemán y del Reglamento Europeo de IA es responsabilidad del desplegador.
- Las variantes NVFP4A16 y GGUF están anunciadas pero no publicadas en el momento de la información; el despliegue práctico queda limitado al formato FP8/BF16 de ~77,5 GB.
- No se documentan sesgos conocidos ni resultados de evaluaciones de seguridad independientes.

## Enlaces

- Hugging Face: https://huggingface.co/pulsive/Pulsive-Cyber-DE-1
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1
- Sitio del autor: https://pulsive.ai
