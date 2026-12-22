# trymirai/Muse-Glimmer-1.5-30B-S

## Resumen

Muse-Glimmer-1.5-30B-S es una cuantización de 2 bits del modelo base meta-models/Muse-Glimmer-1.5-30B desarrollada por trymirai (Mirai Labs). El paquete reduce los pesos del modelo original de 30.000 millones de parámetros a aproximadamente 8,71 GB, lo que permite ejecutar inferencia local en Apple silicon con macOS 27 o posterior mediante la CLI de Mirai, construida sobre la librería uzu.

La cuantización emplea trellis-coded quantization con tail-biting (estilo QTIP), rotaciones de Hadamard de 128x128 para mitigar valores atípicos y una combinación de cuantización post-entrenamiento con destilación consciente de cuantización. Según la model card, mantiene un 91,8 % de acuerdo top-1 y una divergencia KL de 0,0696 frente al modelo en BF16 en la evaluación romakl de 20 conversaciones.

Es relevante porque demuestra que un modelo de 30B puede caber en memoria unificada de equipos Apple con un impacto medido y pequeño en calidad, y porque conserva el rendimiento en tareas de agentes (88 % en Terminal-Bench 2.1 y 98 % en DABstep). Esta variante es solo de texto: no incluye el codificador de visión del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base; cuantización trellis-coded QTIP-style con rotaciones de Hadamard) |
| Parámetros totales | 2.963.774.608 (metadatos del Hub); el modelo base declara 30B en su nombre |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 2-bit (trellis-coded con tail-biting); cabeza de salida y embeddings más frecuentes en 4-bit; resto de embeddings en celosía D4 de 2 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería uzu) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base (tipo de transformer, número de capas, atención, etc.); esa información remite a la model card de meta-models/Muse-Glimmer-1.5-30B. Lo que sí se documenta es el método de cuantización: Mirai Small 2.0 usa una cuantización trellis-coded con tail-biting, donde los estados inicial y final del trellis coinciden para no gastar bits en el estado inicial, y los bits asignados a cada grupo de capas se eligen a partir de la KL medida. Se aplican rotaciones de Hadamard aleatorias sobre bloques de 128x128 para reducir valores atípicos en los pesos.

La cabeza de salida y los embeddings de tokens más frecuentes se almacenan como enteros de 4 bits, mientras que el resto de embeddings usan una celosía D4 de 2 bits. El checkpoint se preparó con cuantización post-entrenamiento seguida de destilación consciente de cuantización. El resultado pesa 8,71 GB y se evalúa con la métrica romakl (20 conversaciones), obteniendo 0,0696 de KL y 91,8 % de acuerdo top-1 frente al BF16.

## Capacidades

- Generación de texto (pipeline text-generation); esta variante es solo texto y no incluye el codificador de visión.
- Razonamiento y tareas de agentes: la model card reporta 88 % en Terminal-Bench 2.1 (34 tareas) y 98 % en DABstep (38 tareas), con tres ejecuciones por tarea.
- Ejecución local en Apple silicon mediante la CLI de Mirai (Homebrew cask) sobre macOS 27 o posterior.
- Compatibilidad con la librería uzu, también disponible para compilar desde código fuente.
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en portátiles y equipos Apple con memoria unificada: el checkpoint de 8,71 GB cabe en configuraciones de 16 GB o más, permitiendo ejecutar un modelo de clase 30B sin GPU dedicada mediante `mirai --model trymirai/Muse-Glimmer-1.5-30B-S`.
- Automatización de tareas de terminal y agentes de línea de comandos: el 88 % en Terminal-Bench 2.1 sugiere que la cuantización conserva la capacidad de resolver tareas multi-paso con herramientas, adecuada para asistentes de shell y scripts automatizados.
- Análisis de datos y tareas de razonamiento estructurado: el 98 % en DABstep (38 tareas) respalda su uso en flujos de análisis de datos donde se requiere seguir instrucciones y manejar entradas estructuradas.
- Desarrollo y depuración de pipelines de cuantización: al publicar método, métricas KL y comparativas con BF16, sirve como referencia para investigadores que evalúan trellis-coded quantization y rotaciones de Hadamard.
- Prototipado de aplicaciones de texto sin conexión: al ser solo texto y con licencia Apache 2.0, es adecuado para entornos con requisitos de privacidad donde no se puede enviar datos a la nube.
- Evaluación comparativa de calidad bajo cuantización: permite medir en producción la degradación real (KL 0,0696, 91,8 % top-1) frente al modelo original en BF16 antes de adoptar la versión cuantizada.

## Benchmarks y rendimiento

| Evaluación | Muse-Glimmer-1.5-30B-S (2-bit) | Muse-Glimmer-1.5-30B (BF16) |
|---|---|---|
| KL (romakl, 20 conversaciones) | 0,0696 | referencia |
| Acuerdo top-1 vs BF16 | 91,8 % | — |
| Terminal-Bench 2.1 (34 tareas, 3 ejecuciones) | 88 % | 87 % |
| DABstep (38 tareas, 3 ejecuciones) | 98 % | 98 % |
| Tamaño de pesos | 8,71 GB | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 8,71 GB de pesos; con overhead de ejecución se recomienda al menos 12-16 GB de memoria unificada en Apple silicon.
- GPU recomendadas: el paquete está orientado a Apple silicon con macOS 27 o posterior; no se documentan requisitos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada suficiente; no hay datos para GPUs de consumo NVIDIA.
- Opciones de despliegue: CLI de Mirai (Homebrew cask `mirai`), librería uzu (compilable desde el repositorio github.com/trymirai/uzu). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-S (esta ficha) | 2.963.774.608 en metadatos; base de 30B | no disponible | KL 0,0696; 91,8 % top-1; 88 % Terminal-Bench 2.1; 98 % DABstep | Apache 2.0 | Hugging Face, CLI Mirai |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | 30B (según nombre) | no disponible | 87 % Terminal-Bench 2.1; 98 % DABstep | Apache 2.0 (enlazada en la model card) | Hugging Face |
| Otras cuantizaciones de 2 bits de modelos de 30B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Esta variante es solo texto: el codificador de visión del modelo original no está incluido, por lo que no admite tareas multimodal.
- La cuantización de 2 bits introduce degradación medible: 0,0696 de KL y 91,8 % de acuerdo top-1 frente al BF16, lo que implica diferencias en aproximadamente el 8 % de las predicciones top-1.
- Los metadatos del Hub indican 2.963.774.608 parámetros de pesos, frente a los 30B del nombre del modelo base; conviene verificar la configuración real antes de asumir capacidades de un modelo de 30B.
- No se documentan idiomas soportados, longitud de contexto ni sesgos conocidos; deben consultarse en la model card del modelo base.
- El despliegue documentado se limita a Apple silicon con macOS 27 o posterior y la CLI de Mirai; no hay soporte documentado para otros backends.
- La licencia Apache 2.0 permite uso comercial, pero el enlace de licencia apunta al repositorio del modelo base; conviene revisar los términos del modelo original.
- Riesgo de alucinación: no evaluado en la información disponible; aplican las advertencias generales del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trymirai/Muse-Glimmer-1.5-30B-S
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Model card del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/README.md
- Licencia del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/LICENSE
- Repositorio de uzu: https://github.com/trymirai/uzu
- Instrucciones de desarrollo de uzu: https://github.com/trymirai/uzu#development
- Blog de cuantización de Mirai: https://trymirai.com/blog/quantization
