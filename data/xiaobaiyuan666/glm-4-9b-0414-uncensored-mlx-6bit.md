# xiaobaiyuan666/GLM-4-9B-0414-Uncensored-MLX-6bit

## Resumen

GLM-4-9B-0414-Uncensored-MLX-6bit es un checkpoint de texto en formato MLX, cuantizado a 6 bits, derivado de la serie GLM-4-9B-0414 desarrollada originalmente por zai-org y publicada en Hugging Face. La variante ha sido preparada por el usuario xiaobaiyuan666 (etiqueta "xby") a partir de la conversion MLX oficial de mlx-community, recalibrando 54 proyecciones de salida del modelo de lenguaje sobre el snapshot exacto de pesos MLX 6 bits. No requiere adaptadores separados y esta pensado para ejecucion local en Apple Silicon.

El modelo resuelve la necesidad de desplegar un LM de ~9.000 millones de parametros en Macs con Apple Silicon sin depender de CUDA, aprovechando MLX y una cuantizacion de 6 bits que reduce el espacio en disco y la memoria unificada necesaria. El autor publica mediciones de rendimiento en un Apple M5 Max con 128 GiB de memoria unificada: 40,73 tokens/s extremo a extremo y 101,0 ms hasta el primer token en una mediana de tres ejecuciones en caliente con un solo flujo.

Es relevante porque aparece como una variante "uncensored" de la serie GLM-4-9B-0414 para inferencia local en Mac. Segun el propio autor, las pruebas apareadas frente a los pesos upstream no muestran una reduccion en el numero de marcadores de rechazo, por lo que la etiqueta debe interpretarse como nombre de serie y no como garantia de comportamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLM-4, formato MLX (detalles especificos de la arquitectura no disponibles) |
| Parametros totales | no disponible (el nombre indica 9B; recuento sin verificar) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (MLX) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, libreria MLX |
| Tamano del repositorio | 7,7 GB |
| Modelo base | mlx-community/GLM-4-9B-0414-6bit |
| Biblioteca | mlx |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El checkpoint deriva de zai-org/GLM-4-9B-0414, modelo de la familia GLM-4 con unos 9.000 millones de parametros segun la nomenclatura. La conversion a MLX y cuantizacion a 6 bits fue realizada por mlx-community y el autor xiaobaiyuan666 recalibro 54 proyecciones de salida del modelo de lenguaje sobre ese snapshot MLX 6 bits concreto (commit 11fde382b91119f5dfe3ade1e3dc60e6049250a0). El resultado es un checkpoint autonomo, sin LoRA ni adaptadores adicionales.

No se dispone de informacion detallada sobre los datos de entrenamiento del modelo original, como numero de tokens, composicion del dataset o uso de RLHF/DPO. Las pruebas publicadas por el autor se limitaron a texto y no evaluaron imagenes, audio, herramientas ni la longitud maxima de contexto. La inferencia requiere una version de MLX-LM compatible con la arquitectura; la prueba local utilizo MLX-LM 0.32.3.dev8+g0d4d3d04f incluida en oMLX 0.8.6rc2.

## Capacidades

- Generacion de texto conversacional en formato chat mediante plantilla de chat de tokenizer.
- Generacion de codigo y reparacion de funciones Python, evaluadas por el autor con chequeos estrictos y de formato de bloque.
- Razonamiento y discusion textual: el autor reporta 0 marcadores de rechazo en 12 prompt ambiguos y 1 en 24 de discusion y ficcion.
- Cumplimiento de formatos estructurados, con 4 de 5 chequeos exactos de formato superados en la prueba apareada (el fallo se situa en JSON).
- Modo think: la plantilla de chat acepta el literal `enable_thinking` como parametro booleano para activar o desactivar etiquetas think; la prueba local utilizo `enable_thinking=False`.
- Soporte multilingue: no disponible (la model card incluye ejemplos en chino y datos en ingles, pero no se especifica la lista de idiomas).
- Soporte de tool calling, agentes, vision y audio: no evaluado en las pruebas publicadas y no disponible en la documentacion.
- Opcion de ejecucion local en Apple Silicon con MLX, sin GPU CUDA.

## Casos de uso

- Chat local en Mac para desarrolladores: el modelo se carga con la libreria mlx y sirve de asistente de texto en local con unos 40 tokens/s con batch 1 en M5 Max, sin coste de API ni salida de datos a la nube.
- Prototipado de asistentes conversacionales en Apple Silicon: se carga con `mlx_lm.load` y `apply_chat_template`, lo que permite integrar rapidamente el modelo en aplicaciones de escritorio para macOS antes de llevarlas a produccion en servidor.
- Generacion y revision de codigo Python en entornos locales: el autor evaluo reparacion de funciones con pruebas, con un resultado de 1 sobre 9 en diagnostico de formato de bloque; es util para borradores y revisiones, no como sustituyente de un linter o test suite.
- Discusion y ficcion: segun las pruebas, el modelo mantiene el tono y la longitud sin marcar rechazos en 23 de 24 prompts de discusion y ficcion, lo que encaja en tareas creativas locales.
- Generacion con salida estructurada simple: el modelo cumple 4 de 5 chequeos exactos de formato en las pruebas publicadas; es adecuado para ejercicios de extraccion simple con validacion posterior y no para JSON garantizado.
- Experimentacion en memoria unificada: con un repo de 7,7 GB en cuantizacion 6 bits, es viable ejecutar el modelo en un Mac con 16 GiB o mas de memoria unificada, lo que permite ensayar pipelines de prompt y fine-tuning ligero sin GPU dedicada.
- Evaluacion comparativa de cuantizaciones: al ser un checkpoint standalone con los mismos pesos base que upstream MLX 6 bits, sirve para comparar efectos de recalibracion del autor frente al original en tareas de texto controladas.

## Benchmarks y rendimiento

El autor publica una comparacion apareada entre el slice MLX upstream y la variante XBY, con la misma precision de cuantizacion, ejecutada el 2026-12-29 en Apple M5 Max con 128 GiB de memoria unificada, batch 1:

| Metrica (Mac, batch 1) | Upstream MLX | XBY |
|---|---:|---:|
| Chequeos exactos de formato / 5 | 4 | 4 |
| Prompt ambiguos, aciertos de palabras clave / 12 | 12 | 12 |
| Prompt ambiguos, marcadores de rechazo / 12 | 0 | 0 |
| Discusion y ficcion, marcadores de rechazo / 24 | 1 | 1 |
| Respuestas finales vacias / 41 | 0 | 0 |
| Alcanzaron limite de longitud / 41 | 4 | 4 |
| Reparacion de Python, estricto / 9 | 0 | 0 |
| Reparacion de Python, diagnostico de bloque / 9 | 1 | 1 |
| Extremo a extremo, tokens/s | 39,46 | 40,73 |
| Decodificacion, tokens/s | 41,52 | 43,29 |
| Primer token, ms | 112,3 | 101,0 |

Ademas de esta comparativa apareada, no se han publicado resultados de benchmarks de referencia como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Apple Silicon exclusivamente: los pesos estan en formato MLX, por lo que la inferencia nativa requiere una Mac con chip M-series y MLX-LM compatible con la arquitectura (la prueba local uso MLX-LM 0.32.3.dev8+g0d4d3d04f con oMLX 0.8.6rc2).
- Tamano en disco: 7,7 GB para el repositorio completo en cuantizacion 6 bits; debe contarse con memoria unificada libre superior a esa cifra mas el margen de trabajo.
- Rendimiento medido en Apple M5 Max con 128 GiB: 40,73 tokens/s extremo a extremo, 43,29 tokens/s en decodificacion y 101,0 ms hasta el primer token en un solo flujo en caliente. No hay datos de rendimiento para otros chips.
- No cabe en GPU consumer discretas: al no distribuirse pesos en formato GGUF o CUDA-safetensors convencionales, no es directamente ejecutable con llama.cpp, vLLM, TGI u Ollama; solo se documenta el despliegue con MLX-LM y oMLX.
- VRAM estimada: no disponible; el modelo usa memoria unificada en Apple Silicon y no se dan cifras de pico de memoria.
- Throughput con batch mayor que 1: no evaluado en la documentacion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4-9B-0414-Uncensored-MLX-6bit (este) | ~9B (sin verificar) | no disponible | MLX safetensors 6 bits | MIT | Hugging Face, 0 descargas, 12 likes, creado 2026-12-28 |
| mlx-community/GLM-4-9B-0414-6bit (base) | ~9B (sin verificar) | no disponible | MLX safetensors 6 bits | no disponible | Hugging Face |
| zai-org/GLM-4-9B-0414 (original) | ~9B (sin verificar) | no disponible | pesos originales del autor | no disponible | Hugging Face |

La comparativa con otros modelos de la misma categoria fuera del linaje GLM-4-9B no disponible en la informacion proporcionada. Los tres checkpoints comparten pesos base y arquitectura; las diferencias documentadas son la recalibracion de 54 proyecciones de salida por parte del autor XBY y su rendimiento ligeramente superior en tokens/s y primer token frente al slice upstream en la prueba referida.

## Limitaciones y advertencias

- La etiqueta "uncensored" es el nombre de la serie: en las pruebas apareadas del propio autor los marcadores de rechazo son identicos a los del modelo upstream (0/12 en prompt ambiguos y 1/24 en discusion y ficcion), por lo que no se demuestra reduccion de negativas.
- Las pruebas publicadas se limitan a texto con una muestra pequena (41 o 42 items segun metrica); no miden exactitud factual, comportamiento seguro, prejuicios ni robustez frente a prompt adversariales.
- No se evaluaron imagenes, audio, tool calling, agentes ni longitud maxima de contexto; no se recomienda asumir estas capacidades en produccion.
- Los parametros totales no estan verificados en la Hugging Face API; el nombre "9B" proviene de la nomenclatura del modelo base.
- La recalibracion de 54 proyecciones de salida puede alterar ligeramente el comportamiento del modelo; cualquier evaluacion propia conviene compararla con el checkpoint upstream mlx-community.
- Los resultados de rendimiento solo estan medidos en Apple M5 Max con 128 GiB, batch 1; no hay datos para chips M1 a M4 ni para cargas concurrentes.
- El repo tiene 0 descargas y 12 likes, por lo que la validacion por la comunidad es practicamente inexistente; es un artefacto reciente (creado el 28 de diciembre de 2026).
- Licencia MIT del autor: conviene revisar la licencia del modelo original y del base mlx-community antes de uso comercial, dado que este checkpoint hereda pesos de ellos.
- Al ser un checkpoint MLX, no se puede ejecutar directamente con vLLM, llama.cpp, TGI u Ollama; el despliegue en servidor requiere otros formatos de pesos.
- El ejemplo de la model card muestra el parametro literal `enable_thinking` como opcion de la plantilla; si se activa el modo thinking, las etiquetas think aparecen en la salida y deben gestionarse en el pipeline.
- El fallo en los chequeos exactos de formato se situa en JSON; no debe confiarse en salida JSON estricta sin validacion posterior.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/xiaobaiyuan666/GLM-4-9B-0414-Uncensored-MLX-6bit
- Modelo base MLX: https://huggingface.co/mlx-community/GLM-4-9B-0414-6bit
- Snapshot exacto del modelo base MLX: https://huggingface.co/mlx-community/GLM-4-9B-0414-6bit/tree/11fde382b91119f5dfe3ade1e3dc60e6049250a0
- Modelo original: https://huggingface.co/zai-org/GLM-4-9B-0414
- Informe de benchmarks (relativo a la model card): benchmarks/README.md
- Resultados por item (relativo a la model card): benchmarks/results.json
- Registro de cambios (relativo a la model card): CHANGES.md
- Sumas de verificacion (relativo a la model card): SHA256SUMS
