# NJURuizeMa/LiveDeck-27B-SFT

## Resumen

LiveDeck-27B-SFT es un checkpoint de ajuste fino supervisado (SFT) derivado de Qwen/Qwen3.8-27B, desarrollado por NJURuizeMa en el marco del proyecto Code2LiveDeck. Su proposito es actuar como politica dentro de un bucle de agente que genera presentaciones HTML dinamicas a partir de instrucciones y material visual. No es un modelo de chat generalista: esta especializado en la produccion de codigo HTML de diapositivas, su ejecucion en navegador y la revision iterativa a partir de capturas de pantalla y retroalimentacion de ejecucion.

El modelo conserva la arquitectura multimodal del base (identificada como `Qwen3_5ForConditionalGeneration`, tipo `qwen3_5`), con torre de vision y alineador multimodal congelados durante el entrenamiento; solo se actualizaron los parametros del modelo de lenguaje. Cuenta con 27.781.427.952 parametros totales en BF16 y un contexto de entrenamiento de 131.072 tokens, ampliable en servicio hasta 163.840.

Es relevante ahora porque aborda una tarea poco cubierta por los modelos generalistas: la generacion agentica de artefactos interactivos (presentaciones) con soporte de tool calling, vision y contexto largo, todo bajo licencia Apache 2.0 y con pesos completos en safetensors, lo que facilita su integracion en pipelines propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, tipo qwen3_5) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens en entrenamiento; 163.840 en configuracion de servicio |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16; no se listan GGUF ni otras) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (12 shards), BF16 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B y hereda su configuracion multimodal: torre de vision, alineador multimodal y modelo de lenguaje. Durante el SFT se realizo un ajuste de parametros completos unicamente del modelo de lenguaje, manteniendo congelados la torre de vision y el alineador. El entrenamiento consistio en 3 epocas de ajuste supervisado, con un paso final de entrenamiento en 478, longitud de secuencia de 131.072 tokens y empaquetado de secuencias (sequence packing). El checkpoint se publica como pesos completos en 12 shards de safetensors en BF16, no como adaptador separado.

La exportacion registra Transformers `5.8.0.dev0`, por lo que se requiere un runtime compatible con la arquitectura `Qwen3_5ForConditionalGeneration`. El template de chat incluido opera por defecto en modo no-thinking salvo que se active explicitamente `enable_thinking`, y admite mensajes de herramienta e inputs multimodales. El modelo esta pensado para ejecutarse dentro de un bucle de agente externo que define herramientas, gestiona ficheros, ejecuta el HTML generado, renderiza diapositivas en navegador y devuelve capturas y feedback de ejecucion.

## Capacidades

- Generacion de codigo HTML para presentaciones dinamicas e interactivas.
- Razonamiento multimodal: procesa imagenes y texto (pipeline image-text-to-text).
- Tool calling / function calling, con parser `qwen3_coder` en vLLM.
- Operacion como politica de agente en bucles multi-paso con revision iterativa.
- Revision de artefactos a partir de capturas de pantalla y feedback de ejecucion del navegador.
- Soporte de contexto largo (hasta 131.072 tokens de entrenamiento).
- Capacidades multilingues limitadas a ingles y chino.
- Modo thinking opcional mediante `enable_thinking`.

## Casos de uso

- Generacion agentica de presentaciones: el modelo produce HTML de diapositivas que un agente externo ejecuta y renderiza; el modelo itera sobre las capturas devueltas para corregir layout y contenido.
- Automatizacion de informes visuales: a partir de datos e imagenes de entrada, genera decks HTML que pueden exportarse o publicarse sin editor manual.
- Integracion en pipelines de CI/CD de contenido: el HTML generado se valida ejecutandolo en navegador headless y el feedback se reinyecta al modelo para refinamiento automatico.
- Asistentes de documentacion tecnica: convierte especificaciones y diagramas en presentaciones navegables con tool calling para consultar ficheros del repositorio.
- Prototipado rapido de material de formacion: genera diapositivas interactivas con contexto largo suficiente para incorporar documentacion extensa como entrada.
- Revision automatizada de decks existentes: dado un HTML y capturas de render, el modelo propone correcciones de estructura, estilo y contenido.
- Generacion multimodal guiada por imagenes: incorpora capturas o graficos como referencia visual para construir diapositivas coherentes con el material original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no realiza ninguna afirmacion cuantitativa de rendimiento para este checkpoint y que la pagina del proyecto solo ofrece ejemplos cualitativos interactivos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55,6 GB solo para pesos, mas memoria para KV cache y activaciones; el repo ocupa 55,6 GB.
- La configuracion de servicio de referencia usa `--tensor-parallel-size 4`, es decir, cuatro GPU.
- GPU recomendadas: A100 80 GB o H100 en configuracion multi-GPU (4 unidades segun el ejemplo del autor); no se especifican modelos consumer.
- No cabe en una GPU consumer de 24 GB en BF16; no se documentan cuantizaciones alternativas.
- Despliegue recomendado: vLLM con soporte de `Qwen3_5ForConditionalGeneration` y parser `qwen3_coder`, con `--enable-auto-tool-choice` y `--max-model-len 163840`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LiveDeck-27B-SFT | 27,78 B | 131.072 (entrenamiento) / 163.840 (servicio) | Generacion agentica de presentaciones HTML | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27,78 B | no disponible | Modelo multimodal generalista | Apache 2.0 (heredada) | Hugging Face |
| Alternativas especializadas en generacion de presentaciones | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no reproduce el flujo completo con una peticion de chat ordinaria: requiere un agente externo que ejecute las herramientas y devuelva resultados.
- El parseo de tool calls no ejecuta herramientas por si mismo; la aplicacion debe implementar la ejecucion.
- Idiomas soportados limitados a ingles y chino; no se garantiza calidad en castellano.
- No se han publicado benchmarks, por lo que el rendimiento cuantitativo es desconocido.
- Riesgo de alucinacion en contenido generado no verificado; el bucle de agente con feedback de ejecucion mitiga parcialmente este riesgo.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Requiere runtime con soporte de la arquitectura `Qwen3_5ForConditionalGeneration` (Transformers 5.8.0.dev0 o compatible); versiones anteriores pueden no cargar el modelo.
- El template de chat opera en modo no-thinking por defecto; el comportamiento cambia si se activa `enable_thinking`.
- La licencia Apache 2.0 cubre el modelo, pero no determina las licencias del codigo de agente, datasets o assets del proyecto, que se publican por separado.
- El limite de 163.840 tokens es una configuracion de runtime; el entrenamiento se realizo con 131.072 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NJURuizeMa/LiveDeck-27B-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Pagina del proyecto y demos interactivas: https://ruize-ma.github.io/Code2LiveDeck/
- Repositorio del proyecto: https://github.com/Ruize-Ma/Code2LiveDeck
- Paper en arXiv: https://arxiv.org/abs/2612.11425
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2612.11425
