# Xylolabs/Qwen3.6-27B-tt-model

## Resumen

Qwen3.6-27B-tt-model es un paquete de despliegue, publicado por Xylolabs, que permite ejecutar el modelo Qwen/Qwen3.6-27B (27.000 millones de parametros, licencia Apache 2.0) sobre aceleradores Tenstorrent Blackhole, concretamente en la tarjeta P150 de un solo chip. No se trata de pesos nuevos: el bundle incluye scripts y manifiesto para cargar los pesos cuantizados en formato bfp4-packed (20,61 GB) desde el repositorio Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix, sirviendolos mediante un servidor HTTP compatible con OpenAI basado en ttnn 0.83.0.

El interes practico del proyecto es que ofrece una via de inferencia alternativa al ecosistema NVIDIA, con pila completamente open source (tensix-runner, tensix-kernels y tt-model-manager). El modelo subyacente es un transformer de 27B orientado a generacion de texto y razonamiento, con modo de pensamiento desactivable mediante chat_template_kwargs y soporte de herramientas (tool calling), segun las comprobaciones incluidas en el propio bundle.

La relevancia es acotada pero clara para equipos que evaluen hardware no NVIDIA: el bundle reporta metricas de rendimiento medidas en QuietBox 2 (4x Blackhole p300c) y expone un flujo de instalacion reproducible con `tt-model pull` y `tt-model serve`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.6-27B) |
| Parametros totales | 27B (segun identificador del modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 4224 tokens en el servidor HTTP del bundle (`max_model_len = 4224`) |
| Tipos de cuantizacion | bfp4-packed (formato empaquetado bfp4) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (pesos y scripts del bundle) |
| Formato de pesos | bfp4-packed (directorio `bfp4-packed/`, 20,61 GB) |

## Arquitectura y entrenamiento

El bundle no aporta informacion sobre la arquitectura interna ni el entrenamiento de Qwen3.6-27B: remite al modelo base de Qwen, del que no se detallan datos de tokens, composicion del dataset ni si hubo RLHF o DPO. Lo que si especifica es la capa de ejecucion: inferencia sobre Blackhole P150 (un chip) usando tensix-runner y tensix-kernels con commits fijados en `install.sh`, sobre ttnn 0.83.0, sirviendo un endpoint HTTP compatible con OpenAI.

La cuantizacion bfp4-packed reduce el peso total a 20,61 GB, lo que permite cargar los 27B de parametros en la memoria de una configuracion de un solo chip P150. El bundle tambien expone perfiles escalados a dos y cuatro chips (p300 y p300x2) en QuietBox 2. Como innovacion operativa destacable, la primera ejecucion compila kernels TT-NN por longitud de prompt en el directorio `.tt-cache`, de modo que la latencia inicial es mayor que la de regimen estacionario.

## Capacidades

- Generacion de texto en streaming mediante un servidor HTTP compatible con OpenAI.
- Razonamiento con modo de pensamiento opcional: desactivado por defecto y activable con `"chat_template_kwargs": {"enable_thinking": true}`.
- Soporte de tool calling, verificable con `tt-model check --tools`; el changelog indica que los resultados de herramienta se devuelven en el formato propio del modelo y que las etiquetas de herramienta en las respuestas se conservan.
- Conversaciones multi-turno dentro del limite de 4224 tokens del servidor.
- Capacidades multilingues: no disponibles en la informacion del bundle.
- Vision y audio: el modelo base podria soportarlas, pero el bundle declara explicitamente que solo sirve texto y que las entradas de imagen y audio no se enrutan por el endpoint HTTP.

## Casos de uso

- Asistente de codigo en un agente local: el bundle esta pensado para que un agente de programacion lo arranque con `tt-model pull` y `tt-model serve`; el soporte de tool calling y el modo de pensamiento permiten ciclos de razonamiento y llamadas a herramientas sobre una maquina con Blackhole P150.
- Evaluacion de hardware no NVIDIA en laboratorio: permite medir TTFT, throughput de prefill y de generacion y consumo energetico reales (78 W en p150, 143 W en p300, 264 W en p300x2) sin depender de GPU NVIDIA.
- Servicio de texto de baja concurrencia: con `max_num_seqs = 1` es adecuado para un unico usuario interactivo o para tareas en lote secuenciales donde la simplicidad de despliegue pesa mas que el throughput agregado.
- Pruebas de integracion de APIs compatibles con OpenAI: al exponer un endpoint OpenAI-compatible en el puerto 20000, sirve para validar clientes, SDKs y pipelines existentes contra un backend Tenstorrent.
- Investigacion sobre cuantizacion bfp4: el formato bfp4-packed y los datos de divergencia KL publicados en el repositorio de pesos permiten estudiar el impacto de la cuantizacion de 4 bits en un modelo de 27B.
- Prototipado de agentes con herramientas: los chequeos `tt-model check "..."` y `tt-model check --tools` ofrecen una via rapida de validacion funcional antes de integrar el modelo en un flujo mayor.
- Inferencia en entornos con restricciones de espacio y potencia: tarjetas Blackhole con 78-264 W medidos y un unico servidor HTTP reducen la complejidad de la pila frente a despliegues multi-GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El bundle si publica metricas de rendimiento de inferencia medidas en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0) con ISL 512 y OSL 128 para un usuario:

| Perfil | ISL | OSL | Usuarios | TTFT | pp | tg | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 509,0 | 1005,9 | 21,10 | 78,0 | 3,561 | 1 chip bfp4-packed (d4096: 20,71) |
| p300 | 512 | 128 | 1 | 438,8 | 1166,7 | 31,32 | 143,0 | 4,314 | 2 chips bfp4-packed (d4096: 30,68) |
| p300x2 | 512 | 128 | 1 | 237,5 | 2155,6 | 49,29 | 264,0 | 5,019 | 4 chips bfp4-packed (d4096: 48,28) |

Para divergencia KL y exactitud en comprobacion de respuestas, el autor remite a Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix.

## Requisitos de hardware

- VRAM/Memoria: pesos en bfp4-packed de 20,61 GB, cargados en la memoria del chip Blackhole; el bundle no detalla el pico adicional de memoria de trabajo.
- Perfiles soportados: P150 de 1 chip, p300 de 2 chips y p300x2 de 4 chips (quietbox2, 4x Blackhole p300c, 180 W TDP).
- Consumo medido: 78 W (p150), 143 W (p300) y 264 W (p300x2) para ISL 512 y OSL 128.
- Requisitos de entorno: Linux x86_64, Blackhole P150, TT-KMD >= 2.11, `tt-model-manager` y ttnn 0.83.0; `install.sh` instala SFPI 7.96.0 en el venv del bundle si hace falta.
- Despliegue: `tt-model pull Xylolabs/Qwen3.6-27B-tt-model --with-weights` seguido de `tt-model serve ... --port 20000`; el bundle no menciona vLLM, llama.cpp, Ollama ni TGI (la etiqueta `vllm` aparece en los tags, pero no se describe su uso).
- Latencia y throughput: TTFT de 509 ms en p150, 438,8 ms en p300 y 237,5 ms en p300x2; generacion de 21,10, 31,32 y 49,29 tokens/s respectivamente; prefill de 1005,9, 1166,7 y 2155,6 tokens/s.
- Compilacion inicial: la primera ejecucion compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que anade latencia antes de alcanzar el regimen estacionario.

## Comparativa con modelos similares

No hay datos publicados que permitan comparar este bundle con alternativas equivalentes sobre Blackhole o con modelos de 27B cuantizados servir a 4 bits en GPU; por tanto:

| Modelo | Parametros | Contexto | Hardware | Licencia | Datos comparables |
|---|---|---|---|---|---|
| Qwen3.6-27B-tt-model (Xylolabs) | 27B | 4224 tokens en servidor HTTP | Blackhole P150/p300/p300x2 | Apache 2.0 | 21,1-49,3 tok/s, TTFT 237-509 ms |
| Qwen/Qwen3.6-27B (modelo base) | 27B | No disponible | GPU convencionales | Apache 2.0 | No disponible |
| Alternativas de 27B cuantizadas en GPU | No disponible | No disponible | GPU | No disponible | No disponible |

La comparativa queda pendiente de datos porque el bundle no publica cifras de GPU equivalentes ni comparaciones con modelos de la misma categoria; no se dispone de informacion de alternativas en el material proporcionado.

## Limitaciones y advertencias

- Concurrencia limitada: el servidor OpenAI HTTP usa `max_num_seqs = 1`, de modo que atiende una unica peticion a la vez; no es apto para cargas multiusuario concurrentes.
- Contexto recortado: `max_model_len = 4224` tokens, muy por debajo de las ventanas habituales de modelos de 27B, lo que pode cortar conversaciones y documentos largos.
- Solo texto: las entradas de imagen y audio no se enrutan por el endpoint HTTP, pese a que el modelo base podria soportarlas.
- Arranque lento: la primera ejecucion compila kernels TT-NN por longitud de prompt en `.tt-cache`, con impacto en la latencia inicial.
- Requisitos de plataforma: Linux x86_64, Blackhole P150 y TT-KMD >= 2.11; no se mencionan soporte en Windows/macOS ni en Wormhole.
- Licencia: scripts y manifiesto del bundle son Apache 2.0; los pesos siguen la licencia Apache 2.0 de Qwen/Qwen3.6-27B, por lo que su uso comercial esta permitido con las Obligaciones de atribucion (LICENSE y NOTICE).
- Riesgo de alucinacion: no se documenta; el bundle remite a la exactitud en comprobacion de respuestas del repositorio de pesos.
- Sesgos e idiomas: no hay informacion sobre sesgos ni sobre idiomas soportados en el bundle.
- Marca: proyecto comunitario independiente, sin afiliacion, respaldo ni patrocinio de Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Estado de adopcion: 0 descargas y 0 valoraciones en el momento de la consulta, y creado el 20 de diciembre de 2026, lo que indica un proyecto muy reciente sin validacion externa publicada.

## Enlaces

- Bundle en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Pesos utilizados por el bundle: https://huggingface.co/Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager (Tenstorrent): https://github.com/tenstorrent/tt-model-manager
