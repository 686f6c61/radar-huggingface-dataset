# netprojects/Qwen3.8-27B-LayerFit-MLX-2.5bit

## Resumen

Qwen3.8-27B-LayerFit-MLX-2.5bit es una cuantizacion de precision mixta del modelo Qwen/Qwen3.8-27B, publicada por NetProjects (Paris Michalas) y optimizada para ejecutarse en Apple Silicon mediante la libreria MLX. El modelo conserva la torre de vision en bf16 y una ventana de contexto de 262.144 tokens, y ocupa 11,5 GB en disco, lo que permite cargarlo en Macs de 16 GB de memoria unificada. La tecnica propietaria LayerFit asigna un numero de bits distinto a cada capa (MLP, atencion, atencion lineal, embeddings y cabeza de salida) en funcion de la sensibilidad medida de cada bloque, en lugar de aplicar una cuantizacion uniforme.

El modelo base es un transformer multimodal de Qwen con 27.781.427.952 parametros (unos 27,8 mil millones), pipeline image-text-to-text y licencia Apache-2.0. Esta version concreta incorpora ademas la cabeza de prediccion multi-token (MTP) del propio Qwen3.8-27B cuantizada a 4 bits, lo que acelera la decodificacion especulativa sin necesidad de un modelo borrador externo.

Su relevancia practica es doble: por un lado, demuestra que una cuantizacion no uniforme a 2,5 bits puede superar a una uniforme del mismo tamano en calidad de salida (83,4 % de acuerdo top-1 frente a 75,9 %, y 46/50 frente a 41/50 en GSM8K-50); por otro, hace viable un modelo de casi 28.000 millones de parametros con vision en hardware de consumo Apple de gama de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.8), con atencion y bloques de atencion lineal; incluye cabeza MTP |
| Parametros totales | 27.781.427.952 (unos 27,8 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | 2,5 bits de precision mixta por capa (LayerFit); torre de vision en bf16; cabeza MTP a 4 bits |
| Idiomas soportados | no disponible (la model card no detalla la lista; el harness de evaluacion menciona ingles, otros idiomas, codigo, tool calls y matematicas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX; compatible con mlx-lm, mlx-vlm y LM Studio |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer multimodal que combina bloques de atencion estandar con bloques de atencion lineal, e incorpora una torre de vision para entrada image-text-to-text. Esta publicacion no reentrena el modelo: es una cuantizacion del checkpoint original. La innovacion esta en el procedimiento LayerFit, que primero mide la degradacion de cada componente (MLP de cada capa, atencion, atencion lineal, embeddings y cabeza de salida) a bits bajos y despues distribuye un presupuesto fijo de bits donde mas contribuye a preservar la salida. La receta exacta se publica en `layerfit-recipe.json`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF/DPO del modelo base en la informacion proporcionada; esos datos corresponden a la model card de Qwen/Qwen3.8-27B. La decodificacion especulativa se apoya en la cabeza MTP incluida a 4 bits, que actua como modelo borrador interno y eleva el throughput de 46 a 51 tok/s en un M5 Max segun el autor.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Entrada de imagen (image-text-to-text) con torre de vision conservada en bf16.
- Generacion de codigo, con verificacion del autor de 3/3 en pruebas de coding.
- Razonamiento matematico (GSM8K-50: 44-46/50 en dos ejecuciones, con thinking desactivado).
- Tool calling / function calling (prueba superada segun el autor).
- Modo de razonamiento con etiquetas think (thinking on/off; las pruebas reportadas usan thinking off).
- Decodificacion especulativa mediante cabeza MTP integrada.
- Capacidades multilingues: el harness de evaluacion cubre ingles y otros idiomas, aunque no se publica lista oficial de idiomas soportados.

## Casos de uso

- Asistente local en Mac de 16 GB: el modelo cabe en 11,5 GB y permite conversaciones multi-turno con contexto largo (hasta 262K tokens) sin salir del equipo, util para entornos con requisitos de privacidad.
- Analisis de documentos e imagenes: al conservar la torre de vision en bf16, puede describir fotografias, capturas o diagramas y responder preguntas sobre ellos mediante `mlx_vlm.generate` con el flag `--image`.
- Generacion de codigo en el editor: integrable en LM Studio o en scripts con mlx-lm para autocompletado y explicacion de funciones; el autor verifica 3/3 en pruebas de coding.
- Automatizacion con tool calling: adecuado para agentes locales que invocan funciones (lectura de ficheros, consultas a APIs) en flujos de varios pasos, con prompts de hasta varios miles de tokens.
- Razonamiento matematico y verificacion: con GSM8K-50 en 44-46/50, sirve para resolver y comprobar problemas aritmeticos en cuadernos o pipelines de evaluacion, activando o desactivando el modo thinking segun la latencia requerida.
- Prototipado de aplicaciones multimodales en Apple Silicon: al usar formato MLX estandar, se puede cargar con mlx-lm, mlx-vlm y LM Studio sin conversion adicional, lo que agiliza experimentos de vision-lenguaje en portatiles.
- Procesamiento de contextos extensos: con 262K tokens de ventana, permite resumir o consultar corpus largos (transcripciones, expedientes) en una sola pasada, siempre que la memoria disponible lo permita.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantizacion (harness propio, solo pesos de lenguaje, 32 pasajes de 512 tokens en ingles, otros idiomas, codigo, tool calls y matematicas; GSM8K-50 con thinking off):

| Prueba | 2,5 bits uniforme | LayerFit 2,5 bits |
|---|---|---|
| Acuerdo top-1 con bf16 | 75,9 % | 83,4 % |
| Error KL (relativo) | baseline | 52 % menor |
| GSM8K-50 | 41/50 | 46/50 |

Comprobaciones especificas de esta build:

| Metrica | Valor |
|---|---|
| Acuerdo top-1 con bf16 (12 prompts) | 90,6 % (KL 0,103) |
| GSM8K-50 (thinking off) | 44-46/50 en dos ejecuciones |
| Tool calls / coding / thinking / imagen | pass (3/3, 2/2, pass) |
| Memoria pico con prompt de 8K tokens | 13,7 GB |
| Decodificacion en M5 Max | 46 tok/s; 51 tok/s con MTP |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval u otros benchmarks oficiales de esta cuantizacion; para los del modelo base debe consultarse la model card de Qwen/Qwen3.8-27B.

## Requisitos de hardware

- VRAM/memoria unificada: 11,5 GB en disco; memoria pico de 13,7 GB con un prompt de 8K tokens. Recomendado para Macs de 16 GB como build "stretch".
- Hardware objetivo: Apple Silicon (series M). El autor reporta 46 tok/s y 51 tok/s con MTP en un M5 Max.
- En Mac de 16 GB conviene cerrar otras aplicaciones, limitar prompts a unos miles de tokens y elevar el limite de memoria de la GPU con `sudo sysctl iogpu.wired_limit_mb=12800` (efecto hasta reiniciar).
- Alternativas de la misma familia: 2-bit (9,1 GB, solo texto) para 16 GB; 3-bit (13,1 GB) para 24 GB; 4-bit (16,5 GB) para 32 GB; builds uniformes de 6 y 8 bits (lmstudio-community o mlx-community) para 48 GB o mas.
- Despliegue: mlx-vlm (multimodal), mlx-lm (texto) y LM Studio. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son compatibles con el formato MLX de esta build.
- No esta pensado para GPU NVIDIA/CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-LayerFit-MLX-2.5bit (esta build) | 27,8 mil M | 262K | 2,5 bits mixta, vision bf16, MTP 4 bits | Apache-2.0 | 11,5 GB; 83,4 % top-1, 46/50 GSM8K-50 |
| Qwen3.8-27B-LayerFit-MLX-2bit | 27,8 mil M | 262K | 2 bits mixta, solo texto | Apache-2.0 | 9,1 GB; para Mac de 16 GB con menos margen |
| Qwen3.8-27B-LayerFit-MLX-3bit | 27,8 mil M | 262K | 3 bits mixta | Apache-2.0 | 13,1 GB; para Mac de 24 GB |
| Qwen3.8-27B-LayerFit-MLX-4bit | 27,8 mil M | 262K | 4 bits mixta | Apache-2.0 | 16,5 GB; para Mac de 32 GB |
| Qwen/Qwen3.8-27B (original) | 27,8 mil M | 262K | bf16 | Apache-2.0 | Referencia de calidad; requiere mucha mas memoria |

No se dispone en la informacion proporcionada de comparaciones con cuantizaciones uniformes de otros autores (mlx-community, lmstudio-community) mas alla de la tabla del propio autor, que situa a LayerFit 2,5 bits por delante de una build uniforme del mismo tamano.

## Limitaciones y advertencias

- Es una cuantizacion a 2,5 bits: el acuerdo top-1 con bf16 es del 90,6 % en la comprobacion de 12 prompts y del 83,4 % en el harness ampliado, por lo que existe degradacion respecto al modelo original, especialmente en tareas sensibles a tokens exactos.
- El error KL de 0,103 y la perdida de calidad en GSM8K (44-46/50 frente al modelo completo) implican mayor riesgo de alucinacion y de errores aritmeticos que en bf16.
- En Mac de 16 GB es una build "stretch": requiere cerrar aplicaciones, limitar la longitud del prompt y ajustar el limite de memoria de la GPU; los prompts largos pueden provocar presion de memoria.
- Solo funciona en Apple Silicon con MLX; no es desplegable en CUDA, vLLM, llama.cpp, Ollama ni TGI sin conversion.
- La lista oficial de idiomas soportados no esta publicada en esta ficha; el rendimiento fuera del ingles no esta cuantificado.
- Licencia Apache-2.0 permite uso comercial, pero el autor declara no estar afiliado a Alibaba Cloud ni al equipo de Qwen; LayerFit es una marca registrada de NetProjects.
- Las cifras de rendimiento (46-51 tok/s) proceden de un M5 Max y el propio autor las califica de indicativas; el throughput variara segun el chip y la carga del sistema.
- No se han publicado benchmarks oficiales (MMLU, HumanEval) de esta cuantizacion; las cifras disponibles son del harness del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-MLX-2.5bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Build 2-bit: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-MLX-2bit
- Build 3-bit: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-MLX-3bit
- Build 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-MLX-4bit
- Coleccion de builds LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor (selector de builds por Mac): https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
