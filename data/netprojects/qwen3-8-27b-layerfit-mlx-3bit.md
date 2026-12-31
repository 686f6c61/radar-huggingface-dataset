# netprojects/Qwen3.8-27B-LayerFit-MLX-3bit

## Resumen

Qwen3.8-27B-LayerFit-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo Qwen3.8-27B, publicada por el usuario netprojects (NetProjects, Paris Michalas) y pensada para ejecutarse en Apple Silicon. No es un modelo entrenado desde cero, sino una conversion cuantizada del checkpoint base Qwen/Qwen3.8-27B, con la particularidad de que aplica una tecnica propia denominada LayerFit: en lugar de asignar el mismo numero de bits a todas las capas, mide la sensibilidad de cada bloque (MLP, atencion, atencion lineal, embeddings y cabeza de salida) y reparte un presupuesto fijo de bits alli donde mas reduce el error.

El resultado ocupa 13,1 GB en disco (13,2 GB de repositorio) y esta disenado para Macs de 24 GB de memoria unificada, manteniendo la torre de vision en bf16 y una longitud de contexto de 262K tokens. Segun la model card, el modelo conserva la cabeza de prediccion multi-token (MTP) del modelo base cuantizada a 8 bits para acelerar la decodificacion. La licencia es Apache-2.0, la misma del modelo original.

Su relevancia practica es acotada pero clara: permite ejecutar un modelo multimodal de 27.000 millones de parametros en un portatil Apple con 24 GB de RAM, con un formato estandar compatible con mlx-lm, mlx-vlm y LM Studio, y con una perdida de calidad medida frente a bf16 (93,5 % de acuerdo top-1 en una comprobacion de 12 prompts). El repositorio tiene 68 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5, segun la etiqueta `qwen3_5`), con bloques de atencion y atencion lineal, torre de vision y cabeza de prediccion multi-token (MTP) |
| Parametros totales | 27B (denominacion del modelo base; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 262K tokens |
| Tipos de cuantizacion | 3 bits con asignacion por capa (LayerFit), precision mixta; torre de vision en bf16; cabeza MTP en 8 bits |
| Idiomas soportados | no disponible (la model card menciona pruebas en ingles, otros idiomas, codigo, tool calls y matematicas, sin listar idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |
| Tamano en disco | 13,1 GB (repositorio: 13,2 GB) |
| Pipeline | image-text-to-text |
| Ventana de memoria pico | 15,0 GB con un prompt de 8K tokens |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura transformer con atencion estandar combinada con bloques de atencion lineal, torre de vision para entrada de imagenes y una cabeza de prediccion multi-token (MTP) que permite decodificacion especulativa. Esta build no ha sido entrenada por netprojects: es una cuantizacion post-entrenamiento del checkpoint oficial de Qwen, por lo que los datos de entrenamiento, el numero de tokens y la composicion del dataset son los del modelo base y no se detallan en la informacion disponible.

La innovacion tecnica de esta ficha es LayerFit. El procedimiento mide primero cuanto degrada cada parte del modelo al cuantizarla a pocos bits (cada capa de MLP, atencion y atencion lineal, ademas de los embeddings y la cabeza de salida) y despues distribuye un presupuesto fijo de tamano entre las capas que mas se benefician de una mayor precision. La receta exacta se publica en `layerfit-recipe.json`. Segun la model card, frente a una cuantizacion uniforme de 3 bits del mismo tamano, LayerFit pasa de 84,4 % a 88,6 % de acuerdo top-1 con bf16, reduce el error KL un 38 % y mejora GSM8K-50 de 44/50 a 45/50. La torre de vision se mantiene en bf16 y la cabeza MTP se cuantiza a 8 bits para no penalizar la decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional multi-turno con hasta 262K tokens de contexto.
- Entrada de imagen y texto (pipeline `image-text-to-text`), con torre de vision en bf16.
- Razonamiento y matematicas: la model card reporta 43/50 en GSM8K-50 con el modo de pensamiento desactivado.
- Generacion de codigo: la model card reporta 3/3 en pruebas de codigo con tool calls.
- Tool calling / function calling: la model card reporta 2/2 en pruebas de tool calls con modo de pensamiento.
- Decodificacion especulativa mediante la cabeza MTP incluida a 8 bits, que segun el autor eleva la velocidad de 41 a 51 tok/s en un M5 Max.
- Modo de pensamiento (thinking) del modelo base, con etiquetas think, aunque las pruebas citadas se hicieron con el modo desactivado.
- Capacidades multilingues: no detalladas; la model card solo indica que el harness de evaluacion incluye ingles, otros idiomas, codigo, tool calls y matematicas.

## Casos de uso

- Asistente local multimodal en un Mac de 24 GB: el modelo acepta imagenes y texto y cabe en memoria unificada con un prompt de 8K tokens consumiendo 15,0 GB pico, lo que permite describir capturas, diagramas o documentos escaneados sin enviar datos a la nube.
- Analisis de documentos largos: con 262K tokens de contexto se pueden procesar informes, contratos o bases de codigo extensas en una sola pasada, util para resumen y extraccion de datos en equipos que trabajan con material confidencial.
- Generacion de codigo asistida en el portatil: la build supera las pruebas de codigo con tool calls de la model card, por lo que puede integrarse en flujos locales de edicion de codigo con llamadas a herramientas (ejecucion de tests, lectura de ficheros) sin depender de una API externa.
- Agentes de un solo equipo con razonamiento multi-paso: el soporte de tool calling y el modo de pensamiento permiten cadenas de llamadas a herramientas; la cabeza MTP acelera la decodificacion, que es el cuello de botella en bucles de agente.
- Prototipado de aplicaciones de vision por computador: al conservar la torre de vision en bf16, sirve para validar pipelines de image-text-to-text en local antes de llevarlos a produccion con un modelo mayor.
- Evaluacion de tecnicas de cuantizacion: el repositorio publica la receta LayerFit y metricas comparativas frente a 3 bits uniforme, lo que lo convierte en una referencia reproducible para investigadores que estudian cuantizacion de precision mixta por capa.
- Inferencia offline en entornos sin GPU dedicada: al ejecutarse sobre MLX en Apple Silicon, cubre escenarios de campo, aviacion o laboratorio donde no hay acceso a CUDA ni a servicios en la nube.

## Benchmarks y rendimiento

Datos publicados en la model card (harness propio del autor, pesos de lenguaje, 32 pasajes de 512 tokens en ingles, otros idiomas, codigo, tool calls y matematicas, frente a su conversion MLX en bf16; GSM8K-50 con pensamiento desactivado):

| Prueba | 3 bits uniforme | LayerFit 3 bits |
|---|---|---|
| Acuerdo top-1 con bf16 | 84,4 % | 88,6 % |
| Error KL | linea base | 38 % menor |
| GSM8K-50 | 44/50 | 45/50 |

Metricas de esta build concreta:

| Metrica | Valor |
|---|---|
| Acuerdo top-1 con bf16 (comprobacion de 12 prompts) | 93,5 % (KL 0,061) |
| GSM8K-50, pensamiento desactivado | 43/50 |
| Tool calls, codigo | 3/3 |
| Tool calls, pensamiento | 2/2 |
| Entrada de imagen | pasa |
| Memoria pico con prompt de 8K tokens | 15,0 GB |
| Decodificacion en M5 Max (indicativa) | 41 tok/s; 51 tok/s con MTP |

No se han publicado en la informacion disponible resultados de benchmarks oficiales de Qwen para el modelo base; la model card remite a la ficha de Qwen/Qwen3.8-27B.

## Requisitos de hardware

- Memoria: 15,0 GB pico con un prompt de 8K tokens; el autor recomienda Macs de 24 GB de memoria unificada para esta build de 13,1 GB.
- GPU: exclusivamente Apple Silicon (MLX). No hay soporte CUDA en este repositorio; para GPU NVIDIA habria que usar otras builds del modelo base.
- Encaje en consumer: si, en Mac de 24 GB. El autor publica builds alternativos para 16 GB (2 bits, 9,1 GB, solo texto; 2,5 bits, 11,5 GB), 32 GB (4 bits, 16,5 GB) y 48 GB o mas (6 y 8 bits de lmstudio-community o mlx-community).
- Ajuste de memoria: el autor sugiere `sudo sysctl iogpu.wired_limit_mb=12800` para builds de 16 GB en modo stretch, con prompts de pocos miles de tokens.
- Despliegue: mlx-vlm (`python -m mlx_vlm.generate`), mlx-lm (`mlx_lm.generate`) y LM Studio. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no cargan pesos MLX.
- Decodificacion especulativa: se activa con `--draft-model` apuntando al mismo repositorio y `--draft-kind mtp`.
- Throughput: 41 tok/s en un M5 Max, 51 tok/s con MTP, segun el autor y con caracter indicativo (maquina no silenciosa).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-LayerFit-MLX-3bit (esta build) | 27B | 262K | 3 bits LayerFit, 13,1 GB | Apache-2.0 | Hugging Face, MLX |
| Qwen3.8-27B-LayerFit-MLX-4bit | 27B | 262K | 4 bits LayerFit, 16,5 GB | Apache-2.0 | Hugging Face, MLX |
| Qwen3.8-27B-LayerFit-MLX-2bit | 27B | no disponible | 2 bits LayerFit, 9,1 GB, solo texto | Apache-2.0 | Hugging Face, MLX |
| Qwen3.8-27B-LayerFit-TCQ-MLX-3bit | 27B | 262K | 3 bits LayerFit TCQ, 11,7 GB, requiere `--trust-remote-code` | Apache-2.0 | Hugging Face, MLX |
| Qwen/Qwen3.8-27B (base) | 27B | 262K | sin cuantizar (bf16) | Apache-2.0 | Hugging Face |

Frente a las builds uniformes de 6 y 8 bits de lmstudio-community o mlx-community, el propio autor indica que LayerFit no aporta ventaja por encima de 48 GB de memoria. No se dispone de datos para comparar con modelos de otros fabricantes de tamano equivalente.

## Limitaciones y advertencias

- Es una cuantizacion de 3 bits: aunque LayerFit reduce la perdida, el acuerdo top-1 con bf16 es del 93,5 % en la comprobacion del autor, no del 100 %; se esperan degradaciones en tareas sensibles a precision.
- Las metricas de la model card proceden del harness del propio autor (32 pasajes de 512 tokens, GSM8K-50 con pensamiento desactivado) y no de una evaluacion independiente; deben tomarse como indicativas.
- La build de 3 bits no es solo texto: incluye la torre de vision en bf16, lo que explica su tamano frente a la build de 2 bits (9,1 GB, solo texto).
- La ejecucion esta restringida a Apple Silicon y a las librerias MLX; no hay pesos GGUF ni safetensors estandar para CUDA en este repositorio.
- El contexto anunciado es de 262K tokens, pero el autor advierte que en Macs de 16 GB en modo stretch hay que limitar los prompts a unos pocos miles de tokens; en 24 GB la memoria pico medida es de 15,0 GB con 8K tokens, por lo que prompts muy largos seguiran consumiendo memoria adicional.
- La cabeza MTP esta cuantizada a 8 bits; su ganancia de velocidad (41 a 51 tok/s) se midio en un M5 Max y puede variar en otros chips.
- No se detallan sesgos conocidos ni idiomas soportados en la informacion disponible; el modelo base es de Qwen (Alibaba Cloud) y hereda sus sesgos, pero no se documentan aqui.
- Licencia Apache-2.0, permisiva para uso comercial, con obligacion de conservar LICENSE y NOTICE. LayerFit es una marca registrada de NetProjects; el autor declara no estar afiliado a Alibaba Cloud ni al equipo de Qwen.
- El recuento de parametros de 27B procede de la denominacion del modelo base y no esta verificado en el repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Coleccion de builds LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Build 2 bits: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-MLX-2bit
- Build 2,5 bits: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-MLX-2.5bit
- Build 2,5 bits TCQ: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-TCQ-MLX-2.5bit
- Build 3 bits TCQ: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-TCQ-MLX-3bit
- Build 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-MLX-4bit
- Build 4 bits TCQ: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-TCQ-MLX-4bit
- Sitio del autor: https://netprojects.com
