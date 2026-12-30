# Xylolabs/AREX-2-tt-model

## Resumen

AREX-2-tt-model es un paquete de despliegue y cuantizacion del modelo base BAAI/AREX-2, publicado por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Blackhole. No es un modelo nuevo: es una adaptacion del AREX-2 original con pesos empaquetados en bfp4 (una cuantizacion de 4 bits orientada a la unidad Tensix) y un stack de servicio listo para usar con `tensix-runner`, `tensix-kernels` y `ttnn==0.83.0`, exponiendo un servidor HTTP compatible con la API de OpenAI.

El bundle incluye un modelo de texto (texto de entrada, texto de salida) con soporte para tool calling y un modo de razonamiento opcional que se activa mediante `chat_template_kwargs` con `enable_thinking: true`; por defecto el razonamiento esta desactivado. El peso de los pesos empaquetados es de 18,57 GB en `bfp4-packed/`, y la ventana de contexto efectiva en servicio esta limitada a 4224 tokens con `max_num_seqs = 1`.

Su relevancia ahora radica en que permite ejecutar modelos de razonamiento de la familia AREX-2 sobre hardware no-GPU (Blackhole P150/P300C) de forma reproductible y con un servidor compatible con clientes de OpenAI, lo que abre la evaluacion real de alternativas de inferencia en silicio especializado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de BAAI/AREX-2; transformer de texto) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4224 tokens (`max_model_len` en servicio) |
| Tipos de cuantizacion | bfp4 (formato `bfp4-packed`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `bfp4-packed/` (18,57 GB) |

## Arquitectura y entrenamiento

La ficha no documenta arquitectura, datos de entrenamiento ni proceso de alineacion (RLHF/DPO). El modelo base es BAAI/AREX-2, del que este repositorio es una derivacion de despliegue. La contribucion de Xylolabs es el empaquetado de pesos en bfp4 y el stack de ejecucion para Blackhole, con `ttnn==0.83.0` y kernels fijados a commits concretos en `install.sh`.

El detalle tecnico propio del paquete es la gestion de cache de kernels TT-NN (`tt-model-cache`, `tt-model-catalog`, `tt-model-manager`): en el primer arranque se compilan kernels por longitud de prompt en `.tt-cache`, lo que anade latencia inicial al despliegue. El servidor es de peticion unica (`max_num_seqs = 1`) y compatible con OpenAI, con soporte de tool calling (que preserva tipos de argumento en las llamadas) y streaming.

## Capacidades

- Generacion de texto (entrada y salida exclusivamente textual).
- Tool calling / function calling compatible con la API de OpenAI; el modelo conserva los tipos de los argumentos en las llamadas.
- Modo de razonamiento opcional (`enable_thinking: true` en `chat_template_kwargs`), desactivado por defecto.
- Streaming de respuestas, con manejo de listas y ocultacion de stop strings.
- Endpoints compatibles con el esquema chat de OpenAI para clientes existentes.
- Capacidades multilingues: no disponibles en la documentacion.

## Casos de uso

- Despliegue en hardware Tenstorrent Blackhole P150: el bundle permite ejecutar AREX-2 en un chip P150 con el servidor OpenAI incluido (`tt-model serve`), sin dependencias de CUDA, para entornos donde no hay GPUs.
- Integracion con clientes existentes mediante API OpenAI: al exponer endpoints compatibles, cualquier SDK (openai-python, LangChain, etc.) puede apuntar al puerto 20000 del servidor local.
- Evaluacion de tool calling: `tt-model check --tools` valida el funcionamiento de llamadas a funciones, util para comprobar integraciones de agentes antes de pasar a produccion.
- Experimentacion con cuantizacion bfp4: al publicarse un checkpoint `bfp4-packed` (18,57 GB) con medidas de divergencia KL y accuracy en el repo hermano, permite estudiar el impacto de 4 bits sobre el modelo base.
- Generacion de codigo en pipelines internos: con contexto de 4224 tokens y tool calling, encaja en tareas cortas de generacion de codigo y ejecucion de comandos en entornos de desarrollo internos.
- Flujos de razonamiento controlado: activar `enable_thinking` solo en las peticiones que lo requieran evita sobrecoste computacional en las demas, lo que permite mezclar trafico simple y tareas de razonamiento sobre el mismo endpoint.
- Pruebas de despliegue con un solo usuario: dado `max_num_seqs = 1`, el caso realista es prototipado, evaluacion y desarrollo individual, no servicio concurrente.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks academicos (MMLU, HumanEval, GSM8K). Publica latencias y throughput medidos en QuietBox 2 (4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`) y remite a Xylolabs/AREX-2-Tenstorrent-Tensix para divergencia KL y accuracy de respuesta.

| Perfil | ISL | OSL | Usuarios | TTFT | pp | tg | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 507,9 | 1.008,1 | 21,45 | 77,9 | 3,529 | 1 chip bfp4-packed (d4096: 20,99) |
| p300 | 512 | 128 | 1 | 320,0 | 1.599,8 | 31,85 | 143,4 | 4,270 | 2 chips bfp4-packed (d4096: 31,36) |
| p300x2 | 512 | 128 | 1 | 286,8 | 1.785,2 | 45,73 | 264,6 | 5,020 | 4 chips bfp4-packed (d4096: 45,41) |

## Requisitos de hardware

- Acelerador requerido: Tenstorrent Blackhole P150 (1 chip) para el perfil `p150`. No se soportan GPUs NVIDIA/AMD en esta ficha.
- Sistema operativo: Linux x86_64.
- Driver: TT-KMD >= 2.11.
- Perfil `p300` (2 chips) y `p300x2` (4 chips, QuietBox 2): multiplo del throughput (31,85 y 45,73 tok/s frente a 21,45 tok/s).
- Espacio en disco: los pesos `bfp4-packed/` ocupan 18,57 GB, mas `.tt-cache` para kernels compilados.
- Dependencias de ejecucion: `tt-model` (tenstorrent/tt-model-manager), `tensix-runner`, `tensix-kernels`, `ttnn==0.83.0`, SFPI 7.96.0 (provisionado por `install.sh`).
- Consumo: 77,9 W en p150, 143,4 W en p300 y 264,6 W en p300x2, con 180 W TDP por chip en QuietBox 2.
- Concurrencia: solo `max_num_seqs = 1`; no hay batching para multiusuario.
- No cabe en GPU de consumo: no aplica, el despliegue es en tenxtorrent.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Estado |
|---|---|---|---|---|---|
| Xylolabs/AREX-2-tt-model | no disponible | 4224 | 1 chips Blackhole | Apache 2.0 | Descargas: 0, likes: 0 |
| BAAI/AREX-2 (base) | no disponible | no disponible | no especificado | Apache 2.0 | modelo original |
| Xylolabs/AREX-2-Tenstorrent-Tensix | no disponible | no disponible | Blackhole | no disponible | checkpoint bfp4 con informes KL |

No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modo texto unicamente: no hay vision, audio ni multimodalidad.
- Contexto efectivo limitado a 4224 tokens.
- Concurrencia de una sola peticion (`max_num_seqs = 1`), no apto para produccion multiusuario sin replicas.
- Primer arranque lento por compilacion de kernels TT-NN por longitud de prompt en `.tt-cache`.
- El razonamiento esta apagado por defecto; hay que activar `enable_thinking: true` explicitamente.
- Hardware y drivers muy especificos (Blackhole P150, TT-KMD >= 2.11, Linux x86_64); cualquier otro entorno no es soportado.
- Riesgo de alucinacion: no cuantificado en la documentacion.
- Idiomas soportados no documentados; no se garantiza calidad multilingue.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.
- Licencia Apache 2.0 en los scripts; los pesos siguen la licencia de BAAI/AREX-2 (tambien Apache 2.0).
- Cero descargas y cero likes a dia de la ficha: disponibilidad y soporte reducidos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/AREX-2-tt-model
- Modelo base: https://huggingface.co/BAAI/AREX-2
- Pesos bfp4: https://huggingface.co/Xylolabs/AREX-2-Tenstorrent-Tensix
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/arex-2-tt-model/
- tenstorrent/tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio de proyecto: https://github.com/XylolabsInc/tensix-bfp-gptq
