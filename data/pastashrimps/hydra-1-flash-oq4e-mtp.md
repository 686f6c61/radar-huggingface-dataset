# pastashrimps/Hydra-1-Flash-oQ4e-mtp

## Resumen

Hydra-1-Flash-oQ4e-mtp es una conversion cuantizada en formato MLX del modelo Hydra-1-Flash de Perplexity AI, un modelo de mezcla de expertos (MoE) de 321.323B parametros totales disenado especificamente para investigacion web (deep research) y tareas image-text-to-text. El checkpoint original ha sido cuantizado por el usuario pastashrimps mediante la herramienta oQ4e de oMLX 0.8.6rc1, con una asignacion de bits personalizada para los expertos enrutados que reduce el peso medio a 4.851 bits por peso, manteniendo el codificador de vision en BF16 y la cabeza de prediccion multi-token (MTP) nativa.

La relevancia de esta variante radica en que permite ejecutar un modelo de 321B parametros en entornos Apple Silicon con MLX, reduciendo el almacenamiento a aproximadamente 194.9 GB frente al checkpoint FP8 original. Al conservar la cabeza MTP, la generacion especulativa se realiza sin modelo borrador externo, lo que acelera la inferencia. La licencia MIT facilita su uso comercial y su integracion en pipelines de investigacion automatizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con codificador de vision y cabeza MTP; backbone GLM5 Next (tag `glm5_next`) |
| Parametros totales | 321.323B (313.327B backbone de lenguaje, 0.564B vision encoder, 7.433B cabeza MTP) |
| Parametros activos | 8 de 288 expertos por capa MoE (42 capas MoE); total activo no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine (75.938%), 5-bit affine (21.052%), 8-bit affine (2.793%), BF16 (0.189%), FP32 (0.027%); media 4.851 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | MIT (Copyright 2026 Perplexity AI, Inc.) |
| Formato de pesos | MLX safetensors (shards); ~194.9 GB totales |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 42 capas MoE, donde cada capa enruta cada token a 8 de 288 expertos. Incluye un codificador de vision de 0.564B parametros en BF16 y una cabeza de prediccion multi-token (MTP) de 7.433B parametros, que permite decodificacion especulativa nativa sin modelo borrador separado. El backbone de lenguaje tiene 313.327B parametros.

El proceso de cuantizacion de esta variante utilizo oQ4e en oMLX 0.8.6rc1 con asignacion de bits personalizada para los expertos enrutados. La calibracion empleo 1.024 secuencias de 512 tokens, seguida de redondeo ponderado por importancia y refinamiento capa por capa. Cada una de las 42 capas MoE se evaluo en tres configuraciones de precision para medir la fidelidad respecto al checkpoint FP8 fuente: cuatro capas usan 5 bits para las proyecciones gate, up y down, y 16 capas adicionales usan 5 bits solo en la proyeccion down; el resto de pesos de expertos enrutados usan 4 bits. Cada grupo de 64 pesos afines comparte escala y sesgo en BF16, anadiendo 0.5 bits por peso. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y deep research orientado a busqueda web.
- Entrada de imagen y texto (pipeline image-text-to-text) mediante codificador de vision en BF16.
- Soporte de tool calling / function calling, probado en oMLX 0.8.6rc1.
- Coordinacion entre agentes y ejecucion de codigo en sandbox a traves del harness de Hydra de Perplexity.
- Decodificacion especulativa nativa mediante cabeza MTP incluida en el checkpoint.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion web automatizada: el modelo esta entrenado especificamente para deep research y puede integrarse con el harness de Hydra para orquestar busquedas, sintetizar fuentes y generar informes estructurados.
- Agentes multi-paso con tool calling: su soporte nativo de function calling y coordinacion entre agentes permite construir pipelines donde el modelo decide que herramientas invocar y encadena resultados.
- Analisis de documentos con imagenes: el codificador de vision en BF16 habilita tareas image-text-to-text como extraccion de informacion de capturas, graficos o paginas escaneadas dentro de un flujo de investigacion.
- Ejecucion de codigo en sandbox: combinado con el harness de Hydra, el modelo puede generar y ejecutar codigo de forma aislada para validar hipotesis o procesar datos durante una investigacion.
- Despliegue local en Apple Silicon: al estar en formato MLX con cuantizacion 4-5 bits, es adecuado para entornos con memoria unificada amplia donde se requiera privacidad de datos sin depender de APIs externas.
- Generacion acelerada con MTP: en escenarios de inferencia interactiva, la cabeza MTP incluida reduce la latencia sin necesidad de cargar un modelo borrador adicional.
- Asistente conversacional con contexto de investigacion: su naturaleza conversacional y su entrenamiento en research lo hacen adecuado para sesiones donde el usuario refina consultas progresivamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: el checkpoint completo ocupa 194.879 GB (194.858 GB de tensores mas cabeceras, tokenizer y configuracion).
- VRAM/memoria unificada estimada: al menos ~195 GB para cargar los pesos en precision de almacenamiento; se requiere memoria adicional para el contexto KV y buffers de inferencia.
- GPU recomendadas: no disponible en la informacion proporcionada; el formato MLX esta orientado a Apple Silicon con memoria unificada.
- Cabe en GPU consumer: no, dado el tamano de 321B parametros y ~195 GB de pesos.
- Opciones de despliegue: oMLX 0.8.6rc1 (probado con MTP nativo, entrada de imagen y tool calls); otras opciones no disponibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hydra-1-Flash-oQ4e-mtp | 321.323B (MoE, 8/288) | no disponible | MIT | MLX safetensors 4-5 bit | Variante cuantizada con MTP y vision BF16 |
| perplexity-ai/hydra-1-flash (FP8) | 321B (MoE) | no disponible | MIT | FP8 | Checkpoint fuente sin cuantizar a 4-5 bits |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de alternativas en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo es una cuantizacion de 4-5 bits: puede existir degradacion de calidad respecto al checkpoint FP8 original, especialmente en tareas sensibles a precision numerica.
- Riesgo de alucinacion inherente a modelos de lenguaje, agravado en tareas de investigacion donde las fuentes deben verificarse.
- Longitud de contexto e idiomas soportados no disponibles; no se puede garantizar cobertura multilingue ni ventanas largas.
- Requiere activar MTP manualmente en la configuracion del modelo antes de cargarlo en oMLX.
- El despliegue esta orientado a MLX/oMLX; no se documentan conversiones a GGUF, vLLM u otros runtimes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria publica.
- Aunque la licencia es MIT, el copyright pertenece a Perplexity AI, Inc.; conviene revisar los terminos del modelo base para usos derivados.
- El tamano de ~195 GB exige infraestructura de memoria unificada muy alta; no es viable en hardware consumer convencional.

## Enlaces

- Hugging Face (variante cuantizada): https://huggingface.co/pastashrimps/Hydra-1-Flash-oQ4e-mtp
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- Checkpoint FP8 fuente: https://huggingface.co/perplexity-ai/hydra-1-flash/tree/0932da0b01300e77c6e7fdbe536d16ab147b2a9f
- Documentacion de cuantizacion oQ: https://github.com/jundot/omlx/blob/v0.8.6rc1/docs/oQ_Quantization.md
- Harness de Hydra: https://github.com/perplexityai/hydra
