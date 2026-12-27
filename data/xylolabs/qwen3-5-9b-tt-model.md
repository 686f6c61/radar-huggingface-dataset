# Xylolabs/Qwen3.5-9B-tt-model

## Resumen

Xylolabs/Qwen3.5-9B-tt-model es un paquete de despliegue (bundle) publicado por Xylolabs que permite ejecutar el modelo Qwen/Qwen3.5-9B sobre hardware Tenstorrent Blackhole, concretamente en una chip P150. No se trata de un modelo entrenado desde cero: es un wrapper de servicio que combina los pesos cuantizados del modelo base (alojados en Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix, formato bfp8-packed, 12,83 GB) con el servidor HTTP compatible con la API de OpenAI de tensix-runner y tensix-kernels sobre ttnn 0.83.0.

El objetivo es llevar un transformer de 9.000 millones de parametros a aceleradores Tenstorrent con cuantizacion de bloque BFP8 y un flujo de gestion declarativo mediante tt-model-manager (pull, serve, check, stop), lo que reduce la friccion de despliegue en entornos Blackhole. Es relevante porque demuestra una ruta de inferencia alternativa a GPU NVIDIA/AMD para modelos Qwen3.5, con metricas publicadas de TTFT, throughput de prefill y decode, y consumo energetico medido sobre TT-QuietBox 2.

Sus limitaciones de servicio son explicitas: solo texto, un unico usuario concurrente (max_num_seqs: 1) y una ventana por defecto de 4.224 tokens, lejos de las ventanas largas habituales en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-9B; el bundle no detalla la arquitectura interna) |
| Parametros totales | 9.000 millones (segun el nombre del modelo base, Qwen3.5-9B) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.224 tokens por defecto en este bundle |
| Tipos de cuantizacion | BFP8 con empaquetado (bfp8-packed), orientado a Tensix |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts del bundle y servidor: Copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc.; pesos con licencia upstream apache-2.0) |
| Formato de pesos | bfp8-packed en Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix (12,83 GB, revision b9e46e40916e); no se distribuyen safetensors ni GGUF en este bundle |

## Arquitectura y entrenamiento

El bundle no entrena un modelo nuevo: adapta Qwen/Qwen3.5-9B para ejecucion en chip Tenstorrent Blackhole. La pila de inferencia es tensix-runner mas tensix-kernels, con commits fijados en install.sh, sobre ttnn 0.83.0, exponiendo un servidor HTTP compatible con la API de OpenAI. Los pesos se cargan desde el repositorio Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix en formato bfp8-packed (12,83 GB), una cuantizacion de bloque de 8 bits con exponente compartido disenada para el flujo de datos de los nucleos Tensix.

No se publican en la informacion disponible datos de entrenamiento: numero de tokens, composicion del dataset, si hubo RLHF o DPO, ni innovaciones del modelo base. El bundle si incorpora configuracion de inferencia: modo de pensamiento desactivado por defecto y activable mediante el parametro chat_template_kwargs con enable_thinking en true, y una plantilla de chat propia para integrar resultados de herramientas en el formato del modelo.

## Capacidades

- Generacion de texto en modo conversacional a traves de servidor HTTP compatible con OpenAI.
- Modo de razonamiento (thinking) opcional: desactivado por defecto, se activa por peticion con chat_template_kwargs {"enable_thinking": true}.
- Soporte de tool calling: el bundle incluye comprobacion --tools y, segun el changelog del 2026-12-27, devuelve los resultados de herramientas en el formato del propio modelo y conserva las etiquetas de herramienta en las respuestas.
- Inferencia multi-turno mediante plantilla de chat del modelo.
- No se documentan capacidades de vision ni audio en este bundle: el servicio es solo texto y las entradas de imagen o audio no se enrutan por el endpoint HTTP.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de agentes: no se describen explicitamente en la model card, aunque la presencia de tool calling permite integracion basica en flujos con herramientas.

## Casos de uso

- Servicio de chat local sobre Blackhole P150: un solo usuario concurrente con 4.224 tokens de contexto encaja en estaciones de trabajo con una chip Tenstorrent, ofreciendo un endpoint compatible con OpenAI para clientes existentes.
- Prototipado de agentes con herramientas en hardware no NVIDIA: el soporte de tool calling y la comprobacion `tt-model check --tools` permiten validar ciclos de llamada a funcion antes de pasar a produccion en GPU.
- Evaluacion de coste energetico por token: el bundle publica J/tok (1,625 en P150, 1,910 en p300, 2,289 en p300x2), util para comparar eficiencia con alternativas GPU en despliegues de borde.
- Generacion de codigo asistida en entornos aislados: al ejecutarse en Linux x86_64 con chip dedicada y sin dependencias de CUDA, es adecuado para entornos con requisitos de soberania o de proveedor.
- Procesamiento por lotes de baja concurrencia: con max_num_seqs: 1 y TTFT de 188,8 ms en P150 para ISL 512, es viable para tareas secuenciales como resumen de documentos cortos o clasificacion asistida.
- Pruebas de integracion en CI sobre hardware Tenstorrent: el flujo `tt-model pull` y `tt-model serve` con puerto configurable permite levantar y tumbar el servicio en pipelines de validacion de kernels o de cuantizacion.
- Investigacion sobre cuantizacion BFP8 en Tensix: el bundle expone puntos de comparacion entre 1, 2 y 4 chips (pgrose de 2.711,9, 3.752,7 y 5.119,8 tokens/s en prefill) utiles para estudios de escalado.

## Benchmarks y rendimiento

La model card publica metricas de servicio medidas en Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decode plano sin MTP, ttnn 0.83.0, telemetria hwmon a 4 Hz). No hay benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible.

| Profile | ISL | OSL | Users | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notes |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 188,8 | 2.711,9 | 41,37 | 74,7 | 1,625 | 1 chip bfp8-packed (d4096: 41,63) |
| p300 | 512 | 128 | 1 | 136,4 | 3.752,7 | 67,48 | 137,2 | 1,910 | 2 chips bfp8-packed (d4096: 66,46) |
| p300x2 | 512 | 128 | 1 | 100,0 | 5.119,8 | 102,09 | 249,5 | 2,289 | 4 chips bfp8-packed (d4096: 100,25) |

## Requisitos de hardware

- Una chip Tenstorrent Blackhole P150 con 32 GB GDDR6 como minimo; los perfiles p300 y p300x2 requieren 2 y 4 chips respectivamente (TT-QuietBox 2).
- Sistema operativo Linux x86_64, driver TT-KMD >= 2.11 y tt-model-manager para el flujo de gestion.
- install.sh provisiona SFPI 7.96.0 en el entorno virtual del bundle si es necesario.
- Pesos bfp8-packed de 12,83 GB, lo que encaja en los 32 GB de una sola chip Blackhole.
- No es compatible con GPU consumer NVIDIA/AMD: el formato bfp8-packed y la pila ttnn son especificos de Tenstorrent.
- Opciones de despliegue: tt-model-manager (pull, serve, check, stop) con servidor HTTP compatible con OpenAI en el puerto configurado (ejemplo, 20000). No se documenta soporte de vLLM genericamente, llama.cpp, Ollama ni TGI; la etiqueta vllm aparece en el repositorio pero el bundle ejecuta tensix-runner.
- Primera ejecucion: compila kernels TT-NN por longitud de prompt en .tt-cache, lo que anade latencia inicial.
- Latencia y throughput publicados: ver tabla de benchmarks (TTFT 188,8 ms en P150 con ISL 512; 41,37 tok/s de decode en P150 y 102,09 tok/s en p300x2).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-tt-model | 9.000 M (Qwen3.5-9B) | 4.224 tokens (bundle) | Blackhole P150 / p300 / p300x2 | Apache-2.0 | HF, bundle instalable con tt-model |
| Qwen/Qwen3.5-9B | 9.000 M | no disponible en la informacion proporcionada | GPU y otros backends compatibles | Apache-2.0 | HF |
| Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix | 9.000 M | no disponible | Tenstorrent (bfp8-packed) | Apache-2.0 (upstream) | HF, pesos de 12,83 GB |

No se dispone de datos de rendimiento del modelo base Qwen3.5-9B ni de otras alternativas en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto del bundle, hardware, licencia y disponibilidad.

## Limitaciones y advertencias

- Solo texto en este bundle: no se enrutan entradas de imagen ni audio por el endpoint HTTP.
- Servicio de un unico usuario (max_num_seqs: 1) y contexto por defecto de 4.224 tokens; no es adecuado para cargas concurrentes ni para documentos largos sin cambios adicionales.
- La primera ejecucion compila kernels TT-NN por longitud de prompt en .tt-cache, con coste de arranque no cuantificado en la model card.
- Requiere Linux x86_64, una chip Blackhole y TT-KMD >= 2.11; no funciona sobre GPU ni sobre hardware Wormhole segun la documentacion.
- El bundle no detalla idiomas soportados ni datos de entrenamiento, por lo que no se puede evaluar cobertura multilingue ni sesgos con la informacion disponible.
- Riesgo de alucinacion no cuantificado: no se publican benchmarks de calidad ni evaluaciones de seguridad del modelo base en la model card.
- Licencia Apache-2.0 permite uso comercial, pero los pesos dependen de la licencia upstream de Qwen3.5-9B (apache-2.0); conviene verificar condiciones en el repositorio base.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Descargas y likes nulos en el momento de la consulta (0/0), por lo que no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Pesos cuantizados: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq (repositorio de assets y cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
