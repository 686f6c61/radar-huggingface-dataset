# Xylolabs/Qwen3-4B-GGUF

## Resumen

Xylolabs/Qwen3-4B-GGUF es un repositorio de cuantizaciones en formato GGUF del modelo Qwen/Qwen3-4B, publicado por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo base Qwen3-4B es un transformer denso de 4.022.468.096 parámetros (aproximadamente 4B) desarrollado por el equipo Qwen de Alibaba, orientado a generación de texto conversacional y razonamiento, con soporte de etiquetas think para modos de pensamiento.

La relevancia de esta ficha radica en que ofrece cuantizaciones con métricas de degradación publicadas (KL divergence y top-1 agreement frente a los pesos BF16 de referencia) sobre WikiText-2 y un conjunto held-out, lo que permite a desarrolladores elegir el nivel de compresión en función de su presupuesto de VRAM. El repositorio incluye desde Q8_0 (4.280 GB) hasta IQ3_XXS (1.670 GB), además de sidecars imatrix para cuantizaciones de baja precisión.

La licencia es Apache 2.0, lo que facilita el uso comercial, y el modelo está etiquetado para inglés y coreano, aunque el modelo base Qwen3 tiene cobertura multilingüe más amplia. El repositorio acumula 11.623 descargas y ocupa 19,3 GB en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | hasta 32K segun la model card (ejemplo de ejecucion con -c 8192) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ3_XXS |
| Idiomas soportados | en, ko (etiquetados en el Hub) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con sidecars imatrix: Qwen3-4B-2m.imatrix y Qwen3-4B-imat.imatrix, 7,75 MB cada uno) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B es un transformer denso de aproximadamente 4.000 millones de parámetros. Esta ficha corresponde a una conversión y cuantización a GGUF realizada por Xylolabs a partir de los pesos BF16 originales de Qwen/Qwen3-4B, por lo que la arquitectura, los datos de entrenamiento y el proceso de alineación (RLHF/DPO) son los del modelo base y no se detallan en la model card de esta cuantización. La model card remite a la ficha original de Qwen3-4B para el informe técnico.

La innovación técnica destacable de este repositorio es el proceso de cuantización: se publican métricas de fidelidad (KL divergence y top-1 agreement) frente a los pesos BF16 de referencia, tanto en WikiText-2 como en un conjunto held-out y en un conjunto de chat. Para la cuantización IQ3_XXS se indica que los pesos se optimizaron con una implementación propia de GSQ (Gumbel-softmax code search) del IST Austria, con la escala de salida calibrada. También se proporcionan ficheros imatrix como sidecars para mejorar las cuantizaciones de baja precisión.

## Capacidades

- Generación de texto conversacional y razonamiento, con soporte de etiquetas think para modos de pensamiento del modelo base Qwen3.
- Generación de código y matemáticas (capacidades heredadas de Qwen3-4B; no se detallan benchmarks en esta ficha).
- Soporte de tool calling / function calling y uso en agentes multi-paso (capacidad del modelo base Qwen3, no verificada específicamente en esta cuantización).
- Capacidades multilingües: etiquetado para inglés y coreano en el Hub; el modelo base Qwen3 cubre más idiomas.
- Ejecución en llama.cpp con soporte de plantilla Jinja (`--jinja`) y servidor compatible con la API de llama-server.
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Asistente conversacional local en portátil o sobremesa: con la cuantización Q4_K_M (2,493 GB) el modelo cabe en GPU consumer de 8 GB o menos y permite conversaciones multi-turno con contexto de hasta 8K-32K tokens, adecuado para uso personal sin conexión.
- Atención al cliente automatizada en entornos con presupuesto de VRAM limitado: desplegando Q5_K_M (2,890 GB) en una RTX 4060 Ti o similar se obtiene un asistente con contexto de 8K tokens que gestiona conversaciones multi-turno con baja latencia.
- Generación de código en pipelines de CI/CD: usando Q8_0 (4,280 GB) en una GPU de 24 GB se maximiza la fidelidad frente a BF16 (top-1 98,407% en WikiText-2) para tareas de autocompletado y revisión de código.
- Prototipado de agentes con tool calling: el modelo puede integrarse en frameworks de agentes mediante llama-server y la plantilla Jinja, ejecutando llamadas a funciones en flujos multi-paso.
- Procesamiento de documentos en coreano e inglés: el etiquetado de idiomas permite usar el modelo para resumen y extracción en esos dos idiomas en aplicaciones de back-office.
- Evaluación de cuantizaciones en investigación: las métricas KL y top-1 publicadas permiten comparar el impacto de la compresión en un modelo de 4B, útil para estudios de eficiencia de inferencia.
- Despliegue en Apple Silicon: la model card indica que el modelo cabe en Macs con Apple Silicon a hasta 32K de contexto usando Q8_0 (4,3 GB), lo que habilita asistentes locales en macOS.

## Benchmarks y rendimiento

Métricas de fidelidad de cuantización publicadas en la model card (referencia: pesos BF16):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 4,280 GB | 0,001566 | 98,407% | 0,001625 | 98,147% |
| Q6_K | 3,306 GB | 0,006034 | 96,887% | 0,006976 | 96,676% |
| Q5_K_M | 2,890 GB | 0,011236 | 95,456% | 0,010252 | 95,980% |
| Q4_K_M | 2,493 GB | 0,028130 | 93,319% | 0,021732 | 93,912% |
| Q4_K_S | 2,383 GB | 0,035409 | 92,495% | 0,028137 | 93,284% |
| IQ4_XS | 2,271 GB | 0,048621 | 91,529% | 0,037710 | 92,441% |
| IQ3_XXS | 1,670 GB | 0,198634 | 82,760% | 0,183483 | 82,931% |

Métricas en conjunto de chat:

| Cuantizacion | Tamano | Chat KL | Chat top-1 |
|---|---:|---:|---:|
| Q8_0 | 4,280 GB | 0,001453 | 98,686% |
| Q6_K | 3,306 GB | 0,006422 | 97,627% |
| Q4_K_M | 2,493 GB | 0,028130 | 93,319% |
| Q4_K_S | 2,383 GB | 0,035409 | 92,495% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,7 GB (IQ3_XXS) y 4,3 GB (Q8_0) solo para los pesos; añadir overhead de contexto KV (crece con la longitud de contexto, hasta 32K).
- GPU recomendadas: la model card indica que el modelo cabe en GPUs de 24 GB o más y en Apple Silicon a hasta 32K de contexto con Q8_0 (4,3 GB).
- Cabe en GPU consumer: sí, con cuantizaciones Q4_K_M (2,493 GB), Q4_K_S (2,383 GB) o IQ4_XS (2,271 GB) en GPUs de 6-8 GB; Q8_0 requiere al menos 8 GB de VRAM efectiva.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server) con CUDA, Metal o CPU; requiere la versión `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior. Ejemplo de la model card: `llama-cli -m Qwen3-4B-Q5_K_M.gguf --jinja -c 8192 -ngl 99`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizaciones | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/Qwen3-4B-GGUF | 4,02B | hasta 32K | Q8_0 a IQ3_XXS | Apache 2.0 | Hugging Face, 11.623 descargas |
| Qwen/Qwen3-4B (original) | 4,02B | no disponible en esta ficha | pesos BF16/FP | Apache 2.0 | Hugging Face (modelo base) |
| Otras cuantizaciones GGUF de Qwen3-4B | 4,02B | no disponible | GGUF estándar | según autor | Hugging Face |

No se dispone de datos comparativos de rendimiento con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: inherente al modelo base Qwen3-4B; no se documenta mitigación específica en esta cuantización.
- Sesgos conocidos: no documentados en la model card de esta cuantización; deben asumirse los del modelo base Qwen3-4B.
- Limitaciones de idioma: el Hub etiqueta solo inglés y coreano; el rendimiento en otros idiomas no está verificado en esta ficha.
- Restricciones de licencia: Apache 2.0 permite uso comercial; la model card indica que la licencia se copia en `LICENSE` y que Xylolabs realizó la conversión a GGUF y la cuantización.
- Caveat de producción: las cuantizaciones de baja precisión (IQ3_XXS, IQ4_XS) muestran una degradación significativa (IQ3_XXS: top-1 82,760% en WikiText-2, KL 0,198634), por lo que no se recomiendan para tareas sensibles a la fidelidad; para producción se sugiere Q5_K_M o superior.
- Requiere una versión específica de llama.cpp (`cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior) para funcionar correctamente.
- El contexto máximo de 32K citado en la model card está asociado a Q8_0 en hardware de 24 GB+; en cuantizaciones menores o hardware más limitado el contexto efectivo puede ser menor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- BENCHMARKS.md (referenciado en la model card): ./BENCHMARKS.md
- Imágenes de métricas (referenciadas): accuracy-mean-kl-dark.png, accuracy-top1-dark.png
- Repositorio Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
