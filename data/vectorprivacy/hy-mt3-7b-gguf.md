# VectorPrivacy/Hy-MT3-7B-GGUF

## Resumen

Hy-MT3-7B-GGUF es una cuantización en formato GGUF del modelo de traducción Hy-MT3-7B desarrollado por Tencent Hunyuan, publicada por el usuario VectorPrivacy para su uso en la aplicación de mensajería privada Vector. El modelo base es un transformer denso de 7.504.568.320 parámetros orientado específicamente a tareas de traducción automática, y esta variante concreta emplea la cuantización IQ3_XXS generada con imatrix por mradermacher.

La relevancia de esta publicación radica en su enfoque en inferencia local: con un tamaño de archivo de 3,05 GB (frente a los 5,15 GB de una cuantización Q4_K_M), el modelo cabe en GPUs de consumo y permite traducir mensajes en el propio dispositivo del usuario sin enviar datos a servidores externos. El repositorio es una copia byte a byte del archivo de mradermacher renombrado bajo la cuenta de Vector, con verificación por SHA-256.

La arquitectura declarada en el GGUF es `hunyuan-dense`, compatible con llama.cpp y otros runtimes GGUF. La licencia es Apache-2.0, heredada del modelo original de Tencent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (`hunyuan-dense` en metadatos GGUF) |
| Parametros totales | 7.504.568.320 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ3_XXS (imatrix); el autor menciona Q4_K_M como alternativa de mayor tamano |
| Idiomas soportados | No disponible en los metadatos; la model card menciona pares de traduccion con japones y chino, y una evaluacion sobre 16 direcciones |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`Hy-MT3-7B-IQ3_XXS.gguf`, 3.048.648.576 bytes) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre el entrenamiento del modelo base: no se indica el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Lo unico disponible es la arquitectura declarada en los metadatos del GGUF (`hunyuan-dense`), que corresponde a un transformer denso de aproximadamente 7.500 millones de parametros.

La innovacion destacable de esta publicacion no esta en el modelo sino en el proceso de cuantizacion: se trata de un build IQ3_XXS con matriz de importancia (imatrix) generado por mradermacher, que reduce el peso a 3,05 GB manteniendo, segun el autor, mejor calidad de traduccion en chat que el modelo Hy-MT3 1.8B en Q4_0. En una comparacion ciega sobre 620 mensajes cortos de chat en 16 direcciones, evaluada por un modelo de lenguaje, 491 traducciones de esta variante fueron calificadas como naturales y correctas frente a 290 del modelo 1.8B, y 17 fueron calificadas como erroneas frente a 97.

## Capacidades

- Traduccion automatica entre pares de idiomas, con enfasis en direcciones que incluyen chino y japones segun la model card.
- Traduccion orientada a mensajes cortos de chat, segun la evaluacion descrita por el autor.
- Ejecucion local en dispositivo (`on-device`), sin salida de datos a servidores externos.
- Compatibilidad con runtimes GGUF como llama.cpp.
- Formato conversacional (tag `conversational` en los metadatos del Hub).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Mensajeria privada con traduccion en dispositivo: integracion en una app de chat (como Vector) para traducir mensajes entrantes en el propio dispositivo del lector, con un archivo de 3,05 GB que cabe en GPUs de consumo.
- Traduccion de conversaciones multi-turno en tiempo real: el modelo esta ajustado para mensajes cortos de chat, con una evaluacion especifica sobre 620 mensajes en 16 direcciones.
- Despliegue en equipos con VRAM limitada: la cuantizacion IQ3_XXS permite ejecutar un modelo de 7B en GPUs donde una Q4_K_M de 5,15 GB no cabria.
- Traduccion de contenido sensible con requisito de privacidad: al ejecutarse localmente, es adecuado para entornos donde no se permite enviar texto a APIs externas.
- Prototipado de pipelines de traduccion con llama.cpp: el formato GGUF estandar facilita la integracion en herramientas existentes sin infraestructura adicional.
- Traduccion de mensajes en aplicaciones de escritorio o moviles con aceleracion GPU moderada, dado el tamano reducido del archivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BLEU, COMET, etc.) en la informacion disponible. El unico dato de evaluacion es la comparacion ciega descrita por el autor:

| Evaluacion | Hy-MT3-7B IQ3_XXS | Hy-MT3-1.8B Q4_0 |
|---|---|---|
| Traducciones naturales y correctas (de 620) | 491 | 290 |
| Traducciones erroneas (de 620) | 17 | 97 |

La evaluacion cubre 620 mensajes cortos de chat en 16 direcciones y fue juzgada por un modelo de lenguaje. No se detalla el juez utilizado ni la metodologia completa.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,05 GB solo para los pesos en IQ3_XXS; con overhead de contexto y runtime, el consumo real sera algo superior (no se proporciona cifra exacta).
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; el autor indica que el objetivo es "caber en mas GPUs" frente a la Q4_K_M de 5,15 GB.
- Cabe en GPU de consumo: si, al ser un archivo de 3,05 GB es compatible con GPUs de consumo con al menos 4 GB de VRAM, aunque no se confirman modelos concretos.
- Opciones de despliegue: llama.cpp y otros runtimes GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / cuantizacion | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Hy-MT3-7B-GGUF (esta ficha) | 7,5B | GGUF IQ3_XXS | 3,05 GB | Apache-2.0 | Copia de mradermacher i1-IQ3_XXS |
| Hy-MT3-7B (Q4_K_M) | 7,5B | GGUF Q4_K_M | 5,15 GB | Apache-2.0 | Mayor tamano, referenciado por el autor |
| Hy-MT3-1.8B (Q4_0) | 1,8B (aproximado) | GGUF Q4_0 | No disponible | No disponible | Peor resultado en la comparacion ciega del autor (290 correctas frente a 491) |

No se dispone de datos de otros modelos de traduccion comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El `eos_token_id` del archivo GGUF es incorrecto: apunta al token `$`. Es necesario configurar la detencion en `<|eos|>` (token 127960) para evitar generaciones truncadas o erroneas.
- La redaccion de la instruccion afecta al rendimiento: con la formulacion en ingles, esta cuantizacion puede dejar texto en japones sin traducir. El autor recomienda usar la formulacion en chino de Tencent para todos los pares de idiomas, incluso sin chino.
- La cuantizacion IQ3_XXS es agresiva (3 bits), por lo que cabe esperar cierta perdida de calidad frente a cuantizaciones mayores como Q4_K_M, aunque no se cuantifica esa perdida.
- No hay informacion sobre sesgos, idiomas exactamente soportados ni longitud de contexto maxima.
- No se documentan resultados de benchmarks estandar, solo una evaluacion subjetiva juzgada por un modelo de lenguaje.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente y poco validada por la comunidad.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base es de Tencent Hunyuan y la cuantizacion de mradermacher; conviene verificar las condiciones del modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VectorPrivacy/Hy-MT3-7B-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Cuantizacion original de mradermacher: https://huggingface.co/mradermacher/Hy-MT3-7B-i1-GGUF
- Aplicacion Vector: https://vectorapp.io
