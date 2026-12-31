# netprojects/Qwen3.8-27B-LayerFit-MLX-4bit

## Resumen

Qwen3.8-27B-LayerFit-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo multimodal Qwen3.8-27B de Qwen (Alibaba), publicada por el usuario netprojects. El modelo base es un transformer de 27.000 millones de parametros con capacidad image-text-to-text, ventana de contexto de 262.144 tokens y una cabeza de prediccion multi-token (MTP) que acelera la decodificacion. Esta version emplea LayerFit, una tecnica de cuantizacion de precision mixta por capas que distribuye un presupuesto fijo de bits alli donde cada bloque (MLP, atencion, atencion lineal, embeddings y cabeza de salida) sufre mas al bajar de precision.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 27B con vision y contexto de 262K en Macs de 32 GB de memoria unificada, algo fuera del alcance de las cuantizaciones uniformes de 4 bits en ese hardware. El repo ocupa 16,5 GB en disco, mantiene la torre de vision en bf16 y la cabeza MTP en 8 bits, y es compatible con mlx-lm, mlx-vlm y LM Studio sin codigo personalizado. La licencia es Apache-2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atencion lineal y cabeza de prediccion multi-token (MTP); detalles internos no disponibles |
| Parametros totales | 27.000 millones (segun nombre del modelo base; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | 4 bits con precision mixta por capas (LayerFit); torre de vision en bf16; cabeza MTP en 8 bits |
| Idiomas soportados | no disponible (la model card menciona evaluacion en ingles, otros idiomas, codigo, tool calls y matematicas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (mlx, mlx-vlm, mlx-lm) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer multimodal de 27B parametros que combina bloques de atencion estandar con bloques de atencion lineal, segun se deduce de la descripcion de LayerFit, que menciona "cada capa MLP, atencion y atencion lineal". Incluye una torre de vision para entrada de imagenes y una cabeza de prediccion multi-token (MTP) entrenada por Qwen para decodificacion especulativa, que en esta build se conserva a 8 bits. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion principal de esta build es LayerFit: en lugar de asignar el mismo numero de bits a todas las capas, mide primero cuanto sufre cada bloque al cuantizarse a baja precision y reparte un presupuesto fijo de bits donde mas ayuda. Segun la model card, frente a una cuantizacion uniforme de 4 bits del mismo tamano, LayerFit alcanza un 94,0% de acuerdo top-1 con bf16 (frente a 92,7%), reduce el error KL un 38% y obtiene 46/50 en GSM8K-50 (frente a 44/50). La receta exacta esta en `layerfit-recipe.json` del repositorio.

## Capacidades

- Generacion de texto conversacional en modo chat.
- Razonamiento y matematicas: la model card reporta 44-46/50 en GSM8K-50 con el modo thinking desactivado, y pruebas de thinking 2/2 superadas.
- Generacion de codigo: pruebas de coding 3/3 superadas.
- Tool calling y function calling: pruebas 3/3 superadas.
- Entrada de imagenes (image-text-to-text): la torre de vision se mantiene en bf16 y la prueba de image input pasa.
- Modo thinking (etiquetas think) heredado del modelo base.
- Decodificacion acelerada mediante la cabeza MTP incluida a 8 bits: 60 tok/s frente a 33 tok/s sin MTP en un M5 Max.
- Contexto largo de 262K tokens.
- Capacidades multilingues: no disponibles en detalle; la evaluacion de LayerFit incluye "otros idiomas" ademas del ingles.

## Casos de uso

- Asistente local en Mac de 32 GB: el modelo cabe en memoria unificada con un prompt de 8K tokens (pico de 18,2 GB), lo que permite ejecutar un asistente conversacional multimodal sin depender de la nube y con contexto de 262K para conversaciones largas o documentos extensos.
- Analisis de documentos e imagenes: al mantener la torre de vision en bf16 y aceptar entrada image-text-to-text, sirve para extraer informacion de capturas, diagramas o documentos escaneados dentro de un flujo local en Apple Silicon.
- Generacion de codigo asistida: las pruebas de coding 3/3 y tool calling 3/3 indican que puede integrarse en editores o agentes de codigo que invocan herramientas (ejecutar tests, leer ficheros) en un entorno de desarrollo local.
- Razonamiento matematico de nivel escolar: el rendimiento en GSM8K-50 (44-46/50) lo hace adecuado para tutoria o resolucion de problemas paso a paso en local, con modo thinking activable.
- Agentes multi-paso con herramientas: el soporte de tool calling y el contexto de 262K permiten mantener el estado de tareas largas con muchas llamadas a funciones, util en automatizacion de escritorio o scripts.
- Prototipado rapido con LM Studio: al ser formato MLX estandar, se carga directamente en LM Studio y mlx-vlm, lo que facilita probar prompts multimodales sin infraestructura de servidor.
- Decodificacion acelerada en produccion local: con la cabeza MTP a 8 bits se obtiene aproximadamente el doble de velocidad de decodificacion (60 frente a 33 tok/s en M5 Max), relevante para respuestas interactivas.

## Benchmarks y rendimiento

Datos publicados por el autor de la build (no son benchmarks oficiales de Qwen):

| Prueba | Resultado |
|---|---|
| Acuerdo top-1 con bf16 (12 prompts, esta build) | 96,5% (KL 0,015) |
| GSM8K-50, thinking off (esta build) | 44-46/50 en dos ejecuciones |
| Tool calls | 3/3 |
| Coding | 3/3 |
| Thinking | 2/2 |
| Image input | pasa |
| Memoria pico con prompt de 8K tokens | 18,2 GB |
| Decodificacion en M5 Max | 33 tok/s; 60 tok/s con MTP |

Comparativa LayerFit 4-bit frente a cuantizacion uniforme de 4 bits del mismo tamano:

| Prueba | 4-bit uniforme | LayerFit 4-bit |
|---|---|---|
| Acuerdo top-1 con bf16 | 92,7% | 94,0% |
| Error KL | linea base | 38% menor |
| GSM8K-50 | 44/50 | 46/50 |

Los benchmarks oficiales del modelo base Qwen3.8-27B no se incluyen en la informacion disponible; la model card remite a la ficha de Qwen.

## Requisitos de hardware

- Memoria: 16,5 GB en disco; pico de 18,2 GB con un prompt de 8K tokens; recomendado para Macs de 32 GB de memoria unificada.
- GPU: disenado para Apple Silicon (M1/M2/M3/M4/M5); no es un formato para GPU NVIDIA/AMD.
- En Macs de 16 GB y 24 GB existen builds alternativas del mismo autor (2-bit, 2,5-bit, 3-bit y variantes TCQ) enlazadas en la model card.
- Despliegue: mlx-vlm (imagenes), mlx-lm (texto), LM Studio; la decodificacion con MTP se activa con `--draft-model` y `--draft-kind mtp` en mlx-vlm.
- Latencia y throughput: 33 tok/s sin MTP y 60 tok/s con MTP en un M5 Max (cifra indicativa, segun el autor).
- Para Macs de 48 GB o mas, el autor recomienda builds uniformes de 6 u 8 bits de lmstudio-community o mlx-community.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-LayerFit-MLX-4bit | 27B | 262K | MLX 4-bit | Apache-2.0 | Esta build; 16,5 GB; vision y MTP incluidos |
| Qwen3.8-27B-LayerFit-TCQ-MLX-4bit | 27B | 262K | MLX 4-bit TCQ | Apache-2.0 | 14,8 GB; requiere `--trust-remote-code` |
| Qwen3.8-27B-LayerFit-MLX-3bit | 27B | 262K | MLX 3-bit | Apache-2.0 | 13,1 GB; para Macs de 24 GB |
| Builds uniformes 6/8-bit (lmstudio-community, mlx-community) | 27B | 262K | MLX 6/8-bit | Apache-2.0 | Recomendadas por el autor para 48 GB o mas |

No se dispone de datos de benchmarks de las builds alternativas ni de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de precision: el acuerdo top-1 con bf16 es del 96,5% en la comprobacion de 12 prompts, no del 100%.
- Los benchmarks reportados (GSM8K-50, tool calls, coding) son pruebas reducidas del autor de la build, no evaluaciones oficiales ni exhaustivas.
- El recuento de parametros (27B) procede del nombre del modelo base y no esta verificado; no se deben inferir tamano de pesos ni VRAM a partir de el.
- El rendimiento de decodificacion (33/60 tok/s) se midio en un M5 Max no aislado y es solo indicativo; en chips anteriores sera menor.
- Requiere Apple Silicon y el stack MLX; no es ejecutable en GPU NVIDIA ni en entornos Linux con CUDA.
- La model card no detalla sesgos, idiomas soportados ni riesgos de alucinacion; deben asumirse los del modelo base Qwen3.8-27B.
- El modelo no esta afiliado a Alibaba Cloud ni al equipo de Qwen; LayerFit es una marca de NetProjects.
- Licencia Apache-2.0: permite uso comercial, pero deben conservarse LICENSE y NOTICE del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Coleccion de builds LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Web del autor: https://netprojects.com
