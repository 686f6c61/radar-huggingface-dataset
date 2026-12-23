# Xylolabs/DaisyRose-27B-MLX-8bit

## Resumen

DaisyRose-27B-MLX-8bit es una cuantizacion en 8 bits en formato MLX de RadixArk/DaisyRose-27B, publicada por Xylolabs para su uso con la libreria `mlx-lm` en hardware Apple Silicon. El modelo base es un modelo de 27.000 millones de parametros con arquitectura de la familia Qwen 3.5 (etiqueta `qwen3_5` en los metadatos del repositorio), orientado a conversacion multimodal de entrada imagen-texto y texto, aunque esta variante distribuye unicamente los pesos de texto.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo de 27B en Macs con memoria unificada de 36 GB o superior, con una fidelidad frente al modelo original en BF16 muy alta (KL media de 0,001034 en WikiText-2 y 97,89 % de acuerdo top-1), a cambio de un tamano de 29,08 GB. Incluye ademas un drafter MTP de 500 MB para decodificacion especulativa en `oMLX >= 0.8.6rc1`.

El repositorio se publico el 1 de diciembre de 2026 y se actualizo el 22 de diciembre de 2026, con 302 descargas y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen 3.5 (etiqueta `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 27B (segun el nombre del modelo y el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K en configuraciones de 36 GB de memoria unificada; 256K en configuraciones de 48 GB o superiores |
| Tipos de cuantizacion | 8 bits (MLX); existe una variante hermana en 4 bits de 16,00 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX; incluye `model-mtp.safetensors` (500 MB, 29 tensores `language_model.mtp.*`) para decodificacion especulativa |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de RadixArk/DaisyRose-27B realizada por Xylolabs, con pesos convertidos a MLX y cuantizados a 8 bits. La model card no documenta la arquitectura interna del modelo base (atencion, capas, tipo de normalizacion ni si emplea mezcla de expertos), ni los datos de entrenamiento, el numero de tokens, la composicion del corpus o si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla el metodo exacto de cuantizacion mas alla de la referencia al repositorio `tensix-bfp-gptq` de Xylolabs en los activos graficos.

La innovacion tecnica destacable de este paquete es la inclusion de un drafter MTP (multi-token prediction) en 8 bits para decodificacion especulativa, que permite acelerar la generacion en `oMLX >= 0.8.6rc1` activando `mtp_enabled = true`. La model card reporta metricas de fidelidad frente al modelo en BF16: divergencia KL media de 0,001034 y 97,89 % de acuerdo top-1 en WikiText-2; 0,002293 y 98,62 % en chat; y 0,001117 y 98,54 % en texto reservado. Para comparar, la variante de 4 bits obtiene 0,019141 / 93,520 %, 0,030330 / 94,820 % y 0,037781 / 93,598 % en los mismos conjuntos.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun la etiqueta `conversational` del repositorio.
- El modelo base esta etiquetado como `image-text-to-text`, pero esta variante incluye solo los pesos de texto, por lo que la entrada de imagen no esta soportada en este paquete.
- Decodificacion especulativa mediante el drafter MTP incluido, que reduce la latencia de generacion en `oMLX`.
- Contexto extenso de hasta 128K o 256K tokens segun la memoria disponible del equipo.
- Capacidades de razonamiento, codigo o matematicas: no documentadas en la informacion disponible.
- Soporte de tool calling o function calling: no documentado en la informacion disponible.
- Capacidades multilingues: no documentadas; no se indica la lista de idiomas.
- Modo de razonamiento con etiquetas think: no documentado en la informacion disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse en un Mac Studio con 36 GB o mas de memoria unificada mediante `mlx_lm.chat`, gestionando conversaciones multi-turno con un contexto de 128K a 256K tokens sin depender de servicios en la nube.
- Procesamiento de documentos largos en local: con 256K tokens de contexto en equipos de 48 GB o mas, es adecuado para resumir, extraer informacion o responder preguntas sobre contratos, informes tecnicos o bases de codigo extensas sin fragmentacion agresiva.
- Generacion de texto en lote para pipelines internos: `mlx_lm.generate` permite automatizar tareas de redaccion, clasificacion o extraccion sobre grandes volumenes de texto en hardware Apple, con la fidelidad de 8 bits frente al BF16 (97,89 % de acuerdo top-1 en WikiText-2).
- Evaluacion e investigacion de cuantizacion: el repositorio publica metricas KL y de acuerdo top-1 frente a BF16 en tres conjuntos, lo que lo convierte en una referencia util para estudiar el impacto de la cuantizacion a 8 bits en modelos de 27B.
- Prototipado de aplicaciones con decodificacion especulativa: el drafter MTP de 500 MB permite medir en `oMLX >= 0.8.6rc1` la ganancia de latencia de la decodificacion especulativa en un modelo de 27B cuantizado.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en local con licencia Apache 2.0, encaja en escenarios donde los datos no pueden salir del equipo, como analisis de documentacion interna o atencion al cliente con datos sensibles.
- Servidor local de inferencia en macOS: `omlx serve --model-dir ./models` expone el modelo como servicio para integrarlo en herramientas internas de desarrollo.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Los unicos datos cuantitativos son las metricas de fidelidad de la cuantizacion frente al modelo en BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 29,08 GB | 0,001034 | 97,89 % | 0,002293 | 98,62 % | 0,001117 | 98,54 % |
| Xylolabs MLX 4-bit | 16,00 GB | 0,019141 | 93,520 % | 0,030330 | 94,820 % | 0,037781 | 93,598 % |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 29,08 GB de pesos en 8 bits; la model card recomienda 64 GB de memoria unificada para ejecutar esta variante con contexto de 256K, y 48 GB o mas para el modelo en 4 bits con 256K.
- Configuraciones recomiendadas por el autor: Mac Studio M5 Max de 40 nucleos GPU con 64 GB o 128 GB (8-bit, 256K); Mac Studio M5 Ultra con 96 GB, 256 GB o 512 GB (8-bit, 256K); Mac Studio M5 Max de 32 nucleos GPU con 36 GB (4-bit, 128K); Mac Studio M5 Max de 40 nucleos GPU con 48 GB (4-bit, 256K).
- GPU NVIDIA o AMD: no soportadas por este paquete, que esta en formato MLX y requiere Apple Silicon.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 en los ejemplos de la model card) con `mlx_lm.generate` y `mlx_lm.chat`; `oMLX >= 0.8.6rc1` con `omlx serve` para decodificacion especulativa MTP. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/DaisyRose-27B-MLX-8bit | 27B | 128K-256K segun memoria | MLX safetensors (8-bit) | Apache 2.0 | 29,08 GB; KL 0,001034 en WikiText-2 |
| Xylolabs/DaisyRose-27B-MLX-4bit | 27B | 128K-256K segun memoria | MLX safetensors (4-bit) | Apache 2.0 | 16,00 GB; KL 0,019141 en WikiText-2 |
| RadixArk/DaisyRose-27B | 27B | no disponible | safetensors (BF16) | Apache 2.0 (segun el modelo base) | Modelo original sin cuantizar; detalles no disponibles |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Esta variante contiene unicamente pesos de texto: aunque el pipeline del modelo base es `image-text-to-text`, la entrada de imagen no funciona con este paquete.
- La cuantizacion a 8 bits introduce una perdida medible frente a BF16 (KL de 0,001034 en WikiText-2, con un 2,11 % de desacuerdo top-1), que puede acumularse en generaciones largas o tareas sensibles a la precision.
- Requiere hardware Apple Silicon y la libreria MLX; no es portable a GPU NVIDIA, AMD ni a entornos Linux con CUDA sin reconversion.
- La model card no documenta sesgos, idiomas soportados, datos de entrenamiento ni evaluaciones de seguridad, por lo que el riesgo de alucinacion y los sesgos del modelo base no pueden acotarse con la informacion disponible.
- El contexto maximo depende de la memoria del equipo: 128K en configuraciones de 36 GB y 256K en configuraciones de 48 GB o superiores.
- La decodificacion especulativa MTP solo esta disponible en `oMLX >= 0.8.6rc1`; en `mlx-lm` no se documenta su uso.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo `NOTICE` del repositorio por las condiciones de la conversion y cuantizacion.
- El recuento de parametros del repositorio no esta verificado por la plataforma; el tamano de 27B procede del nombre del modelo y del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/DaisyRose-27B-MLX-8bit
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Variante 4-bit: https://huggingface.co/Xylolabs/DaisyRose-27B-MLX-4bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/daisyrose-27b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/DaisyRose-27B-MLX-8bit/blob/main/BENCHMARKS.md
