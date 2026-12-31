# oneiron-dev/MiniCPM-o-5_5-DSpark-GGUF

## Resumen

MiniCPM-o-5_5-DSpark-GGUF es un modelo borrador (drafter) en formato GGUF para decodificacion especulativa sobre MiniCPM-o 5.5, publicado por oneiron-dev y derivado del modelo base openbmb/MiniCPM-o-5_5. Su funcion no es generar texto de forma autonoma, sino proponer hasta tres tokens futuros que el modelo objetivo verifica en una sola pasada, manteniendo el prefijo coincidente. Con 389.235.457 parametros de pesos completos segun los metadatos del Hub y un repositorio de 2,7 GB, el borrador anade 1424 MiB de VRAM sobre el modelo objetivo.

La relevancia practica es medible: en una RTX 4090 con decodificacion greedy sobre 80 prompts reservados de IFEval, el par objetivo mas borrador alcanza 301,54 tokens por segundo frente a 218,48 tokens por segundo del MiniCPM-o 5.5 sin borrador, lo que supone una aceleracion de 1,38x. Frente al mecanismo de ngram guessing integrado en llama.cpp la mejora es de 1,42x (301,54 frente a 212,78 tok/s).

El ambito esta deliberadamente acotado: la variante es "VL-only" y solo se ha probado la decodificacion de texto, sin reclamar paridad en audio ni en vision. Requiere una build de llama.cpp b13171 (commit 88405c1afe4557e6e90e078650d94d61a3a568aa) con soporte para `--spec-type draft-dspark` y esta pensado para generacion de un unico usuario, no para servir varios usuarios en paralelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa (DSpark) sobre el modelo objetivo MiniCPM-o 5.5; arquitectura interna del borrador no disponible |
| Parametros totales | 389.235.457 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (archivo MiniCPM-o-5_5-VocaTrim_65536-Q4_0.gguf); otras variantes no detalladas en la informacion disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria gguf, para llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa basado en DSpark, disenado para operar junto a MiniCPM-o 5.5 en llama.cpp. En cada paso, el borrador propone hasta tres tokens (`--spec-draft-n-max 3`) y el modelo objetivo valida las propuestas en una unica pasada, conservando el prefijo que coincide. El archivo incluye una variante de vocabulario recortado, VocaTrim 65536, que reduce el espacio de salida del borrador y se emplea en la configuracion recomendada por el autor.

No se proporcionan datos de entrenamiento en la informacion disponible: no se detallan el numero de tokens, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO. El autor si documenta una verificacion de fidelidad: en repeticion greedy sobre 80 prompts, 0 de 80 divergencias atribuibles especificamente al borrador frente a un DSpark F16 sin perdida con el mismo `n_max` (3). Ademas, 69 de 80 prompts difirieron frente a decodificacion simple con M=1 (4 con mas de 0,5 nat). El autor atribuye esas diferencias al enrutado MoE `qwen35moe`, donde la verificacion en lote con M>1 puede cambiar la seleccion top-k de expertos respecto a decodificar token a token.

## Capacidades

- Decodificacion especulativa de texto: propone hasta 3 tokens por paso y el modelo objetivo los verifica en una sola pasada.
- Aceleracion de la generacion en llama.cpp para un unico usuario, con un incremento medido de 1,38x sobre MiniCPM-o 5.5 sin borrador.
- Variante de vocabulario recortado (VocaTrim 65536) orientada a reducir el coste de las propuestas del borrador.
- Compatibilidad con el modo servidor de llama.cpp mediante `llama-server` y la bandera `--spec-type draft-dspark`.
- Conserva el tokenizador completo en el archivo, aunque esta variante esta declarada como VL-only.
- No se declara soporte de tool calling, function calling, agentes, vision ni audio en esta informacion.
- Idiomas: unicamente ingles (`en`).

## Casos de uso

- Inferencia interactiva de un solo usuario con MiniCPM-o 5.5 en llama.cpp: usar el borrador para elevar el throughput de 218,48 a 301,54 tok/s en una RTX 4090 y reducir la latencia percibida en generacion de texto.
- Generacion de codigo en local con llama-server: servir un endpoint de texto compatible con la API de llama.cpp mientras el borrador acelera cada paso de decodificacion en una GPU de 24 GB.
- Evaluacion comparativa de tecnicas de aceleracion: ejecutar paneles propios de prompts (por ejemplo, IFEval) con y sin borrador para medir la ganancia real en el hardware disponible antes de adoptarlo en produccion.
- Aplicaciones de escritorio o de linea de comandos de un solo hilo: integrar llama.cpp con `--no-mmproj` en herramientas donde la latencia por token es el cuello de botella.
- Prototipado de asistentes conversacionales en ingles con MiniCPM-o 5.5: emplear el par borrador mas objetivo para iterar mas rapido en calidad de respuesta, asumiendo que la secuencia greedy puede diferir de la decodificacion simple.
- Benchmarks de decodificacion especulativa en llama.cpp: comparar el borrador DSpark con el ngram guessing nativo (1,42x medido) y con decodificacion simple en condiciones controladas.
- Validacion de fidelidad en entornos de desarrollo: reproducir la comprobacion de divergencias greedy (0/80 frente a DSpark F16) sobre el propio conjunto de prompts.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (`verified: false` en el model-index). Tarea: decodificacion greedy en una RTX 4090. Dataset: 80 prompts reservados de IFEval. Generacion de hasta 256 tokens.

| Metrica | Valor |
|---|---|
| Tasa de decodificacion ponderada con VocaTrim 65536 | 301,54 tok/s |
| Aceleracion de VocaTrim 65536 frente a MiniCPM-o 5.5 sin borrador | 1,3802x |
| Aceleracion de VocaTrim 65536 frente al ngram guessing integrado | 1,4172x |
| Referencia: MiniCPM-o 5.5 sin borrador | 218,48 tok/s |
| Referencia: ngram guessing integrado en llama.cpp | 212,78 tok/s |
| Memoria GPU maxima | 16630 MiB (1424 MiB sobre MiniCPM-o 5.5, que usa 15206 MiB) |
| Divergencias greedy especificas del borrador frente a DSpark F16 (n_max=3) | 0/80 |
| Prompts que difieren frente a decodificacion simple M=1 | 69/80 (4 con mas de 0,5 nat) |
| Verificacion con muestreo (16 prompts) | 1,31x, sin declaracion de paridad |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, entre otros) en la informacion disponible.

## Requisitos de hardware

- Memoria GPU: 16630 MiB de pico medidos en una RTX 4090 de 24 GB con el archivo objetivo `MiniCPM-o-5_5-mix_q3gud_im.gguf` y el borrador `MiniCPM-o-5_5-VL-only-DSpark-VocaTrim_65536-Q4_0.gguf`.
- Sobrecoste del borrador: 1424 MiB sobre los 15206 MiB del MiniCPM-o 5.5 sin borrador, mas el espacio necesario para el KV cache.
- GPU recomendadas: RTX 4090 (unica tarjeta con mediciones publicadas); no hay datos para A100, H100 ni otras GPU.
- Encaje en GPU de consumo: si, cabe en una RTX 4090 de 24 GB con la configuracion medida.
- Despliegue: llama.cpp b13171 (commit 88405c1afe4557e6e90e078650d94d61a3a568aa) con soporte `--spec-type draft-dspark`; el autor proporciona un comando con `llama-server`, `-hf`, `-hfd`, `--spec-draft-n-max 3`, `--spec-draft-p-min 0` y `--no-mmproj`.
- Latencia y throughput: 301,54 tok/s ponderados en el benchmark del autor; no hay cifras de latencia por token ni de first-token latency.
- Descarga conjunta: el comando de Hub descarga objetivo y borrador; el autor advierte de que la medicion de 1,38x se hizo con archivos locales y sus flags de benchmark, no con el atajo del Hub.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MiniCPM-o-5_5-DSpark-GGUF (VocaTrim 65536) | Drafter GGUF Q4_0 | 389.235.457 | no disponible | 301,54 tok/s; 1,38x frente a MiniCPM-o 5.5 | apache-2.0 | Hugging Face (oneiron-dev), 0 descargas |
| Ngram guessing integrado en llama.cpp | Drafting heuristico nativo | no aplica | Depende del objetivo | 212,78 tok/s (1,42x por debajo) | Integrado en llama.cpp | Disponible en llama.cpp |
| MiniCPM-o 5.5 sin borrador | Modelo objetivo | no disponible en esta informacion | no disponible | 218,48 tok/s; 15206 MiB | no disponible en esta informacion | Hugging Face (openbmb) |
| DSpark F16 de referencia | Drafter sin perdida | no disponible | no disponible | Usado como referencia de paridad (0/80 divergencias) | no disponible en esta informacion | No referenciada como publicacion propia en esta informacion |

## Limitaciones y advertencias

- Solo es valido con MiniCPM-o 5.5; el autor indica explicitamente que no funcionara con otros modelos objetivos.
- Solo se ha probado decodificacion de texto: al ser una variante VL-only, no se declara paridad en audio ni en vision pese a conservar el tokenizador completo.
- La decodificacion por lotes (M>1) puede cambiar la redaccion greedy: en llama.cpp b13171 puede alterar la seleccion top-k de expertos del MoE `qwen35moe` respecto a M=1; 69 de 80 prompts difirieron frente a decodificacion simple. Si se necesita la secuencia exacta de tokens, hay que prescindir del borrador.
- No esta pensado para servir a varios usuarios simultaneamente: el drafting acelera la generacion de un unico usuario y el autor recomienda decodificacion por lotes simple en cargas concurrentes.
- Dependencia de una build concreta: requiere llama.cpp b13171 o compatible con `--spec-type draft-dspark`.
- Presupuesto de memoria: el borrador suma 1424 MiB sobre el modelo objetivo y el KV cache, lo que puede no caber en GPU de 24 GB con otros archivos o configuraciones de contexto.
- Datos de rendimiento no verificados: el model-index marca las metricas como `verified: false`; la aceleracion de 1,31x con muestreo (16 prompts) no tiene declaracion de paridad.
- Idiomas: solo ingles.
- Sesgos y alucinacion: al no publicarse datos de entrenamiento, no se puede evaluar su origen de sesgos; el borrador no genera contenido propio, pero las diferencias en la ruta greedy pueden afectar a resultados reproducibles.
- Uso comercial: licencia apache-2.0 para este artefacto; conviene revisar la licencia del modelo objetivo openbmb/MiniCPM-o-5_5, no indicada en esta informacion.
- Fiabilidad del artefacto: el repositorio tiene 0 descargas y 0 likes en el momento de redactar la ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/MiniCPM-o-5_5-DSpark-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Archivo JSON de la publicacion: https://huggingface.co/oneiron-dev/MiniCPM-o-5_5-DSpark-GGUF/resolve/main/oneiron-release.json
- Dataset de referencia IFEval: https://huggingface.co/datasets/google/IFEval
- Commit de llama.cpp con soporte draft-dspark: https://github.com/ggml-org/llama.cpp/commit/88405c1afe4557e6e90e078650d94d61a3a568aa
