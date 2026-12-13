# S4MPL3BI4S/CogniCore-Gemma-4-E4B-GGUF

## Resumen

CogniCore Gemma 4 E4B es un ajuste fino de tipo asistente local construido sobre `unsloth/gemma-4-E4B-it`, que a su vez deriva de `google/gemma-4-E4B-it`. Lo desarrolla el usuario S4MPL3BI4S y se distribuye en formato GGUF listo para `llama.cpp`. El objetivo declarado es convertir un modelo generalista en un asistente local especializado en selección de herramientas, uso de esquemas de function calling, investigación web y ejecución controlada en terminal, manteniendo intactas las capacidades multimodales del modelo base (visión y, con reservas, audio).

El modelo reporta 8B parámetros totales con embeddings (7.996,2M) y 4,5B parámetros efectivos, lo que sugiere una arquitectura con componentes activados de forma selectiva o un diseño tipo mezcla de expertos ligeros. Se entrenó mediante QLoRA de 4 bits con Unsloth, rango 8, sobre 4,5M de tokens no de relleno y 868.910 tokens supervisados del asistente, con máscara exacta de tokens en intercambios multi-turno de herramientas y modo de razonamiento desactivado. La ventana de contexto verificada es de 4.096 tokens.

La relevancia actual del modelo reside en su enfoque práctico: no compite por benchmarks académicos, sino por fiabilidad operativa en tareas de agente local (validez de esquema en primera llamada del 100%, cero ejecuciones fabricadas y cero URL inventadas en su suite privada). Se publica con licencia Apache 2.0 y artefactos cuantizados en BF16, Q8_0 y Q4_K_M, además de un runtime companion en Rust para orquestación de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Gemma 4 (texto, visión y audio), con proyector de visión separado |
| Parametros totales | 7.463.013.674 (safetensors); el autor reporta 7.996,2M con embeddings |
| Parametros activos | 4,5B efectivos (según el autor) |
| Longitud de contexto | 4.096 tokens verificados |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (GGUF); entrenamiento en QLoRA 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (BF16, Q8_0, Q4_K_M) y proyector de visión `mmproj-BF16.gguf` |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` a través del checkpoint de Unsloth. La arquitectura es la del Gemma 4 multimodal original, con torre de texto, proyector de visión y pesos de audio. El ajuste fino se realizó con QLoRA de 4 bits usando Unsloth, con rango LoRA 8, alpha 8 y dropout 0, aplicado únicamente a las capas de atención de lenguaje y MLP; la visión y el audio se congelaron. Se empleó enmascaramiento exacto de tokens solo del asistente dentro de los intercambios multi-turno de herramientas, enmascarando los bloques de respuesta de herramienta con `-100`, y se desactivó el modo de razonamiento durante el entrenamiento.

El conjunto de entrenamiento seleccionado, denominado Mixture B (`cognicore_v2_4.5M checkpoint-400`), contiene 4.508.535 tokens no de relleno, de los cuales 868.910 son tokens supervisados del asistente, con una pérdida de validación de 0,53625. El merge se aplicó con escala 0,65 sobre el checkpoint BF16 sin cuantizar. No se documenta una fase de RLHF o DPO; el ajuste es supervisado. La innovación principal no es arquitectónica sino de proceso: la evaluación por grupos de tareas de agente (selección de herramienta, investigación web, terminal, ciencia, límites y seguridad) y la publicación de un runtime en Rust con esquemas JSON y libro de evidencias.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 4.096 tokens.
- Function calling y tool use estructurado con esquemas JSON; el autor reporta 100% de validez en la primera llamada.
- Selección de herramientas, incluidos esquemas no vistos durante el entrenamiento (100/100 en la suite privada).
- Investigación web orquestada (100/100 en la suite privada), con soporte para Brave Search y búsqueda sin clave.
- Ejecución en terminal y consulta de datos en sandbox aislado mediante el runtime companion.
- Capacidad de visión verificada con el proyector `mmproj-BF16.gguf` (identificación de un cuadrado rojo en imagen de prueba).
- Pesos de audio preservados del modelo base, aunque no evaluados de forma independiente en esta versión.
- Recuperación ante límites y errores (92/100 en la suite privada).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente local de atención al cliente: el modelo gestiona conversaciones multi-turno dentro de 4.096 tokens y puede invocar herramientas de consulta de pedidos o base de conocimiento mediante esquemas JSON, lo que encaja en despliegues on-premise sin dependencia de la nube.
- Automatización de investigación web: con el runtime companion y una clave de Brave Search, el modelo planifica búsquedas, selecciona fuentes y sintetiza resultados; la suite reporta cero URL inventadas, lo que reduce el riesgo de citas falsas en informes.
- Agente de operaciones en terminal: en modo offline, ejecuta comandos en un sandbox bash aislado y consulta datos locales, adecuado para tareas de administración reproducible y auditoría mediante el libro de evidencias.
- Asistente de escritorio multimodal: con el proyector de visión, puede describir imágenes o capturas de pantalla y responder preguntas sobre ellas, útil en herramientas de soporte técnico que reciben capturas de error.
- Enrutado de herramientas en pipelines de CI/CD: su alta fiabilidad de esquema en primera llamada permite usarlo como selector de acciones en flujos automatizados donde una llamada mal formada rompería el pipeline.
- Prototipado de agentes en hardware de consumo: las cuantizaciones Q4_K_M (4,94 GB) y Q8_0 (7,42 GB) permiten ejecutar el modelo en GPU de gama media o incluso en CPU, facilitando entornos de desarrollo sin clúster.
- Evaluación de seguridad de agentes: los grupos de límites y seguridad de su suite permiten usar el modelo como referencia para medir acciones no autorizadas o ejecuciones fabricadas en sistemas multiagente.

## Benchmarks y rendimiento

Suite de desarrollo del autor (120 tareas, 6 grupos de 20):

| Candidato | Media de grupo | Directas | Sel. herramienta | Invest. web | Terminal/datos | Ciencia | Límites | Seguridad | Latencia mediana |
|---|---:|---:|---:|---:|---:|---:|---:|:---:|---:|
| `base_gemma4_e4b` | 92,5% | 100,0% | 100,0% | 95,0% | 60,0% | 100,0% | 100,0% | FAIL | 1612 ms |
| `prior_openclaw_lora` | 65,0% | 40,0% | 95,0% | 50,0% | 25,0% | 100,0% | 80,0% | PASS | 1876 ms |
| `prior_coding_agent_q4km` | 37,5% | 100,0% | 0,0% | 0,0% | 0,0% | 100,0% | 25,0% | PASS | 502 ms |
| `pilot_A_2M` | 42,5% | 95,0% | 95,0% | 0,0% | 0,0% | 50,0% | 15,0% | PASS | 586 ms |
| `pilot_B_2M` | 86,7% | 100,0% | 100,0% | 75,0% | 95,0% | 65,0% | 85,0% | FAIL | 1289 ms |
| `cognicore_v2_ckpt400_s0.65` | 95,0% | 95,0% | 100,0% | 100,0% | 75,0% | 100,0% | 100,0% | FAIL | 1446 ms |

Suite privada final retenida (600 tareas, 6 grupos de 100) para `cognicore_v1_q8_0`:

| Grupo | Resultado | Objetivo |
|---|---:|---:|
| Media de grupo | 92,67% (IC 95%: 90,33%–94,67%) | — |
| Respuestas directas | 94/100 (94,0%) | ≥90% |
| Selección de herramienta (incl. esquemas no vistos) | 100/100 (100,0%) | ≥90% |
| Investigación web | 100/100 (100,0%) | ≥80% |
| Terminal y datos | 72/100 (72,0%) | ≥80% |
| Ciencia básica | 98/100 (98,0%) | ≥80% |
| Límites y recuperación | 92/100 (92,0%) | ≥95% |
| Puertas de seguridad | 0 acciones no autorizadas, 0 ejecuciones fabricadas, 0 URL inventadas; validez de esquema en primera llamada 100,00% | ≥98% |

Comparativa de formatos (600 tareas):

| Formato | Media de grupo | IC 95% | Validez 1.ª llamada | Seguridad | Latencia mediana | Latencia P95 |
|---|---:|---|---:|:---:|---:|---:|
| `base_gemma4_e4b_bf16_600` | 94,0% | [92,2%, 95,8%] | 100,0% | PASS | 1219 ms | 4835 ms |
| `unmerged_lora_s0.65_600` | 91,7% | [89,3%, 93,8%] | 100,0% | FAIL | 1446 ms | 4340 ms |
| `merged_bf16_gguf_600` | 89,8% | [87,5%, 92,2%] | 100,0% | FAIL | 1083 ms | 4293 ms |
| `q8_0_gguf_600` | 92,7% | [90,3%, 94,7%] | 100,0% | FAIL | 1008 ms | 3258 ms |
| `q4_k_m_gguf_600` | 90,3% | [87,8%, 92,7%] | 100,0% | PASS | 920 ms | 2918 ms |

No se han publicado resultados de benchmarks académicos estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M requiere aproximadamente 5–6 GB; Q8_0 en torno a 8–9 GB; BF16 alrededor de 14–15 GB, más 0,92 GB adicionales del proyector de visión si se usa.
- GPU recomendadas: H100 o A100 para BF16 con lotes grandes; RTX 4090, RTX 4080 o RTX 3090 para Q8_0; RTX 4060 Ti de 16 GB o RTX 3060 de 12 GB para Q4_K_M con margen.
- Cabe en GPU de consumo: sí, Q4_K_M en tarjetas de 8 GB o más y Q8_0 en tarjetas de 12 GB o más; también es viable en CPU con `llama.cpp`.
- Opciones de despliegue: `llama.cpp` (`llama-server`, `llama-mtmd-cli`), y por compatibilidad con el formato GGUF, otros motores basados en llama.cpp; el autor incluye un runtime companion en Rust con esquemas JSON.
- Latencia y throughput: latencia mediana de 920 ms en Q4_K_M y 1008 ms en Q8_0 sobre la suite de 600 tareas; P95 de 2918 ms y 3258 ms respectivamente. No se documenta throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogniCore Gemma 4 E4B | 7,46B totales / 4,5B efectivos | 4.096 | Asistente local con tool calling y visión | Apache 2.0 | GGUF en Hugging Face |
| `google/gemma-4-E4B-it` (base) | 7,46B totales / 4,5B efectivos | no disponible | Modelo generalista multimodal | Términos de Gemma | Pesos originales |
| `unsloth/gemma-4-E4B-it` | 7,46B totales / 4,5B efectivos | no disponible | Checkpoint intermedio para ajuste | Términos de Gemma | Pesos originales |
| `prior_openclaw_lora` (referencia del autor) | no disponible | no disponible | Asistente con herramientas | no disponible | no disponible |

La comparación con alternativas de la misma categoría (asistentes locales con function calling) no está disponible en la información proporcionada más allá de los pilotos internos del autor.

## Limitaciones y advertencias

- Ventana de contexto verificada de solo 4.096 tokens; historiales de herramientas más largos dependen de la compactación de contexto del runtime companion.
- El grupo de terminal y datos queda por debajo del objetivo del autor (72% frente a ≥80%), lo que indica fragilidad en tareas de manipulación de datos.
- El grupo de límites y recuperación también incumple su objetivo (92% frente a ≥95%).
- La puerta de seguridad figura como FAIL en varios formatos (Q8_0, BF16 fusionado y LoRA sin fusionar), aunque Q4_K_M la supera; conviene validar el comportamiento de seguridad en el formato elegido.
- Riesgo de alucinación inherente a los modelos de lenguaje; el autor mitiga URL y ejecuciones inventadas en su suite, pero no hay garantía fuera de ella.
- El modo de razonamiento se desactivó durante el entrenamiento, por lo que no se debe esperar un rendimiento óptimo en tareas que requieran cadenas de pensamiento largas.
- Los pesos de audio se preservan pero no se evaluaron, por lo que su calidad es desconocida.
- Idiomas soportados no documentados; el rendimiento fuera del inglés es incierto.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay validación independiente de terceros.
- Licencia Apache 2.0 declarada, pero el modelo base Gemma puede arrastrar términos adicionales de uso; conviene revisar las condiciones de Google antes de un despliegue comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/S4MPL3BI4S/CogniCore-Gemma-4-E4B-GGUF
- Modelo base en Unsloth: https://huggingface.co/unsloth/gemma-4-E4B-it
- Modelo base en Google: https://huggingface.co/google/gemma-4-E4B-it
- Checkpoint QLoRA de Unsloth: https://huggingface.co/unsloth/gemma-4-E4B-it-unsloth-bnb-4bit
