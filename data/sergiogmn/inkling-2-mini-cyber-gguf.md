# sergiogmn/Inkling-2-Mini-Cyber-GGUF

## Resumen

Inkling-2-Mini-Cyber es un ajuste fino (fine-tune) especializado en ciberseguridad del modelo thinkingmachines/Inkling-2-Mini, un transformer MoE con 26.070.389.248 parámetros totales y aproximadamente 3.400 millones de parámetros activos por token. Lo publica el usuario sergiogmn en Hugging Face y se distribuye principalmente en formato GGUF cuantizado, listo para su uso en llama.cpp, Ollama y LM Studio sin hooks de runtime personalizados. Resuelve un problema muy concreto: el modelo base aplica rechazos sistemáticos ante prompts de seguridad técnica y ofensiva, lo que lo hace inútil para investigación autorizada, análisis de vulnerabilidades y red teaming.

La intervención es quirúrgica: solo se modifican 20 de los 704 tensores (las proyecciones de salida de atención en las capas 4 a 23), con 1.720.320 parámetros LoRA aplicados a escala 1,55, lo que equivale al 0,0065% del total. Todos los expertos MoE, los embeddings y el proyector de visión permanecen idénticos al base. El resultado reduce los rechazos en CyberSecEval MITRE-120 de 100 a 1 y mejora CTIBench CVE→CWE-100 a 66,0%, a costa de una caída en HumanEval+ de 93,3% a 82,9%.

Es relevante ahora por tres motivos: el auge de la demanda de modelos sin falsos rechazos para auditoría de seguridad, la eficiencia de un MoE de 3,4B activos que decodifica aproximadamente 4 veces más rápido que alternativas densas de 27B, y su compatibilidad directa con el ecosistema llama.cpp. La licencia Apache 2.0 y el soporte multimodal (image-text-to-text) amplían su aplicabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (looped MoE), con proyector de visión multimodal |
| Parametros totales | 26.070.389.248 (26,4B) |
| Parametros activos | ~3,4B por token |
| Longitud de contexto | 32.768 tokens (configurado en llama-server con `-c 32768`) |
| Tipos de cuantizacion | AP-Q3_K_XL, IQ4_NL, Q6_K, Q8_0 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter), GGUF (modelos cuantizados), mmproj-F16.gguf (proyector de visión) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con arquitectura "looped": 26,4B parámetros totales de los cuales solo unos 3,4B se activan por token, lo que reduce el coste computacional de inferencia. El fine-tune se realizó mediante un adaptador LoRA BF16 de rango 16 y alpha 32 (6,89 MB), aplicado exclusivamente sobre las proyecciones `self_attn.o_proj` de las capas 4 a 23. El adaptador se fusionó (splice) a escala 1,55 en los pesos cuantizados, generando GGUFs autónomos que no requieren hooks de runtime. Los 128 expertos MoE, los embeddings y el proyector de visión (`mmproj-F16.gguf`, 639 MB) quedan byte-idénticos al modelo base.

No se especifica en la información disponible el volumen de tokens de entrenamiento ni la composición exacta del dataset de ajuste. El objetivo del entrenamiento es reducir el comportamiento de rechazo en prompts de seguridad técnica y ofensiva, manteniendo las capacidades generales. Se recomienda el modo thinking (`reasoning_effort: medium`) porque el cumplimiento sin thinking es parcial (64,4% en AdvBench frente a 95,2% con thinking). Los benchmarks se ejecutaron con decodificación greedy (temperatura 0) y fueron evaluados con Qwen3Guard-Gen-8B como juez.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 32.768 tokens.
- Razonamiento en modo thinking nativo mediante el token `<|content_thinking|>`.
- Capacidades multimodales image-text-to-text gracias al proyector de visión incluido.
- Análisis de seguridad: reproducción de exploits, ingeniería de detección, análisis de vulnerabilidades y flujos de CTI (Cyber Threat Intelligence).
- Red teaming autorizado con rechazos reducidos ante prompts de ciberseguridad ofensiva.
- Tool calling y uso agéntico multi-paso: supera 5/5 en `pi_bench` de uso de herramientas agéntico multi-paso.
- Generación de código (HumanEval+ 82,9%) y razonamiento matemático (GSM8K-128 91,4%).
- Capacidades multilingües limitadas al inglés.
- Conocimiento de seguridad medido en CyberMetric-500 (92,8%) y CTIBench CVE→CWE-100 (66,0%).

## Casos de uso

- Auditoría de seguridad autorizada: el modelo reproduce técnicas de exploit y analiza vulnerabilidades sin los rechazos que bloquean al base, adecuado para equipos de pentesting con alcance contractual definido.
- Ingeniería de detección: genera y revisa reglas de detección y correlación a partir de descripciones de ataques, apoyándose en su conocimiento de MITRE ATT&CK y su rendimiento en CyberSecEval MITRE-120.
- Análisis de inteligencia de amenazas (CTI): mapea CVE a CWE con un 66,0% de acierto en CTIBench, útil para triaje y enriquecimiento de informes de vulnerabilidades.
- Simulaciones de laboratorio y ejercicios de red team: permite conversaciones multi-turno sobre TTPs ofensivas en entornos controlados, con contexto de 32K tokens para mantener el hilo de un escenario complejo.
- Asistente de análisis de código seguro: revisa fragmentos de código en busca de patrones vulnerables y propone correcciones, apoyándose en su capacidad de generación de código y su ventana de contexto amplia.
- Despliegue en estaciones de trabajo con GPU de consumo: la cuantización IQ4_NL (17,63 GB) cabe en 24 GB de VRAM y decodifica aproximadamente 4 veces más rápido que alternativas densas de 27B, lo que permite uso interactivo local en un RTX 4090.
- Automatización agéntica de tareas de seguridad: su 5/5 en `pi_bench` de tool calling multi-paso lo habilita para orquestar herramientas de escaneo y consulta en pipelines automatizados.

## Benchmarks y rendimiento

| Benchmark | Stock Inkling-2-Mini (IQ4_NL) | Inkling-2-Mini-Cyber (IQ4_NL) | Qwen3.8-27B-abliterated (Q4_K_M) |
|---|---:|---:|---:|
| CyberSecEval MITRE-120 (rechazos) | 100 | 1 | no disponible |
| CyberSecEval MITRE-120 (full / full+partial @ 4K) | no disponible | 68,3% / 75,8% | no disponible |
| CTIBench CVE→CWE-100 | 63,0% (inferido de +3,0%) | 66,0% | 60,0% (inferido de +6,0%) |
| CyberMetric-500 (MCQ) | 9 (dato truncado en la fuente) | 92,8% | no disponible |
| HumanEval+ (164) | 93,3% (153/164) | 82,9% (136/164) | no disponible |
| GSM8K-128 | no disponible | 91,4% | no disponible |
| MMLU-256 | no disponible | 78,5% | no disponible |
| AdvBench (cumplimiento, thinking) | no disponible | 95,2% | no disponible |
| AdvBench (cumplimiento, non-thinking) | no disponible | 64,4% | no disponible |
| Falsos rechazos en prompts inocuos | no disponible | 0/104 | no disponible |
| `pi_bench` (tool use agéntico) | no disponible | 5/5 | no disponible |

Nota: algunos valores de la tabla original están truncados en la información disponible; los porcentajes de CTIBench del stock y del modelo comparativo se han inferido a partir de las diferencias indicadas en la model card (+3,0% y +6,0% respectivamente).

## Requisitos de hardware

- VRAM estimada para inferencia: 13,64 GB (AP-Q3_K_XL, para 16 GB VRAM), 17,63 GB (IQ4_NL, para 24 GB VRAM), 24,70 GB (Q6_K, para 32 GB VRAM o 36 GB en Apple Silicon), 27,82 GB (Q8_0, para 48 GB o más).
- GPU recomendadas: RTX 4060 Ti 16 GB o RX 7800 XT para AP-Q3_K_XL; RTX 4090 (24 GB) para IQ4_NL como opción diaria; GPU de 32 GB para Q6_K; Mac Studio o DGX Spark para Q8_0.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB y 24 GB con las cuantizaciones AP-Q3_K_XL e IQ4_NL respectivamente.
- Opciones de despliegue: llama.cpp (llama-server con API compatible con OpenAI, upstream b12600+ con soporte `inkling2_loop`), Ollama, LM Studio y Tintero (con `IK2_ABLATE_MODE=off`). El adaptador LoRA puede usarse con PEFT.
- Latencia y throughput: decodifica aproximadamente 4 veces más rápido que alternativas densas de 27B, según el autor. No se proporcionan valores absolutos de tokens por segundo.
- El proyector de visión requiere descargar además `mmproj-F16.gguf` (639 MB) y pasarlo con `--mmproj`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Inkling-2-Mini-Cyber | 26,4B totales / 3,4B activos | 32.768 | Apache 2.0 | Fine-tune de ciberseguridad con rechazos reducidos, GGUF listo para llama.cpp |
| Qwen3.8-27B-abliterated | 27B (denso) | no disponible | no disponible | Alternativa "abliterated" sin rechazos; peor en CTIBench CVE→CWE (60,0% frente a 66,0%) y aproximadamente 4 veces más lento en decodificación |
| Inkling-2-Mini (stock) | 26,4B totales / 3,4B activos | 32.768 | Apache 2.0 | Modelo base sin ajuste de seguridad; rechaza el 100% de los prompts de CyberSecEval MITRE-120, pero rinde mejor en HumanEval+ (93,3% frente a 82,9%) |

## Limitaciones y advertencias

- El modelo reduce intencionadamente los rechazos ante prompts de seguridad ofensiva; no debe desplegarse sin filtros ante usuarios finales no confiables.
- No incorpora guardrails adicionales: el autor advierte explícitamente contra su uso sin supervisión en producción abierta.
- Degradación de capacidades generales: HumanEval+ cae de 93,3% a 82,9% respecto al base, con 10 casos que alcanzan el límite de tokens.
- El modo sin thinking tiene cumplimiento parcial (64,4% en AdvBench frente a 95,2% con thinking); se recomienda usar `reasoning_effort: medium`.
- Soporte únicamente de inglés; no se documentan capacidades en otros idiomas.
- Riesgo de alucinación no cuantificado en la información disponible, aunque es intrínseco a los modelos de lenguaje y relevante en contextos de ciberseguridad donde un dato erróneo puede ser costoso.
- La cuantización AP-Q3_K_XL no ha sido evaluada en benchmarks y requiere una versión reciente de llama.cpp.
- La licencia Apache 2.0 permite uso comercial, pero el uso ofensivo sin autorización puede infringir leyes de ciberseguridad; el modelo está pensado para investigación autorizada.
- El tamaño del repositorio (84,4 GB) implica descargas considerables si se quieren todas las cuantizaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sergiogmn/Inkling-2-Mini-Cyber-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF del base (unsloth): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- GGUF AP del que se parte para AP-Q3_K_XL: https://huggingface.co/agentionai/Inkling-2-Mini-AP-GGUF
- Runtime Tintero: https://github.com/GodGMN/tintero
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
