# netprojects/Qwen-Concept-27B-LayerFit-MLX-4bit

## Resumen

Qwen-Concept-27B-LayerFit-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo ConceptCountry/qwen-concept-27b, una variante con pesos editados de Qwen3.8-27B orientada a razonar con menos tokens. La publica el usuario netprojects (Paris Michalas, NetProjects) y esta pensada para ejecutarse en Apple Silicon, concretamente en Macs de 32 GB de memoria unificada. El repositorio ocupa 16,5 GB en disco y mantiene la torre de vision en bf16 junto con la cabeza de prediccion multi-token (MTP) del modelo base en 8 bits.

La innovacion principal es LayerFit, una busqueda por capas que asigna un presupuesto de bits no uniforme: mide cuanto sufre cada bloque (MLP, atencion, atencion lineal, embeddings y cabeza de salida) al cuantizar y reparte los bits donde mas importa. Segun el autor, con el mismo tamano que una cuantizacion 4-bit estandar, LayerFit alcanza un 93,9 % de acuerdo top-1 con bf16 frente al 92,6 % del estandar, y reduce el error KL un 37 % (0,0224 frente a 0,0354).

Es relevante porque permite ejecutar un modelo de 27B con vision y modo thinking en hardware de consumo Apple, usando las herramientas estandar del ecosistema MLX (mlx-lm, mlx-vlm, LM Studio) sin conversiones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia qwen3_5, con atencion lineal y torre de vision); pesos con edicion de pesos sobre Qwen3.8-27B |
| Parametros totales | 27B (segun nombre del modelo; recuento no verificado en el repo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (LayerFit, precision mixta por capa); torre de vision en bf16; cabeza MTP en 8 bits |
| Idiomas soportados | no disponible (el harness de evaluacion incluye ingles, otros idiomas, codigo, tool calls y matematicas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint ConceptCountry/qwen-concept-27b, que a su vez deriva de Qwen3.8-27B con pesos editados para reducir el numero de tokens de razonamiento. La arquitectura subyacente pertenece a la familia qwen3_5 e incluye bloques de atencion lineal ademas de atencion estandar, torre de vision para entrada de imagen y una cabeza de prediccion multi-token (MTP) que permite decodificacion especulativa. El proceso de cuantizacion LayerFit evalua la sensibilidad de cada capa (MLP, atencion, atencion lineal, embeddings y cabeza de salida) y asigna bits de forma no uniforme bajo un presupuesto fijo de tamano; la receta exacta se publica en `layerfit-recipe.json` y fue validada originalmente sobre la base Qwen3.8-27B y re-comprobada sobre este modelo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base; esos datos corresponderian a la model card del checkpoint original.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas (segun el conjunto de evaluacion del autor).
- Razonamiento con modo thinking, orientado a consumir menos tokens que el modelo original.
- Entrada de imagen (pipeline image-text-to-text) mediante la torre de vision en bf16.
- Generacion de codigo y resolucion de problemas matematicos (evaluado con GSM8K).
- Soporte de tool calling / function calling (prueba de tool call superada segun el autor).
- Decodificacion especulativa mediante la cabeza MTP incluida en 8 bits.
- Ejecucion en Apple Silicon con mlx-lm, mlx-vlm y LM Studio.

## Casos de uso

- Asistente local en Mac de 32 GB: el modelo cabe en memoria unificada (16,5 GB en disco) y permite conversaciones multimodales sin conexion a servicios externos, usando mlx-vlm para entradas de imagen.
- Analisis de imagenes y documentos escaneados: la torre de vision en bf16 permite describir fotos o extraer informacion de capturas y diagramas desde la linea de comandos con `mlx_vlm.generate`.
- Generacion de codigo asistida en el portatil: el soporte de tool calling y la decodificacion MTP aceleran la generacion de funciones y scripts en un entorno de desarrollo local.
- Razonamiento con presupuesto de tokens reducido: al estar editado para pensar con menos tokens, es adecuado para tareas de clasificacion, resumen o respuesta directa donde el coste por token importa.
- Evaluacion e investigacion de tecnicas de cuantizacion: la receta LayerFit y las metricas de acuerdo top-1 y KL permiten reproducir y comparar estrategias de precision mixta frente a cuantizacion uniforme.
- Integracion en LM Studio: al ser formato MLX estandar, se carga directamente en LM Studio para prototipado de chatbots con vision en escritorio.
- Resolucion de problemas matematicos de nivel escolar: el modelo obtiene 47/50 en GSM8K-50 con thinking desactivado, lo que lo hace util para tutoria o verificacion basica.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantizacion (harness propio, solo pesos de lenguaje, frente a su build bf16 de ConceptCountry/qwen-concept-27b):

| Metrica | Standard 4-bit | LayerFit 4-bit |
|---|---|---|
| Acuerdo top-1 con bf16 | 92,6 % | 93,9 % |
| Error KL | 0,0354 | 0,0224 (37 % menor) |

Pruebas funcionales de este build:

| Prueba | Resultado |
|---|---|
| GSM8K-50 (thinking off) | 47/50 |
| Coding | 3/3 |
| Tool call | pass |
| Thinking | 2/2 |
| Image input | pass |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible; el autor remite a la model card de ConceptCountry/qwen-concept-27b para los resultados del modelo original.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 16,5 GB de pesos en disco; el autor recomienda un Mac de 32 GB para dejar margen a macOS y a prompts largos.
- GPU recomendadas: Apple Silicon con 32 GB de memoria unificada (series M con esa configuracion). No esta pensado para GPUs NVIDIA.
- Cabe en GPU de consumo: si, en Macs de 32 GB; existen builds alternativos del mismo autor para 16 GB (2-bit, 9,1 GB y 2.5-bit, 11,5 GB), 24 GB (3-bit, 13,1 GB) y 48 GB o mas (6-bit y 8-bit).
- Opciones de despliegue: mlx-lm (texto), mlx-vlm (imagen y texto), LM Studio; decodificacion especulativa con `--draft-kind mtp`.
- Latencia y throughput: no disponibles; el autor indica que la cabeza MTP en 8 bits acelera la decodificacion, pero no publica cifras.
- Ajuste de memoria: el autor sugiere `sudo sysctl iogpu.wired_limit_mb=12800` para builds ajustados (2.5-bit en 16 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen-Concept-27B-LayerFit-MLX-4bit | 27B | no disponible | MLX 4-bit, Apple Silicon 32 GB | Apache-2.0 | Vision en bf16, MTP en 8 bits, 16,5 GB |
| Qwen-Concept-27B-LayerFit-MLX-3bit | 27B | no disponible | MLX 3-bit, Apple Silicon 24 GB | Apache-2.0 | 13,1 GB, mismo autor |
| Qwen-Concept-27B-LayerFit-MLX-2bit | 27B | no disponible | MLX 2-bit, Apple Silicon 16 GB | Apache-2.0 | 9,1 GB, solo texto |
| ConceptCountry/qwen-concept-27b | 27B | no disponible | Pesos originales (bf16) | Apache-2.0 | Modelo base sin cuantizar |
| Qwen-Concept-27B-MLX-6bit / 8bit | 27B | no disponible | MLX 6/8-bit, Apple Silicon 48 GB+ | Apache-2.0 | Builds estandar sin LayerFit |

No se dispone de datos de benchmarks comparativos frente a modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de fidelidad respecto a bf16 (93,9 % de acuerdo top-1 en el harness del autor); tareas sensibles a precision pueden degradarse.
- El recuento de parametros (27B) procede del nombre del modelo y no esta verificado en el repositorio.
- No se especifican los idiomas soportados ni la longitud de contexto; el harness de evaluacion menciona varios idiomas, pero sin lista oficial.
- El modelo base tiene pesos editados para reducir tokens de razonamiento; no se documenta el impacto de esa edicion en tareas que requieren cadenas de razonamiento largas.
- Los benchmarks publicados son del autor de la cuantizacion, con harness propio y muestras pequenas (GSM8K-50, 3 pruebas de coding); no sustituyen a evaluaciones estandar.
- La licencia Apache-2.0 permite uso comercial, pero el autor declara no estar afiliado al publicador de ConceptCountry/qwen-concept-27b; conviene revisar LICENSE y NOTICE del repositorio.
- Solo es ejecutable en Apple Silicon con el stack MLX; no hay pesos GGUF ni soporte para CUDA en este repositorio.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Qwen-Concept-27B-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/ConceptCountry/qwen-concept-27b
- Build 2-bit: https://huggingface.co/netprojects/Qwen-Concept-27B-LayerFit-MLX-2bit
- Build 2.5-bit: https://huggingface.co/netprojects/Qwen-Concept-27B-LayerFit-MLX-2.5bit
- Build 3-bit: https://huggingface.co/netprojects/Qwen-Concept-27B-LayerFit-MLX-3bit
- Build 6-bit: https://huggingface.co/netprojects/Qwen-Concept-27B-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Qwen-Concept-27B-MLX-8bit
- Coleccion LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Web del autor: https://netprojects.com
