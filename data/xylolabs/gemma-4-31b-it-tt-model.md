# Xylolabs/gemma-4-31B-it-tt-model

## Resumen

Gemma-4-31B-it-tt-model es un paquete de despliegue (bundle) publicado por Xylolabs que permite ejecutar el modelo denso google/gemma-4-31B-it sobre hardware Tenstorrent Blackhole P300, en concreto sobre una placa con dos chips Blackhole en paralelo tensorial (TP2). No se trata de un modelo nuevo ni de un fine-tuning con pesos propios: el repositorio contiene scripts, servidor compatible con la API de OpenAI y configuracion de despliegue, mientras que los pesos se cargan directamente desde el repositorio Xylolabs/gemma-4-31B-it-Tenstorrent-Tensix (revision 859d39e1e8f8) sin almacenar copias locales.

El interes del artefacto es de infraestructura: demuestra la ejecucion de un modelo de 31 000 millones de parametros en aceleradores Tenstorrent (no GPU convencionales) mediante el stack ttnn 0.83.0, los runners tensix-runner y tensix-kernels, y el gestor tt-model. Con cuantizacion bfp4 y empaquetado de las capas MLP, el bundle ofrece un servidor HTTP listo para consumir con clientes compatibles con OpenAI.

La relevancia es acotada pero clara: para equipos que ya disponen de hardware Tenstorrent Blackhole, este bundle reduce la friccion de poner en marcha un modelo de la familia Gemma 4 con soporte de tool calling y decodificacion en dispositivo. Las limitaciones son explicitas: solo texto, un unico usuario concurrente y contexto por defecto de 4 352 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base google/gemma-4-31B-it); bundle de despliegue sobre Tenstorrent Blackhole |
| Parametros totales | 31 000 millones (heredados del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4 352 tokens por defecto en este bundle |
| Tipos de cuantizacion | bfp4 (empaquetado de MLP, bfp4-mlp-packed) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (scripts y servidor del bundle; pesos con licencia upstream apache-2.0) |
| Formato de pesos | Pesos cargados en tiempo de ejecucion desde Xylolabs/gemma-4-31B-it-Tenstorrent-Tensix; no se almacenan copias en este repositorio |

## Arquitectura y entrenamiento

El modelo subyacente, google/gemma-4-31B-it, es un transformer denso de 31 000 millones de parametros con ajuste por instrucciones. El bundle de Xylolabs no reentrena ni modifica los pesos: se limita a adaptar su ejecucion al hardware Blackhole mediante el stack ttnn 0.83.0, con kernels propios (tensix-kernels) y un runner (tensix-runner) que expone un servidor HTTP compatible con OpenAI. La inferencia se organiza en paralelo tensorial de 2 vias (TP2) sobre los dos chips de una placa P300.

La innovacion tecnica del bundle es la compilacion y el empaquetado del grafo para Blackhole: cuantizacion bfp4 con empaquetado especifico de las capas MLP, decodificacion trazada (traced decode) con MTP desactivado y decodificacion greedy en dispositivo por defecto. El bundle incluye un instalador que provisiona SFPI 7.96.0 en el entorno virtual si la toolchain del host no coincide. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni las fases de RLHF o DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y respuesta a instrucciones, heredadas del modelo base Gemma 4 31B instruct.
- Soporte de tool calling / function calling, verificado mediante el comando `tt-model check --tools`.
- Servidor HTTP con interfaz compatible con OpenAI, consumible por clientes estandar.
- Despliegue gestionado mediante tt-model (pull, serve, check, stop) con carga de pesos bajo demanda.
- Decodificacion greedy en dispositivo y modo de decodificacion trazada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: la torre de vision no esta habilitada en Blackhole en este bundle; el servicio es solo texto.
- Razonamiento multi-paso y agentes: no documentado explicitamente en la model card.

## Casos de uso

- Despliegue de un LLM de 31B en infraestructura Tenstorrent: equipos con placas Blackhole P300 pueden servir Gemma 4 31B con un unico comando (`tt-model serve`) y consumirlo mediante la API de OpenAI, sin depender de GPU NVIDIA.
- Prototipado de asistentes conversacionales de un solo usuario: con `max_num_seqs: 1` y 4 352 tokens de contexto, encaja en escenarios de demo, evaluacion interna o entornos de desarrollo donde la concurrencia no es requisito.
- Integracion en pipelines con tool calling: el soporte verificado con `tt-model check --tools` permite conectar el modelo a funciones externas en flujos de automatizacion sencillos.
- Evaluacion comparativa de hardware: el perfil de rendimiento publicado (TTFT de 502 ms, prefill de 1 021,8 tok/s y decodificacion de 26,96 tok/s por usuario con ISL 512 y OSL 128) sirve como referencia para medir el rendimiento de Blackhole frente a GPU en cargas de inferencia de un solo usuario.
- Laboratorios de investigacion en aceleradores alternativos: el bundle facilita experimentar con cuantizacion bfp4 y paralelismo tensorial TP2 sobre silicio Tenstorrent sin reimplementar el servidor.
- Entornos de demostracion en ferias o pruebas de concepto: el ciclo pull/serve/check/stop permite levantar y apagar el servicio de forma reproducible en una maquina Linux x86_64 con dos chips Blackhole.

## Benchmarks y rendimiento

Los datos publicados corresponden al rendimiento del bundle en hardware Blackhole P300, no a benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K no estan disponibles en la informacion proporcionada).

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | Prefill (tok/s) | Decode (tok/s/usuario) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| p300 | 512 | 128 | 1 | 502,1 | 1 021,8 | 26,96 | no disponible | no disponible |

Medido en una placa Blackhole p300c (2 chips, TT-QuietBox 2), batch 1, decodificacion trazada sin MTP y ttnn 0.83.0 estandar. El resultado de comparacion eager frente a trazado fue de 32/32.

## Requisitos de hardware

- Dos chips Tenstorrent Blackhole en una unica placa P300 (paralelismo tensorial 1x2).
- Linux x86_64, TT-KMD >= 2.11 y tt-model-manager instalado; SFPI 7.96.0 se provisiona automaticamente en el entorno virtual del bundle si la toolchain del host difiere.
- VRAM: no aplica en el sentido convencional; la memoria reside en los chips Blackhole. No se especifica la huella exacta en memoria del modelo cuantizado a bfp4.
- GPU: no se requiere GPU NVIDIA ni AMD; el bundle esta disenado exclusivamente para Tenstorrent Blackhole.
- No cabe en GPU de consumo: el modelo base de 31B y la dependencia de hardware Blackhole lo excluyen de RTX 4090 u otras tarjetas consumer en este formato.
- Opciones de despliegue: tt-model (pull, serve, check, stop) sobre servidor HTTP compatible con OpenAI; no se documentan vLLM, llama.cpp, Ollama ni TGI para este bundle, pese a la etiqueta vllm del repositorio.
- Latencia y throughput: TTFT de 502,1 ms, prefill de 1 021,8 tok/s y decodificacion de 26,96 tok/s por usuario en el perfil p300 con ISL 512 y OSL 128.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad ni de comparativas publicadas en la informacion proporcionada. La comparacion relevante es de infraestructura, no de modelo:

| Aspecto | Gemma-4-31B-it-tt-model | Despliegue en GPU (vLLM/TGI) | Despliegue en CPU (llama.cpp) |
|---|---|---|---|
| Hardware | 2 chips Tenstorrent Blackhole P300 | GPU NVIDIA/AMD | CPU x86 |
| Modelo | Gemma 4 31B denso, bfp4 | Gemma 4 31B (segun cuantizacion) | Gemma 4 31B (GGUF) |
| Contexto por defecto | 4 352 tokens | No disponible | No disponible |
| Concurrencia | 1 usuario | Multi-usuario | Multi-usuario |
| Vision | No habilitada | No disponible | No disponible |
| Licencia | Apache-2.0 | Apache-2.0 (modelo base) | Apache-2.0 (modelo base) |

## Limitaciones y advertencias

- Requiere exactamente dos chips Blackhole en una placa P300; no funciona en otras configuraciones de hardware.
- Servicio solo texto: la torre de vision no esta habilitada en Blackhole en este bundle.
- Concurrencia limitada a un unico usuario (`max_num_seqs: 1`), lo que descarta cargas de produccion multiusuario.
- Contexto por defecto de 4 352 tokens, muy inferior al contexto nativo del modelo base; no se documenta como ampliarlo.
- Decodificacion greedy por defecto, sin muestreo configurable documentado.
- Requiere Linux x86_64, TT-KMD >= 2.11 y la toolchain SFPI 7.96.0 (provisionada automaticamente si es necesario).
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; son los inherentes al modelo base Gemma 4 31B.
- Licencia Apache-2.0 en scripts y servidor; los pesos conservan la licencia upstream apache-2.0. Verificar terminos de uso comercial del modelo base antes de desplegar en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario no verificables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-tt-model
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Pesos para Tenstorrent Tensix: https://huggingface.co/Xylolabs/gemma-4-31B-it-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/4643e3a330d8e5e4f9b9e2ecf6ba9015f36c9fa6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/d402c27338b8f267a45f9dcf790f3bef5800e62b
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
