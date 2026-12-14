# theskrtnerd/skillgym-gpt-oss-20b

## Resumen

SkillGym GPT-OSS-20B es un ajuste fino (fine-tune) del modelo abierto `openai/gpt-oss-20b` publicado por el usuario theskrtnerd en Hugging Face. Se trata de un merge de pesos en BF16 procedente de una ejecución de SFT (supervised fine-tuning) sobre LoRA de rango 32 y alpha 64 aplicada a las proyecciones de atención y de expertos del modelo base. El objetivo declarado es el entrenamiento en tareas de "oficina" con herramientas y políticas documentales ficticias: triaje de incidencias, reparto de leads, revisión de saldos, escalado de soporte, gestión de accesos, revisión de contratos y análisis de variaciones, entre otras.

El modelo no es una arquitectura nueva: hereda íntegramente la del gpt-oss-20b de OpenAI (transformer con mezcla de expertos, licencia Apache 2.0). Su interés radica en que demuestra un flujo de trabajo reproducible de ajuste fino con datos sintéticos generados por profesores (GLM-5.4, gpt-oss-120b, glm-5.3, deepseek-v4-pro) y evaluación con un banco propio de 264 episodios ("shelf"), donde el checkpoint seleccionado mejora al base en +27,15 puntos porcentuales de precisión estricta.

La relevancia actual es doble: por un lado, es un ejemplo práctico de destilación de decisiones de profesor sobre un modelo abierto pequeño; por otro, su model card documenta con inusual detalle las fuentes de procedimiento (guías de Python devguide, GDS Way, PagerDuty, plugins de Anthropic) y las condiciones de evaluación, lo que facilita reproducir o auditar el experimento. El repo pesa 41,9 GB, coherente con pesos BF16 de un modelo de ~20B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (heredada de openai/gpt-oss-20b) |
| Parametros totales | ~20B (según el nombre del modelo base; no verificado en la información) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene pesos BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de `openai/gpt-oss-20b` y aplica un ajuste fino supervisado mediante LoRA de rango 32 con alpha 64 sobre las proyecciones de atención y de expertos, durante dos épocas con tasa de aprendizaje 0,0001. Los "sinks" preentrenados permanecieron congelados y activos. El entrenamiento se realizó sobre el checkpoint `unsloth/gpt-oss-20b-BF16` en la revisión `5a6fe4c0c1a86147cb9dc1bb99486e61d12a3c9e`. La semilla de entrenamiento 7300 se fijó antes de calcular las puntuaciones finales, y cada conversación del optimizador aportó una decisión de profesor seleccionada por hash.

El conjunto de exportación contiene 5.551 conversaciones (incluida validación), con etiquetas de origen, profesor, split de generador y split de optimizador por fila. Los cuatro grupos de origen aportan 1.692 conversaciones de "toolbox" antiguas, 2.210 de "desk" originales, 538 de abstención y 1.111 adicionales de familia; el optimizador usó 5.274 filas. Los profesores fueron `zai-org/GLM-5.4` y `openai/gpt-oss-120b` servidos por Nebius, y `z-ai/glm-5.3` y `deepseek/deepseek-v4-pro-0813` servidos por OpenRouter. No se dispone de las revisiones de pesos de los proveedores. El procedimiento se inspira en guías de triaje de incidencias, gestión de incidentes, reconciliación financiera, enrutado de leads, escalado de soporte, onboarding, revisión de NDA y análisis de variaciones, con datos ficticios generados.

## Capacidades

- Generación de texto y razonamiento en tareas de oficina con políticas documentales y umbrales definidos.
- Ejecución de procedimientos multi-paso con herramientas fijas (el conjunto de evaluación final usa nueve herramientas).
- Toma de decisiones de triaje, enrutado y escalado según reglas y tablas de enrutado.
- Abstención controlada: el modelo fue entrenado y evaluado específicamente en peticiones de abstención (24 en el banco de pruebas).
- Manejo de registros empresariales ficticios: IDs, cuentas, contratos, inventario y hojas de trabajo.
- Razonamiento con esfuerzo medio ("medium reasoning effort") según la configuración de evaluación.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Tool calling / function calling: no se documenta explícitamente, aunque el entrenamiento usa respuestas de herramientas.
- Modo "thinking": la model card menciona una plantilla Harmony fijada por fecha; no se detalla el uso de etiquetas think.

## Casos de uso

- Triaje de incidencias y repetición de informes: el modelo aplica coincidencia de firmas locales, selecciona la incidencia abierta más antigua y propone una disposición alternativa, adecuado porque fue entrenado con la guía de triaje de Python devguide y datos ficticios de tracker.
- Traspaso de turnos en operaciones: gestiona umbrales de sitio, plazos en UTC y acuse de adjuntos, útil para equipos de guardia que necesitan resúmenes de turno y escalado al responsable de guardia.
- Revisión de saldos y reconciliación: aplica umbrales y rotaciones de mesa receptora sobre registros ficticios, adecuado para prototipos de automatización contable.
- Enrutado de leads comerciales: clasifica y asigna leads según una guía de enrutado con umbrales, útil en CRM y equipos de ventas.
- Escalado de soporte al cliente: decide cuándo escalar una conversación según la guía de escalado, con capacidad de abstenerse cuando falta información.
- Gestión de accesos y onboarding: valida solicitudes de acceso de nuevos empleados contra una guía de incorporación y registros ficticios.
- Revisión de contratos y NDA: triaje inicial de acuerdos y contratos de proveedor con umbrales de plazo restante y registro de acuerdos ejecutados.
- Análisis de variaciones financieras y reposición de stock: genera informes breves de variación y calcula faltantes con umbrales de reposición.

## Benchmarks y rendimiento

Resultados sobre 264 episodios "shelf" (tres ejecuciones del base y ejecución del checkpoint enviado), con un solo H100, esfuerzo de razonamiento medio, temperatura cero y plantilla Harmony fijada por fecha:

| Modelo | Ejecución | Minutos | Estricto /264 | Ambos gemelos /110 | Resultado /264 | Blanked /220 | Abstención /24 |
|---|---|---:|---:|---:|---:|---:|---:|
| base | 1 | 10,18 | 154 | 51 | 198 | 0 | 22 |
| base | 2 | 8,90 | 150 | 44 | 195 | 0 | 22 |
| base | 3 | 10,02 | 143 | 42 | 188 | 0 | 22 |
| base | fresh | 10,38 | 127 | 34 | 160 | 0 | 20 |
| base | media por defecto | 9,7 (8,9–10,18) | 149 (143–154) | 45,67 (42–51) | 193,67 (188–198) | 0 | 22 |
| submission | 1 | 2,32 | 221 | 89 | 222 | 0 | 23 |
| submission | (resto) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La ganancia pareada declarada es de +27,15 puntos porcentuales (intervalo del 95 %: +15,03 a +42,05). El banco "desk 5.3.0" usa 12 semillas de desarrollo consecutivas desde 2177400, dos gemelos de política por familia, 11 familias, condiciones shelf y blanked, y 24 peticiones de abstención. La ejecución fresca comienza en 48397212.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información. El repo contiene pesos BF16 de 41,9 GB, por lo que la inferencia en BF16 requiere al menos ~42 GB de VRAM más overhead; en cuantizaciones de 8 bits o 4 bits el requisito sería sustancialmente menor, pero no se documentan.
- GPU recomendadas: la evaluación se realizó en una sola H100. Para BF16 se necesita una GPU con 80 GB (H100, A100 80GB) o varias GPU con suficiente memoria agregada.
- ¿Cabe en GPU de consumo? No en BF16. En cuantizaciones agresivas podría caber en GPUs de 24 GB (RTX 4090, RTX 3090) o 16 GB, pero no se proporcionan pesos cuantizados ni confirmación.
- Opciones de despliegue: no se especifican. Al ser un modelo gpt-oss, es compatible en principio con vLLM, llama.cpp, Ollama y TGI, pero no hay confirmación en la información disponible.
- Latencia y throughput: la evaluación reporta ~10 minutos para 264 episodios con el base y ~2,32 minutos para el checkpoint enviado en una H100, lo que sugiere una mejora sustancial de eficiencia, aunque no se detalla el número de tokens por episodio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SkillGym GPT-OSS-20B | ~20B | no disponible | Apache 2.0 | Hugging Face | Fine-tune de gpt-oss-20b para tareas de oficina |
| openai/gpt-oss-20b | ~20B | no disponible | Apache 2.0 | Hugging Face | Modelo base; puntuación media de 149/264 en el banco shelf |
| openai/gpt-oss-120b | ~120B | no disponible | Apache 2.0 | Hugging Face | Usado como profesor en el entrenamiento; no evaluado en el banco en la información disponible |
| zai-org/GLM-5.4 | no disponible | no disponible | no disponible | Nebius (servicio) | Usado como profesor; no es un modelo abierto comparable directamente |

No se dispone de datos de benchmarks estándar (MMLU, HumanEval, GSM8K) para este modelo ni para los comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al entrenarse con datos sintéticos generados por profesores, puede heredar sesgos de esos profesores y de las guías de procedimiento originales.
- Riesgo de alucinación: no evaluado de forma específica; el banco incluye peticiones de abstención, pero no se reportan tasas de alucinación fuera de ese conjunto.
- Limitaciones de contexto e idioma: no se especifican la longitud de contexto ni los idiomas soportados; la evaluación se realizó con una plantilla Harmony fijada por fecha, lo que puede afectar a la reproducibilidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se aplica la licencia del modelo base; conviene revisar los términos de `openai/gpt-oss-20b`.
- Caveats para producción: el modelo está entrenado sobre datos ficticios y guías de procedimiento específicas; su generalización a dominios reales no está demostrada. El banco de evaluación es propio (264 episodios) y no equivale a benchmarks estándar. La información sobre cuantizaciones, contexto e idiomas es insuficiente para planificar un despliegue en producción.
- El número de descargas y likes es 0 en el momento de la consulta, lo que indica que es un artefacto de competición ("White Circle Halo Competition") sin adopción comunitaria verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/theskrtnerd/skillgym-gpt-oss-20b
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Checkpoint de entrenamiento: https://huggingface.co/unsloth/gpt-oss-20b-BF16 (revisión 5a6fe4c0c1a86147cb9dc1bb99486e61d12a3c9e)
- Guía de triaje (Python devguide): https://github.com/python/devguide/blob/989a3eaf7453607f22362291dcae4695632c4727/triage/triaging.rst
- Guía de gestión de incidentes (GDS Way): https://github.com/alphagov/gds-way/blob/7bc40fbfc06a8b07a6fccc2d83a4dc29885b9ac2/source/standards/incident-management.html.md.erb
- Guía de respuesta a incidentes (PagerDuty): https://github.com/PagerDuty/incident-response-docs/blob/464fc9d3e47e19e9d8da17cec1a41dc09624e95a/docs/training/scribe.md
- Plugins de trabajo de conocimiento (Anthropic): https://github.com/anthropics/knowledge-work-plugins/blob/93a4bd1e3f/finance/skills/reconciliation/SKILL.md
- Guía de enrutado de leads: https://github.com/anthropics/knowledge-work-plugins/blob/93a4bd1e3f/sales/skills/route-lead/SKILL.md
- Guía de escalado de soporte: https://github.com/anthropics/knowledge-work-plugins/blob/93a4bd1e3f/customer-support/skills/customer-escalation/SKILL.md
- Guía de incorporación (RR. HH.): https://github.com/anthropics/knowledge-work-plugins/blob/93a4bd1e3f/human-resources/skills/onboarding/SKILL.md
- Guía de revisión de NDA: https://github.com/anthropics/knowledge-work-plugins/blob/93a4bd1e3f/legal/skills/triage-nda/SKILL.md
- Guía de análisis de variaciones: https://github.com/anthropics/knowledge-work-plugins/blob/93a4bd1e3f/finance/skills/variance-analysis/SKILL.md
- Guía de reposición de stock: https://github.com/anthropics/knowledge-work-plugins/blob/93a4bd1e3f6d2fcdb8a826e036fe4a2c2fa006c6/small-business/skills/restock/SKILL.md
- Guía de renovación de proveedores: https://github.com/anthropics/knowledge-work-plugins/blob/93a4bd1e3f6d2fcdb8a826e036fe4a2c2fa006c6/legal/skills/vendor-check/SKILL.md
- Guía de validación de datos: https://github.com/anthropics/knowledge-work-plugins/blob/93a4bd1e3f6d2fcdb8a826e036fe4a2c2fa006c6/data/skills/validate-data/SKILL.md
