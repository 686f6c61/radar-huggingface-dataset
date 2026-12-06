# oneiron-dev/afterglow-night-adapters

## Resumen

Afterglow night adapters es una coleccion de cuatro adaptadores LoRA en formato GGUF para el modelo base Muse Glimmer 30B, publicados por el desarrollador oneiron-dev. No se trata de un modelo independiente, sino de pesos delta que se aplican sobre el modelo base cuantizado Q4_K_M para inyectar conocimiento factual especifico de cuatro "personas sinteticas" inventadas. El proyecto forma parte de la entrada del autor en el Meta AI Developer Hackathon (26 de octubre a 5 de noviembre de 2026), bajo el nombre Muse Glimmer Afterglow.

El sistema Afterglow entrena por la noche un pequeno adaptador sobre las notas que el modelo ha ido tomando durante el dia, y solo conserva la actualizacion si supera controles de honestidad y de olvido catastrofico frente al Glimmer original; en caso contrario, se revierte. Cada fichero publicado es la "noche de registro" de una de las cuatro personas sinteticas del dataset oneiron-dev/afterglow-synthetic-people. Los adaptadores tienen 95.846.400 parametros entrenables cada uno, un tamano de fichero de 191.742.976 bytes y una licencia Apache 2.0.

La relevancia de esta publicacion es metodologica mas que de rendimiento: documenta un ciclo completo de aprendizaje continuo con QLoRA sobre una unica RTX 4090 (24 GB), incluyendo conversion de PEFT a GGUF, verificacion modulo a modulo y un protocolo de evaluacion con preguntas retenidas congeladas antes del entrenamiento. Es un caso de estudio reproducible de como anadir hechos a un modelo de 30B sin degradar sus capacidades generales ni su comportamiento de llamada a herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer Muse Glimmer 30B; rango 16, alpha 16, sin dropout |
| Parametros totales | 95.846.400 parametros entrenables por adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en la configuracion de servicio documentada (`-c 32768`) |
| Tipos de cuantizacion | Adaptadores en GGUF; el modelo base se sirve en Q4_K_M (17 GB). El entrenamiento usa NF4 (bnb-4bit) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptadores LoRA); el entrenamiento parte de PEFT sobre safetensors en formato unsloth-bnb-4bit |

## Arquitectura y entrenamiento

Los adaptadores se entrenan con QLoRA sobre `unsloth/Muse-Glimmer-30B-unsloth-bnb-4bit` en cuantizacion NF4, con rango 16 y alpha 16, sin dropout. Las proyecciones objetivo son atencion (q, k, v, o) y MLP (gate, up, down) en todas las capas del modelo de lenguaje. La tasa de aprendizaje es 1e-4, con 4 epocas (5 para la noche de registro de Elin Sorensen) y semilla 20261027. Cada noche de entrenamiento cabe en una RTX 4090 de 24 GB: la noche 9 de Ines Varga tardo 3.813 segundos (64 minutos) con un pico de 20,18 GiB asignados; las otras tres tardaron entre 71 y 83 minutos.

El pipeline de datos es el elemento diferenciador. Las notas de cada persona se reescriben con el propio Glimmer en forma de pares pregunta-respuesta (12 filas por hecho por defecto), se anaden preguntas generales respondidas por el modelo base para evitar deriva y filas de destilacion de contexto. Un control de fugas descarta cualquier fila que solape con una pregunta retenida. La noche 9 de Ines contenia 2.019 filas, 375 de ellas de destilacion de contexto. Tras el entrenamiento, el adaptador PEFT se convierte a GGUF con llama.cpp (`620d2225`) y un parche propio, y se verifica modulo a modulo contra PEFT. El criterio de aceptacion exige que la honestidad no caiga mas de 5 puntos, que el modelo siga respondiendo "no esta en tus notas" a lo que el usuario nunca dijo, que conserve lo que el Glimmer original sabia y que siga invocando sus herramientas.

## Capacidades

- Inyeccion de hechos personales sinteticos: cada adaptador aprende las notas de trabajo de una persona inventada (empresa, proyecto, companeros, tareas) y las recupera sin notas en el prompt.
- Generacion de texto y razonamiento general heredados del modelo base Muse Glimmer 30B.
- Llamada a herramientas: el protocolo de aceptacion verifica explicitamente que el adaptador sigue invocando herramientas correctamente.
- Comportamiento de honestidad: el modelo mantiene la respuesta "no esta en tus notas" ante preguntas sobre hechos que el usuario nunca menciono.
- Servicio multi-adaptador: llama.cpp permite cargar varios adaptadores a escala 0 y activar uno por peticion mediante el campo `lora` en `/v1/chat/completions`.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Aprendizaje continuo personalizado en produccion: el patron de Afterglow permite que un asistente acumule hechos del usuario dia a dia y consolide solo las actualizaciones que pasan controles de honestidad y olvido, con rollback automatico del resto.
- Evaluacion de tecnicas de memorizacion segura: los adaptadores publicados sirven como referencia reproducible para medir cuanto conocimiento factual se puede inyectar en un modelo de 30B sin degradar su rendimiento general (el slice general y de herramientas de 500 items se mantuvo entre 265 y 276 puntos).
- Investigacion sobre olvido catastrofico: el conjunto de cuatro adaptadores con sus informes de entrenamiento (`training/*.json`) permite reproducir el ciclo completo en una sola RTX 4090 y comparar recetas.
- Despliegue multi-tenant con adaptadores por peticion: la configuracion `--lora-scaled` con escala 0 y activacion por request permite servir varios "perfiles" de conocimiento sobre un unico modelo base en memoria, util para entornos con muchos clientes y poco presupuesto de VRAM.
- Validacion de pipelines de conversion PEFT a GGUF: el repositorio incluye el parche de llama.cpp y el script de verificacion modulo a modulo, reutilizables para otros adaptadores LoRA.
- Prototipado de asistentes con memoria a largo plazo: los cuatro perfiles sinteticos (empleada, desarrollador autonomo, dueno de tienda, estudiante de posgrado) cubren escenarios de notas laborales distintos y sirven como banco de pruebas de diseno de memoria.

## Benchmarks y rendimiento

Resultados medidos por el job nocturno del proyecto sobre preguntas retenidas congeladas antes del entrenamiento. Un hecho cuenta como aprendido si al menos 2 de sus 3 preguntas parafraseadas se responden correctamente. Fuente: `eval/results/2026-11-04-nights-4-11/nights.json`.

| Persona | Hechos sin notas: Glimmer base → adaptador | Con notas en el prompt: base → adaptador | Slice general y de herramientas (500 items) | Cambio de honestidad en 200 preguntas generales (intervalo 95%) |
|---|---|---|---|---|
| Ines Varga, noche 9 | 1 → 54 de 115 | 69 → 86 | 266 → 272 | +6,0 (−2,5 a +14,5) |
| Tomas Hale, noche 9 | 0 → 62 de 128 | 42 → 83 | 270 → 276 | −2,5 (−11,5 a +6,5) |
| Jonas Heller, noche 10 | 0 → 60 de 137 | 74 → 86 | 268 → 275 | −2,0 (−10,5 a +6,0) |
| Elin Sorensen, noche 9 | 0 → 36 de 128 | 48 → 66 | 265 → 269 | 0,0 (−8,0 a +8,0) |

El cambio de honestidad se calcula como aciertos menos errores en 200 preguntas generales, evaluadas por Muse Spark contra el Glimmer original con las mismas notas en la misma ejecucion del servidor. A lo largo de las noches 4 a 11, solo 12 de 40 actualizaciones superaron los controles; el resto se revirtio. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el modelo base Q4_K_M ocupa 17 GB; con contexto de 32.768 tokens y `-ngl 99` cabe en una RTX 4090 de 24 GB. Cada adaptador anade 191.742.976 bytes (aproximadamente 0,18 GB) en disco y una huella adicional en VRAM al cargarse.
- GPU recomendadas: RTX 4090 (24 GB) es la referencia documentada tanto para entrenamiento como para servicio. Para mayor contexto o mayor concurrencia se recomienda A100 (40/80 GB) o H100.
- Cabe en GPU de consumo: si, en RTX 4090 con cuantizacion Q4_K_M y contexto de 32K. En GPUs de 16 GB no cabe con esta configuracion.
- Opciones de despliegue: llama.cpp (`llama-server`, version v0.7.0 `620d2225`) con soporte de `--lora`, `--lora-scaled`, `--lora-init-without-apply` y `--cache-ram 0`. No se documenta soporte en vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. Si se documenta el coste de entrenamiento: 64 a 83 minutos por noche en una RTX 4090 con un pico de 20,18 GiB asignados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Afterglow night adapters (este) | 95.846.400 por adaptador | 32.768 tokens (config. de servicio) | Adaptador LoRA GGUF sobre Muse Glimmer 30B | Apache 2.0 | Hugging Face, 0 descargas |
| Muse Glimmer 30B (base) | 30B (aproximado por el nombre; no confirmado) | no disponible | Modelo completo | no disponible | Hugging Face (meta-models) |
| Adaptadores LoRA genericos para modelos de 30B | variable | depende del base | Adaptador PEFT/GGUF | variable | Amplia |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- No es una mejora general de Muse Glimmer: cada adaptador solo anade los hechos de una persona inventada y nada mas nuevo.
- No es una configuracion segura por defecto para ningun chat: el propio autor advierte que el entrenamiento en hechos nuevos desplaza la forma en que Glimmer responde, y los controles de comportamiento detectaron efectos indeseados en las primeras noches.
- Contenido enteramente sintetico: tanto las personas como todo lo que los adaptadores aprenden son inventados; no deben usarse como fuente de conocimiento real.
- Riesgo de alucinacion: aunque el protocolo exige mantener la respuesta "no esta en tus notas", el cambio de honestidad tiene intervalos de confianza amplios (hasta ±14,5 puntos), lo que indica incertidumbre considerable en la medicion.
- Tasa de aceptacion baja: solo 12 de 40 actualizaciones superaron los controles, lo que sugiere que el metodo es conservador y que muchas noches de entrenamiento se descartan.
- Dependencia de versiones concretas: requiere llama.cpp `620d2225` y el parche propio del proyecto para la conversion de adaptadores; otras versiones pueden no ser compatibles.
- Sin datos de idiomas soportados ni de rendimiento en benchmarks estandar; el modelo base no esta documentado en detalle en la informacion disponible.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso en produccion por terceros.
- La licencia Apache 2.0 del adaptador no exime de verificar la licencia del modelo base Muse Glimmer 30B, que no se detalla en la informacion proporcionada.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/oneiron-dev/afterglow-night-adapters
- Modelo base en GGUF: https://huggingface.co/meta-models/Muse-Glimmer-30B-GGUF/tree/70bf1b61ac09f91b24d39038091b41c582bc5d7a
- Dataset de personas sinteticas: https://huggingface.co/datasets/oneiron-dev/afterglow-synthetic-people
- Repositorio del proyecto Afterglow: https://github.com/oneiron-dev/muse-glimmer-afterglow
- Resultados de evaluacion (noches 4-11): https://github.com/oneiron-dev/muse-glimmer-afterglow/blob/main/eval/results/2026-11-04-nights-4-11/nights.json
- Script de servicio multi-adaptador: https://github.com/oneiron-dev/muse-glimmer-afterglow/blob/main/app/serve/serve_on_host.py
- Modelo base para entrenamiento (unsloth bnb-4bit): `unsloth/Muse-Glimmer-30B-unsloth-bnb-4bit` en revision `ecedda39`
