# Thuul/Decider-0.8B-mlx-2-4bit

## Resumen

Decider-0.8B-mlx-2-4bit es una cuantizacion en formato MLX safetensors del modelo de clasificacion de decisiones Mapika/decider-0.8b, publicada por el usuario Thuul. No es un modelo conversacional ni generativo: recibe un contexto (texto o JSON), una pregunta y una lista de entre 2 y 255 opciones, y devuelve una probabilidad por opcion a partir de los logits de las etiquetas en la ultima posicion del prompt. Las preguntas de tipo puntuacion (entre 2 y 10 niveles) requieren una pasada hacia delante por nivel.

El modelo se distribuye como un unico `model.safetensors` de 529 MB (549 MB en total con tokenizer y configuraciones), con capas lineales cuantizadas en 2 y 4 bits con escalas y sesgos en float32, y un tensor adicional `decision_head.weight`. Segun la model card, el autor lo compara con la version de 16 bits en una prueba privada de 480 decisiones, donde obtiene 84,4 % (405/480) frente al 84,0 % (403/480) del modelo de 16 bits, sin diferencias estadisticamente detectables (p = 0,84). El modelo esta pensado para motores de inferencia propios que implementen el stack de texto de Qwen3.5, por ejemplo en Rust.

Su relevancia radica en que reduce el peso a 529 MB (2,8 veces menos que los pesos bfloat16 originales de 1.505 MB) manteniendo la precision dentro del ruido estadistico, y esta disponible bajo licencia Apache 2.0. La model card advierte de que la version del navegador de los mismos pesos ocupa 399,4 MB, pero este archivo MLX conserva las escalas en float32 para reproducir exactamente los resultados de esa version.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 text stack (etiqueta `qwen3_5_text`), modelo de clasificacion con head de decision (`decision_head.weight`) |
| Parametros totales | 0,8B (segun el ID del modelo; el recuento de parametros no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2-bit y 4-bit mixtos, cuantizacion afin con group size 32 (`w = scale * q + bias`), escalas y sesgos float32, codigos empaquetados en uint32 |
| Idiomas soportados | en, de, fr, it |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (metadata `{"format": "mlx"}`), nombres de tensor de Hugging Face (`model.language_model.*`) mas `decision_head.weight` |

## Arquitectura y entrenamiento

El modelo deriva de Mapika/decider-0.8b y se etiqueta con `qwen3_5_text`, es decir, utiliza el stack de texto de Qwen3.5 como backbone y anade un head de decision que produce los logits de las etiquetas de las opciones en la ultima posicion del prompt. Para preguntas de eleccion y si/no se realiza una sola pasada hacia delante; las preguntas de puntuacion de 2 a 10 niveles emplean una fila breve de si/no por nivel y, por tanto, una pasada por nivel. El modelo no genera texto: su salida son probabilidades por opcion, con un maximo de 255 opciones por pregunta.

El dataset asociado es `LocalLLaMA/typed-decisions`. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Esta cuantizacion concreta se selecciono entre 57 builds representados (16 ejecutados en Chrome con WebGPU y 41 simulados en PyTorch, con unas 45 variantes distintas). Se comprobo que los pesos son numericamente identicos a los del build de navegador de los mismos pesos. Las escalas y sesgos en float32 hacen que la operacion `scale * q + bias` reproduzca exactamente la formulacion `scale * (q - zp)` del build de navegador. La model card indica que los resultados del motor Rust de Thuul (Metal, Apple M4 Max) fueron proporcionados por los desarrolladores del motor, que no es publico y no fueron replicados por los autores.

## Capacidades

- Clasificacion de decisiones por opciones: recibe contexto, pregunta y entre 2 y 255 opciones y devuelve probabilidades por opcion.
- Preguntas de eleccion y si/no: resueltas en una sola pasada hacia delante.
- Preguntas de puntuacion: 2 a 10 niveles, una pasada por nivel en filas breves de si/no.
- Entrada de contexto en texto plano o como valor JSON.
- Multilingue en cuatro idiomas: ingles, aleman, frances e italiano.
- No es un modelo de chat ni de generacion de texto.
- No se documenta soporte de tool calling, agentes, vision ni audio.

## Casos de uso

- Enrutado de decisiones en pipelines propietarios: dado un estado serializado (texto o JSON), una pregunta y un conjunto de opciones, el modelo devuelve la probabilidad de cada opcion en una sola pasada, lo que permite ramificar flujos automaticos con umbrales de confianza.
- Clasificacion multilingue de intenciones: con soporte para en, de, fr e it, puede asignar una consulta de usuario a una de varias categorias predefinidas, y su tamano de 529 MB facilita mantenerlo residente en memoria junto a otros servicios.
- Sistemas de puntuacion y evaluacion: para encuestas o evaluaciones de 2 a 10 niveles, genera una probabilidad por nivel realizando una pasada por nivel.
- Seleccion de candidatos en motores RAG o de recomendacion: ante un conjunto de fragmentos o alternativas, calcula una probabilidad por candidato para ordenarlos o filtrarlos.
- Despliegue en Apple Silicon: el formato MLX y la cuantizacion 2/4-bit permiten ejecutarlo en equipos Mac con aceleracion Metal sin depender de GPUs dedicadas.
- Replicacion exacta entre navegador y servidor: al conservar escalas en float32 y ser numericamente identico al build web, permite validar en servidor las mismas salidas que se obtienen en el navegador.
- Integracion en motores Rust personalizados: la model card lo orienta explicitamente a motores propios que implementen el stack Qwen3.5, lo que lo hace adecuado para bins de inferencia embebidos.

## Benchmarks y rendimiento

Los datos provienen de una prueba privada de 480 decisiones del autor, con una ejecucion por build, en Chrome/WebGPU sobre Apple M4 Max salvo indicacion contraria.

| Modelo / build | Tamano | Precision en la prueba de 480 decisiones | Notas |
|---|---|---|---|
| Decider-0.8B-mlx-2-4bit (este archivo, motor Rust de Thuul) | 529 MB | 84,4 % (405/480) | Resultado reportado por los desarrolladores del motor, no replicado por los autores |
| Decider 2/4-bit build de navegador, as stored | 399,4 MB | 84,4 % (405/480) | Ejecutado en Chrome/WebGPU |
| Decider 2/4-bit build de navegador, con loader opcional | 399,4 MB | 84,2 % (404/480) | Ejecutado en Chrome/WebGPU |
| Decider 16-bit build de navegador | 2.014,0 MB | 84,0 % (403/480) | Referencia |
| Laya typed-decisions fp16 | 847 MB (probablemente MiB) | 51,0 % | Modelo de otro equipo; resultado del archivo del benchmark (Chrome 158, Apple M5); en su card reporta 76,6 % en el benchmark publico en ingles |
| Laya multilingual q4f16 | 190 MB | 47,1 % | Modelo de otro equipo |

Pruebas pareadas frente al build de 16 bits: p = 0,84 tal cual esta almacenado y p = 1,0 con el loader opcional, sin diferencias detectables. En el cuarto de la prueba correspondiente a ingles, estos pesos obtienen 83,3 % frente al 65,8 % de Laya typed-decisions fp16. No se publican resultados en benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: el archivo `model.safetensors` ocupa 529 MB (549 MB en total con tokenizer y configuraciones); no se proporciona una medida de VRAM en ejecucion.
- GPU recomendadas: la model card cita Metal sobre Apple M4 Max como entorno de ejecucion conocido; no menciona GPUs NVIDIA ni AMD.
- GPU de consumo: no hay datos sobre ejecucion en RTX 4090 u otras tarjetas de consumo; el tamano del archivo sugiere que cabria en GPUs de gama media, pero no se confirma en la informacion disponible.
- Opciones de despliegue: inferencia con MLX en Apple Silicon, motores propios que implementen el stack Qwen3.5 (la model card menciona un motor Rust de Thuul no publico) y la version web con WebGPU del mismo modelo (`Thuul/Decider-0.8B-web-2-4bit`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; no se publican tiempos por pasada ni decisiones por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Precision (prueba 480) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decider-0.8B-mlx-2-4bit (este) | 0,8B | 529 MB | 84,4 % | Apache 2.0 | Hugging Face (MLX safetensors) |
| Decider 2/4-bit build de navegador | 0,8B | 399,4 MB | 84,2–84,4 % | Apache 2.0 (segun el modelo base) | Hugging Face (formato web) |
| Mapika/decider-0.8b (bfloat16) | 0,8B | 1.505 MB | 84,0 % (build de 16 bits del navegador) | no disponible en la informacion proporcionada | Hugging Face |
| Laya typed-decisions fp16 | no disponible | 847 MB | 51,0 % en esta prueba; 76,6 % en su card | no disponible | Hugging Face (formato no indicado) |
| Laya multilingual q4f16 | no disponible | 190 MB | 47,1 % | no disponible | Hugging Face |

Las metricas de Laya provienen del archivo de resultados del benchmark y de sus propias fichas; cada modelo usa su propio formato de prompt y de puntuacion, por lo que la comparacion no es estrictamente equivalente. Los datos de Jev-Style aparecen en el grafico de la model card, pero sin cifras detalladas en la informacion disponible.

## Limitaciones y advertencias

- La model card reconoce que el build se selecciono sobre las mismas 480 decisiones de la prueba, por lo que su precision de 84,4 % es optimista.
- La prueba tiene un solo pase por build; el error estandar de una precision sobre 480 elementos es de aproximadamente 1,7 puntos.
- Los resultados en el motor Rust de Thuul fueron aportados por sus desarrolladores; el motor no es publico y no fueron verificados por los autores.
- El modelo no genera texto ni mantiene conversaciones: solo clasifica entre opciones. No debe usarse como chat.
- El soporte multilingue se limita a en, de, fr e it; el resto de idiomas no esta cubierto, y tres cuartas partes de la prueba privada son en aleman, frances o italiano, por lo que la valoracion en ingles se basa en un subconjunto.
- Las figuras de Laya proceden de un benchmark con prompts y formatos de puntuacion propios, de modo que la comparacion entre modelos no es homogenea.
- El formato MLX con nombres de tensor de Hugging Face mas `decision_head.weight` exige un runtime compatible; no hay conversiones GGUF ni integraciones en servidores de inferencia habituales documentadas.
- No se documentan sesgos, tasas de alucinacion ni restricciones adicionales de uso comercial; la licencia es Apache 2.0, lo que permite uso comercial con las condiciones de la misma.
- La longitud de contexto no esta disponible, lo que limita la planificacion de aplicaciones con estados extensos.
- El recuento de parametros indicado en el ID (0,8B) no ha sido verificado, y no debe inferirse el tamano de los pesos ni la VRAM a partir de el.

## Enlaces

- Modelo: https://huggingface.co/Thuul/Decider-0.8B-mlx-2-4bit
- Modelo base: https://huggingface.co/Mapika/decider-0.8b
- Build de navegador: https://huggingface.co/Thuul/Decider-0.8B-web-2-4bit
- Dataset: `LocalLLaMA/typed-decisions` (no se proporciona URL en la informacion disponible)
- Formato de archivo: `FORMAT.md` dentro del repositorio (no se proporciona URL directa)
- Grafico tamano-precision: `assets/size-vs-accuracy.png` dentro del repositorio (no se proporciona URL directa)
