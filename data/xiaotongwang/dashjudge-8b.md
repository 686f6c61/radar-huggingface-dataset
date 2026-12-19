# xiaotongwang/DashJudge-8B

## Resumen

DashJudge-8B es un adaptador LoRA multimodal desarrollado por Xiaotong Wang y Dazhen Deng (Zhejiang University) que actúa como juez automatico de dashboards analiticos interactivos. Se construye sobre el modelo base Qwen3-VL-8B-Instruct y se entrena para comparar dos dashboards anonimos a partir de capturas de pantalla y de un informe de acciones y cambios observados, devolviendo una preferencia, una justificacion y fortalezas y debilidades de cada diseno.

El modelo aborda un problema especifico de evaluacion: un filtro puede parecer convincente en una captura estatica sin que los graficos cambien realmente. Segun la model card, al proporcionar informes de replay ademas de las capturas, DashJudge coincide con votantes humanos en 79 de 99 pares (79,8 %) frente a 71 de 99 (71,7 %) usando solo capturas, sobre 100 pares retenidos fuera del entrenamiento.

Es relevante para investigadores y desarrolladores que necesitan evaluar sistemas de generacion de dashboards o construir pipelines de evaluacion con LLM-as-a-judge en dominios visuales interactivos. El adaptador se publica bajo licencia Apache 2.0 y el articulo asociado (DashArena) aparece referenciado como AAAI 2027.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen3-VL-8B-Instruct (transformer multimodal vision-language) |
| Parametros totales | No disponible de forma explicita; el modelo base Qwen3-VL-8B-Instruct tiene aproximadamente 8B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion segun su propia documentacion) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, rango 16, alpha 32, dropout 0,05) |

## Arquitectura y entrenamiento

DashJudge-8B no es un modelo entrenado desde cero, sino un adaptador LoRA de rango 16, alpha 32 y dropout 0,05 acoplado a Qwen3-VL-8B-Instruct. El entrenamiento se realizo sobre 255 comparaciones procedentes de 114 tareas, invirtiendo el orden de presentacion para generar 510 ejemplos de SFT. Las imagenes de entrenamiento se procesaron con resoluciones entre 200.704 y 401.408 pixeles por imagen. El pipeline es image-text-to-text y el adaptador se carga con PEFT sobre los pesos base.

La innovacion tecnica principal no esta en la arquitectura del modelo, sino en el protocolo de evaluacion: el juez recibe, ademas de las capturas de pantalla de cada dashboard, un informe de las acciones ejecutadas y los cambios observados tras cada accion (replay reports). Esta evidencia adicional permite detectar controles que no producen efecto real sobre las visualizaciones, algo que las capturas estaticas no revelan. La model card indica que el prompt builder y los registros de calibracion estan disponibles en el repositorio de codigo para reproducir el empaquetado de evidencia.

## Capacidades

- Evaluacion comparativa de dashboards interactivos: devuelve preferencia entre dos disenos anonimos, justificacion y fortalezas y debilidades de cada uno.
- Razonamiento multimodal sobre capturas de pantalla e informes de acciones (image-text-to-text).
- Soporte de entradas de alta resolucion por imagen (hasta 401.408 pixeles en entrenamiento; 262.144 pixeles en el ejemplo de inferencia para reducir memoria).
- Capacidad de comparar disenos a partir de evidencia de interaccion, no solo de estado estatico.
- Capacidad multilingue: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Modo thinking: no disponible.
- Vision: si, como entrada principal (capturas de dashboards).

## Casos de uso

- Evaluacion automatica de generadores de dashboards: comparar dos dashboards producidos por distintos sistemas o versiones de un mismo sistema, pasando capturas e informes de replay al juez para obtener una preferencia razonada y justificada.
- Investigacion en LLM-as-a-judge: usar el adaptador como referencia reproducible en experimentos sobre evaluacion multimodal, con registros de calibracion y votos humanos disponibles en el repositorio.
- Control de calidad en pipelines de visualizacion: detectar dashboards con controles que no afectan a los graficos, aprovechando que el juez recibe el informe de acciones y cambios observados.
- Benchmarking de agentes interactivos: integrar el juez como modulo de evaluacion en benchmarks de generacion de dashboards, dado que el articulo DashArena se centra en esta tarea.
- Ajuste fino de jueces propios: reutilizar el adaptador y el prompt builder como punto de partida para entrenar jueces en dominios visuales especificos con datos propios.
- Analisis de preferencias en estudios con usuarios: combinar las salidas del juez con votos humanos (los 100 pares y los registros de votos estan publicados) para estudiar desacuerdos y sesgos.
- Verificacion de disenos antes de publicacion: usar el juez como revision previa de dashboards candidatos frente a una version de referencia.

## Benchmarks y rendimiento

Datos publicados en la model card sobre 100 pares retenidos fuera del entrenamiento (99 con mayoria humana):

| Evidencia disponible | Coincidencias | Acuerdo |
|---|---|---|
| Solo capturas de pantalla | 71/99 | 71,7 % |
| Capturas e informes de replay | 79/99 | 79,8 % |

- Subconjunto estricto de 52 pares de tareas no vistas previamente: 76,9 % de acuerdo.
- Test del profesor de 45 pares: coincidencia con Claude Opus 4.6 en 40/45 pares (mide acuerdo con el profesor, no con humanos).

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base Qwen3-VL-8B-Instruct en BF16 requiere del orden de 16-18 GB de VRAM; el ejemplo de inferencia limita cada imagen a 262.144 pixeles para reducir el uso de memoria.
- GPU recomendadas: no disponibles de forma explicita en la model card. El entorno de inferencia requiere CUDA con soporte BF16.
- Cabe en GPU de consumo: no confirmado; un modelo base de 8B en BF16 no cabe en GPUs de consumo de 8-12 GB sin cuantizacion. El adaptador LoRA en si ocupa muy poco (el repositorio pesa 0,2 GB).
- Opciones de despliegue: el ejemplo oficial usa PEFT sobre los pesos base con el script `open_judge.infer_sft` del repositorio DashArena; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con otros jueces multimodales en la informacion proporcionada. Como referencia del modelo base y del profesor usado en el test de 45 pares:

| Modelo | Rol | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DashJudge-8B | Juez de dashboards (LoRA) | ~8B (base) | No disponible | Apache 2.0 | Hugging Face |
| Qwen3-VL-8B-Instruct | Modelo base | ~8B | No disponible | No disponible en esta ficha | Hugging Face |
| Claude Opus 4.6 | Profesor en el test de 45 pares | No disponible | No disponible | Propietaria | API |

## Limitaciones y advertencias

- El adaptador esta especializado en comparacion de dashboards interactivos; su rendimiento fuera de esa tarea no esta documentado.
- Si una comparacion depende de un filtro concreto, el informe de replay debe incluir esa accion y las vistas afectadas; un control no probado deja al juez sin evidencia suficiente.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados; existen registros de calibracion y votos humanos publicados para estudiar desacuerdos.
- Longitud de contexto e idiomas soportados: no disponibles.
- Licencia Apache 2.0 para el adaptador; el modelo base Qwen3-VL-8B-Instruct se descarga por separado y puede tener condiciones propias que deben verificarse antes de uso comercial.
- El test de 45 pares mide acuerdo con un profesor (Claude Opus 4.6), no con humanos; el acuerdo con humanos se reporta solo sobre los 100 pares de la model card.
- Para reproducir el test del profesor se requiere acceso al dataset DashArena; el adaptador puede descargarse por separado para evaluar dashboards propios.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiaotongwang/DashJudge-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Pagina del proyecto: https://dasharena.github.io/
- Demo en vivo: https://dasharena.github.io/#arena
- Articulo (arXiv 2608.10567): https://arxiv.org/abs/2608.10567
- Repositorio de codigo: https://github.com/xtitx0327/DashArena
- Codigo de inferencia: https://github.com/xtitx0327/DashArena/tree/main/open_judge
- Prompt builder: https://github.com/xtitx0327/DashArena/blob/main/dasharena/judge_prompt.py
- Dataset DashArena: https://huggingface.co/datasets/xiaotongwang/DashArena
- Ejemplos de entrenamiento: https://huggingface.co/datasets/xiaotongwang/DashArena/tree/main/judge_sft
- Votos humanos: https://github.com/xtitx0327/DashArena/blob/main/records/votes.jsonl
- Registros de calibracion: https://github.com/xtitx0327/DashArena/blob/main/records/calibration.jsonl
