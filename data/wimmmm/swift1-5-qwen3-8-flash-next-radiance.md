# wimmmm/swift1.5-qwen3.8-flash-next-radiance

## Resumen

Swift1.5-Qwen3.8-Flash-Next en formato radiance es una distribucion cuantizada del fine-tune `ukisai/Swift1.5-Qwen3.8-Flash-Next`, que a su vez parte de `Qwen/Qwen3.8-Flash-Next`. El autor del contenedor es el usuario `wimmmm`, que empaqueta los pesos en un fichero `.rad` para el motor de inferencia radiance, optimizado para GPUs AMD RDNA4 (gfx1201). No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue: mismos pesos, distinta representacion numerica y un runtime especifico.

La relevancia de esta publicacion es practica: demuestra que es posible servir un modelo MoE multimodal de gran tamano con expertos en 4 bits y el trunk en int8 rotado sobre cuatro AMD Radeon AI PRO R9700, alcanzando 345,6 tok/s en decodificacion de un solo stream y 1194 tok/s agregados con ocho streams. El contexto nativo es de 262144 tokens y el paquete incluye la torre de vision y una cabeza MTP para decodificacion especulativa.

El repo ocupa 123,7 GB y no registra descargas ni likes en el momento de la consulta. La licencia figura como "other" y no se detallan los terminos exactos, lo que obliga a verificar la licencia del modelo base antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con trunk delta-net, cabeza MTP de borrador y torre de vision |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262144 tokens (nativo) |
| Tipos de cuantizacion | Expertos enrutados en 4 bits (codigos rotados fwht128, trellis tcq, escala f32 por fila); diez expertos protegidos en bf16; trunk, delta-net, lineales de atencion, proyecciones n-gram y lm_head en int8 rotado (IQ8R); KV cache en i8 |
| Idiomas soportados | no disponible |
| Licencia | other (terminos no especificados) |
| Formato de pesos | contenedor `.rad` (radiance) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con mezcla de expertos (MoE) de tipo multimodal, capaz de procesar imagen y texto. El contenedor radiance aplica una receta de cuantizacion derivada de `qwen4exp-iqr-v4.recipe`: los expertos enrutados se comprimen a 4 bits con rotacion fwht128 y trellis tcq, mientras que diez expertos considerados criticos se mantienen en bf16; el trunk, las capas delta-net, los lineales de atencion, las proyecciones n-gram y el lm_head pasan a int8 rotado (IQ8R). La cuantizacion se realizo en cuatro GPUs gfx1201 con `rad-convert --gpus` dentro de la imagen `stilldeadcode/radiance:2.4.1`.

El paquete incorpora la torre de vision y una cabeza MTP (multi-token prediction) que actua como borrador para decodificacion especulativa, configurada con tres tokens especulativos y ventana adaptativa. No se detallan en la informacion disponible los datos de entrenamiento del fine-tune original: numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Tampoco se especifica la innovacion de atencion del modelo base mas alla de la mencion a capas delta-net.

## Capacidades

- Generacion de texto y razonamiento en conversaciones multi-turno, con ventana de hasta 262144 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de vision incluida en el contenedor.
- Decodificacion especulativa mediante cabeza MTP, con tres tokens de borrador por paso.
- Servicio con cache de prefijo de 4096 MiB y KV cache en int8, orientado a cargas concurrentes.
- Soporte de hasta ocho secuencias simultaneas (`max-num-seqs: 8`) y 2048 tokens por lote.
- Capacidades de tool calling, agentes o thinking mode: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de chat multimodal en produccion sobre hardware AMD: el contenedor radiance permite desplegar el modelo con torre de vision en cuatro R9700, gestionando conversaciones con imagenes y texto en una sola instancia.
- Analisis de documentos largos con imagenes: la ventana de 262144 tokens y la cache de prefijo de 4096 MiB permiten procesar informes extensos con figuras sin trocear el contexto.
- Generacion asistida en lote: con 1194 tok/s agregados en ocho streams, es adecuado para pipelines de resumen o extraccion sobre grandes volumenes de texto.
- Prototipado de agentes con contexto largo: la decodificacion especulativa y el cache de prefijo reducen la latencia en flujos multi-paso que reutilizan el mismo contexto.
- Evaluacion de modelos Qwen en entornos ROCm: sirve como banco de pruebas para medir el rendimiento de radiance frente a vLLM o llama.cpp en GPUs RDNA4.
- Despliegue en infraestructura AMD existente: al estar empaquetado para gfx1201, evita la dependencia de CUDA en equipos con Radeon AI PRO R9700.
- Investigacion sobre cuantizacion MoE: la separacion entre expertos en 4 bits y expertos protegidos en bf16 permite estudiar el impacto de la precision en la calidad de salida.

## Benchmarks y rendimiento

Los unicos datos publicados son metricas de inferencia del contenedor, no de calidad del modelo:

| Metrica | Valor |
|---|---|
| Decodificacion, 1 stream | 345,6 tok/s |
| Decodificacion, 4 streams | 834,3 tok/s agregados |
| Decodificacion, 8 streams | 1194,0 tok/s agregados |
| Prefill a 2k | 4411 tok/s |
| Prefill a 8k | 7671 tok/s |
| Prefill a 32k | 9633 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Despliegue de referencia: cuatro AMD Radeon AI PRO R9700 (gfx1201), con `tp: 4` y reparto por niveles de expertos (`expert_tiered`).
- Memoria de host adicional: pool de 16 GiB (`host-pool-mib: 16384`) y tier de disco para volcar expertos.
- Headroom de GPU configurado en 96 MiB; KV cache en int8 y cache de prefijo de 4096 MiB.
- No cabe en una GPU de consumo individual: el repo ocupa 123,7 GB y el despliegue documentado exige cuatro aceleradores.
- Runtime: imagen `docker.io/stilldeadcode/radiance:latest` sobre podman, con acceso a `/dev/kfd` y `/dev/dri`, privilegios y `memlock` ilimitado.
- Alternativas como vLLM, llama.cpp, Ollama o TGI no estan documentadas para este formato `.rad`; el contenedor esta atado al motor radiance.
- Throughput y latencia: los indicados en la tabla de benchmarks (345,6 tok/s en un stream, 1194 tok/s agregados en ocho).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| wimmmm/swift1.5-qwen3.8-flash-next-radiance | no disponible | 262144 | `.rad` | other | 4x AMD R9700 |
| ukisai/Swift1.5-Qwen3.8-Flash-Next (base) | no disponible | no disponible | BF16 | no disponible | no disponible |
| StillDeadcode/qwen3.8-next-flash-iqr-v4 | no disponible | no disponible | `.rad` | no disponible | AMD RDNA4 |

Los datos de parametros, rendimiento y licencia de los modelos comparables no estan disponibles en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- La licencia "other" no especifica condiciones; es imprescindible revisar la licencia de `Qwen/Qwen3.8-Flash-Next` y de `ukisai/Swift1.5-Qwen3.8-Flash-Next` antes de un uso comercial.
- La cuantizacion a 4 bits en expertos y int8 en el trunk puede degradar la calidad respecto al BF16 original; no se publican evaluaciones que lo cuantifiquen.
- El contenedor esta atado al motor radiance y a GPUs gfx1201; no es portable a CUDA ni a otros runtimes sin conversion.
- El despliegue documentado exige cuatro GPUs y configuracion privilegiada del contenedor, lo que limita su uso en entornos compartidos o con politicas de seguridad estrictas.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni cobertura idiomatica.
- El modelo no registra descargas ni validacion de la comunidad; conviene tratarlo como artefacto experimental.
- La receta de cuantizacion omite directorios de calibracion no publicados y desactiva el descenso por coordenadas del trellis, lo que puede afectar a la reproducibilidad exacta de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wimmmm/swift1.5-qwen3.8-flash-next-radiance
- Modelo base del fine-tune: https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Contenedor de referencia: https://hub.docker.com/r/stilldeadcode/radiance
