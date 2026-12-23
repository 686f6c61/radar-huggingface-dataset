# yogeshncoder/adaption_ai_hallucination_audit_data

## Resumen

VeriGuard AI es un adaptador LoRA de auditoría de alucinaciones entrenado sobre el modelo base Qwen/Qwen3.5-2B y publicado por el usuario yogeshncoder en Hugging Face. Su propósito no es conversar, sino verificar afirmaciones o pasajes generados por IA y detectar alucinaciones, citas fabricadas, errores temporales o matemáticos y falacias lógicas en dominios de alto riesgo como derecho, medicina, finanzas, ciencia e historia. El entrenamiento se realizó con la plataforma Adaption Labs (Adaptive Data, AutoScientist y Visualize) sobre un dataset adversarial y equilibrado denominado `ai_hallucination_audit_data`, con una puntuación de calidad declarada de 8,9/10.

El modelo produce una salida estructurada en cinco campos (`[VERDICT]`, `[CONFIDENCE]`, `[PRIMARY FLAW TYPE]`, `[EVIDENCE & SPAN]` y `[CORRECTION & REASONING]`), lo que lo convierte en una pieza potencialmente útil como filtro previo al despliegue de sistemas basados en LLM. Su relevancia actual radica en que la verificación automática de salidas es una de las líneas de trabajo más activas para reducir el riesgo de alucinación en producción, y este adaptador ofrece un formato de auditoría explícito y reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-2B) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (el adaptador LoRA se publica sobre un base de 2B; el repo pesa 0,2 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se declaran versiones GGUF ni cuantizadas) |
| Idiomas soportados | Ingles (etiqueta `en` en el repo) |
| Licencia | Other (licencia personalizada; consultar el repositorio) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen3.5-2B, un transformer decoder-only de 2 mil millones de parámetros, y se distribuye como adaptador LoRA gestionado con la librería PEFT. El entrenamiento se llevó a cabo con la suite de Adaption Labs (Adaptive Data para la generación del dataset, AutoScientist para el ajuste y Visualize para la evaluación), sobre un dataset adversarial y equilibrado llamado `ai_hallucination_audit_data`. La model card declara que el entrenamiento se ejecutó en GPU NVIDIA H100 de 80 GB.

La innovación principal no está en la arquitectura, sino en el formato de salida: el modelo se instruye para emitir un veredicto estructurado con tipo de fallo primario, evidencia textual exacta y razonamiento correctivo. El autor reporta una tasa de victoria del 58 % frente al 42 % del modelo base sin adaptar en tareas de evaluación adversarial ciega, lo que se presenta como una mejora relativa del 576 % en precisión de auditoría estructurada. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Auditoría de afirmaciones generadas por IA con salida estructurada en cinco campos.
- Detección de citas fabricadas o inverosímiles.
- Detección de errores factuales y temporales.
- Detección de falacias lógicas y trampas de razonamiento.
- Detección de inconsistencias matemáticas.
- Asignación de nivel de confianza (High o Medium) y veredicto binario.
- Extracción de la cita literal defectuosa o verificada como evidencia.
- Generación de una corrección razonada en lenguaje natural.
- Uso previsto en dominios de alto riesgo: derecho, medicina, finanzas, ciencia e historia.
- No se declara soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Verificación previa al despliegue de respuestas de un chatbot: el adaptador se ejecuta como etapa de filtrado sobre la salida de otro LLM y emite un veredicto `VERIFIED` o `HALLUCINATION DETECTED` antes de mostrar la respuesta al usuario, reduciendo el riesgo en dominios regulados.
- Auditoría de informes jurídicos generados automáticamente: el modelo revisa citas de jurisprudencia y referencias normativas para detectar referencias inventadas o fechas incoherentes, un fallo habitual en asistentes legales.
- Control de calidad en contenido médico: se auditan resúmenes clínicos o respuestas sobre fármacos para identificar afirmaciones sin respaldo o contradicciones temporales antes de su publicación.
- Revisión de informes financieros sintéticos: el adaptador detecta inconsistencias numéricas y afirmaciones fuera de periodo en resúmenes de resultados generados por IA.
- Evaluación de datasets de entrenamiento: se emplea para marcar ejemplos sospechosos dentro de un corpus generado, usando la evidencia textual extraída como criterio de descarte.
- Investigación académica y fact-checking educativo: el modelo sirve como primer filtro en flujos de verificación de afirmaciones científicas o históricas, aportando una cita de evidencia y un razonamiento correctivo revisables por un humano.
- Generación de conjuntos de datos de auditoría: las salidas estructuradas permiten construir automáticamente pares de afirmación defectuosa y corrección razonada para entrenar otros modelos.

## Benchmarks y rendimiento

| Evaluacion | VeriGuard AI (adaptado) | Baseline (Qwen3.5-2B sin adaptar) |
|---|---|---|
| Tasa de victoria en evaluacion adversarial ciega | 58 % | 42 % |
| Mejora relativa en precision de auditoria estructurada | 576 % | — |
| Puntuacion de calidad del dataset | 8,9/10 | — |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los datos anteriores proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- Inferencia en precisión completa (fp16/bf16) del base de 2B: aproximadamente 4-5 GB de VRAM, más el adaptador LoRA (repo de 0,2 GB).
- En cuantización de 4 bits: cabe en GPUs de consumo con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 2070 o superiores).
- GPU recomendadas para entrenamiento o evaluación a escala: NVIDIA H100 80 GB, según declara el autor; para inferencia basta una RTX 4090, A10G o L4.
- Cabe en GPU de consumo: sí, en modelos con 6 GB o más de VRAM usando cuantización.
- Opciones de despliegue: transformers con PEFT (carga del adaptador sobre el base), vLLM y TGI (fusionando el adaptador con el base), llama.cpp u Ollama si se convierte a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VeriGuard AI (este adaptador) | Base 2B + LoRA | No disponible | Auditoria de alucinaciones con salida estructurada | Other | Hugging Face (33 descargas, 1 like) |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | Modelo generalista | Segun el base | Hugging Face |
| Modelos de fact-checking genericos (p. ej. variantes instruidas de 2-8B) | 2-8B | Variable | Verificacion factual general | Variable | Hugging Face |

No se dispone de datos comparativos verificados con modelos de auditoría equivalentes; la única comparación publicada es frente al propio modelo base, con un 58 % frente a un 42 % de tasa de victoria.

## Limitaciones y advertencias

- El modelo evalúa consistencia lógica interna, verosimilitud de citas y hechos aprendidos durante el entrenamiento; no realiza búsqueda web en vivo, por lo que no sirve para noticias de última hora.
- Solo declara soporte de inglés, lo que limita su uso en castellano u otros idiomas.
- El dataset de entrenamiento es adversarial y sintético, generado por la plataforma Adaption Labs; el rendimiento fuera de esa distribución no está documentado.
- La licencia es "other" y no se detallan los términos de uso comercial; es imprescindible revisar el repositorio antes de integrarlo en producción.
- Riesgo de alucinación del propio auditor: al ser un modelo de 2B, puede emitir veredictos erróneos o citas de evidencia imprecisas, especialmente en dominios muy especializados.
- Los benchmarks publicados (58 % vs 42 % de tasa de victoria) proceden del autor y no han sido replicados de forma independiente.
- El repositorio tiene muy poca tracción (33 descargas, 1 like) y fue creado en diciembre de 2026, por lo que su mantenimiento futuro no está garantizado.
- No se documentan sesgos conocidos ni evaluación de robustez frente a entradas adversariales dirigidas al propio auditor.

## Enlaces

- Hugging Face: https://huggingface.co/yogeshncoder/adaption_ai_hallucination_audit_data
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Panel de evaluación del autor: https://adaptionlabs.app
