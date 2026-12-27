# SloflyTodd/genesis-3-2-1-gpqa-diamond

## Resumen

El repositorio `SloflyTodd/genesis-3-2-1-gpqa-diamond` no contiene un modelo entrenado, sino un registro de resultados de evaluación ("sealed baseline") de una ejecución sobre el benchmark GPQA Diamond. Lo publica el usuario SloflyTodd el 27 de diciembre de 2026 y documenta una corrida a ciegas ("cold-blind") de una supuesta entidad denominada GENESIS 3.2.1 (B20). No se distribuyen pesos, tokenizador ni configuración de inferencia, por lo que no hay ningún artefacto que pueda cargarse con `transformers`, `vLLM` o `llama.cpp`.

El interés del repositorio es metodológico más que de modelado: se aporta una tabla de precisión agregada y por disciplina (física, química y biología), un tiempo de pared de 42,16 minutos, un coste de API externa de 0,00 USD y tres hashes SHA-256 de compromiso para las preguntas ciegas, las predicciones sin acceso web y las predicciones finales. También se indica que los metadatos estructurados viven en `.eval_results/gpqa_diamond.yaml` y que, por respetar la política canary de GPQA, no se publican preguntas ni cadenas canary.

Para un desarrollador o investigador que evalúe modelos, lo relevante es que se trata de un resultado autoinformado y no reproducible a partir del propio repositorio: sin los pesos, la configuración ni el código del harness, el resultado no puede verificarse, y el propio autor lo describe como un "benchmark record" en lugar de un modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio no publica pesos) |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura del supuesto modelo GENESIS 3.2.1 (B20): ni tipo de red, ni dimensiones, ni número de capas o cabezas. Tampoco hay datos sobre el corpus de entrenamiento, número de tokens, mezcla de datos, ni si se usaron técnicas de ajuste como RLHF o DPO.

Lo único documentado es el procedimiento de evaluación: una corrida "cold-blind" sobre GPQA Diamond, con 198 preguntas de nivel doctoral, ejecutada el 26 de diciembre de 2026 y con una compuerta de "zero-web" (primera pasada sin acceso a web). Se detalla que el cómputo se realizó en un portátil de 700 USD y con 0,00 USD de gasto en API externas, extremo que no se puede contrastar sin el código del harness. La "B20" del nombre sugiere una designación interna de build, pero no se explica en la model card.

## Capacidades

- Evaluación de razonamiento científico de nivel doctoral (física, química y biología) mediante el benchmark GPQA Diamond.
- Registro de resultados con hashes de compromiso SHA-256 y metadatos estructurados en YAML, útil para trazabilidad de evaluaciones.
- Procedimiento con aislamiento sin acceso a web en primera pasada ("zero-web first pass"), orientado a mitigar contaminación por búsqueda en línea.
- No se documentan capacidades de generación general, `tool calling`, agentes, multilingüismo, visión o modo de razonamiento, ya que el repositorio no contiene un modelo.

## Casos de uso

- Auditoría de evaluaciones autoinformadas: sirve como ejemplo de formato de registro con hashes de compromiso para que terceros verifiquen la integridad de una corrida antes de publicar resultados. Es aplicable si se adopta el mismo esquema en evaluaciones propias.
- Diseño de protocolos anti-contaminación: el patrón "cold-blind" más "zero-web first pass" es directamente reutilizable en harnesses que quieran separar el rendimiento con conocimiento paramétrico del asistido por búsqueda.
- Evaluación comparativa de benchmarks: el desglose por disciplina (física 97,7%, química 96,8%, biología 78,9%) ilustra cómo reportar variabilidad por subdominio en lugar de un único número agregado.
- Trazabilidad para publicación interna: el fichero `.eval_results/gpqa_diamond.yaml` documenta el patrón de metadatos estructurados que pueden seguirse en informes de evaluación de modelos propios.
- Reproducción por parte de terceros: solo si el autor publica en el futuro el harness y los pesos; con la información actual, el caso queda pendiente de esa publicación.
- Revisión por pares de resultados en blogs o informes: permite señalar las condiciones exactas (tiempo de pared, coste, número de ítems) que deben exigirse a cualquier resultado de GPQA Diamond publicado.

## Benchmarks y rendimiento

Los únicos datos disponibles son los del propio repositorio, relativos a GPQA Diamond (198 preguntas, tarea `diamond` de `Idavidrein/gpqa`):

| Metrica | Resultado |
|---|---|
| Precision global (cold-blind) | 95,45% (189 / 198) |
| Primera pasada sin web | 95,45% (189 / 198) |
| Fisica | 97,7% (84 / 86) |
| Quimica | 96,8% (90 / 93) |
| Biologia | 78,9% (15 / 19) |
| Tiempo de ejecucion | 42,16 min |
| Gasto en API externa | 0,00 USD |
| Hardware declarado | portatil de 700 USD |

No se han publicado resultados de benchmarks en la información disponible para el resto de benchmarks habituales (MMLU, HumanEval, GSM8K y similares). Tampoco se incluye comparación con otros modelos en el propio repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no se publican pesos ni configuración del modelo.
- GPU recomendadas: no disponibles.
- Viabilidad en GPU de consumo: no determinable a partir de la información suministrada. La model card menciona únicamente que la ejecución se hizo en un portátil de 700 USD, sin especificar componentes.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplicables, ya que el repositorio no contiene artefactos de modelo desplegables.
- Latencia y throughput: no disponibles; solo se reporta un tiempo total de pared de 42,16 minutos para 198 ítems, sin aislar la parte de inferencia ni describir el pipeline.

## Comparativa con modelos similares

| Aspecto | GENESIS 3.2.1 (B20) registro GPQA | Modelo similar A | Modelo similar B |
|---|---|---|---|
| Tipo de artefacto | Registro de evaluación, sin pesos | no disponible | no disponible |
| Parametros | no disponible | no disponible | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Resultado GPQA Diamond | 95,45% autoinformado, 189/198 | no disponible | no disponible |
| Licencia | no disponible | no disponible | no disponible |
| Disponibilidad de pesos | no | no disponible | no disponible |

No se dispone de información sobre modelos comparables junto con los datos de este repositorio, por lo que la comparativa se limita a los datos propios. No se ha tomado ningún dato de referencia de otras fuentes.

## Limitaciones y advertencias

- El repositorio no contiene un modelo: no hay pesos, tokenizador, `config.json` ni código de inferencia. Descargar y ejecutar "GENESIS 3.2.1" no es posible con lo publicado.
- El resultado del 95,45% es autoinformado y no reproducible con el contenido del repositorio, ya que faltan el harness y los artefactos del modelo.
- No se indica licencia; en ausencia de licencia explícita no puede asumirse ningún permiso de uso comercial ni de redistribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y se creó y actualizó el mismo día, lo que implica ausencia de validación externa.
- La brecha por disciplina es notable: biología (78,9%, 15/19) queda muy por debajo de física y química, lo que sugiere un posible sesgo de dominio en el sistema evaluado.
- El número de ítems de biología es pequeño (19), de modo que la cifra tiene un intervalo de confianza amplio y su comparación con otros resultados debe hacerse con cautela.
- La cadena "B20" y la etiqueta "genesis-3-2-1" no se explican en la documentación; no es posible deducir procedencia, método ni base del modelo.
- La mencionada ejecución en un portátil de 700 USD con coste de API de 0,00 USD no es verificable a partir de los archivos publicados.
- No hay información sobre idiomas, sesgos sociales, riesgos de alucinación ni comportamiento fuera del benchmark evaluado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SloflyTodd/genesis-3-2-1-gpqa-diamond
- Dataset del benchmark mencionado en la model card: `Idavidrein/gpqa` (tarea `diamond`)
- Metadatos de evaluación referenciados en la model card: `.eval_results/gpqa_diamond.yaml` dentro del propio repositorio
- No se han encontrado otros enlaces (papers, blogs, repositorios de código o demos) en la información disponible.
