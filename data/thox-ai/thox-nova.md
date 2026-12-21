# Thox-ai/Thox-Nova

## Resumen

Thox-Nova es una configuración de persona ("digital human") publicada por Thox-ai sobre los pesos de Qwen/Qwen3-8B. No se trata de un modelo entrenado desde cero ni de un fine-tuning con nuevos pesos: el repositorio contiene el empaquetado (Modelfile, manifiesto y un Knowledge Pack v0.1) que superpone un perfil de sistema y un conjunto de conocimiento a los pesos upstream de Qwen3-8B, que según la model card son byte-idénticos al modelo base. La persona se llama Nova y está orientada a tareas de programación, pruebas y release engineering.

Su relevancia práctica es acotada pero clara: ofrece un artefacto listo para ejecutar en local vía Ollama (etiqueta `Thox-ai/thox-nova:latest`, cuantización Q4_K_M de 5,23 GB) con un contexto declarado de 32.768 tokens y un consumo medido de 10.028 MB de RAM pico en placas Allwinner A733 con 12 GB. Está pensado para despliegue on-device y "local-first", no para servidores de alta concurrencia.

La model card advierte explícitamente de que las métricas publicadas corresponden a los pesos compartidos, medidas una sola vez, y de que la sección de descripción heredada de una versión anterior de la ficha no fue re-medida para esta página.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-8B; detalles de capas y atención no disponibles en la información proporcionada) |
| Parametros totales | 8B (según el modelo base Qwen/Qwen3-8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (configuración declarada para dispositivos THOX) |
| Tipos de cuantizacion | Q4_K_M (GGUF); no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp y Ollama); el repositorio de Hugging Face contiene solo el empaquetado, no los pesos |

## Arquitectura y entrenamiento

Thox-Nova no introduce cambios en la arquitectura: reutiliza los pesos de Qwen/Qwen3-8B, un transformer denso de 8.000 millones de parámetros. La model card es explícita al indicar que Thox-ai no entrenó estos pesos y que son byte-idénticos al base fijado. El valor añadido del repositorio es la capa de configuración: un Modelfile, un manifiesto y un Knowledge Pack v0.1 que definen el prompt de sistema, los ajustes de generación y las entradas de conocimiento con las que la persona debe fundamentar sus respuestas sobre hechos de THOX.

No se dispone de información sobre el dataset de entrenamiento de Qwen3-8B en la documentación proporcionada, ni sobre procesos de RLHF o DPO aplicados. La evaluación publicada se ejecutó con el modelo de Ollama, 150 ítems por conjunto, `ollama 0.40.17`, modo de razonamiento activado (etiquetas think), semilla por ítem y un prompt de sistema plano que sustituye al prompt de persona de la página, de modo que las cifras miden los pesos, la plantilla y los ajustes, no el efecto del perfil de persona.

## Capacidades

- Generación de texto en inglés con razonamiento explícito mediante etiquetas think.
- Razonamiento matemático: resolución de problemas de aritmética y matemáticas de nivel escolar y preuniversitario (GSM8K, MATH niveles 1-4).
- Razonamiento de sentido común y científico básico (ARC-Challenge).
- Llamada a funciones (tool calling) en formato nativo, con capacidad declarada de abstenerse de llamar a herramientas cuando ninguna aplica.
- Especialización de persona en programación, pruebas y release engineering, según el perfil de Nova.
- Fundamentación de hechos de THOX en las entradas del Knowledge Pack cuando se le proporcionan.
- Declive explícito a confirmar estado de sistemas en vivo que no puede observar.
- Capacidades multilingües: limitadas al inglés según el campo `language` de la ficha.
- No se documentan capacidades de visión, audio ni modo de agente multi-paso autónomo.

## Casos de uso

- Asistente de programación en local: el modelo puede ejecutarse en una placa Allwinner A733 con 12 GB de RAM vía Ollama y atender consultas de código, generación de pruebas y tareas de build sin salida a la nube, gracias a su cuantización Q4_K_M de 5,23 GB y a un contexto de 32.768 tokens.
- Automatización de release engineering: el perfil de persona está orientado a build y release, por lo que encaja en flujos de generación de notas de versión, revisión de cambios y comprobaciones de pipeline ejecutados en la máquina del desarrollador.
- Integración con herramientas mediante function calling: con un 100% de llamadas nativas emitidas en 146 prompts retenidos, es adecuado para asistentes que deban invocar funciones de un IDE o de un sistema de tickets, aunque la exactitud del 52,7% obliga a validar los argumentos antes de ejecutarlos.
- Asistente de conocimiento corporativo acotado: el Knowledge Pack permite responder preguntas sobre hechos de THOX fundamentadas en entradas suministradas, y el modelo declina confirmar estado en vivo, lo que reduce el riesgo de afirmaciones sobre sistemas que no puede ver.
- Tutoría de matemáticas de nivel escolar: con un 89,3% en GSM8K y un 73,3% en MATH niveles 1-4, puede usarse para explicar y comprobar ejercicios en entornos educativos sin conexión.
- Evaluación comparativa de configuraciones de persona: al compartir pesos con `Thox-ai/thoxmeshgroup-federated-8b`, permite estudiar el efecto de distintos prompts de sistema y Knowledge Packs manteniendo los pesos constantes.
- Prototipado de asistentes on-device: útil como banco de pruebas para medir latencia y consumo de memoria en hardware embebido antes de comprometerse con un despliegue mayor.

## Benchmarks y rendimiento

Evaluación estándar de THOX ejecutada el 2026-12-03 sobre el modelo publicado en Ollama, 150 ítems por conjunto, semilla por ítem y modo de razonamiento activado.

| Test | Base Qwen3-8B | Thox-Nova |
|---|---|---|
| GSM8K (exactitud) | no medido | 89,3% |
| MATH niveles 1-4 (exactitud) | no medido | 73,3% |
| ARC-Challenge (exactitud) | no medido | 92,7% |
| Tool calls: llamada nativa emitida | no medido | 100,0% |
| Tool calls: coincidencia exacta | no medido | 52,7% |
| Sin llamada cuando ninguna herramienta aplica | no medido | 100,0% |
| Tokens medianos de respuesta en GSM8K | no medido | 1.032 |
| Tokens medianos de respuesta en MATH | no medido | 1.826 |
| Tokens medianos de respuesta en ARC | no medido | 525 |

La propia model card advierte de que los conjuntos son pequeños (margen de ±4 puntos con 150 ítems y ±7 con 50), medidos en un único PC, por lo que diferencias cercanas deben interpretarse como empates. El rendimiento declarado en la ficha anterior es de 8,91 tok/s en generación de texto largo medido en CPU el 2026-10-31, con una huella de 6,68 GB.

## Requisitos de hardware

- VRAM/RAM estimada: 10.028 MB de RAM pico medidos con Q4_K_M y contexto de 32.768 tokens; el fichero GGUF ocupa 5,23 GB.
- GPU recomendadas: no se especifican GPU en la documentación; el despliegue documentado es sobre CPU en placas Allwinner A733 con 12 GB de RAM (dispositivos ThoxMini y ThoxClip).
- Cabe en GPU de consumo: no hay datos medidos; por tamaño de fichero (5,23 GB en Q4_K_M) sería viable en tarjetas con 8 GB o más de VRAM, pero esta afirmación no está respaldada por mediciones publicadas.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thox-nova`), llama.cpp y GGUF; no se documentan despliegues con vLLM ni TGI.
- Latencia y throughput: 8,91 tok/s en texto largo medido en CPU (2026-10-31); no hay cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thox-Nova | 8B (Qwen3-8B) | 32.768 | GSM8K 89,3%; MATH L1-4 73,3%; ARC-C 92,7% | Apache-2.0 | Ollama; empaquetado en Hugging Face |
| Qwen/Qwen3-8B | 8B | no disponible en la información | no medido en la evaluación de THOX | Apache-2.0 | Hugging Face, Ollama |
| Thox-ai/thoxmeshgroup-federated-8b | 8B | no disponible | mismos pesos compartidos (mismo SHA256) | Apache-2.0 | Ollama |

La comparación principal es con Qwen3-8B: Thox-Nova reutiliza exactamente sus pesos y añade configuración de persona y Knowledge Pack, por lo que la diferencia de comportamiento proviene del prompt de sistema y no de un cambio en el modelo. Frente a `thoxmeshgroup-federated-8b`, la diferencia es únicamente el nombre, el prompt de sistema y los ajustes, ya que ambos sirven el mismo fichero.

## Limitaciones y advertencias

- No es un modelo entrenado: los pesos son los de Qwen3-8B sin modificar; cualquier mejora atribuida a la "persona" depende del prompt de sistema y del Knowledge Pack, no de aprendizaje adicional.
- Los benchmarks publicados provienen de una única ejecución con 150 ítems por conjunto y márgenes de ±4 puntos; no hay columna de comparación con el modelo base.
- La exactitud en argumentos de tool calling es del 52,7%, lo que desaconseja ejecutar funciones sin validación previa de parámetros.
- Solo inglés declarado; no hay evaluación multilingüe.
- Riesgo de alucinación inherente a un modelo de 8B: la model card indica que declina confirmar estado de sistemas en vivo, pero no hay medición de tasa de alucinación.
- Sesgos: no se documentan análisis de sesgo en la información proporcionada.
- Licencia Apache-2.0, permisiva para uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-8B y del Knowledge Pack v0.1.
- El repositorio de Hugging Face no contiene los pesos (tamaño de repo 0,0 GB); el artefacto ejecutable está en Ollama.
- Las afirmaciones de la sección heredada de la ficha anterior no fueron re-medidas y deben tratarse con cautela.
- 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/Thox-Nova
- Modelo en Ollama: https://ollama.com/Thox-ai/thox-nova
- Modelo relacionado (mismos pesos): https://ollama.com/Thox-ai/thoxmeshgroup-federated-8b
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Recursos gráficos de la model card: https://huggingface.co/Thox-ai/Thox-Nova/resolve/main/assets/thox-nova-badges.png, https://huggingface.co/Thox-ai/Thox-Nova/resolve/main/assets/thox-nova-stack.png, https://huggingface.co/Thox-ai/Thox-Nova/resolve/main/assets/devices.png, https://huggingface.co/Thox-ai/Thox-Nova/resolve/main/assets/thox-nova-accuracy.png, https://huggingface.co/Thox-ai/Thox-Nova/resolve/main/assets/thox-nova-tools.png, https://huggingface.co/Thox-ai/Thox-Nova/resolve/main/assets/thox-nova-tokens.png
