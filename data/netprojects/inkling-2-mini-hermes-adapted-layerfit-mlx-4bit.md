# netprojects/Inkling-2-Mini-hermes-adapted-LayerFit-MLX-4bit

## Resumen

Inkling-2-Mini-hermes-adapted-LayerFit-MLX-4bit es una cuantizacion en 4 bits mixta del modelo multimodal Inkling-2-Mini-hermes-adapted, publicada por el usuario netprojects. El modelo base procede de harness-hub y combina la arquitectura Inkling 2 (pipeline image-text-to-text) con una adaptacion LoRA de estilo Hermes ya fusionada en los pesos. Esta version concreta aplica el esquema LayerFit de cuantizacion por capas sobre los tensores de atencion adaptados en BF16, manteniendo el resto de tensores y activos del modelo original.

El resultado es un artefacto de 26.388.641.280 parametros (unos 26,4 mil millones) empaquetado en safetensors con un repositorio de 17,2 GB, pensado para ejecutarse sobre Apple Silicon mediante la libreria MLX y el servidor `mlx-vlm`. La relevancia practica esta en que permite desplegar un modelo multimodal conversacional de ese tamano en hardware de Apple con memoria unificada, sirviendo una API compatible con OpenAI.

La model card es explicitamente conservadora: los unicos resultados reportados son pruebas de humo (fixture de vision local, una llamada a herramienta via API compatible con OpenAI y un turno de seguimiento que usa el resultado de la herramienta). El autor advierte de que no se trata de una reproduccion de los benchmarks publicados de Hermes y recomienda usar la build mixta 4/8 bits como referencia. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Inkling 2 con adaptacion LoRA Hermes fusionada; no se detalla la variante interna |
| Parametros totales | 26.388.641.280 (segun safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits mixta (LayerFit por capas, no uniforme); existe build alternativa mixta 4/8 bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx) |
| Tamano del repositorio | 17,2 GB |
| Modelo base | harness-hub/Inkling-2-Mini-hermes-adapted |
| Pipeline | image-text-to-text |
| Libreria | mlx (probado con mlx-vlm==0.8.2) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna mas alla de que se trata de un modelo multimodal de tipo image-text-to-text basado en Inkling 2, con una adaptacion LoRA de Hermes ya fusionada en los pesos (tag `lora-merged`). No se especifican el numero de capas, la variante de atencion, ni si incorpora mecanismos como decodificacion especulativa; la model card menciona un "draft" empaquetado de origen upstream, lo que sugiere soporte de decodificacion especulativa, pero el autor indica que ese draft no fue validado para esta adaptacion.

Respecto al entrenamiento, no se aportan datos sobre numero de tokens, composicion del dataset ni si hubo RLHF o DPO en el modelo base. Lo unico documentado sobre el proceso de esta publicacion es la cuantizacion: los tensores de atencion adaptados en BF16 se cuantizaron al esquema LayerFit estandar, mientras que el resto de tensores y activos se preservaron. El archivo `autoquant-recipe.json` heredado describe el layout original y no una recalibracion del modelo adaptado, advertencia que el autor subraya explicitamente.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline conversational).
- Procesamiento de imagen y texto de entrada (image-text-to-text), con un fixture de vision local validado.
- Llamada a herramientas (tool calling / function calling) a traves de una API compatible con OpenAI, verificada en las pruebas de humo.
- Uso del resultado de una herramienta en un turno de seguimiento (flujo basico de agente de un solo paso).
- Adaptacion de estilo Hermes heredada del LoRA fusionado (formato de respuesta orientado a instrucciones y herramientas).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento extendido, audio u otras capacidades especiales: no disponibles.

## Casos de uso

- Asistente conversacional local en Mac: desplegado con `mlx_vlm.server` sobre Apple Silicon, sirve una API compatible con OpenAI para prototipos de chatbot con entrada de imagen y texto.
- Automatizacion de soporte con imagenes: el modelo puede recibir capturas de pantalla o fotos junto a la consulta del usuario y responder en el mismo turno, util para mesas de ayuda que reciben evidencia visual.
- Agente de un solo paso con herramientas: el flujo validado (llamada a herramienta y seguimiento con su resultado) encaja en asistentes que consultan una API externa (tiempo, calculo, busqueda) antes de responder.
- Prototipado offline en estacion de trabajo Apple: al ser un artefacto MLX de 17,2 GB, permite experimentar sin conexion ni dependencia de servicios en la nube.
- Evaluacion de cuantizacion: sirve como referencia para comparar el efecto de la cuantizacion 4 bits mixta frente a la build 4/8 bits en tareas de vision y tool calling.
- Base para ajuste fino ligero: al estar en formato MLX y con licencia Apache-2.0, puede partirse de el para adaptaciones LoRA adicionales orientadas a un dominio concreto.
- Integracion en pipelines de investigacion: util para reproducir experimentos de modelos multimodales en hardware de consumo Apple sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pruebas de humo: un fixture de vision local superado, una llamada a herramienta via API compatible con OpenAI y un turno de seguimiento que utiliza el resultado de la herramienta. El autor indica explicitamente que estas pruebas no reproducen las puntuaciones publicadas de Hermes.

| Prueba | Resultado reportado |
|---|---|
| Fixture de vision local | superado |
| Tool call via API OpenAI-compatible | superado |
| Turno de seguimiento con resultado de herramienta | superado |
| Benchmarks formales (MMLU, HumanEval, GSM8K, etc.) | no disponibles |

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 17,2 GB en safetensors de 4 bits mixtos; se necesita memoria unificada suficiente para los pesos mas el contexto y las activaciones. Como orientacion, un Mac con 24 GB o mas de memoria unificada es el minimo razonable, y 32 GB o mas da margen para contexto largo y procesamiento de imagen.
- GPU recomendadas: el artefacto esta construido para MLX sobre Apple Silicon (series M1/M2/M3/M4). No se documenta soporte para A100, H100 ni RTX 4090 en esta build.
- GPU de consumo: si, en Apple Silicon con memoria unificada suficiente; no se garantiza en GPUs NVIDIA consumer con este formato.
- Opciones de despliegue: `mlx_vlm.server` (probado con `mlx-vlm==0.8.2`), con endpoint compatible con OpenAI. No se documenta vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles.
- Nota: usar decodificacion estandar primero; el draft upstream empaquetado no fue validado para esta adaptacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-hermes-adapted-LayerFit-MLX-4bit (este) | 26,4 B | no disponible | safetensors MLX 4-bit mixto | Apache-2.0 | Solo Apple Silicon; pruebas de humo |
| Inkling-2-Mini-hermes-adapted-MLX-4-8bit (netprojects) | mismo base | no disponible | safetensors MLX 4/8-bit | Apache-2.0 | Build de referencia recomendada por el autor |
| harness-hub/Inkling-2-Mini-hermes-adapted (base) | mismo base | no disponible | BF16 | no disponible en esta informacion | Modelo sin cuantizar del que deriva |
| Otras alternativas multimodales de ~26 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables verificados |

## Limitaciones y advertencias

- La cuantizacion es mixta y por capas (LayerFit), no uniforme; el `autoquant-recipe.json` heredado no refleja una recalibracion del modelo adaptado, por lo que puede haber degradacion no medida en tareas especificas.
- Solo se han realizado pruebas de humo; no hay evaluacion cuantitativa de calidad, por lo que no debe asumirse el rendimiento publicado de Hermes.
- El draft de decodificacion especulativa incluido no fue validado para esta adaptacion; usar decodificacion estandar.
- Riesgo de alucinacion: inherente a los modelos generativos; no se aportan tasas medidas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados y limitaciones de contexto: no documentados.
- Compatibilidad restringida a MLX/Apple Silicon; no hay garantia de funcionamiento en otros runtimes.
- Licencia Apache-2.0 permite uso comercial, pero deben respetarse `LICENSE` y `NOTICE` para atribucion y modificaciones.
- El autor recomienda la build mixta 4/8 bits como referencia frente a esta de 4 bits.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-hermes-adapted-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/harness-hub/Inkling-2-Mini-hermes-adapted
- Build de referencia 4/8 bits: https://huggingface.co/netprojects/Inkling-2-Mini-hermes-adapted-MLX-4-8bit
