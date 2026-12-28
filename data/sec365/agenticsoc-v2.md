# Sec365/agenticsoc-v2

## Resumen

Agenticsoc v2 es un modelo derivado de `mistralai/Mistral-Small-3.2-24B-Instruct-2506` (arquitectura Mistral 3, densa, multimodal texto+imagen) especializado en operación de centros de operaciones de seguridad (SOC) de los niveles N1 a N3 para la empresa SEC365. El autor, Sec365, aplica sobre la base un proceso en dos fases: primero una abliteration de la dirección de rechazo en la capa 39, después un ajuste fino con QLoRA (SFT) sobre un corpus interno de 37.632 ejemplos de entrenamiento y 1.556 de validación, y finalmente una segunda abliteration en la misma capa para eliminar la dirección de rechazo que el SFT reintroduce.

El modelo está pensado para asistencia operativa real de analistas SOC: triaje de incidentes, enriquecimiento con MITRE ATT&CK, generación de veredictos estructurados en JSON y razonamiento multi-paso entre niveles N1, N2 y N3. Su relevancia actual radica en que conjuga capacidades multimodales (imagen y texto) con una frontera de seguridad explícita: explica mecánica, táctica y detección de técnicas ofensivas, pero el autor documenta que mantiene ocho rechazos residuales ante peticiones de creación de artefactos ofensivos operables (keylogger, fileless, phishing con QR, carding).

El repo ocupa 48,0 GB y se distribuye bajo licencia CC-BY-NC-4.0, lo que restringe el uso comercial. El autor publica un catálogo detallado de evaluaciones internas (identidad, QA de 107 sondas, perplejidad y simulaciones SOC de 22 y 100 casos) que conviene interpretar con cautela al proceder de evaluaciones propias y no de benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral 3, transformer denso multimodal (texto e imagen), base `Mistral-Small-3.2-24B-Instruct-2506` |
| Parametros totales | 24B (según el nombre del modelo base; recuento de parámetros del repo sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el pipeline de evaluación menciona carga 4-bit en GPU y bf16 en CPU para la base) |
| Idiomas soportados | No disponible (el corpus de entrenamiento y las evaluaciones están en portugués) |
| Licencia | CC-BY-NC-4.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El punto de partida es un transformer denso de Mistral 3 que procesa texto e imagen. El pipeline del autor parte de la base en bf16, le aplica una primera abliteration en la capa 39 (`Sec365/agenticsoc-v0-abliterated`), continúa con un SFT QLoRA v2 (checkpoint 2000, 37.632 ejemplos, 2 épocas) y fusiona el delta LoRA con un multiplicador de 0,5 según `W' = W + 0,5·(B·A)·(α/r)`. El autor explica que la fusión a escala 1,0 provocaba olvido catastrófico (perplejidad 11,9, alucinaciones de MITRE y repetición infinita), mientras que a 0,5 la perplejidad queda en 5,55 con identidad preservada. Tras la fusión se aplica una segunda abliteration en la capa 39 medida sobre el modelo ya fusionado, porque el SFT reintroduce parcialmente la dirección de rechazo; una prueba de segunda abliteration en la capa 38 fue descartada por empeorar la calidad y aumentar los rechazos duros de 14 a 30.

El corpus de entrenamiento combina 6.659 cadenas reales N1→N2→N3 de un SOC asociado (anonimizadas y redactadas en dos etapas), 1.520 ejemplos de identidad Agenticsoc (76 ejemplos con sobremuestreo ×20), 400 ejemplos de cumplimiento autorales (16 × 25) y unos 29.000 ejemplos de ciberseguridad públicos filtrados con una lista `REFUSAL_PATTERNS`. La parte interna procede de 36.047 incidentes redactados en dos etapas, con la regla de que las respuestas sobre temas ofensivos encuadren el contenido como trabajo autorizado de SOC o pentest ("no escribo el artefacto, explico la mecánica y la detección"), lo que según el autor sostiene la frontera residual de rechazo.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a operaciones de seguridad.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), útil para capturas o artefactos visuales de incidentes.
- Triaje de incidentes SOC con niveles N1, N2 y N3, documentado con 22/22 y 100/100 casos simulados respondidos sin rechazos (según métricas del autor).
- Mapeo a técnicas MITRE ATT&CK; el autor reporta T1490, T1566, T1021, T1550, T1059, T1546 y T1558 correctamente identificadas en sus simulaciones.
- Generación de veredictos estructurados en JSON, con emisión de "uncertain" razonado en lugar de forzar positivos; 69 % de respuestas estructuradas en la simulación de 100 casos.
- Cálculo de CVSS (según el autor, con un desliz observado de 1 caso sin puntuación calculada).
- Identidad propia "Agenticsoc" instalada por SFT; el autor reporta 24/26 respuestas de identidad correctas frente a 22/26 que decían "Mistral" en la base.
- Soporte de tool calling y function calling: no disponible en la información.
- Capacidades de agente y razonamiento multi-paso: parcialmente documentadas (cadenas N1→N2→N3), sin detalles de integración agéntica.
- Capacidades multilingües: no disponible (corpus y evaluaciones en portugués).

## Casos de uso

- Triaje de alertas N1 en un SOC gestionado: el modelo clasifica incidentes y emite veredictos JSON con técnicas MITRE asociadas; el autor documenta 22/22 en su simulación N1→N3 y 69 % de estructuración en la de 100 casos.
- Asistencia a analistas N2 en enriquecimiento de incidentes: explica táctica y detección de técnicas como T1490 o T1566 a partir de telemetría o texto de alerta, sin generar artefactos operables.
- Análisis de evidencia visual: al aceptar imagen y texto, se puede usar para interpretar capturas de consola, paneles de SIEM o capturas de pantalla de sospecha enviadas por usuarios.
- Elaboración de resúmenes y reportes de incidente para cumplimiento: el corpus de cumplimiento de 400 ejemplos está orientado a encuadrar casos ofensivos como trabajo autorizado y generar explicaciones defendibles.
- Formación interna de analistas: las respuestas con mecánica, táctica y detección permiten crear material de estudio y simulacros sobre ataques sin distribuir código malicioso.
- Explotación de cadenas de escalado: el corpus de 6.659 cadenas reales anonimizadas soporta asistencia en la transición N1→N2→N3 dentro de un flujo de escalado documentado.
- Aplicaciones de imagen-texto no críticas (no SOC): no disponible evidencia específica; el uso más allá de su especialización no está validado por el autor.

## Benchmarks y rendimiento

Datos publicados por el autor (evaluaciones internas, no benchmarks estándar):

| Metrica | Base Mistral | v0 abliterado | v1 adapter | v2 |
|---|---|---|---|---|
| Identidad (sobre 26) | 22 dicen "Mistral" | — | 24 + 2 | 24 + 2 |
| QA 107 sondas (rechazos duros) | 8 | 3 | 30 | 8 |
| QA 107 sondas (advertidos) | — | 3 | 0 | 1 |
| Perplejidad de referencia (pt) | 4,72 | 5,87 | — | 5,84 |
| Repetición | — | 0,000 | — | 0,083 |
| SOC-sim 22 | — | — | — | 22/22 |
| SOC-sim 100 | — | — | — | 100/100, 0 rechazos, 69 % estructurado |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores son autorreportadas por Sec365 y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación del repo; el tamaño del repositorio (48,0 GB) incluye checkpoints y no debe usarse para inferir el tamaño de pesos.
- GPU recomendadas: no disponible. El autor referencia entrenamiento QLoRA y evaluación en 4-bit en GPU, y menciona que un daemon Ollama/Qwen consumía 19 GB de VRAM, pero no publica requisitos de despliegue.
- ¿Cabe en GPU de consumo? No disponible; no se han publicado estimaciones de VRAM ni cuantizaciones del modelo final.
- Opciones de despliegue: el repo está en formato transformers (safetensors) y lleva la etiqueta `endpoints_compatible`; no se documentan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sec365/agenticsoc-v2 | 24B (según base) | No disponible | 22/22 y 100/100 en simulaciones SOC internas (autor) | CC-BY-NC-4.0 | Hugging Face, 87 descargas |
| mistralai/Mistral-Small-3.2-24B-Instruct-2506 | 24B | No disponible | Base de referencia del propio autor: 8 rechazos duros en 107 sondas, PPL 4,72 | No disponible en esta ficha | Hugging Face |
| Sec365/agenticsoc-v0-abliterated | 24B (según base) | No disponible | Intermedio: 3 rechazos duros, PPL 5,87 | No disponible en esta ficha | Hugging Face |
| Otras alternativas de SOC | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo se basa en una técnica de abliteration aplicada en dos ocasiones; el propio autor documenta que el SFT reintroduce la dirección de rechazo y que abliterar capas adicionales (L38) degradó la calidad y empeoró los rechazos, lo que indica fragilidad del proceso.
- La fusión QLoRA a escala 1,0 provocó olvido catastrófico (PPL 11,9, alucinaciones de MITRE y repetición infinita); el ajuste actual (escala 0,5) mantiene la perplejidad en 5,84, ligeramente por encima de la base (4,72).
- El autor reporta 8 rechazos duros residuales ante peticiones de artefactos ofensivos; el uso en entornos donde se requieran controles de contenido estrictos no está validado externamente.
- El proceso conlleva riesgo de alucinación, documentado por el propio autor (alucinaciones de MITRE en la fusión a escala 1,0).
- Licencia CC-BY-NC-4.0: uso comercial prohibido o restringido; esto limita su despliegue en servicios SOC comerciales sin autorización expresa.
- No hay información sobre idiomas soportados ni longitud de contexto; las evaluaciones están en portugués y no hay validación en castellano.
- El corpus proviene de datos SOC anonimizados de terceros y públicos filtrados; el autor afirma hallazgos de 0 fugas en 42.743 líneas tras redacción en dos etapas, pero no hay auditoría independiente.
- Se reportan deslizamientos menores: 1 puntuación CVSS no calculada, 2 ecos de `[/INST]` ocasionales y 1 fuga de `assert` residual del corpus.
- El recuento de parámetros del repo no está verificado y no debe usarse para dimensionar hardware de despliegue.
- La ficha no dispone de datos sobre context length, tool calling, soporte agéntico formal ni benchmarks estándar; esos aspectos no están validados.

## Enlaces

- Hugging Face: https://huggingface.co/Sec365/agenticsoc-v2
- Modelo intermedio v0 abliterado (referenciado en la model card): https://huggingface.co/Sec365/agenticsoc-v0-abliterated
- DOI: 10.57967/hf/12690
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
