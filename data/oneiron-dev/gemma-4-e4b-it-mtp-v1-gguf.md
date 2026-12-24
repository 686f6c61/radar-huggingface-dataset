# oneiron-dev/gemma-4-E4B-it-MTP-v1-GGUF

## Resumen

Gemma 4 E4B MTP v1 es un modelo "drafter" (borrador) en formato GGUF creado por oneiron-dev para acelerar la inferencia de `google/gemma-4-E4B-it` mediante decodificacion especulativa con Multi-Token Prediction (MTP) en llama.cpp. El modelo base es Gemma 4 E4B instruction-tuned de Google, y este drafter se situa como modelo auxiliar que predice hasta 5 tokens por delante para que el modelo principal los verifique en un unico paso.

El drafter anade solo 96 MiB de memoria GPU y, segun las mediciones del autor en una RTX 4090 con un unico usuario y 80 prompts de IFEval en decodificacion greedy, eleva el throughput de 177,93 tokens/s a 315,83 tokens/s, lo que supone un factor de 1,78x. El repositorio ocupa unicamente 0,1 GB.

Es relevante porque permite acelerar la inferencia local de un modelo de tamano E4B en GPUs de consumo con un coste de memoria minimo, sin necesidad de cambiar el modelo principal. No obstante, la verificacion conjunta de varios tokens puede alterar empates cercanos: en las pruebas del autor, el texto de Gemma cambio en 66 de los 80 prompts, aunque sin medir si la calidad mejoro o empeoro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capa de prediccion multi-token (MTP) como drafter para decodificacion especulativa |
| Parametros totales | No disponible (el recuento de parametros del repositorio figura sin verificar) |
| Parametros activos | No aplica (no es MoE; es un drafter auxiliar del modelo principal Gemma 4 E4B) |
| Longitud de contexto | No disponible (en la configuracion de prueba de llama-server se uso `-c 4096`) |
| Tipos de cuantizacion | Formato GGUF cuantizado (archivo `gemma-4-E4B-it-MTP-Neon-R7Mel-fresh_cov.gguf`; nivel de cuantizacion no indicado) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Modelo base | google/gemma-4-E4B-it (relacion: drafter) |
| Libreria | gguf / llama.cpp |
| Tamano del repositorio | 0,1 GB |
| Descargas / likes | 1512 descargas / 0 likes |
| Publicacion / actualizacion | 17 y 21 de diciembre de 2026 |

## Arquitectura y entrenamiento

Se trata de un modelo borrador (drafter) disenado especificamente para el modelo `google/gemma-4-E4B-it`, con una cabeza de MTP (Multi-Token Prediction) que predice hasta 5 tokens por delante del token actual. En decodificacion especulativa, el drafter genera una secuencia candidata y el modelo principal verifica todos los tokens en un unico paso, conservando el prefijo que coincide antes del primer desajuste. Funciona integrado en llama.cpp mediante el tipo de especulacion `draft-mtp`.

No se dispone de informacion detallada sobre el proceso de entrenamiento del drafter: numero de tokens, composicion del dataset ni tecnicas de ajuste (RLHF/DPO). El nombre del archivo (`fresh_cov.gguf`) sugiere un entrenamiento orientado a cobertura, pero no se explicita en la model card. El autor indica que los 80 prompts de evaluacion, procedentes de `google/IFEval`, fueron excluidos de los datos de entrenamiento y que el drafter no funciona con ningun otro modelo distinto de Gemma 4 E4B.

## Capacidades

- Prediccion de hasta 5 tokens futuros (guess ahead) para alimentar la decodificacion especulativa de Gemma 4 E4B en llama.cpp.
- Aceleracion de la generacion de texto del modelo principal: se midio un incremento de 177,93 a 315,83 tokens/s (1,7751x) con un usuario, greedy y 80 prompts de IFEval.
- Compatible con endpoints y con la infraestructura de llama.cpp (`--spec-type draft-mtp`, `--spec-draft-n-max`, `--spec-draft-p-min`).
- Uso previsto en ingles (`language: en`).
- No es un modelo autonomo de conversacion: no genera respuestas propias de calidad garantizada, sino candidatos que Gemma verifica.
- No se mencionan capacidades de tool calling, agentes, vision ni otros modos; la configuracion de ejemplo desactiva el proyector multimodal con `--no-mmproj`.

## Casos de uso

- Inferencia local acelerada en una sola GPU de consumo: un desarrollador con una RTX 4090 carga Gemma 4 E4B (por ejemplo, `Q4_K_M`) junto con este drafter para pasar de 177,93 a 315,83 tokens/s en generacion greedy, con solo 96 MiB adicionales de VRAM.
- Servidores de desarrollo en llama.cpp: mediante `llama-server -hf ... -hfd ... -md ... --spec-type draft-mtp --spec-draft-n-max 5 --spec-draft-p-min 0 --no-mmproj`, el drafter se integra sin reescribir la pila de inferencia y con picos de memoria GPU medidos de 3654 MiB.
- Prototipado de asistentes o chat de un solo usuario: en escenarios donde hay un cliente unico y baja concurrencia, la decodificacion especulativa aporta mejoras de latencia; ha de evitarse cuando el cuello de botella es el batch decoding para multiples usuarios.
- Evaluacion de pipelines de generacion determinista: util para quien quiera medir throughput reproducible con 80 prompts de IFEval y decodificacion greedy, con la advertencia de que el texto puede diferir en empates cercanos.
- Optimizacion de costes en entornos de investigacion con presupuesto de GPU limitado: permite obtener un rendimiento equivalente al de un modelo mas rapido sin cambiar de modelo base ni de cuantizacion.
- Integracion en aplicaciones de generacion de texto en ingles con requisitos de velocidad en tiempo real, como completado de codigo o borradores de texto, siempre que se tolere alguna variacion lexical respecto a la salida sin drafter.

## Benchmarks y rendimiento

Mediciones del autor en una RTX 4090, un usuario, 80 prompts deterministas de `google/IFEval` (excluidos del entrenamiento), decodificacion greedy, KV cache `q8_0`, con los flags de `llama-server` indicados en la model card.

| Metrica | Gemma 4 E4B solo | Con MTP drafter | Mejora |
|---|---|---|---|
| Throughput (tokens/s) | 177,93 | 315,83 | 1,78x (1,7751x) |
| Memoria GPU adicional | — | 96 MiB | — |
| Pico de memoria GPU | 3654 MiB | no disponible | — |

El autor reporta tambien una comparativa con el competidor publico mas rapido: el drafter alcanza 1,1062x [1,0921, 1,1204] sobre el. No se detallan en la informacion disponible resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) para el drafter. El autor reconoce que no midio si las respuestas mejoraban o empeoraban con la decodificacion especulativa.

## Requisitos de hardware

- VRAM adicional estimada: 96 MiB para el drafter, segun medicion del autor; el modelo base Gemma 4 E4B en Q4_K_M con KV cache `q8_0` alcanzo un pico de 3654 MiB en la prueba de referencia.
- GPU de prueba recomendada: RTX 4090 (medida de los resultados publicados); la model card indica que el drafter cabe en casi cualquier tarjeta.
- GPU de consumo: si, cabe en GPUs de consumo; la unica referencia directa es la RTX 4090.
- Opciones de despliegue: llama.cpp / llama-server (compatibilidad indicada con `--spec-type draft-mtp`), con GGUF; el resto de backends no se mencionan en la informacion proporcionada.
- Configuracion de inferencia de ejemplo: `-ngl 99 -ngld 99 -c 4096 -np 1 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --jinja --spec-type draft-mtp --spec-draft-n-max 5 --spec-draft-p-min 0`.
- Latencia y throughput estimados: 315,83 tokens/s con un usuario en RTX 4090, greedy.

## Comparativa con modelos similares

| Modelo | Tipo | Uso con Gemma 4 E4B | Memoria adicional | Licencia | Rendimiento reportado |
|---|---|---|---|---|---|
| Gemma 4 E4B MTP v1 (este) | Drafter MTP GGUF | Especifico para Gemma 4 E4B | 96 MiB | Apache 2.0 | 315,83 tok/s (1,78x sobre 177,93 tok/s) |
| Otros drafters probados por el autor | Drafter GGUF | Distintos drafters para el mismo modelo | No disponible | No disponible | Inferior al drafter de este repositorio (1,1062x por debajo segun el autor) |
| Gemma 4 E4B alone | Modelo principal | — | 0 | Segun modelo base (no detallada) | 177,93 tok/s |

No se dispone de comparativa detallada con alternativas equivalentes de otros autores mas alla de la mencion generica del autor sobre "competidores publicos".

## Limitaciones y advertencias

- Modelo especifico: solo funciona con `google/gemma-4-E4B-it`; no sirve para otros modelos.
- Cambios en la salida: con decodificacion especulativa se verifican varios tokens a la vez, lo que puede cambiar empates cercanos; en las pruebas del autor el texto de Gemma cambio en 66 de 80 prompts incluso con greedy. No se midio si la calidad mejora o empeora.
- Uso en produccion multi-usuario: el drafter aporta velocidad tipicamente con un unico usuario; con multiples usuarios puede ser mas rapido usar batch decoding.
- Idioma: la tarjeta declara unicamente ingles; el comportamiento en castellano u otros idiomas no esta documentado.
- Datos de entrenamiento y cuantizacion: no se detalla el proceso de entrenamiento ni el nivel exacto de cuantizacion del archivo GGUF.
- Contexto: no se especifica la longitud de contexto del drafter; en la configuracion de ejemplo se uso `-c 4096`.
- Licencia: el repositorio declara Apache 2.0 para el drafter, pero las condiciones de uso del modelo base Gemma 4 E4B no se detallan en la informacion proporcionada.
- No es un modelo de chat autonomo: su funcion es acelerar la generacion, no producir respuestas de calidad por si mismo.
- Referencia a un archivo JSON con datos de publicacion en el repositorio: su contenido no se ha verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/gemma-4-E4B-it-MTP-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- GGUF del modelo base usado en los ejemplos: https://huggingface.co/unsloth/gemma-4-E4B-it-GGUF
- Datos de publicacion en JSON: https://huggingface.co/oneiron-dev/gemma-4-E4B-it-MTP-GGUF/resolve/main/oneiron-release.json
- Dataset de evaluacion: https://huggingface.co/datasets/google/IFEval
