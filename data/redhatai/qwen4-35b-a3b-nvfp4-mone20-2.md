# RedHatAI/Qwen4-35B-A3B-NVFP4-MoNE20

## Resumen

Qwen4-35B-A3B-NVFP4-MoNE20 es una version comprimida del modelo multimodal y MoE Qwen4-35B-A3B de Alibaba Cloud, publicada por Red Hat AI en colaboracion con Nebius y Nvidia. Combina cuantizacion NVFP4 en los expertos enrutados con poda estructurada mediante MoNE (Mixture of Novices and Experts), una tecnica que sustituye expertos redundantes por aproximaciones de bajo coste computacional en lugar de eliminarlos por completo.

El resultado es un modelo con 20 % de escasez de expertos que reduce el numero de expertos completos que se ejecutan en tiempo de inferencia, lo que aumenta el throughput y permite alojar el modelo en menos GPU o liberar espacio para cache KV. El modelo conserva las capacidades del Qwen4-35B-A3B original: entrada de texto, imagen y video, con salida de texto, y una ventana de contexto de 262.144 tokens segun la configuracion de despliegue provista.

Es relevante ahora porque demuestra una via practica de compresion de MoE de gran escala con recuperacion casi total de precision en tareas agente (SWE-bench Verified al 99,0 % de recuperacion) y de razonamiento cientifico (GPQA Diamond al 101,0 %). Su publicacion coincide con el soporte especifico en vLLM (PR #77731) para ejecutar esta variante podada y cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (transformer MoE multimodal) |
| Parametros totales | 37.512.669.843 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible (el sufijo A3B del nombre base sugiere ~3B activos, no confirmado en la model card) |
| Longitud de contexto | 262.144 tokens (valor usado en el comando de despliegue) |
| Tipos de cuantizacion | NVFP4 en expertos enrutados; FP8 Block en lineales de atencion y expertos compartidos; escasez estructurada MoNE del 20 % |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors / llm-compressor) |
| Entrada / salida | Texto, imagen y video / texto |
| Tamano del repositorio | 41,0 GB |
| Libreria | transformers |
| Fecha de publicacion | 2026-12-25 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos (MoE) y capacidad multimodal para texto, imagen y video. Sobre ese modelo se aplica LLM-Compressor con el modificador `MoNePruningModifier(sparsity=0.20)`. MoNE calibra el modelo con un conjunto de datos y reemplaza expertos completos por "novices", aproximaciones de bajo coste computacional de los expertos originales. A diferencia de otros metodos de escasez de expertos como REAP, MoNE no se limita a eliminar expertos: reduce el numero de expertos completos que se ejecutan en tiempo de inferencia, con lo que obtiene mejoras reales de throughput y reduce el tamano del modelo.

La cuantizacion mixta aplica FP8 por bloques a las lineales de atencion y a los expertos compartidos, y NVFP4 a los expertos enrutados. La calibracion se realizo sobre una mezcla de dos conjuntos: RazorCal (2.048 muestras, 2.226.489 tokens) y Qwen4-35B-A3B-swesmith-traces (124 muestras, 2.500.064 tokens), lo que da un total de 4.726.553 tokens repartidos en una mezcla orientada a razonamiento general y trazas de ingenieria de software. El modelo se publica con los pesos en formato compressed-tensors y se recomienda su despliegue con la version de vLLM que incluye el PR #77731. No se detalla en la model card informacion sobre el entrenamiento original del modelo base (componentes de RLHF, DPO o datos de preentrenamiento).

## Capacidades

- Generacion de texto, razonamiento y respuestas conversacionales de multiples turnos.
- Procesamiento multimodal: entrada de texto, imagen y video con salida de texto (pipeline image-text-to-text).
- Razonamiento de tipo agente con modo de razonamiento configurable mediante `enable_thinking` y `reasoning_effort` (por ejemplo, `"xhigh"`).
- Soporte de tool calling y function calling nativo con el parser `qwen4` y `--enable-auto-tool-choice` en vLLM.
- Uso en tareas de ingenieria de software de tipo SWE-bench (resolucion de issues sobre repositorios reales, segun las trazas de calibracion).
- Razonamiento cientifico y tecnico de alta dificultad (GPQA Diamond).
- Ventana de contexto largo de hasta 262.144 tokens con cache de prefijos activada en el despliegue recomendado.
- Ejecucion en modo solo-modelo de lenguaje (`--language-model-only`) para despliegues de texto puro.

## Casos de uso

- Atencion al cliente automatizada multimodal: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 262.144 tokens de ventana, aceptando mensajes de texto e imagenes de producto o capturas, y manteniendo coherencia en hilos extensos.
- Agentes para resolucion de issues en software: dado que se calibro con trazas de SWE-smith y mantiene el 99,0 % de recuperacion en SWE-bench Verified, encaja en flujos de correccion de codigo y ejecucion de pruebas sobre repositorios reales con tool calling.
- Asistente de ingenieria con acceso a herramientas: el soporte nativo de function calling y agentes multi-paso permite integrarlo en pipelines de CI/CD para consultar logs, lanzar tareas o abrir pull requests.
- Analisis de documentos tecnicos con imagenes: al admitir entrada de imagen y video, resulta adecuado para revisar diagramas de arquitectura, capturas de paneles o paginas escaneadas junto con texto extenso en una misma sesion.
- Razonamiento cientifico asistido: los 86,9 % en GPQA Diamond (por encima del modelo base en el informe) lo hacen util para preguntas tecnicas de dominios STEM, con el modo de razonamiento en `xhigh`.
- Despliegue con presupuesto de VRAM limitado: la escasez del 20 % y la cuantizacion NVFP4 reducen el requisito de memoria frente al Qwen4-35B-A3B completo, lo que permite atender el servicio en un nodo con menos GPU o ampliar el cache KV para mayor concurrencia.
- Clasificacion y generacion de contenido sobre video corto: en tareas de resumen o extraccion de informacion de clips, la entrada de video se procesa directamente y devuelve texto estructurado.

## Benchmarks y rendimiento

| Benchmark | Qwen/Qwen4-35B-A3B | RedHatAI/Qwen4-35B-A3B-NVFP4-MoNE20 | Recuperacion |
|---|---:|---:|---:|
| GPQA Diamond (pass@1) | 85,9 % | 86,9 % | 101,0 % |
| MMLU-Pro (pass@1) | 85,6 % | 78,8 % | 92,0 % |
| SWE-bench Verified (pass@1) | 75,0 % | 74,2 % | 99,0 % |

El objetivo declarado por el autor era conservar el 95 % de recuperacion en tareas agente y el 90 % en el resto. El resultado cumple en SWE-bench (99,0 %) y GPQA (101,0 %), mientras que MMLU-Pro se queda en el 92,0 %, por debajo del umbral en tareas centradas en conocimiento. El autor atribuye esta diferencia a que la calibracion se oriento a razonamiento general y trazas de SWE-bench.

## Requisitos de hardware

- Tamano del repositorio: 41,0 GB de pesos en safetensors; la huella de VRAM depende de la cuantizacion y del cache KV.
- VRAM estimada: no se publica una cifra exacta en la model card; con la configuracion de despliegue sugerida (`--tensor-parallel-size 1`) y cuantizacion NVFP4/FP8, el autor indica haber disenado el modelo para caber en menos GPU que la version sin podar.
- GPU recomendadas: no disponible con detalle; NVFP4 requiere soporte de hardware de cuantizacion de cuarta generacion (familia NVIDIA Blackwell) segun la nomenclatura de la propia cuantizacion.
- Compatibilidad con GPU de consumo: no disponible; no se aportan pruebas sobre RTX 4090 u otras tarjetas consumer.
- Opciones de despliegue: vLLM (requiere el PR #77731), con los parametros recomendados `--tensor-parallel-size 1`, `--max-model-len 262144`, `--enable-prefix-caching`, `--reasoning-parser qwen4`, `--tool-call-parser qwen4`, `--enable-auto-tool-choice` y `--language-model-only`.
- Latencia y throughput estimados: no disponible; la model card solo afirma que la poda MoNE aumenta el throughput y reduce el numero de GPU necesarias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (MMLU-Pro / SWE-bench V. / GPQA D.) | Licencia | Formato |
|---|---:|---:|---|---|---|
| RedHatAI/Qwen4-35B-A3B-NVFP4-MoNE20 | 37,5 B totales | 262.144 | 78,8 % / 74,2 % / 86,9 % | Apache 2.0 | safetensors cuantizado NVFP4/FP8 |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible en esta ficha | 85,6 % / 75,0 % / 85,9 % | Apache 2.0 (heredada) | safetensors |
| Qwen/Qwen4-35B-A3B-NVFP4 (sin poda) | no disponible | no disponible | no disponible | no disponible | safetensors cuantizado |

No se dispone de datos en la informacion proporcionada para comparar con otras alternativas MoE de tamano similar. La comparativa mas directa es frente al modelo base, donde la variante MoNE20 pierde 6,8 puntos en MMLU-Pro, gana 1,0 punto en GPQA Diamond y pierde 0,8 puntos en SWE-bench Verified.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se reportan tasas especificas en la model card; el modelo mantiene el comportamiento del base pero con menor precision en conocimiento general (MMLU-Pro cae al 78,8 %).
- Sensibilidad a la calibracion: la poda MoNE depende fuertemente del conjunto de calibracion; con datos orientados a SWE y razonamiento general se degrade el rendimiento en conocimiento. Recomienda recalibrar con datos representativos del dominio objetivo.
- Idiomas soportados: no disponible; no hay informacion sobre idiomas ni evaluaciones multilingues para esta variante.
- Restricciones de licencia: Apache 2.0, uso comercial permitido con las obligaciones de la licencia (incluir aviso de copyright y la licencia en redistribuciones).
- Requiere una version especifica de vLLM: sin el PR #77731 no se garantiza el soporte correcto de la poda MoNE y la cuantizacion NVFP4.
- Soportes de hardware restringidos: NVFP4 puede no funcionar en GPU anteriores que carezcan de soporte para ese formato.
- Uso de `--language-model-only` en el ejemplo de despliegue implica que las capacidades de imagen y video pueden desactivarse segun como se sirva; no hay evaluacion publicada de capacidad multimodal para esta variante podada.
- Discrepancia de cifras de contexto: el valor de 262.144 tokens aparece en el comando de vLLM; no se indica si el modelo base tiene una ventana mayor o menor.
- No hay evaluaciones sobre seguridad, sesgos ni robustez adversarial en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/Qwen4-35B-A3B-NVFP4-MoNE20
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de calibracion RazorCal: https://huggingface.co/datasets/inference-optimization/RazorCal
- Dataset de calibracion SWE traces: https://huggingface.co/datasets/inference-optimization/Qwen4-35B-A3B-swesmith-traces
- Paper MoNE: https://arxiv.org/abs/2507.00390
- Paper RAZOR: https://arxiv.org/abs/2609.30465
- Paper SWE-smith: https://arxiv.org/abs/2504.21798
- PR de LLM-Compressor con los scripts de compresion: https://github.com/vllm-project/llm-compressor/pull/3745
- PR de vLLM con soporte recomendado: https://github.com/vllm-project/vllm/pull/77731
- Blog tecnico de Red Hat AI: anunciado como "coming soon" en la model card, sin URL disponible
- Diagrama de MoNE: https://cdn-uploads.huggingface.co/production/uploads/66885f61a9ee6373c77471de/Z_wY3369kr44oAkgwubL6.png
