# perelman020306/Inkling-Jev-GGUF

## Resumen

Inkling-Jev-GGUF es la distribucion en formato GGUF de los pesos fusionados del modelo Inkling-Jev, un ajuste fino de tipo LoRA sobre el modelo base thinkingmachines/Inkling-2-Mini. Lo desarrolla el usuario perelman020306 y esta pensado para inferencia local en un solo paso: el modelo emite una decision probabilistica calibrada en un unico forward pass (max_tokens=1, sin cadena de razonamiento, temperatura 1.0). El ajuste se aplico sobre todas las proyecciones de atencion, los 128 expertos MoE y la cabeza de unembedding, y los tensores LoRA (434 tensores, 217 pares de modulos) se fusionaron matematicamente en FP32 sobre los pesos base desquantizados antes de cuantizar a GGUF.

El modelo base es un MoE con arquitectura de transformer con bucles (looped transformer), con 26,4 mil millones de parametros totales y unos 3,4 mil millones activos por token. La ficha de Hugging Face reporta 635.888.640 parametros en safetensors, un dato que no concuerda con los 26,4B que declara la model card; conviene tratar esa cifra con cautela. La model card anuncia una ventana de contexto de 1 millon de tokens.

Su relevancia actual radica en que ofrece un modelo de decision calibrada ejecutable en local con Ollama, llama.cpp o LM Studio, y en que incluye una variante de adaptador LoRA en GGUF de 1,27 GB que se puede superponer a un GGUF existente de Inkling-2-Mini sin volver a descargar los pesos completos. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer) y mezcla de expertos (MoE) |
| Parametros totales | 26,4B segun la model card; 635.888.640 segun los safetensors del repo (dato contradictorio) |
| Parametros activos | ~3,4B |
| Longitud de contexto | 1M tokens (segun la model card) |
| Tipos de cuantizacion | GGUF Q4_K_M (5,36 BPW), GGUF Q8_0 (8,53 BPW), adaptador LoRA F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M, Q8_0), adaptador LoRA GGUF F16, LoRA nativo (safetensors) en el repo base |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini, un MoE con 26,4B parametros totales y aproximadamente 3,4B activos, organizado en 24 capas de atencion y 128 expertos. La arquitectura incorpora un esquema de transformer con bucles, segun las etiquetas de la model card, y esta orientada a la emision de decisiones calibradas en un unico paso de inferencia (system-1, sin cadena de razonamiento).

El ajuste fino de Inkling-Jev se aplico mediante LoRA sobre todas las proyecciones de atencion, los 128 expertos MoE y la cabeza de unembedding, con 434 tensores completos (217 pares de modulos). Para esta version GGUF, esos tensores se fusionaron matematicamente en FP32 sobre los pesos base desquantizados antes de aplicar la cuantizacion, de modo que la calibracion se conserva tras el proceso. La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y emision de decisiones probabilisticas calibradas en un solo forward pass.
- Salida de log-probabilidades del primer token (token #1), consultables via /completion con n_predict=1 y n_probs=20.
- Clasificacion entre opciones multiples con masa de probabilidad sobre el conjunto de opciones.
- Puntuacion en rubricas (por ejemplo, escalas de 1 a 5) con valor esperado.
- Razonamiento sin cadena de pensamiento (0 CoT) y temperatura cruda de 1.0.
- Inferencia local en Ollama, llama.cpp y LM Studio.
- Soporte de despliegue con vLLM mediante LoRA nativo y --enable-lora.
- Capacidades de tool calling, agentes, vision, audio o multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Decisiones calibradas en local: el modelo emite probabilidades sobre opciones discretas en un unico paso, lo que permite integrarlo en flujos de decision donde se necesita una confianza numerica fiable y no una respuesta generativa larga.
- Clasificacion de riesgo o vulnerabilidades: la model card verifica la eleccion de SSRF con 99,79% de probabilidad en una prueba de eleccion multiple sobre una vulnerabilidad de /fetch, un escenario replicable para triaje de hallazgos de seguridad.
- Puntuacion de incidencias en produccion: la verificacion de la model card puntua una caida de Google OAuth con 4/5 (E[s]=3,907), lo que lo hace util para rubricas automaticas de severidad de incidentes.
- Despliegue en estaciones de trabajo con GPU de consumo: el Q4_K_M (16,66 GiB) cabe en GPUs de 24 GB como RTX 3090, 4090 o 5090, lo que permite ejecutar el modelo sin infraestructura en la nube.
- Prototipado rapido con Ollama: el comando ollama run hf.co/perelman020306/Inkling-Jev-GGUF:Q4_K_M permite tener el modelo operativo en un solo paso, adecuado para validar la calibracion antes de invertir en despliegue.
- Superposicion sobre un GGUF existente: el adaptador LoRA F16 de 1,27 GB se puede cargar con llama-server --lora o con ADAPTER en un Modelfile de Ollama sobre un Inkling-2-Mini ya descargado, lo que reduce el coste de almacenamiento en entornos con el modelo base ya presente.
- Servicio de alta concurrencia en GPU: con vLLM y el repo LoRA nativo de 708 MB se puede servir el modelo con --enable-lora en GPUs como L40S, A6000 o H100 para maximizar el throughput.

## Benchmarks y rendimiento

La model card no incluye una tabla de benchmarks estandar (MMLU, HumanEval, GSM8K). Si incluye verificaciones de calibracion local frente a la referencia en FP32/BF16:

| Comprobacion de calibracion (1 forward pass, 0 CoT, T=1.0) | Q4_K_M GGUF | Referencia precision completa | Masa de opcion |
|---|---|---|---|
| Urna 7 rojas / 3 azules (prob. real 0,7000) | p_true = 0,6972 | 0,7125 | 99,73% |
| Eleccion de vulnerabilidad /fetch (4 opciones) | SSRF (99,79%) | SSRF (99,71%) | 99,98% |
| Puntuacion de caida de Google OAuth (rubrica 1-5) | 4/5 (E[s]=3,907) | 4/5 (E[s]=3,969) | 99,98% |

Segun la model card, el modelo base sin ajustar asigna mas de 0,99 en la comprobacion de la urna, mientras que el valor 0,6972 confirma que la fidelidad de calibracion se conserva tras la fusion y la cuantizacion Q4_K_M.

## Requisitos de hardware

- VRAM/RAM para Q4_K_M: 16,66 GiB; requiere 24-32 GB en Apple Silicon o 24 GB de VRAM en GPU.
- VRAM/RAM para Q8_0: 26,52 GiB; requiere 36-64 GB en Apple Silicon o 48 GB o mas de VRAM.
- Adaptador LoRA F16: 1,27 GB adicionales sobre el GGUF base de Inkling-2-Mini.
- GPUs recomendadas: RTX 3090, RTX 4090 y RTX 5090 para Q4_K_M; L40S, A6000 y H100 para Q8_0 y para servicio con vLLM.
- En equipos de 8-16 GB de RAM el modelo no cabe una vez contabilizado el overhead del sistema operativo; la model card sugiere usar el playground de Hugging Face en ese caso.
- Opciones de despliegue: Ollama (v0.40.17+ con soporte inkling2_loop), llama.cpp (llama-server), LM Studio y vLLM con LoRA nativo.
- En Macs de 24 GB la model card recomienda pasar -np 1 -c 4096; para Q8_0 sugiere -c 8192.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-Jev-GGUF | 26,4B totales / ~3,4B activos | 1M | GGUF, LoRA GGUF, LoRA nativo | Apache 2.0 | Decision calibrada en un solo paso; verificado en Q4_K_M |
| thinkingmachines/Inkling-2-Mini | 26,4B totales / ~3,4B activos | no disponible | safetensors y GGUF | no disponible | Modelo base sin el ajuste de calibracion; asigna >0,99 en la prueba de la urna |
| Otros modelos de decision calibrada de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El dato de parametros totales es contradictorio: la model card declara 26,4B y los safetensors del repo reportan 635.888.640; conviene verificar cual corresponde antes de dimensionar el hardware.
- La ventana de contexto de 1M tokens figura en la model card pero no se acompana de verificacion independiente.
- El modelo esta disenado para un unico paso de decision con max_tokens=1; no es un modelo generativo de proposito general y su uso fuera de ese patron puede degradar la calibracion.
- La calibracion verificada se limita a tres comprobaciones sobre Apple M4 con llama-server; no hay validacion publicada en otras plataformas ni en produccion a gran escala.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni cobertura idiomatica.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Inkling-2-Mini tiene una licencia no especificada en la informacion disponible; conviene revisarla antes de un despliegue comercial.
- El Q8_0 (26,52 GiB) exige 48 GB o mas de VRAM, lo que excluye GPUs de consumo de 24 GB.
- En equipos con menos de 16 GB de RAM el modelo no es ejecutable localmente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/perelman020306/Inkling-Jev-GGUF
- Modelo base del ajuste: https://huggingface.co/perelman020306/Inkling-Jev
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Playground interactivo: https://huggingface.co/spaces/perelman020306/Inkling-Jev-Playground
