# taiger7196/Skydiver-V1

## Resumen

Skydiver-V1 es el primer modelo de decisión publicado por el usuario taiger7196 bajo la familia Skydiver, presentado como una alternativa local a los agentes de uso de computadora basados en la nube. El modelo se distribuye con 1.728.801.536 parámetros en pesos safetensors y un repositorio de 3,5 GB, y se anuncia como un modelo ligero destinado a ejecutarse íntegramente en hardware de consumo, evitando cuotas de uso y procesamiento remoto.

La model card lo etiqueta como un modelo de decisión orientado a asistencia de escritorio en tiempo real, enrutado supervisado de tareas, selección de acciones sobre interfaces de usuario y flujos de trabajo locales. Entre las capacidades declaradas figuran agentes, computer-use, guardrails, vision-grounding, audio-vad y depth-estimation, aunque el pipeline declarado en el Hub es depth-estimation y no se detallan los componentes concretos de cada capacidad.

Su relevancia actual reside en la propuesta de un agente de uso de computadora ejecutable en local con latencia baja y privacidad total, un nicho donde las alternativas comerciales dependen de API remotas. No obstante, la información publicada es muy escasa y la propia model card advierte de que el software no está terminado.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tags del Hub: lfm3, custom_code) |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (con custom_code) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura más allá de las etiquetas del Hub, que incluyen `lfm3` y `custom_code`, lo que sugiere una base de la familia LFM 3 de Liquid AI con código personalizado requerido para la carga. Los metadatos del Hub indican que es un fine-tune del modelo `taiger7196/Skydiver-V1-Base`. No se aportan datos sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO u otras) ni innovaciones técnicas concretas.

El pipeline declarado es depth-estimation, lo que apunta a que el checkpoint expuesto está orientado a estimación de profundidad, aunque las etiquetas hablan también de visión, audio y agentes. La model card no aclara cómo se combinan estas capacidades ni si el modelo base soporta todas ellas de forma nativa. Tampoco se documenta el mecanismo de decisión ni el formato de las acciones que emite el modelo.

## Capacidades

- Generación de decisiones y selección de acciones sobre interfaces de usuario (UI/action selection), según la model card.
- Asistencia de escritorio en tiempo real y enrutado supervisado de tareas locales.
- Guardrails: la model card menciona explícitamente este tag, aunque no detalla su implementación.
- Vision-grounding: localización de elementos visuales, declarado en las etiquetas.
- Audio VAD (detección de actividad de voz), declarado en las etiquetas.
- Estimación de profundidad (depth-estimation), pipeline declarado en el Hub.
- Capacidades de agente y computer-use, según las etiquetas del Hub.
- Soporte de tool calling / function calling: no disponible en la información publicada.
- Razonamiento multi-paso: no disponible en la información publicada.
- Capacidades multilingües: no disponibles; no se indica ningún idioma.

## Casos de uso

- Asistencia de escritorio supervisada: el modelo, según la model card, está pensado para asistir en tiempo real sobre el escritorio del usuario; encaja en escenarios donde el usuario confirma cada acción propuesta y el modelo elige el siguiente paso.
- Enrutado de tareas en flujos locales: podría clasificar peticiones y dirigirlas a la herramienta o script adecuado, siempre con supervisión humana, dado su enfoque en "supervised task routing".
- Automatización de interacción con interfaces: con la capacidad de vision-grounding declarada, se usaría para localizar controles en pantalla y proponer clics o entradas de texto en entornos controlados.
- Procesado local con privacidad: al ejecutarse íntegramente en el dispositivo, encaja en escenarios con datos sensibles donde no se admite el envío a la nube, como gestión documental interna.
- Detección de actividad de voz en aplicaciones de escritorio: el tag audio-vad permitiría activar el asistente solo cuando haya habla, reduciendo consumo en dispositivos de consumo.
- Estimación de profundidad en aplicaciones de visión: el pipeline depth-estimation declarado permitiría generar mapas de profundidad en pipelines locales de imagen, aunque no se documenta su precisión.
- Filtrado y salvaguardas en agentes locales: el tag guardrails sugiere su uso como capa de validación antes de ejecutar acciones propuestas por otro sistema, siempre con confirmación humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 1.728.801.536 parámetros, en fp16 se situaría en torno a 3,5 GB solo de pesos; en int8 rondaría 1,8 GB y en int4 unos 1 GB. No hay datos oficiales de cuantizaciones soportadas.
- GPU recomendadas: no disponible; la model card solo indica "everyday consumer hardware" sin especificar modelos.
- GPU de consumo: por tamaño de parámetros cabría previsiblemente en GPUs de consumo con 8 GB o más (por ejemplo RTX 3060 Ti, RTX 4060, RTX 4070), pero no está confirmado por el autor.
- Opciones de despliegue: no disponible; el tag custom_code implica que se requiere código personalizado para cargar el modelo, y no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Skydiver-V1 | 1.728.801.536 | no disponible | sin benchmarks publicados | no disponible | Hugging Face (115 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para identificar alternativas comparables con datos verificables en la información proporcionada.

## Limitaciones y advertencias

- La model card advierte explícitamente de que el software no está listo ("The Software isn't ready"), por lo que no es apto para producción.
- Uso fuera de alcance declarado: acciones de alto riesgo no supervisadas, como transacciones financieras u operaciones destructivas de archivos, sin confirmación humana.
- Licencia no disponible: no se puede determinar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier despliegue.
- Idiomas no disponibles: se desconoce el soporte multilingüe, incluido el castellano.
- Longitud de contexto no disponible: no se puede planificar el uso en conversaciones o documentos largos.
- Riesgo de alucinación: no evaluado; no hay benchmarks ni evaluación de fiabilidad.
- Sesgos conocidos: no documentados.
- El repositorio tiene 115 descargas y 1 like, y el modelo se creó el 29 de diciembre de 2026: es un lanzamiento muy reciente y con poca validación comunitaria.
- El tag custom_code obliga a ejecutar código remoto del repositorio; debe revisarse antes de cargarlo en entornos de producción.
- La discrepancia entre el pipeline declarado (depth-estimation) y las capacidades anunciadas (agentes, audio, visión) no está resuelta en la documentación.

## Enlaces

- Hugging Face: https://huggingface.co/taiger7196/Skydiver-V1
- Modelo base: https://huggingface.co/taiger7196/Skydiver-V1-Base
- Paper, blog, repositorio y demo: no disponibles en la información proporcionada.
