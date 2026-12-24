# oneiron-dev/gemma-4-26B-A4B-it-MTP-v1-GGUF

## Resumen

Gemma 4 26B A4B MTP-v1 es un modelo borrador (*drafter*) en formato GGUF publicado por oneiron-dev, disenado especificamente para acelerar la inferencia de `google/gemma-4-26B-A4B-it` mediante decodificacion especulativa de tipo MTP (multi-token prediction) en llama.cpp. No es un modelo autonomo: es un componente auxiliar de 0,2 GB que se ejecuta junto al modelo objetivo, propone hasta 4 tokens siguientes y deja que Gemma los verifique en un solo paso.

El modelo resuelve el cuello de botella de latencia en la generacion autoregresiva de un modelo de 26B de parametros totales con 4B activos (arquitectura MoE segun la nomenclatura A4B del modelo base). Segun las mediciones del autor en una RTX 4090 con un solo usuario y 80 prompts de IFEval, consigue pasar de 163,94 tokens/s a 281,49 tokens/s, un factor de 1,72x, anadiendo tan solo 268 MiB de memoria de GPU. Los pesos se publican bajo licencia Apache 2.0 y se integran directamente en el flujo de llama-server.

Su relevancia actual radica en que la decodificacion especulativa con borradores especificos para un modelo concreto ofrece mejoras de velocidad notables en despliegues locales de un solo usuario sin necesidad de hardware adicional, algo especialmente util para modelos MoE grandes que se sirven en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (borrador MTP para decodificacion especulativa; etiquetas: speculative-decoding, mtp) |
| Parametros totales | No disponible (el repo pesa 0,2 GB; el recuento de parametros no se ha verificado) |
| Parametros activos | No disponible (no aplica como modelo autonomo; no consta como MoE propio) |
| Longitud de contexto | No disponible (depende del modelo objetivo; el ejemplo de lanzamiento usa `-c 4096`) |
| Tipos de cuantizacion | No disponible (GGUF; archivo `gemma-4-26B-A4B-it-mtp-fresh-astra.gguf`, cuantizacion del borrador no especificada) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`gemma-4-26B-A4B-it-mtp-fresh-astra.gguf`) |

## Arquitectura y entrenamiento

El modelo es un borrador de prediccion multi-token (MTP) para decodificacion especulativa. El mecanismo consiste en que el borrador prediction los proximos tokens del modelo objetivo; Gemma comprueba varias propuestas a la vez en un unico paso y conserva aquellas con las que coincide, reduciendo el numero de pasos de decodificacion necesarios. El autor indica que la arquitectura interna es un "small model" que se ejecuta al lado de Gemma, aunque no publica detalles sobre numero de capas, dimension de representacion ni arquitectura exacta.

El entrenamiento se realizo especificamente contra `google/gemma-4-26B-A4B-it`, con la intencion de que el borrador se ajuste a la distribucion de tokens de ese modelo concreto. Segun la model card, el borrador no funciona con otros modelos. El autor menciona ademas un borrador equivalente para MLX destinado a sistemas macOS. No se han publicado datos sobre numero de tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion.

## Capacidades

- Decodificacion especulativa MTP: predice hasta 4 tokens siguientes (`--spec-draft-n-max 4`) que el modelo objetivo verifica en un solo paso.
- Aceleracion de inferencia en llama.cpp: segun el autor, factor de 1,72x en rendimiento de tokens/s en una RTX 4090 para un solo usuario.
- Compatibilidad con los endpoints de llama-server: el despliegue recomendado se realiza via `llama-server`.
- Bajo impacto en memoria: 268 MiB adicionales de VRAM.
- Ambito lingüistico limitado al ingles (`en`).
- No dispone de capacidades generativas propias como razonamiento, codigo, matematicas, tool calling, vision o agentes; esas capacidades residen en el modelo objetivo.
- Requiere el flag `--no-mmproj` en el lanzamiento de ejemplo, lo que sugiere que el borrador no participa en el procesamiento multimodal del modelo base.

## Casos de uso

- Inferencia local de Gemma 4 26B A4B en una sola GPU de consumo: usar el borrador junto al modelo cuantizado en Q4_K_M permite alcanzar 281,49 tokens/s en una RTX 4090, adecuado para uso individual interactivo con respuestas largas.
- Asistentes de escritorio y CLI con baja latencia perceptible: al reducir el tiempo por token en un 42% aproximadamente (de 6,1 ms a 3,55 ms por token en las mediciones del autor), mejora la sensacion de fluidez en aplicaciones de un unico usuario.
- Prototipado y desarrollo de aplicaciones sobre Gemma 4: permite iterar sobre prompts y evaluar integraciones con llama-server sin esperar minutos por generacion en documentos extensos.
- Generacion de codigo interactiva en entornos de desarrollo: el autor reporta 365,81 tokens/s con MTP en 20 prompts de codigo en RTX 4090, aunque advierte que su ventaja sobre otros borradores en esa tarea no es concluyente.
- Despliegues en estacion de trabajo o portatil con GPU de gama media: los 268 MiB extra caben en casi cualquier tarjeta (afirmacion del autor), permitiendo sumar velocidad sin cambiar hardware.
- Evaluacion comparativa de estrategias de decodificacion especulativa: sirve como referencia en benchmarks de llama.cpp frente a otros drafters y frente a decodificacion normal.

## Benchmarks y rendimiento

| Metrica | Gemma 4 26B A4B solo | Con MTP-v1 | Mejora |
|---|---|---|---|
| Tokens/s en 80 prompts de IFEval (RTX 4090, 1 usuario, greedy, q8_0 KV cache) | 163,94 | 281,49 | 1,72x |
| Tokens/s en 20 prompts de codigo (RTX 4090, 1 usuario, greedy) | No disponible | 365,81 | No disponible |

Segun la model card, los competidores y candidatos se evaluaron en el mismo benchmark simetrico emparejado de dos bloques sobre 80 prompts deterministas de `google/IFEval` (excluidos de los datos de entrenamiento), un solo usuario, decodificacion greedy, cache KV `q8_0` y dos lineas base sin borrador con dispersión A/A del 0,09%. No hay datos de MMLU, HumanEval, GSM8K ni otros benchmarks de calidad; las cifras se refieren a velocidad, no a calidad de respuesta.

## Requisitos de hardware

- VRAM del borrador: 268 MiB adicionales segun el autor; se ejecuta junto a los pesos del modelo objetivo.
- GPU de referencia del benchmark: NVIDIA RTX 4090 con el modelo objetivo en cuantizacion UD-Q4_K_M.
- Compatibilidad con GPU de consumo: el autor indica que necesita tan poca memoria que cabe en "casi cualquier tarjeta" GPU.
- Despliegue: llama-server (llama.cpp) con los flags `--spec-type draft-mtp --spec-draft-n-max 4 --spec-draft-p-min 0 --no-mmproj`; el ejemplo de benchmark usa `-ngl 99 -ngld 99 -c 4096 -np 1 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --jinja`.
- Alternativa para Apple Silicon: el autor remite a un borrador MLX independiente (`oneiron-dev/gemma-4-26B-A4B-it-MTP-MLX`).
- Aviso de rendimiento: el autor senala que el drafting suele acerelar para un solo usuario; con varios usuarios en paralelo puede ser mas rapido el batch decoding normal. No se ofrecen cifras de latencia fuera del benchmark de un usuario.

## Comparativa con modelos similares

| Modelo | Rol | Parametros / memoria | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| oneiron-dev/gemma-4-26B-A4B-it-MTP-v1-GGUF | Borrador MTP para Gemma 4 26B A4B | 0,2 GB de repo; 268 MiB de VRAM | Depende del modelo base | 281,49 tokens/s en IFEval (1,72x sobre 163,94) | Apache 2.0 | Hugging Face GGUF, llama.cpp |
| oneiron-dev/gemma-4-26B-A4B-it-MTP-MLX | Borrador MTP para Gemma 4 26B A4B en MLX | No disponible | No disponible | No disponible | No disponible | Hugging Face MLX |
| Otros drafters probados por el autor | Borradores alternativos en llama.cpp | No disponible | No disponible | "El mas rapido" segun el autor; en codigo la diferencia no es concluyente | No disponible | llama.cpp |

El autor indica que comparo varios drafters en llama.cpp y este fue el mas rapido, pero no publica la tabla completa de resultados en la informacion disponible.

## Limitaciones y advertencias

- Exclusividad: el borrador es valido solo para `google/gemma-4-26B-A4B-it`; con otros modelos no funciona.
- No apto como servidor paralelo: con varios usuarios concurrentes, el batch decoding puede superar al drafting.
- Cambio de redaccion: verificar varios tokens a la vez puede deshacer empates entre tokens, por lo que el texto de Gemma puede diferir del obtenido sin borrador incluso con decodificacion greedy. El autor no midio si la calidad mejora o empeora; si se necesita el texto exacto de Gemma sin asistencia, conviene prescindir del borrador.
- Diferencia no concluyente en codigo: en prompts de programacion, su ventaja sobre el mejor drafter alternativo fue demasiado pequena para confirmarla.
- Idiomas: solo ingles (`en`).
- Rendimiento medido en condiciones muy concretas: RTX 4090, un usuario, greedy, KV cache q8_0; otros hardware o configuraciones pueden dar ratios distintos.
- El recuento de parametros no esta verificado y no debe inferirse del tamano del repo.
- No se han documentado sesgos, riesgos de alucinacion propios ni restricciones de uso comercial; la licencia es Apache 2.0 y el modelo base impone sus propias condiciones.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/gemma-4-26B-A4B-it-MTP-v1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Borrador MLX: https://huggingface.co/oneiron-dev/gemma-4-26B-A4B-it-MTP-MLX
- Datos de la release en JSON: https://huggingface.co/oneiron-dev/gemma-4-26B-A4B-it-MTP-v1-GGUF/resolve/main/oneiron-release.json
- Repositorio GGUF citado del objetivo: https://huggingface.co/unsloth/gemma-4-26B-A4B-it-GGUF
- Directorio de drafters previo citado en la model card: https://huggingface.co/oneiron-dev/gemma-4-26B-A4B-it-MTP-GGUF
