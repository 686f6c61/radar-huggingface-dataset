# seridez/LFM3-1.7B-oQ4e

## Resumen

LFM3-1.7B-oQ4e es una cuantizacion comunitaria de 4 bits del modelo LiquidAI/LFM3-1.7B de Liquid AI, publicada por el usuario seridez el 28 de diciembre de 2026. El checkpoint esta pensado exclusivamente para Apple silicon y se distribuye en formato MLX, con un total de 1,04 GB de pesos y un repositorio de 1,1 GB. No es un modelo nuevo: es una conversion de BF16 a cuantizacion afin mejorada (oQ4e, nivel 4 de oMLX) realizada sin entrenamiento ni ajuste fino.

El valor practico de esta moda de peso es reducir el consumo de memoria del modelo base de 1.700 millones de parametros para que quepa y se ejecute con holgura en equipos con memoria unificada. Segun las mediciones del autor en un Apple M3 Pro con 36 GiB, el checkpoint decodifica a 101,10 tokens/s frente a los 36,08 tokens/s del BF16, con un pico de memoria MLX de 1,055 GB frente a 3,472 GB. El coste en calidad es medible: la perplejidad en WikiText-2 sube de 39,259 a 45,097 y la coincidencia top-1 con BF16 cae al 79,25 %.

Es relevante sobre todo para desarrolladores que quieren ejecutar inferencia local en Mac sin salir del ecosistema Apple y para quienes necesitan comparar variantes de cuantizacion con metricas objetivas, ya que el autor publica perplejidad, divergencia KL y acuerdo top-1 junto con el script de ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de LiquidAI/LFM3-1.7B) |
| Parametros totales | no disponible (nomenclatura 1.7B del modelo base; el repo lo marca como no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, cuantizacion afin MLX con precision mixta (esquema oQ4e / oMLX nivel 4) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0), con umbral de ingresos anuales de 10 millones de USD |
| Formato de pesos | safetensors en MLX, libreria mlx, tamano de repo 1,1 GB, pesos 1,04 GB |

Otros metadatos disponibles: pipeline text-generation, etiqueta conversational, base model LiquidAI/LFM3-1.7B, creado y actualizado el 2026-12-28, 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

Esta ficha corresponde a una cuantizacion, no a un entrenamiento. El autor parte de la revision f72dfe95 de LiquidAI/LFM3-1.7B en BF16 y aplica cuantizacion afin mejorada con refinamiento basado en importancia sobre 153 matrices. Las dos variantes publicadas (oQ4e y oQ4h) comparten una matriz de importancia calculada en memoria a partir de 128 secuencias de 512 tokens del conjunto oqe_code_multilingual. El proceso se ejecuto con una compilacion local de oMLX con soporte para LFM3 y no implico entrenamiento ni ajuste fino.

Las modificaciones afectan a los pesos y a config.json, que omite el mapeo original de codigo remoto de Transformers. El tokenizador, la plantilla de chat, los ficheros de tokens especiales y la configuracion de generacion se mantienen sin cambios. La arquitectura interna del modelo base, su numero exacto de tokens de entrenamiento y su metodo de alineacion no estan descritos en la informacion disponible. El aviso de modificacion atribuye el modelo original a Liquid AI, Inc., y las modificaciones a seridez.

## Capacidades

- Generacion de texto conversacional: el modelo se etiqueta como conversational y se ejecuta mediante plantilla de chat con roles de usuario, asistente y sistema.
- Modo thinking conmutable: el ejemplo del autor invoca la plantilla de chat con el parametro enable_thinking=False, lo que indica que la plantilla admite activar o desactivar la generacion de razonamiento.
- Generacion autoregresiva token a token con cache KV gestionada por MLX, lo que reduce el coste computacional del paso de decodificacion.
- Inferencia local en Apple silicon mediante MLX, mlx-vlm y la libreria oMLX.
- Capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio, matemeticas o codigo: no disponibles en la informacion proporcionada.
- Cobertura multilingue: no disponible; las mediciones de calidad publicadas se refieren a una muestra de texto en ingles.

## Casos de uso

- Asistentes conversacionales locales en Mac: el modelo se integra con la plantilla de chat del tokenizador y permite conversaciones de turnos multiples completamente en local, sin conexion a la nube, con un consumo de 1,055 GB de memoria MLX durante la decodificacion.
- Prototipado rapido de aplicaciones conversacionales en Apple silicon: los 101 tokens/s permiten ciclos de pruebas cortos frente a la decodificacion en BF16, que en el mismo hardware es de 36 tokens/s.
- Inferencia desatendida en portatiles con memoria unificada: la reduccion de pico de memoria de 3,472 GB a 1,055 GB deja mas margen para el sistema operativo y otras aplicaciones en equipos de 16 a 36 GiB.
- Evaluacion de cuantizacion en pipeline de desarrollo: los ficheros de metadatos (benchmark.json) documentan revision de datos, offsets de bloques y entorno, y sirven como referencia reproducible para comparar nuevas cuantizaciones.
- Cuadernos de investigacion y demos reproducibles: el autor publica el codigo completo de carga, aplicacion del parche de RoPE con apply_lfm3_rope_patch() y generacion codiciosa, verificado con Python 3.12, MLX 0.33.0, mlx-vlm 0.8.1 y Transformers 5.25.1.
- Comparacion de estrategias de cuantizacion (4 bits agresivo frente a equilibrado): el par oQ4e/oQ4h permite medir el intercambio entre velocidad de decodificacion y fidelidad al modelo base con metricas objetivas, algo util para decidir la variante a desplegar.
- Generacion de texto en ingles acotada al contexto que el modelo base soporte: adecuada para tareas de autocompletado o respuesta corta cuando se necesita baja latencia. No conviene usarla para generacion factual de alta fidelidad, dado el acuerdo top-1 del 79,25 % con BF16.

## Benchmarks y rendimiento

Comparativa en WikiText-2 publicada por el autor. Las predicciones se tomaron en 16 bloques independientes de 512 tokens espaciados uniformemente en el split raw de test de WikiText-2. Velocidad y memoria corresponden a la mediana de tres ejecuciones con batch size 1 en un Apple M3 Pro con 36 GiB de memoria unificada, tras 16 pasos de calentamiento, con prompt de 128 tokens y exclusion del procesamiento de prompt.

| Checkpoint | Perplejidad (menor es mejor) | KL frente a BF16 (menor es mejor) | Coincidencia top-1 (mayor es mejor) | Decodificacion (tokens/s) | Pico de memoria MLX en decodificacion |
|---|---:|---:|---:|---:|---:|
| BF16 | 39,259 | 0 | 100 % | 36,08 | 3,472 GB |
| oQ4e | 45,097 | 0,18469 | 79,25 % | 101,10 | 1,055 GB |
| oQ4h | 39,287 | 0,04031 | 89,17 % | 84,06 | 1,074 GB |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de cualquier otro benchmark estandar en la informacion disponible. El autor advierte expresamente de que estas cifras miden una muestra pequena de texto en ingles en una sola maquina y no miden calidad de chat, razonamiento ni contexto largo.

## Requisitos de hardware

- Peso del checkpoint: 1,04 GB de pesos en cuantizacion de 4 bits; repositorio de 1,1 GB.
- Memoria durante decodificacion: pico medido de 1,055 GB de asignaciones MLX con MLX 0.33.0 en un M3 Pro. La memoria de prefill se incluye en benchmark.json, pero su cifra no se detalla en la model card.
- Hardware validado: Apple M3 Pro con 36 GiB de memoria unificada. No hay mediciones para otros chips de la gama Apple M ni para GPU NVIDIA.
- GPU recomendadas: no disponible. El checkpoint es MLX de 4 bits y no se ha verificado en CUDA.
- Cabe en consumer GPU: no disponible. En equipos Apple, el pico de 1,055 GB sugiere que el modelo cabe en Mac con 8 GB de memoria unificada en la practica, aunque esta inferencia no esta respaldada por mediciones del autor; basta comprobar que el proceso quepa junto al sistema operativo y el resto de aplicaciones.
- Opciones de despliegue: libreria mlx, mlx_vlm.utils.load_model y oMLX (revision probada 2aa6f36, con Python 3.12, MLX 0.33.0, mlx-vlm 0.8.1 y Transformers 5.25.1). Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Parche necesario: la aplicacion del parche de RoPE de LFM3 mediante omlx.patches.lfm3_rope.apply_lfm3_rope_patch() es obligatoria segun el ejemplo del autor.
- Latencia y throughput estimados: 101,10 tokens/s de decodificacion en M3 Pro con batch size 1, prompt de 128 tokens, pasos de un token y argmax sincronizado. La latencia del procesamiento de prompt no se publica.

## Comparativa con modelos similares

| Checkpoint | Perplejidad WikiText-2 | KL frente a BF16 | Coincidencia top-1 | Decodificacion (tokens/s) | Pico de memoria MLX | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---|---|
| BF16 (LiquidAI) | 39,259 | 0 | 100 % | 36,08 | 3,472 GB | LFM Open License v1.0 | Hugging Face |
| oQ4e | 45,097 | 0,18469 | 79,25 % | 101,10 | 1,055 GB | LFM Open License v1.0 | Hugging Face |
| oQ4h | 39,287 | 0,04031 | 89,17 % | 84,06 | 1,074 GB | LFM Open License v1.0 | Hugging Face |

La variante oQ4e es la mas rapida de las tres, con un 251 % mas de tokens/s que BF16, pero pierde 20,75 puntos de coincidencia top-1. oQ4h cuesta 16,6 % de velocidad respecto a oQ4e y recupera 9,92 puntos de coincidencia y reduce el KL un 78 % respecto a oQ4e, con solo 0,019 GB mas de memoria. No se dispone de datos de otros modelos de tamano comparable para ampliar la comparativa.

## Limitaciones y advertencias

- Degradacion de calidad medible: la perplejidad empeora un 15 % respecto a BF16 y solo el 79,25 % de las predicciones top-1 coinciden con el modelo base. Un acierto top-1 comun con BF16 puede seguir siendo factualmente erroneo.
- Alcance limitado de las mediciones: las cifras provienen de una muestra pequena de texto en ingles, de una sola maquina y de una unica ejecucion de 128 pasos. No miden chat, razonamiento ni contexto largo.
- Requiere parche: sin apply_lfm3_rope_patch() del proyecto oMLX, el modelo no produce el comportamiento documentado.
- config.json modifica el mapeo de codigo remoto original de Transformers; los pipelines que dependan de trust_remote_code de Liquid AI pueden verse afectados.
- Licencia restrictiva: LFM Open License v1.0 establece un umbral de ingresos anuales de 10 millones de USD. Es obligatorio revisar la seccion 5 antes de un uso comercial.
- Uso comunitario: cero descargas y cero likes en el momento de la consulta, sin revision independiente publicada.
- No verificado en CUDA: la libreria es MLX y no hay evidencia de funcionamiento en GPU NVIDIA.
- Idiomas soportados no declarados; no conviene asumir capacidades multilingues.
- Riesgo de alucinacion: no disponible como medicion especifica, pero agravado por la perdida de fidelidad frente al BF16 derivada de la cuantizacion.
- El recuento de parametros no se ha verificado; el tamano de 1.7B procede unicamente de la nomenclatura del modelo base.

## Enlaces

- Hugging Face, checkpoint oQ4e: https://huggingface.co/seridez/LFM3-1.7B-oQ4e
- Variante oQ4h: https://huggingface.co/seridez/LFM3-1.7B-oQ4h
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Revision concreta del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/tree/f72dfe953f534820b0cbbbff63b003fd2d43ced5
- Proyecto oMLX: https://github.com/jundot/omlx/tree/2aa6f365e7c83c3632824dbe2afb6b3a1a7e8d77
- Conjunto WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext/tree/b08601e04326c79dfdd32d625aee71d232d685c3/wikitext-2-raw-v1
- Datos del benchmark: https://huggingface.co/seridez/LFM3-1.7B-oQ4e/blob/main/benchmark.json
- Licencia LFM v1.0: https://huggingface.co/seridez/LFM3-1.7B-oQ4e/blob/main/LICENSE
- FAQ de licencias de Liquid AI: https://www.liquid.ai/lfm-license
