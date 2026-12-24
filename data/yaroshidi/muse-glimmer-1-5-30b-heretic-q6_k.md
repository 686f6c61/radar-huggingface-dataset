# yaroshidi/Muse-Glimmer-1.5-30B-Heretic-Q6_K

## Resumen

Muse-Glimmer-1.5-30B-Heretic-Q6_K es una version abliterada del modelo Qwen/Qwen4-v3, publicada por el usuario yaroshidi en Hugging Face. Se distribuye como un unico fichero GGUF cuantizado en Q6_K (22,9 GB de repositorio) y esta pensada para ejecutarse en llama.cpp, Ollama o LM Studio. La modificacion consiste en eliminar quirurgicamente las direcciones de representacion asociadas a rechazos y evasivas ("refusal/hedge") mediante tecnicas de ablation de direcciones, sin reentrenamiento ni fine-tuning adicional.

El modelo resuelve un problema concreto: obtener un modelo de razonamiento que no se niegue a responder ni introduzca matices de rechazo, manteniendo supuestamente la calidad de razonamiento del original. Es relevante para desarrolladores que despliegan modelos locales sin filtros de contenido corporativos, pero debe tratarse con cautela porque la model card contiene datos contradictorios (menciona 184B parametros y un quant Q5_K_M de 51,7 GB, mientras que el Hub declara 27,85 mil millones de parametros para un Q6_K de 22,9 GB) y la licencia es "other" heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla tipo MoE ni configuracion); etiqueta "qwen4" |
| Parametros totales | 27.854.794.240 segun metadatos del Hub (la model card afirma 184B y 30B+ en distintos puntos: datos contradictorios) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (este repo, 22,9 GB); la model card menciona ademas Q5_K_M (51,7 GB) y BF16 (112,8 GB) |
| Idiomas soportados | no disponible |
| Licencia | other (heredada de Qwen/Qwen4-v3) |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

No hay informacion detallada sobre la arquitectura interna ni sobre el dataset de entrenamiento del modelo base Qwen/Qwen4-v3 en la informacion proporcionada. La model card lo describe como un "30B+ reasoning model" con pesos abiertos, pero no especifica numero de capas, atencion, uso de MoE ni proceso de RLHF/DPO.

La innovacion tecnica destacada es el proceso denominado "heretic": se sondearon las direcciones de rechazo del modelo y se eliminaron de forma quirurgica de las matrices de pesos, sin reentrenar ni ajustar con datos. El autor afirma que el resto de pesos permanece intacto y que la capacidad de razonamiento se conserva. La toolchain usada es "Trainer Cockpit", con extraccion de direcciones y merge quirurgico.

## Capacidades

- Generacion de texto conversacional y razonamiento de multiples pasos, segun la model card ("same reasoning quality" que el base).
- Comportamiento sin rechazos ni evasivas: el modelo ha sido abliterado para eliminar direcciones de refusal/hedge.
- Compatible con llama.cpp, Ollama y LM Studio mediante GGUF.
- Etiqueta de "endpoints_compatible" en el Hub, orientada a despliegue conversacional.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo thinking: no disponibles.
- Multilingue: no disponible.

## Casos de uso

- Investigacion sobre abliteration y seguridad de modelos: util para comparar el efecto de eliminar direcciones de rechazo sobre la calidad del razonamiento y sobre la frecuencia de respuestas evasivas.
- Despliegue local en estaciones de trabajo: al ser un GGUF Q6_K de 22,9 GB, puede servirse con `llama-server` o `llama-cli` en maquinas con VRAM suficiente, sin dependencias de API externas.
- Generacion de texto en pipelines de automatizacion conversacional sin filtros: para tareas de contenido editorial, traduccion o resumen donde los rechazos del modelo base suponen friccion operativa.
- Evaluacion de riesgos: permite estudiar como se comporta un modelo de 27,85B parametros cuando se eliminan las barreras de refusal, como caso de estudio para politicas de moderacion.
- Prototipos de agentes conversacionales: la etiqueta "endpoints_compatible" y el formato GGUF facilitan integrarlo en servidores compatibles con OpenAI.
- Uso en entornos con restricciones de red: al ser pesos locales, funciona en instalaciones air-gapped con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 22,9 GB para el fichero Q6_K en disco; en inferencia se necesita aproximadamente esa cifra mas overhead de contexto (no detallado). La model card menciona 51,7 GB para el quant Q5_K_M, dato que no concuerda con el tamano del repo Q6_K.
- GPU recomendadas: segun la model card, un GB10 Spark de 128 GB o 2x GPU de 48 GB para el tamano indicado de 51,7 GB; para este repo de 22,9 GB cabria en GPUs consumer de 24 GB (RTX 4090/3090) con contexto reducido y offload parcial.
- Cabe en consumer GPU: probablemente si, en 24 GB, aunque no hay confirmacion del autor para Q6_K.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama, LM Studio; endpoint compatible segun tag del Hub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Heretic-Q6_K | 27,85B (Hub) / 184B (card, contradictorio) | no disponible | other | Hugging Face, GGUF |
| Qwen/Qwen4-v3 (base) | no disponible | no disponible | no disponible | Hugging Face |
| Otras variantes abliteradas del modelo base | no disponible | no disponible | no disponible | no disponible |

No hay datos de rendimiento ni de contexto para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card presenta datos incoherentes: nombre de repo "30B" y "Q6_K", metadatos del Hub 27,85B, pero el texto cita 184B parametros, Q5_K_M de 51,7 GB y BF16 de 112,8 GB. Hay que verificar el fichero real antes de usarlo.
- La model card incluye una seccion de precios ($49, $149, $299) para acceso o trabajos de ablation, lo que sugiere un modelo de negocio y no una publicacion abierta estandar; revisar condiciones antes de uso comercial.
- La licencia es "other" heredada del base: las restricciones comerciales concretas no estan disponibles y deben consultarse en la licencia de Qwen/Qwen4-v3.
- El modelo esta abliterado: se han eliminado barreras de rechazo, lo que aumenta el riesgo de generar contenido sensible o inapropiado y complica su uso en produccion sin moderacion adicional.
- Riesgo de alucinacion: no evaluado; no hay benchmarks ni datos de calidad.
- Idiomas soportados: no disponibles.
- Contexto maximo: no disponible; el despliegue en 24 GB limitara la ventana efectiva.
- Sin likes ni datos de validacion comunitaria (0 likes, 803 descargas); el soporte y mantenimiento del repositorio no estan garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/yaroshidi/Muse-Glimmer-1.5-30B-Heretic-Q6_K
- Modelo base: https://huggingface.co/Qwen/Qwen4-v3 (referenciado en la model card)
