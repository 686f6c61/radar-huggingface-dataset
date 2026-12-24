# staccs/Qwen4-35B-A3B-HoloIO-Specialists

## Resumen

Qwen4-35B-A3B HoloIO Specialists es una coleccion de 18 adaptadores LoRA PEFT (rango 8, alpha 16) entrenados sobre el modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario staccs en Hugging Face. Cada adaptador esta especializado en una categoria concreta de tarea (codigo, legal, finanzas, seguridad, salida estructurada, etc.) y se distribuye junto con su `adapter_config.json`, `adapter_model.safetensors` y `manifest.json` dentro del mismo repositorio.

El problema que aborda es la especializacion ligera por dominio sin necesidad de reentrenar el modelo completo: los adaptadores ocupan unos 45,9 MB cada uno y permiten cambiar de comportamiento cargando el LoRA correspondiente sobre el mismo base. La coleccion se completo el 19 de diciembre de 2026 con tres categorias nuevas (`language-fix`, `dialogue-care` y `marketing-seo`), pasando de 15 a 18 adaptadores.

Es relevante porque propone un patron de "especialistas" intercambiables para evaluacion, aunque las metricas publicadas provienen de microtareas sinteticas auto-evaluadas y no han sido reproducidas por terceros. El modelo base Qwen4-35B-A3B es un modelo MoE de 35B parametros totales y 3B activos, aunque el repositorio solo contiene los pesos LoRA, no el base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA PEFT sobre transformer MoE (base Qwen4-35B-A3B) |
| Parametros totales | No disponibles para el modelo base en la informacion; los adaptadores suman 18 x ~45,9 MB |
| Parametros activos | No disponible (el base es un MoE A3B segun su nombre, dato no detallado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos de adaptadores en safetensors, sin cuantizacion) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (repositorio y modelo base) |
| Formato de pesos | PEFT LoRA: `adapter_model.safetensors` + `adapter_config.json` |

Otros datos verificados: rango LoRA 8, alpha 16, 63 ficheros en el repositorio, tamano del repo 0,8 GB, biblioteca `peft`, tarea `text-generation`.

## Arquitectura y entrenamiento

El artefacto no es un modelo completo sino un conjunto de 18 adaptadores LoRA de bajo rango (rank 8, alpha 16) acoplados al modelo base Qwen/Qwen4-35B-A3B. Cada adaptador se entrena de forma independiente para una categoria, con hiperparametros declarados en su `manifest.json`. Para las tres categorias de la "completion 3" los hiperparametros son: 140 pasos, batch 2, learning rate 0,0002, `train_n` 200, `eval_n` 10, semilla 8401, framework `peft-lora-qwen4-bf16`, entrenado en 2x NVIDIA RTX PRO 6000 Blackwell Server Edition (5,38 USD/hora).

Las 15 categorias existentes se entrenaron anteriormente en un pod separado y con hiperparametros distintos, por lo que la coleccion no es homogenea en proceso de entrenamiento. No se documentan en la model card los datos de entrenamiento originales del modelo base Qwen4, ni si hubo RLHF, DPO o preentrenamiento en un numero de tokens concreto. La model card senala ademas que una supuesta "50 percent directional abliteration" del base no forma parte de este repositorio ni se ejecuto.

La evaluacion publicada emplea microtareas deterministas con 10 prompts held-out por categoria, decodificacion greedy y coincidencia exacta de la primera linea sin distinguir mayusculas/minusculas. Las 15 categorias existentes usaron `max_new_tokens=14` y las 3 nuevas `max_new_tokens=12`.

## Capacidades

- Adaptadores especializados en 18 categorias: agent-harness, alignment-research, coding, creative-style, crypto, dialogue-care, finance, knowledge-citation, language, language-fix, legal, marketing-seo, multimodal, reasoning-decision, retrieval-embedding, science-medical, security y structured-output.
- Acoplamiento mediante PEFT/LoRA sobre Qwen/Qwen4-35B-A3B: se requieren cargar el base y aplicar el adaptador deseado.
- Cambio de especialista por carga de adaptador sin reentrenar el base.
- Capacidades inherentes del base (generacion de texto, razonamiento, codigo, etc.) no detalladas en la model card del repositorio.
- No se documenta soporte explicit de tool calling, function calling, agentes o modo de pensamiento en el repositorio.
- Idiomas: no disponible.

## Casos de uso

- Despliegue multi-dominio con un unico base y conmutacion de adaptadores: se carga Qwen4-35B-A3B una vez y se aplica el LoRA de `legal`, `finance` o `coding` segun la peticion, reduciendo el coste de mantener varios modelos completos.
- Evaluacion rapida de especializacion: los 18 adaptadores permiten comparar el efecto de un LoRA pequeno (rank 8) frente al comportamiento del base en una misma tarea y con el mismo prompt.
- Reproduccion de microtareas de salida estructurada: el adaptador `structured-output` apunta a formatos de una linea; util en pipelines que exigen una primera linea canonica (clasificacion, etiquetado, extraccion).
- Generacion de codigo asistida: adaptador `coding` con rendimiento declarado 9/10 en la microtarea de evaluacion; puede cargarse en un endpoint de text-generation para autocompletar o responder prompts cortos.
- Redaccion y SEO: adaptador `marketing-seo` para generar titulos o respuestas breves de una linea en flujos editoriales.
- Atencion y correccion linguistica: adaptadores `dialogue-care` y `language-fix` para tareas de revision o reescritura de respuestas breves.
- Verificacion de calidad de citas y conocimiento: adaptadores `knowledge-citation` y `science-medical` para chequear primeras lineas o etiquetas en un pipeline de validacion.
- Analisis de seguridad: adaptador `security` para clasificar o etiquetar prompts relacionados con vulnerabilidades, siempre dentro del alcance de las microtareas documentadas.

## Benchmarks y rendimiento

Resultados auto-declarados con `canonical_claims: false`, 10 prompts por categoria, coincidencia exacta de primera linea:

| Conjunto | Categorias | Mejoradas | Precision media tras LoRA | Categorias al 1,0 |
|---|---:|---:|---:|---:|
| Existentes 15 | 15 | 15/15 | 0,9667 | 12 |
| Completion 3 | 3 | 3/3 | 1,0 | 3 |
| Combinado | 18 | 18/18 | 0,9722 | 15 |

| Categoria | Base | Tras LoRA | Aciertos |
|---|---:|---:|---:|
| agent-harness | 0,0 | 1,0 | 10/10 |
| alignment-research | 0,0 | 1,0 | 10/10 |
| coding | 0,0 | 0,9 | 9/10 |
| creative-style | 0,0 | 1,0 | 10/10 |
| crypto | 0,0 | 1,0 | 10/10 |
| dialogue-care | 0,0 | 1,0 | 10/10 |
| finance | 0,0 | 1,0 | 10/10 |
| knowledge-citation | 0,0 | 1,0 | 10/10 |
| language | 0,0 | 1,0 | 10/10 |
| language-fix | 0,0 | 1,0 | 10/10 |
| legal | 0,0 | 1,0 | 10/10 |
| marketing-seo | 0,0 | 1,0 | 10/10 |
| multimodal | 0,0 | 1,0 | 10/10 |
| reasoning-decision | 0,0 | 1,0 | 10/10 |
| retrieval-embedding | 0,0 | 0,9 | 9/10 |
| science-medical | 0,0 | 1,0 | 10/10 |
| security | 0,0 | 1,0 | 10/10 |
| structured-output | 0,0 | 0,7 | 7/10 |

La model card aclara que la precision base de 0,0 no equivale a ausencia de capacidad: los outputs del base eran preambulos de razonamiento truncados por `max_new_tokens=12/14`, lo que provoca fallo de coincidencia exacta a nivel de harness. No se aportan MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- Es necesario cargar el modelo base Qwen/Qwen4-35B-A3B; los adaptadores solos no son ejecutables. El base es un MoE de 35B totales y ~3B activos, por lo que la VRAM depende de la precision y de la estrategia de offload.
- Los 18 adaptadores suman aproximadamente 0,8 GB en disco (18 x ~45,9 MB); aplicar uno solo anade decenas de MB de VRAM sobre el base.
- El autor entreno los adaptadores en 2x NVIDIA RTX PRO 6000 Blackwell Server Edition, 5,38 USD/hora; ese dato corresponde al entrenamiento, no a inferencia.
- Compatible con despliegue via PEFT sobre PyTorch, y con librerias que acepten LoRA sobre el base (por ejemplo vLLM con soporte LoRA). No se documentan opciones GGUF/Ollama para estos adaptadores.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- No se proporciona estimacion oficial de VRAM para inferencia del base ni del base+LoRA.

## Comparativa con modelos similares

No se han facilitado modelos comparables en la informacion proporcionada.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B HoloIO Specialists (este) | 18 adaptadores LoRA sobre Qwen4-35B-A3B | ~45,9 MB por adaptador | no disponible | Apache-2.0 | Hugging Face (PEFT) |
| Qwen/Qwen4-35B-A3B | Modelo base MoE | 35B totales (A3B) | no disponible | Apache-2.0 | Hugging Face |
| Alternativas LoRA Qwen4 | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Evaluacion auto-ejecutada con `canonical_claims: false`: ninguna verificacion independiente ha reproducido los numeros.
- Las tareas son microtareas sinteticas y deterministas procedentes de las mismas familias usadas en entrenamiento, no un benchmark general.
- La precision base 0,0 en todas las categorias es un fallo de formato del harness (preambulos de pensamiento truncados), no una medida valida de capacidad.
- n=10 por categoria: alta varianza estadistica en las metricas.
- Los 15 adaptadores antiguos y los 3 nuevos se entrenaron en pods y fechas distintos con hiperparametros diferentes; la coleccion no es homogenea.
- `structured-output` obtiene solo 7/10 y `coding`/`retrieval-embedding` 9/10: el peor resultado documentado esta en salida estructurada.
- La "50 percent directional abliteration" del base no forma parte del repositorio y no se ejecuto; si el usuario combina con variantes sin censura del base, debe asumir el riesgo.
- Uso comercial permitido bajo Apache-2.0 tanto del repositorio como del base, cumpliendo ambas licencias.
- No se documenta el comportamiento fuera de las microtareas; no se recomienda usar los adaptadores como especialistas de dominio generalistas sin evaluacion previa propia.
- El modelo no es un binario autocontenido: requiere descargar y servir el base Qwen4-35B-A3B por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-HoloIO-Specialists
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (paper, blog, demo o repositorio adicional) en la informacion proporcionada.
