# oneiron-dev/afterglow-night-adapters

## Resumen

Afterglow night adapters es una colección de cuatro adaptadores LoRA (en formato GGUF) publicados por oneiron-dev para el modelo base Muse Glimmer 30B, desarrollado por meta-models. No se trata de un modelo independiente, sino de artefactos de ajuste fino que materializan el resultado de un experimento de aprendizaje continuo denominado "Muse Glimmer Afterglow", presentado en el hackathon Meta AI Developer Hackathon (26 de octubre a 5 de noviembre de 2026). Cada adaptador corresponde a la "noche de registro" de una de cuatro personas sintéticas al finalizar el evento.

El problema que aborda es el de la personalización persistente sin reentrenamiento completo: el modelo base anota información durante el día y, por la noche, entrena un adaptador LoRA pequeño sobre esas notas. Un adaptador solo se conserva si supera comprobaciones de honestidad y de olvido contra el modelo base sin adaptar; en caso contrario, se revierte. Este mecanismo de validación es la aportación metodológica central del proyecto.

Los adaptadores tienen 95.846.400 parámetros cada uno (unos 191,7 MB por fichero GGUF) y se sirven sobre la cuantización Q4_K_M del modelo base de 30B mediante llama.cpp. La relevancia actual reside en que demuestra un flujo de aprendizaje continuo viable en una única RTX 4090, con criterios cuantitativos de aceptación y reversión, algo poco habitual en adaptadores publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA en entrenamiento) sobre Muse Glimmer 30B; pesos en GGUF |
| Parametros totales | 95.846.400 (por adaptador) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configuración de servicio indicada con `-c 32768`) |
| Tipos de cuantizacion | Adaptadores en GGUF; el base se sirve en Q4_K_M (17 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptadores y base) |

## Arquitectura y entrenamiento

El modelo base es Muse Glimmer 30B, servido con llama.cpp v0.7.0 (commit `620d2225`) sobre la cuantización `Muse-Glimmer-30B-KQuant-17GB-Q4_K_M.gguf` del repositorio `meta-models/Muse-Glimmer-30B-GGUF` (commit `70bf1b61`). Los adaptadores son LoRA de rango bajo entrenados mediante QLoRA con la librería de Unsloth (la model card se interrumpe en ese punto). El pipeline de datos consta de tres piezas: `night/build_train.py` genera filas de preguntas y respuestas a partir de las notas del día reescritas por el propio Glimmer (12 filas por hecho por defecto), añade preguntas generales respondidas por el modelo base para evitar deriva y filas de destilación de contexto; `night/leak_check.py` descarta cualquier fila que solape con preguntas reservadas para evaluación; `night/run_night.py` ejecuta el entrenamiento. A modo de ejemplo, la noche 9 de Ines Varga contenía 2.019 filas, 375 de ellas de destilación de contexto.

La innovación técnica destacable no está en la arquitectura del adaptador sino en el protocolo de aceptación: cada noche se evalúa contra el modelo base con las mismas notas y en la misma ejecución de servidor, y solo se conserva si la variación de honestidad (aciertos menos fallos sobre 200 preguntas generales, con intervalo del 95 %) no cae más de 5 puntos y si supera además las comprobaciones de no olvidar lo que el base sabía, de responder "no está en tus notas" ante información nunca proporcionada y de seguir invocando sus herramientas. En el rango de noches 4 a 11, 12 de 40 actualizaciones pasaron el filtro; el resto se revirtieron.

## Capacidades

- Generación de texto y respuesta a preguntas sobre notas personales del usuario, con y sin las notas incluidas en el prompt.
- Memorización controlada de hechos concretos mediante adaptador: cada adaptador incorpora los hechos de una persona sintética concreta.
- Aprendizaje continuo por noches con reversión automática ante degradación de honestidad o de conocimiento general.
- Tool calling: el protocolo de aceptación verifica explícitamente que el adaptador sigue invocando sus herramientas tras el ajuste.
- Modo de servicio multi-adaptador: carga simultánea de varios adaptadores a escala 0 y selección por petición mediante el campo `lora` en `/v1/chat/completions`.
- Comportamiento de abstención: responde "no está en tus notas" ante hechos que el usuario nunca declaró.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento o visión: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes personales con memoria persistente: el adaptador fija hechos del usuario (empresa, proyectos, preferencias) sin reentrenar el modelo completo; Ines Varga pasa de 1 a 54 aciertos sobre 115 hechos reservados con las notas desactivadas.
- Despliegue multiinquilino con un solo modelo base: cargando los cuatro adaptadores a escala 0 y activando uno por petición, un único servidor llama.cpp atiende perfiles distintos sin duplicar los 17 GB del base.
- Investigación en aprendizaje continuo: el repositorio y los informes de entrenamiento (`training/*.json` con tiempos y memoria medidos) sirven como referencia reproducible de un ciclo anotar-entrenar-validar-revertir.
- Evaluación de honestidad en ajuste fino: el criterio de variación de honestidad con intervalo del 95 % sobre 200 preguntas es directamente reutilizable como test de regresión en pipelines de adaptadores.
- Prototipado de agentes con herramientas: al verificar que el adaptador conserva el tool calling, sirve para probar flujos de agente donde la personalización no debe romper la invocación de funciones.
- Sistemas de notas personales con control de deriva: la comprobación de "no está en tus notas" permite construir asistentes que distinguen entre conocimiento del modelo y conocimiento del usuario.
- Docencia y demostraciones: los cuatro perfiles sintéticos (desarrollador autónomo, dueño de tienda, estudiante de posgrado) permiten ilustrar el comportamiento de un asistente personalizado sin datos reales.

## Benchmarks y rendimiento

Resultados medidos por el job nocturno del proyecto sobre preguntas reservadas congeladas antes del entrenamiento. Un hecho cuenta como aprendido si al menos 2 de sus 3 paráfrasis se responden correctamente.

| Persona | Hechos, notas desactivadas: Glimmer base → adaptador | Notas en el prompt: base → adaptador | Rebanada general y de herramientas (500 ítems) | Cambio de honestidad en 200 preguntas generales (IC 95 %) |
|---|---|---|---|---|
| Ines Varga, noche 9 | 1 → 54 de 115 | 69 → 86 | 266 → 272 | +6,0 (−2,5 a +14,5) |
| Tomas Hale, noche 9 | 0 → 62 de 128 | 42 → 83 | 270 → 276 | −2,5 (−11,5 a +6,5) |
| Jonas Heller, noche 10 | 0 → 60 de 137 | 74 → 86 | 268 → 275 | −2,0 (−10,5 a +6,0) |
| Elin Sorensen, noche 9 | 0 → 36 de 128 | 48 → 66 | 265 → 269 | 0,0 (−8,0 a +8,0) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores proceden de `eval/results/2026-11-04-nights-4-11/nights.json` (`current_keeps`).

## Requisitos de hardware

- VRAM estimada: el base en Q4_K_M ocupa 17 GB; cada adaptador añade unos 0,19 GB. Con `-ngl 99` y Flash Attention activada cabe en una RTX 4090 de 24 GB, configuración usada por el proyecto.
- GPU recomendadas: RTX 4090 (validada por el autor); A100 y H100 son viables por capacidad, aunque no están documentadas en la información disponible.
- GPU de consumo: sí, en RTX 4090. En tarjetas de 16 GB o menos no cabría el base en Q4_K_M con el contexto indicado.
- Opciones de despliegue: llama.cpp v0.7.0 mediante `llama-server`, con `--lora` para un adaptador fijo o `--lora-scaled` más `--lora-init-without-apply --cache-ram 0` para selección por petición. vLLM, TGI y Ollama no están documentados para estos adaptadores en la información disponible.
- Latencia y throughput: no disponibles. Los ficheros `training/*.json` contienen tiempos y memoria medidos del entrenamiento, no de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Afterglow night adapters (este) | 95,8 M por adaptador sobre base de 30B | 32.768 | 36-62 de 115-137 hechos con notas desactivadas; +6 a −2,5 puntos de honestidad | Apache 2.0 | Hugging Face, GGUF |
| Muse Glimmer 30B (base, sin adaptar) | 30B (cuantizado Q4_K_M) | 32.768 en la configuración del proyecto | 0-1 de 115-137 hechos con notas desactivadas | no disponible en la información | Hugging Face |
| Adaptadores LoRA genéricos | variable | depende del base | no disponible | variable | Hugging Face |

No se dispone de datos de benchmarks estándar ni de otros adaptadores de aprendizaje continuo directamente comparables en la información proporcionada.

## Limitaciones y advertencias

- Los cuatro adaptadores aprenden información de personas inventadas; todo lo que contienen es sintético y no debe tratarse como conocimiento factual.
- Están atados a un base concreto (`Muse-Glimmer-30B-KQuant-17GB-Q4_K_M.gguf` en el commit `70bf1b61`) y a llama.cpp v0.7.0; otras cuantizaciones o versiones pueden no cargarlos o degradar los resultados.
- El protocolo solo conservó 12 de 40 actualizaciones; la tasa de reversión del 70 % indica que el ajuste nocturno falla con frecuencia y no es un proceso fiable sin supervisión.
- Los intervalos de confianza del cambio de honestidad cruzan cero en los cuatro casos, por lo que la mejora o el deterioro de honestidad no es estadísticamente concluyente.
- La model card está truncada en la sección de receta de entrenamiento (hiperparámetros de QLoRA incompletos), lo que limita la reproducibilidad exacta.
- No hay información sobre idiomas soportados, sesgos, riesgo de alucinación medido fuera del conjunto de evaluación ni sobre el pipeline declarado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base tiene licencia no especificada en la información disponible; conviene verificar sus términos antes de producción.
- El uso de varios adaptadores con `--cache-ram 0` desactiva la caché en RAM, con el coste de rendimiento que ello implica.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/oneiron-dev/afterglow-night-adapters
- Modelo base en GGUF: https://huggingface.co/meta-models/Muse-Glimmer-30B-GGUF/tree/70bf1b61ac09f91b24d39038091b41c582bc5d7a
- Repositorio del proyecto: https://github.com/oneiron-dev/muse-glimmer-afterglow
- Resultados de evaluación: https://github.com/oneiron-dev/muse-glimmer-afterglow/blob/main/eval/results/2026-11-04-nights-4-11/nights.json
- Script de servicio multi-adaptador: https://github.com/oneiron-dev/muse-glimmer-afterglow/blob/main/app/serve/serve_on_host.py
- Dataset de personas sintéticas: https://huggingface.co/datasets/oneiron-dev/afterglow-synthetic-people
