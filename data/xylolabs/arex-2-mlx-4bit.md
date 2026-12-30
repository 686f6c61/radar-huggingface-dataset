# Xylolabs/AREX-2-MLX-4bit

## Resumen

AREX-2-MLX-4bit es una cuantizacion en 4 bits del modelo multimodal BAAI/AREX-2, publicada por Xylolabs y orientada al stack de inferencia MLX de Apple para chips Apple Silicon. El modelo original es image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto, y esta etiquetado con la arquitectura qwen3_5 en los metadatos de Hugging Face. La version cuantizada ocupa 15,49 GB en disco y se distribuye en formato safetensors con la libreria mlx.

La cuantizacion emplea una mezcla de precisiones 4-bit, 6-bit y 8-bit con cuantizacion affine de grupo 64 (g=64), manteniendo normas, escalas y sesgos en BF16, y se ha optimizado mediante cuantizacion OBS (Optimal Brain Surgeon) frente a la referencia BF16. Frente a la variante de 8 bits del mismo autor (28,58 GB), la version de 4 bits reduce el peso a practicamente la mitad con una divergencia KL media de 0,02398 en WikiText-2 y un 93,31% de acuerdo top-1.

Su relevancia practica es que permite ejecutar un modelo multimodal de gran tamano en equipos Apple con memoria unificada desde 24 GB, cubriendo ventanas de contexto de 8K a 32K segun el hardware. La licencia es Apache 2.0, lo que facilita el uso comercial y la modificacion, y el pipeline declarado es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (tag de Hugging Face); multimodal image-text-to-text; detalles internos del backbone no disponibles |
| Parametros totales | no disponible (el recuento de parametros no esta verificado; no se debe inferir del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 32K en hardware de 36 GB o mas; 8K en equipos de 24 GB de memoria unificada |
| Tipos de cuantizacion | 4-bit/6-bit/8-bit mixed affine, grupo g=64, con normas, escalas y sesgos en BF16; cuantizacion OBS (Optimal Brain Surgeon) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx) |
| Tamano del repositorio | 15,5 GB (15,49 GB segun la model card) |
| Modelo base | BAAI/AREX-2 (commit d4e3502f) |
| Relacion con el modelo base | quantized |
| Pipeline | image-text-to-text |
| Libreria | mlx |
| Descargas | 308 |
| Licencias de variantes | Apache 2.0 |

## Arquitectura y entrenamiento

AREX-2-MLX-4bit no se ha entrenado desde cero: es una cuantizacion post-entrenamiento del checkpoint BAAI/AREX-2, marcado internamente con la arquitectura qwen3_5. La model card no documenta el numero de parametros, la composicion del dataset de entrenamiento ni el uso de tecnicas como RLHF o DPO en el modelo original, por lo que esos datos no estan disponibles.

La innovacion tecnica destacada es el esquema de cuantizacion. En lugar de una cuantizacion uniforme en 4 bits, Xylolabs aplica una mezcla de 4, 6 y 8 bits con cuantizacion affine de grupo de tamano 64 y mantiene en BF16 las normas, escalas y sesgos. Ademas, la cuantizacion se ha optimizado con OBS (Optimal Brain Surgeon), un metodo que ajusta los pesos para compensar el error introducido por la cuantizacion. La model card publica una evaluacion contra la referencia BF16 en WikiText-2 y en prosa reservada, con KL media y acuerdo top-1.

## Capacidades

- Generacion de texto e interaccion conversacional con historial multi-turno.
- Entrada de imagenes y texto (pipeline image-text-to-text), lo que permite tareas de vision-lenguaje como descripcion o preguntas sobre imagenes.
- Uso en modo conversacional, segun el tag del repositorio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento o thinking: no disponible en la informacion proporcionada.
- Compatibilidad con el ecosistema mlx-lm (`mlx_lm.generate`) para ejecucion local en Apple Silicon.

## Casos de uso

- Procesamiento local de documentos con imagenes en Mac: el modelo combina entrada de imagen y texto, por lo que puede usarse para extraer informacion de capturas, formularios o graficos y responder preguntas sobre ellos sin enviar datos a la nube.
- Atencion al cliente multimodal en un portatil Apple: el pipeline image-text-to-text permite que el usuario envie una captura de pantalla y el modelo responda sobre ella; la ventana de hasta 32K permite conservar el historial de la conversacion.
- Automatizacion de tareas de escritorio en Mac con agentes: la model card incluye una instruccion para que un agente de codigo ejecute el modelo en mlx-lm, lo que facilita la integracion en flujos de agentes locales.
- Asistente de accesibilidad o descripcion de imagenes en equipos modestos: con 24 GB de memoria unificada se puede ejecutar la cuantizacion de 4 bits con contexto de 8K, util para describir imagenes o responder preguntas en dispositivo.
- Generacion de contenido asistida por imagenes en prototipos: el modelo sirve para explorar aplicaciones de vision-lenguaje en desarrollo local antes de pasar a despliegues en servidor.
- Evaluacion de cuantizaciones y del impacto de la compresion en proyectos de investigacion: la model card proporciona KL media y acuerdo top-1 frente a BF16, lo que permite estudiar el compromiso entre tamano y fidelidad.
- Inferencia offline en Mac Studio: con 128 o 256 GB se puede ejecutar el 4-bit con 32K de contexto para tareas de vision-lenguaje de mayor duracion sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para tareas como MMLU, HumanEval o GSM8K. La model card solo incluye metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS (4/6/8 bits, affine g=64, BF16 norms/scales/biases) | 15,49 GB | 0,02398 | 93,31 % | 0,04757 | 92,84 % |
| Xylolabs MLX 8-bit | 28,58 GB | 0,00162 | 98,42 % | 0,00166 | 98,80 % |

## Requisitos de hardware

- El modelo esta pensado para Apple Silicon con MLX y memoria unificada, no para GPU NVIDIA.
- 24 GB de memoria unificada (MacBook Pro, Mac mini): entra la cuantizacion de 4 bits con contexto de 8K.
- 36 GB o mas (MacBook Pro, Mac mini, Mac Studio, Mac Studio Ultra): entra con contexto de 32K.
- En GPU consumer o de centro de datos (RTX 4090, A100, H100): no disponible; no se documenta despliegue con CUDA ni con llama.cpp, vLLM o TGI.
- Opciones de despliegue documentadas: mlx-lm (`pip install -U mlx-lm` y `mlx_lm.generate --model Xylolabs/AREX-2-MLX-4bit --prompt "Hello"`), y la guia del Model Zoo de Xylolabs.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- El tamano de pesos es de 15,49 GB; cualquier estimacion de VRAM adicional para KV cache o activaciones no esta documentada.

## Comparativa con modelos similares

No se han encontrado modelos comparables en la informacion proporcionada, salvo la variante de 8 bits del mismo autor:

| Modelo | Tamano | Cuantizacion | KL WikiText-2 | Top-1 WikiText-2 | Licencia |
|---|---:|---|---:|---:|---|
| Xylolabs/AREX-2-MLX-4bit | 15,49 GB | 4-bit/6-bit/8-bit mixed affine g=64, BF16 norms/scales/biases | 0,02398 | 93,31 % | apache-2.0 |
| Xylolabs/AREX-2-MLX-8bit | 28,58 GB | 8-bit | 0,00162 | 98,42 % | apache-2.0 |

## Limitaciones y advertencias

- La informacion publicada no incluye datos sobre sesgos, idiomas soportados ni evaluaciones de seguridad.
- Riesgo de alucinacion: no se documenta, pero el modelo acepta entrada de imagenes, escenario en el que la cuantizacion puede degradar la fidelidad; la propia model card muestra una divergencia KL de 0,02398 en WikiText-2 y 0,04757 en prosa reservada frente a BF16.
- La cuantizacion de 4 bits reduce el acuerdo top-1 al 93,31 % (frente al 98,42 % de la 8-bit), por lo que no es equivalente a la referencia BF16 en precision.
- El contexto maximo es de 8K en equipos de 24 GB de memoria unificada; solo con 36 GB o mas se alcanzan 32K.
- Solo se documenta soporte para Apple Silicon con MLX; no hay indicios de ejecucion en CUDA, en CPUs x86 o con GGUF.
- La licencia Apache 2.0 permite uso comercial y modificacion, pero no se documentan las obligaciones adicionales del modelo base BAAI/AREX-2 mas alla de lo indicado por la licencia declarada.
- El recuento de parametros sin verificar no debe usarse como estimacion de requiereimientos de memoria.
- El repositorio tiene 0 likes y 308 descargas, por lo que la validacion por la comunidad es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/AREX-2-MLX-4bit
- Modelo base: https://huggingface.co/BAAI/AREX-2
- Variante de 8 bits: https://huggingface.co/Xylolabs/AREX-2-MLX-8bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/arex-2-mlx-4bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de assets y cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
