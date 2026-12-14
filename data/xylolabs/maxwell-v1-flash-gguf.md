# Xylolabs/Maxwell-V1-Flash-GGUF

## Resumen

Maxwell-V1-Flash es un modelo de lenguaje de tipo mixture of experts (MoE) desarrollado por Maxwell (maxwell-model), distribuido bajo licencia Apache 2.0. La versión aquí descrita es la conversión a GGUF realizada por Xylolabs para su uso con llama.cpp, que cuantiza los pesos originales en formato BF16 a varios niveles de precisión (Q8_0, Q6_K, Q4_K_M, IQ4_XS y Q3_K_M). El modelo cuenta con aproximadamente 36.800 millones de parámetros totales según los metadatos del Hub, lo que lo sitúa en la gama de modelos de tamano medio-grande con activación dispersa.

La relevancia de esta ficha radica en que la versión GGUF permite ejecutar un modelo MoE de ~37B parámetros en hardware de consumo mediante offload parcial de expertos a RAM del sistema, algo imposible con los pesos BF16 originales. Xylolabs publica métricas de fidelidad de cuantización (divergencia KL y acuerdo top-1 frente a BF16) que permiten elegir el nivel de cuantización adecuado según el hardware disponible.

La model card no detalla la longitud de contexto nativa, los idiomas soportados ni la composición del dataset de entrenamiento del modelo base; estos datos no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mixture of experts (MoE); requiere soporte específico de llama.cpp (PR #32643) |
| Parametros totales | 36.810.559.422 (~36,8B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K tokens (configurado en los ejemplos de llama.cpp con `-c 32768`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ4_XS, Q3_K_M (imatrix incluida) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Maxwell-V1-Flash emplea una arquitectura transformer con mezcla de expertos (MoE), según los tags del repositorio y la necesidad de una implementación específica en llama.cpp (pull request #32643) para cargar la arquitectura. El modelo cuenta con aproximadamente 36,8 mil millones de parámetros totales, aunque la model card no especifica cuántos se activan por token ni el número de expertos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineación. La model card del repositorio GGUF remite al technical report del modelo original (enlace incluido en la sección de enlaces) para los detalles de entrenamiento, pero dichos datos no están presentes en la información proporcionada. La conversión a GGUF fue realizada por Xylolabs, que generó una matriz de importancia (imatrix) para mejorar la calidad de las cuantizaciones de baja precisión.

## Capacidades

- Generación de texto conversacional: la model card incluye la etiqueta "conversational" y los benchmarks de chat KL sugieren ajuste para diálogo multi-turno.
- Razonamiento y generación de texto general: pipeline declarado como text-generation.
- Soporte de plantillas de chat mediante `--jinja` en llama.cpp.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (visión, audio, thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional autoalojado: el modelo puede desplegarse con llama-server y `--jinja` para gestionar conversaciones multi-turno con hasta 32K tokens de contexto, adecuado para equipos que necesitan privacidad total sin depender de APIs externas.
- Inferencia en estación de trabajo con GPU de consumo: con el quant Q4_K_M (22,4 GB) cabe en una RTX 5090 (32 GB) o, mediante `--n-cpu-moe 40`, en una RTX 4090/3090 (24 GB) manteniendo los expertos en RAM del sistema, lo que permite ejecutar un MoE de ~37B en hardware de gama alta de consumo.
- Generación de texto por lotes en servidores con una sola GPU: con Q8_0 (39,3 GB) en una H100 (80 GB) o H200, el modelo puede servir peticiones concurrentes con fidelidad casi BF16 (KL de 0,0637 en WikiText-2, top-1 del 91,14%).
- Prototipado e investigación en entornos Apple Silicon: los quants Q8_0 caben en Mac Studio con memoria unificada de 128 GB o superior, permitiendo experimentación local con el modelo completo sin cuantización agresiva.
- Evaluación comparativa de técnicas de cuantización: la publicación de métricas KL y top-1 por nivel de cuantización convierte este repositorio en un caso de estudio útil para investigar el impacto de la cuantización en modelos MoE.
- Despliegue en clústeres pequeños con múltiples GPUs de 24 GB: el quant Q6_K (30,4 GB) puede repartirse entre dos GPUs de 24 GB (48 GB totales) manteniendo 32K de contexto con KV en f16.

## Benchmarks y rendimiento

La model card no incluye benchmarks de tareas estándar (MMLU, HumanEval, GSM8K, etc.). Sí publica métricas de fidelidad de cuantización frente a BF16:

| Quant | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 39,26 GB | 0,063726 | 91,14% | 0,028775 | 94,28% | 0,055147 | 89,94% |
| Q6_K | 30,37 GB | 0,109851 | 88,08% | 0,053008 | 91,80% | 0,093705 | 86,72% |
| Q4_K_M | 22,35 GB | 0,419570 | 77,00% | 0,229617 | 83,10% | 0,400551 | 74,33% |
| IQ4_XS | 19,88 GB | 0,518119 | 74,70% | 0,268583 | 81,61% | 0,464970 | 71,35% |
| Q3_K_M | 17,80 GB | 0,770046 | 70,12% | 0,465470 | 77,63% | 0,815610 | 64,75% |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 17,8 GB (Q3_K_M) y 39,3 GB (Q8_0) para los pesos; el contexto de 32K con KV en f16 añade memoria adicional no cuantificada en la model card.
- GPU recomendadas según la tabla del autor: RTX 5090 (32 GB) para Q4_K_M; RTX 6000 Ada o 2x24 GB para Q6_K; H100 (80 GB), H200, B200 o B300 para Q8_0.
- GPU de consumo: sí. RTX 4090/3090 (24 GB) con `--n-cpu-moe 40` (expertos en RAM del sistema) y Q4_K_M; RTX 5090 ejecuta Q4_K_M completo en VRAM.
- Apple Silicon: Mac Studio M5 Max (128 GB), M5 Ultra (256/512 GB) con Q8_0.
- Opciones de despliegue: llama.cpp (build 12603, commit `d890413af`, PR #32643) con llama-server; requiere compilación específica con `-DGGML_CUDA=ON` para GPU.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas del modelo base ni de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa rigurosa de rendimiento. A nivel de especificaciones:

| Modelo | Parametros totales | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Maxwell-V1-Flash (este) | ~36,8B (MoE) | 32K (configurado) | Apache 2.0 | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del modelo base; se desconoce su comportamiento en dominios sensibles.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay evaluaciones de factualidad en la información disponible.
- Los idiomas soportados no están documentados, lo que impide garantizar calidad fuera del inglés (u otros idiomas no especificados).
- El contexto nativo del modelo base no se declara; los 32K tokens son la configuración usada en los ejemplos, no necesariamente el máximo soportado.
- Requiere una compilación específica de llama.cpp (PR #32643) que puede no estar integrada en versiones estables; esto complica el despliegue en producción.
- Los quants Q2_K, Q4_K_S y Q5_K_M no están disponibles en este repositorio.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar la licencia del modelo base original y las condiciones de la conversión.
- La fidelidad de cuantización cae notablemente por debajo de Q4_K_M (top-1 del 77% en WikiText-2 frente al 91,14% de Q8_0), lo que puede afectar tareas sensibles a la precisión.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Maxwell-V1-Flash-GGUF
- Modelo base: https://huggingface.co/maxwell-model/Maxwell-V1-Flash
- Página oficial: https://maxwell-llm.ai/
- Playground: https://maxwell-llm.ai/playground
- Technical report: https://github.com/maxwell-model/Maxwell-V1-Flash/blob/main/Maxwell_v1_flash_tech_report.pdf
- Pull request de llama.cpp con soporte de arquitectura Maxwell: https://github.com/ggml-org/llama.cpp/pull/32643
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Benchmarks completos: https://huggingface.co/Xylolabs/Maxwell-V1-Flash-GGUF/blob/main/BENCHMARKS.md
