# tunedtensor/laya-email-triage-v1

## Resumen

Laya email triage v1 es un clasificador de texto en inglés de 421 millones de parámetros, desarrollado por tunedtensor como ajuste fino del modelo base convaiinnovations/laya (etiquetado como ModernBERT en los tags del repositorio). Su tarea es asignar una de cinco acciones recomendadas a un correo electrónico: `reply`, `archive`, `escalate`, `ignore` o `review`. El modelo se ejecuta localmente y no tiene acceso al buzón del usuario.

El modelo se publica como research preview y se entrenó sobre 1.427 mensajes con 313 mensajes de validación agrupados en 293 grupos separados. La relevancia actual reside en que demuestra una mejora medible frente al modelo base sin ajustar (77,0 % de coincidencia frente a 49,8 % con el mismo prompt revisado) y frente a un modelo generalista grande como Qwen4 35B (76,7 %), con un coste de inferencia mucho menor al tratarse de un clasificador de 421M de parámetros.

La entrada combina asunto y cuerpo del correo junto con una pregunta y cinco criterios que comparten un límite de 512 tokens, por lo que los mensajes largos pueden perder su final. La licencia es Apache 2.0 y el repositorio ocupa 1,7 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (según tags del repositorio) |
| Parámetros totales | 421.293.830 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (compartidos entre correo, pregunta y criterios) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint convaiinnovations/laya, que los tags del repositorio identifican como ModernBERT. Se trata de un encoder de clasificación de texto con 421 millones de parámetros, no de un modelo generativo. La tarea se formula como clasificación de texto con cinco etiquetas de acción predefinidas.

El entrenamiento se realizó con la herramienta TT 0.31.0 de tunedtensor sobre el dataset tunedtensor/email-triage-v1, que mezcla material sintético y datos derivados de Enron. Se usaron 1.427 mensajes de entrenamiento y 313 de validación en 293 grupos separados. El prompt revisado se seleccionó sobre los grupos de entrenamiento y se aplicó con la misma redacción a ambos checkpoints para comparar de forma justa. El prompt original es el que se distribuye por defecto. No se especifica en la información disponible si hubo RLHF, DPO u otras técnicas de alineamiento, ni el número total de tokens de entrenamiento.

## Capacidades

- Clasificación de correos electrónicos en inglés en cinco acciones: `reply`, `archive`, `escalate`, `ignore` y `review`.
- Entrada de texto plano con asunto y cuerpo, junto con una pregunta y cinco criterios incluidos en el propio input.
- Ejecución local sin acceso al buzón ni a servicios externos.
- Inferencia con la librería `laya` de Python.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto libre.
- No tiene capacidades de visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al inglés según los metadatos del modelo.

## Casos de uso

- Clasificación previa de bandeja de entrada: el modelo asigna una acción a cada correo entrante para priorizar qué mensajes requieren respuesta, archivo, escalado, descarte o revisión humana, gracias a su ventana de 512 tokens que cubre la mayoría de correos habituales.
- Enrutado de incidencias a equipos: los correos etiquetados como `escalate` pueden enviarse automáticamente a colas de soporte o responsables de guardia, reduciendo el tiempo de primera respuesta.
- Filtrado de correo no deseado y propuestas comerciales: la etiqueta `ignore` permite separar mensajes que parecen spam, estafas o pitches no solicitados antes de que lleguen a un humano.
- Asistente de triaje en clientes de correo: integrado como paso previo a la vista del usuario, puede sugerir acciones y dejar las decisiones de archivar o ignorar bajo control humano.
- Automatización de bandejas compartidas: en buzones de equipo, el modelo ayuda a distribuir correos entre `reply`, `review` y `escalate` para reducir la carga de clasificación manual.
- Evaluación de pipelines de clasificación: al ser un research preview con código y prompts reproducibles, sirve como referencia para comparar enfoques de triaje con modelos más grandes en tareas de clasificación de correo.

## Benchmarks y rendimiento

| Modelo | Prompt | Coincidencias | Concordancia | Macro F1 |
|---|---|---:|---:|---:|
| Base Laya | Original | 113/313 | 36,1 % | 0,318 |
| Base Laya | Revisado | 156/313 | 49,8 % | 0,456 |
| Fine-tuned Laya | Revisado | 241/313 | 77,0 % | 0,718 |
| Fine-tuned Laya | Original (por defecto) | 247/313 | 78,9 % | 0,754 |
| Qwen4 35B | Reglas detalladas | 240/313 | 76,7 % | 0,739 |

Con el prompt revisado, el ajuste fino mejoró la concordancia en 27,2 puntos porcentuales (intervalo de confianza pareado del 95 %: +21,3 a +33,1). La ventaja de siete coincidencias del modelo por defecto frente a Qwen4 35B se declara no concluyente. Qwen4 omitió menos mensajes accionables con el mismo volumen de revisión. Las etiquetas son generadas por máquina sobre un conjunto de test examinado previamente y no se ha medido la concordancia con revisores humanos independientes en una bandeja nueva.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): alrededor de 1,7 GB para los pesos de 421M de parámetros; en fp16/bf16 aproximadamente 0,85 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; no se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, en tarjetas con 2 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050 o superiores); también puede ejecutarse en CPU.
- Opciones de despliegue: la librería `laya` de Python es la vía documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada (el repositorio enlaza a RESULTS.md con tiempos, pero no se incluyen los valores).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Concordancia en triaje | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Laya email triage v1 | 421M | 512 tokens | 78,9 % (prompt por defecto) | Apache 2.0 | Hugging Face |
| Base Laya (sin ajuste) | 421M | 512 tokens | 49,8 % (prompt revisado) | no disponible | Hugging Face |
| Qwen4 35B | 35B | no disponible | 76,7 % (reglas detalladas) | no disponible | no disponible |

El modelo ajustado iguala o supera a Qwen4 35B en concordancia con un coste de parámetros dos órdenes de magnitud menor, aunque Qwen4 omitió menos mensajes accionables con el mismo volumen de revisión. No se dispone de datos de otros clasificadores de triaje de correo en la información proporcionada.

## Limitaciones y advertencias

- Es un research preview: se recomienda mantener a una persona en control de las acciones de archivar e ignorar. En las pruebas del autor, el modelo habría ocultado 27 de los 204 mensajes etiquetados como `reply`, `escalate` o `review`, incluidos 10 solicitudes de respuesta y 3 escalados.
- Las etiquetas de evaluación son generadas por máquina y el conjunto de test ya había sido examinado; no hay medición con revisores humanos independientes en una bandeja nueva.
- El modelo no está validado para detección de phishing.
- El límite de 512 tokens se comparte entre correo, pregunta y criterios, por lo que los mensajes largos pueden perder su final y clasificarse con información incompleta.
- Solo soporta inglés.
- El dataset de entrenamiento mezcla material sintético y datos derivados de Enron; su licencia está marcada como `other` y la fuente Enron no tenía licencia declarada, por lo que hay que revisar los términos antes de reutilizar los datos.
- No se debe introducir texto con detalles sensibles: el ejemplo pasa el texto directamente al modelo y no hay garantías de anonimización.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de clasificaciones erróneas en casos límite; no se documentan sesgos conocidos.

## Enlaces

- Hugging Face: https://huggingface.co/tunedtensor/laya-email-triage-v1
- Modelo base: https://huggingface.co/convaiinnovations/laya/tree/55cf4c4ebb4ebe31b2550e8bdf3bd21b99753851
- Dataset: https://huggingface.co/datasets/tunedtensor/email-triage-v1
- Herramienta de ajuste: https://github.com/tunedtensor/tuned-tensor-cli/releases/tag/v0.31.0
- Comparaciones y tiempos: RESULTS.md (en el repositorio del modelo)
- Reproducción del experimento: REPRODUCE.md (en el repositorio del modelo)
- Prompts exactos: reproduce/prompts.json (en el repositorio del modelo)
- Licencia: LICENSE (en el repositorio del modelo)
- Atribución: NOTICE (en el repositorio del modelo)
