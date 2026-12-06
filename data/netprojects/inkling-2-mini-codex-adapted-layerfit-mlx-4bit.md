# netprojects/Inkling-2-Mini-codex-adapted-LayerFit-MLX-4bit

## Resumen

Inkling-2-Mini-codex-adapted-LayerFit-MLX-4bit es una cuantizacion en 4 bits para MLX del modelo multimodal Inkling 2 Mini de Thinking Machines, adaptado previamente con un LoRA orientado a tareas de tipo Codex (generacion y edicion de codigo asistida por agente). El autor de esta version, netprojects, ha fusionado los 96 pesos de atencion del adaptador en BF16 y los ha recuantizado dentro del layout LayerFit original (atencion afina de 8 bits, tamano de grupo 64 para esos objetivos), produciendo un checkpoint autonomo que no requiere cargar el adaptador por separado.

El modelo resuelve el problema de desplegar una variante especializada en codigo y uso agentico sobre hardware Apple Silicon sin necesidad de infraestructura CUDA. Con 26.388.641.280 parametros totales (unos 26,4 mil millones) y un repositorio de 17,2 GB, esta pensado para ejecutarse localmente mediante `mlx-vlm` y exponer una API compatible con OpenAI. El pipeline declarado es image-text-to-text, por lo que conserva capacidades de vision heredadas del modelo base.

Es relevante ahora porque combina tres tendencias: la cuantizacion mixta con recetas autoquant, la fusion de adaptadores LoRA en checkpoints standalone y el soporte nativo de MLX para modelos multimodales en Apple Silicon. La licencia Apache 2.0 facilita su uso comercial, aunque la validacion publicada por el autor se limita a comprobaciones de humo (smoke checks) y no a una evaluacion de calidad frente al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con layout LayerFit; atencion en 8 bits afina, grupo 64; checkpoint de precision mixta |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (checkpoint principal) con atencion recuantizada a 8 bits afina; receta autoquant heredada (`autoquant-recipe.json`) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX); libreria `mlx` / `mlx-vlm` |
| Modelo base | harness-hub/Inkling-2-Mini-codex-adapted |
| Modelo original | Thinking Machines Inkling 2 Mini |
| Tamano del repositorio | 17,2 GB |
| Descargas | 71 |
| Likes | 0 |
| Fecha de creacion | 2026-12-03 |
| Ultima actualizacion | 2026-12-05 |

## Arquitectura y entrenamiento

El checkpoint deriva de Inkling 2 Mini, un modelo multimodal de Thinking Machines, sobre el que Harness Hub aplico un LoRA especializado en tareas de tipo Codex (generacion de codigo, uso de herramientas y flujos agenticos). NetProjects ha fusionado los 96 pesos de atencion del adaptador en BF16 y los ha recuantizado dentro del layout LayerFit original: atencion en 8 bits afina con tamano de grupo 64 para esos objetivos concretos, manteniendo el resto del checkpoint en 4 bits. El resultado es un modelo de precision mixta que no necesita cargar un adaptador externo.

La receta de cuantizacion (`autoquant-recipe.json`) describe la asignacion heredada del checkpoint stock, no una calibracion nueva realizada sobre este adaptador. Se preservan la torre de vision, el tokenizador, la plantilla de chat y los activos de borrador (draft) del modelo upstream. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se detalla la innovacion concreta del mecanismo LayerFit mas alla de la asignacion de precision por capa.

## Capacidades

- Generacion de texto conversacional multi-turno mediante API compatible con OpenAI.
- Generacion y edicion de codigo orientada a flujos de tipo Codex gracias al LoRA fusionado.
- Entrada de imagen y texto (pipeline image-text-to-text), con torre de vision preservada.
- Soporte de tool calling / function calling: la validacion local cubre una llamada estructurada con argumentos exactos y un turno posterior que usa el resultado de la herramienta.
- Uso agentico de varios pasos y razonamiento encadenado con herramientas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Decodificacion especulativa: el borrador upstream incluido no fue validado contra esta adaptacion, por lo que el autor recomienda arrancar sin ella.

## Casos de uso

- Asistencia de codigo en local sobre Apple Silicon: el modelo puede generar y revisar fragmentos de codigo directamente en un Mac con `mlx-vlm`, sin GPU dedicada, aprovechando el checkpoint de 4 bits y la API compatible con OpenAI.
- Agentes de edicion de repositorio: al soportar tool calling con argumentos estructurados, encaja en bucles de agente que leen ficheros, aplican parches y verifican resultados paso a paso.
- Integracion en pipelines de CI/CD: se puede levantar un servidor local en `127.0.0.1:8000` y consumir el endpoint `/v1` desde scripts de linting, revision de diffs o generacion de tests.
- Analisis de capturas y diagramas tecnicos: la torre de vision permite enviar imagenes junto con texto, por ejemplo capturas de errores o diagramas de arquitectura, para obtener explicaciones o codigo asociado.
- Prototipado de asistentes conversacionales con contexto multi-turno: la plantilla de chat preservada y la API OpenAI facilitan integrar el modelo en interfaces de chat existentes.
- Evaluacion comparativa de adaptadores Codex: al ser un merge standalone, sirve para probar el efecto del LoRA de Harness Hub frente al modelo base sin gestionar adaptadores separados.
- Despliegue de demostraciones privadas: al ejecutarse en local y bajo licencia Apache 2.0, es adecuado para entornos donde no se pueden enviar datos a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que las puntuaciones del benchmark agentico upstream no fueron revalidadas y que las comprobaciones realizadas (fixture de vision, prueba de API con tool call estructurado y turno de seguimiento) son smoke checks, no una clasificacion de calidad.

## Requisitos de hardware

- VRAM equivalente: el repositorio ocupa 17,2 GB, por lo que se necesita memoria unificada suficiente para cargar el checkpoint de 4 bits mas los buffers de inferencia; en la practica, un Mac con 24 GB o mas de memoria unificada es el minimo razonable, y 32 GB o mas da margen para contexto largo y vision.
- GPU recomendadas: Apple Silicon (series M1, M2, M3 y M4, preferiblemente variantes Pro, Max o Ultra). No esta pensado para CUDA; el formato es MLX.
- Cabe en GPU de consumo: si, en Macs con memoria unificada suficiente; no aplica a GPUs NVIDIA de consumo en este formato.
- Opciones de despliegue: `mlx-vlm` (probado con `mlx-vlm==0.8.2`), servidor `mlx_vlm.server` con endpoint compatible con OpenAI, y cualquier cliente que consuma la API en `http://127.0.0.1:8000/v1`.
- Latencia y throughput: no disponibles. El autor recomienda arrancar sin decodificacion especulativa porque el borrador upstream no fue validado contra esta adaptacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| netprojects/Inkling-2-Mini-codex-adapted-LayerFit-MLX-4bit | 26,4 B | no disponible | MLX safetensors 4 bits | apache-2.0 | Merge LoRA Codex, solo Apple Silicon |
| harness-hub/Inkling-2-Mini-codex-adapted | no disponible | no disponible | safetensors | no disponible | Modelo base con adaptador Codex, sin cuantizar para MLX |
| Thinking Machines Inkling 2 Mini | no disponible | no disponible | no disponible | no disponible | Modelo original multimodal |
| netprojects/Inkling-2-Mini-MLX-4-8bit | no disponible | no disponible | MLX safetensors | no disponible | Checkpoint stock de atencion usado como fuente del layout LayerFit |

Los datos de parametros, contexto y rendimiento de las alternativas no estan disponibles en la informacion proporcionada, por lo que la comparativa se limita a formato, licencia y relacion de derivacion.

## Limitaciones y advertencias

- Validacion limitada: el autor solo realizo smoke checks (fixture de vision, tool call estructurado y seguimiento). No se reejecuto el cliente Codex ni se revalidaron las puntuaciones del benchmark agentico upstream.
- Sin benchmarks de calidad: no hay datos que permitan comparar el rendimiento de este merge con el modelo base o con el original.
- Decodificacion especulativa desaconsejada: el borrador upstream incluido no fue validado contra esta adaptacion, lo que puede degradar la calidad si se activa.
- Receta autoquant heredada: `autoquant-recipe.json` describe la asignacion del checkpoint stock, no una calibracion nueva; la recuantizacion de los pesos de atencion puede introducir diferencias respecto al adaptador original en BF16.
- Idiomas y contexto no documentados: se desconoce la cobertura linguistica y la longitud de contexto efectiva.
- Sesgos y alucinacion: no hay informacion especifica sobre sesgos conocidos; como todo modelo generativo, existe riesgo de alucinacion, especialmente en afirmaciones factuales y en codigo no verificado.
- Dependencia de plataforma: el formato MLX limita el despliegue a Apple Silicon; no es portable a CUDA sin conversion adicional.
- Licencia Apache 2.0: permite uso comercial, pero exige conservar `LICENSE` y `NOTICE` con la atribucion y las modificaciones, tal como indica el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-codex-adapted-LayerFit-MLX-4bit
- Modelo base (adaptado con Codex): https://huggingface.co/harness-hub/Inkling-2-Mini-codex-adapted
- Revision concreta del adaptador LoRA fusionado: https://huggingface.co/harness-hub/Inkling-2-Mini-codex-adapted/tree/a82c463b5c7715d35baed9a9d58b155756c84ef5
- Checkpoint stock de atencion usado como fuente: https://huggingface.co/netprojects/Inkling-2-Mini-MLX-4-8bit
- Revision concreta del checkpoint stock: https://huggingface.co/netprojects/Inkling-2-Mini-MLX-4-8bit@493859941fcdecc60a8357571a49f191bb337d8d
- Libreria `mlx-vlm`: https://github.com/Blaizzy/mlx-vlm
