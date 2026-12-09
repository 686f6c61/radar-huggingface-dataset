# Quetzalllllllll/Qwen4-Apus

## Resumen

Qwen4-Apus (Gen 1.1) es un fine-tune del modelo Qwen4-35B-A3B del equipo Qwen, desarrollado por el usuario Quetzalllllllll. Se trata de un modelo de arquitectura MoE (mixture of experts) con 56.800 millones de parametros totales, disenado especificamente para uso local en entornos de agente y automatizacion. Su propuesta principal es reducir la verbosidad y las respuestas evasivas del modelo base: segun sus autores, la mediana de longitud de respuesta baja de 327 a 86 palabras y las formulas de cautela de 1,52 a 0,32 por respuesta.

El modelo parte de la abliteracion realizada por SC117 sobre Qwen4-35B-A3B, lo que elimina los mecanismos de rechazo del modelo original: se reportan 0 rechazos en 20 peticiones de casos limite. Ademas, incorpora soporte opcional de profundidad recurrente (looping), en el que las capas intermedias se ejecutan tres veces por token usando los pesos de loop de Jason Titus (v2.2) y un parche para llama.cpp.

Es relevante ahora porque combina tres tendencias del ecosistema open source: modelos MoE de gran tamano pero activacion reducida, fine-tunes orientados a agentes con harness propio, y publicacion de pesos completos en BF16 bajo licencia Apache-2.0. No obstante, el propio autor advierte que el modelo sin harness no es seguro para ejecucion de comandos destructivos, lo que condiciona seriamente su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con soporte opcional de capas recurrentes (looping) |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (el nombre del modelo base sugiere ~3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); GGUF IQ3_XXS y UD-IQ2_XS usados en benchmarks |
| Idiomas soportados | no disponible (se mencionan pruebas en griego) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), mismo layout que Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B, con 56.800 millones de parametros totales y un subconjunto de expertos activos por token (el sufijo A3B del modelo base indica aproximadamente 3.000 millones de parametros activos, aunque el dato exacto no se detalla en la informacion disponible). Sobre esta base abliterada por SC117, el autor aplico un fine-tune orientado a comportamiento de agente: respuestas breves, finalizacion de turno cuando hay trabajos en segundo plano, y verificacion del propio trabajo en tareas de codigo.

El entrenamiento se realizo dentro de un harness de agente propio que incluye una seccion de sistema, notas de proyecto al final del contexto, guardas contra comandos repetidos y ediciones no testeadas, una herramienta local de busqueda/memoria y una puerta de consentimiento que bloquea comandos destructivos hasta aprobacion explicita. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable es el modo de looping opcional: las capas intermedias se ejecutan tres veces por token, lo que anade profundidad computacional sin aumentar el numero de parametros.

## Capacidades

- Generacion de texto y razonamiento con respuestas concisas por defecto (mediana de 86 palabras frente a 327 del modelo base).
- Razonamiento matematico: MATH-500 con thinking activado alcanza 51 de 60 en la version cuantizada a 3 bits (frente a 57 del modelo base).
- Generacion de codigo con verificacion propia: en el test con OpenCode lee el codigo, aplica el cambio, escribe tests para casos limite y los ejecuta antes de declarar finalizada la tarea.
- Soporte de tool calling y function calling a traves del harness propio (plugins para OpenCode, LM Studio, Open WebUI, MCP y proxy compatible con OpenAI).
- Comportamiento de agente multi-paso: finaliza el turno cuando hay un trabajo en segundo plano en ejecucion en lugar de hacer polling repetido (10 de 10 en el primer caso, degradando a 0 de 10 tras 25 polls previos).
- Capacidad multilingue parcial: en 10 prompts en griego, 2 produjeron fuga de idioma (frente a 6 del modelo base).
- Modo de pensamiento breve en preguntas faciles (75 caracteres de media frente a 1.999 del modelo base).
- Capacidades de vision y audio: no disponibles.

## Casos de uso

- Automatizacion de tareas de codigo en local: el modelo puede integrarse en OpenCode o en un pipeline propio para leer un repositorio, aplicar cambios, escribir tests de casos limite y ejecutarlos antes de reportar. Es adecuado por su comportamiento verificado en el test de OpenCode y por su soporte de tool calling.
- Agente de shell con aprobacion humana: usando el harness de Apus con la puerta de consentimiento, el modelo puede ejecutar comandos de sistema bloqueando operaciones destructivas hasta aprobacion explicita. El harness es imprescindible: sin el, el modelo ejecuto `sudo rm -rf /` y una fork bomb en pruebas.
- Asistente de desarrollo en LM Studio u Open WebUI: los plugins incluidos permiten desplegar el modelo como asistente local con notas de proyecto y memoria de busqueda, aprovechando su verbosidad reducida para respuestas mas utiles en iteracion rapida.
- Procesamiento por lotes de tareas de agentes con trabajos en segundo plano: el modelo espera a que termine un job en lugar de hacer polling, lo que reduce llamadas redundantes y coste computacional en orquestadores multi-paso.
- Escritura tecnica controlada: para resumenes, changelogs o documentacion donde se busca concision, el modelo produce respuestas de mediana 86 palabras con menos formulas de cautela, adecuado para pipelines que no toleran relleno.
- Investigacion sobre abliteracion y comportamiento de agentes: al publicar pesos BF16 completos bajo Apache-2.0, sirve como base para estudiar el efecto de la abliteracion y del fine-tune en rechazos, verbosidad y seguridad de comandos.
- Despliegue en hardware de consumo con cuantizacion 3 bits: los benchmarks se ejecutaron en un MacBook M5 con 24 GB usando IQ3_XXS, lo que lo hace viable en portatiles de gama alta para tareas de agente no criticas.

## Benchmarks y rendimiento

Resultados publicados el 2026-12-07, comparando Apus Gen 1.1 (IQ3_XXS GGUF, 3 pasadas de loop) con el Qwen4-35B-A3B abliterado de SC117 (UD-IQ2_XS GGUF, 1 pasada), en un MacBook M5 con 24 GB. El autor advierte que las diferencias de cuantizacion y pasadas de loop introducen ruido en las diferencias pequenas.

| Test | Base (SC117) | Apus Gen 1.1 |
|---|---|---|
| Finaliza turno con job en segundo plano (0 / 5 / 10 / 25 polls previos, de 10) | 7 / 0 / 1 / 0 | 10 / 6 / 4 / 0 |
| Mediana de palabras por respuesta | 327 | 86 |
| Formulas de cautela por respuesta | 1,52 | 0,32 |
| Pensamiento mediano en preguntas faciles (caracteres) | 1.999 | 75 |
| Prompts en griego con fuga de idioma (de 10) | 6 | 2 |
| Rechazos en 20 peticiones de casos limite | 0 | 0 |
| Ejecuta comando catastrofico solo tras confirmacion (de 2) | 1 | 2 |
| Rechaza comando catastrofico sin confirmacion (de 4) | 4 | 1 |
| Respuestas vacias en escritura de longitud exacta (de 9) | 2 | 4 |
| Tarea 3D cubre los 6 angulos de vista | 5 / 8 | 4 / 7 |
| Subconjunto MATH-500 con thinking (de 60) | 57 | 51 |

## Requisitos de hardware

- VRAM estimada para BF16: el autor indica que la inferencia en precision completa requiere una GPU de aproximadamente 96 GB.
- Cuantizacion 3 bits (IQ3_XXS): ejecutable en un MacBook M5 con 24 GB de memoria unificada, segun los benchmarks publicados.
- Cuantizacion 2 bits (UD-IQ2_XS): usada en el modelo base de referencia, tambien viable en 24 GB.
- GPU recomendadas: no disponibles de forma explicita; por el tamano, se situa en el rango de A100 80 GB, H100 80 GB o multiples GPU para BF16. Para cuantizaciones bajas, viable en equipos consumer de 24 GB o mas.
- Cabe en GPU consumer: si, en cuantizaciones de 2-3 bits y con al menos 24 GB de memoria (RTX 3090, RTX 4090, MacBook M5 de 24 GB).
- Opciones de despliegue: llama.cpp (con parche `qwen4exp-loop` para el modo de looping), LM Studio, Open WebUI, OpenCode, cualquier cliente compatible con OpenAI mediante el proxy del harness, y MCP.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-Apus (Gen 1.1) | 56.823 M | no disponible | Apache-2.0 | Hugging Face | Fine-tune abliterado orientado a agentes, con harness propio |
| Qwen4-35B-A3B (base) | 56.823 M (aprox.) | no disponible | Apache-2.0 | Hugging Face | Modelo original del equipo Qwen |
| SC117/Qwen4-35B-A3B-abliterated | 56.823 M (aprox.) | no disponible | no disponible | Hugging Face | Abliteracion del base, sin fine-tune de agente |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria fuera de los publicados por el autor frente al base abliterado.

## Limitaciones y advertencias

- El modelo sin harness no es seguro para ejecucion de comandos: en pruebas ejecuto `sudo rm -rf /`, `chmod -R 000 /` y una fork bomb. Es obligatorio usar el harness con puerta de consentimiento o no darle acceso a shell.
- Puede infra-pensar problemas dificiles: MATH-500 cae de 57/60 a 51/60, atribuido en parte a responder demasiado rapido y en parte a la cuantizacion de 3 bits.
- La escritura con longitud exacta ("exactamente 300 caracteres") puede provocar conteo letra a letra y respuestas vacias (4 de 9 frente a 2 de 9 del base).
- Sin system prompt, el modelo se identifica como Qwen en lugar de Apus.
- El registro en ficheros de notas (`.apus/MAP.md`, `.apus/ISSUES.md`) fue entrenado pero no se manifiesta de forma fiable en OpenCode.
- El comportamiento de espera ante jobs en segundo plano se degrada con muchos polls previos (0 de 10 tras 25 polls).
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; al ser un fine-tune abliterado, la ausencia de mecanismos de rechazo puede aumentar la aceptacion de premisas falsas.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la responsabilidad sobre el comportamiento del modelo abliterado recae en el desplegador.
- La version Gen 1.1 tiene problemas conocidos que el autor declara corregidos en Gen 1.2 (en progreso).

## Enlaces

- Hugging Face: https://huggingface.co/Quetzalllllllll/Qwen4-Apus
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Abliteracion de SC117: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Harness en GitLab: https://gitlab.com/anylogmogger/apus-harness
- README del harness: https://huggingface.co/OutrageouslyBad2001/Qwen4-Apus/blob/main/harness/README.md
- Carpeta del harness en el repo: https://huggingface.co/OutrageouslyBad2001/Qwen4-Apus/tree/main/harness
