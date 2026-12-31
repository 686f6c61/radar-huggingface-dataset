# netprojects/Qwen3.8-27B-LayerFit-MLX-2.5bit

## Resumen

Qwen3.8-27B-LayerFit-MLX-2.5bit es una cuantizacion de precision mixta del modelo Qwen/Qwen3.8-27B, publicada por el usuario netprojects (NetProjects) y orientada a Apple Silicon. Emplea una tecnica propia denominada LayerFit, que mide la sensibilidad de cada bloque (MLP, atencion, atencion lineal, embeddings y cabeza de salida) y reparte un presupuesto fijo de bits donde mas reduce el error, en lugar de aplicar una cuantizacion uniforme. El resultado ocupa 11,5 GB en disco y esta pensado para Macs de 16 GB de memoria unificada.

El modelo conserva la torre de vision en bf16, mantiene la ventana de contexto de 262K tokens del modelo base e incluye la cabeza de prediccion multi-token (MTP) de Qwen3.8-27B cuantizada a 4 bits para acelerar la decodificacion. Se distribuye en formato MLX estandar, por lo que es cargable con mlx-lm, mlx-vlm y LM Studio sin codigo personalizado. La licencia es Apache-2.0, la misma del modelo original.

Su relevancia actual radica en que permite ejecutar un modelo de 27B con capacidades multimodales y de razonamiento en hardware de consumo de Apple, con una perdida de fidelidad respecto al bf16 notablemente menor que la de una cuantizacion uniforme del mismo tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion lineal (familia Qwen3.5/Qwen3.8), multimodal image-text-to-text; cuantizacion por capas LayerFit |
| Parametros totales | 27B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 262K tokens |
| Tipos de cuantizacion | 2,5 bits de precision mixta (LayerFit); torre de vision en bf16; cabeza MTP en 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (repo de 11,5 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer multimodal de la familia Qwen3.5, con bloques de atencion y de atencion lineal, torre de vision para entrada de imagen y una cabeza de prediccion multi-token (MTP) que permite decodificacion especulativa. Esta publicacion no reentrena el modelo: aplica una cuantizacion post-entrenamiento de 2,5 bits con reparto no uniforme de bits por capa.

El procedimiento LayerFit evalua primero cuanto sufre cada componente del modelo (MLP, atencion, atencion lineal, embeddings y cabeza de salida) al reducir la precision, y despues asigna mas bits a las partes mas sensibles dentro de un presupuesto de tamano fijo. Segun la model card, con el mismo tamano que una cuantizacion uniforme de 2,5 bits, LayerFit alcanza un 83,4 % de acuerdo top-1 con bf16 frente al 75,9 % de la uniforme, reduce el error KL un 52 % y obtiene 46/50 en GSM8K-50 frente a 41/50. La receta exacta se publica en `layerfit-recipe.json`. No se dispone de datos sobre el corpus de entrenamiento del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y razonamiento, con modo de pensamiento (etiquetas think) segun la model card.
- Entrada de imagen y texto (pipeline image-text-to-text) con torre de vision en bf16.
- Generacion de codigo: la model card reporta 3/3 en pruebas de codigo.
- Llamada a herramientas (tool calling): 2/2 en las pruebas del autor.
- Matemematicas: 44-46/50 en GSM8K-50 con el modo de pensamiento desactivado.
- Decodificacion acelerada mediante la cabeza MTP incluida a 4 bits (46 tok/s sin MTP, 51 tok/s con MTP en un M5 Max).
- Contexto largo de hasta 262K tokens.
- Capacidades multilingues: no disponible (la evaluacion del autor incluye pasajes en ingles y otros idiomas, sin detalle).

## Casos de uso

- Asistente local en Mac de 16 GB: el modelo cabe en 11,5 GB de disco y pico de 13,7 GB con un prompt de 8K tokens, lo que permite ejecutar un 27B multimodal en memoria unificada de consumo.
- Analisis de imagenes y documentos: la torre de vision en bf16 permite describir fotos, extraer texto de capturas o interpretar diagramas desde linea de comandos con mlx-vlm.
- Generacion de codigo asistida en el editor: el soporte de tool calling y el rendimiento en pruebas de codigo lo hacen apto para integrarse en flujos locales tipo LM Studio.
- Razonamiento matematico de uso personal: GSM8K-50 con 44-46 aciertos sobre 50 lo sitúa como alternativa local para problemas de aritmetica y algebra sencilla.
- Procesamiento de documentos largos: la ventana de 262K tokens permite resumir o consultar contratos, informes o libros completos, siempre que se ajuste el prompt al limite de memoria del equipo.
- Agentes multi-paso en local: la combinacion de tool calling y MTP para decodificacion mas rapida reduce la latencia en bucles de agente.
- Prototipado de aplicaciones multimodales sin GPU dedicada: sirve para validar pipelines de vision-lenguaje antes de desplegar en servidores.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantizacion (no son benchmarks oficiales de Qwen):

| Prueba | Resultado |
|---|---|
| Acuerdo top-1 con bf16 (tarjeta de 12 prompts) | 90,6 % (KL 0,103) |
| GSM8K-50, thinking off | 44-46/50 en dos ejecuciones |
| Tool calls | pass |
| Codigo | 3/3 |
| Thinking | 2/2 |
| Entrada de imagen | pass |
| Memoria pico con prompt de 8K tokens | 13,7 GB |
| Decodificacion en M5 Max | 46 tok/s (51 tok/s con MTP) |

Comparativa LayerFit frente a cuantizacion uniforme del mismo tamano (harness del autor, solo pesos de lenguaje, 32 pasajes de 512 tokens):

| Prueba | 2,5-bit uniforme | LayerFit 2,5-bit |
|---|---|---|
| Acuerdo top-1 con bf16 | 75,9 % | 83,4 % |
| Error KL | baseline | 52 % menor |
| GSM8K-50 | 41/50 | 46/50 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval u otros benchmarks estandar del modelo base.

## Requisitos de hardware

- Memoria: 11,5 GB en disco; pico de 13,7 GB con un prompt de 8K tokens. Pensado para Macs de 16 GB como configuracion "stretch".
- Para 16 GB el autor recomienda cerrar aplicaciones, limitar el prompt a unos miles de tokens y ampliar el limite de memoria GPU con `sudo sysctl iogpu.wired_limit_mb=12800`.
- GPUs recomendadas: Apple Silicon exclusivamente (formato MLX). No es ejecutable en GPUs NVIDIA o AMD sin reconversion.
- No cabe en GPUs de consumo NVIDIA por el formato; en Apple Silicon cabe en Macs de 16 GB en modo ajustado y con holgura en 24 GB o mas.
- Despliegue: mlx-vlm (multimodal), mlx-lm (texto) y LM Studio. No compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- Latencia y throughput: 46 tok/s en un M5 Max sin MTP y 51 tok/s con MTP, segun el autor (maquina no silenciosa, cifra indicativa).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-LayerFit-MLX-2.5bit | 27B | 262K | 2,5-bit LayerFit, 11,5 GB | Apache-2.0 | MLX / Apple Silicon |
| Qwen3.8-27B-LayerFit-MLX-2bit | 27B | 262K | 2-bit LayerFit, 9,1 GB, solo texto | Apache-2.0 | MLX / Apple Silicon |
| Qwen3.8-27B-LayerFit-MLX-3bit | 27B | 262K | 3-bit LayerFit, 13,1 GB | Apache-2.0 | MLX / Apple Silicon |
| Qwen3.8-27B-LayerFit-MLX-4bit | 27B | 262K | 4-bit LayerFit, 16,5 GB | Apache-2.0 | MLX / Apple Silicon |
| Builds uniformes 6-bit / 8-bit (lmstudio-community, mlx-community) | 27B | 262K | 6/8-bit uniforme | Apache-2.0 | MLX / Apple Silicon |

No se dispone de datos sobre modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion agresiva de 2,5 bits: aunque LayerFit reduce la perdida, el acuerdo top-1 con bf16 es del 90,6 %, por lo que hay degradacion frente al modelo original.
- La configuracion de 16 GB es "stretch": requiere cerrar aplicaciones, prompts cortos y ajuste manual de `iogpu.wired_limit_mb`; no es un entorno de produccion estable.
- Solo funciona en Apple Silicon con MLX; no hay soporte para CUDA, ROCm ni despliegues con vLLM o TGI.
- La ventana de 262K tokens es teorica: en 16 GB el prompt practico se limita a unos pocos miles de tokens por memoria.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de sesgo ni de seguridad en la informacion disponible.
- Idiomas soportados no documentados; la evaluacion del autor cubre ingles y otros idiomas sin detalle.
- El recuento de parametros de 27B procede del nombre del modelo base y no esta verificado.
- Licencia Apache-2.0 permite uso comercial, pero el modelo no esta afiliado a Alibaba Cloud ni al equipo de Qwen; LayerFit es marca de NetProjects.
- El repo tiene 56 descargas y 0 likes: es una publicacion reciente con poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-MLX-2.5bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Build 2-bit: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-MLX-2bit
- Build 2,5-bit TCQ: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-TCQ-MLX-2.5bit
- Build 3-bit TCQ: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-TCQ-MLX-3bit
- Build 3-bit: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-MLX-3bit
- Build 4-bit TCQ: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-TCQ-MLX-4bit
- Build 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-MLX-4bit
- Coleccion LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Web del autor: https://netprojects.com
