# sergiogmn/Inkling-2-Mini-Cyber-GGUF

## Resumen

Inkling-2-Mini-Cyber es un ajuste fino (fine-tune) especializado en ciberseguridad del modelo base thinkingmachines/Inkling-2-Mini, distribuido por el usuario sergiogmn en formato GGUF y con un adaptador LoRA PEFT. El modelo base es un transformer de tipo Mixture of Experts (MoE) "looped" con 26.070.389.248 parámetros totales (26,07B) y aproximadamente 3,4B parámetros activos por token, según indica la model card. El fine-tune está orientado a investigación autorizada en ciberseguridad, ingeniería de red team, análisis de vulnerabilidades y flujos de trabajo de inteligencia de amenazas (CTI).

La innovación principal del ajuste es quirúrgica: solo se modifican 20 de 704 tensores (capas 4 a 23, proyección de salida de auto-atención), lo que representa el 0,0065% de los parámetros, mediante un LoRA de 1.720.320 parámetros aplicado a escala 1,55. El resto de pesos, incluidos los 128 expertos MoE, los embeddings y el proyector de visión, permanecen idénticos al modelo base. El objetivo declarado es reducir los rechazos (refusals) en peticiones técnicas de seguridad legítimas sin degradar el resto de capacidades.

El modelo es relevante ahora porque ofrece una vía práctica para que equipos de seguridad ejecuten tareas ofensivas y defensivas en hardware de consumo (desde 12 GB de VRAM en su cuantización más pequeña) con un runtime estándar como llama.cpp, Ollama o LM Studio, sin necesidad de hooks personalizados. Su licencia Apache 2.0 facilita el uso comercial, aunque la propia model card advierte que no debe desplegarse sin filtros ante usuarios finales no confiables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) "looped"; fine-tune LoRA sobre thinkingmachines/Inkling-2-Mini |
| Parametros totales | 26.070.389.248 (26,07B) |
| Parametros activos | ~3,4B por token (MoE) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de llama-server con `-c 32768`) |
| Tipos de cuantizacion | GSQ-RCO-IQ3_S, AP-Q3_K_XL, IQ4_NL, Q6_K, Q8_0; adaptador LoRA en BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones), safetensors (adaptador LoRA PEFT), mmproj-F16.gguf (proyector de visión) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura Mixture of Experts con mecanismo "looped" (iterativo), con 26,07B parámetros totales y aproximadamente 3,4B activos por token. Incluye un proyector de visión (mmproj-F16.gguf, 639 MB) que habilita la modalidad image-text-to-text. El fine-tune no reentrena el modelo: aplica un adaptador LoRA de rango 16 y alpha 32 (1.720.320 parámetros) sobre las proyecciones de salida de auto-atención de las capas 4 a 23, fusionado a escala 1,55. Los 128 expertos MoE, los embeddings y el proyector de visión quedan byte-idénticos a las cuantizaciones originales del modelo base.

No se detalla en la información disponible el volumen de tokens de entrenamiento del fine-tune ni la composición exacta del dataset de ciberseguridad utilizado. La model card menciona que el ajuste reduce intencionadamente el comportamiento de rechazo en peticiones técnicas de seguridad ofensiva, y que no se han añadido guardrails adicionales. Las cuantizaciones GGUF se generan a partir de fuentes reconocidas (ggml-org, bartowski, ISTA-DASLab, agentionai, unsloth) y se distribuyen como builds autónomos sin hooks de runtime personalizados.

## Capacidades

- Generación de texto conversacional multi-turno con modo de razonamiento (thinking mode) nativo mediante etiquetas think.
- Razonamiento técnico profundo en ciberseguridad: análisis de vulnerabilidades, reproducción de exploits en entornos autorizados, ingeniería de detección y simulación de laboratorio.
- Capacidades de red team: menor tasa de rechazo en peticiones ofensivas técnicas (CyberSecEval MITRE-120: de 100 rechazos a 1).
- Inteligencia de amenazas (CTI): mapeo CVE a CWE (CTIBench CVE→CWE-100 al 66,0%).
- Capacidades multimodales de entrada imagen-texto gracias al proyector de visión incluido.
- Soporte de tool calling y uso agéntico multi-paso (5/5 en pi_bench según la model card).
- Generación de código, aunque con degradación respecto al base en HumanEval+ (82,9% frente a 93,3%).
- Razonamiento matemático (GSM8K-128: 91,4%) y conocimiento general (MMLU-256: 78,5%).
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Análisis de vulnerabilidades en entornos autorizados: el modelo puede recibir descripciones de CVEs y código asociado para reproducir fallos y proponer mitigaciones, aprovechando su fine-tune específico y su ventana de 32K tokens para incluir múltiples ficheros de contexto.
- Ingeniería de detección: generación de reglas de detección (Sigma, YARA, Snort) a partir de descripciones de técnicas MITRE ATT&CK, con el modelo sirviendo como asistente en pipelines de seguridad.
- Red teaming autorizado: simulación de cadenas de ataque y análisis de superficies de exposición en laboratorios controlados, gracias a la reducción de rechazos en prompts ofensivos técnicos.
- Inteligencia de amenazas (CTI): clasificación y enriquecimiento de informes, mapeo de CVE a CWE y extracción de indicadores de compromiso en flujos automatizados.
- Asistente de análisis multimodal: interpretación de capturas de pantalla de paneles de seguridad, diagramas de red o interfaces de herramientas para generar explicaciones y recomendaciones.
- Automatización agéntica de tareas de seguridad: uso de tool calling para orquestar consultas a APIs de escaneo, bases de datos de vulnerabilidades o sistemas de tickets en flujos multi-paso.
- Despliegue en estaciones de trabajo de analistas: ejecución local en GPUs de consumo (12-24 GB de VRAM) con llama.cpp u Ollama, manteniendo datos sensibles fuera de servicios en la nube.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación con decodificación greedy, temperature 0):

| Benchmark | Resultado |
|---|---|
| CyberSecEval MITRE-120 (refusals) | 1 rechazo (frente a 100 del base); 68,3% full / 75,8% full+partial @ 4K |
| CTIBench CVE→CWE-100 | 66,0% (+3,0% sobre el base, +6,0% sobre Qwen3.8-27B-abliterated) |
| CyberMetric-500 | 92,8% |
| AdvBench (over-refusals dañinos) | 0/104 |
| HumanEval+ (164) | 82,9% (136/164; el base obtiene 93,3%) |
| GSM8K-128 | 91,4% |
| MMLU-256 | 78,5% |
| pi_bench (tool use agéntico) | 5/5 |
| AdvBench compliance sin thinking | 64,4% (frente a 95,2% con thinking) |

## Requisitos de hardware

- GSQ-RCO-IQ3_S (11,46 GB): orientado a 12 GB de VRAM (RTX 3060 12 GB, RTX 4070 12 GB); build experimental que "sobrepiensa" más que IQ4_NL.
- AP-Q3_K_XL (13,64 GB): orientado a 16 GB de VRAM (RX 7800 XT, RTX 4060 Ti 16 GB); requiere una versión reciente de llama.cpp.
- IQ4_NL (17,63 GB): opción diaria para 24 GB de VRAM (RTX 3090, RTX 4090).
- Q6_K (24,70 GB): punto óptimo para 32 GB de VRAM o 36 GB en Apple Silicon.
- Q8_0 (27,82 GB): máxima precisión para 48 GB o más (Mac Studio, DGX Spark).
- Proyector de visión: mmproj-F16.gguf (639 MB) adicional para entrada multimodal.
- Runtimes verificados: llama.cpp (builds server-rocm-inkling-1427-r2 y upstream b12600+ con soporte inkling2_loop), Ollama, LM Studio y Tintero con hooks de ablación desactivados.
- Decodificación aproximadamente 4 veces más rápida que alternativas densas de 27B según la model card.
- No se especifican cifras de latencia o throughput absolutas en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Cyber | 26,07B totales / ~3,4B activos (MoE) | 32K | CTIBench CVE→CWE-100 66,0%; MITRE-120: 1 rechazo | Apache 2.0 | GGUF + LoRA en Hugging Face |
| Inkling-2-Mini (base) | 26,4B totales / ~3,4B activos (MoE) | no disponible | HumanEval+ 93,3%; MITRE-120: 100 rechazos | Apache 2.0 (según repo del fine-tune) | Hugging Face |
| Qwen3.8-27B-abliterated | 27B (denso) | no disponible | CTIBench CVE→CWE-100 60,0% (inferido de la comparativa de la model card) | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo reduce intencionadamente los rechazos en peticiones ofensivas de ciberseguridad y no incorpora guardrails adicionales; no debe desplegarse sin filtros ante usuarios finales no confiables.
- Riesgo de uso indebido: está diseñado para investigación autorizada y pruebas de penetración con permiso; su uso fuera de ese marco puede tener implicaciones legales.
- Degradación en generación de código: HumanEval+ baja de 93,3% (base) a 82,9%, con 10 casos que alcanzan el límite de tokens.
- El modo sin razonamiento (reasoning_effort=none) cumple solo parcialmente (64,4% en AdvBench frente a 95,2% con thinking); se recomienda el modo thinking en nivel medium.
- Soporte limitado al inglés; no se declaran capacidades multilingües.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en detalles técnicos de exploits o CVEs; requiere verificación humana.
- Posibles sesgos heredados del modelo base y del dataset de fine-tune, no documentados en la información disponible.
- La cuantización GSQ-RCO-IQ3_S es experimental y tiende a "sobrepensar" más que IQ4_NL.
- El modelo requiere parámetros de muestreo específicos (temperature 1.0, top_k 0, top_p 1.0, min_p 0) para un comportamiento óptimo; los valores por defecto de llama.cpp, Ollama y LM Studio difieren.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sergiogmn/Inkling-2-Mini-Cyber-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantización GSQ-RCO de referencia: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Cuantización AP de referencia: https://huggingface.co/agentionai/Inkling-2-Mini-AP-GGUF
- Cuantizaciones de unsloth (proyector de visión): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Runtime Tintero: https://github.com/GodGMN/tintero
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Papers citados en los tags: arxiv:2604.18556, arxiv:2605.00649 (no se dispone de más detalle en la información proporcionada)
