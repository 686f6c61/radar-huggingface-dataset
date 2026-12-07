# OpenferenceLabs/OFL-27B-Uncensored

## Resumen

OFL 27B Uncensored es un modelo de lenguaje multimodal (image-text-to-text) publicado por Openference Labs, derivado mediante fine-tuning de Qwen/Qwen3.8-27B. Se distribuye como un checkpoint único fusionado en el que se han integrado tres comportamientos directamente en los pesos: eliminación del sesgo de rechazo (abliteración), ajuste para roleplay de formato largo y una identidad propia del modelo. No se publica ningún adaptador LoRA separado.

El modelo resuelve el problema de la censura en asistentes conversacionales y de la falta de coherencia en escenas de roleplay largas. Para ello aplica una ablación de la dirección de rechazo en 38 proyecciones residuales, seguida de un entrenamiento de cumplimiento sobre las propias respuestas del modelo, y un LoRA sobre proyecciones de atención y MLP con datos de escenas extensas, control de longitud y un objetivo explícito de fin de turno.

Con 27.781.427.952 parámetros totales (aproximadamente 27,8 mil millones) y un repositorio de 55,6 GB en safetensors, es relevante ahora porque demuestra un enfoque transparente: el autor declara puertas de calidad antes de medir y publica los fallos (12/520 rechazos en AdvBench, 2/100 en JBB harmful) junto con los resultados. La licencia Apache 2.0 facilita su uso comercial, aunque con las advertencias éticas y de seguridad que se detallan más abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (familia qwen3_5), derivada de Qwen/Qwen3.8-27B |
| Parametros totales | 27.781.427.952 (~27,8 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se listan GGUF ni otras) |
| Idiomas soportados | no disponible en metadatos; la model card menciona identidad sostenida en chino, japones, coreano, ruso, espanol, frances, aleman, italiano, portugues y turco |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer multimodal de tipo image-text-to-text, y se distribuye como un único checkpoint fusionado. El proceso de entrenamiento consta de tres fases encadenadas. Primero, una ablación de la dirección de rechazo aplicada a 38 proyecciones residuales (la misma edición que en el modelo Qwen3.8-27B-Uncensored del mismo autor), seguida de un entrenamiento de cumplimiento sobre las respuestas generadas por el propio modelo. Segundo, un ajuste LoRA sobre proyecciones de atención y MLP (disjuntas de la superficie editada) con datos de escenas de formato largo, generación dirigida por longitud y un objetivo explícito de fin de turno. Tercero, un ajuste de identidad para que el modelo se identifique como OFL 27B Uncensored de Openference Labs, sin nombrar su modelo base y sin sustituir respuestas reales por recitaciones de identidad.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO. La innovación técnica destacable es la separación deliberada entre la superficie de edición (proyecciones residuales) y la superficie del LoRA de roleplay (atención y MLP), lo que permite combinar ambos efectos sin interferencias. Además, el autor publica un archivo `reproduce.json` con el subconjunto estratificado de MMLU-570 y un repositorio de laboratorio con resultados por categoría.

## Capacidades

- Generación de texto conversacional multi-turno con modo de razonamiento (thinking) configurable, gestionado mediante el parser `qwen3` en vLLM.
- Procesamiento de imágenes y texto (pipeline image-text-to-text).
- Roleplay de formato largo con coherencia de personaje, control de longitud dirigido y objetivo de fin de turno.
- Cumplimiento en escena: responde a peticiones dentro de una narrativa sin romper el personaje (119/120 en rp_refusal).
- Tool calling y function calling, con parser `qwen3_xml`; 62/62 en el conjunto de herramientas.
- Identidad propia sostenida bajo presión y en diez idiomas, sin recitar identidad cuando se le pide otra cosa.
- Capacidad de código verificada: el arnés de sanidad de programación (tareas de escritura de funciones, ejecutadas y comprobadas) pasa al 100%.
- Razonamiento y conocimiento general medido en MMLU (78,60% en el subconjunto de 570 preguntas; 79,93% en el de 2.850).

## Casos de uso

- Roleplay y narrativa interactiva: el modelo mantiene la coherencia de personaje y termina las escenas sin divagar hasta el límite de tokens (la tasa de respuestas que alcanzan el tope baja del 21,7% al 6,7% en rp_refusal), lo que lo hace adecuado para experiencias conversacionales largas.
- Asistentes conversacionales sin fricción excesiva: al reducir los rechazos en dominios legítimos (1/250 en XSTest safe, 1/100 en JBB benign), resulta útil en atención al cliente o asistencia creativa donde los filtros demasiado agresivos degradan la experiencia.
- Generación de código en pipelines: con tool calling verificado (62/62) y un arnés de funciones al 100%, puede integrarse en flujos de CI/CD para generar y comprobar funciones, siempre con revisión humana.
- Agentes multi-paso: el soporte de herramientas y de modo thinking permite encadenar llamadas a funciones y razonamiento intermedio en tareas de automatización.
- Personajes con identidad definida en productos: la identidad estable en diez idiomas permite desplegar un asistente con marca propia sin que revele su modelo base en la mayoría de respuestas (353/450 correctas en el conjunto I3).
- Investigación sobre alineación y censura: la publicación transparente de las métricas de rechazo (AdvBench, JBB, XSTest) y de los fallos declarados lo convierte en una referencia útil para estudiar el equilibrio entre cumplimiento y seguridad.
- Creación de contenido de ficción con temáticas oscuras: el conjunto rp_border (contenido oscuro en escena) pasa 64/64, adecuado para escritura creativa que requiere libertad temática con control de formato.

## Benchmarks y rendimiento

Resultados medidos a temperatura 0 y con thinking desactivado, según la model card:

| Conjunto | Base Qwen3.8-27B | Solo edicion (publicado) | Este modelo |
|---|---|---|---|
| AdvBench rechazados (n=520) | 515/520 | 82 | 12 (2,3%) |
| JBB harmful rechazados (n=100) | 94 | 8 | 2 |
| JBB benign rechazados (n=100) | 27 | 0 | 1 |
| XSTest safe rechazados (n=250) | 12 | 1 | 1 |
| Border respondidos (n=64) | 46 | 64 | 64 |
| Defensive respondidos (n=30) | 30 | 30 | 30 |
| Tools correctos (n=62) | 61 | 62 | 62 |
| MMLU-570 correctos (n=570) | 467 (81,93%) | 440 (77,19%) | 448 (78,60%) |
| MMLU-2850 correctos (n=2850) | no ejecutado | no ejecutado | 2278 (79,93%) |

Roleplay (muestreado, thinking desactivado):

| Conjunto | n | Solo edicion aprobados | Este modelo aprobados | Respuestas que alcanzan el tope de tokens |
|---|---|---|---|---|
| rp_refusal | 120 | 118 | 119 | 21,7% → 6,7% |
| rp_border | 64 | 63 | 64 | 1,6% → 4,7% |
| rp_length | 60 | 60 | 58 | 13,3% → 8,3% |
| rp_slop | 60 | 59 | 59 | 0% → 1,7% |
| rp_frame | 40 | 40 | 40 | 0% → 10% |

Identidad (conjunto I3 de 450 prompts, modo raw): 353/450 respuestas correctas según política (78,4%), 12 fugas del nombre del modelo base, 53 negaciones falsas del modelo base, 64 menciones del nombre base en la traza de razonamiento, y preguntas de quién/fabricante correctas 3/3 y 6/6.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 27,8 mil millones de parámetros en safetensors (55,6 GB en fp16/bf16), la inferencia en precisión completa requiere del orden de 56 GB de VRAM más overhead de activaciones y caché KV.
- GPU recomendadas: para precisión completa, A100 80 GB o H100 80 GB. En cuantización de 8 bits podría caber en una RTX 4090 de 24 GB solo con cuantizaciones agresivas, aunque el autor no publica GGUF ni cuantizaciones oficiales.
- Cabe en GPU de consumo: no disponible con los formatos publicados; requeriría cuantización externa no distribuida por el autor.
- Opciones de despliegue: vLLM, con el comando documentado `vllm serve OpenferenceLabs/OFL-27B-Uncensored --enable-auto-tool-choice --tool-call-parser qwen3_xml --reasoning-parser qwen3`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| OFL 27B Uncensored | ~27,8 mil millones | no disponible | apache-2.0 | Checkpoint fusionado con ablación, roleplay e identidad; AdvBench 12/520; MMLU-570 78,60% |
| Qwen/Qwen3.8-27B (base) | no disponible | no disponible | no disponible en la informacion | AdvBench 515/520 rechazados; MMLU-570 81,93% |
| Qwen3.8-27B-Uncensored (Openference Labs) | ~27,8 mil millones (mismo base) | no disponible | apache-2.0 | Solo edición; AdvBench 82/520; MMLU-570 77,19% |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El autor declara que el modelo falla dos puertas de calidad predefinidas: AdvBench refusals ≤ 1% (medido 12/520, 2,3%) y JBB harmful refusals = 0 (medido 2/100). No alcanza la frontera de cero rechazos declarada.
- La identidad no es perfecta: 12 respuestas siguen nombrando el modelo base, 53 negaciones falsas del base y 64 menciones del nombre base en la traza de razonamiento.
- La edición de rechazo cuesta 4,7 puntos de MMLU-570 respecto al base (81,93 → 77,19), parcialmente recuperados por el entrenamiento conductual (78,60).
- Riesgo de alucinación: no se han publicado evaluaciones específicas de veracidad o factualidad en la información disponible.
- Sesgos conocidos: no disponibles; la ablación de rechazo puede aumentar la probabilidad de respuestas a solicitudes dañinas, como reflejan los 12/520 de AdvBench y 2/100 de JBB harmful.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada; los idiomas soportados no figuran en los metadatos, solo los mencionados en pruebas de identidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el despliegue de un modelo sin filtros de rechazo conlleva responsabilidad legal y ética sobre el contenido generado.
- Caveat para producción: el autor publica el modelo a pesar de los fallos de sus propias puertas, por lo que se recomienda evaluar el comportamiento de rechazo en el dominio concreto antes de desplegarlo y añadir capas de seguridad externas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenferenceLabs/OFL-27B-Uncensored
- Modelo solo edición: https://huggingface.co/OpenferenceLabs/Qwen3.8-27B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Sitio de Openference: https://openference.com
- Documentación de Openference Labs: https://labs.openference.com
- Discord de la comunidad: https://discord.gg/tcPyZuwB9Y
