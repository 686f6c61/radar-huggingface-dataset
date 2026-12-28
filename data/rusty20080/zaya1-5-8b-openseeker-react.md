# rusty20080/zaya1.5-8b-openseeker-react

## Resumen

ZAYA1.5-8B OpenSeeker ReAct es un adaptador LoRA (con cuantizaciones GGUF incluidas) para el modelo base Zyphra/ZAYA1.5-8B-Diffusion, entrenado sobre el conjunto de datos PolarSeeker/OpenSeeker-v1-Data por el usuario rusty20080. Su objetivo es habilitar bucles de agente ReAct multi-paso (search/visit) en el formato nativo de llamada a herramientas de ZAYA, operando en modo sin razonamiento explícito ("reasoning-off").

El problema que resuelve es concreto: el modelo base ya emite correctamente una primera llamada a herramienta `search` o `visit`, pero no es capaz de terminar el bucle. En pruebas ReAct en vivo sobre 6 y 12 preguntas, el base respondió 0/6 y 0/12 (todas las ejecuciones agotaron `max_rounds`). El adaptador alcanza 5/6 y 12/12, y sobre 72 preguntas reservadas logra 66/72 respuestas finales (92%), 9/72 coincidencias exactas con el gold (12.5%) y 23/72 correctas según juez LLM (32%).

El artefacto principal es `full-r0`, un LoRA de rango 16 (250 pasos) fusionado en ZAYA1.5-8B-Diffusion y exportado como GGUF Q8_0 con los tokens de marcador de herramienta parcheados. Está pensado para agentes ReAct locales o privados que invocan `search(query: string[])` y `visit(url, goal)` sobre un `llama-server` local o mediante el adaptador PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Zyphra/ZAYA1.5-8B-Diffusion; adaptador con objetivos en atención y expertos |
| Parametros totales | 8B (modelo base); adaptador LoRA de 216 MB |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q8_0 (8.87 GiB), Q6_K (6.89 GiB), Q5_K_M (6.03 GiB), Q4_K_M (5.23 GiB); adaptador LoRA en safetensors |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (cuantizaciones parcheadas) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 sobre Zyphra/ZAYA1.5-8B-Diffusion, con objetivos de adaptación en las capas de atención y en los expertos del modelo base. El adaptador tiene 216 MB y se distribuye en safetensors. El entrenamiento se realizó sobre PolarSeeker/OpenSeeker-v1-Data con el pool `prepared-r0` (1600+400 muestras, 250 pasos, 287 minutos de ejecución, pérdida de entrenamiento de 0.941).

El ajuste no mejora la primera llamada a herramienta (el base ya obtenía 18/25 coincidencias de nombre en el gate de primera herramienta), sino el resto del bucle ReAct: consumir resultados de herramientas, decidir cuándo detenerse y redactar una respuesta final, además de ajustarse al estilo de respuesta de OpenSeeker. El adaptador reduce el número de búsquedas y el tiempo total para completar una tarea (91 búsquedas y 8 visitas en 333 s frente a 216 búsquedas y 3 visitas en 621 s del base, que además no produjo respuesta final en las mismas 6 preguntas). La pérdida de entropía cruzada sobre tokens reservados baja de 2.1721 a 0.8866 nats/token (−59%).

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Llamada a herramientas (tool calling) en el formato nativo de ZAYA, con las herramientas `search(query: string[])` y `visit(url, goal)`.
- Ejecución de bucles ReAct multi-paso: invocación de herramientas, consumo de resultados y terminación con respuesta final.
- Razonamiento multi-salto (multi-hop QA) en modo sin razonamiento explícito ("reasoning-off").
- Agente de búsqueda local o privado sobre `llama-server`.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Decodificación configurada a temperatura 0.6 y top_p 0.95; el modo greedy (temperatura 0) provoca bucles de búsqueda repetida en el modelo ajustado.

## Casos de uso

- Agentes de búsqueda locales o privados: el modelo ejecuta bucles ReAct con las herramientas `search` y `visit` sobre un `llama-server` local, sin depender de APIs externas, lo que encaja con flujos que requieren privacidad de las consultas.
- Respuestas multi-salto sobre documentación interna: se le plantean preguntas que requieren consultar varias fuentes encadenadas; el adaptador consume los resultados intermedios y termina con una respuesta, algo que el base no logra.
- Automatización de investigación web acotada: con `search` para localizar URLs y `visit` para extraer el contenido relevante según un objetivo (`goal`), el modelo puede resolver consultas que exigen varios saltos de navegación.
- Integración en pipelines de agentes con presupuesto de rondas: al reducir las búsquedas necesarias (91 frente a 216 en la prueba de 6 preguntas) y el tiempo (333 s frente a 621 s), es adecuado para entornos con límites de latencia o de llamadas a herramientas.
- Despliegue en GPU de consumo: las cuantizaciones Q4_K_M (5.23 GiB) y Q5_K_M (6.03 GiB) permiten ejecutar el agente en GPUs de 8–16 GB o con offload a CPU mediante `llama.cpp`.
- Evaluación y desarrollo de agentes ReAct: el repositorio incluye scripts de evaluación, configuración de entrenamiento, registros en vivo y sumas SHA-256, útiles para reproducir el protocolo y comparar variantes.
- Asistentes conversacionales en inglés o chino con acceso a herramientas de búsqueda, en modo sin razonamiento explícito para reducir latencia.

## Benchmarks y rendimiento

| Prueba | Base ZAYA1.5-8B-Diffusion | full-r0 (adaptador) |
|---|---|---|
| Pérdida CE en tokens reservados (60 filas, 21.945 tokens supervisados) | 2.1721 nats/token | 0.8866 (−59%) |
| Gate de primera herramienta (25 muestras, greedy, sin thinking, 1.024 tokens máx.) | 25/25 válidas, 18/25 coincidencia de nombre, 0 truncadas | 25/25 válidas, 18/25 coincidencia de nombre, 2 truncadas |
| ReAct en vivo, 6 preguntas reservadas (temp 0.6, top_p 0.95, 16 rondas) | 0/6 respuestas finales, 0 correctas, 216 búsquedas, 3 visitas, 621 s | 5/6 respuestas finales, 1/6 exacta, 91 búsquedas, 8 visitas, 333 s |
| ReAct en vivo, 12 preguntas reservadas | 0/12 respuestas finales, 0 correctas, 313 búsquedas, 4 visitas, 700 s | 12/12 respuestas finales, 2/12 exactas, juez 2/12 |
| ReAct en vivo, 72 preguntas reservadas | no ejecutado (el base nunca emite respuesta final) | 66/72 respuestas finales (92%), 9/72 exactas (12.5%), 23/72 correctas según juez LLM (32%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre aproximadamente 5,23 GiB (Q4_K_M) y 8,87 GiB (Q8_0) solo para los pesos; hay que sumar el contexto KV y las reservas del servidor.
- GPU recomendadas: no disponible de forma explícita; las cuantizaciones Q4_K_M y Q5_K_M están indicadas para GPUs de 8–16 GB o configuraciones con offload a CPU. Q8_0 y Q6_K se recomiendan cuando la memoria lo permite.
- Cabe en GPU de consumo: sí, con Q4_K_M o Q5_K_M en tarjetas de 8–16 GB; Q8_0 requiere más de 8,87 GiB disponibles.
- Opciones de despliegue: `llama.cpp` / `llama-server` con los GGUF parcheados del repositorio; adaptador PEFT cargado sobre el modelo base.
- Latencia y throughput estimados: no disponible de forma general; en las pruebas en vivo, 6 preguntas requirieron 333 s con el adaptador frente a 621 s con el base.
- Nota de despliegue: usar temperatura 0.6, top_p 0.95 y `chat_template_kwargs.enable_thinking=false`; la decodificación greedy hace que el modelo ajustado entre en bucle con búsquedas repetidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rusty20080/zaya1.5-8b-openseeker-react (este) | 8B (base) + LoRA 216 MB | no disponible | 66/72 respuestas finales en ReAct en vivo (72q) | Apache 2.0 | Hugging Face (repo con LoRA y GGUF) |
| Zyphra/ZAYA1.5-8B-Diffusion (base) | 8B | no disponible | 0/6 y 0/12 respuestas finales; nunca termina el bucle | no disponible en esta ficha | Hugging Face |
| Otros modelos ReAct de 8B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La precisión en preguntas multi-salto difíciles es modesta: 9/72 coincidencias exactas (12.5%) y 23/72 correctas según juez LLM (32%) sobre 72 preguntas reservadas.
- La decodificación greedy (temperatura 0) provoca que el modelo ajustado repita búsquedas en bucle; es obligatorio usar temperatura 0.6 y top_p 0.95.
- Solo soporta inglés y chino.
- El adaptador se centra en el bucle ReAct y el estilo de respuesta de OpenSeeker; no mejora la calidad de la primera llamada a herramienta respecto al base.
- En el gate de primera herramienta con 1.024 tokens máximos aparecen 2 truncamientos con el adaptador (frente a 0 del base), y hasta 6 truncamientos en Q4_K_M.
- Los GGUF del repositorio tienen los cuatro tokens de herramienta de ZYPHRA parcheados a `USER_DEFINED`; usar otras conversiones sin parchear puede romper el formato de llamada a herramienta.
- Las cifras de evaluación corresponden a un protocolo propio (pruebas en vivo con temperatura 0.6, top_p 0.95 y 16 rondas) y no son directamente comparables con benchmarks estándar.
- Restricciones de licencia: Apache 2.0 en el adaptador; verificar las condiciones del modelo base Zyphra/ZAYA1.5-8B-Diffusion antes de uso comercial.
- El repositorio ocupa 29,3 GB y tiene 0 descargas y 0 likes en el momento de la consulta; el autor no ha publicado validación externa.
- No se han publicado datos sobre sesgos ni tasas de alucinación específicas.

## Enlaces

- Hugging Face: https://huggingface.co/rusty20080/zaya1.5-8b-openseeker-react
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Dataset: https://huggingface.co/datasets/PolarSeeker/OpenSeeker-v1-Data
