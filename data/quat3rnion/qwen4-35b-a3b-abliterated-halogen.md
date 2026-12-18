# Quat3rnion/Qwen4-35B-A3B-abliterated-Halogen

## Resumen

Qwen4-35B-A3B-abliterated-Halogen es un checkpoint de texto en formato Halogen HGN1 v2 derivado de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales con 3.000 millones activos por token. Lo publica el usuario Quat3rnion sobre una version BF16 previamente sometida a "abliteration" (eliminacion de direcciones de rechazo en los pesos) y empaquetada en el formato propietario Halogen, con cuantizacion HT4 y tablas de n-gramas en dos precisiones (IQ4_NL y FP8G). La licencia es Apache 2.0 y el repositorio ocupa 69,8 GB.

El modelo resuelve la inferencia de un MoE grande en hardware de gama alta no-NVIDIA, en concreto AMD Strix Halo (`gfx1151`), mediante un runtime propio (Halogen 0.22.x) que no es compatible con Transformers, vLLM ni llama.cpp. Su relevancia es acotada pero tecnica: documenta un pipeline de cuantizacion reproducible (calibracion con 161 Hessians sobre las 40 capas MoE, tabla de n-gramas generada con una herramienta C propia, `tools/ngq.c`), incluye una torre de vision BF16 sin modificar y mediciones de calidad frente a BF16.

La informacion disponible no incluye la longitud de contexto, los idiomas soportados ni resultados de benchmarks estandar; esos datos figuran como no disponibles en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), 40 capas MoE; torre de vision separada (333 tensores `visual.*` en BF16) |
| Parametros totales | 35B (segun el nombre del modelo; no se detalla desglose) |
| Parametros activos | 3B (segun el nombre del modelo; no se detalla desglose) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | HT4 (tipo de almacenamiento `16`, variante `0x1308`, codebook `pk16`); tablas de n-gramas en IQ4_NL (tipo 13, 4,5 bits por peso) y FP8G (tipo 10, 8 bits por peso) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Halogen HGN1 v2 (`.hgn`); no carga en Transformers, vLLM ni llama.cpp |

Ficheros del repositorio:

| Fichero | Tamano (bytes) |
|---|---:|
| `qwen4-35b-a3b-ht4-abliterated-mtp1207.hgn` (checkpoint HT4) | 18.395.858.880 |
| `qwen4-35b-a3b-iq4nl-ngram.hgn` (tabla de n-gramas IQ4_NL, recomendada) | 11.520.258.368 |
| `qwen4-35b-a3b-ht4-ngram.hgn` (tabla de n-gramas FP8G) | 20.480.459.136 |
| `qwen4-35b-a3b-abliterated-drafter-v1.hgn` (cabeza draft v1, retirada) | 55.716.032 |
| `qwen4-35b-a3b-vision.hgn` (torre de vision) | 893.196.800 |
| `tools/ngq.c` (codigo fuente del generador de tablas) | 16.581 |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 40 capas de mezcla de expertos. El checkpoint se construye a partir de `Quat3rnion/Qwen4-35B-A3B-BF16-abliterated` (commit `ef7fef2`), a su vez derivado de `Qwen/Qwen4-35B-A3B` (commit `c06f0c1`). La edicion BF16 se realizo con la herramienta Model Brewery del autor. El proceso de build usa `/opt/halogen/bin/halogen-encode` de la imagen fijada: arranque desde el BF16 editado, creacion del esqueleto HT4, calibracion, codificacion y `write --full`. No se emplearon pesos cuantizados de Peonist como entrada.

La calibracion empleo una muestra sellada de 320 conversaciones de entrenamiento de Databricks Dolly 15k (30.720 tokens, SHA-256 `8597d994...`). Se recogieron 161 Hessians cubriendo las 40 capas MoE; de 10.240 pares capa-experto, 375 no recibieron tokens y 996 recibieron menos de 16. La muestra de test de WikiText-2 fue independiente de la calibracion.

La tabla de n-gramas IQ4_NL tiene forma `[128, 1250028, 128]` y se genero con el programa C propio `tools/ngq.c` (compilado con GCC 16.2.1, requiere CPU x86-64 con F16C y OpenMP), ya que las herramientas del proveedor solo escriben FP8G. El autor valido el lector `qwen4a3` de Halogen 0.22.2 con tablas sinteticas de forma completa: los logits fp32 fueron identicos bit a bit a una tabla oraculo Q8_0. El checkpoint incluye ademas una cabeza MTP (multi-token prediction) de 1207 y una cabeza draft v1 retirada. La torre de vision es la del checkpoint original Qwen4-35B-A3B, con sus 333 tensores `visual.*` en BF16 y payload identico byte a byte al original; la edicion solo afecto a las capas de texto.

## Capacidades

- Generacion de texto autoregresiva con arquitectura MoE de 35B totales y 3B activos.
- Prediccion multi-token (MTP) mediante cabeza dedicada, y decodificacion especulativa con cabeza draft (la v1 figura como retirada).
- Procesamiento de imagenes mediante torre de vision BF16 separada (`qwen4-35b-a3b-vision.hgn`), con 333 tensores `visual.*`.
- Soporte de uso de herramientas: el autor evalua con `tool-eval-bench` 3.2.0 (69 escenarios), lo que indica capacidad de tool calling en el runtime Halogen.
- Comportamiento "abliterated": los pesos se editaron para reducir rechazos, lo que cambia el perfil de respuestas frente al modelo original.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en AMD Strix Halo: el checkpoint y las tablas se cualificaron en `gfx1151` con Halogen 0.22.x, por lo que es el escenario para el que se diseno; permite ejecutar un MoE de 35B en un equipo con memoria unificada sin GPU NVIDIA.
- Evaluacion de cuantizacion HT4 frente a BF16: el autor publica perplejidad, acuerdo top-1 y KL en una puerta de 384 filas, lo que permite usar el modelo como banco de pruebas para comparar tablas IQ4_NL y FP8G en condiciones controladas.
- Agentes con uso de herramientas: los 69 escenarios de `tool-eval-bench` a 32k de contexto y 1 slot sirven como referencia para pipelines de function calling; el resultado medio con IQ4_NL es 90,0 ± 2,0 frente a 88,8 ± 1,5 con FP8G.
- Investigacion sobre abliteration: al derivar de un BF16 abliterated y mantener la torre de vision original, permite estudiar el efecto de la edicion de pesos en capas de texto con el resto de componentes fijos.
- Despliegue con decodificacion especulativa: la cabeza MTP 1207 y la cabeza draft permiten medir ganancias de throughput en el runtime Halogen, aunque la v1 esta retirada.
- Reproduccion del pipeline de cuantizacion: `tools/ngq.c` y el listado de 128 shards con offsets permiten regenerar la tabla IQ4_NL y verificar el SHA-256 publicado.
- Procesamiento multimodal ligero: con la torre de vision separada de 893 MB se pueden añadir entradas de imagen sin recargar el checkpoint de texto, aunque no hay datos de calidad de vision en la informacion disponible.

## Benchmarks y rendimiento

Datos publicados por el autor (Halogen 0.22.2, misma imagen y checkpoint, solo cambia `HALOGEN_NGRAM_TABLE`; puerta de 384 filas retenidas; `tool-eval-bench` 3.2.0 con 69 escenarios, temperatura 1,0, top-p 0,95, top-k 20, 1 slot, 32k de contexto, 6 semillas):

| Medida | Tabla FP8G | Tabla IQ4_NL |
|---|---:|---:|
| Tamano | 20.480.459.136 bytes | 11.520.258.368 bytes |
| Ratio de perplejidad de la puerta (nativo / BF16) | 0,97530 | 0,98559 |
| Acuerdo top-1 de la puerta | 87,24% | 89,32% |
| KL medio de la puerta (BF16 a Halogen) | 0,10929 nats | 0,11540 nats (+0,0061) |
| `tool-eval-bench`, 6 semillas, media ± desviacion | 88,8 ± 1,5 | 90,0 ± 2,0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint HT4 ocupa 18,40 GB y la tabla de n-gramas IQ4_NL 11,52 GB (total aproximado de 29,9 GB); con la tabla FP8G el total sube a unos 38,9 GB. La torre de vision añade 0,89 GB.
- GPU recomendadas: el autor cualifico el checkpoint y la tabla FP8G en AMD Strix Halo (`gfx1151`); no hay datos de rendimiento en A100, H100 ni RTX 4090.
- GPU de consumo: no hay informacion sobre ejecucion en RTX 4090 u otras GPU consumer; el formato no carga en Transformers, vLLM ni llama.cpp, por lo que depende exclusivamente del runtime Halogen.
- Opciones de despliegue: Halogen 0.22.2 o posterior para la tabla IQ4_NL; 0.22.0 o posterior para la tabla FP8G; la imagen fijada para las mediciones MTP y la prueba de vision es la 0.22.3. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor menciona mediciones MTP pero no publica cifras en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-Halogen | 35B totales / 3B activos | No disponible | Halogen HGN1 v2 (HT4) | Apache 2.0 | Solo runtime Halogen; tablas IQ4_NL y FP8G |
| Quat3rnion/Qwen4-35B-A3B-BF16-abliterated | 35B totales / 3B activos | No disponible | BF16 (safetensors, inferido del nombre) | Apache 2.0 (heredada) | Fuente directa del checkpoint; sin cuantizar |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | No disponible | Apache 2.0 | Modelo original sin abliteration |
| peonist-ai/halogen-qwen4-35b-a3b-ht4 | 35B totales / 3B activos | No disponible | Halogen HT4 | Apache 2.0 | Torre de vision reutilizada; pesos cuantizados no usados como entrada |

## Limitaciones y advertencias

- Compatibilidad muy restringida: el formato HT4 no carga en Transformers, vLLM ni llama.cpp; requiere Halogen 0.22.x y, para la tabla IQ4_NL, 0.22.2 o posterior.
- Repositorio de 69,8 GB: incluye tablas duplicadas (IQ4_NL y FP8G) y una cabeza draft retirada que no es necesaria.
- La abliteration modifica el comportamiento de rechazo; no hay evaluacion publicada de seguridad, sesgos ni alucinacion en la informacion disponible.
- Calibracion con solo 30.720 tokens de Dolly 15k: 375 pares capa-experto no recibieron tokens y 996 recibieron menos de 16, lo que puede degradar expertos poco representados.
- La tabla IQ4_NL se genero con una herramienta propia (`tools/ngq.c`) y no con utilidades del proveedor; el autor la valido con tablas sinteticas y la puerta de 384 filas, pero no hay evaluacion independiente.
- La tabla IQ4_NL presenta peor ratio de perplejidad (0,98559 frente a 0,97530) y peor KL (+0,0061 nats) que FP8G, aunque mejor acuerdo top-1 y mejor resultado en `tool-eval-bench`.
- La torre de vision no tiene mediciones de calidad publicadas; solo se declara que es identica a la original.
- Longitud de contexto e idiomas soportados no disponibles: no se puede planificar despliegue multi-turno largo sin verificarlos en el runtime.
- Licencia Apache 2.0 heredada del modelo original; conviene revisar los terminos de Qwen4-35B-A3B y el uso de pesos abliterated en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-abliterated-Halogen
- Modelo base BF16 abliterated: https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-BF16-abliterated/tree/ef7fef290f00f6ee7677fd324508a32acf41d4d1
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Torre de vision de origen: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht4/tree/468cccda73aef5d8e57e3a16a2c45835c516b93c
- Model Brewery (herramienta de edicion BF16): https://github.com/Quat3rnion/model-brewery
- Generador de tablas de n-gramas: `tools/ngq.c` dentro del repositorio del modelo
