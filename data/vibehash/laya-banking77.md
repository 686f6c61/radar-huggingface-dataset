# VibeHash/laya-banking77

## Resumen

laya-banking77 es un modelo de clasificación de intenciones (intent classification) obtenido mediante fine-tuning de Laya, el modelo base de ConvAI Innovations, sobre el conjunto de datos Banking77 de PolyAI. Lo desarrolla VibeHash y su propósito es asignar mensajes de clientes bancarios en inglés a una de las 77 intenciones definidas en Banking77, devolviendo una probabilidad calibrada para cada intento en un único forward pass.

Su relevancia radica en que combina una precisión competitiva (91,46% en el conjunto de test de Banking77) con una calibración explícita (ECE de 0,0355 en 15 bins), lo que permite implementar selective prediction: el modelo responde automáticamente los mensajes en los que tiene alta confianza y deriva a un humano el resto. Con un umbral de 0,979 ajustado durante el entrenamiento, el modelo responde por sí solo el 49,4% de los mensajes con un 98,8% de acierto, lo que lo hace directamente desplegable en flujos de atención al cliente.

El modelo tiene 421.293.830 parámetros en pesos completos, un tamaño de repositorio de 0,8 GB, se distribuye en formato safetensors (y también en GGUF a través de un repositorio derivado), está bajo licencia Apache 2.0 y solo soporta inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tune de convaiinnovations/laya) |
| Parametros totales | 421.293.830 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y Q8_0 (en el repositorio GGUF derivado) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (principal); GGUF en VibeHash/laya-banking77-GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Laya (no se especifica si es un transformer estándar, MoE o híbrido). Sí se indica que laya-banking77 es un fine-tune de convaiinnovations/laya, entrenado sobre el conjunto de datos Banking77 de PolyAI, que contiene 77 intenciones bancarias y 3.080 mensajes en su conjunto de test (40 por intención). El fine-tune se realizó con una sola semilla (seed 0) en una RTX 4070 SUPER el 13 de noviembre de 2026, usando los ajustes por defecto de Laya y sin optimización específica para precisión.

El aspecto técnico más destacable es la calibración de confianza y la selective prediction. Durante el fine-tune, Laya reservó 400 mensajes de entrenamiento y ajustó un umbral de confianza de 0,979 orientado a obtener un 99% de acierto entre las respuestas por encima de ese umbral. El modelo devuelve una probabilidad para cada una de las 77 intenciones en un único forward pass, lo que permite decidir en inferencia si responder automáticamente o derivar a un humano. No se menciona el uso de RLHF, DPO ni otras técnicas de alineación en la información proporcionada.

## Capacidades

- Clasificación de intenciones en inglés para mensajes de clientes bancarios, con 77 categorías definidas en Banking77.
- Salida de probabilidad calibrada por cada intención en un único forward pass (ECE de 0,0355 en 15 bins).
- Selective prediction: con el umbral de 0,979, el modelo indica si responde o se abstiene, devolviendo en caso de abstención su mejor conjetura.
- Inferencia por lotes mediante `predict_batch(texts, questions, batch_size=32)`.
- Integración con llama.cpp a través del endpoint `/v1/systemone` usando el repositorio GGUF derivado.
- Verificación de integridad de pesos mediante `expected_sha256` y el archivo `SHA256SUMS`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo más allá del inglés.

## Casos de uso

- Enrutamiento automático de consultas bancarias: el modelo clasifica cada mensaje entrante en una de las 77 intenciones y, con el umbral de 0,979, responde automáticamente el 49,4% de los mensajes con un 98,8% de acierto, derivando el resto a un agente humano con la mejor conjetura del modelo como contexto.
- Triaje en atención al cliente: en lugar de que un humano lea todos los mensajes, el modelo preclasifica y prioriza; los mensajes con confianza alta se resuelven solos y los de confianza baja llegan al agente ya etiquetados, reduciendo el tiempo de gestión.
- Detección de consultas fuera de ámbito: aunque el modelo siempre elige una de las 77 intenciones, su confianza media en consultas fuera de ámbito de CLINC150 es de 0,165 y solo el 0,7% supera el umbral de 0,979, por lo que sirve como filtro para descartar mensajes no bancarios antes de procesarlos.
- Clasificación por lotes de históricos de tickets: con `predict_batch` y un throughput de aproximadamente 10 ms por mensaje en lotes de 32, se pueden etiquetar grandes volúmenes de conversaciones históricas para análisis de demanda o entrenamiento de modelos posteriores.
- Despliegue ligero sin Python: mediante llama.cpp y el repositorio GGUF (BF16 y Q8_0) se puede servir el modelo con `llama-server` en el endpoint `/v1/systemone`, integrándolo en servicios existentes sin dependencias de Python.
- Control de calidad con abstención: en flujos donde un error de clasificación es costoso, el umbral se puede ajustar para priorizar precisión (por ejemplo, 99% de acierto respondiendo el 46,3% de los mensajes) o cobertura (95% de acierto respondiendo el 91,9%), según el coste relativo de error y de revisión humana.
- Clasificación de mensajes de una app bancaria concreta: el modelo está entrenado con mensajes en el estilo de la app de un banco, por lo que es adecuado para ese dominio específico, siempre que se validen los umbrales con datos propios.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy (Banking77 test, 3.080 mensajes) | 0,9146 |
| Expected calibration error (ECE, 15 bins) | 0,0355 |

Comparación con Laya sin fine-tune y con resultados publicados, según la model card:

| Modelo | Acierto en Banking77 test | Confianza media | ECE |
|---|---|---|---|
| Laya sin fine-tune | 44,0% (1.354/3.080) | 0,566 | 0,160 |
| laya-banking77 | 91,5% (2.817/3.080) | 0,917 | 0,035 |
| BERT fine-tune (Casanueva et al. 2020, Tabla 3, datos completos) | 93,66% | no disponible | no disponible |
| USE+ConveRT (Casanueva et al. 2020, Tabla 3) | 93,36% | no disponible | no disponible |

Con el umbral de 0,979 aplicado al test: el modelo responde 1.523 de 3.080 mensajes (49,4%) con 1.505 aciertos (98,8%); los 1.557 restantes se derivan a una persona. Con el corte elegido sobre el propio test (optimista para mensajes nuevos): 95% de acierto respondiendo el 91,9% de los mensajes, 98% de acierto al 70,2% y 99% de acierto al 46,3%.

En consultas fuera de ámbito de CLINC150 (1.000 consultas), la confianza media es de 0,165 y 7 de 1.000 (0,7%) superan el umbral de 0,979.

Latencia: 22 ms de mediana y 24 ms en el percentil 95 para un mensaje individual; aproximadamente 10 ms por mensaje en lotes de 32, medido en una RTX 4070 SUPER.

Puntos débiles declarados por el autor: fiat currency support (75% de acierto), declined transfer, pending transfer y balance not updated after bank transfer (77,5% cada uno). Los errores más frecuentes son pares de intenciones confundibles (fiat currency support con exchange via app, top up reverted con top up failed, card arrival con card delivery estimate).

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; con 421 millones de parámetros, en BF16 el peso ocupa aproximadamente 0,84 GB y en Q8_0 aproximadamente 0,42 GB, por lo que cabe holgadamente en GPUs de consumo.
- GPU recomendadas: el autor midió latencias en una RTX 4070 SUPER; no se especifican otras GPU recomendadas.
- Cabe en GPU de consumo: sí, según el tamaño de pesos y la medición del autor en RTX 4070 SUPER.
- Opciones de despliegue: librería `laya` (versión 0.4.31 o superior, `pip install laya==0.4.31`) para Python; llama.cpp mediante `llama-server -hf VibeHash/laya-banking77-GGUF:Q8_0 -c 4096 -b 4096 -ub 4096` y el endpoint `/v1/systemone`.
- Latencia y throughput estimados: mediana de 22 ms y percentil 95 de 24 ms por mensaje individual; aproximadamente 10 ms por mensaje en lotes de 32 (RTX 4070 SUPER).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy Banking77 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| laya-banking77 | 421.293.830 | no disponible | 91,46% | apache-2.0 | Hugging Face (safetensors y GGUF) |
| BERT fine-tune (Casanueva et al. 2020) | no disponible | no disponible | 93,66% | no disponible | resultados publicados en paper |
| USE+ConveRT (Casanueva et al. 2020) | no disponible | no disponible | 93,36% | no disponible | resultados publicados en paper |
| Laya sin fine-tune | no disponible | no disponible | 44,0% | no disponible | Hugging Face (convaiinnovations/laya) |

laya-banking77 está aproximadamente dos puntos por debajo de los resultados publicados de BERT fine-tune y USE+ConveRT en precisión, con todo su intervalo de confianza al 95% (90,4% a 92,4%) por debajo del 93,66% de BERT. Sin embargo, el paper de Banking77 no reporta calibración ni selective prediction, que son las capacidades diferenciales de este modelo. El autor indica que el fine-tune usó los ajustes por defecto de Laya y no se optimizó para precisión.

## Limitaciones y advertencias

- Solo inglés: no se han probado otros idiomas.
- Dominio restringido: mensajes de clientes bancarios en el estilo de la app de un banco concreto; otros bancos y otros productos no se han probado.
- El modelo siempre elige una de las 77 intenciones; no existe una clase "ninguna de estas". El umbral de confianza es la única barrera frente a mensajes fuera de ámbito, y en el test de CLINC150 un 0,7% de consultas fuera de ámbito lo superaron.
- Un solo fine-tune (seed 0), por lo que no se reporta variabilidad entre semillas.
- Los resultados de benchmarks son declarados por el autor y no están verificados (`verified: false` en el model-index).
- El umbral de 0,979 se ajustó con 400 mensajes de entrenamiento reservados; los cortes calculados sobre el propio test son optimistas para mensajes nuevos.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en intenciones confundibles (fiat currency support, declined transfer, pending transfer, balance not updated after bank transfer).
- La licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni condiciones de uso responsable en la información disponible.
- La model card está truncada en la sección de límites, por lo que pueden existir advertencias adicionales no recogidas aquí.
- El modelo requiere usar las preguntas de `questions.json` exactamente como están escritas, con la misma instrucción y las mismas 77 opciones en el mismo orden; no se documenta comportamiento con otras formulaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VibeHash/laya-banking77
- Repositorio GGUF derivado: https://huggingface.co/VibeHash/laya-banking77-GGUF
- Modelo base Laya: https://huggingface.co/convaiinnovations/laya
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Dataset CLINC150: https://huggingface.co/datasets/clinc/clinc_oos
- Sitio del autor: https://vibehash.org
- Paper de Banking77 (Casanueva et al. 2020): no disponible como enlace en la información proporcionada
