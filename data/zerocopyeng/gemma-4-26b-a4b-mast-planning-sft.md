# zerocopyeng/gemma-4-26b-a4b-mast-planning-sft

## Resumen

Gemma 4 26B-A4B mast planning SFT es un ajuste fino supervisado del modelo multimodal `google/gemma-4-26B-A4B-it` de Google, desarrollado por el usuario zerocopyeng (equipo liderado por @RaulMalik) para la competición White Circle Halo, pista `ft-gemma`. El modelo está especializado en la planificación de emplazamientos de antenas 5G sobre un campus universitario renderizado con trazado de rayos: recibe un briefing de planificación, prueba disposiciones mediante una herramienta `simulate` (hasta seis ejecuciones) y entrega una propuesta final con una herramienta `submit`.

Se trata de un modelo intermedio dentro de un pipeline de entrenamiento en dos etapas: este checkpoint incorpora únicamente el adaptador LoRA del estadio supervisado (SFT), y sirve como punto de partida para la etapa posterior de GRPO. El modelo final reportado por el autor es `zerocopyeng/gemma-4-26b-a4b-mast-planning`, no este.

Con 25.805.936.206 parámetros totales (arquitectura MoE con aproximadamente 4.000 millones de parámetros activos, según la nomenclatura A4B del nombre), el modelo hereda las capacidades multimodales imagen-texto del Gemma 4 base y añade comportamiento de uso de herramientas específico del dominio de telecomunicaciones. Su relevancia radica en demostrar cómo un ajuste SFT ligero (LoRA de rango 64 durante una sola época) puede mejorar sustancialmente una tarea de planificación con herramientas, aunque con costes medibles en el cumplimiento de restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4), multimodal imagen-texto |
| Parametros totales | 25.805.936.206 |
| Parametros activos | Aproximadamente 4.000 millones (designación A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors |
| Modelo base | google/gemma-4-26B-A4B-it (commit 4d7ae4984b7db7de8f8457170b3f1a419ee76d52) |
| Pipeline | text-generation (con soporte image-text-to-text) |
| Tamano del repositorio | 51,6 GB |
| Fecha de creacion | 2026-12-03 |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, un transformer de mezcla de expertos (MoE) multimodal que procesa entradas de imagen y texto. Sobre esa base se entrenó un adaptador LoRA de rango 64 aplicado a las proyecciones de atención, durante una sola época (733 pasos) sobre las 16.000 filas del dataset `zerocopyeng/mast-planning-teacher-episodes`, con el razonamiento desactivado. Posteriormente, el adaptador se fusionó en los pesos base mediante el script `merge_peft_adapters.py --streaming` de la herramienta Halo.

El dataset de entrenamiento consiste en episodios generados por un profesor (teacher) que nunca incumple restricciones de cliente, lo que explica una de las limitaciones observadas: el modelo supervisado no aprende el coste de violar restricciones porque ninguno de los ejemplos de entrenamiento las viola. La etapa GRPO posterior, que parte de este checkpoint, está diseñada para corregir ese comportamiento. El adaptador aislado está disponible como `route1/1-sft` en el repositorio de etapas del autor.

## Capacidades

- Planificación de disposiciones de antenas 5G sobre un campus renderizado con trazado de rayos, a partir de un briefing de planificación.
- Uso de herramientas (tool calling): invoca `simulate` para evaluar disposiciones candidatas (hasta seis ejecuciones) y `submit` para entregar la propuesta final.
- Razonamiento multi-paso orientado a agentes: iteración entre simulación y refinamiento de la disposición.
- Procesamiento multimodal imagen-texto heredado del modelo base Gemma 4.
- Generación de texto conversacional.
- Modo de razonamiento desactivable (la evaluación se realiza con reasoning off).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Planificación de redes 5G en entornos controlados: el modelo recibe un briefing con requisitos de cobertura y restricciones de cliente, prueba disposiciones con la herramienta `simulate` y entrega la mejor propuesta con `submit`, aprovechando su entrenamiento específico en este dominio.
- Evaluación de estrategias de tool use en agentes: sirve como caso de estudio de cómo un SFT ligero modifica el comportamiento de un modelo base en tareas de planificación con herramientas, útil para investigadores que estudian el ajuste de agentes.
- Generación de datos sintéticos de planificación: al ser un checkpoint intermedio, puede emplearse para producir trayectorias de planificación que alimenten etapas posteriores de entrenamiento o evaluación.
- Prototipado de asistentes de ingeniería de radiofrecuencia: el modelo puede integrarse en un pipeline que reciba parámetros de emplazamiento y devuelva configuraciones candidatas para revisión humana.
- Investigación en alineación y cumplimiento de restricciones: dado que el modelo supervisado incumple restricciones el doble de a menudo que el base, es un banco de pruebas para técnicas de RL (GRPO) que penalicen violaciones.
- Docencia y demostraciones de pipelines de ajuste: el repositorio de etapas y el adaptador aislado permiten reproducir el proceso SFT paso a paso en entornos académicos.
- Integración en flujos de simulación con vLLM: el autor indica servirlo con vLLM usando los parsers `gemma4` de tool-call y razonamiento y la plantilla de chat del repositorio.

## Benchmarks y rendimiento

Puntuación normalizada de plan (0 = plan aleatorio, 1 = búsqueda de referencia). Cada cifra corresponde a una evaluación de 600 episodios (200 escenarios, 3 episodios cada uno), con razonamiento desactivado, temperatura 1.0, seis ejecuciones del simulador y restricciones aplicadas.

| Modelo | Held-out | Sitios nuevos | Incumple una restriccion |
|---|---|---|---|
| google/gemma-4-26B-A4B-it | 0,582 ± 0,010 | 0,576 ± 0,010 | 2,5% / 2,2% |
| Este modelo (SFT) | 0,755 ± 0,008 | 0,743 ± 0,009 | 5,0% / 5,2% |

El modelo supervisado mejora la puntuación de plan en aproximadamente 0,17 puntos absolutos respecto al base, pero duplica la tasa de incumplimiento de restricciones de cliente. El autor atribuye este efecto a que el profesor del dataset nunca viola restricciones, por lo que el SFT no aprende su coste; la etapa GRPO posterior corrige la mayor parte de estas violaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 25.800 millones de parámetros totales y arquitectura MoE, los requisitos dependen de la cuantización y del número de expertos activos. El repositorio ocupa 51,6 GB en safetensors (precisión completa o bf16).
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, se requiere al menos una GPU con 80 GB de VRAM (A100, H100) para pesos sin cuantizar; no se confirma compatibilidad con GPU de consumo.
- Cabe en GPU de consumo: no disponible; el tamaño del repositorio (51,6 GB) sugiere que no cabe en GPU de consumo sin cuantización agresiva, pero no se aportan datos.
- Opciones de despliegue: vLLM, con los parsers `gemma4` de tool-call y razonamiento y la plantilla de chat del repositorio; ejecución con razonamiento desactivado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia |
|---|---|---|---|---|
| Este modelo (SFT) | 25,8B totales / ~4B activos | no disponible | 0,755 held-out; 5,0% violaciones | Apache 2.0 |
| google/gemma-4-26B-A4B-it | 25,8B totales / ~4B activos | no disponible | 0,582 held-out; 2,5% violaciones | Apache 2.0 |
| zerocopyeng/gemma-4-26b-a4b-mast-planning (GRPO) | 25,8B totales / ~4B activos | no disponible | no disponible en esta ficha | Apache 2.0 |

La comparativa se limita a los modelos del mismo pipeline de entrenamiento, ya que no se dispone de datos de benchmarks frente a otros modelos de planificación o de telecomunicaciones.

## Limitaciones y advertencias

- Modelo intermedio: no es el checkpoint final; el autor remite a `zerocopyeng/gemma-4-26b-a4b-mast-planning` para el modelo reportado tras GRPO.
- Duplica la tasa de incumplimiento de restricciones de cliente respecto al base (5,0% frente a 2,5% en held-out), un riesgo relevante para uso en producción sin la etapa GRPO.
- El SFT se realizó con razonamiento desactivado; no se documenta el comportamiento con el modo de razonamiento activado.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado en la información disponible; el dominio de planificación con simulación reduce parcialmente el riesgo al validar propuestas con la herramienta `simulate`.
- Idiomas soportados: no disponibles; el modelo se entrenó sobre un dataset específico de dominio y no se documenta cobertura multilingüe.
- Licencia Apache 2.0 con enlace a la licencia de Gemma 4 de Google; conviene revisar los términos de uso comercial de Gemma 4 antes de desplegar en producción.
- El modelo está especializado en un campus universitario concreto con trazado de rayos; su generalización a otros entornos no está validada.
- Solo se registran 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zerocopyeng/gemma-4-26b-a4b-mast-planning-sft
- Modelo final (GRPO): https://huggingface.co/zerocopyeng/gemma-4-26b-a4b-mast-planning
- Repositorio de etapas (adaptador `route1/1-sft`): https://huggingface.co/zerocopyeng/gemma-4-26b-a4b-mast-planning-stages
- Dataset de episodios del profesor: https://huggingface.co/datasets/zerocopyeng/mast-planning-teacher-episodes
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio de la competición (herramientas, system prompt, comando de evaluación): https://github.com/RaulMalik/halo
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
