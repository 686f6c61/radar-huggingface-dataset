# Xylolabs/granite-4.2-8b-tt-model

## Resumen

`Xylolabs/granite-4.2-8b-tt-model` es un paquete de despliegue (bundle) publicado por Xylolabs que permite ejecutar el modelo `ibm-granite/granite-4.2-8b` de IBM sobre aceleradores Tenstorrent Blackhole, en concreto sobre una tarjeta `P150` de un solo chip. No se trata de un modelo entrenado desde cero, sino de una adaptacion de inferencia: los pesos del modelo base se cargan en formato `bfp8-packed` desde el repositorio `Xylolabs/granite-4.2-8b-Tenstorrent-Tensix` y se sirven mediante el stack TT-NN (`ttnn==0.83.0`) con un servidor HTTP compatible con la API de OpenAI.

El modelo base es un transformer de 8.000 millones de parametros con licencia Apache-2.0 orientado a generacion de texto, con soporte de tool calling y un modo de razonamiento opcional (etiquetas think) que viene desactivado por defecto. La relevancia de este paquete es que traslada un modelo abierto de tamano medio a hardware no NVIDIA, proporcionando una ruta reproducible de despliegue en `QuietBox 2` y Blackhole `P150` con medidas de rendimiento publicadas (TTFT de 117,7 ms, 28 tokens/s y 69,7 W en un chip a ISL 512 / OSL 128).

El bundle incluye scripts y manifiesto bajo Apache-2.0, y el proyecto se declara independiente de Tenstorrent Inc. La fecha de actualizacion del repositorio es el 29 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base IBM Granite 4.2); detalle de capas no disponible |
| Parametros totales | 8.000 millones (segun nombre del modelo base `granite-4.2-8b`) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | Contexto del modelo base no disponible; el servidor limita `max_model_len = 4224` |
| Tipos de cuantizacion | `bfp8-packed` (Block Floating Point 8 bits para Tensix) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (scripts del bundle y pesos del modelo base) |
| Formato de pesos | `bfp8-packed/` (10,12 GB), cargados desde `Xylolabs/granite-4.2-8b-Tenstorrent-Tensix` (commit `6eb00f978d72`) |

## Arquitectura y entrenamiento

El modelo subyacente es `ibm-granite/granite-4.2-8b`, un transformer de 8.000 millones de parametros con licencia Apache-2.0. La model card de este bundle no detalla la arquitectura interna, los datos de entrenamiento ni si hubo fases de RLHF o DPO; esa informacion pertenece al modelo base y no se reproduce aqui. Lo que si documenta el bundle es la transformacion para hardware Tenstorrent: los pesos se almacenan en `bfp8-packed`, un formato de punto flotante en bloque pensado para los nucleos Tensix de Blackhole, y la inferencia se ejecuta mediante la ruta estandar TT-NN (`ttnn==0.83.0`).

El paquete se ejecuta con `tensix-runner` (de Xylolabs) sobre `tt-model-manager`, y expone un servidor HTTP compatible con OpenAI con `max_num_seqs = 1` y `max_model_len = 4224`. En el primer arranque, TT-NN compila kernels especificos por longitud de prompt en un directorio `.tt-cache`, lo que introduce un coste de compilacion inicial. El modo de razonamiento (etiquetas think) esta desactivado por defecto y se activa por peticion con `chat_template_kwargs.enable_thinking = true`. Se han publicado medidas de divergencia KL y precision de "answer-check" en el repositorio de pesos, aunque sus valores no se incluyen en esta ficha.

## Capacidades

- Generacion de texto autoregresiva sobre el modelo base IBM Granite 4.2 8B.
- Tool calling / function calling, con comprobacion dedicada (`tt-model check --tools`); el changelog del 30-12-2026 indica que las llamadas a herramientas conservan los tipos de argumento.
- Streaming con soporte de listas y ocultacion de cadenas de parada (segun changelog).
- Modo de razonamiento opcional mediante etiquetas think, activable por peticion.
- Servidor HTTP compatible con la API de OpenAI, apto para integrarse con clientes y agentes que hablen ese protocolo.
- Capacidades de codigo, matematicas o multilingues del modelo base: no verificadas de forma independiente en esta informacion.
- Vision y audio: no disponibles (el pipeline es `text-generation`).

## Casos de uso

- Despliegue de un asistente de texto en servidor propio sobre hardware Tenstorrent: el bundle arranca un servidor OpenAI-compatible en el puerto 20000, por lo que cualquier cliente que use el esquema `chat/completions` puede consumirlo sin adaptar codigo.
- Integracion con agentes de programacion: la model card propone un flujo donde un agente descarga y ejecuta el bundle; el soporte de tool calling permite que el modelo invoque funciones definidas por el desarrollador.
- Automatizacion de tareas con llamadas a herramientas en un bucle controlado: con `max_num_seqs = 1` el servidor serializa peticiones y encaja bien en entornos de un solo usuario o validacion de flujos, no en alta concurrencia.
- Evaluacion comparativa de hardware alternativo: la tabla de rendimiento permite medir TTFT (117,7 ms en P150), tokens/s (28,00) y consumo (69,7 W) frente a despliegues en GPU y contrastar en una QuietBox 2 con cuatro chips p300c.
- Prototipado de razonamiento paso a paso: activando las etiquetas think por peticion se puede obtener una traza intermedia para tareas analiticas, sin modificar el servidor.
- Validacion de cuantizacion en punto flotante de bloque: util para ingenieros que quieran comparar la salida del modelo `bfp8-packed` con la del modelo base mediante las metricas KL y answer-check publicadas en el repositorio de pesos.
- Entorno de investigacion acotado a 4.224 tokens: adecuado para resumenes de documentos cortos o clasificacion textual dentro de ese limite.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si hay medidas de throughput y latencia de la inferencia:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | Potencia (W) | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 117,7 | 4.348,2 | 28,00 | 69,7 | 2,497 | 1 chip bfp8-packed (d4096: 26,38) |
| p300 | 512 | 128 | 1 | 94,6 | 5.411,9 | 30,92 | 101,4 | 3,309 | 2 chips bfp8-packed (d4096: 28,82) |
| p300x2 | 512 | 128 | 1 | 95,6 | 5.357,1 | 34,31 | 180,9 | 5,307 | 4 chips bfp8-packed (d4096: 31,75) |

Medidas tomadas en QuietBox 2 (4x Blackhole `p300c`, TDP 180 W, `ttnn==0.83.0`). Las cifras entre parentesis corresponden a ejecuciones con longitud de decodificacion 4.096 tokens segun la propia tabla.

## Requisitos de hardware

- Acelerador: Blackhole `P150` (1 chip) como minimo; tambien perfiles `p300` (2 chips) y `p300x2` (4 chips) en QuietBox 2.
- Sistema: Linux x86_64 y driver TT-KMD >= 2.11.
- Software: `tt-model` (tenstorrent/tt-model-manager), `tensix-runner`, `ttnn==0.83.0`; el bundle instala SFPI 7.96.0 en el venv si es necesario.
- Almacenamiento: los pesos `bfp8-packed/` ocupan 10,12 GB; se anade el espacio de `.tt-cache` para kernels compilados TT-NN por longitud de prompt.
- VRAM: no aplica en sentido clasico; el modelo se ejecuta en memoria de los Tensix del chip Blackhole, no se aporta cifra de memoria usada.
- GPU consumer NVIDIA: no aplica, el bundle es especifico de Tenstorrent Blackhole y no se documenta ruta de ejecucion en CUDA.
- Opciones de despliegue: `tt-model pull` / `tt-model serve` con servidor HTTP compatible con OpenAI en el puerto 20000; `max_num_seqs = 1` y `max_model_len = 4224`.
- Latencia y throughput: ver tabla de benchmarks; TTFT de 117,7 ms y 28 tokens/s en P150 a ISL 512 / OSL 128; 2.497 J/tok.

## Comparativa con modelos similares

No hay datos comparativos de rendimiento de calidad en la informacion disponible. Comparativa estructural segun los datos de que disponemos:

| Aspecto | granite-4.2-8b-tt-model | ibm-granite/granite-4.2-8b | Xylolabs/granite-4.2-8b-Tenstorrent-Tensix |
|---|---|---|---|
| Funcion | Bundle de despliegue en Blackhole | Modelo base | Repositorio de pesos cuantizados |
| Parametros | 8.000 millones | 8.000 millones | 8.000 millones |
| Formato de pesos | Manifiesto y scripts; carga `bfp8-packed/` | Formato del modelo base, no disponible | `bfp8-packed/` (10,12 GB) |
| Contexto | Limitado a 4.224 tokens por el servidor | No disponible | No disponible |
| Licencia | Apache-2.0 (bundle y pesos) | Apache-2.0 | Apache-2.0 |
| Hardware objetivo | Tenstorrent Blackhole P150 / QuietBox 2 | Multiplataforma (no detallado) | Tenstorrent Blackhole |

## Limitaciones y advertencias

- Es un bundle de despliegue, no un modelo nuevo: la calidad de salida, los sesgos y la tendencia a la alucinacion son los del modelo base, cuyas evaluaciones no se incluyen.
- Contexto efectivo limitado a 4.224 tokens por `max_model_len`, lo que descarta usos que dependan de ventanas mayores del modelo base.
- Servidor con `max_num_seqs = 1`: las peticiones se atienden en serie, sin batching concurrente; el throughput es el de un unico usuario.
- El primer arranque compila kernels TT-NN y puede tardar; despues, la cache `.tt-cache` debe persistirse para evitar recompilaciones.
- Dependencias de version estricta: TT-KMD >= 2.11, `ttnn==0.83.0` y, si falta, SFPI 7.96.0; versiones distintas no estan validadas.
- Hardware propietario Tenstorrent Blackhole; el proyecto se declara independiente y no afiliado ni respaldado por Tenstorrent Inc., aunque utilice sus marcas.
- Idiomas soportados no documentados en la ficha; no es posible garantizar cobertura de castellano sin comprobacion propia.
- El modo de razonamiento esta desactivado por defecto; activarlo cambia el perfil de latencia.
- No se publican metricas de calidad ni estudios de sesgo en esta informacion.
- La licencia Apache-2.0 cubre scripts y pesos, pero debe respetarse el NOTICE y las condiciones del modelo base.

## Enlaces

- Repositorio del bundle en Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-tt-model
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Pesos cuantizados: https://huggingface.co/Xylolabs/granite-4.2-8b-Tenstorrent-Tensix
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/granite-4.2-8b-tt-model/
- Gestor de modelos de Tenstorrent: https://github.com/tenstorrent/tt-model-manager
- Runner de Xylolabs: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion bfp/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Assets de marca usados en la model card: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
