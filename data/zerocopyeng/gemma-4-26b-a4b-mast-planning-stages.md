# zerocopyeng/gemma-4-26b-a4b-mast-planning-stages

## Resumen

`zerocopyeng/gemma-4-26b-a4b-mast-planning-stages` es un repositorio de adaptadores LoRA (PEFT) construidos sobre el modelo base `google/gemma-4-26B-A4B-it`, orientados a la planificación de mástiles de telecomunicaciones. Lo publica el usuario `zerocopyeng` (equipo liderado por @RaulMalik) como parte de la competición White Circle Halo, en la pista `ft-gemma`, y reúne el adaptador guardado por cada ejecución de entrenamiento para permitir reproducir cada fila de resultados.

El repositorio no contiene un modelo completo, sino un conjunto de adaptadores de rango 64 aplicados sobre las proyecciones de atención del modelo de lenguaje, entrenados con Halo 1.3.0 y con el modo de razonamiento desactivado. La combinación de ajuste supervisado (SFT) con datos de profesor y optimización por política con recompensa (GRPO) eleva la puntuación normalizada de planificación desde 0,582 del modelo base hasta 0,831 en el mejor adaptador fusionado, lo que lo hace relevante como ejemplo reproducible de ajuste fino con RL para tareas de tool use en un dominio vertical.

El tamaño del repositorio es de 0,9 GB y la licencia declarada es Apache 2.0, con enlace a la licencia de Gemma 4 para el modelo base. El modelo base tiene 26B parámetros totales y 4B activos (arquitectura MoE), aunque el repositorio en sí solo almacena los pesos de los adaptadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE; rango 64 en las proyecciones de atencion del modelo de lenguaje |
| Parametros totales | No disponible para el adaptador; el modelo base `google/gemma-4-26B-A4B-it` tiene 26B |
| Parametros activos | 4B en el modelo base (MoE); no disponible para el adaptador |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 para el modelo base) |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |
| Libreria | peft |
| Tamano del repositorio | 0,9 GB |
| Modelo base | `google/gemma-4-26B-A4B-it` (revision `4d7ae4984b7db7de8f8457170b3f1a419ee76d52`) |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-04 |
| Ultima actualizacion | 2026-12-09 |

## Arquitectura y entrenamiento

El repositorio contiene adaptadores LoRA de rango 64 aplicados sobre las proyecciones de atención del modelo de lenguaje de `google/gemma-4-26B-A4B-it`. Cada adaptador se entrenó con Halo 1.3.0 con el razonamiento desactivado y se guardó por separado para que cada ejecución pueda reconstruirse. El proceso de entrenamiento combina dos fases: primero un ajuste supervisado (SFT) con filas generadas por un profesor (16.000 filas y 733 pasos en `route1`, 40.000 filas y 1.292 pasos en `route2`), y después pasos de GRPO (24, 36 o 200 pasos según la variante) sobre el modelo base con los adaptadores previos fusionados.

El repositorio documenta también un experimento de restricciones: `restrictions/whitecircle-24` aplica GRPO con las comprobaciones de reglas del cliente activas, mientras que `restrictions/unchecked-24` y `restrictions/unchecked-24-then-24` las desactivan. La evaluación usa 600 episodios por partición (200 escenarios, 3 episodios cada uno, temperatura 1,0, seis ejecuciones de simulador y restricciones aplicadas) y reporta una puntuación normalizada de plan donde 0 es un plan aleatorio y 1 es la búsqueda de referencia del autor. El modelo base obtiene 0,582 y 0,576 en las dos particiones.

## Capacidades

- Planificación de mástiles de telecomunicaciones en un entorno simulado con restricciones del cliente.
- Tool use y function calling en el dominio de la competición (etiquetas `tool-use` y `telecommunications`).
- Razonamiento multi-paso mediante GRPO, entrenado con razonamiento desactivado en la generación.
- Ajuste fino reproducible por etapas: cada adaptador documenta la ejecución, los datos y el modelo sobre el que se aplicó.
- Combinación de adaptadores mediante `ranplan.combine_adapters` para obtener un único adaptador fusionado.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión, audio u otras modalidades: no disponibles en la información proporcionada.

## Casos de uso

- Planificación de despliegues de mástiles en redes móviles: el adaptador se aplica sobre Gemma 4 26B-A4B para generar planes de emplazamiento que cumplen las restricciones del cliente, evaluados con la métrica normalizada de la competición (0,831 en el mejor adaptador frente a 0,582 del base).
- Automatización de propuestas técnicas para operadores: el modelo puede recibir un escenario con restricciones (cobertura, interferencias, normativa local) y producir un plan estructurado, integrándose en un flujo de tool use con las herramientas del simulador.
- Reproducción de experimentos de RL: los adaptadores por etapa (`1-sft`, `2-grpo-24`, `3-grpo-36`) permiten reconstruir cada fila de la tabla de resultados y comparar el efecto de cada fase de entrenamiento.
- Estudio de restricciones en agentes: las variantes `restrictions/whitecircle-24` y `restrictions/unchecked-24` permiten medir cuánto cambia la calidad del plan cuando un verificador externo comprueba las reglas del cliente (0,803 frente a 0,793 en held-out).
- Evaluación de robustez con semillas: `route1/2-grpo-24-seed1` repite el entrenamiento con semilla 1 para medir la varianza del proceso (0,797 frente a 0,813 en held-out).
- Integración en pipelines de planificación asistida: al ser un adaptador PEFT sobre un modelo MoE de 26B con 4B activos, puede servirse con vLLM o TGI cargando el base y aplicando el adaptador fusionado, siempre que el entorno de despliegue soporte el modelo base.
- Investigación en ajuste fino eficiente: el repositorio sirve como referencia de un flujo SFT + GRPO con LoRA de rango 64 en un dominio vertical de telecomunicaciones.

## Benchmarks y rendimiento

Puntuación normalizada de plan (0 = plan aleatorio, 1 = búsqueda de referencia), 600 episodios por partición, temperatura 1,0, restricciones aplicadas.

| Adaptador | Ejecución | Entrenado sobre | Held-out | Sitios nuevos |
|---|---|---|---|---|
| Modelo base | — | — | 0,582 | 0,576 |
| `route1/1-sft` | SFT, 16.000 filas, 733 pasos | base | 0,755 | 0,743 |
| `route1/2-grpo-24` | GRPO, 24 pasos | base + `route1/1-sft` | 0,813 | 0,792 |
| `route1/3-grpo-36` | GRPO, 36 pasos | base + `route1/1-sft` + `route1/2-grpo-24` | 0,831 | 0,819 |
| `route1/2-grpo-24-seed1` | GRPO, 24 pasos, semilla 1 | base + `route1/1-sft` | 0,797 | 0,781 |
| `route2/1-sft` | SFT, 40.000 filas, 1.292 pasos | base | 0,806 | 0,777 |
| `route2/2-grpo-36` | GRPO, 36 pasos | base + `route2/1-sft` | 0,831 | 0,810 |
| `restrictions/whitecircle-24` | GRPO, 24 pasos, con verificación | base + `route1/1-sft` | 0,803 | 0,784 |
| `restrictions/unchecked-24` | GRPO, 24 pasos, sin verificación | base + `route1/1-sft` | 0,793 | 0,788 |
| `restrictions/unchecked-24-then-24` | GRPO, 24 pasos adicionales | base + `route1/1-sft` + `unchecked-24` | 0,805 | no ejecutado |
| `from-base/grpo-200` | GRPO, 200 pasos | base | 0,700 | 0,717 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Al tratarse de un adaptador sobre un modelo base de 26B parámetros totales y 4B activos, el requisito real lo determina el modelo base, no el adaptador.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: no disponible; depende del modelo base y de la cuantización elegida.
- Opciones de despliegue: no se especifican en la model card. El repositorio usa la librería `peft` y el flujo de fusión de Halo (`scripts/after_training/merge_peft_adapters.py --streaming` y `python -m ranplan.combine_adapters`). Para servir el modelo fusionado habría que consultar la documentación de `google/gemma-4-26B-A4B-it`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zerocopyeng/gemma-4-26b-a4b-mast-planning-stages` (mejor adaptador) | Adaptador LoRA sobre base 26B (4B activos) | No disponible | 0,831 held-out / 0,819 sitios nuevos | Apache 2.0 | Hugging Face (0 descargas) |
| `google/gemma-4-26B-A4B-it` (base) | 26B totales, 4B activos | No disponible | 0,582 / 0,576 | Licencia Gemma 4 | Hugging Face |
| `zerocopyeng/gemma-4-26b-a4b-mast-planning` (modelo reportado) | Adaptador fusionado sobre base 26B | No disponible | No disponible en la información | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El repositorio contiene adaptadores LoRA, no un modelo completo: no puede usarse de forma autónoma sin cargar `google/gemma-4-26B-A4B-it` en la revisión indicada.
- Un adaptador entrenado sobre un modelo fusionado se aplica a ese modelo fusionado y no al base por separado; hay que respetar el orden de fusión documentado en la tabla.
- El dominio es muy específico (planificación de mástiles de telecomunicaciones); el rendimiento fuera de ese dominio no está evaluado.
- Las puntuaciones reportadas provienen de una evaluación propia del autor (600 episodios por partición, simulador y métrica de referencia propios), no de benchmarks estándar, por lo que no son directamente comparables con otros modelos.
- El modo de razonamiento está desactivado durante el entrenamiento; el comportamiento con razonamiento activado no está documentado.
- La licencia Apache 2.0 del adaptador convive con la licencia del modelo base Gemma 4, que debe respetarse en uso comercial.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en producción ni validación externa.
- Riesgo de alucinación, sesgos conocidos y limitaciones de idioma: no disponibles en la información proporcionada.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/zerocopyeng/gemma-4-26b-a4b-mast-planning-stages
- Modelo reportado: https://huggingface.co/zerocopyeng/gemma-4-26b-a4b-mast-planning
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio de código de la competición: https://github.com/RaulMalik/halo
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
