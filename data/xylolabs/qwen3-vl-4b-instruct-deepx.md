# Xylolabs/Qwen3-VL-4B-Instruct-DEEPX

## Resumen

Qwen3-VL-4B-Instruct-DEEPX es una version cuantizada y compilada del modelo vision-lenguaje Qwen3-VL-4B-Instruct de Alibaba Qwen, publicada por Xylolabs para ejecutarse sobre la NPU DEEPX DX-M1 mediante el runtime abierto `dx-open-runtime`. El paquete incluye el decodificador de texto en grafos DXNN con cuantizacion mixta de 8, 6 y 4 bits (342 grafos de decodificacion y 324 de prompt, con pesos compartidos) y un codificador de vision de 8 bits en 105 grafos para resolucion 448x448, con tres cabeceras de caracteristicas DeepStack.

El objetivo es llevar un modelo multimodal de 4.000 millones de parametros a hardware de borde basado en NPU, con un consumo de memoria de 2,78 GiB de DRAM de la NPU para todos los grafos de texto y unos 400 MiB para el codificador de vision. Es relevante porque demuestra inferencia multimodal local sobre aceleradores de bajo consumo en lugar de GPU, con datos medidos de velocidad y fidelidad frente a FP32.

La licencia es Apache 2.0, heredada del modelo base. El repositorio ocupa 6,8 GB e incluye pesos, grafos precompilados y tokenizador; no es un checkpoint en safetensors ni GGUF, sino un formato propietario de grafos para el runtime de Xylolabs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) del modelo base Qwen3-VL-4B-Instruct, compilado a grafos DXNN para NPU DX-M1 |
| Parametros totales | 4.000 millones (modelo base Qwen3-VL-4B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No especificada en la informacion disponible; el ejemplo de uso emplea `--ctx 512` |
| Tipos de cuantizacion | Mixta 8/6/4 bits en el decodificador de texto; 8 bits en el codificador de vision |
| Idiomas soportados | no disponible (la evaluacion de respuestas incluye items en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (`graphs/`, `prefill_s16/`, `vision/`) y pack de tokenizador (`pack/tokenizer.json`); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint Qwen3-VL-4B-Instruct (revision `ebb281ec70b0`) orientada a la NPU DEEPX DX-M1. El decodificador de texto se divide en 342 grafos de decodificacion y 324 grafos de prompt que comparten pesos y ocupan 2,78 GiB de DRAM de la NPU. La cuantizacion es mixta: capas en 8, 6 y 4 bits. El codificador de vision se compila en 105 grafos a 8 bits para entradas de 448x448 y expone tres cabeceras DeepStack que se inyectan en el decodificador mediante opciones de `dx_open_llm` (`--splice` y `--deepstack`).

No se documenta en la informacion disponible el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF o DPO). La informacion publicada se centra en la fidelidad de la cuantizacion frente a FP32: divergencia KL de 0,0273 y 94,1 % de coincidencia top-1 en WikiText-2 (4.088 filas), KL de 0,0519 y 88,2 % top-1 en un conjunto de chat (272 filas). La innovacion tecnica destacable es la compilacion a grafos DXNN con decodificacion especulativa implícita en el pipeline de prompt (`--prefill`) y soporte de math rapida en el runtime.

## Capacidades

- Generacion de texto y conversacion multi-turno en el decodificador de texto.
- Comprension de imagenes: pipeline `image-text-to-text` con codificador de vision de 448x448.
- Razonamiento y respuesta a preguntas sobre contenido visual y textual (evaluacion de 33 items en ingles y coreano con 29/33 aciertos).
- Capacidades multilingues: no explicitamente documentadas; la evaluacion incluye ingles y coreano.
- Ejecucion en NPU de borde mediante `dx-open-runtime` con grafos precompilados.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistente visual en dispositivo de borde: ejecutar un modelo vision-lenguaje de 4B sobre una NPU DX-M1 de 4 GB en equipos sin GPU, con 2,78 GiB de DRAM de NPU para los grafos de texto y 400 MiB para el codificador de vision.
- Inspeccion de imagenes en linea de produccion: analizar capturas de 448x448 en un microscopio o camara industrial y generar descripciones o respuestas, con 202 ms de codificacion de vision en NPU.
- Transcripcion y resumen de documentos escaneados: enviar imagenes de paginas al codificador de vision y generar resumenes con el decodificador, aprovechando el prefill de 1,64 s para 128 tokens de texto.
- Chat local para usuarios finales en kioscos o terminales: conversacion multi-turno con ventana de contexto configurable (el ejemplo usa 512 tokens) y latencia de 11,45 tokens/s de decodificacion.
- Clasificacion y verificacion visual en aplicaciones de accesibilidad: describir fotos o pantallas a usuarios con discapacidad visual mediante una respuesta precisa en hardware de bajo consumo.
- Evaluacion de fidelidad y ajuste de cuantizacion: usar los resultados de KL y top-1 frente a FP32 para decidir si la variante 8/6/4 bits cumple los requisitos de calidad en una tarea concreta.

## Benchmarks y rendimiento

Los datos publicados por el autor son sobre una DX-M1 M.2 de 4 GB, firmware 2.8.1, Ryzen 5 9600X, `dxm1-open 3.2.2` y `dx_open_llm` v0.6.0, con KV en FP32 y medianas de 2 a 4 ejecuciones desde 70 °C o menos.

| Metrica | Valor |
|---|---|
| Decodificacion de texto (128 de entrada, 128 de salida) | 11,45 tokens/s (87,31 ms por token) |
| Primer token, 128 tokens de texto | 1,64 s (10,16 s sin `--prefill`) |
| Primer token, 217 tokens con imagen (tras codificar) | 2,9 s (17,3 s sin `--prefill`) |
| Memoria de NPU, todos los grafos de texto | 2,78 GiB |
| WikiText-2 KL / top-1 frente a FP32 (4.088 filas) | 0,0273 / 94,1 % |
| Chat KL / top-1 frente a FP32 (272 filas) | 0,0519 / 88,2 % |
| Comprobacion de respuestas (33 items, ES/KO) | 29/33 (BF16: 30/33) |
| Codificador de vision (448x448, 105 grafos) | 202 ms en NPU / 1,32 s de pared (400 MiB, cos 0,967-0,984, DeepStack 0,975-0,998) |

No se han publicado resultados de benchmarks genericos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU requerida: DEEPX DX-M1, con 2,78 GiB de DRAM de NPU para todos los grafos de texto y 400 MiB para el codificador de vision (total aproximado de 3,18 GiB).
- No usa GPU: los grafos DXNN se ejecutan en el runtime `dx-open-runtime` sobre la NPU; no se documenta ejecucion en GPU cuantizada.
- Host: Ubuntu 26.04 x86-64 con `dxm1-open` y CPU con AVX2/FMA; el ejemplo de uso emplea 4 hilos.
- Opciones de despliegue: `dx_open_llm` del repositorio `dx-open-runtime` (version v0.7.2 en el ejemplo), con `--pack`, `--graphs`, `--prefill`, `--splice` y `--deepstack`.
- Memoria del host: el repositorio pesa 6,8 GB; el uso de memoria RAM del host no esta documentado.
- Latencia y throughput: 11,45 tokens/s de decodificacion; primer token de 1,64 s para 128 tokens de texto y 2,9 s para 217 tokens con imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-4B-Instruct (base) | 4.000 millones | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Qwen3-VL-4B-Instruct-DEEPX | 4.000 millones | no disponible (ejemplo con 512) | 11,45 tok/s en DX-M1; KL 0,0273 en WikiText-2 frente a FP32 | Apache 2.0 | Hugging Face y `dx-open-runtime` |
| No se dispone de datos de comparativas con otras variantes cuantizadas en la informacion disponible. | | | | | |

## Limitaciones y advertencias

- La cuantizacion mixta 8/6/4 bits introduce perdida de fidelidad: 94,1 % de coincidencia top-1 en WikiText-2 y 88,2 % en chat frente a FP32, con una diferencia de un acierto en la prueba de 33 items (29/33 frente a 30/33 de BF16).
- El modelo solo puede ejecutarse en hardware DEEPX DX-M1 mediante el runtime de Xylolabs; no hay pesos en safetensors ni GGUF para su uso con vLLM, llama.cpp o Ollama.
- La ventana de contexto maxima no esta documentada; el ejemplo usa `--ctx 512`, lo que limita conversaciones largas y documentos extensos.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento extendido; no se recomienda asumir estas capacidades sin verificar.
- El modelo base es de Alibaba Qwen; la licencia Apache 2.0 se hereda del modelo base, pero el codigo y los grafos provienen de un proyecto de comunidad independiente no afiliado a DEEPX Co., Ltd.
- Al ser un modelo de 4B entrenado con datos generales, existe riesgo de alucinacion y de sesgos del corpus; conviene validar las respuestas en aplicaciones criticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct/tree/ebb281ec70b05090aa6165b016eac8ec08e71b17
- Repositorio del runtime: https://github.com/XylolabsInc/dx-open-runtime
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Script de instalacion: https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.2/scripts/install.sh
- Instalador de uv: https://astral.sh/uv/0.14.0/install.sh
- Benchmarks detallados: BENCHMARKS.md (referenciado en la ficha del autor; no se proporciona URL directa)
- Licencia: LICENSE (referenciado en la ficha del autor; no se proporciona URL directa)
- Aviso legal: NOTICE (referenciado en la ficha del autor; no se proporciona URL directa)
