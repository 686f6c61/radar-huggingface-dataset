# Xylolabs/ETA0-preview-27B-1204-MLX-8bit

## Resumen

ETA0-preview-27B-1204-MLX-8bit es una cuantizacion en 8 bits para MLX del modelo multimodal OpenMOSS-Team/ETA0-preview-27B-1204, publicado por Xylolabs. El modelo base es un derivado de Qwen3.8-27B que continuo el entrenamiento desde el checkpoint step6000 de ETA0-preview-27B durante 1.575 pasos adicionales con datos de entrenamiento de tool calling en XML. La arquitectura declarada es Qwen3_5ForConditionalGeneration, con un limite de contexto configurado de 262.144 tokens.

La relevancia de esta publicacion es practica: permite ejecutar un modelo de 27.000 millones de parametros con capacidad imagen-texto en hardware Apple Silicon mediante MLX, manteniendo todos los tensores de vision qwen3_5_vision en BF16 sin perdida mientras el resto del modelo se comprime a 8 bits. El repositorio ocupa 29,704 GB.

La cuantizacion se realizo con un esquema OBS/GPTQ propio de Xylolabs. El autor publica metricas de divergencia KL frente a la referencia BF16, con un 98,47 % de acuerdo top-1 en WikiText-2 y un 97,48 % en el conjunto de chat, ademas de verificacion del formato XML de tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo Qwen3_5ForConditionalGeneration (image-text-to-text) |
| Parametros totales | 27B (segun nomenclatura del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (limite configurado) |
| Tipos de cuantizacion | 8 bits (OBS/GPTQ para MLX); tensores de vision en BF16 sin perdida |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), 18 shards en el modelo base |
| Tamano del repositorio | 29,704 GB |
| Biblioteca | mlx-lm 0.32.2 |
| Modelo base | OpenMOSS-Team/ETA0-preview-27B-1204 (revision a97e9522d0a1) |

## Arquitectura y entrenamiento

El modelo base usa la configuracion Qwen3_5ForConditionalGeneration, exportada con Transformers 5.12.1, e incluye un componente de vision con 333 tensores en 27 capas (qwen3_5_vision). Esta cuantizacion preserva dichos tensores en BF16 para no degradar la rama visual, mientras que el resto de los pesos se comprimen a 8 bits mediante un metodo OBS/GPTQ propio del autor.

El entrenamiento del modelo base parte de Qwen3.8-27B, pasa por ETA0-preview-27B y continua desde el checkpoint step6000 durante 1.575 pasos adicionales con datos de tool calling en XML. El checkpoint liberado es hf-step-0001575. No se dispone de informacion sobre el numero de tokens totales, la composicion del dataset ni el uso de RLHF o DPO. El modelo base emplea plantilla de chat y procesador propios, que deben usarse al formatear peticiones.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagen y texto (pipeline image-text-to-text).
- Razonamiento previo a la respuesta: el modelo "piensa" antes de contestar, segun indica la model card.
- Tool calling en formato XML, verificado en esta cuantizacion ("XML tool-call OK").
- Contexto de hasta 262.144 tokens configurados.
- Capacidades multilingues: no disponible.
- Modo thinking: mencionado de forma generica en la model card; no se detalla su implementacion.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede recibir capturas de pantalla o imagenes adjuntas junto al texto y responder en conversaciones multi-turno, aprovechando la ventana de 262.144 tokens para mantener historial largo.
- Automatizacion de agentes con tool calling: el formato XML validado permite integrar el modelo en orquestadores de agentes que invocan funciones externas, con verificacion de que la salida respeta el esquema.
- Analisis de documentos con imagenes: extraccion de informacion de capturas de facturas, formularios o graficos combinando la rama de vision en BF16 con el razonamiento textual.
- Asistente de desarrollo local en macOS: con mlx-lm, el modelo se ejecuta en Apple Silicon sin depender de la nube, util para entornos con requisitos de privacidad.
- Razonamiento matematico y problemas de varios pasos: el modo de pensamiento previo a la respuesta ayuda en tareas como calculos de duracion o problemas aritmeticos encadenados.
- Prototipado rapido de pipelines image-text-to-text: al ser una cuantizacion 8 bits con divergencia KL muy baja respecto a BF16 (0,000521 en WikiText-2), sirve para desarrollar y validar aplicaciones antes de desplegar la version completa.
- Evaluacion comparativa de cuantizaciones: el autor publica variantes de 3, 4, 6 y 8 bits con metricas KL, lo que permite elegir el equilibrio tamano/precision segun la memoria disponible.

## Benchmarks y rendimiento

Metricas de fidelidad frente a la referencia BF16, publicadas por el autor:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 29,704 GB | 0,000521 | 98,47 % | 0,033274 | 97,48 % | 0,000532 | 98,68 % |
| MLX 6-bit | 23,419 GB | 0,001779 | 97,98 % | 0,057379 | 96,24 % | 0,002524 | 98,19 % |
| MLX 4-bit | 17,382 GB | 0,016096 | 94,54 % | 0,216285 | 91,34 % | 0,027406 | 93,90 % |
| MLX 3-bit | 14,573 GB | 0,060999 | 89,34 % | 0,409673 | 85,56 % | 0,093208 | 88,63 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card advierte ademas de que las puntuaciones del modelo step6000 original no deben atribuirse a este checkpoint sin una evaluacion propia.

## Requisitos de hardware

- VRAM/unified memory estimada para inferencia: alrededor de 30 GB para los pesos en 8 bits, mas reserva para el KV cache y activaciones; con contexto largo la memoria necesaria crece de forma significativa.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (Mac con 64 GB o mas para contexto largo); el autor indica que la variante 3-bit se ha ejecutado con MLX CUDA 0.33.0 en una NVIDIA H200.
- Cabe en GPU de consumo: si, en tarjetas con 32 GB o mas de VRAM para 8 bits; para tarjetas de 24 GB seria necesario recurrir a las variantes de 4 o 3 bits (17,382 GB y 14,573 GB respectivamente).
- Opciones de despliegue: mlx-lm 0.32.2 (metodo documentado), MLX con backend CUDA 0.33.0. No se menciona soporte directo de vLLM, llama.cpp, Ollama ni TGI para estos pesos MLX.
- Latencia y throughput: no disponible. La model card recuerda que sin `--max-tokens` mlx-lm corta a los 100 tokens y que el modelo razona antes de responder.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento |
|---|---|---|---|---|---|
| ETA0-preview-27B-1204-MLX-8bit | 27B | 262.144 | MLX safetensors 8-bit, 29,704 GB | Apache 2.0 | 98,47 % top-1 vs BF16 (WikiText-2) |
| ETA0-preview-27B-1204-MLX-6bit | 27B | 262.144 | MLX safetensors 6-bit, 23,419 GB | Apache 2.0 | 97,98 % top-1 vs BF16 |
| ETA0-preview-27B-1204-MLX-4bit | 27B | 262.144 | MLX safetensors 4-bit, 17,382 GB | Apache 2.0 | 94,54 % top-1 vs BF16 |
| OpenMOSS-Team/ETA0-preview-27B-1204 (BF16) | 27B | 262.144 | safetensors BF16, 18 shards | Apache 2.0 | Referencia |

No se dispone de comparaciones con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base es un checkpoint de continuacion de entrenamiento: las evaluaciones del step6000 original no son validas para este checkpoint sin nueva evaluacion.
- Riesgo de alucinacion: no cuantificado en la documentacion disponible; se trata de un modelo conversacional de 27B sin datos de evaluacion de factualidad.
- Idiomas soportados no declarados en el repositorio.
- El limite de contexto configurado (262.144 tokens) no implica un comportamiento evaluado a todas las longitudes; la capacidad real depende del runtime y de la memoria disponible.
- Los pesos estan en formato MLX: no son directamente utilizables en vLLM, llama.cpp o TGI sin conversion.
- La cuantizacion en 8 bits introduce una divergencia medible frente a BF16 (KL 0,033274 en el conjunto de chat, con 97,48 % de top-1), relevante en tareas sensibles a la precision.
- La model card exige usar la plantilla de chat y la configuracion de procesador del checkpoint; no hacerlo degrada el comportamiento.
- Licencia Apache 2.0 con herencia del linaje Qwen3.8-27B: se recomienda revisar los avisos de licencia de toda la cadena.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-8bit
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B-1204
- ETA0-preview-27B: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B
- Variante 3-bit: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-6bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/eta0-preview-27b-1204-mlx-8bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-8bit/blob/main/BENCHMARKS.md
