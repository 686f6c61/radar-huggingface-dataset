# pvelati/Qwen4-35B-A3B-Uncensored-IQR-V4

## Resumen

Qwen4-35B-A3B-Uncensored-IQR-V4 es una cuantizacion INT4 del fine-tune OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez deriva del modelo Qwen4-35B-A3B de Alibaba mediante ablacion direccional (eliminacion de direcciones de rechazo) sobre 78 tensores de las capas 8 a 33. La publica el usuario pvelati aplicando el pipeline de referencia de StillDeadcode con la herramienta Radiance 2.6.0, empaquetando el modelo en un contenedor `.rad` de 40,52 GiB pensado para servir en una unica GPU de 32 GB (Radeon AI PRO R9700) con `tp: 1`.

El modelo base es un transformer hibrido de atencion lineal y atencion completa con mezcla de expertos: 40 capas, hidden 2048, 16 cabezas de consulta y 2 de KV, atencion completa cada cuarta capa, 256 expertos enrutados con top-8 mas un experto compartido. Incorpora ademas una torre de vision de 27 capas en bf16 y un drafter DFlash2 embebido en MXFP4 para decodificacion especulativa.

Es relevante por dos motivos: demuestra el empaquetado de un MoE de ~35B en una sola tarjeta de consumo profesional mediante cuantizacion agresiva (trellis int4, MXFP4, tablas n-gram PLE en disco) y por su naturaleza "uncensored". Conviene advertir que, segun la propia model card, esta build uso Hessianos identidad y degenera a round-to-nearest, por lo que su calidad es inferior a la del contenedor de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con atencion lineal y atencion completa (arquitectura `qwen4exp`) |
| Parametros totales | 35B (aproximado por el nombre; no se detalla el recuento exacto) |
| Parametros activos | ~3B (top-8 de 256 expertos + 1 compartido; recuento exacto no disponible) |
| Longitud de contexto | 262144 tokens (el checkpoint declara 1048576 de entrenamiento, pero el contenedor limita a 262144) |
| Tipos de cuantizacion | INT4 trellis (proyecciones QSA/atencion/SSM/delta-net), MXFP4 `fp4_e2m1` (expertos enrutados), bf16 (mixers de hiperconexion y proyecciones PLE key/value), int8 + 2 bits (cabeza), E4M3 (tabla n-gram PLE), MXFP4 + cabeza 2 bits (drafter) |
| Idiomas soportados | Ingles (segun metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `.rad` (Radiance 2.6.0), 43.512.446.976 bytes |

## Arquitectura y entrenamiento

El tronco de texto es un MoE hibrido de 40 capas con 256 expertos enrutados (top-8), un experto compartido de anchura 512, hidden 2048 y head_dim 256. La atencion completa se intercala cada cuatro capas; el resto usa atencion lineal de tipo SSM y delta-net. El modelo base Qwen4-35B-A3B fue entrenado por Alibaba; los detalles de corpus, numero de tokens y alineamiento (RLHF/DPO) no estan disponibles en la informacion proporcionada.

La variante "Uncensored" aplica ablacion direccional sobre 78 tensores de las capas 8 a 33 para eliminar direcciones de rechazo, sin anadir un corpus de fine-tune adicional; el resto de tensores es identico byte a byte al modelo base. Sobre esa variante, esta build aplica la receta IQ4R-V4 de 84 reglas: rotacion Hadamard de anchura 128, trellis int4 con escala f32 por fila y bf16 por bloque de 128, expertos en MXFP4 con grupos de 32 y escalas e8m0, y decodificacion especulativa mediante el drafter DFlash2 (revision `cb9d9b2`, MXFP4 con cabeza de borrador de 2 bits; la cabeza MTP original se descarta). La innovacion clave es el empaquetado single-card: la tabla n-gram PLE de 19 GiB se mantiene en disco via `ngram-placement`, dejando unos 21,5 GiB de pesos en VRAM.

## Capacidades

- Generacion de texto y razonamiento multietapa en ingles.
- Procesamiento de imagen y texto (`image-text-to-text`) mediante torre de vision de 27 capas, hidden 1152, 16 cabezas.
- Decodificacion especulativa integrada con drafter DFlash2 (hasta 3 tokens especulativos por paso).
- Contexto largo de hasta 262144 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Comportamiento "uncensored": la ablacion direccional elimina direcciones de rechazo, lo que amplia el rango de respuestas generadas.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Procesamiento de documentos largos en una sola GPU: con 262144 tokens de contexto puede ingerir contratos, informes o bases de codigo completas sin trocear, sirviendose en una Radeon AI PRO R9700 de 32 GB.
- Analisis de imagenes y texto combinados: la torre de vision permite extraer informacion de capturas, diagramas o documentos escaneados y responder preguntas sobre ellos.
- Generacion creativa sin restricciones de contenido: el ajuste uncensored lo hace adecuado para ficcion, guiones o narrativa que requiera respuestas no filtradas, siempre con supervision humana.
- Investigacion sobre seguridad y alineamiento: util como objeto de estudio para medir el efecto de la ablacion direccional sobre las direcciones de rechazo en un MoE.
- Despliegue en estaciones de trabajo con GPU unica: el contenedor esta dimensionado para `tp: 1` con la tabla PLE en disco, lo que facilita entornos de desarrollo locales sin clúster.
- Prototipado de asistentes conversacionales de contexto largo: la ventana de 262144 tokens y la decodificacion especulativa permiten iterar rapidamente en dialogos extensos.
- Evaluacion comparativa de cuantizacion: sirve para medir la degradacion de calidad de una build RTN frente a una GPTQ calibrada sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las metricas de la referencia (KL mean 0.02164, top-1 95.12% sobre 5,50M posiciones) no son transferibles a este contenedor y que no se midio ninguna para el. Si se reporta el error de cuantizacion por regla:

| Familia de pesos | Error medio por peso |
|---|---|
| QSA / atencion / SSM / delta-net | ~6.2e-03 a 6.3e-03 |
| Expertos enrutados | ~6.8e-02 |
| Drafter | ~1.2e-01 |
| Peor caso (`dflash.draft_head.weight`) | 4.3e-01 |

## Requisitos de hardware

- VRAM estimada: unos 21,5 GiB de pesos en VRAM con la tabla PLE en disco; el contenedor completo ocupa 40,52 GiB en disco.
- GPU objetivo: una Radeon AI PRO R9700 de 32 GB con `tp: 1`; el autor construyo el contenedor en una RX 9070 XT.
- Cabe en GPU de consumo con 24 GB o mas solo si se mantiene la tabla PLE fuera de la tarjeta; en tarjetas de 16 GB no es viable.
- Opciones de despliegue: servidor Radiance (`qwen4exp`) con configuracion YAML (`max-model-len: 262144`, `max-num-seqs: 1`, `kv-cache-dtype: i8`, `ngram-placement: disk`, `checkpoint-slots: 32`, `num-speculative-tokens: 3`). No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no medidos; la model card indica que no se realizo ninguna ejecucion de serving real en una tarjeta de 32 GB.
- Tiempo de construccion del contenedor: unos 78 minutos en la RX 9070 XT.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| pvelati/Qwen4-35B-A3B-Uncensored-IQR-V4 (este) | 35B MoE (~3B activos) | 262144 | INT4 trellis + MXFP4, RTN | Apache 2.0 | Build sin calibracion GPTQ; sin benchmarks |
| StillDeadcode/qwen4-35b-a3b-iqr-v4 | 35B MoE (~3B activos) | 1M | INT4 trellis + MXFP4, GPTQ calibrado | no disponible | Referencia con KL 0.02164 y top-1 95.12% |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B MoE (~3B activos) | 1M (entrenamiento) | BF16 | no disponible | Fine-tune por ablacion direccional |
| Qwen/Qwen4-35B-A3B | 35B MoE (~3B activos) | 1M (entrenamiento) | BF16 | no disponible | Modelo base original de Alibaba |

## Limitaciones y advertencias

- La cuantizacion uso Hessianos identidad: las proyecciones de atencion, SSM y delta-net cayeron explicitamente a round-to-nearest tras el chequeo de degeneracion, por lo que la calidad esperada es inferior a la del contenedor de referencia.
- El contexto queda limitado a 262144 tokens; la declaracion de 1M de la referencia se rechaza por el chequeo del plano de scores QSA.
- No se midio el pico de VRAM con la tabla PLE en disco; la afirmacion de single-card de 32 GB se basa en el tamano del contenedor y el plan de serving, no en una ejecucion real.
- El ajuste uncensored elimina direcciones de rechazo: aumenta el riesgo de generar contenido inapropiado, sensible o danino; requiere moderacion y supervision en produccion.
- Riesgo de alucinacion inherente al modelo base; no hay evaluaciones publicadas para esta build.
- Solo se declara soporte de ingles; el rendimiento en castellano no esta verificado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el fine-tune intermedios declaran "no disponible" su licencia en la informacion proporcionada; conviene verificar la cadena de licencias antes de desplegar.
- No hay ejecucion de serving validada; el rendimiento real (latencia, throughput, estabilidad con contexto largo) es desconocido.
- El modelo usa la libreria Radiance, poco extendida; no hay soporte documentado para vLLM, llama.cpp u Ollama.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/pvelati/Qwen4-35B-A3B-Uncensored-IQR-V4
- Modelo base del fine-tune: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Pipeline de referencia: https://huggingface.co/StillDeadcode/qwen4-35b-a3b-iqr-v4
- Modelo original de Alibaba: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Imagen de Radiance 2.6.0: docker.io/stilldeadcode/radiance (digest sha256:b613c28243102b0f748582cd52a9bdac086789f50e0d5ff370016fd152a39c4e)
