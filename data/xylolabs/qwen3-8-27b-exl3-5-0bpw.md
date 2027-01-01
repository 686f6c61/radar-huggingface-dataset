# Xylolabs/Qwen3.8-27B-EXL3-5.0bpw

## Resumen

Qwen3.8-27B-EXL3-5.0bpw es una cuantizacion EXL3 de 5,0 bits por peso (bpw) del modelo Qwen3.8-27B, publicada por Xylolabs para su uso con TabbyAPI y el motor exllamav3. El modelo base es un modelo de lenguaje causal denso de 27.000 millones de parametros con codificador de vision nativo, desarrollado por Qwen (Alibaba), que entiende imagenes y videos y admite control flexible del modo de razonamiento. La cuantizacion preserva el torre de vision y la cabeza MTP (multi-token prediction) del modelo original.

El problema que resuelve esta ficha es el de desplegar un modelo multimodal de 27B en una GPU de 24 GB: el repositorio ocupa 18,29 GB y, con 32.768 tokens de contexto, consume 20,0 GiB de VRAM y genera 78 tokens por segundo en una NVIDIA H200. Xylolabs reporta una divergencia KL media de 0,0059 frente a BF16, la mas baja de todos sus ficheros de hasta 19,8 GB en su comparativa.

Su relevancia ahora radica en la combinacion de tamano compacto, licencia Apache-2.0 y soporte de vision y agentes de largo horizonte, lo que lo hace apto para inferencia local en hardware de consumo alto o en servidores con GPU unica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con atencion hibrida: 16 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)); 64 capas; dimension oculta 5120; Gated DeltaNet con 48 cabezas lineales para V y 16 para QK, dimension de cabeza 128; codificador de vision nativo |
| Parametros totales | 27B (modelo base); 9.142.661.504 parametros en los metadatos del Hub para los pesos cuantizados |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en la configuracion de ejemplo de TabbyAPI; el servicio alojado de Qwen Cloud anuncia 1M de contexto por defecto (no disponible en local con esta cuantizacion) |
| Tipos de cuantizacion | EXL3 a 5,0 bpw (este repositorio); en la familia Xylolabs tambien EXL3 4,0 bpw y GGUF Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS-imat, Q3_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato EXL3 para exllamav3), 18,3 GB de repositorio |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso con un diseno hibrido de atencion: de las 64 capas, el patron repetido es 3 x (Gated DeltaNet -> FFN) seguido de 1 x (Gated Attention -> FFN), lo que combina mecanismos de atencion lineal (Gated DeltaNet, con 48 cabezas para V y 16 para QK y dimension de cabeza 128) con atencion gateada clasica. La dimension oculta es 5120 y el vocabulario tiene 248.320 tokens (con padding). Incluye un codificador de vision nativo y una cabeza MTP para decodificacion especulativa.

Segun la model card del modelo base, Qwen3.8-27B se entrena en dos etapas, preentrenamiento y postentrenamiento, sobre la base arquitectonica de Qwen3.5. La model card destaca mejoras en codigo, trabajo profesional, investigacion y tareas agente de largo horizonte, con un control flexible del razonamiento (modo think activado por defecto, desactivable por peticion, ajuste de profundidad con `reasoning_effort` y conservacion del contexto de razonamiento historico con `preserve_thinking`). No se proporcionan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon RLHF o DPO.

La cuantizacion EXL3 a 5,0 bpw se distribuye para TabbyAPI y exllamav3; segun el autor, mantiene el torre de vision y la cabeza MTP, y tiene una divergencia KL media de 0,0059 frente a BF16 con una tasa de top-1 del 97,47%.

## Capacidades

- Generacion de texto, razonamiento y modo think flexible (activado por defecto, desactivable por peticion, con control de profundidad via `reasoning_effort`).
- Codigo y tareas de trabajo profesional e investigacion, con mejoras declaradas en el modelo base.
- Vision y video nativos: comprension de imagen y video, desde diagramas STEM y documentos hasta videos de horas de duracion.
- Soporte de agentes y ejecucion autonoma: planificacion autonoma y manejo de retroalimentacion del entorno para completar tareas de extremo a extremo.
- Soporte de tool calling / function calling: no se detalla explicitamente en la informacion disponible, aunque el servicio alojado de Qwen Cloud anuncia herramientas integradas.
- Multilingue: no disponible (los idiomas soportados no figuran en la informacion proporcionada).
- Compatibilidad con distintos harnesses y herramientas de desarrollo, segun la model card del modelo base.
- Pieza de cuantizacion: soporta la cabeza MTP y el torre de vision, lo que permite decodificacion especulativa y entrada multimodal en exllamav3.

## Casos de uso

- Asistente multimodal local: el modelo acepta imagen y texto, por lo que puede analizar capturas, diagramas o documentos en escritorio con GPU de 24 GB, gracias al torre de vision incluido en la cuantizacion.
- Atencion a agentes autonomos: con control flexible de razonamiento (`enable_thinking`, `reasoning_effort`) y soporte de planificacion autonoma, sirve como cerebro de agentes que ejecutan tareas de varios pasos con retroalimentacion del entorno.
- Generacion de codigo asistida en IDE: el modelo base declara mejoras en codigo y compatibilidad con harnesses populares; la cuantizacion EXL3 5,0 bpw mantiene una tasa de top-1 del 97,47% frente a BF16, suficiente para autocompletado y refactorizacion local.
- Analisis de video y documentos: la comprension nativa de video de horas de duracion permite resumir grabaciones o extraer informacion de documentos escaneados sin salir de la maquina.
- Investigacion y redaccion tecnica: el modelo base declara mejoras en investigacion; el contexto de 32.768 tokens en local permite procesar articulos largos y mantener hilos de razonamiento historicos con `preserve_thinking`.
- Despliegue en servidor de GPU unica: en una H200 con 32.768 tokens de contexto el modelo consume 20,0 GiB y genera 78 tokens por segundo, un perfil util para servicios interactivos con baja concurrencia.
- Prototipado de pipelines multimodales con TabbyAPI: el autor facilita una guia de arranque con comandos concretos (`./start.sh --model-name ... --max-seq-len 32768 --vision true`) pensada tanto para humanos como para agentes que automatizan el despliegue.

## Benchmarks y rendimiento

Los datos disponibles son de divergencia KL frente a BF16 publicados por Xylolabs para su familia de cuantizaciones del Qwen3.8-27B. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 | Held-out | Chat | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q6_K | 24,17 GB | 0,0013 | 0,0020 | 0,0024 | 0,0019 | 98,44% |
| Xylolabs Q5_K_M | 19,87 GB | 0,0031 | 0,0061 | 0,0068 | 0,0053 | 97,46% |
| Xylolabs EXL3 5,0 bpw (este modelo) | 18,29 GB | 0,0043 | 0,0070 | 0,0065 | 0,0059 | 97,47% |
| Xylolabs Q4_K_M | 16,56 GB | 0,0075 | 0,0187 | 0,0142 | 0,0134 | 96,15% |
| Xylolabs Q4_K_S | 15,34 GB | 0,0115 | 0,0276 | 0,0174 | 0,0188 | 95,27% |
| Xylolabs IQ4_XS-imat | 15,31 GB | 0,0176 | 0,0327 | 0,0329 | 0,0277 | 94,18% |
| Xylolabs EXL3 4,0 bpw | 15,25 GB | 0,0133 | 0,0243 | 0,0173 | 0,0183 | 95,50% |
| Xylolabs Q3_K_M | 13,14 GB | 0,0245 | 0,0613 | 0,0351 | 0,0403 | 93,25% |

Nota del autor: en las filas marcadas con daga en la model card, el texto de calibracion solapa con el texto de prueba de chat (Q4_K_M, Q4_K_S y Q3_K_M). El autor afirma que el EXL3 5,0 bpw tiene la KL media mas baja de todos los ficheros de hasta 19,8 GB de su comparativa; la Q5_K_M GGUF es ligeramente mejor en KL media (0,0053 frente a 0,0059) pero ocupa 1,58 GB mas.

Rendimiento de inferencia publicado: en una NVIDIA H200 con 32.768 tokens de contexto, 20,0 GiB de VRAM y 78 tokens por segundo.

## Requisitos de hardware

- VRAM estimada: 20,0 GiB con 32.768 tokens de contexto (cifra publicada por el autor en una H200); los pesos ocupan 18,29 GB en disco.
- GPU minima segun el autor: NVIDIA con 24 GB de memoria.
- GPU recomendadas: NVIDIA H200 para el perfil de maxima produccion citado; cualquier GPU NVIDIA de 24 GB o mas (por ejemplo, RTX 4090 o RTX 3090 de 24 GB) cumple el requisito declarado de 24 GB, aunque no se publican cifras de latencia en esas tarjetas.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB (RTX 4090, RTX 3090) segun el requisito de 24 GB indicado en la guia de inicio; no se confirma en tarjetas de 16 GB o menos.
- Opciones de despliegue: TabbyAPI con exllamav3 (libreria declarada, con guia de inicio paso a paso), y el modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed (en formato original, no en EXL3). Tambien existe una familia GGUF de Xylolabs para llama.cpp.
- Latencia y throughput: 78 tokens por segundo en una H200 con 32.768 tokens de contexto; no se dispone de cifras para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (KL vs BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3.8-27B-EXL3-5.0bpw | 27B (9.142.661.504 en metadatos del Hub) | 32.768 en local (1M en Qwen Cloud) | KL media 0,0059, top-1 97,47%, 18,29 GB | Apache-2.0 | Hugging Face, 46 descargas, 1 like (a fecha de la ficha) |
| Xylolabs Qwen3.8-27B-GGUF Q5_K_M | 27B | no disponible | KL media 0,0053, top-1 97,46%, 19,87 GB | Apache-2.0 | Hugging Face (llama.cpp) |
| Xylolabs Qwen3.8-27B-EXL3-4.0bpw | 27B | no disponible | KL media 0,0183, top-1 95,50%, 15,25 GB | Apache-2.0 | Hugging Face (exllamav3) |
| Qwen/Qwen3.8-27B (BF16) | 27B | 1M en Qwen Cloud (local: no disponible) | Referencia (KL 0) | Apache-2.0 | Hugging Face, Transformers/vLLM/SGLang |

No se dispone en la informacion proporcionada de comparativas con modelos de otros fabricantes de tamano o tarea similares.

## Limitaciones y advertencias

- La cuantizacion introduce perdida respecto a BF16: KL media de 0,0059 y top-1 del 97,47%; no es equivalente al modelo original en tareas de precision lenguaje o razonamiento.
- El repositorio esta pensado para exllamav3/TabbyAPI; no es directamente cargable en Transformers, vLLM o SGLang sin usar los pesos del modelo base.
- El contexto probado en local es de 32.768 tokens; las funciones del servicio alojado (1M de contexto, herramientas oficiales) no aplican a esta cuantizacion.
- Riesgo de alucinacion: no se publican evaluaciones de fidelidad ni tasas de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; la model card del modelo base no detalla la cobertura linguistica.
- La guia de inicio fija un commit concreto de TabbyAPI (`263a74089a418e02405573278d215287511dbe5d`), por lo que versiones mas recientes pueden requerir ajustes.
- Licencia Apache-2.0, que permite uso comercial; el autor remite a un fichero `NOTICE` para condiciones adicionales.
- El repositorio tiene un volumen de descargas bajo (46 descargas, 1 like), lo que reduce la evidencia comunitaria sobre su estabilidad en produccion.
- Los resultados de chat de algunas cuantizaciones GGUF de la comparativa usan texto de calibracion solapado con el conjunto de prueba, segun la propia model card; no afecta a este fichero EXL3, pero si a las comparaciones entre ellos.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-EXL3-5.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.8-27b-exl3-5.0bpw/
- Familia GGUF de Xylolabs: https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF
- Cuantizacion EXL3 4,0 bpw: https://huggingface.co/Xylolabs/Qwen3.8-27B-EXL3-4.0bpw
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Repositorio de herramientas Xylolabs (activos de marca): https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Cloud, servicio alojado del modelo base: https://www.qwencloud.com/models/qwen3.8-27b
- Documentos de comparativa citados en la model card: `BENCHMARKS.md` y `accuracy-by-size.csv` dentro del repositorio del modelo
