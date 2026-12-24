# Renesas/RWKV-6-Finch-7B-GGUF

## Resumen

RWKV-6-Finch-7B-GGUF es la distribucion en formato GGUF, generada por Renesas, del modelo de lenguaje RWKV/v6-Finch-7B-HF. El repositorio incluye los pesos en FP16, que sirven como punto de partida para generar una variante W8A8 (Q8_0 con escala por fila) mediante el SDK propietario NPX_Toolkit de Renesas. El modelo se ejecuta sobre una instancia de NPU NPX6 integrada en el SoC R-Car X5H, en modo batch 1.

El paquete no es una ejecucion en servidor: esta orientado a desplegar un modelo de 7.635.746.816 parametros en hardware embedded renacuense, con la administracion completa a traves de herramientas compatibles con llama.cpp (llama-cli, llama-server con API compatible con OpenAI y llama-bench). El autor publica las metricas de velocidad obtenidas con el NPU y la divergencia respecto a la referencia CPU en F32.

Su relevancia actual es doble. Por un lado, RWKV-6 es una arquitectura hibrida recurrente de estado historico, alternativa a los transformers clasicos. Por otro lado, Renesas aporta una cuantizacion especifica para NPU (W8A8 en lugar de FP16, que no cabe en memoria NPX) y una medicion reproducible tetoken-a-token a traves de checksums SHA-256 publicados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-6 (modelo base RWKV/v6-Finch-7B-HF) |
| Parametros totales | 7.635.746.816 |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | 4096 tokens (configuracion usada en los comandos del NPX_Toolkit; valor por defecto de la arquitectura: no disponible) |
| Tipos de cuantizacion | FP16 (GGUF), W8A8 / Q8_0 con escala por fila (row-scale) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (FP16 y Q8_0) |
| Tamaño del repositorio | 15.5 GB |
| Hardware objetivo | Renesas R-Car X5H, NPU NPX6 (12 nucleos, 1066 MHz) |
| Memoria NPU requerida | 18432 MB (variable `NPX_MEMORY_MB`) |
| Revision de pesos medida | `befd4bee0ed2b1f9f39b5469c381ba4412ccd9f1` |

## Arquitectura y entrenamiento

RWKV-6 es una arquitectura recurrente híbrida (lineal-attention / matrix-valued state) que no usa el mecanismo de atencion cuadratico de los transformers, lo que la hace adecuada para despliegue en NPUs con memoria restringida. Esta ficha se centra en la conversion a GGUF realizada por Renesas. Renesas no entrena el modelo: la conversión desde los pesos originales de RWKV/v6-Finch-7B-HF se hizo con `convert_hf_to_gguf.py` de llama.cpp sin más cambios que la propia conversión.

Para la NPU no se ofrece FP16. Segun la model card, los pesos en FP16 no caben en la memoria de NPX. La via oficial es construir un GGUF Q8_0 con escala por fila usando `llama-quantize --q8-0-row-scale` y activar la senda W8A8 en tiempo de ejecucion mediante `NPX_W8A8=1`. El repo publica el SHA-256 del fichero W8A8 medicion-verificable (`41f291888fde7774feb102585a36a672c92b8fb88a83556148bc701955c474aa`), pero el fichero no se sirve directamente: debe generarse localmente a partir del FP16.

Una restricción importante es el formato de chat. La model card indica que el chat template guardado en el fichero no encaja con este modelo y recomienda lanzar tanto `llama-cli` como `llama-server` con `--no-jinja`, usando así el formato world / RWKV World ('User: / Assistant:') que llama.cpp implementa de forma nativa. En los comandos de ejemplo tambien aparecen `-fa on -t 4 -nkvo` y `NPX_MEMORY_MB=18432`.

No se han publicado detalles de datos de entrenamiento, uso de RLHF/DPO ni recetas de ajuste en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva en modo batch 1. El pipeline declarado es text-generation y las etiquetas incluyen `conversational`.
- Compatible con el stack llama.cpp: `llama-cli`, `llama-server` (con API compatible con OpenAI), `llama-bench`, `llama-quantize`, `llama-perplexity`.
- Conversacion multi-turno usando el formato world / RWKV World (User:/Assistant:) ev'itando el chat template embebido.
- Contexto de 4096 tokens configurado en los ejemplos (`-c 4096`).
- Ejecucion en NPU a traves del SDK NPX_Toolkit 1.0-rc5 y del driver de NPU cargado en xOS v4.32 sobre R-Car X5H.
- No hay informacion en la model card sobre tool calling, agents, razonamiento multi-paso, vision, audio, "thinking mode" ni idiomas concretos. No se deben asumir esas capacidades.

## Casos de uso

- Asistente de conversacion on-device en el R-Car X5H: el modelo puede atender turnos de hasta 4096 tokens usando `llama-server` con API compatible con OpenAI, sin salir de la NPU local. Es adecuado para entornos embebidos con requisitos de confidencialidad o sin conectividad.
- Automocion y cockpit: integracion en un SoC de automocion con NPU como R-Car X5H para sugerencias o interpretaciones de lenguaje natural en el vehiculo, aprovechando que el modelo ya está validado sobre esa plataforma y ese driver xOS v4.32.
- Generacion asistida de comandos y respuestas en UI de dispositivos de consola: el modelo corre en batch 1 con decodificacion a 5 tok/s, suficiente para respuestas cortas de 1-2 frases percibidas por el usuario. Conviene acotar la longitud maxima de salida.
- Validacion de cuantizacion y reproducion de mediciones: el repositorio permite reproducir exactamente las metricas publicadas usando los comandos de `llama-bench` (pp512 y tg64) y el hash SHA-256 del W8A8. Util como baseline interno de rendimiento.
- Pruebas de integracion y CI sobre hardware Renesas: permite comprobar que el camino `llama-quantize --q8-0-row-scale` + `NPX_W8A8=1` + `-fa on -t 4 -nkvo` funciona contra una revision fija (`befd4bee...`) y pueden automatizarse en pipelines de validacion de firmware.
- Comparacion de calidad de cuantizacion en investigacion: la model card da KL divergencia vs CPU F32 (0.049) y porcentaje de mismo top token (90,3%), utiles para estudiar el efecto de la cuantizacion W8A8 sobre una arquitectura recurrente.
- Evaluacion de arquitecturas no transformer en hardware? Esta es una eleccion sobre todo de investigacion: RWKV-6 permite medir en NPU el rendimiento de un modelo recurrente frente a transformers de similar tamano, lo que puede apoyar decisiones de arquitectura para futuros desarrollos.

## Benchmarks y rendimiento

La model card no reporta MMLU, HumanEval, GSM8K ni benchmarks de calidad de tarea. Los datos publicados son de rendimiento y fidelidad numerica sobre R-Car X5H con una instancia NPX6 (12 nucleos, 1066 MHz, batch 1):

| SDK | Precision | Decode (tok/s) | Prefill, prompt 512 tok (tok/s) | KL divergencia vs CPU F32 | Mismo top token |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | W8A8 | 5.01 | 34.6 | 0.049 | 90.3% |

Notas metodológicas publicadas:

- `llama-bench` pp512 (prefill) y tg64 (decode).
- Con 2048 tokens ya en cache: W8A8 prefill 34.7 tok/s, decode 5.00 tok/s.
- La fidelidad se mide con `llama-perplexity --kl-divergence` contra CPU en F32, con 6 x 256 tokens.
- FP16 no se ofrece en NPU para este modelo porque no cabe en memoria NPX.

Comparacion con modelos similares: no disponible en la informacion proporcionada (la model card remite al Renesas AI Dashboard, que no se ha incluido en los datos disponibles).

## Requisitos de hardware

- Hardware objetivo oficial: Renesas R-Car X5H con NPU NPX6, 12 nucleos a 1066 MHz, una instancia. Contexto y mem: `NPX_MEMORY_MB=18432`.
- Memoria NPX: los pesos FP16 no caben. Variante de despliegue W8A8 a partir de GGUF Q8_0 con escala por fila.
- GPU consumer: no es el objetivo del repositorio. No hay datos publicados para RTX 4090, A100 o H100 en la model card.
- Runtime: NPX_Toolkit 1.0-rc5 (llama.cpp con backend NPU). Incluye `start-llama-cli.sh`, `start-llama-server.sh` y `start-llama-bench.sh`, con `llama-quantize` y `llama-perplexity` en el host.
- Software del board: xOS v4.32, con driver NPU cargado.
- Rendimiento medido (W8A8, batch 1): decode 5.01 tok/s; prefill con prompt de 512 tokens, 34.6 tok/s. Con 2048 tokens en cache, 5.00 tok/s de decode y 34.7 tok/s de prefill.
- Reproducibilidad: SHA-256 del GGUF FP16 `89923113bec7850fcb36ecf9a5467f301491d200890714d5b7686137439107cf`; SHA-256 esperado tras cuantizar Q8_0 row-scale `41f291888fde7774feb102585a36a672c92b8fb88a83556148bc701955c474aa`.
- SDK NPX_Toolkit: `npx-llm-b001-1.0-rc5.tgz`, SHA-256 `f098788c5e6cfa8076497356e06d0c4ed2c8cf7bcec59f427416ca1a096d7d3c`, descargable solo desde el portal seguro de Renesas (myRenesas login).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento en NPX6 |
|---|---|---|---|---|---|
| RWKV-6-Finch-7B-GGUF (este) | 7.635.746.816 | 4096 (config. usada en ejemplos) | Apache 2.0 | Repo HF + portal seguro Renesas | W8A8: 5.01 tok/s decode, 34.6 tok/s prefill pg 512 |
| RWKV/v6-Finch-7B-HF (upstream) | 7.635.746.816 | no disponible en esta ficha | Apache 2.0 | Hugging Face publico | no disponible (pesos HF, no GGUF) |
| Otros modelos GGUF 7B | no disponible | no disponible | no disponible | no disponible | no disponible |

Comparacion con alternativas de la misma categoria: no disponible en la informacion proporcionada. La model card sugiere consultar el Renesas AI Dashboard para comparar con otros modelos, pero no se incluyen sus cifras en los datos de esta ficha.

## Limitaciones y advertencias

- La model card indica que el chat template embebido en el GGUF no encaja con este modelo y que es obligatorio usar `--no-jinja` con `llama-cli` y `llama-server`; de lo contrario, el comportamiento de la conversacion no es el esperado.
- FP16 no es viable en NPU por falta de memoria; es obligatorio cuantizar a W8A8 (Q8_0 row-scale) antes de ejecutar en la NPX6.
- Fidelidad numerica: con W8A8 se publica KL=0.049 y 90,3% de mismo top token contra CPU F32. Es una perdida medible en comparacion con precision completa en CPU; para tareas sensibles a small-deltas conviene validar en el caso de uso.
- Rendimiento bajo: 5 tok/s en decode a batch 1 impide casos de uso de alto throughput. La ventana de contexto practica esta limitada por el coste de prefill (34,6 tok/s) y por la configuracion de `-c 4096`.
- El SDK NPX_Toolkit 1.0-rc5 es una release candidate y se distribuye a traves de portal con login myRenesas; no es un artefacto publico abierto. Construido y probado solo sobre R-Car X5H con xOS v4.32. No se indica soporte otras plataformas ni versiones.
- La licencia Apache 2.0 es la del modelo base y aplica a este repo, segun la model card. La redistribucion del SDK no es posible sin descargarlo del portal, y su acuerdo puede tener condiciones adicionales distintas de Apache 2.0 (no se detalla en la informacion disponible).
- No se ha documentado el idioma soportado ni datos de sesgo, alucinacion o evaluaciones de calidad en la informacion proporcionada.
- Dependencias de hardware y firmware especificas: el driver NPU debe estar cargado y la variable `NPX_MEMORY_MB=18432` y `NPX_W8A8=1` deben configurarse para replicar las cifras. El comando usa `-fa on -t 4 -nkvo 1`, ajustes que conviene respetar si se quiere reproducir la medicion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Renesas/RWKV-6-Finch-7B-GGUF
- Modelo base: https://huggingface.co/RWKV/v6-Finch-7B-HF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Espacio Renesas AI Dashboard (comparativa de modelos): https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal seguro de Renesas (descarga de NPX_Toolkit 1.0-rc5, requiere myRenesas): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Web de Renesas: https://www.renesas.com/en
- Productos de Renesas: https://www.renesas.com/en/products
- Renesas Electronics (Wikipedia): https://en.wikipedia.org/wiki/Renesas_Electronics
