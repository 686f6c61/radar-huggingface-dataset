# Xylolabs/gpt-oss-20b-tt-model

## Resumen

`gpt-oss-20b-tt-model` es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo `openai/gpt-oss-20b` sobre hardware Tenstorrent Blackhole (chips P150 y P300) mediante el stack `tt-model` de Tenstorrent y los kernels propios de Xylolabs (`tensix-runner` y `tensix-kernels`). No es un modelo entrenado desde cero, sino una cuantizacion y empaquetado del MoE de OpenAI para aceleradores Tensix, con pesos en formato bfp4-packed y bfp8-packed.

El paquete incluye un servidor HTTP compatible con la API de OpenAI montado sobre `ttnn==0.83.0`, de modo que puede consumirse con clientes estándar y con soporte de tool calling. El modelo base es un transformer de mezcla de expertos de 20 000 millones de parametros totales, de los cuales solo una fraccion se activa por token, orientado a generacion de texto y razonamiento.

Su relevancia radica en que abre la ejecucion de modelos de la familia gpt-oss en aceleradores de bajo consumo (125 W TDP por chip en TT-QuietBox 2) con tasas de decodificacion de 123-156 tokens por segundo en batch 1, fuera del ecosistema GPU habitual. La informacion disponible no detalla la arquitectura interna ni la composicion del dataset de entrenamiento del modelo base mas alla de lo que indica la model card del paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), segun tags del repositorio; detalles internos no disponibles |
| Parametros totales | 20 000 millones (heredados de `openai/gpt-oss-20b`; desglose no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 4 352 tokens en el perfil por defecto `p150` con cuantizacion bfp4-packed; en configuraciones de 2 chips o bfp8 no se indica un valor distinto |
| Tipos de cuantizacion | bfp4-packed y bfp8-packed (formatos de bloque de Tenstorrent) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y servidor; pesos bajo la licencia upstream apache-2.0) |
| Formato de pesos | Pesos Tenstorrent/Tensix (empaquetado propietario); no se ofrecen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es `openai/gpt-oss-20b`, un transformer de mezcla de expertos. Este repositorio no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos pertenecen a la model card del modelo base y no aparecen en la informacion disponible.

La contribucion tecnica de este paquete es la adaptacion del modelo a aceleradores Tensix: los pesos se repackean en formatos bfp4-packed y bfp8-packed, los kernels de atencion y computacion se compilan con TT-NN (`ttnn==0.83.0`), y la inferencia se sirve mediante `tensix-runner`, que expone un endpoint HTTP compatible con OpenAI. Se soporta paralelismo de tensor (TP2) repartiendo el modelo entre dos chips P300. La decodificacion se realiza con grafo trazado y el modo de muestreo por defecto es greedy. En el primer arranque el sistema repackea los expertos y compila los kernels TT-NN, proceso que tarda hasta 25 minutos en cuatro nucleos de un Ryzen 9 9950X; los arranques posteriores tardan 48 segundos.

## Capacidades

- Generacion de texto autoregresiva con el pipeline `text-generation`.
- Razonamiento y generacion de codigo heredados del modelo base `openai/gpt-oss-20b`; no se describen capacidades adicionales en este repositorio.
- Soporte de tool calling: la guia de inicio incluye una comprobacion explicita (`tt-model check --tools`).
- Servidor HTTP compatible con OpenAI, consumible por clientes y agentes de codigo estandar.
- Modo de agentes: la model card recomienda lanzar un agente de codigo con un prompt de instalacion y arranque.
- Inferencia en una sola peticion (`max_num_seqs: 1`); las peticiones concurrentes se encolan.
- Muestreo greedy en dispositivo; cualquier parametro de muestreo adicional se degrada a greedy.
- Capacidades multilingues: no disponibles (no constan idiomas soportados).

## Casos de uso

- Prototipado de agentes de codigo sobre hardware Tenstorrent: el servidor compatible con OpenAI y el soporte de tool calling permiten conectar un agente existente (por ejemplo, un cliente que use la API de chat) sin modificar el cliente, ejecutando el modelo en un chip P150 o en dos chips P300.
- Inferencia de bajo consumo en entornos con restriccion energetica: con 59,5 W en el perfil p150 y 110,2 W en p300 frente a 123-152 tokens por segundo en decodificacion, es adecuado para despliegues en los que el presupuesto electrico es la restriccion principal.
- Generacion de codigo en lotes secuenciales: para pipelines de documentacion, resumen o autocompletado donde las peticiones llegan de una en una, la cola de `max_num_seqs: 1` no penaliza y el throughput de 123-156 tokens por segundo sostiene una generacion interactiva y productiva en una sola maquina.
- Evaluaciones y benchmarks internos de modelos gpt-oss en silicio Tensix: el paquete fija versiones de kernels y `ttnn`, lo que permite reproducir mediciones de TTFT y throughput en condiciones controladas.
- Sustitucion de endpoint local en desarrollo: al exponer la misma interfaz que OpenAI, sirve como backend local para pruebas de integracion de aplicaciones que ya hablan con la API de chat, sin coste de API externa.
- Demostraciones de tool calling en entornos educativos o de investigacion con presupuesto reducido: la comprobacion `tt-model check --tools` permite verificar el funcionamiento de function calling con un solo comando.
- Recuperacion de contexto corto en asistentes internos: con 4 352 tokens de contexto efectivo en el perfil por defecto, es util para tareas como resumen de documentos breves, clasificacion, reformulacion o respuestas sobre fragmentos de hasta unos pocos miles de tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Si se publican metricas de rendimiento de inferencia sobre Blackhole:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | Prefill (pp) | Decode (tg) | Potencia (W) | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| p150 | 512 | 128 | 1 | 709,4 | 721,8 | 123,38 | 59,5 | 0,470 |
| p300 | 512 | 128 | 1 | 445,4 | 1 149,7 | 151,60 | 110,2 | 0,705 |
| p300 (bfp8) | 512 | 128 | 1 | 480,5 | 1 065,6 | 125,66 | 105,1 | 0,860 |

Mediciones con Blackhole p300c (TT-QuietBox 2, 125 W TDP por chip), batch 1, decodificacion trazada sin MTP, `ttnn==0.83.0` y hwmon a 4 Hz. En tg512 el perfil p150 alcanza 126,55 tokens por segundo y p300 156,27; en decodificacion con 4 096 tokens de contexto son 118,86 y 144,76 respectivamente (bfp8: 115,11).

## Requisitos de hardware

- Hardware obligatorio: chip Tenstorrent Blackhole. Un chip P150 como minimo; dos chips P300 (TP2) para el perfil de mayor rendimiento. TT-QuietBox 2 (p300c, 125 W TDP por chip) es el sistema de referencia.
- Entorno: Linux x86_64, TT-KMD >= 2.11 y el gestor `tt-model` de Tenstorrent.
- VRAM/OCI: no se indica memoria de dispositivo en la informacion disponible; el perfil por defecto bfp4-packed en un chip limita el contexto a 4 352 tokens.
- No cabe en GPU consumer convencional: es un paquete especifico para Tenstorrent y no distribuye pesos en safetensors ni GGUF para CUDA.
- Opciones de despliegue: `tt-model pull` + `tt-model serve` (puerto 20000 por defecto), servidor HTTP compatible con OpenAI montado sobre `ttnn`. No se documentan vLLM, llama.cpp, Ollama ni TGI, aunque la etiqueta `vllm` aparece en el repositorio sin uso descrito en la model card.
- Arranque: primera ejecucion de hasta 25 minutos (repackeo de expertos y compilacion de kernels TT-NN) en cuatro nucleos de Ryzen 9 9950X; 48 segundos en arranques posteriores.
- Latencia y throughput: TTFT de 709,4 ms en p150 y 445,4 ms en p300 (ISL 512); 123-156 tokens por segundo en decodificacion para un usuario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gpt-oss-20b-tt-model | 20 000 millones (MoE) | 4 352 tokens en p150 | 123-156 tok/s en Blackhole | Apache-2.0 | Hugging Face + `tt-model` |
| openai/gpt-oss-20b | 20 000 millones (MoE) | no disponible en esta informacion | no disponible | Apache-2.0 | Hugging Face (modelo base) |
| Xylolabs/gpt-oss-20b-Tenstorrent-Tensix | Pesos del mismo modelo en formato Tensix | no disponible | no disponible | Apache-2.0 | Hugging Face (pesos referenciados) |

No se dispone de datos de comparativos con otras cuantizaciones del mismo modelo base (por ejemplo, formatos GGUF o cuantizaciones CUDA) ni de benchmarks de calidad que permitan comparar el rendimiento efectivo tras la cuantizacion bfp4-packed.

## Limitaciones y advertencias

- Concurrencia limitada: `max_num_seqs: 1`; las peticiones concurrentes se encolan, por lo que no es adecuado para cargas con muchos usuarios simultaneos.
- Muestreo restringido: la decodificacion es greedy en dispositivo y los parametros de muestreo (temperatura, top-p) se ignoran y derivan a greedy, lo que reduce la diversidad y puede afectar a tareas creativas.
- Contexto reducido en el perfil por defecto: 4 352 tokens en p150 con bfp4-packed, suficiente para tareas cortas pero muy limitado para documentos largos o conversaciones extensas.
- Dependencia de hardware propietario: requiere Blackhole P150 o P300, TT-KMD >= 2.11 y `tt-model`; no es ejecutable en GPU convencionales.
- Riesgo de alucinacion: inherente al modelo base `gpt-oss-20b`; la cuantizacion bfp4-packed puede degradar la fidelidad numerica de los pesos de los expertos en comparacion con precision superior.
- Tiempos de arranque largos en la primera ejecucion (hasta 25 minutos) por el repackeo de expertos y la compilacion de kernels TT-NN.
- Calidad de la cuantizacion no evaluada: no se publican resultados de benchmarks que cuantifiquen la perdida de calidad de bfp4-packed frente al modelo original.
- Idiomas soportados no documentados en esta model card; deben consultarse en la ficha del modelo base.
- Licencia: scripts y servidor bajo Apache-2.0 y pesos bajo la licencia upstream apache-2.0; aunque permite uso comercial, conviene verificar las condiciones de la model card de `openai/gpt-oss-20b`.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Dependencia de versiones fijadas: los commits de `tensix-runner` y `tensix-kernels` estan anclados en `install.sh` y `ttnn==0.83.0`; actualizaciones del stack pueden requerir recompilacion y revalidacion.
- Repositorio con muy baja adopcion (99 descargas, 0 likes) en el momento de la consulta, lo que implica soporte limitado y poca validacion comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-tt-model
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Pesos Tenstorrent/Tensix: https://huggingface.co/Xylolabs/gpt-oss-20b-Tenstorrent-Tensix
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/gpt-oss-20b-tt-model/
- Tenstorrent tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq (recursos de marca): https://github.com/XylolabsInc/tensix-bfp-gptq
