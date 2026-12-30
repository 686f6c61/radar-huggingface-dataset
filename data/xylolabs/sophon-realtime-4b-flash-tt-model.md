# Xylolabs/Sophon-Realtime-4B-Flash-tt-model

## Resumen

Sophon-Realtime-4B-Flash-tt-model es un paquete de despliegue (bundle) publicado por Xylolabs que permite ejecutar el modelo de generacion de texto adventists-ai/Sophon-Realtime-4B-Flash sobre aceleradores Tenstorrent Blackhole, en concreto sobre un chip P150, mediante el stack tensix-runner y tensix-kernels sobre ttnn 0.83.0. No es un modelo nuevo: es una distribucion lista para servir del modelo base de 4.000 millones de parametros, adaptada a hardware Tensix y con pesos cuantizados en bfp8 almacenados en un repositorio separado.

El bundle expone un servidor HTTP compatible con la API de OpenAI, con una unica secuencia concurrente (max_num_seqs = 1) y una longitud maxima de modelo de 4.224 tokens. Los pesos en bfp8 ocupan 8,06 GB y se cargan desde Xylolabs/Sophon-Realtime-4B-Flash-Tenstorrent-Tensix. La relevancia practica es que ofrece una via reproducible de desplegar un modelo de 4B en hardware no-NVIDIA con metricas publicadas de latencia y consumo.

El modelo base se distribuye bajo licencia Apache 2.0 y el pipeline declarado es text-generation. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue actualizado el 29 de diciembre de 2026, con una correccion reciente sobre llamadas a herramientas y streams.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de adventists-ai/Sophon-Realtime-4B-Flash; no se detalla en la informacion disponible) |
| Parametros totales | 4B (segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | 4.224 tokens (max_model_len del servidor de serving) |
| Tipos de cuantizacion | bfp8 (formato block floating point de 8 bits propio de Tensix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (scripts y manifiesto del bundle; pesos bajo la licencia del modelo base) |
| Formato de pesos | bfp8 en el repositorio Xylolabs/Sophon-Realtime-4B-Flash-Tenstorrent-Tensix (8,06 GB); no se indica GGUF ni safetensors |

## Arquitectura y entrenamiento

La model card de este repositorio no documenta la arquitectura ni el proceso de entrenamiento del modelo base, mas alla de identificarlo como adventists-ai/Sophon-Realtime-4B-Flash. Lo que si describe es la capa de ejecucion: el modelo se compila a kernels TT-NN (tenstorrent/ttnn 0.83.0) mediante tensix-runner y tensix-kernels, con los commits fijados en install.sh, y los pesos se cuantizan a bfp8 para ejecutarse en Tensix.

Un detalle operativo relevante es que en el primer arranque se compilan kernels TT-NN por cada longitud de prompt en el directorio .tt-cache, lo que introduce un coste inicial de compilacion antes de servir peticiones. El soporte de modo "thinking" existe pero esta desactivado por defecto y se activa por peticion con chat_template_kwargs.enable_thinking = true. No se detalla si el modelo base empleo RLHF, DPO u otra tecnica de alineamiento.

## Capacidades

- Generacion de texto autoregresiva con contexto de hasta 4.224 tokens.
- Soporte de tool calling y function calling: la model card incluye la comprobacion tt-model check --tools y una correccion especifica de tool calls en el changelog del 30 de diciembre de 2026.
- Modo de razonamiento opcional ("thinking"), desactivado por defecto y activable por peticion.
- Servidor HTTP compatible con OpenAI, lo que facilita su integracion con clientes y SDK existentes.
- Streaming de respuestas, con correcciones recientes aplicadas en el bundle.
- Ejecucion sobre hardware Tenstorrent Blackhole (P150 de 1 chip, p300 de 2 chips y p300x2 de 4 chips en QuietBox 2).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de generacion de texto en infraestructura Tenstorrent: el bundle expone un endpoint compatible con OpenAI sobre un chip Blackhole P150, lo que permite sustituir un servidor NVIDIA por hardware Tensix sin reescribir el cliente.
- Prototipado de asistentes conversacionales de un solo usuario: con max_num_seqs = 1 y 4.224 tokens de contexto, el modelo encaja en demos interactivas y entornos de desarrollo donde la latencia de un unico flujo importa mas que el throughput agregado.
- Agentes con llamadas a herramientas en local: el soporte de tool calling verificado con tt-model check --tools permite construir flujos con function calling ejecutados integramente en el dispositivo, sin depender de una API externa.
- Evaluacion comparativa de cuantizacion bfp8 frente a precision completa: el repositorio publica metricas de KL divergence y accuracy de respuestas en el repositorio de pesos, utiles para medir la perdida de calidad introducida por la cuantizacion.
- Investigacion sobre inferencia de bajo consumo: con 72,5 W en el perfil p150 y 0,822 J/tok medidos, el bundle sirve de banco de pruebas para estudiar eficiencia energetica en modelos de 4B.
- Integracion en pipelines CI/CD de compilacion de kernels: la compilacion por longitud de prompt en .tt-cache permite precalentar un conjunto fijo de longitudes antes de poner el servicio en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se publican metricas de rendimiento de inferencia medidas en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0) con ISL 512 y OSL 128:

| Perfil | Chips | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | Consumo (W) | J/tok |
|---|---|---:|---:|---:|---:|---:|---:|
| p150 | 1 | 1 | 104,2 | 4.914,5 | 84,97 | 72,5 | 0,822 |
| p300 | 2 | 1 | 78,3 | 6.537,0 | 122,58 | 136,8 | 1,018 |
| p300x2 | 4 | 1 | 69,6 | 7.355,5 | 131,92 | 223,7 | 1,554 |

## Requisitos de hardware

- Acelerador Tenstorrent Blackhole obligatorio: un chip P150 como minimo; los perfiles p300 y p300x2 usan 2 y 4 chips respectivamente en una QuietBox 2.
- Memoria del dispositivo: los pesos bfp8 ocupan 8,06 GB, por lo que el chip debe poder alojar esa huella mas las activaciones y la cache de kernels.
- Sistema operativo y software: Linux x86_64, TT-KMD >= 2.11, tt-model-manager (tt-model), ttnn 0.83.0 y provision de SFPI 7.96.0 mediante install.sh.
- No hay soporte documentado para GPU consumer NVIDIA ni para llama.cpp, Ollama o vLLM convencional; el tag vllm aparece en el repositorio pero el serving descrito es el servidor OpenAI de tensix-runner.
- Latencia y throughput: TTFT de 104,2 ms y 84,97 tok/s de generacion en un chip P150; hasta 131,92 tok/s en configuracion de 4 chips.
- Concurrencia: max_num_seqs = 1, es decir, una sola peticion simultanea por instancia.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (no hay cifras de calidad del modelo base ni de alternativas de 4B en el mismo hardware). A modo de referencia estructural, el bundle equivale en proposito a un formato de despliegue optimizado para un backend concreto, comparable en concepto a las distribuciones GGUF para llama.cpp o a los repositorios TensorRT-LLM precompilados para NVIDIA, pero no se ha encontrado informacion cuantitativa para establecer dicha comparacion.

| Modelo | Parametros | Contexto | Licencia | Hardware | Datos de rendimiento |
|---|---|---|---|---|---|
| Sop​​hon-Realtime-4B-Flash-tt-model | 4B | 4.224 | Apache 2.0 | Blackhole P150 / p300 | Publicados (ver tabla anterior) |
| adventists-ai/Sophon-Realtime-4B-Flash | 4B | no disponible | Apache 2.0 | GPU generica | no disponible |
| Alternativas de 4B cuantizadas en bfp8/GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Concurrencia limitada a una secuencia (max_num_seqs = 1): no es adecuado para cargas de produccion con multiples usuarios simultaneos sin desplegar varias instancias.
- Ventana de contexto corta, 4.224 tokens: insuficiente para tareas de recuperacion o documentos largos.
- Latencia de arranque: la compilacion de kernels TT-NN por longitud de prompt en .tt-cache puede penalizar el primer uso de cada longitud nueva.
- Dependencia estricta de versiones: ttnn 0.83.0, TT-KMD >= 2.11 y SFPI 7.96.0; las actualizaciones del stack pueden romper la compatibilidad.
- Dependencia de un segundo repositorio para cargar los pesos (Xylolabs/Sophon-Realtime-4B-Flash-Tenstorrent-Tensix, commit 5e899f7a8bcc), lo que anade un punto de fallo.
- Cuantizacion bfp8: perdida de precision frente a fp16/bf16 no cuantificado; la model card remite a metricas de KL divergence en otro repositorio en lugar de dar cifras en este.
- Riesgo de alucinacion y sesgos: no hay informacion sobre evaluaciones de seguridad, sesgos ni tasas de alucinacion del modelo base.
- Idiomas soportados no declarados: no se puede asumir buen rendimiento en castellano.
- Restricciones de marca: el proyecto es una iniciativa comunitaria no afiliada ni respaldada por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Estado de adopcion minimo: 0 descargas y 0 likes en el momento de la consulta, con una correccion de bugs de tool calling y streaming publicada el 30 de diciembre de 2026, lo que indica una fase temprana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-tt-model
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash
- Pesos cuantizados: https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-Tenstorrent-Tensix
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/sophon-realtime-4b-flash-tt-model/
- tenstorrent/tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- XylolabsInc/tensix-runner: https://github.com/XylolabsInc/tensix-runner
- XylolabsInc/tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio de cuantizacion (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
