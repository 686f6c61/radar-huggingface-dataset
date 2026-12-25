# Xylolabs/Qwen3.8-27B-MLX-3bit

## Resumen
Xylolabs/Qwen3.8-27B-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo multimodal Qwen3.8-27B de Qwen (Alibaba). Se trata de una conversion de pesos en safetensors para la libreria `mlx-lm` y `oMLX`, pensada para ejecucion en Apple Silicon con memoria limitada. El repositorio ocupa 13,9 GB y el peso medio por parametro es de 3,99 bpw, por debajo del umbral de 4,5 bits habituales en cuantizaciones de 4 bits.

El modelo base es un transformer denso causal con codificador de vision, de aproximadamente 27 mil millones de parametros, que entiende imagenes y videos de forma nativa y admite modo de razonamiento con control flexible. Esta release de Xylolabs responde a la necesidad de ejecutar ese modelo en equipos de memoria reducida: en la comprobacion de respuestas de 7 items obtiene 6/7 (el 85,7% del BF16) y reduce a la mitad la KL en WikiText-2 frente a la cuantizacion estandar de 3 bits de `mlx-lm`.

El repositorio incluye ademas un drafter MTP de 8 bits (`model-mtp.safetensors`, 500 MB) para decodificacion especulativa en `oMLX` 0.8.6rc1 o superior. La licencia es Apache 2.0.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de vision (modelo base Qwen3.8-27B) |
| Parametros totales | 27B (según nombre del modelo base; recuento de parametros del repo sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la version alojada en Qwen Cloud anuncia 1M de contexto por defecto) |
| Tipos de cuantizacion | 3 bits MLX (3,99 bpw), cuantizacion con OBS y reconstruccion por bloques; drafter MTP de 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 13,9 GB en total; drafter `model-mtp.safetensors` de 500 MB |

## Arquitectura y entrenamiento
El modelo base Qwen3.8-27B es un transformer causal denso con codificador de vision integrado, sucesor de las series Qwen3.5 y Qwen3.6, con soporte nativo de imagenes y videos (desde diagramas STEM y documentos hasta videos de una hora). No es un modelo de mezclas de expertos: todos los parametros participan en cada inferencia. Dispone de control flexible de razonamiento: el modo think esta activado por defecto, puede desactivarse por peticion, la profundidad de razonamiento se ajusta con `reasoning_effort` y se puede conservar el contexto de razonamiento historico con `preserve_thinking`.

Los pesos de esta ficha son una cuantizacion realizada por Xylolabs a partir del checkpoint `@37561816e66b` de Qwen/Qwen3.8-27B, convertidos a MLX y cuantizados con OBS (optimizacion basada en sensitividad) y reconstruccion por bloques. El 20 de diciembre de 2026 se añadio el drafter MTP de 8 bits, con 29 tensores `language_model.mtp.*`, que habilita decodificacion especulativa en `oMLX`. Los detalles completos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades
- Generacion de texto y conversacion multi-turno.
- Comprension de imagenes y videos (pipeline `image-text-to-text`), incluidos diagramas tecnicos y documentos.
- Razonamiento con modo think activado por defecto y desactivable por peticion, con ajuste de profundidad mediante `reasoning_effort` y retencion de razonamiento previo con `preserve_thinking`.
- Ejecucion autonoma de tareas agenticas de largo alcance, con planificacion y manejo de retroalimentacion del entorno.
- Capacidades mejoradas en programacion, trabajo profesional e investigacion segun la documentacion oficial del modelo base.
- Compatibilidad amplia con harnesses y herramientas de desarrollo segun la model card de Qwen.
- Decodificacion especulativa mediante drafter MTP de 8 bits en `oMLX >= 0.8.6rc1`.
- Soporte de tool calling / function calling: no se detalla de forma explicita en la informacion disponible, aunque la version cloud anuncia herramientas integradas oficiales.

## Casos de uso
- Analisis de documentos y diagramas en local: el modelo base procesa imagenes y documentos (diagramas STEM, informes escaneados), lo que permite extraer informacion estructurada desde un Mac con Apple Silicon sin enviar datos a la nube.
- Revisión de capturas y videos largos: la capacidad de vision del modelo base abarca videos de hasta una hora, util para auditoria de grabaciones o extraccion de eventos en material audiovisual.
- Asistente de programacion en local: con razonamiento activado y el drafter MTP para acelerar la decodificacion en `mlx-lm` y `oMLX`, se puede desplegar un agente de codigo en una estacion de trabajo con 16-24 GB de memoria unificada.
- Tareas agenticas multi-paso: el modelo base integra planificacion autonoma y procesamiento de retroalimentacion del entorno, adecuado para automatizaciones que requieran varios pasos encadenados con llamadas a herramientas.
- Investigacion y trabajo profesional con control de privacidad: al ejecutarse en local con MLX, se evita el envio de datos sensibles a APIs externas; la licencia Apache 2.0 facilita la integracion en herramientas internas.
- Evaluacion comparativa de cuantizaciones: el repositorio publica tablas de KL y top-1 frente a BF16, lo que permite a equipos de investigacion reproducir estudios de degradacion por cuantizacion en WikiText-2, chat y texto reservado.
- Generacion de chat conversacional sensible a memoria: con 3,99 bpw y 13,9 GB de pesos, es apto para portatiles Mac con memoria unificada media.

## Benchmarks y rendimiento
Resultados publicados por Xylolabs, medidos en NVIDIA H200 con `mlx-lm` frente a BF16 en WikiText-2, chat y texto reservado:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 29,080 GB | 0,000384 | 99,186% | 0,001776 | 99,294% | 0,000244 | 99,078% | 7/7 |
| Xylolabs MLX 6-bit | 22,357 GB | 0,001938 | 97,304% | 0,005080 | 97,804% | 0,003460 | 97,755% | 7/7 |
| Xylolabs MLX 4-bit | 15,633 GB | 0,024419 | 92,245% | 0,033275 | 93,908% | 0,044713 | 92,137% | 7/7 |
| Xylolabs MLX 3-bit | 13,901 GB | 0,071032 | 88,755% | 0,134871 | 88,892% | 0,124342 | 88,147% | 6/7 |
| Xylolabs Q4_K_M (GGUF ref) | 16,564 GB | 0,007451 | 96,123% | 0,014151 | 96,510% | 0,018714 | 95,804% | 7/7 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. La model card indica que el build de 3 bits obtiene 6/7 en la comprobacion de respuestas de 7 items, fallando el item del acertijo de hermanos, y que reduce a la mitad la KL en WikiText-2 respecto a la cuantizacion estandar de 3 bits de `mlx-lm`.

## Requisitos de hardware
- VRAM / memoria unificada estimada para inferencia: alrededor de 14 GB solo para pesos; con overhead de KV cache y activaciones, cabe en equipos de 16-24 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon (M1 Pro, M2 Pro/Max, M3 Pro/Max, M4 Pro/Max). Los benchmarks del autor se midieron en NVIDIA H200 con `mlx-lm`, por lo que no se recomienda ejecucion en CUDA para este formato MLX.
- ¿Cabe en GPU de consumo? Si, en GPU de consumo Apple Silicon con 16 GB o mas; en GPUs NVIDIA de consumo no aplica directamente por el formato MLX (para esas plataformas recomiendan el Q4_K_M GGUF de 16,6 GB).
- Opciones de despliegue: `mlx-lm==0.32.2` (generacion y chat), `oMLX >= 0.8.6rc1` (con decodificacion especulativa MTP activando `mtp_enabled = true`). No se ha publicado soporte para vLLM, TGI, llama.cpp ni Ollama en este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada. El drafter MTP de 8 bits se ofrece para acelerar la decodificacion, pero no se aportan cifras de tokens por segundo.

## Comparativa con modelos similares
Modelos de la misma familia y cuantizaciones del mismo autor:

| Modelo | Formato | Tamano | Licencia | Respuestas |
|---|---|---:|---|---:|
| Xylolabs/Qwen3.8-27B-MLX-3bit | MLX 3-bit | 13,901 GB | Apache 2.0 | 6/7 |
| Xylolabs/Qwen3.8-27B-MLX-4bit | MLX 4-bit | 15,633 GB | Apache 2.0 | 7/7 |
| Xylolabs/Qwen3.8-27B-MLX-6bit | MLX 6-bit | 22,357 GB | Apache 2.0 | 7/7 |
| Xylolabs/Qwen3.8-27B-MLX-8bit | MLX 8-bit | 29,080 GB | Apache 2.0 | 7/7 |
| Xylolabs/Qwen3.8-27B-GGUF (Q4_K_M) | GGUF | 16,564 GB | Apache 2.0 | 7/7 |

Frente a la cuantizacion de 4 bits del mismo autor, esta release sacrifica alrededor de 1,7 GB de ocupacion y aproximadamente 3-5 puntos de top-1 frente a BF16, a cambio de caber en configuraciones de memoria mas ajustadas. Frente a la cuantizacion estandar de 3 bits de `mlx-lm`, el autor reporta la mitad de KL en WikiText-2. No se dispone de comparativas con otros modelos multimodales de 27B en la informacion proporcionada.

## Limitaciones y advertencias
- Cuantizacion agresiva (3,99 bpw): el top-1 frente a BF16 cae al 88,755% en WikiText-2, al 88,892% en chat y al 88,147% en texto reservado; en la comprobacion de respuestas de 7 items falla uno (el acertijo de hermanos), por lo que puede impactar en tareas de razonamiento complejo.
- El recuento de parametros indicado en el repositorio no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Formato exclusivo MLX: pensado para Apple Silicon; para despliegue en GPUs NVIDIA conviene usar el GGUF Q4_K_M del mismo autor.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas para esta cuantizacion.
- Idiomas soportados: no disponibles en la informacion proporcionada; no se confirma cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial; consultar el archivo `NOTICE` del repositorio para detalles sobre el proceso de cuantizacion con OBS y reconstruccion por bloques.
- El modo think esta activado por defecto, lo que incrementa el consumo de contexto y latencia; debe desactivarse explicitamente con `--chat-template-config '{"enable_thinking": false}'` cuando no se necesite razonamiento explicito.
- El drafter MTP requiere `oMLX >= 0.8.6rc1`; en versiones anteriores no estara disponible la decodificacion especulativa.
- La version cloud de Qwen3.8-27B anuncia 1M de contexto por defecto y herramientas oficiales integradas; no se especifica si esa longitud de contexto se mantiene en este checkpoint cuantizado.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Guia de ejecucion en Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3.8-27b-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Cuantizaciones hermanas: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-8bit , https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-6bit , https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-4bit
- Version GGUF Q4_K_M: https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF
- Documentacion del modelo base en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
- Repositorio de herramientas de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivos de referencia de benchmarks en el repositorio: BENCHMARKS.md y accuracy-by-size.csv (en el propio repo de Hugging Face)
