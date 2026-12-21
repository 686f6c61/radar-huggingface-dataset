# oxalis-ink/gemma-4-26b-a4b-qat-mlx

## Resumen

`oxalis-ink/gemma-4-26b-a4b-qat-mlx` es una exportacion comunitaria a formato MLX del modelo `google/gemma-4-26B-A4B-it-qat-q4_0-unquantized`, un modelo multimodal de Google de tipo image-text-to-text con arquitectura MoE (segun la nomenclatura A4B del identificador, con 26B parametros totales y aproximadamente 4B activos por token, aunque el recuento no esta verificado). El autor, `oxalis-ink`, ha reempaquetado los pesos para ejecucion en Apple Silicon mediante MLX, aplicando cuantizacion afina de 4 bits con `group_size=64`.

El objetivo de esta ficha es ofrecer una version lista para usar en entornos Apple con memoria unificada, manteniendo el backbone de texto en 4 bits, el router MoE en 8 bits y las capas de vision y normalizacion en `bfloat16`. Se eliminan los pesos de audio (`audio_tower`/`embed_audio`) y se anade un drafter MTP pre-cuantizado para decodificacion especulativa. Es relevante porque permite ejecutar localmente un modelo de 26B parametros con capacidades multimodales en hardware de consumo de Apple, algo inviable con los pesos originales sin cuantizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), segun nomenclatura A4B del identificador; detalles internos no disponibles |
| Parametros totales | 26B (segun identificador; recuento sin verificar) |
| Parametros activos | ~4B (segun identificador A4B; sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX affine (`group_size=64`) para backbone de texto; 8-bit para router MoE; `bfloat16` para normas, escalares y capas de vision |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), repo de 15.6 GB |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-4-26B-A4B-it-qat-q4_0-unquantized`, una variante de Gemma 4 con arquitectura MoE y capacidades multimodales de imagen y texto. La nomenclatura "A4B" indica aproximadamente 4B parametros activos sobre 26B totales, lo que reduce el coste computacional por token frente a un modelo denso equivalente. El sufijo `qat-q4_0` indica que el modelo original fue entrenado con cuantizacion consciente (QAT) para 4 bits, lo que permite exportar a 4 bits con menor degradacion que una cuantizacion post-entrenamiento.

Esta exportacion de `oxalis-ink` no reentrena el modelo: aplica cuantizacion MLX affine de 4 bits (`group_size=64`) a los pesos del backbone de texto, mantiene el router MoE en 8 bits para preservar la precision del enrutamiento, y conserva en `bfloat16` las normas, escalares y capas de vision. Se eliminan los pesos de audio (`audio_tower`/`embed_audio`) y se fija `audio_config` a `null`, por lo que la modalidad de audio no esta disponible. Se incluye ademas un drafter MTP (multi-token prediction) pre-cuantizado de 23 capas bajo `mtp/assistant-mlx-4bit/`, procedente de `google/gemma-4-26B-A4B-it-qat-q4_0-unquantized-assistant`, para decodificacion especulativa mediante `MTPDrafterModelFactory`. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional (pipeline `image-text-to-text`).
- Comprension de imagenes y texto combinados (entrada multimodal imagen-texto).
- Razonamiento y generacion de codigo: capacidades esperables en la familia Gemma 4, aunque no se detallan en la model card.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: no documentadas en la informacion disponible.
- Decodificacion especulativa mediante drafter MTP incluido.
- Modalidad de audio: eliminada en esta exportacion (`audio_config` a `null`).

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar dialogos multi-turno con entrada de imagen y texto directamente en Apple Silicon mediante MLX, sin depender de la nube.
- Analisis de documentos con imagenes: extraccion de informacion de capturas, diagramas o documentos escaneados combinados con preguntas en texto, aprovechando la modalidad image-text-to-text.
- Prototipado de agentes multimodales en local: el drafter MTP incluido permite acelerar la generacion en escenarios de razonamiento iterativo donde la latencia importa.
- Generacion de codigo asistida con contexto visual: el modelo puede recibir capturas de interfaces o errores y generar codigo correctivo, util en entornos de desarrollo sin conexion.
- Evaluacion de modelos MoE en hardware de consumo: util para investigadores que quieren medir el rendimiento de un MoE de 26B con 4B activos en memoria unificada de Apple.
- Despliegue en pipelines de vision-lenguaje para clasificacion o descripcion de imagenes en lotes, aprovechando el formato MLX y la cuantizacion 4-bit para reducir huella de memoria.
- Base para fine-tuning o experimentacion con QAT en MLX: al estar los pesos en 4-bit MLX affine, sirve como punto de partida para estudios de cuantizacion en Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repo ocupa 15.6 GB, lo que da una cota inferior aproximada de memoria para cargar los pesos en formato MLX 4-bit; el pico real de inferencia depende de la longitud de contexto y del drafter MTP.
- Hardware objetivo: Apple Silicon con memoria unificada (serie M). No esta pensado para GPU NVIDIA, ya que el formato es MLX.
- Cabe en equipos Apple con 32 GB o mas de memoria unificada de forma holgada; con 16 GB puede ser ajustado segun contexto y overhead del runtime MLX.
- Opciones de despliegue: runtime MLX (`mlx-lm` / `mlx-vlm`), con soporte de `MTPDrafterModelFactory` para el drafter incluido. No es compatible con vLLM, TGI, llama.cpp ni Ollama sin conversion previa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `oxalis-ink/gemma-4-26b-a4b-qat-mlx` (este) | 26B totales / ~4B activos | no disponible | Apache 2.0 | MLX safetensors 4-bit | Exportacion comunitaria para Apple Silicon, sin audio |
| `google/gemma-4-26B-A4B-it-qat-q4_0-unquantized` | 26B totales / ~4B activos | no disponible | Apache 2.0 | safetensors (original) | Modelo base oficial de Google, incluye audio |
| `google/gemma-4-26B-A4B-it-qat-q4_0-unquantized-assistant` | no disponible | no disponible | Apache 2.0 | safetensors | Drafter MTP oficial usado en esta exportacion |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La modalidad de audio ha sido eliminada en esta exportacion; no puede procesar audio.
- El recuento de parametros (26B totales, ~4B activos) procede del identificador y no esta verificado por el autor; no debe usarse para inferir tamano de pesos ni VRAM.
- La cuantizacion 4-bit MLX affine introduce degradacion respecto al modelo original en `bfloat16`; aunque el modelo base fue entrenado con QAT, esta exportacion no ha sido validada con benchmarks publicos.
- El router MoE se mantiene en 8 bits para mitigar perdida de precision en el enrutamiento, pero no hay evaluacion publicada del impacto.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto; deben asumirse las limitaciones tipicas de modelos de su clase.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion comunitaria.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia de Gemma 4 enlazada por el autor.
- Depende del ecosistema MLX; no es portable a otros runtimes sin conversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oxalis-ink/gemma-4-26b-a4b-qat-mlx
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized
- Drafter MTP: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized-assistant
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
