# Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw

## Resumen

Qwen4-35B-A3B-Sushi-STQ-3bpw es una cuantizacion de 3 bits por peso (3 bpw) del modelo multimodal Qwen4-35B-A3B, realizada por Xylolabs mediante su metodo STQ (Sushi) orientado a Apple Silicon. El modelo base es un MoE (Mixture of Experts) de Qwen con 35 000 millones de parametros totales y 3 000 millones activos, disenado para inferencia eficiente en local y con soporte de entrada imagen-texto. Esta variante cuantizada reduce el peso en GPU a 14,919 GiB (frente a los 18,671 GiB de la version 4bpw) para encajar en equipos con 24 GB o mas de memoria unificada en Apple Silicon.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de arquitectura Qwen4 en hardware de consumo (Mac con memoria unificada), manteniendo una fidelidad razonable frente a BF16: la divergencia KL media es 0,072025, con una coincidencia top-1 del 87,72 % en WikiText-2 y del 90,48 % en chat. El repositorio incluye el tronco de lenguaje, la torre de vision, un drafter MTP y un modulo de embeddings n-gram (`ngram-00010`), y requiere el runtime `sushi` (beamivalice/sushi) para su ejecucion.

El modelo se distribuye bajo licencia Apache 2.0 y esta pensado para despliegues locales con memoria limitada. No obstante, al estar por debajo de 4,5 bpw, el propio autor lo etiqueta como destinado a entornos con restricciones de memoria, por lo que conviene valorar el compromiso entre ahorro de memoria y perdida de precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (hibrido de atencion lineal y atencion dispersa, con embeddings n-gram) |
| Parametros totales | 35B (35 000 millones) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 1 000 000 tokens (nativo segun la model card de Qwen4) |
| Tipos de cuantizacion | STQ 3 bits por peso (3bpw); el repo incluye tambien variantes 4bpw y 2.25bpw publicadas aparte |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizados, con shards de pesos enrutados y `ngram-00010`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con un hibrido de atencion lineal y atencion dispersa, disenada para reducir la huella de cache y acelerar la inferencia en secuencias largas, lo que habilita una ventana de contexto nativa de 1 000 000 de tokens. Ademas incorpora embeddings n-gram para mejorar la calidad sin incrementar el coste computacional ni la memoria del acelerador. El modelo es multimodal (pipeline `image-text-to-text`), con torre de vision y un drafter MTP (multi-token prediction) para decodificacion especulativa.

La cuantizacion STQ (Sushi) de Xylolabs convierte y comprime los pesos del modelo base (`Qwen/Qwen4-35B-A3B`, revision `e45bb9529f`) a 3 bits por peso, preservando el tronco de lenguaje, la torre de vision, el drafter MTP y el modulo `ngram-00010`. El proceso requiere descargar los shards `ngram-00000..00009` del repositorio upstream y verificar su integridad con `shasum -a 256`. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre si el modelo base recibio RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con torre de vision incluida.
- Capacidades de codigo y matematicas derivadas del modelo base Qwen4 (no se detallan benchmarks especificos en la informacion disponible).
- Soporte de agentes y razonamiento multi-paso de horizonte largo, segun las caracteristicas declaradas de la arquitectura Qwen4.
- Eficiencia de tokens mejorada: menos rondas de interaccion y razonamiento mas conciso en todos los niveles de esfuerzo (segun la model card de Qwen4).
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Decodificacion especulativa mediante drafter MTP incluido en el pack.
- Modo de razonamiento (thinking) y niveles de esfuerzo: mencionado en la model card de Qwen4; no se detalla el mecanismo en la informacion disponible.

## Casos de uso

- Asistente local en Mac con memoria unificada: el modelo cabe en equipos Apple Silicon de 24 GB o mas gracias a sus 14,919 GiB de pesos en GPU, permitiendo conversaciones multimodales (imagen + texto) sin conexion a la nube.
- Analisis de documentos e imagenes en local: al incluir torre de vision y una ventana de contexto de hasta 1 000 000 de tokens, es adecuado para procesar capturas, diagramas o documentos extensos en un flujo de trabajo privado.
- Desarrollo de agentes autonomos en entornos con recursos limitados: el soporte de razonamiento multi-paso y la eficiencia de tokens de la arquitectura Qwen4 lo hacen util para tareas de horizonte largo ejecutadas en local.
- Prototipado de aplicaciones multimodales: sirve para validar pipelines `image-text-to-text` en estaciones de trabajo Apple Silicon antes de escalar a infraestructura mayor.
- Generacion de codigo asistida en local: el modelo base Qwen4 destaca en codigo y desarrollo frontend; esta variante permite ejecutarlo en equipos de consumo con un compromiso controlado de precision (87,72 % de coincidencia top-1 en WikiText-2).
- Evaluacion de tecnicas de cuantizacion: el repositorio publica metricas KL y top-1 frente a BF16, lo que lo convierte en un caso de estudio para investigadores que comparan metodos de compresion (3bpw frente a 4bpw y 2.25bpw).
- Despliegue en entornos air-gapped: al ser Apache 2.0 y ejecutarse con el runtime `sushi` en local, puede integrarse en escenarios con requisitos estrictos de privacidad.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad frente a BF16 (divergencia KL y coincidencia top-1) para tres variantes del pack Sushi STQ:

| Pack | Pesos en GPU | Shards enrutados | KL media | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---:|---|---|---|
| Xylolabs 4bpw | 18,671 GiB | 16,263 GB | 0,044292 | 0,053673 / 90,27 % | 0,025427 / 92,50 % | 0,053775 / 88,80 % |
| Xylolabs 3bpw | 14,919 GiB | 12,235 GB | 0,072025 | 0,089854 / 87,72 % | 0,042563 / 90,48 % | 0,083656 / 86,00 % |
| Xylolabs 2.25bpw | 12,106 GiB | 9,215 GB | 0,130726 | 0,161252 / 83,91 % | 0,084552 / 87,54 % | 0,146374 / 80,66 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 14,919 GiB de pesos en GPU (12,235 GB en shards enrutados), segun la tabla de la model card; el objetivo declarado es Apple Silicon con 24 GB o mas de memoria unificada.
- GPU recomendadas: Apple Silicon (M-series) con 24 GB o mas de memoria unificada; no se especifican GPU NVIDIA en la informacion disponible.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de 24 GB o mas; no se indica compatibilidad con GPU NVIDIA de consumo.
- Opciones de despliegue: runtime `sushi` (`beamivalice/sushi`, Qwen4 STQ PAIR1/SPEC1) en Apple Silicon; el modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed, pero esta variante cuantizada requiere `sushi`.
- Latencia y throughput estimados: no disponible.
- Tamano del repositorio: 18,6 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (KL media vs BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs 3bpw (este) | 35B totales / 3B activos | 1 000 000 tokens | 0,072025 | Apache 2.0 | Hugging Face (212 descargas) |
| Xylolabs 4bpw | 35B totales / 3B activos | 1 000 000 tokens | 0,044292 | Apache 2.0 | Hugging Face |
| Xylolabs 2.25bpw | 35B totales / 3B activos | 1 000 000 tokens | 0,130726 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | 1 000 000 tokens | referencia | Apache 2.0 | Hugging Face |

No se dispone de datos de comparacion con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3bpw introduce perdida de precision frente a BF16: KL media de 0,072025 y coincidencia top-1 del 86,00 % en held-out, inferior a la variante 4bpw (88,80 %).
- El autor la etiqueta explicitamente como variante por debajo de 4,5 bpw, destinada a entornos con memoria limitada; no es la opcion recomendada si la precision es prioritaria.
- Requiere el runtime `sushi` en Apple Silicon, lo que limita su portabilidad a otros entornos de despliegue.
- La ejecucion exige descargar y verificar los shards `ngram-00000..00009` del repositorio upstream; un error en este paso puede impedir el arranque.
- Riesgo de alucinacion: no se documenta en la informacion disponible, pero es inherente a los modelos de lenguaje; conviene validar en produccion.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base y del runtime `sushi`.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse tamanos de pesos o VRAM a partir de el.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) para esta variante cuantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 4bpw: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-4bpw
- Variante 2.25bpw: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-2.25bpw
- Runtime Sushi: https://github.com/beamivalice/sushi
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen4-35b-a3b-sushi-stq-3bpw/
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com/models/qwen4-35b-a3b
