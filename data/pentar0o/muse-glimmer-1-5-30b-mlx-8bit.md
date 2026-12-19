# Pentar0o/Muse-Glimmer-1.5-30B-MLX-8bit

## Resumen

Muse Glimmer 1.5 30B es un modelo de lenguaje denso de 29,6 mil millones de parametros desarrollado por Meta Superintelligence Labs (diciembre de 2026). Esta ficha corresponde a la conversion a formato MLX en 8 bits realizada por el usuario Pentar0o, pensada para ejecucion en Apple Silicon mediante la libreria MLX y mlx-swift. El modelo original combina atencion local y global en proporcion 3:1 a lo largo de 52 capas, con una longitud de contexto anunciada de mas de un millon de tokens.

La relevancia de esta variante radica en que permite ejecutar un modelo de 30B en hardware Apple con cuantizacion afin de 8 bits (grupo de 64) sobre los pesos BF16 de referencia, reduciendo el peso del repositorio a 33,5 GB. La conversion mantiene el codificador de vision (ViT-G/14, adaptador y proyeccion) en BF16 sin cuantizar, y conserva el tokenizador, la plantilla de chat y los ficheros de configuracion del repositorio original.

El autor indica que la conversion ha sido validada unicamente para generacion de texto, razonamiento y llamada a herramientas en formato OpenAI sobre un Mac Studio M5 Ultra de 96 GB; la entrada de imagen y video no ha sido verificada con esta conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion local/global 3:1, 52 capas (segun model card) |
| Parametros totales | 29,6 mil millones (modelo base); recuento de parametros sin verificar en este repo |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Mas de 1 millon de tokens (anunciado por el modelo base) |
| Tipos de cuantizacion | 8 bits afin, grupo de 64 (MLX); el codificador de imagen permanece en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con USAGE_POLICY.md de Meta adjunta) |
| Formato de pesos | safetensors (formato MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 29,6 mil millones de parametros con 52 capas y un esquema de atencion hibrido local/global en proporcion 3:1, lo que permite combinar eficiencia computacional en ventanas locales con acceso global a contextos muy largos (mas de un millon de tokens anunciados). La version 1.5 anade al codificador de percepcion los parametros `use_ij_pos_encoding` y `video_compression_ratio`, orientados a entrada de imagen y video.

Esta variante concreta es una conversion a MLX 8 bits realizada a partir de los pesos BF16 de referencia mediante cuantizacion afin (grupos de 64). No se trata de la cuantizacion INT4 reentrenada por Meta (QAD). El codificador de imagenes (ViT-G/14, adaptador y proyeccion) se mantiene en BF16 sin cuantizar. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona un asistente de decodificacion especulativa denominado DFlash-2 de Meta, aunque el autor indica que su uso con esta conversion no ha sido verificado.

## Capacidades

- Generacion de texto en modo conversacional (pipeline text-generation).
- Razonamiento, segun las pruebas realizadas por el autor de la conversion.
- Llamada a herramientas (tool calling) en formato OpenAI, verificado en la conversion.
- Capacidades multimodales (imagen y video) presentes en el modelo base mediante el codificador ViT-G/14, pero no validadas en esta conversion MLX 8 bits.
- Contexto largo de mas de un millon de tokens (anunciado para el modelo base).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Decodificacion especulativa con el asistente DFlash-2 de Meta: mencionada, no verificada en esta conversion.

## Casos de uso

- Generacion de texto conversacional local en Mac: el modelo puede ejecutarse en Apple Silicon mediante MLX y mlx-swift, sirviendo como asistente de chat privado sin salida de datos a la nube, con los ajustes de muestreo recomendados (temperature 1.0, top_p 0.95, top_k 64).
- Llamada a herramientas en flujos de agentes: al soportar tool calling en formato OpenAI, puede integrarse en orquestadores de agentes que invocan funciones externas (APIs, busqueda, calculo) desde un entorno local en macOS.
- Procesamiento de documentos extensos: el contexto anunciado de mas de un millon de tokens permite analizar libros tecnicos, expedientes o repositorios completos en una sola pasada, siempre que el despliegue en MLX soporte esa longitud.
- Prototipado de asistentes de razonamiento en equipos Apple: el autor verifico generacion de texto y razonamiento en un Mac Studio M5 Ultra de 96 GB, lo que lo hace adecuado para pruebas de concepto de asistentes con razonamiento multi-paso en estaciones de trabajo Apple.
- Servidor local compatible con OpenAI y Anthropic: la conversion se realizo con Tohru AI Engine, un servidor local para Mac que expone APIs compatibles, lo que permite conectar clientes existentes sin modificar el codigo de integracion.
- Evaluacion comparativa de cuantizaciones: al existir variantes de 4, 6 y 8 bits del mismo modelo, puede emplearse para medir el impacto de la cuantizacion en calidad y latencia antes de fijar una configuracion de produccion.
- Investigacion sobre atencion hibrida local/global: la arquitectura 3:1 y el contexto de un millon de tokens lo convierten en un banco de pruebas para estudiar el comportamiento de modelos de contexto largo en tareas de recuperacion y resumen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 33,5 GB en disco (31 GB segun la model card), por lo que se requiere memoria unificada de al menos 40-48 GB para cargar los pesos con margen para el contexto y la cache KV.
- GPU recomendadas: Apple Silicon con memoria unificada amplia; el autor valido la carga en un Mac Studio M5 Ultra de 96 GB.
- Cabe en GPU consumer: si, en equipos Apple Silicon de gama alta con memoria unificada suficiente; no aplica a GPU NVIDIA porque el formato es MLX.
- Opciones de despliegue: mlx-swift-lm con el portaje Swift de la arquitectura `muse_glimmer`; Tohru AI Engine (servidor local compatible con OpenAI y Anthropic para Mac, con soporte de Muse Glimmer aun no publicado). El autor indica que no ha verificado la carga con mlx-lm ni con mlx-vlm en Python.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado en esta conversion |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B MLX 8 bits (esta ficha) | 29,6 mil millones (denso) | Mas de 1 millon de tokens | MLX safetensors 8 bits | Apache 2.0 | Texto y tool calling verificados; vision no verificada |
| Muse Glimmer 1.5 30B MLX 6 bits | 29,6 mil millones (denso) | Mas de 1 millon de tokens | MLX safetensors 6 bits | Apache 2.0 | Variante del mismo autor, no detallada |
| Muse Glimmer 1.5 30B MLX 4 bits | 29,6 mil millones (denso) | Mas de 1 millon de tokens | MLX safetensors 4 bits | Apache 2.0 | Variante del mismo autor, no detallada |
| Muse Glimmer 1.5 30B (modelo base) | 29,6 mil millones (denso) | Mas de 1 millon de tokens | BF16 | Apache 2.0 | Referencia de la conversion |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a modelos de otras familias.

## Limitaciones y advertencias

- La entrada de imagen y video no ha sido validada en esta conversion: el portaje Swift de `muse_glimmer` no lee todavia los parametros `use_ij_pos_encoding` y `video_compression_ratio` anadidos en la version 1.5.
- La carga mediante mlx-lm y mlx-vlm en Python no ha sido verificada.
- La decodificacion especulativa con el asistente DFlash-2 de Meta no ha sido verificada.
- El soporte de Muse Glimmer en Tohru AI Engine no esta disponible en ninguna version publicada.
- La cuantizacion es afin de 8 bits sobre pesos BF16, no la cuantizacion INT4 reentrenada por Meta (QAD); los resultados pueden diferir de las cifras oficiales del modelo base.
- El recuento de parametros del repositorio no esta verificado; el tamano de 29,6 mil millones proviene de la model card del modelo base.
- No hay informacion sobre sesgos, tasas de alucinacion ni idiomas soportados.
- La licencia Apache 2.0 permite uso comercial, pero se adjunta la politica de uso de Meta (`USAGE_POLICY.md`), que debe revisarse antes de desplegar en produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria de la conversion.
- El despliegue esta restringido al ecosistema MLX (Apple Silicon); no es directamente utilizable en GPU NVIDIA sin reconversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pentar0o/Muse-Glimmer-1.5-30B-MLX-8bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante 6 bits: https://huggingface.co/Pentar0o/Muse-Glimmer-1.5-30B-MLX-6bit
- Variante 4 bits: https://huggingface.co/Pentar0o/Muse-Glimmer-1.5-30B-MLX-4bit
