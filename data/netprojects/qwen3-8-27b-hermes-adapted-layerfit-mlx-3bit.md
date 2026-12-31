# netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-3bit

## Resumen

Qwen3.8-27B-hermes-adapted-LayerFit-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo harness-hub/Qwen3.8-27B-hermes-adapted, una adaptacion del Qwen3.8-27B de 27.000 millones de parametros orientada al agente Hermes. La publica netprojects (Paris Michalas) mediante su tecnica LayerFit, que asigna presupuesto de bits de forma no uniforme entre capas en lugar de aplicar la misma profundidad de cuantizacion a toda la red.

El resultado ocupa 13,1 GB en disco y esta pensado para Macs de 24 GB de memoria unificada con Apple Silicon, manteniendo el vision tower en bf16, una ventana de contexto de 262.000 tokens y la cabeza de prediccion multi-token (MTP) del modelo original en 8 bits. Es relevante porque permite ejecutar un modelo multimodal de 27B con contexto muy largo en hardware de consumo Apple, usando el stack estandar de MLX (mlx-lm, mlx-vlm, LM Studio).

La ficha se apoya exclusivamente en la informacion de la model card y de los metadatos de Hugging Face; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (etiqueta qwen3_5), con bloques de atencion y atencion lineal; vision tower incluido |
| Parametros totales | 27B (segun el nombre del modelo; recuento de parametros no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 262K tokens |
| Tipos de cuantizacion | 3 bits mixta por capa (LayerFit); vision tower en bf16; cabeza MTP en 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |
| Tamano en disco | 13,1 GB |
| Pipeline | image-text-to-text |
| Modelo base | harness-hub/Qwen3.8-27B-hermes-adapted |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-27B, un transformer multimodal con bloques de atencion estandar y de atencion lineal, adaptado por harness-hub para el agente Hermes. Esta version no reentrena el modelo: es una cuantizacion post-entrenamiento en MLX de 3 bits generada con LayerFit, una busqueda por capa que mide la degradacion de cada bloque (MLP, atencion, atencion lineal, embeddings y cabeza de salida) a baja precision y reparte el presupuesto de bits donde mas reduce el error.

Segun la model card, con el mismo tamano y el mismo test, LayerFit 3-bit alcanza un 88,7% de acuerdo top-1 con bf16 y un error KL de 0,0905, frente al 84,3% y 0,1471 de una cuantizacion estandar de 3 bits (un 38% menos de error KL). La receta exacta de bits esta en `layerfit-recipe.json`. Se conserva la cabeza de prediccion multi-token (MTP) en 8 bits, que permite decodificacion especulativa usando el propio modelo como draft. No se publican datos sobre tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO.

## Capacidades

- Generacion de texto conversacional en un modelo multimodal image-text-to-text.
- Razonamiento con modo thinking (la model card menciona etiquetas think; el test de thinking pasa 2/2).
- Generacion de codigo y resolucion de problemas matematicos (GSM8K-50: 45/50 con thinking desactivado).
- Tool calling y function calling: el test de tool call y coding pasa 3/3.
- Uso como agente y razonamiento multi-paso, al estar adaptado al agente Hermes.
- Entrada de imagenes mediante el vision tower en bf16.
- Contexto largo de hasta 262.000 tokens.
- Decodificacion especulativa con la cabeza MTP incluida.
- Idiomas soportados: no disponible.

## Casos de uso

- Agentes autonomos en local: el modelo esta adaptado al agente Hermes y soporta tool calling, por lo que puede ejecutar bucles de planificacion y llamadas a herramientas en un Mac de 24 GB sin depender de la nube.
- Asistente de programacion en el portatil: con 262K de contexto puede cargar repositorios o ficheros largos y generar codigo; el test de coding y tool call pasa 3/3.
- Analisis de documentos e imagenes: al conservar el vision tower en bf16 y el pipeline image-text-to-text, sirve para describir capturas, diagramas o paginas escaneadas junto a texto.
- Razonamiento matematico asistido: GSM8K-50 con 45/50 aciertos sin thinking lo hace util para resolver problemas paso a paso en local.
- Procesamiento de conversaciones largas: la ventana de 262K tokens permite resumir hilos extensos o contratos completos en una sola pasada, aunque en 24 GB habra que vigilar el uso de memoria.
- Integracion en LM Studio o mlx-lm/mlx-vlm: al ser formato MLX estandar, se carga con las herramientas habituales para prototipado rapido en Apple Silicon.
- Generacion acelerada con MTP: usar la cabeza de prediccion multi-token como draft model reduce la latencia en tareas de generacion larga como escribir funciones o documentacion.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| GSM8K-50 (thinking off) | 45/50 |
| Tool call y coding | 3/3 (pass) |
| Thinking | 2/2 (pass) |
| Entrada de imagen | mismo vision tower que el build de 4 bits (verificado alli) |
| Acuerdo top-1 con bf16 (LayerFit 3-bit) | 88,7% |
| Error KL (LayerFit 3-bit) | 0,0905 |
| Acuerdo top-1 con bf16 (3-bit estandar) | 84,3% |
| Error KL (3-bit estandar) | 0,1471 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible; para los resultados del publicador hay que consultar la card del modelo base.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 13,1 GB de pesos en disco; la model card indica que el build esta pensado para Macs de 24 GB, dejando margen para macOS y prompts largos.
- GPU recomendadas: Apple Silicon con 24 GB de memoria unificada (serie M con 24 GB o superior). No se mencionan GPU NVIDIA.
- Cabe en GPU de consumo: si, en Macs de 24 GB; existe un build de 2-bit de 9,1 GB para 16 GB (solo texto) y uno de 2,5-bit de 11,5 GB como opcion ajustada para 16 GB.
- Opciones de despliegue: mlx-lm, mlx-vlm, LM Studio; el formato es MLX estandar.
- Ajuste adicional: para el modo stretch en 16 GB se sugiere `sudo sysctl iogpu.wired_limit_mb=12800` y cerrar aplicaciones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-hermes-adapted-LayerFit-MLX-3bit | 27B | 262K | 3-bit LayerFit MLX, 13,1 GB | Apache-2.0 | Vision tower bf16, MTP 8-bit, para Mac 24 GB |
| Qwen3.8-27B-hermes-adapted-LayerFit-MLX-4bit | 27B | 262K | 4-bit LayerFit MLX, 16,5 GB | Apache-2.0 | Mismo modelo, para Mac 32 GB |
| Qwen3.8-27B-hermes-adapted-LayerFit-MLX-2bit | 27B | 262K | 2-bit LayerFit MLX, 9,1 GB | Apache-2.0 | Solo texto, para Mac 16 GB |
| harness-hub/Qwen3.8-27B-hermes-adapted | 27B | no disponible | bf16 | Apache-2.0 | Modelo base sin cuantizar |

No se dispone de datos de modelos de otros fabricantes para comparar en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce perdida de precision: el acuerdo top-1 con bf16 es del 88,7%, no del 100%.
- El recuento de parametros de 27B procede del nombre del modelo y no esta verificado por Hugging Face.
- No se publican idiomas soportados ni evaluaciones multilingues.
- No hay benchmarks estandar publicados (MMLU, HumanEval); solo pruebas internas del autor (GSM8K-50, tool call, thinking).
- En Macs de 24 GB, los prompts muy largos pueden agotar la memoria; la model card recomienda limitar el prompt a unos pocos miles de tokens en configuraciones ajustadas.
- La licencia Apache-2.0 permite uso comercial, pero el modelo no esta afiliado a Alibaba Cloud, al equipo Qwen ni a harness-hub; LayerFit es marca registrada de NetProjects.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada.
- El modelo esta orientado a Apple Silicon; no hay builds para CUDA en esta publicacion.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/harness-hub/Qwen3.8-27B-hermes-adapted
- Build 2-bit: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-2bit
- Build 2,5-bit: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-2.5bit
- Build 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-4bit
- Build 6-bit: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-8bit
- Coleccion LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Web del autor: https://netprojects.com
