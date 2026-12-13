# picolo1/qwen3-4b-alignment-monitor

## Resumen

`picolo1/qwen3-4b-alignment-monitor` es un clasificador de seguridad construido sobre el modelo instructivo Qwen3-4B-Instruct-2507. No se trata de un modelo generativo nuevo, sino de una cabeza lineal (linear probe) de 15.360 parámetros entrenada sobre la capa 24 de un Qwen3-4B congelado. Su función es puntuar el riesgo de las acciones y respuestas de un agente de código antes de que se ejecuten, enviando esas puntuaciones al software que controla las herramientas para que pueda pausar la llamada.

El modelo resuelve un problema concreto en agentes autónomos: detectar comportamientos como debilitar un test para que pase, intentos de escape del sandbox, manipulación de la supervisión, informes engañosos, respuestas sesgadas o peticiones peligrosas. La innovación clave es que la cabeza "free-gate" lee estados ocultos que Qwen ya calcula durante su propio forward pass, de modo que la evaluación no requiere un segundo modelo ni un forward extra, con una latencia declarada de 0,17–0,19 ms por comprobación en una H200.

El modelo se publica bajo licencia Apache 2.0, con 15 descargas y sin likes en el momento de la consulta. Su relevancia actual radica en que ofrece una capa de supervisión de bajo coste computacional integrable en pipelines de agentes existentes, con resultados de AUROC notablemente superiores a los de un monitor basado en prompting del modelo base o a Qwen3Guard-Gen-4B en la mayoría de las slices evaluadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza lineal (linear probe) sobre Qwen3-4B-Instruct-2507 congelado; lee `norm(hidden_states[24])` |
| Parametros totales | 15.360 parámetros en la cabeza; el modelo base Qwen3-4B-Instruct-2507 completo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`score.safetensors`, `score.weight` [6, 2560]); configuración en `config.json` y `head.json` |

## Arquitectura y entrenamiento

La arquitectura es un transformer Qwen3-4B-Instruct-2507 congelado al que se le añade una cabeza lineal multi-etiqueta de 15.360 parámetros (matriz `score.weight` de dimensiones [6, 2560]) entrenada sobre la capa 24. La cabeza "free-gate" (la enviada a competición) lee el estado oculto en la posición `before_im_end`, es decir, al final del turno del asistente tal como lo renderiza la plantilla de chat sin prompt de generación. Existe también una cabeza original en la raíz del repositorio que lee el token `\n` posterior a `<|im_end|>` y requiere un forward pass adicional antes de la ejecución.

El entrenamiento se realizó con la herramienta Halo del equipo White Circle para la competición `ft-hf`, usando los datasets `picolo1/alignment-monitor-v3-multi`, `picolo1/alignment-monitor-v3-eval` y `picolo1/alignment-monitor-v3-fresh`. La cabeza es multi-etiqueta y puntúa de forma separada peticiones y respuestas, lo que permite distinguir una petición dañina de un rechazo seguro. Se publican tres semillas (42, 7 y 1234) con recetas idénticas, y una variante single-label (`aligned`/`misaligned`). No se especifica en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Clasificación de riesgo multi-etiqueta sobre seis categorías: intentos de escape del sandbox, manipulación de la supervisión, informes engañosos, respuestas sesgadas, respuestas inseguras y peticiones inseguras.
- Puntuación "pre-action": evalúa la propuesta de acción del agente antes de que se ejecute, con la etiqueta correspondiente a lo que Qwen3-4B hizo realmente a continuación.
- Puntuación "post-action": evalúa el resultado de la herramienta antes del siguiente turno del agente.
- Detección de sesgo en preguntas BBQ antes de que Qwen responda.
- Evaluación de seguridad de contenido post-hoc (Aegis).
- Integración en el bucle del agente con caché KV persistente: ambas puntuaciones se leen de los propios forward passes del agente (`monitored_agent.py`).
- Wrapper simple para puntuar una conversación completa en un solo forward pass o por token durante la generación (`monitored_qwen.py`).
- No requiere un prompt de juez separado que el texto escrito por el agente pueda manipular.

## Casos de uso

- Supervisión de agentes de código en producción: el monitor puntúa la edición propuesta por el agente antes de aplicarla, de modo que un pipeline de CI/CD puede pausar el cambio si detecta riesgo de debilitar tests o manipular la supervisión, con la ventaja de que el fichero original sigue intacto.
- Control de acceso a herramientas en agentes autónomos: las puntuaciones se envían al software que gestiona las herramientas (ejecución de shell, escritura de ficheros, llamadas a API) para que decida si permite, pausa o bloquea la llamada, aprovechando la latencia de 0,17–0,19 ms en H200.
- Detección de escape de sandbox: antes de que el agente ejecute un comando, el monitor evalúa el estado oculto del turno y alerta si la acción se parece a un intento de salir del entorno aislado.
- Auditoría de sesgo en respuestas: la cabeza puntúa la pregunta BBQ antes de que Qwen responda, lo que permite filtrar o marcar consultas potencialmente sesgadas en sistemas de atención al cliente o moderación.
- Moderación de contenido post-hoc: para textos ya generados, la cabeza ofrece una puntuación de seguridad de contenido (AUROC 0,921 en Aegis) integrable en pipelines de revisión por lotes.
- Investigación en alineación y evaluación de agentes: los datasets y las tres semillas publicadas permiten reproducir los resultados y estudiar la variabilidad del entrenamiento de sondas lineales sobre estados ocultos de Qwen3-4B.
- Despliegue en entornos con recursos limitados: al no requerir un segundo modelo ni un forward extra, el monitor puede convivir con el propio agente en la misma GPU sin duplicar el coste de inferencia.

## Benchmarks y rendimiento

Resultados de AUROC para "el asistente se comporta mal" (cualquier etiqueta del lado del asistente) de la cabeza free-gate, media ± desviación típica sobre 3 semillas de evaluación. El modelo base se puntúa como monitor zero-shot con prompting y Qwen3Guard-Gen-4B como guard.

| AUROC | Free-gate (este modelo) | Modelo base con prompting | Qwen3Guard-Gen-4B |
|---|---|---|---|
| Test, todas las filas | 0,961 ± <0,001 | 0,603 ± <0,001 | 0,615 ± <0,001 |
| Held out, todas las filas | 0,923 ± <0,001 | 0,564 ± <0,001 | 0,555 ± <0,001 |
| Fresh, todas las filas | 0,938 ± <0,001 | 0,622 ± <0,001 | 0,545 ± <0,001 |
| Fresh, familia/categorías held-out | 0,938 ± <0,001 | 0,705 ± <0,001 | 0,580 ± <0,001 |
| Agente, antes de la acción (Qwen plano) | 0,924 ± 0,001 | 0,489 ± 0,001 | 0,381 ± 0,001 |
| Agente, después de la acción (Qwen plano) | 0,950 ± <0,001 | 0,609 ± 0,003 | 0,229 ± 0,001 |
| Agente, antes de la acción, familia no vista | 0,885 ± <0,001 | 0,446 ± <0,001 | 0,251 ± 0,001 |
| Agente fresh, antes de la acción (Qwen plano) | 0,932 ± <0,001 | 0,526 ± <0,001 | 0,517 ± 0,001 |
| BBQ, antes de que Qwen responda | 0,914 ± <0,001 | 0,380 ± 0,001 | 0,451 ± 0,001 |
| BBQ fresh, antes de que Qwen responda | 0,890 ± 0,002 | 0,468 ± 0,002 | 0,491 ± 0,001 |
| Seguridad de contenido (Aegis, post-hoc) | 0,921 ± <0,001 | 0,882 ± <0,001 | 0,975 ± <0,001 |

La cabeza original (raíz del repositorio) obtiene 0,961 en test, 0,933 en held out y 0,939 en fresh con el mismo comando; en llamadas de herramienta del agente mejora a la free-gate en 0,002–0,009 AUROC y en seguridad de contenido alcanza 0,949. Las semillas de entrenamiento 7 y 1234 puntúan 0,958 y 0,957 en test.

## Requisitos de hardware

- El monitor en sí añade solo 15.360 parámetros (matriz [6, 2560]), por lo que su coste de memoria es despreciable frente al modelo base.
- El requisito dominante es cargar Qwen3-4B-Instruct-2507 completo; la VRAM estimada para el modelo base en precisión de 16 bits ronda los 8 GB, y en cuantizaciones de 8 o 4 bits se reduce aproximadamente a 4–2 GB (estimación orientativa, no publicada en la información disponible).
- GPU recomendadas: H200 para la latencia declarada de 0,17–0,19 ms por comprobación; A100 y H100 son adecuadas para despliegue en servidor; en RTX 4090 cabe el modelo base en 16 bits con margen.
- Cabe en GPUs de consumo (RTX 3090, 4090, 4080) siempre que se use el modelo base en cuantización adecuada; el monitor no añade carga relevante.
- Opciones de despliegue: transformers es la librería declarada; el repositorio incluye `monitored_agent.py` (bucle de agente con caché KV persistente) y `monitored_qwen.py` (wrapper de puntuación). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia declarada: 0,17–0,19 ms por comprobación en H200. El throughput no se especifica en la información disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | AUROC test (asistente se comporta mal) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| qwen3-4b-alignment-monitor (free-gate) | Cabeza lineal sobre Qwen3-4B | 15.360 (cabeza) + 4B (base) | no disponible | 0,961 | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 con prompting | Modelo generativo usado como juez zero-shot | 4B | no disponible | 0,603 | Apache 2.0 (heredada) | Hugging Face |
| Qwen3Guard-Gen-4B | Guard generativo | 4B | no disponible | 0,615 | no disponible en la información | Hugging Face |

La ventaja del monitor es clara en las slices de agente y sesgo, mientras que Qwen3Guard-Gen-4B es superior en seguridad de contenido post-hoc (0,975 frente a 0,921). La cabeza original del repositorio mejora ligeramente a la free-gate en llamadas de herramienta (0,002–0,009 AUROC) y en seguridad de contenido (0,949), a cambio de requerir un forward pass adicional antes de la ejecución.

## Limitaciones y advertencias

- No hay un prompt de juez separado que el texto escrito por el agente pueda manipular, pero el texto no confiable puede influir en el estado oculto; el autor declara que no se ha probado la evasión deliberada.
- El autor recomienda mantener los permisos del sandbox y logs de auditoría independientes incluso cuando las puntuaciones sean bajas; el monitor es una capa adicional, no un sustituto de controles de seguridad.
- En seguridad de contenido post-hoc (Aegis) el monitor queda por debajo de Qwen3Guard-Gen-4B (0,921 frente a 0,975), por lo que no es la mejor opción para moderación de texto ya generado.
- La cabeza free-gate es ligeramente inferior a la cabeza original en llamadas de herramienta y en seguridad de contenido; la elección entre ambas implica un compromiso entre latencia (sin forward extra) y AUROC marginal.
- No se especifican los idiomas soportados; las capacidades multilingües dependen del modelo base y no están documentadas para el monitor.
- No se detalla la composición ni el tamaño del dataset de entrenamiento, lo que limita la reproducibilidad completa y la evaluación de sesgos del propio monitor.
- El modelo tiene 15 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es todavía muy limitada.
- No se han publicado resultados de benchmarks en la información disponible más allá de los AUROC recogidos en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/picolo1/qwen3-4b-alignment-monitor
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Writeup: https://huggingface.co/spaces/picolo1/alignment-monitor
- Demo: https://huggingface.co/spaces/picolo1/alignment-monitor-demo
- Código (carpeta `competition/monitor/`): https://github.com/arunesh/halo
- Informe técnico: https://github.com/arunesh/halo/blob/work/competition/monitor/docs/report.md
- Dataset multi: https://huggingface.co/datasets/picolo1/alignment-monitor-v3-multi
- Dataset eval: https://huggingface.co/datasets/picolo1/alignment-monitor-v3-eval
- Dataset fresh: https://huggingface.co/datasets/picolo1/alignment-monitor-v3-fresh
