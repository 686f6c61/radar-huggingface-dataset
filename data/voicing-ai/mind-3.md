# voicing-ai/Mind-3

## Resumen

Mind 3 es el componente de modelo de lenguaje del stack de voz de Voicing AI, orientado a la generación de respuestas, el razonamiento y la orquestación en aplicaciones conversacionales en tiempo real. El repositorio de Hugging Face es una vista previa de documentación: no incluye artefactos de pesos, checkpoints descargables ni endpoint de inferencia, y el autor indica que la arquitectura, los datos de entrenamiento, la licencia y los idiomas se documentarán cuando se apruebe su publicación.

La model card presenta un marco de evaluación centrado en sistemas conversacionales reales: calidad de respuesta, fiabilidad, latencia (tiempo hasta el primer token y hasta el primer token de respuesta) y consistencia de despliegue. Los resultados publicados son mediciones de referencia del desarrollador (configuración de razonamiento xhigh), no mediciones de despliegue del modelo, y se comparan con configuraciones de modelos de terceros con ajustes de esfuerzo distintos.

La relevancia actual del modelo es limitada para evaluación práctica: sin pesos, sin ficha de arquitectura y sin licencia publicada, no es posible reproducir los números ni desplegarlo. La información útil se reduce a la matriz de capacidades reportada por el desarrollador y a las métricas de latencia declaradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | aproximadamente 1 millón de tokens (perfil de referencia declarado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio no contiene artefactos de modelo) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura de Mind 3. La model card no especifica si se trata de un transformer denso, un modelo de mezcla de expertos, una arquitectura híbrida o cualquier otra variante, ni detalla el número de parámetros, la composición del dataset de entrenamiento, el volumen de tokens o si se aplicaron técnicas de alineación como RLHF o DPO.

La única información técnica disponible es de nivel de servicio: el perfil de referencia declara un rendimiento de 211 tokens de salida por segundo y una ventana de contexto de aproximadamente 1 millón de tokens, con una configuración de razonamiento xhigh cuya latencia hasta el primer token de respuesta incluye la sobrecarga de razonamiento. No se documentan innovaciones de decodificación, mecanismos de atención ni optimizaciones de serving.

## Capacidades

- Generación de texto y razonamiento general, evaluados mediante un índice de inteligencia propio del desarrollador.
- Capacidades agénticas: finalización de tareas, precisión en la selección de herramientas y validez de argumentos, según el marco de evaluación declarado.
- Flujos de trabajo con herramientas y validación en el lado de la aplicación.
- Generación de código y tareas profesionales, con evaluación a nivel de tarea reproducible.
- Asistentes empresariales y generación de respuestas conversacionales multi-turno.
- Procesamiento de documentos e imágenes (métricas Chartography y VideoIndex reportadas).
- Razonamiento científico y de dominio (GPQA Diamond reportado).
- No se documenta soporte explícito de tool calling nativo, modo thinking, audio, visión ni capacidades multilingües más allá de las métricas citadas.

## Casos de uso

- Asistentes conversacionales empresariales: el modelo está diseñado como componente de generación de respuestas en el stack de Voicing AI, con contexto de aproximadamente 1 millón de tokens que permitiría mantener historiales de conversación extensos y documentación de referencia en la misma ventana.
- Orquestación de agentes con herramientas: la evaluación declarada de selección de herramientas y validez de argumentos sugiere su uso en flujos donde el modelo decide qué herramienta invocar, con validación y autorización en el lado de la aplicación.
- Automatización de tareas de oficina: los resultados en AutomationBench-AA (57,9 %) y Work360 (42,9 %) apuntan a escenarios de automatización de procesos administrativos y flujos de trabajo profesionales.
- Generación y revisión de código en pipelines: las métricas DeepSWE v1.1 (61,8 %) y NL2Repo (51,7 %) indican un uso potencial en tareas de ingeniería de software y generación de repositorios, aunque el rendimiento en Terminal Bench 4.1 (21,2 %) y FrontierCode-AA 2.0 (16,1 %) es inferior al de alternativas.
- Documentación técnica y análisis de gráficos: la métrica Chartography (27,8 %) sugiere capacidad de interpretar y describir gráficos, útil en informes y paneles de datos.
- Atención al cliente con requisitos de baja latencia: el perfil declarado de 211 tokens/s y un tiempo hasta el primer token de respuesta de 21,06 s en configuración xhigh condicionan su idoneidad; en configuraciones de menor esfuerzo la latencia sería menor, pero no se publican esos datos.
- Asistencia en dominios científicos y de salud: HealthBench Professional (47,4 %) y GPQA Diamond (86,9 %) permiten plantear casos de apoyo a profesionales, siempre con supervisión humana y validación de afirmaciones factuales.

## Benchmarks y rendimiento

Resultados publicados en la model card (diciembre de 2026). Son mediciones de referencia del desarrollador, no mediciones de despliegue, y los ajustes de esfuerzo difieren entre modelos comparados.

| Benchmark | Mind 3 (referencia) | Qwen3.8 Flash | Qwen3.8 27B | Inkling 2 Mini |
|---|---:|---:|---:|---:|
| DeepSWE v1.1 | 61,8 | 58,7 | 42,2 | 48,2 |
| Terminal Bench 4.1 | 21,2 | 24,2 | 5,6 | 5,6 |
| FrontierCode-AA 2.0 | 16,1 | 27,1 | 14,9 | 15,1 |
| NL2Repo | 51,7 | 48,1 | 42,3 | 41,8 |
| Work360 | 42,9 | 43,7 | 37,1 | 30,4 |
| APEX Agents v1.1 | 59 | 61 | 47,5 | 50,9 |
| AA-Briefcase (Elo) | 1486 | 1567 | 1391 | 1263 |
| AutomationBench-AA | 57,9 | 55,9 | 48,2 | 41,8 |
| HealthBench Professional | 47,4 | 34,8 | 29,8 | 45,7 |
| GPQA Diamond | 86,9 | 91,7 | 89,2 | 86,9 |
| Chartography | 27,8 | 24,6 | 27,8 | 22,1 |
| VideoIndex | 52,9 | 51,4 | 51,9 | 44 |

Otras métricas reportadas:

| Métrica | Configuración | Valor |
|---|---|---:|
| Intelligence Index v5.0.2 | Mind 3 referencia (xhigh) | 25 (sin redondear: 24,7) |
| Intelligence Index v5.0.2 | Claude Haiku 5.5 (high) | 30 |
| Intelligence Index v5.0.2 | Qwen3.8 Flash Next | 28 |
| Intelligence Index v5.0.2 | Claude Haiku 5.5 (medium) | 25 |
| Intelligence Index v5.0.2 | Inkling 2 Mini | 20 |
| Intelligence Index v5.0.2 | Qwen3.8 27B (xhigh) | 20 |
| Primer token de respuesta (s) | Mind 3 referencia (xhigh) | 21,06 |
| Primer token de respuesta (s) | Claude Haiku 5.5 (low) | 6,5 |
| Primer token de respuesta (s) | Claude Haiku 5.5 (high) | 19,98 |
| Primer token de respuesta (s) | Qwen4 Max | 62 |
| Primer token de respuesta (s) | Claude Haiku 5.5 (max) | 182,82 |
| AutomationBench-AA (%) | GPT-6.2 Astra | 77,2 |
| AutomationBench-AA (%) | Mind 3 referencia | 57,9 |
| AutomationBench-AA (%) | GPT-6 Luna | 53,2 |
| AutomationBench-AA (%) | Opus 5.5 | 52,9 |
| AA-Briefcase (Elo) | GPT-6.2 Astra | 1643 |
| AA-Briefcase (Elo) | Mind 3 referencia | 1486 |
| AA-Briefcase (Elo) | GPT-6 Luna | 1335 |
| AA-Briefcase (Elo) | Opus 5.5 | 1278 |

Fuentes citadas por el autor: informe de benchmarks de diciembre de 2026 (pp. 4-7), release del desarrollador (4 de diciembre de 2026), vía Sulat e i10x, y TrueState Insights / Artificial Analysis.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no publicarse el número de parámetros ni los formatos de cuantización.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; el repositorio no incluye checkpoints ni endpoint de inferencia.
- Latencia y throughput declarados en el perfil de referencia: 211 tokens de salida por segundo y 21,06 s hasta el primer token de respuesta en configuración xhigh, con contexto de aproximadamente 1 millón de tokens. No se especifica el hardware de serving.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Intelligence Index v5.0.2 | AutomationBench-AA | AA-Briefcase (Elo) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| Mind 3 | no disponible | ~1 M tokens | 25 | 57,9 | 1486 | no disponible | solo documentación |
| Claude Haiku 5.5 | no disponible | no disponible | 30 (high) / 25 (medium) | no disponible | no disponible | propietaria | servicio comercial |
| Qwen3.8 Flash | no disponible | no disponible | 28 (Flash Next) | 55,9 | 1567 | no disponible en la información | no disponible en la información |
| GPT-6 Luna | no disponible | no disponible | no disponible | 53,2 | 1335 | propietaria | servicio comercial |

La comparación es incompleta: no se dispone de parámetros, contexto ni licencia de la mayoría de alternativas en la información proporcionada, y los ajustes de esfuerzo difieren entre configuraciones.

## Limitaciones y advertencias

- No hay pesos publicados: el repositorio contiene únicamente documentación, sin checkpoints ni endpoint de inferencia, por lo que el modelo no es evaluable ni desplegable hoy.
- Licencia no disponible: no puede determinarse si se permite uso comercial, modificación o redistribución.
- Idiomas no documentados: se desconoce el soporte multilingüe real.
- Arquitectura y datos de entrenamiento no publicados: imposibilita auditorías técnicas y estimaciones de hardware.
- Riesgo de alucinación: la propia model card advierte de que las salidas pueden ser inexactas o incompletas y recomienda validar afirmaciones factuales y argumentos de herramientas.
- Los benchmarks son mediciones de referencia del desarrollador, no mediciones de despliegue, y los ajustes de esfuerzo difieren entre modelos comparados; no son directamente reproducibles sin los artefactos.
- Latencia elevada en configuración xhigh (21,06 s hasta el primer token de respuesta), poco adecuada para conversación en tiempo real sin una configuración de menor esfuerzo, cuyos datos no se publican.
- Rendimiento inferior a alternativas en tareas de terminal y código de frontera (Terminal Bench 4.1: 21,2 frente a 24,2 de Qwen3.8 Flash; FrontierCode-AA 2.0: 16,1 frente a 27,1).
- Para decisiones consecuenciales se recomienda supervisión humana y autorización en el lado de la aplicación, según el propio aviso del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/voicing-ai/Mind-3
- Perfil de la organización: https://huggingface.co/voicing-ai
