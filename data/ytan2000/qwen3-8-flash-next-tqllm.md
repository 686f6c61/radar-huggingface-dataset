# YTan2000/Qwen3.8-Flash-Next-tqLLM

## Resumen

Qwen3.8-Flash-Next-tqLLM es un repositorio de cuantizacion y empaquetado para el modelo Qwen3.8-Flash-Next, un mixture of experts (MoE) de 125.000 millones de parametros desarrollado por el equipo Qwen. El autor, YTan2000, lo prepara especificamente para el motor de inferencia tqLLM (turbo-tan/tqllm), con el objetivo de ejecutar un modelo de 125B en una unica GPU NVIDIA de 24 GB o en un DGX Spark / GB10.

El problema que resuelve es el de la memoria: en lugar de cargar todos los pesos en VRAM, tqLLM reorganiza los expertos en memoria del sistema en el arranque y los va intercambiando durante la inferencia, de modo que solo una fraccion de la red (los expertos activos) ocupa la GPU en cada paso. El repositorio incluye ficheros GGUF cuantizados (IQ3_S para expertos, IQ4_XS para capas densas y 8 bits para los mixers de hyper-connection), un manifiesto `.tqfn` para cada variante y una capa de multi-token prediction (MTP) en IQ4 para decodificacion especulativa exacta.

Es relevante ahora porque demuestra que un MoE de 125B puede servirse con latencias interactivas en hardware consumer y de escritorio (RTX 3090, DGX Spark), con un servidor compatible con la API de OpenAI y sin necesidad de infraestructura de centro de datos. El repositorio ocupa 134,8 GB y acumula 4.294 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) tipo transformer, con hyper-connection mixers y capa MTP |
| Parametros totales | 125.000 millones (125B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en la configuracion de ejemplo; el benchmark del autor menciona prompts de hasta 145K tokens |
| Tipos de cuantizacion | IQ3_S (expertos), IQ4_XS (capas densas), 8 bits (hyper-connection mixers), IQ4 (capa MTP) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (license_name: qwen-community-1.0; expertos enrutados Apache-2.0) |
| Formato de pesos | GGUF (dos ficheros de 44,7 GB + 37,8 GB en `mixed/`), manifiestos `.tqfn`, tokenizer en GGUF |

## Arquitectura y entrenamiento

El modelo base es un mixture of experts de 125B parametros de la familia Qwen3.8-Flash-Next. La cuantizacion se distribuye por tipo de capa: los expertos enrutados se cuantizan a IQ3_S (procedente del trabajo GSQ + RCO de IST Austria DAS Lab, licencia Apache-2.0), las capas densas a IQ4_XS con matriz de importancia de unsloth, y los mixers de hyper-connection a 8 bits. El repositorio no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica principal es el motor tqLLM, que mantiene los expertos en memoria del sistema (64 GB minimo, 128 GB en las mediciones publicadas) y los intercambia en la GPU bajo demanda, permitiendo inferencia de un MoE de 125B en 24 GB de VRAM. Ademas, se incluye una capa de multi-token prediction (`mtp-blk48-iq4.gguf`, 1,46 GB) junto con un vocabulario de borrador (`atx_65536.txt`) para decodificacion especulativa exacta, lo que acelera la generacion sin perdida de calidad.

## Capacidades

- Generacion de texto conversacional (pipeline `conversational` en los tags del repo).
- Razonamiento y matematicas: el autor reporta un 96,0 % en GSM8K-200 con el fichero propio de tqLLM.
- Soporte de contexto largo: el benchmark del autor incluye prompts de 8K, 16K, 32K, 64K y hasta 145K tokens.
- Decodificacion especulativa exacta mediante la capa MTP incluida.
- Servidor compatible con la API de OpenAI (`/v1`) a traves de `tqserve`, con endpoint `/health`.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling, agentes y vision: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en estacion de trabajo: el modelo puede atender conversaciones multi-turno con ventana de 32K tokens ejecutandose en una RTX 3090 o DGX Spark, con un servidor compatible con OpenAI al que apuntan clientes existentes sin cambios de codigo.
- Analisis de documentos largos: con prompts de hasta 145K tokens medidos por el autor, es adecuado para resumir o consultar contratos, informes o bases de codigo extensas en una sola pasada.
- Razonamiento matematico y resolucion de problemas: el 96,0 % en GSM8K-200 lo hace util para tutoria automatizada o verificacion de calculos en pipelines internos.
- Prototipado de agentes en hardware consumer: al exponer una API compatible con OpenAI, se puede conectar a frameworks de agentes sin infraestructura de centro de datos, con la decodificacion especulativa MTP reduciendo la latencia por token.
- Generacion de codigo asistida en entornos con requisitos de privacidad: al ejecutarse en local (Docker con `--gpus all`), los datos no salen de la maquina, lo que encaja en entornos con restricciones de confidencialidad.
- Evaluacion e investigacion de cuantizacion MoE: el repositorio sirve como banco de pruebas para comparar IQ3_S frente a IQ4_XS y medir el impacto de la decodificacion especulativa en throughput.
- Servicio de inferencia de bajo coste: con 122 tok/s en decodificacion en un DGX Spark y 76,1 tok/s en una RTX 3090 con prompt de 145K, es viable para cargas interactivas de un solo usuario o pocos usuarios concurrentes.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Medicion | tqLLM (fichero propio) | Comparacion |
|---|---|---|
| DGX Spark, procesamiento de prompt 8K | 4,32 s | TensorFold 1.2.2: 4,90 s |
| DGX Spark, procesamiento de prompt 16K | 8,14 s | TensorFold 1.2.2: 9,21 s |
| DGX Spark, procesamiento de prompt 32K | 16,83 s | TensorFold 1.2.2: 18,58 s |
| DGX Spark, procesamiento de prompt 64K | 35,64 s | TensorFold 1.2.2: 38,11 s |
| DGX Spark, decodificacion (una peticion) | 122 tok/s | TensorFold 1.2.2: 73 tok/s |
| RTX 3090, prompt de 145K: primer token / decodificacion | 58,6 s / 76,1 tok/s | Fichero IQ3_S: 61,7 s / 71,6 tok/s |
| GSM8K-200 (exactitud) | 96,0 % | no disponible |

## Requisitos de hardware

- VRAM: 24 GB en GPU NVIDIA (RTX 30 o superior) o GB10 / DGX Spark. Los expertos residen en memoria del sistema.
- Memoria del sistema: 64 GB minimo; las mediciones publicadas usaron 128 GB.
- GPU recomendadas: RTX 3090 (medida por el autor), cualquier RTX 30 o superior con 24 GB, DGX Spark / GB10.
- Cabe en GPU consumer: si, en RTX 3090 y superiores con 24 GB, gracias al intercambio de expertos de tqLLM.
- Despliegue: tqLLM 1.4.2 o superior mediante la imagen Docker `ytan2000/tqllm:latest` y el binario `tqserve`; servidor compatible con OpenAI en el puerto 8086. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 122 tok/s de decodificacion en DGX Spark; 58,6 s hasta el primer token y 76,1 tok/s de decodificacion en RTX 3090 con un prompt de 145K tokens. El servidor tarda unos dos minutos en estar listo.
- Almacenamiento: 134,8 GB para el repositorio completo; el fichero IQ3_S publico de ISTA-DASLab es la unica descarga grande en la variante ligera.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-tqLLM (este) | 125B MoE | 32K configurado; hasta 145K medido | GSM8K-200 96,0 %; 122 tok/s en DGX Spark | qwen-community-1.0 | Hugging Face (GGUF + tqLLM) |
| Qwen/Qwen3.8-Flash-Next (base) | 125B MoE | no disponible | no disponible | qwen-community-1.0 | Hugging Face |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF | 125B MoE (IQ3_S) | no disponible | 61,7 s / 71,6 tok/s en RTX 3090 con prompt de 145K | Apache-2.0 (expertos) | Hugging Face |
| TensorFold 1.2.2 (motor de inferencia) | no aplica (runtime) | no disponible | 73 tok/s en DGX Spark; 4,90 s en prompt de 8K | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se publican evaluaciones de fidelidad ni de tasas de alucinacion; el unico dato de calidad es GSM8K-200.
- Limitaciones de contexto o idioma: los idiomas soportados no estan documentados; el contexto de ejemplo es de 32K, aunque el motor ha medido prompts de 145K.
- Restricciones de licencia: Qwen Community License 1.0 (no es una licencia permisiva tipo Apache o MIT); el fichero `LICENSE-Qwen` debe acompanar cualquier copia. Los expertos enrutados de ISTA-DASLab son Apache-2.0. Revisar las condiciones de uso comercial de la licencia Qwen antes de desplegar en produccion.
- Dependencia de un runtime concreto: el repositorio esta pensado para tqLLM 1.4.2 o superior; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Requisitos de memoria del sistema: 64 GB minimo y 128 GB en las mediciones; no es un despliegue de un solo dispositivo sin RAM suficiente.
- Cuantizacion agresiva: los expertos en IQ3_S implican perdida de precision frente a pesos completos; no se publican comparativas de calidad frente al modelo base sin cuantizar.
- Arranque lento: el servidor tarda unos dos minutos en estar listo por la reorganizacion de expertos en memoria.
- Repositorio con pocos likes (3) y autor individual; el soporte y la trazabilidad son limitados frente a un repositorio oficial.

## Enlaces

- Hugging Face: https://huggingface.co/YTan2000/Qwen3.8-Flash-Next-tqLLM
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cuantizacion GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Repositorio tqLLM: https://github.com/turbo-tan/tqllm
- Notas de version tqLLM v1.4.4: https://github.com/turbo-tan/tqllm/releases/tag/v1.4.4
- Rendimiento tqLLM: https://tqllm.com/performance
- Licencia Qwen: https://huggingface.co/YTan2000/Qwen3.8-Flash-Next-tqLLM/blob/main/LICENSE-Qwen
