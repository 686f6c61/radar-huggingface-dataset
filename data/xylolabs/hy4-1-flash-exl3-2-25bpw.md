# Xylolabs/Hy4.1-flash-EXL3-2.25bpw

## Resumen

Hy4.1-flash-EXL3-2.25bpw es la cuantización EXL3 a 2,25 bits por peso (bpw) del modelo multimodal Hy4.1-flash de Tencent, publicada por Xylolabs el 24 de diciembre de 2026. Se distribuye en formato ExLlamaV3 y está pensada para su uso con ExLlamaV3 y TabbyAPI en escenarios con memoria muy limitada, manteniendo la entrada de texto e imagen del modelo base.

El modelo original es un MoE multimodal de 220.000 millones de parámetros totales, de los que 64.000 millones corresponden a parámetros Engram y solo 12.000 millones están activos, según la model card de Tencent. La cuantización ocupa 74,5 GB en disco, 17,5 GB menos que el GGUF IQ2_M de la misma autora, con una divergencia KL inferior sobre respuestas propias (0,0975 frente a 0,1084).

Su relevancia radica en hacer viable un MoE de este tamaño en infraestructura de una sola GPU: el autor reporta 51 GB de VRAM en GPU, 53 GB con contexto de 131.072 tokens y 25 GB adicionales en SSD para el fichero `ngram_embedding.safetensors`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal con parámetros Engram; detalles internos no disponibles en la información proporcionada |
| Parametros totales | 24.657.927.245 según metadatos del Hub (parciales respecto de los 220B del modelo base informados por Tencent) |
| Parametros activos | 12B (modelo base Hy4.1-flash, según su model card) |
| Longitud de contexto | Soportada al menos hasta 131.072 tokens en ExLlamaV3 (configuración de ejemplo a 32.768) |
| Tipos de cuantizacion | EXL3 a 2,25 bpw (2 bits); variantes de la autora disponibles en 3,0 y 4,0 bpw |
| Idiomas soportados | Inglés y chino (en, zh) |
| Licencia | Tencent Hy License, Version 1.0 (etiquetada como "other") |
| Formato de pesos | safetensors (EXL3, librería exllamav3) |

## Arquitectura y entrenamiento

Hy4.1-flash es un modelo MoE de Tencent con 220B parámetros totales, de los cuales 64B son parámetros Engram y 12B están activos por token. El pipeline es `image-text-to-text`, por lo que acepta texto e imágenes, y la model card del modelo base cita mejoras en trabajo de conocimiento cotidiano, desarrollo frontend y uso de ordenador (computer use). La información proporcionada no detalla la composición del dataset de entrenamiento, el número de tokens, ni si hubo fases de RLHF o DPO.

La cuantización de Xylolabs se realizó con ExLlamaV3 y se evaluó midiendo la divergencia KL y la concordancia Top-1 frente al modelo BF16 en una H200. El resultado disuelve un MoE de 220B en un repositorio de 74,5 GB que puede cargarse en una GPU de 80 GB o, con contexto reducido, en configuraciones de memoria ajustadas. La model card menciona además soporte de decodificación especulativa mediante DFly2.1 en el modelo original, y la cuantización conserva la capacidad de modo pensamiento (reasoning) controlable mediante `reasoning_effort`.

## Capacidades

- Generación de texto conversacional con modo pensamiento activable o desactivable (`reasoning_effort`: `no_think`).
- Comprensión de imagen y texto conjuntamente (pipeline image-text-to-text), con soporte en TabbyAPI mediante `--vision true`.
- Razonamiento extendido y tareas de conocimiento cotidiano, según la model card de Tencent.
- Desarrollo frontend y uso de ordenador (computer use), citados como mejoras clave del modelo base.
- Capacidades multilingües limitadas a inglés y chino.
- Integración con API compatible con OpenAI del servidor TabbyAPI.

## Casos de uso

- Asistente conversacional multimodal en local: gracias al soporte de texto e imagen, puede atender consultas sobre capturas de pantalla o documentos escaneados sin enviar datos a servicios externos.
- Automatización de computer use en entornos restringidos: el modelo base cita el uso de ordenador como mejora clave, por lo que puede pilotar agentes que interactúan con interfaces gráficas.
- Generación y revisión de código frontend: la model card de Tencent destaca mejoras específicas en desarrollo frontend, lo que permite usarlo como asistente de UI/HTML/CSS en flujos de trabajo en local.
- Agentes multi-turno con contexto largo: con ventana de hasta 131.072 tokens y 12B activos, es adecuado para pipelines de agentes que mantienen historial extenso sin disparar el consumo de VRAM.
- Procesamiento documental en entornos con una sola GPU: la cuantización ocupa 51 GB en GPU, de modo que una estación con una GPU de 80 GB puede alojar un MoE de 220B para extracción y resumen de documentos.
- Aplicaciones bilingües inglés-chino: el soporte nativo de ambos idiomas permite atención al cliente o traducción técnica sin modelos adicionales.
- Experimentación en investigación con memoria limitada: la comparativa KL/Top-1 frente a BF16 permite medir el impacto de la cuantización a 2,25 bpw en tareas de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card incluye datos de fidelidad de cuantización frente al modelo BF16 en H200:

| Cuantizacion | Tamano | KL respuestas propias | KL WikiText-2 | KL held-out | Top-1 |
|---|---:|---:|---:|---:|---:|
| EXL3 4.0 bpw | 114,7 GB | 0,0150 | 0,0287 | 0,0319 | 97,4% |
| GGUF IQ3_XXS | 100,5 GB | 0,0437 | 0,0730 | 0,0701 | 95,6% |
| EXL3 3.0 bpw | 96,2 GB | 0,0421 | 0,0733 | 0,0655 | 95,7% |
| GGUF IQ2_M | 91,9 GB | 0,1084 | 0,1554 | 0,1379 | 93,6% |
| EXL3 2.25 bpw (esta ficha) | 74,4 GB | 0,0975 | 0,1433 | 0,1451 | 93,5% |

## Requisitos de hardware

- VRAM estimada: 51 GB en GPU para la carga base; 53 GB con contexto de 131.072 tokens, según el autor.
- Almacenamiento adicional: 25 GB en SSD para `ngram_embedding.safetensors`, o habilitar `--ngram-ram true` para cargarlo en RAM.
- GPU recomendadas: tarjetas con al menos 64 GB de VRAM efectiva (H200, H100 NVL, A100 80 GB); no cabe en GPU de consumo de 24 o 32 GB.
- Alternativas para GPU de consumo: para tarjetas de 24 GB con 64 GB de RAM, la autora recomienda el GGUF IQ3_XXS; para 32 GB, IQ3_S (calculado, no ejecutado).
- Despliegue: ExLlamaV3 v1.7.5 o superior y TabbyAPI, servidor en `http://127.0.0.1:5000/v1`; el modelo base cuenta con soporte en vLLM y SGLang, aunque la cuantización EXL3 está orientada a ExLlamaV3/TabbyAPI.
- Latencia y throughput: no disponible en la información proporcionada; el autor remite a BENCHMARKS.md del repositorio.

## Comparativa con modelos similares

| Modelo | Tamano | KL respuestas propias | Top-1 | Licencia |
|---|---:|---:|---:|---|
| Xylolabs EXL3 2.25 bpw | 74,4 GB | 0,0975 | 93,5% | Tencent Hy License 1.0 |
| Xylolabs GGUF IQ2_M | 91,9 GB | 0,1084 | 93,6% | Tencent Hy License 1.0 |
| Xylolabs EXL3 3.0 bpw | 96,2 GB | 0,0421 | 95,7% | Tencent Hy License 1.0 |
| Otro archivo público de 2,0 bpw | 60,8 GB | entre 43 y 61% peor KL que EXL3 2.25 bpw | no disponible | no disponible |

La comparativa se limita a las variantes publicadas por la misma autora y a un archivo público de 2,0 bpw citado en la model card; no hay datos de modelos de otras familias en la información disponible.

## Limitaciones y advertencias

- La cuantización a 2,25 bpw degrada la fidelidad respecto al BF16: KL de 0,0975 sobre respuestas propias y Top-1 del 93,5%, con un rendimiento esperado por debajo de las variantes de 3,0 bpw o 4,0 bpw.
- Idiomas limitados a inglés y chino; el modelo no declara soporte en castellano.
- Riesgo de alucinación inherente a los MoE de gran escala, agravado por la cuantización agresiva; se recomienda validación en producción.
- La ficha no incluye los resultados de benchmarks del modelo base, por lo que el rendimiento en tareas concretas no está verificable en esta información.
- Licencia Tencent Hy License, Version 1.0: "other" con restricciones específicas que deben revisarse en el fichero LICENSE antes de uso comercial.
- Requiere ExLlamaV3 v1.7.5 o superior; no es directamente utilizable en vLLM, SGLang ni llama.cpp en este formato.
- Los 64B parámetros Engram y los 12B activos están informados por Tencent, pero el repositorio de la cuantización solo refleja 24,6B parámetros en sus metadatos; conviene verificar el contenido de los safetensors antes de dimensionar hardware.

## Enlaces

- Modelo cuantizado: https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-2.25bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Otras variantes de la autora: https://huggingface.co/Xylolabs/models?search=Hy4.1-flash
- Guía de ejecución: https://modelzoo.xylolabs.com/m/hy4.1-flash-exl3-2.25bpw/
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Versión GGUF: https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF
- README en chino del modelo base: https://huggingface.co/tencent/Hy4.1-flash/blob/main/README_CN.md
- Web oficial: https://hy.tencent.ai/research/hy4-flash
- GitHub del modelo base: https://github.com/Tencent-Hunyuan/Hy4.1-flash
- ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash
- AtomGit: https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash
