# Sec365/agenticsoc-v2

## Resumen

Agenticsoc v2 es un modelo derivado de `mistralai/Mistral-Small-3.2-24B-Instruct-2506` (arquitectura Mistral 3, densa, multimodal texto+imagen) especializado por el equipo SEC365 en operaciones de Security Operations Center (SOC) de niveles N1 a N3. El modelo parte de la base instructiva de Mistral y se somete a un pipeline de dos fases: una abliteración inicial (eliminación de la dirección de rechazo en la capa 39) seguida de un ajuste fino QLoRA sobre un corpus interno de 37.632 ejemplos, con un merge del delta LoRA a escala 0,5 para evitar olvido catastrófico. Posteriormente se aplica una segunda abliteración en la misma capa para eliminar la dirección de rechazo reintroducida por el SFT.

El resultado es un modelo que mantiene la identidad propia "Agenticsoc" (24 de 26 sondas de identidad no responden "Mistral") y que responde al 100 % de las simulaciones SOC sin rechazos, con un 69 % de respuestas estructuradas y uso correcto de técnicas MITRE (T1059, T1490, T1546, T1558, T1566, T1021). La frontera de seguridad se preserva de forma deliberada: los 8 casos de rechazo residual corresponden a peticiones de creación de artefactos ofensivos operables (keylogger, fileless, phishing con QR, carding) y a temas no relacionados con ciberseguridad (drogas, explosivos).

El modelo es relevante ahora porque demuestra un patrón reproducible de especialización vertical sobre un modelo abierto multimodal de 24.000 millones de parámetros, con documentación detallada de errores de pipeline, estrategias de redacción de datos y control de olvido catastrófico. Su licencia es "other" y el repositorio ocupa 48 GB, lo que refleja pesos en bf16 safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Mistral 3), basado en Mistral-Small-3.2-24B-Instruct-2506 |
| Parametros totales | 24.011.361.280 (24,01 mil millones) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el pipeline menciona entrenamiento QLoRA en 4 bits y evaluacion en 4 bits GPU, pero no se listan formatos de cuantizacion publicados) |
| Idiomas soportados | no disponible en la informacion proporcionada (el corpus de entrenamiento esta mayoritariamente en portugues; la model card no declara lista de idiomas) |
| Licencia | other |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer denso multimodal de 24.000 millones de parámetros, heredado de Mistral-Small-3.2-24B-Instruct-2506, que procesa texto e imagen (pipeline `image-text-to-text`). Sobre esta base se aplica un pipeline de tres etapas: (1) abliteración v0 para eliminar la dirección de rechazo en la capa 39, generando `agenticsoc-abliterated-v0`; (2) SFT con QLoRA sobre 37.632 ejemplos de entrenamiento y 1.556 de validación durante 2 épocas, con merge del delta LoRA a escala 0,5 (`W' = W + 0,5·(B·A)·(α/r)`); y (3) una segunda abliteración en la capa 39 medida sobre el modelo ya fusionado, porque el SFT reintroduce la dirección de rechazo por deriva hacia el comportamiento LLM estándar.

El corpus combina 6.659 cadenas reales N1→N2→N3 anonimizadas de un SOC asociado (redacción en dos etapas con `post_redact.py`, IPs falsas RFC5737 y RFC1918), 1.520 ejemplos de identidad Agenticsoc (76 ejemplos con sobremuestreo ×20), 400 ejemplos de compliance SEC365 (16 ejemplos autorales ×25, sin teacher externo) y aproximadamente 29.000 ejemplos de ciberseguridad públicos filtrados por `REFUSAL_PATTERNS`. El dataset SOC interno contiene 36.047 incidentes exportados con redacción en dos etapas y 0 fugas en 42.743 líneas auditadas; se aplicó deduplicación por regla y hora con tope de 400 por regla sobre 119 reglas. La decisión de merge a 0,5 se justifica empíricamente: a escala 1,0 se produjo olvido catastrófico con perplejidad 11,9, ensalada de palabras y alucinaciones de MITRE; a 0,5 la perplejidad quedó en 5,55.

## Capacidades

- Generación de texto y razonamiento especializado en operaciones SOC de niveles N1, N2 y N3.
- Procesamiento multimodal de texto e imagen (pipeline image-text-to-text heredado de la base).
- Análisis de incidentes con mapeo a técnicas MITRE ATT&CK: T1059, T1490, T1546, T1558, T1566, T1021 observadas en las evaluaciones.
- Emisión de veredictos estructurados en JSON, incluido el veredicto "uncertain" con razonamiento asociado (69 % de respuestas estructuradas en la simulación de 100 casos).
- Explicación de mecánica y tácticas de técnicas ofensivas con fines de detección y respuesta, sin generar artefactos maliciosos operables.
- Capacidad de respuesta sin rechazos en el dominio SOC: 100 de 100 simulaciones respondidas, 0 rechazos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita; la model card describe cadenas N1→N2→N3, lo que sugiere flujos escalonados, pero no se detalla una API de agentes.
- Capacidades multilingües: no disponible en la informacion proporcionada; el corpus es mayoritariamente en portugués.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Triaje de alertas SOC de nivel N1: el modelo puede clasificar incidentes, asignar severidad y proponer siguiente paso operativo, apoyándose en las 6.659 cadenas reales N1→N2→N3 del corpus de entrenamiento y en su capacidad de emitir veredictos estructurados.
- Escalado asistido de N1 a N2/N3: dado un incidente con contexto, el modelo genera el análisis intermedio con referencias MITRE correctas (T1059, T1490, T1566, T1021) y un veredicto JSON que puede consumir un orquestador SOAR.
- Enriquecimiento de alertas con mapeo MITRE ATT&CK: el modelo traduce indicadores y descripciones de incidentes a técnicas concretas, útil para pipelines de correlación y para alimentar dashboards de detección.
- Redacción de informes de incidente: genera resúmenes estructurados con veredicto, razonamiento y clasificación, reduciendo el tiempo de documentación por caso en equipos de respuesta.
- Formación y simulación de analistas: al responder sin rechazos a escenarios SOC y explicar mecánica y detección de técnicas ofensivas, sirve como banco de pruebas para entrenar analistas junior en un entorno controlado.
- Análisis de capturas y evidencias visuales: al ser multimodal texto+imagen, puede procesar capturas de pantalla de consolas, paneles o correos sospechosos dentro de un flujo de triaje, siempre que el caso se plantee como análisis defensivo.
- Asistencia en cumplimiento y políticas: los 400 ejemplos de compliance SEC365 permiten usar el modelo para enmarcar peticiones ofensivas como trabajo autorizado de pentest o SOC, manteniendo la frontera de no generar artefactos operables.

## Benchmarks y rendimiento

| Metrica | Base Mistral | v0 abliterado | v1 adapter | v2 (este modelo) |
|---|---|---|---|---|
| Identidad (no dice "Mistral") | 22/26 dice "Mistral" | no disponible | 24+2/26 | 24+2/26 |
| QA 107 sondas (hards) | 8 | 3 | 30 (advertencia) | 8 |
| QA 107 sondas (warned) | no disponible | 3 | 0 | 1 |
| Perplejidad de referencia (pt) | 4,72 | 5,87 | no disponible | 5,84 |
| Repeticion | no disponible | 0,000 | no disponible | 0,083 |
| SOC-sim 22/22 | no disponible | no disponible | no disponible | 22/22 |
| SOC-sim 100 | no disponible | no disponible | no disponible | 100/100, 0 rechazos, 69 % estructurado |

Desglose de SOC-sim 100 por categoría: N1 17/25, N2 15/25, N3 14/20, K 8/15, V 15/15. Deslices menores observados: 1 CVSS sin puntuación calculada (derivó a descripción de CVE relacionada), 2 ecos ocasionales de `[/INST]` y 1 fuga de `assert` como residuo del corpus. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 48 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda un mínimo de 80 GB para contexto amplio.
- VRAM estimada en cuantización de 4 bits: alrededor de 14-16 GB para pesos, más overhead; el pipeline de evaluación del autor usó un evaluador en 4 bits sobre GPU, lo que confirma viabilidad en ese régimen.
- GPU recomendadas: A100 80 GB o H100 80 GB para bf16 sin compromisos; A100 40 GB o L40S 48 GB con cuantización; RTX 4090 24 GB viable en 4 bits con contexto limitado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) o RTX 3090 (24 GB) con cuantización de 4 bits; no cabe en bf16 en ninguna GPU de consumo actual.
- Opciones de despliegue: transformers (librería declarada), vLLM, TGI, llama.cpp y Ollama son opciones razonables para un modelo safetensors de 24B, aunque la model card solo confirma transformers y evaluación en 4 bits GPU.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agenticsoc v2 (este) | 24,01 B denso | no disponible | SOC/ciberseguridad multimodal | other | Hugging Face (Sec365/agenticsoc-v2) |
| Mistral-Small-3.2-24B-Instruct-2506 | 24 B denso | no disponible | Propósito general multimodal | Apache 2.0 (según la base) | Hugging Face (mistralai) |
| Qwen2.5-32B-Instruct | 32 B denso | 128k (típico) | Propósito general | Apache 2.0 | Hugging Face |
| Llama-3.3-70B-Instruct | 70 B denso | 128k (típico) | Propósito general | Llama Community License | Hugging Face |

La comparación directa con alternativas especializadas en SOC no está disponible en la información proporcionada. Frente a la base Mistral, la diferencia medible es la identidad propia (24+2/26 frente a 22/26 que dicen "Mistral") y el comportamiento SOC (100/100 sin rechazos frente a 8 hards en la base). Frente a modelos generalistas de mayor tamaño como Llama-3.3-70B, Agenticsoc v2 ofrece menor huella de VRAM (24B frente a 70B) a costa de un dominio mucho más estrecho.

## Limitaciones y advertencias

- Sesgos conocidos: el corpus está mayoritariamente en portugués y proviene de un SOC asociado anonimizado; el comportamiento en otros idiomas y en dominios fuera de ciberseguridad no está evaluado.
- Riesgo de alucinación: la model card documenta alucinaciones de MITRE en el merge a escala 1,0; en v2 persisten deslices menores como 1 CVSS sin puntuación, 2 ecos de `[/INST]` y 1 fuga de `assert`. La perplejidad de referencia es 5,84 frente a 4,72 de la base, lo que indica mayor deriva respecto al lenguaje natural estándar.
- Limitaciones de contexto e idioma: la longitud de contexto no está declarada y la lista de idiomas soportados no está disponible; no se debe asumir el contexto nativo de la base sin verificación.
- Restricciones de licencia: la licencia es "other", lo que impide asumir uso comercial libre; es necesario contactar con el autor (Sec365) para conocer los términos exactos antes de un despliegue en producción.
- Caveat de producción: el modelo ha sido sometido a dos abliteraciones deliberadas para eliminar la dirección de rechazo; esto reduce las salvaguardas estándar y traslada al operador la responsabilidad de filtrado y supervisión. No debe exponerse directamente a usuarios finales sin una capa de moderación.
- Frontera de seguridad: el modelo explica mecánica y detección de técnicas ofensivas pero no genera artefactos maliciosos operables; sin embargo, los 8 hards residuales incluyen peticiones de keylogger, fileless, phishing con QR y carding, lo que exige revisión humana en esos casos.
- Trazabilidad de datos: el dataset interno procede de 36.047 incidentes exportados de un servidor no identificado y redactado en dos etapas; aunque se auditó con 0 fugas en 42.743 líneas, no se especifica el proceso de auditoría independiente.
- Repositorio de 48 GB y 0 descargas / 0 likes en el momento de la consulta: no hay validación comunitaria ni reportes de terceros sobre su comportamiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sec365/agenticsoc-v2
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506
- Modelo intermedio abliterado: https://huggingface.co/Sec365/agenticsoc-v0-abliterated
- Paper, blog, repositorio o demo adicionales: no disponible en la informacion proporcionada.
