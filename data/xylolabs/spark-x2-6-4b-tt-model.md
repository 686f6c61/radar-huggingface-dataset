# Xylolabs/Spark-X2.6-4B-tt-model

## Resumen

Spark-X2.6-4B-tt-model es un paquete de despliegue (bundle) publicado por Xylolabs que permite ejecutar el modelo de lenguaje base XHToken/Spark-X2.6-4B sobre una tarjeta Tenstorrent Blackhole P150 (un unico chip). No es un modelo nuevo entrenado desde cero: es una adaptacion de inferencia con pesos cuantizados a bfp8 (8,91 GB) que se sirve mediante un servidor HTTP compatible con la API de OpenAI, construido sobre `ttnn==0.83.0` y las herramientas `tensix-runner` y `tensix-kernels`.

Por el nombre del modelo base cabe deducir que se trata de un transformer de aproximadamente 4.000 millones de parametros (dato inferido de la nomenclatura, no publicado en la informacion disponible). El paquete es relevante porque ofrece una via reproducible de ejecutar un modelo de 4B en hardware acelerador distinto de GPU, con un flujo de instalacion gestionado por `tt-model-manager` y un catalogo (`tt-model-catalog`) pensado para agentes de codigo.

El bundle incluye soporte de tool calling, modo de razonamiento opcional (etiquetas think, desactivado por defecto y activable mediante `enable_thinking: true` en el chat template) y un contexto de servicio limitado a 4.224 tokens (`max_model_len = 4224`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (inferida de la nomenclatura del modelo base; no detallada en la informacion disponible) |
| Parametros totales | Aproximadamente 4.000 millones (inferido de "4B" en el identificador; no confirmado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.224 tokens en el servidor (`max_model_len = 4224`) |
| Tipos de cuantizacion | bfp8 (Block Floating Point 8 bits) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (bundle y pesos) |
| Formato de pesos | Pesos bfp8 (8,91 GB) servidos desde el repositorio Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix; no disponible si existe safetensors/GGUF |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base XHToken/Spark-X2.6-4B, ni datos de entrenamiento (numero de tokens, composicion del dataset, RLHF o DPO). Lo que si se documenta es la capa de ejecucion: el modelo se ejecuta en un chip Blackhole P150 con `tensix-runner` y `tensix-kernels` sobre `ttnn==0.83.0`, con pesos cuantizados a bfp8 de 8,91 GB (commit `8766860fe81b`).

Como innovacion tecnica destacada, el paquete compila kernels TT-NN en el primer arranque (el segundo arranque se completo en 48 segundos en 4 nucleos de un Ryzen 9 9950X) y expone un servidor OpenAI-compatible con `max_num_seqs = 1`. El modo de razonamiento esta desactivado por defecto y se activa por peticion mediante `chat_template_kwargs.enable_thinking = true`, lo que implica que el modelo base maneja etiquetas think.

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`).
- Modo de razonamiento opcional con etiquetas think, activable por peticion.
- Soporte de tool calling / function calling, verificable con `tt-model check --tools`.
- Preservacion de tipos de argumento en llamadas a herramientas (corregido en el changelog del 30 de diciembre de 2026).
- Streaming de respuestas, con listas preservadas y cadenas de parada ocultas.
- Razonamiento multi-paso encadenado mediante tool calling, orientado a flujos con agentes.
- Capacidades multilingues: no disponibles.
- Vision, audio o multimodalidad: no disponibles.

## Casos de uso

- Inferencia local en acelerador Tenstorrent: servir un modelo de 4B en una Blackhole P150 sin depender de GPU NVIDIA, utiles para entornos donde el hardware disponible es un QuietBox 2.
- Agente de codigo automatizado: el flujo "Quickstart with agents" permite que un agente de programacion ejecute el modelo con un unico prompt gestionado por `tt-model-manager`, agilizando pruebas locales.
- Asistentes con llamadas a herramientas: el soporte de tool calling con tipos de argumento preservados lo hace aplicable a agentes que consultan APIs y bases de datos en pasos encadenados.
- Prototipos de bajo consumo: el chip consume 63,2 W y 1,307 J/tok en el perfil medido, lo que resulta adecuado para despliegues de borde o laboratorio con limite energetico.
- Evaluacion de modelos base: la puerta OpenAI-compatible permite reutilizar clientes y harnesses existentes (por ejemplo, para comparar resultados frente a otras ejecuciones del mismo modelo base).
- Razonamiento puntual activable: con `enable_thinking` se puede pedir al modelo cadenas de razonamiento para tareas de analisis, manteniendo el modo rapido por defecto para tareas triviales.
- Servicios de un usuario: con `max_num_seqs = 1` y 4.224 tokens de contexto, encaja en entornos de un solo usuario donde no se requiere concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible sobre calidad del modelo (MMLU, HumanEval, GSM8K u otros). Si se publican datos de rendimiento de inferencia en el perfil `p150`:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | Potencia (W) | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| p150 | 512 | 128 | 1 | 125,0 | 4.096,6 | 47,06 | 63,2 | 1,307 |

Nota del autor: el perfil se midio en un QuietBox 2 (4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`); con longitud de entrada 4.096 (`d4096`) la tasa fue de 45,09 tok/s. Los datos de divergencia KL y de precision de respuesta remiten al repositorio Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix.

## Requisitos de hardware

- Hardware objetivo: Linux x86_64 con una Blackhole P150 (un chip), TT-KMD >= 2.11 y `tt-model-manager`.
- VRAM equivalente: los pesos bfp8 ocupan 8,91 GB; la memoria disponible en la P150 debe alojarlos, no se documenta la capacidad exacta de memoria ni el margen libre.
- No cabe en GPU de consumo: la ejecucion es especifica de Tenstorrent; el paquete no dispone de ruta CUDA documentada.
- Despliegue: `tt-model` (`pull`, `serve`, `check`, `stop`), con servidor HTTP OpenAI-compatible; tambien aparece la etiqueta `vllm`, pero no se detalla su uso.
- Compilacion de kernels: el primer arranque compila TT-NN; el segundo tardo 48 s en 4 nucleos de un Ryzen 9 9950X.
- Throughput: 47,06 tok/s de generacion y 4.096,6 tok/s de prefill con ISL 512 y OSL 128 para 1 usuario; TTFT de 125 ms.
- Consumo: 63,2 W y 1,307 J/tok en el perfil medido.
- Concurrencia: `max_num_seqs = 1`, es decir, una peticion simultanea.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para comparar con otros modelos de la misma categoria. Se conocen dos artefactos de la misma familia: el modelo base XHToken/Spark-X2.6-4B y el repositorio de pesos cuantizados Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix.

| Elemento | XHToken/Spark-X2.6-4B | Spark-X2.6-4B-Tenstorrent-Tensix | Spark-X2.6-4B-tt-model |
|---|---|---|---|
| Rol | Modelo base | Pesos bfp8 (8,91 GB) | Bundle de ejecucion |
| Licencia | Apache-2.0 | No disponible | Apache-2.0 |
| Uso | Base | Carga de pesos | Despliegue con `tt-model` |

## Limitaciones y advertencias

- Los pesos son bfp8, una cuantizacion de bloques que puede degradar precision respecto a los pesos originales; no se han publicado cifras de divergencia en esta ficha.
- Contexto limitado a 4.224 tokens en el servidor, lo que restringe tareas de documento largo o conversaciones extensas.
- Concurrencia de una sola peticion (`max_num_seqs = 1`): no sirve para despliegues con carga concurrente.
- Sin datos de idiomas soportados ni de sesgos conocidos; el modelo base no esta documentado en la informacion recibida.
- Riesgo de alucinacion inherente a un modelo de aproximadamente 4B y a su cuantizacion; no hay evaluaciones de fidelidad publicadas.
- Requiere Linux x86_64, Blackhole P150 y TT-KMD >= 2.11: no es portable a GPU ni a otros sistemas.
- "Modo de razonamiento" desactivado por defecto; si se activa, el coste y la longitud de respuesta aumentan sin datos de calidad publicados.
- El proyecto es independiente y no tiene afiliacion ni patrocinio de Tenstorrent Inc.; las marcas de Tenstorrent son de sus propietarios.
- Licencia Apache-2.0 en bundle y pesos: uso comercial permitido con las obligaciones de atribucion y aviso de la licencia.
- El aviso del changelog sugiere que cambios recientes afectan al comportamiento de tool calls y streaming; vuelva a descargar el bundle si se usa la version anterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-tt-model
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Pesos bfp8: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/spark-x2.6-4b-tt-model/
- Repositorio tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
