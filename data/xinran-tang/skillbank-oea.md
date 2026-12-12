# XinRan-Tang/skillbank-oea

## Resumen

SkillBank-OEA no es un modelo de lenguaje en sentido estricto, sino un repositorio de artefactos de conocimiento publicado por XinRan-Tang (Haojun Tang y colaboradores de Tsinghua AIR, Dalian University of Technology y Beijing Institute of Radio Measurement). Contiene ficheros `SKILL.md` reutilizables que codifican flujos de uso de herramientas geoespaciales para los 60 tipos de tarea de OpenEarth-Bench. Cada skill define su condicion de activacion, plan de ejecucion, reglas de enrutamiento de observaciones y las interfaces de herramientas requeridas.

El repositorio acompana al articulo "SkillEarth: Teaching General-Purpose Agents to Act on Earth via Skill Evolution" (arXiv:2611.15481), un marco de evolucion de skills que enseña a agentes de proposito general a operar sobre datos de observacion de la Tierra. El banco se organiza por backbone: incluye directorios para GPT-5.6-Terra, Doubao-Seed-2.0-Mini, DeepSeek-V4-Flash, DeepSeek-R1, Qwen2.5-7B-Instruct, Qwen3-4B-Instruct y Mistral-v0.3-Instruct. Es relevante porque desacopla la pericia geoespacial del modelo base, permitiendo que modelos pequenos (4B-7B) ejecuten tareas de teledeteccion mediante skills estructuradas en lugar de fine-tuning.

El tamano del repositorio es de 0,0 GB (solo texto Markdown), no hay descargas ni likes registrados y no se declara licencia, idiomas ni pipeline. Su uso esta pensado para integrarse con el codigo de inferencia de SkillEarth (`scripts/inference/inference_oea.sh`), seleccionando el directorio del backbone correspondiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de skills, no modelo neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | ficheros `SKILL.md` en Markdown (no hay pesos) |

## Arquitectura y entrenamiento

El repositorio no contiene pesos ni un modelo entrenado. Su "arquitectura" es una jerarquia de directorios por backbone (`<backbone>/<skill-name>/SKILL.md`) donde cada skill documenta cuatro componentes: condicion de activacion, plan de ejecucion multi-paso, reglas de enrutamiento de observaciones fundamentadas y las interfaces de herramientas necesarias. El marco SkillEarth, descrito en el paper, evoluciona estas skills de forma auto-generada a partir de la interaccion del agente con el entorno, sin requerir actualizacion de parametros del modelo base.

No se dispone de informacion sobre volumen de datos de entrenamiento, composicion del dataset, tecnicas de RLHF/DPO ni innovaciones de inferencia (decodificacion especulativa, atencion lineal, etc.) en la informacion proporcionada. El unico dato metodologico es que las skills se evaluan en OpenEarth-Bench (modo End-to-End) y Earth-Bench (modo IF), y que el banco cubre los 60 tipos de tarea de OpenEarth-Bench.

## Capacidades

- Proporciona skills para ejecucion multi-paso de herramientas geoespaciales en agentes de proposito general.
- Cubre los 60 tipos de tarea de OpenEarth-Bench mediante ficheros `SKILL.md` individuales.
- Define condiciones de activacion que permiten al agente seleccionar la skill adecuada segun la consulta.
- Incluye planes de ejecucion con enrutamiento de observaciones fundamentadas (grounded observation routing).
- Especifica las interfaces de herramientas requeridas por cada skill, facilitando la integracion con tool calling.
- Compatible con multiples backbones: GPT-5.6-Terra, Doubao-Seed-2.0-Mini, DeepSeek-V4-Flash, DeepSeek-R1, Qwen2.5-7B-Instruct, Qwen3-4B-Instruct y Mistral-v0.3-Instruct.
- Orientado a tareas de teledeteccion y datos geoespaciales (remote sensing, geospatial).
- No se documentan capacidades de vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Evaluacion de agentes geoespaciales: cargar el directorio del backbone en el script `inference_oea.sh` para reproducir los resultados de OpenEarth-Bench en modo End-to-End con el modelo base elegido.
- Despliegue de agentes de teledeteccion con modelos pequenos: usar el banco `qwen3-4b-instruct-2507` o `qwen2.5-7b-instruct` para que un modelo de 4B-7B ejecute flujos de herramientas geoespaciales sin fine-tuning especifico.
- Comparativa de backbones: intercambiar directorios (por ejemplo, `deepseek-r1` frente a `gpt-5.6-terra`) manteniendo las mismas skills para aislar el efecto del modelo base en el rendimiento de la tarea.
- Automatizacion de analisis de observacion de la Tierra: las skills describen planes de ejecucion que el agente sigue paso a paso para consultar, procesar e interpretar datos satelitales.
- Investigacion en evolucion de skills: servir como referencia estatica para estudiar como difieren las skills generadas por distintos backbones sobre las mismas 60 tareas.
- Integracion en pipelines de agentes con tool calling: las interfaces de herramientas declaradas en cada `SKILL.md` permiten conectar el agente con APIs geoespaciales existentes.
- Docencia y prototipado: el formato Markdown legible facilita inspeccionar y adaptar manualmente los flujos antes de desplegarlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona comparaciones cuantitativas con agentes de teledeteccion existentes en OpenEarth-Bench (modo End-to-End) y Earth-Bench (modo IF) en la Figura 1, pero no se incluyen las cifras en el texto proporcionado.

## Requisitos de hardware

- El repositorio en si no requiere GPU: son ficheros Markdown de tamano despreciable (0,0 GB).
- Los requisitos de hardware dependen exclusivamente del backbone seleccionado (por ejemplo, Qwen3-4B-Instruct, Qwen2.5-7B-Instruct, DeepSeek-R1, GPT-5.6-Terra como API).
- Para backbones de 4B-7B, la inferencia cabe en GPU de consumo (RTX 4090, RTX 3090) con cuantizacion de 4-8 bits; no se dispone de cifras exactas de VRAM en la informacion proporcionada.
- Opciones de despliegue: el repositorio esta pensado para el script `scripts/inference/inference_oea.sh` de SkillEarth; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio es un banco de skills, no un modelo, por lo que no procede comparar parametros, contexto o licencia con modelos de lenguaje. Como referencia interna, el propio repositorio incluye bancos paralelos para siete backbones distintos, y existe un repositorio hermano `skillbank-eb` para Earth-Bench.

## Limitaciones y advertencias

- No se declara licencia, lo que impide determinar si el uso comercial esta permitido; conviene contactar con los autores antes de usarlo en produccion.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma.
- El repositorio no contiene pesos ni codigo de inferencia: depende del proyecto SkillEarth y de sus scripts para funcionar.
- Las skills estan acopladas a las interfaces de herramientas y al esquema de OpenEarth-Bench; su reutilizacion fuera de ese benchmark puede requerir adaptacion manual.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion externa.
- El rendimiento final depende enteramente del backbone elegido; las skills no compensan las limitaciones del modelo base.
- La fecha de creacion (2026-11-14) y las referencias a modelos como GPT-5.6-Terra o DeepSeek-V4-Flash deben tratarse con cautela y verificarse en la fuente original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/XinRan-Tang/skillbank-oea
- Repositorio hermano (Earth-Bench SkillBank): https://huggingface.co/XinRan-Tang/skillbank-eb
- Articulo arXiv: https://arxiv.org/abs/2611.15481
- Pagina del proyecto SkillEarth: https://xinr-tang.github.io/SkillEarth-homepage/
