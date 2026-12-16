# shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-3.5-10.6GB

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-3.5-10.6GB es una cuantizacion experimental del modelo MoE Qwen/Qwen4-35B-A3B (35.000 millones de parametros totales, 3.000 millones activos) publicada por el usuario shinmegamiboson dentro del proyecto LookAtMyQuant. Su objetivo es ejecutar un modelo MoE de 35B en dispositivos con tan solo 3,5 GB de RAM pico, manteniendo en memoria las capas densas, la cabeza de salida y los expertos enrutados mas calientes, y dejando el resto de expertos en flash (15,62 GB en frio) que se leen bajo demanda con `os.pread` y una cache LRU de 256 MB.

El checkpoint se construye a partir de la variante destilada de 2 bits de 11,4 GB del mismo autor, e incorpora dos modos de router conmutables (`stock` y `fast`) empaquetados en `steering.safetensors`, ademas de tablas n-gram/embedding de 100 millones de tokens y un esquema de precision de cola de 2-3 bits que recupera 6,4 puntos porcentuales en recall factual segun la model card. La relevancia actual radica en que demuestra que un MoE de 35B puede caber en el presupuesto de memoria de un movil o portatil de 8 GB, a costa de una velocidad de decodificacion muy baja (3,06 tokens/s en una H100 en el benchmark del autor).

La ficha describe un artefacto de cuantizacion, no un modelo base nuevo: la arquitectura, el entrenamiento y las capacidades subyacentes corresponden a Qwen4-35B-A3B, mientras que las cifras de rendimiento y los requisitos de hardware son especificos de este empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), heredada de Qwen4-35B-A3B; empaquetado con runtime LookAtMyQuant (flash-offload + cache LRU) |
| Parametros totales | 35.000 millones (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3.000 millones (modelo base Qwen4-35B-A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card menciona evaluaciones en rangos 0-16K y 8K-32K, sin declarar el maximo oficial) |
| Tipos de cuantizacion | Destilado 2 bits con precision de cola de 2-3 bits; split de pesos en memoria (2,90 GB calientes) y flash (15,62 GB frios); tablas n-gram/embedding de 100M tokens |
| Idiomas soportados | Ingles (segun metadatos de la model card) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (`layer_XX_packed.safetensors`, `head_packed.safetensors`, `embed_packed.safetensors`, `steering.safetensors`) y binarios alineados a 4.096 bytes (`layer_XX_cold.bin`, `ple_ngram.bin`) |
| Tamano del repositorio | 20,6 GB (18,56 GB en disco segun la model card) |
| Descargas / likes | 114.200 descargas, 424 likes |
| Libreria / runtime | `trellis` en Hugging Face; runtime LookAtMyQuant (MLX en Apple Silicon, CUDA en NVIDIA) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos de 35B parametros totales y 3B activos. Sobre esa base, el autor aplica un proceso de destilacion y cuantizacion a 2 bits (variante de 11,4 GB) y un empaquetado especifico denominado `qwen4-packed-1-split` que divide los pesos en tres categorias: capas densas, cabeza de salida y expertos enrutados mas calientes residentes en RAM (2,90 GB), expertos frios almacenados en ficheros `layer_XX_cold.bin` alineados a 4.096 bytes y servidos mediante `os.pread` con una cache LRU de 256 MB, y tablas n-gram/embedding de 100 millones de tokens (7,07 GB) accesibles sin ocupar RAM.

La innovacion tecnica principal es el esquema de offload selectivo con dos modos de router conmutables instantaneamente: `stock`, que reproduce el comportamiento del modelo destilado de 11,4 GB (85,17% de precision combinada en 263 items), y `fast`, que reduce las lecturas de flash en frio por token de 141,0 MB a 59,3 MB (2,4x menos trafico de almacenamiento) a cambio de bajar al 74,90% de precision combinada. Ademas, el autor menciona precision de cola de 2-3 bits que recupera 6,4 puntos porcentuales en recall factual en PopQA y SimpleQA sin coste adicional de RAM, lectura paralela de 16 vias con `os.pread` y fijacion opcional de buckets calientes (`--ple-ram-mb`). No se dispone de informacion sobre el dataset de entrenamiento original de Qwen4-35B-A3B ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de modo de razonamiento (`thinking=True` en la API Python).
- Razonamiento matematico: la model card reporta 97,01% en MATH-500 nivel 5 y 71,67% en competicion matematica (60 items) con el router `stock`.
- Razonamiento cientifico de posgrado: 68,75% en 64 items con router `stock`.
- Razonamiento multi-salto en contextos largos: 100,00% en 72 items de 8K-32K con router `stock`.
- Recuperacion factual: mejoras declaradas en PopQA y SimpleQA gracias a las tablas n-gram/embedding y la precision de cola.
- Capacidad de ejecucion en dispositivos con 3,5 GB de RAM pico, orientada a moviles y portatiles de 8 GB.
- Soporte de decodificacion especulativa mediante un drafter 4-bit de 51,9 MB (1,87 tokens por paso de verificacion, sin perdida de calidad).
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni function calling.

## Casos de uso

- Inferencia local en moviles y portatiles de 8 GB: el checkpoint cabe en 3,5 GB de RAM pico con 15,62 GB en flash, lo que permite ejecutar un MoE de 35B en un smartphone de gama alta o un portatil con 8 GB de memoria, aceptando una velocidad de decodificacion baja (3,06 tokens/s en H100).
- Asistente conversacional offline en ingles: el modelo mantiene conversaciones multi-turno en ingles con modo de razonamiento activable, adecuado para escenarios sin conectividad donde la privacidad impide enviar datos a la nube.
- Razonamiento matematico y cientifico en entornos con recursos limitados: con el router `stock` alcanza 97,01% en MATH-500 nivel 5 y 68,75% en ciencia de posgrado, lo que lo hace util para tutoria o resolucion de problemas paso a paso en dispositivos modestos.
- Recuperacion factual en contextos largos: las tablas n-gram/embedding de 100M tokens y el rendimiento del 100% en pruebas multi-salto de 8K-32K lo hacen apto para preguntas sobre documentos extensos sin GPU dedicada.
- Investigacion en tecnicas de offload y cuantizacion: el proyecto publica diez builds comparables con metricas de divergencia y precision, por lo que sirve como banco de pruebas para estudiar el compromiso entre memoria, latencia y calidad en MoE.
- Despliegue con decodificacion especulativa en Apple Silicon: combinado con el drafter 4-bit de 51,9 MB, el runtime MLX acelera la generacion sin perdida de calidad, util para demos interactivas en Mac.
- Evaluacion comparativa de routers: los modos `stock` y `fast` permiten medir en produccion el impacto de reducir el trafico de flash de 141,0 MB a 59,3 MB por token sobre la precision de la tarea concreta.

## Benchmarks y rendimiento

Resultados declarados en la model card para los dos modos de router de este build (263 items combinados):

| Metrica | `stock` (por defecto) | `fast` |
|---|---:|---:|
| Lectura de flash en frio por token | 141,0 MB | 59,3 MB |
| Competicion matematica (60 items) | 71,67% | 55,00% |
| MATH-500 nivel 5 (67 items) | 97,01% | 95,52% |
| Ciencia de posgrado (64 items) | 68,75% | 46,88% |
| Multi-salto 8K-32K (72 items) | 100,00% | 97,22% |
| Precision combinada (263 items) | 85,17% | 74,90% |
| Divergencia next-token 0-16K (nats/token) | 0,0922 | 0,1284 |

Comparativa dentro de la propia linea LookAtMyQuant (precision combinada en 263 items / divergencia 0-16K):

| Build | Memoria | Almacenamiento | Precision combinada | Divergencia (nats/token) |
|---|---:|---:|---:|---:|
| 19,1 GB | 19,1 GB | 26,13 GB | 90,11% | 0,0206 |
| 14,7 GB | 14,7 GB | 21,69 GB | 88,59% | 0,0495 |
| 11,4 GB | 11,4 GB | 18,45 GB | 85,17% | 0,0922 |
| 5,3-13,5 GB split | 5,3 GB pico | 17,07 GB frio | 84,41% (sweetspot) / 88,59% (stock) | 0,0813 / 0,0495 |
| 3,5-10,6 GB split (este repo) | 3,5 GB pico | 15,62 GB frio | 85,17% (stock) / 74,90% (fast) | 0,0922 / 0,1284 |
| Drafter 4-bit | 51,9 MB | 51,9 MB | Sin perdida (1,87 tokens/verificacion) | 0,0000 |

Velocidad de decodificacion: 3,06 tokens/s en una NVIDIA H100 de 80 GB con router `stock`, 64 tokens generados tras warmup, sin modelo drafter y excluyendo carga del modelo y lectura del prompt. El build posterior de 3,5 + 17,1 GB alcanza 3,27 tokens/s en las mismas condiciones.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM pico: 3,5 GB (2,90 GB de pesos calientes + routers conmutables + 0,256 GB de cache LRU de expertos frios + ~0,45 GB de cache KV y overhead del runtime).
- Almacenamiento: 15,62 GB en flash en frio; 18,56 GB en disco segun la model card (20,6 GB de repositorio completo en Hugging Face).
- GPU recomendadas: NVIDIA H100 de 80 GB (3,06 tokens/s medidos); el runtime soporta CUDA en general y MLX en Apple Silicon, pero no se detallan requisitos minimos por GPU.
- Cabe en GPU de consumo: si, en el sentido de que el presupuesto de memoria es de 3,5 GB, pero el cuello de botella es el almacenamiento y el ancho de banda de flash, no la VRAM; no se publican cifras para RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: runtime LookAtMyQuant (`pip install git+https://github.com/ShinMegamiBoson/lookatmyquant.git`), con soporte para Apple Silicon MLX y NVIDIA CUDA; API Python (`runtime_mlx.Runtime`); CLI `lamq generate`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 3,06 tokens/s en H100 con router `stock` y sin drafter; con el drafter 4-bit de 51,9 MB se reportan 1,87 tokens por paso de verificacion en Apple Silicon, sin cifras absolutas de tokens/s.

## Comparativa con modelos similares

No se dispone de datos de modelos externos comparables en la informacion proporcionada. La unica comparativa disponible es interna a la linea LookAtMyQuant del mismo autor:

| Build | Memoria pico | Almacenamiento | Precision combinada | Licencia |
|---|---:|---:|---:|---|
| Este build (3,5-10,6 GB) | 3,5 GB | 15,62 GB frio | 85,17% (`stock`) / 74,90% (`fast`) | No disponible |
| 5,3-13,5 GB split | 5,3 GB | 17,07 GB frio | 84,41% / 88,59% | No disponible |
| 11,4 GB | 11,4 GB | 18,45 GB | 85,17% | No disponible |
| 14,7 GB | 14,7 GB | 21,69 GB | 88,59% | No disponible |
| 19,1 GB | 19,1 GB | 26,13 GB | 90,11% | No disponible |

Frente a otras alternativas de la misma categoria (MoE de ~35B o cuantizaciones de Qwen4-35B-A3B ajenas a este proyecto), no hay datos en la informacion disponible.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe verificarse la licencia del modelo base Qwen/Qwen4-35B-A3B antes de cualquier despliegue en produccion.
- Solo ingles: los metadatos declaran exclusivamente `en`, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: el modo `fast` cae al 74,90% de precision combinada y al 46,88% en ciencia de posgrado, con una divergencia next-token de 0,1284 nats/token; el modo `stock` tambien presenta divergencia de 0,0922 nats/token respecto al modelo destilado de 11,4 GB.
- Calidad inferior al modelo base: incluso el mejor build de la linea (19,1 GB) alcanza 90,11% frente al modelo destilado de referencia, y este build mobile se queda en 85,17%.
- Rendimiento muy bajo: 3,06 tokens/s en una H100 implica que en dispositivos moviles la velocidad sera previsiblemente inferior; no es apto para aplicaciones interactivas en tiempo real.
- Dependencia de almacenamiento: requiere 15,62 GB de flash en frio y lectura aleatoria con `os.pread`; el rendimiento depende criticamente de la velocidad del almacenamiento (SSD/NVMe), no solo de la RAM.
- Contexto maximo no declarado: la model card evalua rangos 0-16K y 8K-32K pero no especifica la longitud de contexto oficial del modelo.
- Ecosistema limitado: solo funciona con el runtime LookAtMyQuant; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, lo que complica la integracion en infraestructura estandar.
- Artefacto de cuantizacion: no es un modelo entrenado desde cero; los sesgos y limitaciones de Qwen4-35B-A3B se heredan y pueden amplificarse por la destilacion a 2 bits y la precision de cola de 2-3 bits.
- Fecha de creacion futura en los metadatos (2026-12-05): conviene verificar la procedencia y reproducibilidad del checkpoint antes de confiar en el.

## Enlaces

- Hugging Face: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-3.5-10.6GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build de 11,4 GB (origen de los pesos destilados): https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-11.4GB
- Build posterior de 3,5 + 17,1 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-3.5-17.1GB
- Build de 5,3-13,5 GB split: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-13.5GB
- Build de 14,7 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.7GB
- Build de 19,1 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-19.1GB
- Drafter 4-bit: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-drafter
- Repositorio del runtime LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
- Comparativa de builds y comandos: https://lookatmyquant.com/qwen4/
- Ejecuciones cronometradas: https://lookatmyquant.com/qwen4/#earlier
