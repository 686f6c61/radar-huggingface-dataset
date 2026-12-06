# Raufaser/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU-hipfire-MQ4L

## Resumen

Este repositorio contiene tres cuantizaciones del fine-tune DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU, un modelo derivado de Qwen/Qwen3.8-27B, publicadas por el usuario Raufaser en el formato propietario MQ4G256V2Lloyd (tipo de cuantizacion 52) del motor de inferencia hipfire. No se trata de un modelo nuevo: los pesos son los del fine-tune de DavidAU y este repositorio solo cambia el formato numerico, aplicando cuantizacion de 4 bits con codebook Lloyd-Max de 16 niveles por tensor y escalas de activacion AWQ derivadas de una importance matrix especifica del checkpoint.

La relevancia practica es doble. Por un lado, ofrece una via para ejecutar un modelo de gran tamano en hardware AMD mediante el motor hipfire, con ficheros de entre 15 y 16,5 GB que reducen el peso del checkpoint original en BF16. Por otro, documenta de forma inusualmente detallada la metodologia de cuantizacion: la imatrix, el proceso de calibracion, las metricas de divergencia KL y los hashes de verificacion, algo poco habitual en repositorios de cuantizaciones.

Conviene subrayar que el nombre comercial del modelo ("27B") no se corresponde con el dato real de parametros del repositorio: la informacion de safetensors indica 6.789.424 parametros, cifra que probablemente refleja un recuento parcial o de un tensor suelto y no el total del checkpoint. Los ficheros publicados, de unos 15 GB en 4 bits, son coherentes con un modelo de decenas de miles de millones de parametros, no con 6,8 millones. Esta discrepancia debe tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.8-27B, con atencion lineal (linear_attn) y componentes SSM (ssm_out); detalles completos no disponibles |
| Parametros totales | 6.789.424 segun safetensors (dato inconsistente con el nombre "27B"); no disponible el recuento real |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | MQ4G256V2Lloyd (quant type 52), 4 bits con codebook Lloyd-Max de 16 niveles por tensor y escalas AWQ; tres tiers: base, pro y xt |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.mq4l` (contenedor propietario de hipfire; no compatible con llama.cpp) |
| Tamano de los ficheros | base: 15.671.109.632 bytes; pro: 16.472.669.184 bytes; xt: 14.995.679.296 bytes |
| Motor de inferencia | hipfire (build con soporte qt 52); llama.cpp no puede leerlos |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al checkpoint base Qwen/Qwen3.8-27B, segun la lineage declarada, sobre el que DavidAU aplico un fine-tune con el nombre TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU. La model card de este repositorio no describe la arquitectura interna del modelo original ni los datos de entrenamiento del fine-tune; solo menciona la presencia de proyecciones de atencion lineal (`linear_attn.out_proj`) y de un tensor `ssm_out`, lo que sugiere un diseno hibrido con componentes de espacio de estados, aunque no se detalla su configuracion.

La innovacion tecnica documentada en este repositorio es exclusivamente la cuantizacion. El contenedor MQ4V2 con rotacion FWHT mantiene grupos de 136 bytes y sustituye la rejilla uniforme de 4 bits por un codebook Lloyd-Max de 16 niveles por tensor, al mismo regimen de bits. Los ficheros incorporan escalas de activacion AWQ calculadas a partir de una importance matrix recogida sobre este mismo checkpoint con `llama-imatrix` (262.000 tokens en 128 chunks de 2.048 tokens sobre la rebanada WT2, fichero de 27 MB). El flag `--awq-fix-la-head-order` remapea las entradas de cabezas V de atencion lineal del formato tiled de llama.cpp al orden de Hugging Face. No hay informacion sobre RLHF, DPO ni composicion del dataset del fine-tune original.

## Capacidades

- Generacion de texto: pipeline declarado como text-generation, uso general de conversacion y continuacion de texto.
- Razonamiento y codigo: no hay documentacion especifica en la model card; las capacidades heredadas del fine-tune DavidAU no estan detalladas.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el campo de idiomas no esta relleno.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision o audio: no disponible.
- Inferencia especulativa: la model card indica `--spec off` en el ejemplo de ejecucion y senala que no se incluye sidecar MTP, por lo que no hay decodificacion especulativa disponible.

## Casos de uso

- Experimentacion con cuantizacion de 4 bits en hardware AMD: el repositorio sirve para evaluar el codec MQ4-Lloyd frente a la rejilla uniforme MQ4V2 en una RX 7900 XTX (gfx1100), comparando las metricas de divergencia KL documentadas.
- Despliegue local en GPU de consumo con 16 GB o mas de VRAM: el tier `xt` ocupa unos 15 GB y el `base` unos 15,7 GB, por lo que encajan en tarjetas de 16 GB con margen ajustado y en tarjetas de 24 GB con holgura.
- Investigacion sobre el efecto de la imatrix y AWQ: el repositorio documenta la recoleccion de la imatrix, el descarte de una version mayor de 1,27 millones de tokens por peor KLD y los hashes de cada artefacto, lo que permite reproducir el proceso.
- Evaluacion comparativa de motores de inferencia: util para medir el rendimiento de hipfire frente a llama.cpp en un mismo checkpoint, ya que los ficheros no son compatibles con este ultimo.
- Generacion de texto creativo sin filtros: el nombre "Heretic-Uncensored" sugiere un fine-tune con menos restricciones de rechazo, aunque la model card no documenta el comportamiento real en ese aspecto.
- Pruebas de robustez y evaluacion de sesgos: al tratarse de un fine-tune sin censura declarada, puede emplearse en estudios de seguridad de modelos, siempre con las cautelas de la seccion de limitaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica metrica publicada es la divergencia KL sobre la rebanada WT2 (24 chunks de 2.048 tokens, 24.552 tokens puntuados), comparando la rejilla uniforme MQ4V2 con el codec Lloyd, ambas con AWQ:

| Tier | MQ4V2 uniforme, AWQ | MQ4-Lloyd, AWQ | Reduccion con Lloyd |
|---|---:|---:|---:|
| base | 0,044981 | 0,040335 | 10,3 % |
| pro | 0,042598 | 0,038053 | 10,7 % |
| xt | 0,051776 | 0,046369 | 10,4 % |

El profesor de referencia es `DavidAU.mq5v2-pro.hfq` y la referencia nativa top-256 es `davidau-wt2-native.kldref.bin`. La model card advierte que estas cifras son comparables entre si, pero no con las publicadas en `hipfire-models/qwen3.8-27b`, que usan otro profesor. La evaluacion se ejecuto en gfx1100 (RX 7900 XTX, HIP 7.16 / TheRock 10.1) con `HIPFIRE_GRAPH=0`, `HIPFIRE_NORMALIZE_PROMPT=0` y `HIPFIRE_IU4_PREFILL=0`.

## Requisitos de hardware

- VRAM estimada: entre 15 y 16,5 GB solo para los pesos, segun el tier; hay que anadir la cache KV (configurada como q8/q8 en la evaluacion) y el overhead del runtime.
- GPU recomendadas: AMD gfx1100 (RX 7900 XTX) es la plataforma validada en la model card. No se documenta soporte para NVIDIA ni para otras arquitecturas.
- GPU de consumo: si, cabe en tarjetas de 16 GB de VRAM de forma ajustada y en tarjetas de 24 GB con margen; requiere una build de hipfire con soporte qt 52.
- Opciones de despliegue: exclusivamente hipfire (`hipfire serve <fichero> --kv q8 --spec off`). No es compatible con llama.cpp, vLLM, TGI, Ollama ni otros runners.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (MQ4-Lloyd) | no disponible (nombre "27B") | no disponible | `.mq4l` (hipfire) | Apache-2.0 | 88 descargas, 0 likes |
| DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU | no disponible | no disponible | safetensors / GGUF | Apache-2.0 | checkpoint de origen |
| Qwen/Qwen3.8-27B | no disponible | no disponible | safetensors | no disponible | modelo base de la lineage |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada. La diferencia practica principal es el formato: los dos primeros son cuantizaciones o fine-tunes sobre el tercero, y este repositorio es el unico que exige el motor hipfire.

## Limitaciones y advertencias

- Incompatibilidad de formato: los ficheros `.mq4l` solo se cargan en hipfire con soporte qt 52; llama.cpp y el resto de runners habituales no pueden leerlos.
- Dependencia de plataforma: la validacion documentada es exclusivamente sobre AMD gfx1100; no hay evidencia de funcionamiento en NVIDIA u otras GPU.
- Discrepancia en el recuento de parametros: safetensors declara 6.789.424 parametros frente al "27B" del nombre y a los ~15 GB de los ficheros; conviene verificar el checkpoint antes de dimensionar el despliegue.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados; el sufijo "Heretic-Uncensored" indica un fine-tune con menos rechazos, lo que aumenta el riesgo de contenido inapropiado o danino en produccion.
- Idiomas: no declarados; no se puede garantizar cobertura multilingue.
- Licencia: Apache-2.0 declarada por el checkpoint de origen, pero el repositorio no reclama derechos sobre los pesos; el uso comercial queda sujeto a la licencia del modelo base y del fine-tune, que no se detallan aqui.
- Sin decodificacion especulativa: no se incluye sidecar MTP y el ejemplo de ejecucion desactiva `--spec`.
- Repositorio con muy poca adopcion (88 descargas, 0 likes) y sin publicacion de benchmarks de tareas, por lo que la calidad real del fine-tune no esta validada de forma independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Raufaser/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU-hipfire-MQ4L
- Modelo base del que se cuantiza: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de hipfire: https://github.com/warpfront/hipfire
- Documento de prior art de hipfire: https://github.com/warpfront/hipfire/blob/master/PRIOR-ART.md
- Pull request de MQ4-Lloyd: https://github.com/warpfront/hipfire/pull/768
- Pull request de la ruta Lloyd para gfx1100: https://github.com/warpfront/hipfire/pull/1029
