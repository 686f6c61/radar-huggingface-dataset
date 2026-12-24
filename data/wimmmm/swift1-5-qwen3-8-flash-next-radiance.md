# wimmmm/swift1.5-qwen3.8-flash-next-radiance

## Resumen

Swift1.5-Qwen3.8-Flash-Next en formato Radiance IQR-V4 es una cuantizacion de un fine-tune BF16 del modelo Qwen3.8-Flash-Next, distribuida por el usuario wimmmm y optimizada especificamente para GPUs AMD de arquitectura RDNA4 (gfx1201). El modelo base, ukisai/Swift1.5-Qwen3.8-Flash-Next, es a su vez un fine-tune de Qwen3.8-Flash-Next, y esta version ha sido convertida con la herramienta `rad-convert` de Radiance 2.4.1 para su ejecucion en el runtime Radiance, no en llama.cpp.

La relevancia principal de esta ficha reside en su caracter de despliegue especializado: cuantizacion MoE con expertos enrutados a 4 bits (trellis con rotacion FWHT128) y proyecciones en INT8 rotado, con un contexto configurado de 262.144 tokens. El peso del checkpoint ocupa 115,19 GiB, lo que exige al menos 116 GiB de espacio en disco y un entorno multi-GPU para inferencia practica.

Se trata de un artefacto de nicho, con cero descargas y cero likes en el momento de la consulta, orientado a usuarios con hardware AMD RDNA4 y el runtime Radiance. No se proporcionan datos sobre idiomas soportados ni sobre el proceso de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con proyecciones DeltaNet, atencion, expertos compartidos y proyecciones n-gram; torre de vision y MTP incluidos |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (configurada; limite de capacidad, no longitud de recuperacion verificada) |
| Tipos de cuantizacion | IQR-V4: expertos enrutados en 4 bits trellis con rotacion FWHT128 y escalas por fila en FP32 (diez expertos protegidos en BF16); atencion, DeltaNet, expertos compartidos y proyecciones n-gram en INT8 rotado con escalas de grupo BF16; cabeza de salida en INT8 con grupos de 128 |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | Radiance (`.rad`), 115,19 GiB; runtime Radiance 2.4.1 |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de un fine-tune BF16 de Qwen3.8-Flash-Next. La arquitectura subyacente es de tipo MoE, con componentes identificados en la receta de cuantizacion: expertos enrutados, proyecciones DeltaNet, proyecciones de atencion, expertos compartidos y proyecciones n-gram. El checkpoint incluye ademas una torre de vision y MTP (multi-token prediction), aunque solo se ha probado generacion de texto.

La cuantizacion se realizo con `rad-convert --gpus 0,1,2,3` en Radiance 2.4.1, adaptando la receta IQR-V4 de Qwen Flash-Next sin los directorios de calibracion no publicados ni el descenso de coordenadas trellis. Los expertos enrutados usan codificacion trellis de 4 bits con rotacion FWHT128 y escalas por fila en FP32, manteniendo diez expertos protegidos en BF16. Las proyecciones de atencion, DeltaNet, expertos compartidos y n-gram usan INT8 rotado con escalas de grupo BF16, y la cabeza de salida INT8 con grupos de 128. Se configuran tres tokens especulativos mediante MTP con ventana de borrador adaptativa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base o en el fine-tune.

## Capacidades

- Generacion de texto en modo chat, con pruebas de humo superadas (8/8) en la suite del autor.
- Razonamiento y matematicas basicas verificadas en la prueba de humo (por ejemplo, 17 + 25 = 42).
- Decodificacion especulativa mediante MTP con tres tokens especulativos y ventana adaptativa.
- Soporte de contexto largo configurado a 262.144 tokens (capacidad, no recuperacion verificada).
- Torre de vision incluida en el checkpoint, aunque no evaluada.
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de generacion de texto en infraestructura AMD RDNA4: el modelo esta empaquetado para el runtime Radiance con configuracion TP4, pensado para servidores con cuatro GPUs Radeon AI PRO R9700 (32 GiB cada una) y 251 GiB de RAM. Es adecuado cuando el objetivo es aprovechar hardware AMD sin depender de CUDA.
- Servicio de chat con contexto largo: la ventana configurada de 262.144 tokens permite mantener conversaciones extensas o procesar documentos largos, aunque el autor advierte que es un limite de capacidad y no una longitud de recuperacion verificada.
- Inferencia con decodificacion especulativa: la configuracion MTP con tres tokens especulativos y ventana adaptativa esta orientada a mejorar el throughput en generacion autoregresiva, con hasta 1.194 tok/s agregados en 8 flujos segun las mediciones del autor.
- Evaluacion de recetas de cuantizacion MoE: la receta IQR-V4 incluida (con expertos protegidos en BF16 y rotacion FWHT128) sirve como referencia reproducible para investigadores que estudien cuantizacion de modelos MoE en hardware AMD.
- Integracion via API compatible con OpenAI: el servidor Radiance expone `/v1/chat/completions`, lo que permite conectar el modelo a clientes y pipelines existentes que consuman esa interfaz.
- Pruebas de rendimiento en clústeres AMD: la configuracion `expert_tiered` con pool de host de 16.384 MiB y cache KV en i8 permite experimentar con colocacion de expertos entre VRAM y RAM del host en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta pruebas de humo (8/8 superadas en chat de texto) y mediciones de throughput de decodificacion en 4 x Radeon AI PRO R9700 (gfx1201, 32 GiB), 251 GiB de RAM y 96 nucleos de CPU, con TP4, cache KV i8, pool de host de 16.384 MiB y hasta 8 secuencias activas:

| Runtime | Peticiones | Tokens de salida | tok/s agregados | tok/s por flujo |
|---|---:|---:|---:|---:|
| 2.4.1 | 1 | 128 | 345,6 | 345,6 |
| 2.4.1 | 4 | 512 | 834,3 | 208,6 |
| 2.4.1 | 8 | 1024 | 1194,0 | 149,3 |

Tiempos de peticion completa (no TTFT ni prefill sin cache), con cache de prefijo activada y prompts con texto repetido:

| Tokens de prompt | Tokens de salida | Tiempo total (s) |
|---:|---:|---:|
| 2.021 | 22 | 0,46 |
| 8.179 | 22 | 1,07 |
| 32.748 | 22 | 3,40 |

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa 115,19 GiB; el autor indica al menos 116 GiB de espacio en disco para el modelo, mas cache y espacio del runtime. La configuracion de referencia usa 4 GPUs de 32 GiB (128 GiB totales) con TP4 y un pool de host de 16.384 MiB.
- GPU recomendadas: 4 x AMD Radeon AI PRO R9700 (gfx1201, 32 GiB cada una), configuracion medida por el autor. El runtime Radiance esta orientado a AMD RDNA4 con ROCm.
- Compatibilidad con GPU de consumo: no disponible; el modelo no cabe en una unica GPU de consumo por su tamano.
- Opciones de despliegue: runtime Radiance 2.4.1 (imagen `docker.io/stilldeadcode/radiance:2.4.1`) mediante Podman, con acceso a `/dev/kfd` y `/dev/dri`. No es compatible con llama.cpp segun el autor.
- Latencia y throughput: 345,6 tok/s por flujo con una peticion y 1.194,0 tok/s agregados con 8 peticiones; tiempos de peticion completa de 0,46 s para 2.021 tokens de prompt y 3,40 s para 32.748 tokens (con cache de prefijo).

## Comparativa con modelos similares

No se dispone de datos de parametros, contexto ni rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A nivel cualitativo:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| wimmmm/swift1.5-qwen3.8-flash-next-radiance | no disponible | 262.144 tokens | other | Hugging Face, formato Radiance |
| ukisai/Swift1.5-Qwen3.8-Flash-Next (modelo base) | no disponible | no disponible | no disponible | Hugging Face, BF16 |
| Qwen/Qwen3.8-Flash-Next (modelo original) | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Licencia "other": no se detallan los terminos, por lo que el uso comercial requiere revisar la licencia del modelo base y del fine-tune antes de desplegar.
- El autor advierte que el contexto de 262.144 tokens es un limite de capacidad, no una longitud de recuperacion verificada.
- La torre de vision esta incluida pero no fue evaluada; solo se probo generacion de texto.
- Las pruebas de humo (8/8) verifican fragmentos de respuesta esperados y detectan salidas vacias o repetitivas, pero no constituyen una medida de calidad general.
- El modelo requiere el runtime Radiance y no funciona en llama.cpp; esto limita la portabilidad a ecosistemas AMD RDNA4 con ROCm.
- El ejemplo de despliegue usa `--privileged` y enlaza a localhost sin autenticacion; el autor recomienda usarlo solo con imagenes de confianza.
- El checkpoint ocupa 115,19 GiB y exige al menos 116 GiB de disco mas cache y runtime, lo que descarta entornos de consumo.
- No hay informacion sobre sesgos, riesgo de alucinacion ni idiomas soportados; al ser un artefacto sin descargas ni evaluaciones publicas, la validacion en produccion es responsabilidad del usuario.
- El modelo se publico con cero descargas y cero likes, sin evidencia de uso comunitario.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/wimmmm/swift1.5-qwen3.8-flash-next-radiance
- Modelo base (fine-tune BF16): https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Commit de la release 2.4.1: https://codeberg.org/StillDeadcode/radiance/commit/fe12b49a610b6b7f57f747a84369441a258fabe3
