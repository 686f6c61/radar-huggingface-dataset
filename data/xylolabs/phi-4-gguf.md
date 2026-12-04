# Xylolabs/phi-4-GGUF

## Resumen

phi-4-GGUF es una distribución de cuantizaciones GGUF del modelo microsoft/phi-4, publicada por Xylolabs. El modelo base es un transformer denso de 14.659.507.200 parámetros (aproximadamente 14,7 mil millones) desarrollado por Microsoft, orientado a generación de texto y razonamiento. Esta versión GGUF permite ejecutar el modelo con llama.cpp sobre CUDA, Metal o CPU, lo que lo hace desplegable en hardware de consumo y estaciones de trabajo sin necesidad de infraestructura de datacenter.

El repositorio incluye cuatro niveles de cuantización (Q5_K_M, Q4_K_M, IQ4_XS e IQ4_XS con importance matrix) junto con la matriz de importancia `phi-4.imatrix` empleada para generar los niveles IQ. La model card documenta métricas de fidelidad frente a BF16 (divergencia KL sobre WikiText-2 y un conjunto held-out, además de agreement top-1), lo que permite elegir el archivo en función del compromiso entre tamaño, calidad y memoria disponible.

Es relevante ahora porque ofrece una vía práctica de llevar un modelo de 14,7B a GPUs de 24 GB o a equipos con memoria unificada, con datos medidos de rendimiento y calidad de cuantización. La licencia MIT del repositorio facilita su integración en productos y pipelines, y el soporte de llama-server lo hace compatible con despliegues locales y endpoints compatibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base microsoft/phi-4); pesos distribuidos en formato GGUF para llama.cpp |
| Parámetros totales | 14.659.507.200 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 16K según la tabla de hardware de la model card; los ejemplos de ejecución usan `-c 8192` |
| Tipos de cuantización | Q5_K_M, Q4_K_M, IQ4_XS, IQ4_XS-imat (con importance matrix); la model card también referencia Q8_0, Q6_K, Q3_K_M, Q2_K y Q2_K_L de otros autores con fines comparativos |
| Idiomas soportados | Inglés (en), coreano (ko) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); el modelo base original se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo base microsoft/phi-4 es un transformer denso de aproximadamente 14,7B parámetros. La información disponible en esta ficha no detalla la composición del dataset de entrenamiento, el número de tokens, ni si hubo etapas de RLHF o DPO; esos datos corresponden a la model card original de Microsoft, que no se incluye en la información proporcionada. La model card de esta distribución se limita a indicar que Xylolabs convirtió los pesos a GGUF y los cuantizó, citando la release original de Microsoft para la referencia técnica.

La innovación destacable de esta distribución es el proceso de cuantización con importance matrix (`phi-4.imatrix`, 10,70 MB), que se usa para generar los niveles IQ4_XS. La model card publica métricas de fidelidad frente a BF16: por ejemplo, Q5_K_M alcanza un agreement top-1 del 96,270% en WikiText-2 y del 97,118% en held-out, mientras que Q4_K_M baja al 94,039% y 94,725% respectivamente. IQ4_XS-imat mejora ligeramente a IQ4_XS en ambas métricas (93,598% frente a 93,539% en WikiText-2; 94,471% frente a 94,412% en held-out) con un tamaño ligeramente menor.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de plantilla de chat vía `--jinja` en llama.cpp.
- Razonamiento y resolución de problemas de tipo matemático y lógico, heredados del modelo base phi-4.
- Generación de código y tareas de programación, según las capacidades del modelo base.
- Soporte multilingüe limitado a inglés y coreano según los metadatos del repositorio.
- Ejecución local en CUDA, Metal y CPU mediante llama.cpp, con `llama-cli` y `llama-server`.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que permite exponer el modelo como servicio HTTP.
- No se documentan en la información disponible capacidades de visión, audio, tool calling nativo ni modo de razonamiento extendido (thinking mode) específicas de esta distribución.

## Casos de uso

- Asistente conversacional local: con Q5_K_M (10,5 GB) el modelo cabe en una RTX 4090 de 24 GB y permite conversaciones multi-turno con hasta 16K de contexto, útil para prototipos y demos sin depender de la nube.
- Generación de código en estaciones de trabajo: los 14,7B parámetros y la licencia MIT permiten integrar el modelo en editores o scripts locales para autocompletado y explicación de código, con `llama-server` como backend HTTP.
- Procesamiento de documentos en inglés y coreano: la ventana de 16K permite resumir y extraer información de documentos de longitud media en esos dos idiomas.
- Despliegue en hardware con memoria unificada: en Mac Studio con 128 GB o DGX Spark, el archivo Q5_K_M se ejecuta con contexto de 16K, adecuado para entornos de desarrollo sin GPU dedicada.
- Evaluación y benchmarking de cuantizaciones: la matriz de importancia y las métricas KL/top-1 publicadas permiten reproducir y comparar la pérdida de calidad entre niveles de cuantización en pipelines de investigación.
- Servicio de inferencia de bajo coste: con un throughput medido de 174,38 tok/s en generación (H200, Q4_K_M, profundidad 0) y 160,57 tok/s a profundidad 4096, es viable para cargas interactivas de un solo usuario o baja concurrencia.
- Fine-tuning y experimentación: al ser una distribución GGUF del modelo base, sirve como referencia para validar que las cuantizaciones mantienen el comportamiento esperado antes de desplegar variantes ajustadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye métricas de fidelidad de cuantización frente a BF16:

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q5_K_M | 10,500 GB | 0,005030 | 96,270% | 0,003265 | 97,118% |
| Q4_K_M | 9,059 GB | 0,016550 | 94,039% | 0,012006 | 94,725% |
| IQ4_XS | 8,259 GB | 0,018695 | 93,539% | 0,013586 | 94,412% |
| IQ4_XS-imat | 8,187 GB | 0,017889 | 93,598% | 0,012414 | 94,471% |

Rendimiento medido en la model card:

| Hardware | Runtime | Archivo | Generación | Contexto |
|---|---|---|---:|---:|
| NVIDIA H200, 141 GB, 1 GPU | llama-bench b12360, CUDA 12.8 | phi-4-Q4_K_M.gguf | 174,38 ± 0,38 tok/s (profundidad 0) | batch 1, flash attention, f16 KV, `-ngl 99` |
| NVIDIA H200, 141 GB, 1 GPU | llama-bench b12360, CUDA 12.8 | phi-4-Q4_K_M.gguf | 160,57 ± 0,27 tok/s (profundidad 4096) | batch 1, flash attention, f16 KV, `-ngl 99` |

## Requisitos de hardware

- VRAM estimada: aproximadamente 8,2 GB para IQ4_XS-imat, 9,1 GB para Q4_K_M y 10,5 GB para Q5_K_M, sin contar el espacio de la caché KV.
- GPUs recomendadas por la model card: RTX 4090/3090 (24 GB) y RTX 5090 (32 GB) con Q5_K_M y contexto de 16K; RTX 6000 Ada o 2 x 24 GB (48 GB); H100 (80 GB), H200 (141 GB), B200 (192 GB) y B300 (288 GB).
- Cabe en GPU de consumo: sí, con Q5_K_M en una RTX 4090 de 24 GB según la tabla del autor; los niveles IQ4_XS y Q4_K_M reducen aún más el requisito.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB), Mac Studio M5 Ultra (256 GB y 512 GB) y RTX PRO 6000 Blackwell (96 GB) figuran como compatibles con Q5_K_M y contexto de 16K.
- Opciones de despliegue: llama.cpp (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o superior), con `llama-cli` y `llama-server`; la model card no menciona otros runtimes como vLLM, TGI u Ollama.
- Latencia y throughput: 174,38 tok/s de generación a profundidad 0 y 160,57 tok/s a profundidad 4096 en una H200 con Q4_K_M; no se publican datos de prompt processing ni de otras GPUs.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---:|---|---|---|---|
| Xylolabs/phi-4-GGUF (esta ficha) | 14,66B | 16K | MIT | GGUF (Q5_K_M, Q4_K_M, IQ4_XS, IQ4_XS-imat) | Métricas de fidelidad y velocidad publicadas |
| microsoft/phi-4 | 14,66B | No disponible en la información proporcionada | No disponible en la información proporcionada | Safetensors (modelo base) | Referencia BF16 de la que derivan las cuantizaciones |
| Cuantizaciones de terceros citadas (Unsloth, llama.cpp) | 14,66B | No disponible | No disponible | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K, Q2_K_L) | Usadas como comparación de KL y top-1 en la model card |

No se dispone de información sobre otros modelos de la misma categoría (por ejemplo, alternativas de ~14B de otros fabricantes) en los datos proporcionados; esa comparación queda como no disponible.

## Limitaciones y advertencias

- Idiomas: los metadatos solo declaran inglés y coreano; el rendimiento en castellano no está documentado y puede degradarse.
- Contexto: la tabla de hardware recomienda 16K, pero los ejemplos de ejecución usan `-c 8192`; conviene validar el comportamiento en contextos largos antes de producción.
- Alucinación: no se publican evaluaciones de veracidad ni de tasas de alucinación en la información disponible; como todo modelo generativo, requiere verificación en dominios factuales.
- Sesgos: no se documentan análisis de sesgo en la model card de esta distribución; los sesgos del modelo base no se detallan en la información proporcionada.
- Licencia: el repositorio declara MIT, pero la model card remite a la release original de Microsoft para la cita y las condiciones del modelo base; conviene revisar la licencia de microsoft/phi-4 antes de uso comercial.
- Compatibilidad: requiere llama.cpp en el commit indicado o superior; versiones anteriores pueden no cargar correctamente los archivos.
- Calidad en cuantizaciones bajas: Q3_K_M y Q2_K muestran caídas notables de agreement top-1 (89,721% y 79,216% en WikiText-2 respectivamente), por lo que no se recomiendan para tareas sensibles a la precisión.
- Sin soporte documentado de tool calling, visión o modo de razonamiento extendido en esta distribución; no asumir esas capacidades sin verificación empírica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/phi-4-GGUF
- Modelo base: https://huggingface.co/microsoft/phi-4
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit de llama.cpp referenciado: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Licencia del repositorio: https://huggingface.co/Xylolabs/phi-4-GGUF/blob/main/LICENSE
- Gráfico de KL media por tamaño: https://huggingface.co/Xylolabs/phi-4-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Gráfico de agreement top-1: https://huggingface.co/Xylolabs/phi-4-GGUF/resolve/main/accuracy-top1-dark.png
