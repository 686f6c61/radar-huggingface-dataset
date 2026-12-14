# Rigos/nemotron-3.5-lightning-cyberdef

## Resumen

Nemotron-3.5-Lightning-CyberDef es un ajuste fino del modelo base NVIDIA Nemotron-3.5-Lightning-30B-A3B-BF16, desarrollado por el usuario Rigos para la competición White Circle Halo (pista `ft-nemotron`) utilizando el framework Halo 1.3.0. El modelo está especializado en ciberseguridad defensiva: investigaciones en Windows, consultas de detección en Splunk, análisis de amenazas sobre telemetría OTRF y resolución de casos de phishing y de red. El objetivo es mejorar la capacidad del modelo base para producir consultas SQL ejecutables (DuckDB) y razonamientos de investigación verificables en entornos de defensa.

El entrenamiento se realizó en dos etapas: un SFT con LoRA de experto sobre 137 turnos sintéticos de investigación de Windows y Splunk verificados por ejecución, todos con trazas de razonamiento nativas (etiquetas think), seguido de un GRPO offline con LoRA de experto sobre 39 grupos de preferencias también verificados por ejecución. El autor declara ausencia de fuga de datos: no se usaron registros, preguntas ni casos de holdout del benchmark Sec-ACE durante el entrenamiento.

Arquitectura y tamaño: el modelo base es un híbrido Nemotron-H de 30B parámetros totales con 3B activos (MoE), en BF16. El checkpoint publicado ocupa 63,2 GB en el repositorio y los metadatos del Hub reportan 31.577.940.288 parámetros. La relevancia actual radica en que demuestra una mejora medible (+7 puntos sobre 325 preguntas) en un benchmark de defensa cibernética mediante ajuste fino ligero con datos sintéticos verificados, sin reentrenamiento completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (híbrida, tag `nemotron_h`); detalles internos no disponibles en la información proporcionada |
| Parametros totales | 31.577.940.288 (≈31,6B) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base NVIDIA; condiciones concretas no disponibles) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (revisión `a9904d24bcc1d289a1950fa9d2b978c47cf903b9`), un transformer híbrido con mezcla de expertos de 30B parámetros totales y 3B activos. El ajuste se aplica mediante LoRA de experto, sin modificar la arquitectura subyacente. La etapa 1 (SFT) usó 137 turnos completos de investigación sintética sobre Windows y Splunk, verificados por ejecución y generados en el pipeline `rm-rft-complete-01`, todos con trazas de razonamiento nativas (etiquetas think). La etapa 2 aplicó GRPO offline (`rg-grpo-mix-lr3e5-02`) sobre 39 grupos de preferencias verificados por ejecución: 18 consultas de detección SQL sobre DuckDB en Windows, 2 pares de formato de tácticas ATT&CK y 19 pares de apertura de Splunk. Hiperparámetros: `learning_rate=3e-5`, 2 épocas, `loss_type=grpo`, `advantage_method=minmax`, `min_log_prob=-3.0`, `kl_beta=0.0`.

La innovación principal es el uso de datos sintéticos verificados por ejecución (las consultas SQL se validan ejecutándolas contra DuckDB) combinados con GRPO offline, lo que permite optimizar la corrección funcional de las consultas de detección en lugar de solo la plausibilidad textual. El autor declara explícitamente cero fuga de datos del benchmark Sec-ACE (sin registros, preguntas ni casos de holdout de desarrollo en el entrenamiento).

## Capacidades

- Generación de consultas de detección SQL para DuckDB sobre telemetría de Windows, con verificación de ejecución en el pipeline de entrenamiento.
- Investigación de seguridad en Windows: análisis de eventos, tácticas ATT&CK y cadenas de ataque compuestas.
- Consultas y análisis en Splunk (incluye formato de apertura de búsquedas y casos del dataset BOTS).
- Razonamiento multi-paso con trazas de razonamiento nativas (etiquetas think) para investigaciones de defensa.
- Análisis de phishing y de alertas de IDS de red.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Detección de amenazas en Windows con SQL: el modelo genera consultas DuckDB ejecutables sobre telemetría de eventos; en el benchmark duplicó el número de consultas SQL ejecutables correctas (de 5 a 10 sobre 25 preguntas), lo que lo hace adecuado para pipelines de detección que validan la consulta ejecutándola antes de desplegarla.
- Investigación de alertas en Splunk: dado un caso de investigación, el modelo produce búsquedas de apertura y razonamiento asociado; encaja en flujos SOC donde el analista necesita un punto de partida verificable en lugar de una consulta genérica.
- Cacería de amenazas sobre datos OTRF: con 98 preguntas de Threat Hunter y 31 de cadenas compuestas en la evaluación, el modelo mejora el rendimiento base en ambos conjuntos (+5 y +2), por lo que sirve para triaje asistido de hipótesis de cacería sobre telemetría abierta.
- Análisis de campañas de phishing: con mejora de +2 sobre 30 preguntas de investigación de phishing, puede asistir en la clasificación y el desglose de indicadores en correos y cabeceras.
- Formateo y priorización de tácticas ATT&CK: los pares de formato ATT&CK usados en GRPO permiten generar salidas alineadas con el marco MITRE para informes y playbooks.
- Asistente de analista en entornos aislados: al ser un modelo de 30B con 3B activos y pesos BF16 de 63,2 GB, puede desplegarse en infraestructura propia (por ejemplo, una H100) para mantener los datos de telemetría dentro del perímetro, como en la evaluación del autor con vLLM.
- Generación de reglas de detección para revisión humana: las consultas SQL verificadas por ejecución reducen el coste de validación manual en equipos de detección engineering.

## Benchmarks y rendimiento

Evaluación preliminar del autor sobre Cisco Sec-ACE Defense (37 entornos, 325 preguntas), semilla única (`seed=42`), H100 BF16 con vLLM y re-puntuación de consultas DuckDB. La verificación con 3 semillas (42, 43, 44) está en curso según la model card.

| Split | Base Lightning (BF16 local) | CyberDef | Delta |
|---|---:|---:|---:|
| Sec-ACE Defense completo (325 preguntas) | 120 | 127 | +7 |
| Offline Defense (34 entornos, 189 preguntas) | 104 | 112 | +8 |
| Consultas SQL ejecutables (25 preguntas) | 5 | 10 | +5 (2x) |
| OTRF Threat Hunter (98 preguntas) | 35 | 40 | +5 |
| OTRF cadenas compuestas (31 preguntas) | 19 | 21 | +2 |
| Investigación de phishing (30 preguntas) | 20 | 22 | +2 |
| Network IDS (30 preguntas) | 30 | 29 | -1 |
| Splunk BOTS (3 entornos, 136 preguntas) | 16 | 15 | -1 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 63 GB solo para pesos, más overhead de KV cache y activaciones; requiere al menos una GPU de 80 GB (A100 80GB, H100 80GB) o varias GPUs.
- GPU recomendadas: H100 80GB (configuración usada por el autor con vLLM BF16); A100 80GB como alternativa. No cabe en GPUs de consumo (RTX 4090 de 24 GB) en BF16.
- Cuantización: no se han publicado tipos de cuantización soportados ni pesos GGUF en la información disponible; no se puede confirmar que quepa en GPU de consumo tras cuantizar.
- Opciones de despliegue: vLLM (verificado por el autor en la evaluación); otras opciones (llama.cpp, Ollama, TGI) no están confirmadas para esta arquitectura híbrida en la información disponible.
- Latencia y throughput: no disponibles. El modelo base es MoE con 3B activos, lo que en teoría reduce el coste de cómputo por token frente a un denso de 30B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Sec-ACE Defense (325 preguntas) | Licencia |
|---|---|---:|---|---:|---|
| Nemotron-3.5-Lightning-CyberDef | 31,6B | 3B | no disponible | 127 | other |
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (base) | 31,6B | 3B | no disponible | 120 | other |

No se dispone de información sobre otros modelos de ciberseguridad comparables (por ejemplo, ajustes específicos de defensa sobre otros modelos base) en la información proporcionada.

## Limitaciones y advertencias

- Resultados preliminares con una sola semilla (`seed=42`); la verificación con 3 semillas está en curso, por lo que las diferencias de +1 o +2 puntos pueden no ser estadísticamente significativas.
- Regresión en dos splits: Network IDS (-1) y Splunk BOTS (-1) respecto al modelo base; el ajuste no mejora todas las tareas de defensa.
- El entrenamiento se basa en datos sintéticos (137 turnos SFT y 39 grupos GRPO); el comportamiento en telemetría real y ruidosa puede diferir del benchmark.
- Riesgo de alucinación en consultas de detección: aunque se verifica la ejecución SQL, una consulta ejecutable puede ser semánticamente incorrecta para la amenaza investigada; se requiere revisión humana.
- Idiomas soportados no declarados; no hay garantía de rendimiento fuera del inglés técnico de seguridad.
- Licencia `other` heredada del modelo base NVIDIA: es imprescindible revisar los términos de NVIDIA Nemotron antes de uso comercial; la model card no detalla restricciones.
- Contexto máximo no documentado: no se puede planificar el tamaño de las investigaciones multi-turno sin ese dato.
- Modelo con 0 descargas y 0 likes en el Hub en el momento de la consulta; no hay validación independiente de los resultados del autor.
- El checkpoint se distribuye en BF16 (63,2 GB); no hay pesos cuantizados publicados, lo que limita el despliegue en hardware modesto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rigos/nemotron-3.5-lightning-cyberdef
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Framework Halo 1.3.0: no disponible
- Competición White Circle Halo: no disponible
- Benchmark Cisco Sec-ACE Defense: no disponible
- Dataset OTRF: no disponible
- Splunk BOTS: no disponible
