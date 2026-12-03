# Xylolabs/TML-d24-varloop-research-GGUF

## Resumen

TML-d24-varloop-research es un modelo multimodal de tipo image-text-to-text desarrollado por Thinking Machines, distribuido en formato GGUF por Xylolabs. Se trata de un modelo con arquitectura MoE (Mixture of Experts) y una innovación propietaria que el autor etiqueta como "inkling", con un total de 26.070.390.272 parámetros. La versión aquí descrita es una cuantización en NVFP4 preparada específicamente para llama.cpp, que incluye un proyector visual separado y omite el "MTP drafter" del modelo original.

La relevancia de esta ficha reside en que Xylolabs ha publicado dos variantes cuantizadas (NVFP4 y NVFP4-Lite) que logran una fidelidad muy alta respecto al modelo BF16 original: divergencia KL de 0,0026 en WikiText-2 para NVFP4 frente a 0,0188 de un Q4_K_M convencional de llama.cpp. Esto permite desplegar un modelo de 26B parámetros con capacidades multimodales en GPUs de consumo como la RTX 4090 (24 GB) con 32K de contexto, o en una RTX 5090 con 64K.

El modelo está publicado bajo licencia Apache 2.0, aunque el uso queda sujeto a la Model Acceptable Use Policy de Thinking Machines. El repositorio GGUF ocupa 41,5 GB e incluye los pesos cuantizados y dos proyectores visuales (BF16 y Q8_0). La model card no proporciona información sobre idiomas soportados ni sobre el dataset de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con innovación "inkling"; transformer multimodal image-text-to-text |
| Parametros totales | 26.070.390.272 (26,07B) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1M tokens según hardware (32K en 24 GB, 64K en 32 GB, 512K en 48 GB, 1M en 80 GB o más) |
| Tipos de cuantizacion | NVFP4 (22,92 GB), NVFP4-Lite (17,63 GB); proyectores visuales en BF16 (641,81 MB) y Q8_0 (345,91 MB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (sujeta a la Model Acceptable Use Policy de Thinking Machines) |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo image-text-to-text con arquitectura MoE, según las etiquetas del repositorio. La model card menciona una innovación denominada "inkling" y un componente "MTP drafter" (Multi-Token Prediction drafter) que la cuantización GGUF omite deliberadamente. También se referencia un parámetro de configuración `inkling2_loop.loop.count` cuyo valor por defecto es tres y que puede modificarse en tiempo de carga mediante `--override-kv`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La cuantización NVFP4 es el aspecto técnico más destacable de esta distribución. Xylolabs aplica escalas por experto (per-expert NVFP4 scales), lo que exige llama.cpp build `b12611` o posterior; versiones anteriores ignoran esas escalas y producen salidas incorrectas. La fidelidad respecto a BF16 es alta: KL de 0,0026 y top-1 del 97,8% en WikiText-2 para NVFP4, y KL de 0,0034 con top-1 del 97,6% para NVFP4-Lite, frente a KL de 0,0188 y top-1 del 94,2% del baseline Q4_K_M de llama.cpp.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de plantilla Jinja (`--jinja`).
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text) mediante el proyector visual separado.
- Modo solo texto: basta con omitir `--mmproj` y el fichero del proyector.
- Razonamiento multi-paso y uso como agente conversacional (etiqueta "conversational" y "endpoints_compatible").
- Compatibilidad con llama.cpp y llama-server, lo que facilita su integración en endpoints compatibles con OpenAI.
- Ajuste del número de bucles de razonamiento en tiempo de carga mediante `--override-kv inkling2_loop.loop.count=int:N`.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente multimodal en local para estaciones de trabajo con RTX 4090: cargando NVFP4-Lite (17,6 GB) con el proyector Q8_0 (345,91 MB) se obtiene un asistente que procesa imágenes y texto con 32K de contexto en 24 GB de VRAM, adecuado para análisis de capturas, diagramas o documentos escaneados.
- Procesamiento de documentos largos con contexto extendido: en una H100 (80 GB) o RTX PRO 6000 Blackwell (96 GB) el modelo admite hasta 1M de tokens de contexto, lo que permite resumir o consultar manuales técnicos, expedientes o bases de conocimiento extensas en una sola pasada.
- Despliegue en servidor compatible con OpenAI: mediante `llama-server --jinja` se expone un endpoint conversacional que puede sustituir a APIs propietarias en prototipos internos, aprovechando la etiqueta `endpoints_compatible` del repositorio.
- Análisis de imágenes en pipelines de investigación: el proyector visual BF16 (641,81 MB) ofrece mayor fidelidad para tareas de captioning, VQA o extracción de información de figuras científicas, mientras que el Q8_0 reduce memoria cuando el presupuesto de VRAM es ajustado.
- Razonamiento con profundidad configurable: el parámetro `inkling2_loop.loop.count` permite aumentar el número de bucles de razonamiento para tareas complejas (matemáticas, lógica) o reducirlo para minimizar latencia en tareas simples.
- Despliegue en hardware unificado (DGX Spark, Mac Studio M5 Max/Ultra): con memoria unificada de 128 a 512 GB se puede ejecutar NVFP4 con 1M de contexto sin GPU dedicada, útil para laboratorios que priorizan capacidad de contexto sobre throughput.
- Evaluación comparativa de cuantizaciones: los datos de KL y top-1 publicados permiten usar este repositorio como referencia para medir el impacto de NVFP4 frente a Q4_K_M en cargas multimodales.

## Benchmarks y rendimiento

La model card solo publica métricas de fidelidad de cuantización frente a BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Cuantización | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| NVFP4 | 22,92 GB | 0,0026 | 97,8% | 0,0142 | 96,9% | 0,0025 | 97,8% |
| NVFP4-Lite | 17,63 GB | 0,0034 | 97,6% | 0,0194 | 96,4% | 0,0030 | 97,4% |
| llama.cpp baseline Q4_K_M | 17,48 GB | 0,0188 | 94,2% | 0,0449 | 93,7% | 0,0137 | 94,9% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 17,6 GB (NVFP4-Lite) o 22,9 GB (NVFP4) para los pesos de texto, más 0,35 GB (proyector Q8_0) o 0,64 GB (proyector BF16) si se usa visión.
- RTX 4090 / RTX 3090 (24 GB): NVFP4-Lite con 32K de contexto.
- RTX 5090 (32 GB): NVFP4 con 64K de contexto.
- RTX 6000 Ada o 2 x 24 GB (48 GB): NVFP4 con 512K de contexto.
- H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), DGX Spark (128 GB unificada), Mac Studio M5 Max (128 GB unificada), H200 (141 GB), B200 (192 GB), Mac Studio M5 Ultra (256/512 GB unificada), B300 (288 GB): NVFP4 con 1M de contexto.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (NVFP4-Lite, 32K) y RTX 5090 (NVFP4, 64K).
- Opciones de despliegue: llama.cpp `b12611` o posterior (obligatorio por las escalas NVFP4 por experto), `llama-server` con `--jinja` y `--mmproj` para visión; Ollama, vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TML-d24-varloop-research (NVFP4) | 26,07B (MoE) | Hasta 1M según hardware | NVFP4, NVFP4-Lite | Apache 2.0 | Hugging Face (Xylolabs) |
| TML-d24-varloop-research (Q4_K_M baseline) | 26,07B (MoE) | No disponible | Q4_K_M | Apache 2.0 | Referencia en la model card |
| thinkingmachines/TML-d24-varloop-research (base) | 26,07B (MoE) | No disponible | BF16 (safetensors) | Apache 2.0 | Hugging Face (Thinking Machines) |

No se dispone de información sobre otros modelos comparables de la misma categoría (multimodales MoE de ~26B) en la documentación proporcionada.

## Limitaciones y advertencias

- Requiere llama.cpp `b12611` o posterior: versiones anteriores ignoran las escalas NVFP4 por experto y generan salidas incorrectas.
- El "MTP drafter" del modelo base se omite en esta conversión, por lo que no se dispone de decodificación especulativa con ese componente.
- El número de bucles de razonamiento por defecto es tres; valores distintos deben fijarse explícitamente con `--override-kv` y pueden alterar el comportamiento respecto al modelo original.
- La licencia Apache 2.0 se acompaña de la Model Acceptable Use Policy de Thinking Machines, que impone restricciones adicionales al uso comercial.
- No hay información sobre sesgos, tasas de alucinación ni idiomas soportados en la documentación disponible.
- La ventana de contexto efectiva depende del hardware: 32K en 24 GB, 64K en 32 GB, 512K en 48 GB y 1M solo con 80 GB o más.
- Los datos de fidelidad publicados (KL, top-1) se refieren a la cuantización, no al rendimiento en tareas; no deben interpretarse como benchmarks de capacidad.
- El repositorio tiene 0 likes y 6.350 descargas en el momento de la consulta, lo que limita la validación comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/TML-d24-varloop-research-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Licencia: https://huggingface.co/Xylolabs/TML-d24-varloop-research-GGUF/blob/main/LICENSE
- Model Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de herramientas de cuantización Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Gráfico KL por tamaño: https://huggingface.co/Xylolabs/TML-d24-varloop-research-GGUF/resolve/main/mean-kl-by-size-dark.png
- Gráfico top-1 por tamaño: https://huggingface.co/Xylolabs/TML-d24-varloop-research-GGUF/resolve/main/top1-by-size-dark.png
