# Xylolabs/Sophon-Realtime-32B-Flash-tt-model

## Resumen

Sophon-Realtime-32B-Flash-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo de lenguaje Sophon-Realtime-32B-Flash-BF16 (de adventists-ai) sobre hardware Tenstorrent Blackhole, en concreto sobre un chip P150. No se trata de un modelo entrenado desde cero, sino de una conversión y empaquetado específico para el acelerador Tensix de Tenstorrent, con pesos cuantizados en formato bfp4d-packed (block floating point de 4 bits) y un servidor HTTP compatible con la API de OpenAI.

El interés de esta ficha radica en que demuestra un flujo de inferencia de un modelo de 32 000 millones de parámetros sobre silicio no-GPU (ASIC Tensix), con métricas de rendimiento publicadas para configuraciones de uno, dos y cuatro chips. El paquete incluye scripts de instalación, manifiesto y utilidades de gestión (`tt-model`) que automatizan la descarga de pesos, la compilación de kernels TT-NN y el arranque del servidor.

La relevancia actual es doble: por un lado, ofrece una alternativa de inferencia fuera del ecosistema NVIDIA/AMD; por otro, sirve como referencia técnica de cuantización agresiva (4 bits en bloque) aplicada a un modelo de 32B con requisitos de memoria reducidos (28,16 GB de pesos empaquetados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Sophon-Realtime-32B-Flash-BF16; detalles internos no disponibles) |
| Parametros totales | 32 000 millones (según el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4 224 tokens (`max_model_len = 4224` en el servidor) |
| Tipos de cuantizacion | bfp4d-packed (block floating point de 4 bits, formato Tensix) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y manifiesto: Apache-2.0, copyright Jiyong Youn y Xylolabs Inc.; pesos: Apache-2.0 según el modelo base) |
| Formato de pesos | bfp4d-packed (28,16 GB), cargados desde Xylolabs/Sophon-Realtime-32B-Flash-Tenstorrent-Tensix (commit `eb81070cb12c`) |

## Arquitectura y entrenamiento

El modelo subyacente es adventists-ai/Sophon-Realtime-32B-Flash-BF16, un transformer de 32B parámetros en precisión BF16. La información disponible no detalla la arquitectura interna (número de capas, dimensiones, mecanismo de atención) ni los datos de entrenamiento (tokens, composición del dataset, uso de RLHF o DPO). Tampoco se documenta si el modelo base incorpora innovaciones como decodificación especulativa o atención lineal.

Lo que sí está documentado es la capa de adaptación a hardware: Xylolabs convierte los pesos BF16 a un formato bfp4d-packed (block floating point de 4 bits con escala por bloque) y los empaqueta para su ejecución en el acelerador Tensix de Tenstorrent mediante `tensix-runner` y `tensix-kernels` sobre `ttnn==0.83.0`. El servidor expone una API compatible con OpenAI y compila kernels TT-NN por longitud de prompt en la primera ejecución, almacenándolos en `.tt-cache`. La cuantización a 4 bits reduce el peso de 32B parámetros a 28,16 GB, lo que permite ejecutarlo en un único chip Blackhole P150.

## Capacidades

- Generación de texto en pipeline `text-generation`.
- Servidor HTTP compatible con OpenAI (endpoints de chat/completions).
- Soporte de tool calling: el README incluye una comprobación explícita con `tt-model check --tools`.
- Ejecución en hardware Tenstorrent Blackhole (P150, p300, p300x2) mediante `tt-model-manager`.
- Cuantización bfp4d-packed con precisión mantenida (el autor remite a métricas de divergencia KL y precisión de respuesta en el repositorio de pesos).
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Modo "thinking", visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia de un LLM de 32B en entornos sin GPU NVIDIA/AMD: el paquete permite desplegar el modelo en un chip Blackhole P150 con 28,16 GB de pesos, útil en laboratorios o entornos de borde que ya dispongan de hardware Tenstorrent.
- Servicio de chat compatible con OpenAI: al exponer una API OpenAI-compatible en el puerto 20000, se puede integrar como backend en aplicaciones existentes (clientes tipo LangChain, frameworks de agentes) sin reescribir el código de cliente.
- Evaluación de cuantización de 4 bits en producción: el paquete sirve para medir el impacto de bfp4d-packed frente al modelo BF16 original en tareas reales, con métricas de divergencia KL publicadas por el autor.
- Flujos con tool calling: la comprobación `tt-model check --tools` valida el soporte de llamadas a funciones, adecuado para asistentes que consultan APIs externas en un entorno controlado de un solo usuario.
- Prototipado de agentes de un solo paso: con `max_num_seqs = 1`, el servidor está pensado para cargas secuenciales, como pipelines de razonamiento multi-paso donde cada petición se procesa de forma síncrona.
- Benchmarking de hardware alternativo: las métricas publicadas (TTFT, throughput de prefill y decode, vatios por token) permiten comparar Blackhole frente a GPU en términos de eficiencia energética (5,086 J/token en P150).

## Benchmarks y rendimiento

El README publica métricas de rendimiento del servidor en QuietBox 2 (4x Blackhole p300c, 180 W TDP, `ttnn==0.83.0`), con ISL=512 y OSL=128, un usuario:

| Perfil | Chips | TTFT (ms) | Prefill (tok/s) | Decode (tok/s) | Vatios | J/token | Notas |
|---|---:|---:|---:|---:|---:|---:|---|
| p150 | 1 | 538,6 | 950,7 | 17,31 | 88,9 | 5,086 | bfp4d-packed (d4096: 16,28 tok/s) |
| p300 | 2 | 312,9 | 1 636,4 | 28,94 | 165,9 | 5,542 | bfp4d-packed (d4096: 26,67 tok/s) |
| p300x2 | 4 | 232,3 | 2 203,6 | 37,65 | 280,6 | 7,144 | bfp4d-packed (d4096: 34,77 tok/s) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor remite a métricas de divergencia KL y precisión de respuesta en el repositorio de pesos.

## Requisitos de hardware

- Hardware obligatorio: chip Tenstorrent Blackhole (P150 para un chip; p300 o p300x2 para configuraciones de 2 y 4 chips).
- Memoria: los pesos bfp4d-packed ocupan 28,16 GB; el chip P150 debe tener capacidad suficiente para alojarlos íntegramente.
- Sistema operativo: Linux x86_64.
- Requisitos de software: TT-KMD >= 2.11, `ttnn==0.83.0`, `tt-model-manager` y SFPI 7.96.0 (provisionado por `install.sh`).
- Despliegue: no es compatible con vLLM estándar, llama.cpp, Ollama ni TGI; el servidor es el propio `tt-model serve`, compatible con la API de OpenAI. La etiqueta `vllm` del repositorio no implica compatibilidad con el motor vLLM convencional.
- Latencia y throughput: TTFT de 538,6 ms en P150 y 232,3 ms en p300x2; decode de 17,31 a 37,65 tok/s según configuración (ver tabla de benchmarks).
- No cabe en GPU de consumo (RTX 4090, etc.): requiere hardware Tensix específico.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Hardware objetivo | Cuantización | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|---|
| Sophon-Realtime-32B-Flash-tt-model | 32B | 4 224 | Tenstorrent Blackhole (P150/p300) | bfp4d-packed (4 bits) | Apache-2.0 | Hugging Face (Xylolabs) |
| Sophon-Realtime-32B-Flash-BF16 (base) | 32B | no disponible | GPU (BF16) | BF16 | Apache-2.0 | Hugging Face (adventists-ai) |
| Sophon-Realtime-32B-Flash-Tenstorrent-Tensix (pesos) | 32B | no disponible | Tenstorrent Blackhole | bfp4d-packed | Apache-2.0 | Hugging Face (Xylolabs) |

No se dispone de información sobre modelos comparables de otros fabricantes en la misma categoría (32B sobre ASIC no-GPU) en la documentación proporcionada.

## Limitaciones y advertencias

- Servidor de una sola petición simultánea: `max_num_seqs = 1`, lo que impide servir a múltiples usuarios en paralelo sin desplegar varias instancias.
- Ventana de contexto reducida: `max_model_len = 4224` tokens, muy por debajo de los 32K–128K habituales en modelos de 32B actuales.
- Primera ejecución lenta: compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que añade latencia inicial no amortizada.
- Dependencia de hardware propietario: solo funciona en Tenstorrent Blackhole con TT-KMD >= 2.11 y `ttnn==0.83.0`; no es portable a GPU.
- Cuantización agresiva a 4 bits: aunque el autor publica métricas de divergencia KL, no se han publicado benchmarks de calidad estándar (MMLU, HumanEval, GSM8K) en la información disponible, por lo que el impacto en tareas específicas debe validarse.
- Idiomas no especificados: no se documenta el soporte multilingüe.
- Sesgos y alucinaciones: no disponibles en la información proporcionada; al ser un modelo de 32B sin documentación de alineación, deben aplicarse las precauciones habituales en producción.
- Licencia: Apache-2.0 permite uso comercial, pero los scripts y el manifiesto son copyright de Jiyong Youn y Xylolabs Inc.; los pesos siguen la licencia del modelo base (Apache-2.0).
- Proyecto comunitario independiente: no está afiliado, avalado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Sin descargas ni "likes" registrados en el momento de la consulta (0/0), lo que sugiere un paquete recién publicado y sin validación comunitaria amplia.

## Enlaces

- Repositorio del paquete: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-tt-model
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash-BF16
- Pesos Tensix: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/a3c29e141217ef172358f0f30cc47465f9adde4d
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
