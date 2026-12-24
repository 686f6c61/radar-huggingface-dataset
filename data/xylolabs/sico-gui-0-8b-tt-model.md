# Xylolabs/Sico-GUI-0.8B-tt-model

## Resumen

Sico-GUI-0.8B-tt-model es un paquete de despliegue preparado por Xylolabs para ejecutar el modelo microsoft/Sico-GUI-0.8B sobre una única unidad Tenstorrent Blackhole P150. El modelo base es un transformer de aproximadamente 0,8 mil millones de parametros, orientado a generacion de texto y entrenado a partir de la familia Qwen3, segun las etiquetas del repositorio. Este bundle no contiene un modelo nuevo: adapta los pesos a un formato bfp8 optimizado para el tensor de Nucleos Tensix de Blackhole y los sirve mediante un servidor HTTP compatible con OpenAI montado sobre ttnn 0.83.0, tensix-runner y tensix-kernels.

La relevancia de esta publicacion radica en que permite validar cargas de modelos ligeros en aceleradores RISC-V con matriz Tensix sin GPU dedicada, con un script de instalacion reproducible, comandos de gestion (`tt-model pull`, `serve`, `check`, `stop`) y una carga de pesos de 1,73 GB en un unico chip. El enfasis del proyecto es la portabilidad de infraestructura de inferencia, no el rendimiento puro frente a GPU.

La ficha se basa unicamente en la informacion publicada en el repositorio y en su model card. Dado que el bundle es muy reciente y no hay resultados de benchmarks ni datos completos de entrenamiento del modelo base en la informacion disponible, las secciones correspondientes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (el modelo base Qwen3, segun las etiquetas del repositorio) |
| Parametros totales | 0,8B (segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4224 tokens en el servidor HTTP (`max_model_len = 4224`) |
| Tipos de cuantizacion | bfp8 (formatos de bloque Tenstorrent, 1,73 GB de pesos) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos); scripts y manifiesto del bundle en Apache-2.0 |
| Formato de pesos | Formato nativo de Tenstorrent (`bfp8/`), gestionado por tt-model-manager; no es safetensors ni GGUF |
| Modelo base | microsoft/Sico-GUI-0.8B |
| Hardware objetivo | 1 chip Tenstorrent Blackhole P150 |
| Runtime de inferencia | ttnn 0.83.0, OpenAI-compatible HTTP server, tensix-runner, tensix-kernels |
| Version de pesos referenciada | Xylolabs/Sico-GUI-0.8B-Tenstorrent-Tensix (commit f21bf5d3c521) |

## Arquitectura y entrenamiento

El modelo base, microsoft/Sico-GUI-0.8B, es un transformer de aproximadamente 0,8B parametros encuadrado en la familia Qwen3, segun la etiqueta `qwen3` de este repositorio. En el bundle no se publica informacion sobre tokens de entrenamiento, composicion del dataset, uso de RLHF, DPO u otro procedimiento de ajuste. Tampoco se describen innovaciones tecnicas propias del entrenamiento del modelo.

La aportacion de Xylolabs consiste en la cadena de compilacion y ejecucion para Tenstorrent: los pesos se convierten a bfp8 para los Nucleos Tensix y se sirven con tensix-kernels y tensix-runner sobre ttnn 0.83.0. El bundle compila kernels TT-NN por longitud de prompt en `.tt-cache` en el primer arranque, por lo que la primera peticion de una longitud nueva es mas lenta. La instalacion fija commits de los repositorios de Xylolabs y requiere Linux x86_64, TT-KMD >= 2.11 y un chip Blackhole P150; `install.sh` aprovisiona SFPI 7.96.0 en el entorno virtual del bundle si es necesario.

## Capacidades

- Generacion de texto autoregresiva mediante endpoint HTTP compatible con OpenAI.
- Interfaz de herramientas: el comando `tt-model check --tools` indica soporte de function calling en el servidor.
- Gestion local del modelo con `tt-model pull`, `serve`, `check` y `stop`.
- Despliegue en un unico Blackhole P150 sin GPU.
- Capacidades de vision y audio del modelo base no disponibles en esta ruta de servicio: la model card indica explicitamente que es un bundle solo de texto y que las entradas de imagen y audio no se enrutan por el endpoint HTTP.
- Multilingue: no disponible; no se enumeran idiomas soportados.

## Casos de uso

- Asistente de texto en entornos sin GPU: el bundle sirve un modelo de 0,8B sobre un Blackhole P150 con un endpoint compatible con OpenAI, lo que permite integrar clientes existentes (por ejemplo, bibliotecas que hablan con `/v1/chat/completions`) sin portar codigo.
- Pruebas de function calling en pipelines de IA: el comando `tt-model check --tools` valida el modulo de herramientas del servidor, util para CI que comprueba que las llamadas a herramientas se interpretan correctamente en el hardware antes de desplegar en produccion.
- Evaluacion de alternativas a GPU en prototipos de investigacion: con una latencia por token de 0,260 J/tok y un throughput de 187,41 tokens/s (perfil p150, ISL 512, OSL 128, 1 usuario), encaja en estudios de eficiencia energetica de inferencia sobre hardware RISC-V.
- Generacion de codigo y asistencia interactiva de baja concurrencia: con `max_num_seqs = 1`, el servidor esta pensado para un usuario simultaneo, adecuado para escritorios de desarrollo individuales, REPL o herramientas de autocompletado que toleren la cola de una sola peticion.
- Clasificacion, resumen y extraccion de entidades sobre textos de hasta ~4.000 tokens: la ventana efectiva de 4224 tokens lo hace usable en tareas de procesamiento de documentos cortos, siempre evaluando primero la calidad del modelo base.
- Despliegue en local para desarrollo de agentes de un solo hilo: un agente que ejecuta pasos secuenciales con herramientas encaja con la restriccion de un solo hueco de secuencia del servidor.
- Banco de pruebas para el ecosistema Tenstorrent: integrar `tt-model` y tensix-runner en un flujo reproducible (SFPI 7.96.0, ttnn 0.83.0) sirve para validar actualizaciones de ttnn o de kernels antes de invertir en modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se publican metricas tecnicas de inferencia en la model card:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (t/s) | tg (t/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 57,6 | 8.889,2 | 187,41 | 52,9 | 0,260 | 1-chip bfp8 (d4096: 179,42 tg) |

Estas cifras se midieron en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0). Para divergencia KL y precision de comprobacion de respuestas, la model card remite al repositorio Xylolabs/Sico-GUI-0.8B-Tenstorrent-Tensix.

## Requisitos de hardware

- Hardware obligatorio: un chip Tenstorrent Blackhole P150, Linux x86_64 y TT-KMD >= 2.11.
- VRAM: no aplica, no hay GPU en la ruta de inferencia. La memoria del chip Blackhole es el recurso relevante; los pesos bfp8 ocupan 1,73 GB.
- GPU recomendadas: no aplica; el bundle esta diseccionado para Blackhole. No se documenta ruta de ejecucion en A100, H100, RTX 4090 ni otras GPU.
- Consumo medido: 52,9 W en el perfil p150 de la tabla de rendimiento; la plataforma de medida fue una QuietBox 2 con 180 W TDP.
- Despliegue: `tt-model pull Xylolabs/Sico-GUI-0.8B-tt-model --with-weights` y `tt-model serve Xylolabs/Sico-GUI-0.8B-tt-model --port 20000`; servidor HTTP OpenAI-compatible sobre ttnn 0.83.0 con tensix-runner y tensix-kernels.
- Latencia y throughput: TTFT de 57,6 ms, 8.889,2 tokens/s en prefill y 187,41 tokens/s en generacion con ISL 512 y OSL 128 para un usuario.
- Primer arranque: compila kernels TT-NN por longitud de prompt en `.tt-cache`, de modo que la primera peticion de cada longitud es mas lenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto efectivo | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-0.8B-tt-model | 0,8B | 4224 tokens (limite del servidor) | 1x Blackhole P150 | MIT (pesos), Apache-2.0 (scripts) | Hugging Face, via tt-model-manager |
| microsoft/Sico-GUI-0.8B | 0,8B | no disponible en esta ficha | GPU generica o CPU (ruta estandar) | MIT | Hugging Face |
| Xylolabs/Sico-GUI-0.8B-Tenstorrent-Tensix | 0,8B | no disponible | Blackhole | MIT / Apache-2.0 | Hugging Face |
| Otros Qwen3-0.6B/0.8B en GGUF | 0,6B-0,8B | segun configuracion | CPU y GPU consumer | Apache-2.0 o MIT segun variante | Hugging Face |

Rendimiento comparativo detallado: no disponible. No se han publicado resultados de benchmarks de calidad del modelo base en la informacion disponible, solo la tabla de inferencia de este bundle.

## Limitaciones y advertencias

- Servidor de una sola peticion: `max_num_seqs = 1`; no hay batching concurrente y cualquier segundo cliente espera o es rechazado segun el servidor.
- Ventana de contexto reducida en servicio: `max_model_len = 4224` tokens, inferior a la del modelo base si este la soporta completa.
- Solo texto: las entradas de imagen y audio no se enrutan por el endpoint HTTP, aunque el modelo base las acepte.
- Arranque con coste: compilacion de kernels TT-NN por longitud de prompt en `.tt-cache`; requiere tiempo y espacio en disco en el primer uso de cada longitud.
- Hardware y sistema restringidos: Linux x86_64, Blackhole P150 y TT-KMD >= 2.11; no se soporta ninguna otra plataforma de aceleracion en este bundle.
- Riesgo de alucinacion: no se publican evaluaciones de precision o KL divergence en esta model card; la remision al repositorio de pesos no se ha podido verificar aqui, por lo que conviene evaluar el modelo base antes de produccion.
- Sesgos: no disponible; no se documenta analisis de sesgos ni composicion de datos de entrenamiento del modelo base.
- Idioma: no se enumeran idiomas soportados; no asumir cobertura multilingue sin evaluacion previa.
- Licencia: los pesos siguen MIT, los scripts y el manifiesto Apache-2.0. Como proyecto comunitario no esta afiliado a Tenstorrent Inc.; los nombres Tenstorrent, Tensix, Blackhole y Wormhole son marcas de dicha empresa.
- Madurez: repositorio creado el 20 de diciembre de 2026 con 0 descargas y 0 likes en el momento de la consulta; tratar como hardware-bringup experimental.

## Enlaces

- Repositorio Hugging Face del bundle: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-tt-model
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Pesos bfp8 para Tenstorrent: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (activos del proyecto): https://github.com/XylolabsInc/tensix-bfp-gptq
