# pvelati/Swift-Qwen3.8-27B-Radiance-2.5.0

## Resumen

Swift-Qwen3.8-27B-Radiance-2.5.0 es un contenedor de inferencia en formato Radiance 2.5.0 para Swift 1.5 Qwen3.8-27B, una variante de razonamiento eficiente del modelo Qwen3.8-27B de Alibaba Cloud. Lo publica el usuario pvelati a partir del export W4A16 AutoRound de UkisAI, y su proposito es empaquetar los pesos cuantizados a 4 bits en un contenedor de aproximadamente 17,4 GiB que quepa en una unica tarjeta de 32 GB con `tp: 1`.

El modelo base es un transformer denso hibrido que combina capas gated-delta-net (atención lineal) con atención completa cada cuarta capa, 64 capas en total, hidden de 5120 y un vocabulario de 248.320 tokens. Incorpora ademas una torre de vision de 27 capas en bf16 y una cabeza MTP (multi-token prediction) embebida para decodificacion especulativa, lo que lo situa en la categoria image-text-to-text.

Su relevancia es practica: permite ejecutar un modelo de 27B con vision y contexto de hasta 262.144 tokens en una sola GPU de 32 GB sin re-cuantizar, ya que el conversor importa los codigos, puntos cero y escalas del release original. La licencia Swift Open v1.0 permite redistribucion no comercial de los pesos y obras derivadas, lo que limita su uso en produccion comercial sin revisar los terminos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido gated-delta-net + atencion completa cada 4 capas (arquitectura `qwen35`), 64 capas |
| Parametros totales | 27B (nominal, segun nombre del modelo; no se detalla el recuento exacto) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (`max-model-len` en la configuracion de serving) |
| Tipos de cuantizacion | W4A16 group-128 (u4 codigos, u4 puntos cero, f16 escalas) en capas lineales; cabeza en int8; proyecciones delta-net a/b, normas, embedding y torre de vision en bf16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Swift Open License v1.0 (otras); modelo base Qwen3.8-27B bajo Apache 2.0 |
| Formato de pesos | Contenedor Radiance (`.rad`, RAD2, little-endian); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El tronco de texto es Qwen3.8-27B, un modelo denso de 64 capas con hidden de 5120, `head_dim` de 256, 24 cabezas de consulta y 4 cabezas KV, atencion completa cada cuarta capa e intermedio de 17.408. La componente gated-delta-net aporta atencion lineal en las capas restantes, lo que reduce el coste de contexto largo. La torre de vision tiene 27 capas, hidden 1152, 16 cabezas y `head_dim` 72, y se mantiene en bf16. Se incluye una capa MTP embebida cuya cabeza draft se almacena a 2 bits y se re-puntua contra la cabeza int8.

El release original es un export W4A16 AutoRound con grupo 128, simetrico, sobre 400 capas lineales empaquetadas, calibrado con 256 muestras de `ultrachat_200k` a longitud 2048. El contenedor no re-cuantiza: importa 288 pesos desde los codigos empaquetados del release, mantiene 749 tal cual y cuantiza 2 con la receta, sobre un plan de 1039 pesos. Swift 1.5 se presenta como derivado de razonamiento eficiente de Qwen3.8-27B, con un 58,5% menos de tokens de pensamiento y una puntuacion 0,35% superior, lo que se traduce en una aceleracion de 1,95x en varias tareas. No se detallan en la informacion disponible el volumen de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento eficiente (etiquetas think), orientado a reducir tokens de razonamiento.
- Procesamiento image-text-to-text gracias a la torre de vision de 27 capas en bf16.
- Comprension de contexto largo, hasta 262.144 tokens configurados.
- Decodificacion especulativa mediante la cabeza MTP embebida.
- Capacidades multilingues limitadas al ingles segun la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Baja sobrerrespuesta (over-refusal) en contenido licito y benigno, segun el autor.

## Casos de uso

- Analisis de documentos extensos con imagenes: el contexto de 262.144 tokens permite procesar informes, contratos o expedientes completos junto con sus figuras en una sola pasada, sin trocear el contenido.
- Extraccion de datos de capturas y formularios: la torre de vision en bf16, sin cuantizar, conserva precision en la lectura de texto en imagen, adecuada para digitalizar documentos escaneados.
- Asistentes de razonamiento con coste controlado: el modo de pensamiento eficiente reduce un 58,5% los tokens de razonamiento, lo que abarata tareas de analisis y clasificacion en las que la latencia importa.
- Despliegue en una sola GPU de 32 GB: el contenedor de 17,4 GiB con `tp: 1` permite montar el servicio en una unica tarjeta, simplificando la infraestructura frente al build bf16 de 51 GiB que requiere dos.
- Investigacion sobre cuantizacion: sirve como referencia para estudiar el impacto de W4A16 AutoRound con grupo 128 en un modelo hibrido con atencion lineal y vision.
- Evaluacion de decodificacion especulativa: la cabeza MTP embebida permite medir el rendimiento de la generacion especulativa en un entorno controlado.
- Procesamiento por lotes de imagenes y texto: con `max-num-seqs: 4` y cache KV en int8, encaja en pipelines de moderacion o etiquetado de contenido visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta la comparacion relativa de Swift 1.5 frente a Qwen3.8-27B: 58,5% menos de tokens de pensamiento, 0,35% mas de puntuacion y 1,95x de aceleracion en varias tareas, sin detallar los conjuntos de evaluacion ni las cifras absolutas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 17,4 GiB para los pesos del contenedor; con cache KV en int8 y contexto largo hay que sumar la memoria de la cache.
- Tarjeta objetivo: una GPU de 32 GB con `tp: 1` (la model card menciona la R9700, aunque el serving no se ejecuto en ella en esta build).
- El build bf16 del mismo modelo ocupa unos 51 GiB y necesita dos tarjetas.
- Cabe en GPU de consumo de 32 GB o superior; no se indica compatibilidad con tarjetas de 24 GB.
- Opciones de despliegue: el runtime Radiance 2.5.0 (imagen `docker.io/stilldeadcode/radiance:2.5.0`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato `.rad` no es compatible con ellos.
- Latencia y throughput: no disponibles; la model card advierte que el serving no se midio en la R9700 y que la afirmacion de una sola tarjeta se basa en el tamano del contenedor, no en una ejecucion real de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Swift-Qwen3.8-27B-Radiance-2.5.0 | 27B | 262.144 | W4A16 + int8 + bf16 | Swift Open v1.0 (no comercial) | Contenedor Radiance, vision, MTP |
| Qwen3.8-27B (base) | 27B | no disponible | bf16 | Apache 2.0 | Modelo original de Alibaba Cloud |
| Swift-1.5-Qwen3.8-27b-W4A16-AutoRound | 27B | no disponible | W4A16 AutoRound | Swift Open v1.0 | Release de origen en formato Hugging Face |
| Build bf16 de Swift 1.5 Qwen3.8-27B | 27B | no disponible | bf16 | Swift Open v1.0 | Unos 51 GiB, requiere dos tarjetas |

## Limitaciones y advertencias

- Licencia Swift Open v1.0: permite redistribucion no comercial de los pesos y obras derivadas; el uso comercial requiere revisar los terminos y conservar `LICENSE-APACHE-2.0` por el modelo base.
- Solo soporta ingles segun la model card.
- El autor no etiqueta el modelo como sin censura; lo describe como eficiente en razonamiento y con baja sobrerrespuesta en contenido licito, lo que no garantiza ausencia de sesgos.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan evaluaciones de fidelidad.
- El serving no se valido en la R9700: la afirmacion de una sola tarjeta se basa en el tamano del contenedor (17,37 GiB) y no en una medicion de VRAM.
- El release FP8 Quark del mismo modelo no carga en Radiance 2.5.0 (error `quantisation 'quark' cannot be imported`).
- El formato `.rad` ata el despliegue al runtime Radiance; no hay soporte para ecosistemas estandar como GGUF o safetensors.
- Sin drafter fijado para este checkpoint, la decodificacion especulativa depende solo de la cabeza MTP embebida.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pvelati/Swift-Qwen3.8-27B-Radiance-2.5.0
- Release de origen: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b-W4A16-AutoRound
- Licencia Swift Open v1.0: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
