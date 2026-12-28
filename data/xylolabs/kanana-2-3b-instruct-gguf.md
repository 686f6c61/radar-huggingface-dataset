# Xylolabs/kanana-2-3b-instruct-GGUF

## Resumen

Xylolabs/kanana-2-3b-instruct-GGUF es la version cuantizada en formato GGUF de kanana-2-3b-instruct, un modelo de lenguaje pequeno (SLM) de 3.500 millones de parametros desarrollado por Kakao Corp. y publicado por Xylolabs. El modelo base se entreno desde cero en clusters de TPU y se refino mediante supervised fine-tuning y reinforcement learning, con el objetivo de ofrecer capacidad de seguimiento de instrucciones y razonamiento en un tamano compacto apto para despliegue en local.

La relevancia de esta distribucion radica en que Xylolabs aplica cuantizacion con imatrix (matriz de importancia) sobre el modelo original en BF16, generando multiples variantes de precision (desde Q8_0 hasta Q3_K_M) con metricas de divergencia KL y acuerdo top-1 medidas frente al modelo de referencia. Esto permite a desarrolladores e investigadores ejecutar el modelo en GPUs de consumo y entornos con memoria limitada via llama.cpp, manteniendo una fidelidad cuantificada documentada.

El repositorio ocupa 17,4 GB e incluye varias cuantizaciones del modelo base kakaocorp/kanana-2-3b-instruct (commit `6a5d788996`), con licencia Kanana Open License y soporte de contexto de hasta 32K tokens en la variante Q8_0 segun la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion por ventana deslizante (SWA) en esquema hibrido 3:1 (segun model card del modelo base) |
| Parametros totales | 3.508.972.032 (~3,5B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 32K tokens (segun model card) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, IQ4_NL, IQ4_XS, Q3_K_M (imatrix) |
| Idiomas soportados | No disponible |
| Licencia | Kanana Open License Agreement (other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base kanana-2-3b-instruct pertenece a la segunda generacion de Small Language Models de Kakao. Fue preentrenado desde cero en clusters de TPU y posteriormente sometido a post-entrenamiento mediante supervised fine-tuning y reinforcement learning. La serie Kanana-2 incluye variantes de 3B, 1,3B y 0,9B; la variante de 1,3B se obtiene por un pipeline de poda en cascada y destilacion a partir del modelo de 3B. La model card del modelo base indica que las variantes comprimidas adoptan Sliding Window Attention (SWA) con un tamano de ventana de 1024 y un diseno hibrido 3:1 de capas de atencion completa y de ventana deslizante, lo que reduce el uso de cache KV hasta un ~72,7% a 32K de contexto, y aplica YaRN para extension de contexto.

La distribucion GGUF de Xylolabs no reentrena el modelo: convierte los pesos BF16 del modelo base (`6a5d788996`) a GGUF y los cuantiza usando imatrix. La model card proporciona una tabla de fidelidad medida en NVIDIA DGX Spark con llama.cpp (build b13270, `-ngl 99`) frente al modelo BF16 sobre WikiText-2, chat y texto reservado, reportando divergencia KL media y acuerdo top-1 por cuantizacion, lo que permite escoger la precision segun las restricciones de memoria.

## Capacidades

- Generacion de texto conversacional e instrucciones en formato chat (pipeline `text-generation`, tag `conversational`).
- Seguimiento de instrucciones y razonamiento, segun la model card del modelo base, que cita post-entrenamiento con SFT y RL.
- Contexto de hasta 32K tokens, con soporte de YaRN segun la model card del modelo base.
- Capacidad de ejecucion local y en endpoints compatibles (tag `endpoints-compatible`).
- Ejecucion en llama.cpp con decodificacion local via CLI o servidor.
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion disponible.
- Idiomas concretos no disponibles (la model card no detalla la lista de idiomas soportados).

## Casos de uso

- Asistentes conversacionales en local: el modelo puede gestionar conversaciones multi-turno en formato chat con contexto de hasta 32K tokens, desplegado via `llama-server` en una estacion de trabajo o servidor domestico con una GPU de 12 GB usando la cuantizacion Q8_0.
- Prototipado rapido de aplicaciones de IA generativa: por su tamano de 3,5B y sus variantes desde 1,79 GB (Q3_K_M), permite iterar en un portatil o en un contenedor sin GPU dedicada y validar prompts antes de pasar a modelos mayores.
- Integracion en pipelines de generacion de texto por lotes: con cuantizaciones Q5_K_M (2,51 GB) o Q6_K (2,88 GB) se puede ejecutar procesado batch en una sola GPU de consumo, manteniendo un acuerdo top-1 medido del 89,91% y 94,25% respectivamente frente a BF16.
- Evaluacion comparativa de cuantizacion para investigacion: la model card incluye metricas KL y top-1 por variante, lo que convierte al repo en una referencia util para estudios sobre el impacto de la cuantizacion imatrix en modelos de 3B.
- Despliegue en entornos edge o embebidos con memoria restringida: las variantes IQ4_XS (1,98 GB) e IQ4_NL (2,07 GB) permiten ejecutar el modelo en sistemas con menos de 4 GB de RAM/VRAM disponibles.
- Herramientas de linea de comandos y scripting: la invocacion `llama-cli -hf Xylolabs/kanana-2-3b-instruct-GGUF:Q5_K_S -p "..."` facilita la generacion local de texto desde scripts y tareas automatizadas sin necesidad de infraestructura de servidores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye unicamente metricas de fidelidad de cuantizacion frente al modelo BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 3,73 GB | 0,00271 | 0,00249 | 0,00301 | 0,00274 | 97,53% |
| Q6_K | 2,88 GB | 0,00131 | 0,01321 | 0,01651 | 0,01430 | 94,25% |
| Q5_K_M | 2,51 GB | 0,04539 | 0,04533 | 0,04990 | 0,04687 | 89,91% |
| Q5_K_S | 2,46 GB | 0,05068 | 0,04884 | 0,05696 | 0,05216 | 89,31% |
| IQ4_NL | 2,07 GB | 0,19011 | 0,21111 | 0,20262 | 0,20128 | 79,78% |
| IQ4_XS | 1,98 GB | 0,19931 | 0,22224 | 0,20850 | 0,21001 | 79,45% |
| Q3_K_M | 1,79 GB | 1,06837 | 1,00117 | 0,98519 | 1,01824 | 57,83% |

Medido en NVIDIA DGX Spark con llama.cpp build b13270 y `-ngl 99` sobre WikiText-2, chat y texto reservado frente al modelo BF16. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (ademas del overhead de cache KV y runtime): aproximadamente 3,73 GB para Q8_0, 2,88 GB para Q6_K, 2,51 GB para Q5_K_M, 2,46 GB para Q5_K_S, 2,07 GB para IQ4_NL, 1,98 GB para IQ4_XS y 1,79 GB para Q3_K_M.
- La model card indica que `Q8_0` cabe en una GPU de 12 GB con 32K de contexto.
- GPU recomendadas: no especificadas en la informacion disponible; segun los tamanos, cualquier GPU con al menos 4-8 GB de VRAM puede alojar las cuantizaciones intermedias, y una GPU de 12 GB como RTX 3060 12GB, RTX 4070 o superior permitiria Q8_0 con contexto amplio.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `-hf Xylolabs/kanana-2-3b-instruct-GGUF:Q5_K_S`), compatible con endpoints; Ollama, vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles; la model card solo cita que las mediciones se realizaron en una NVIDIA DGX Spark con `-ngl 99`, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Aspecto | kanana-2-3b-instruct-GGUF | kanana-2-1.3b-instruct | kanana-2-0.9b (mencionado en la serie) |
|---|---|---|---|
| Parametros | 3,5B | ~1,3B | ~0,9B |
| Contexto | 32K | 32K (segun model card del base) | No disponible |
| Origen | Cuantizacion GGUF de kanana-2-3b-instruct | Derivado por poda y destilacion del 3B | Derivado del 3B |
| Licencia | Kanana Open License | Kanana Open License (presumible segun la serie; no confirmado en la info) | No disponible |
| Disponibilidad | Hugging Face, en GGUF | Hugging Face, en pesos originales | No confirmada en la informacion disponible |

No se dispone de datos sobre modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: no hay evaluaciones publicadas en la informacion disponible; como todo modelo generativo de 3,5B, debe validarse en dominios criticos.
- Idiomas soportados: no disponibles; no se puede asumir soporte multilingue amplio sin verificacion.
- Licencia: Kanana Open License Agreement con restricciones adicionales; el uso debe cumplir las leyes aplicables y las Guidelines for Responsible AI de Kakao, obligacion que se extiende a terceros a los que se redistribuyan los ficheros.
- Advertencia de cuantizacion: la variante Q3_K_M degrada drasticamente la fidelidad (KL media > 1,0 y top-1 del 57,83%), por lo que no se recomienda para tareas de calidad. Las variantes IQ4_NL e IQ4_XS rondan el 80% de acuerdo top-1 y solo son aptas para entornos muy limitados en memoria.
- Verificacion de origen: el modelo esta etiquetado como cuantizacion de kakaocorp/kanana-2-3b-instruct en el commit `6a5d788996`; para produccion conviene comprobar el NOTICE y el LICENSE incluidos en el repositorio.
- Uso comercial: sujeto a los terminos de la Kanana Open License Agreement; no se detallan en la informacion disponible las condiciones exactas de atribucion o restricciones de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-GGUF
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/kanana-2-3b-instruct-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Blog de Kakao sobre Kanana-2: https://tech.kakao.com/posts/826
- Coleccion de modelos Kanana-2: https://huggingface.co/collections/kakaocorp/kanana-2-slm
- Guidelines for Responsible AI de Kakao: https://www.kakaocorp.com/page/responsible/detail/guidelinesForResponsibleAI
