# Xylolabs/Qwen3-4B-GGUF

## Resumen

Xylolabs/Qwen3-4B-GGUF es la versión cuantizada en formato GGUF del modelo Qwen3-4B, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo base cuenta con 4.022.468.096 parámetros (aproximadamente 4B), está orientado a generación de texto conversacional y mantiene la licencia Apache 2.0 del original.

La relevancia de esta ficha radica en que ofrece cuantizaciones optimizadas con imatrix y calibración específica (incluida una implementación propia de GSQ para IQ3_XXS), con métricas de divergencia KL y acuerdo top-1 publicadas por el autor frente a los pesos BF16 de referencia. Esto permite desplegar un modelo de 4B en GPUs de 8 GB o en Apple Silicon con contextos de hasta 32K, algo inviable con los pesos completos.

El repositorio ocupa 19,3 GB e incluye múltiples niveles de cuantización (Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ3_XXS) junto con ficheros imatrix. Los idiomas declarados son inglés y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), no disponible el detalle completo en la informacion proporcionada |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 32K segun la model card (ejemplo de ejecucion con `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ3_XXS |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Se trata de una conversión a GGUF y cuantización de los pesos de Qwen/Qwen3-4B, cuyo detalle arquitectónico completo (número de capas, cabezas de atención, dimensión del modelo) no se incluye en la información proporcionada. El modelo base es un transformer de 4.022.468.096 parámetros entrenado por el equipo de Qwen; la model card remite al informe técnico original para la descripción del entrenamiento y la cita.

La innovación destacable de esta publicación es el proceso de cuantización: el autor emplea ficheros imatrix (`Qwen3-4B-2m.imatrix` y `Qwen3-4B-imat.imatrix`, 7,75 MB cada uno) y, para IQ3_XXS, una implementación propia de GSQ (Gumbel-softmax code search) del IST Austria con calibración de la escala de salida. Los pesos de referencia usados para evaluar la precisión fueron BF16.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de plantilla de chat vía `--jinja` en llama.cpp.
- Razonamiento y matemáticas: capacidades heredadas del modelo base Qwen3-4B (no se detallan métricas en la información disponible).
- Generación de código: heredada del modelo base; no se aportan benchmarks específicos en esta ficha.
- Capacidades multilingües limitadas a inglés y coreano según los metadatos declarados.
- Ejecución local en GPU (CUDA), Apple Silicon (Metal) y CPU mediante llama.cpp.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se declara soporte de visión, audio ni tool calling en la información proporcionada.

## Casos de uso

- Asistente conversacional local en estación de trabajo: con Q4_K_M (2,493 GB) o Q5_K_M (2,890 GB) el modelo cabe en GPUs de 8 GB y permite conversaciones multi-turno con contexto de hasta 32K usando Q8_0 (4,280 GB).
- Despliegue en portátiles Apple Silicon: la model card indica compatibilidad con Macs de Apple Silicon hasta 32K de contexto con Q8_0, lo que habilita asistentes de código o chat sin conexión.
- Servidor de inferencia ligero con `llama-server`: el mismo binario y flags (`--jinja -c 8192 -ngl 99`) permiten exponer una API compatible con endpoints para integrar el modelo en aplicaciones internas.
- Prototipado de pipelines de generación de texto en CPU: la cuantización IQ3_XXS (1,670 GB) permite ejecutar el modelo en máquinas sin GPU, a costa de una caída notable de precisión (top-1 de 82,760% frente a 98,407% en Q8_0).
- Evaluación comparativa de cuantizaciones: el repositorio publica KL y top-1 por cuantización, útil para decidir el equilibrio tamaño/precisión en un despliegue concreto.
- Procesamiento de texto en inglés y coreano: aplicaciones de resumen, clasificación o generación en esos dos idiomas, dado el soporte declarado.
- Fine-tuning posterior sobre la base cuantizada no es el caso de uso previsto; para ajuste se recomienda partir de los pesos originales de Qwen/Qwen3-4B.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a los pesos BF16 de referencia (KL y acuerdo top-1), no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Quant | Tamano | WikiText-2 KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 4,280 GB | 0,001566 | 98,407% | 0,001625 | 98,147% |
| Xylolabs Q6_K | 3,306 GB | 0,006034 | 96,887% | 0,006976 | 96,676% |
| Xylolabs Q5_K_M | 2,890 GB | 0,011236 | 95,456% | 0,010252 | 95,980% |
| Xylolabs Q4_K_M | 2,493 GB | 0,028130 | 93,319% | 0,021732 | 93,912% |
| Xylolabs Q4_K_S | 2,383 GB | 0,035409 | 92,495% | 0,028137 | 93,284% |
| Xylolabs IQ4_XS | 2,271 GB | 0,048621 | 91,529% | 0,037710 | 92,441% |
| Xylolabs IQ3_XXS | 1,670 GB | 0,198634 | 82,760% | 0,183483 | 82,931% |

| Quant | Tamano | Chat KL | top-1 |
|---|---:|---:|---:|
| Xylolabs Q8_0 | 4,280 GB | 0,001453 | 98,686% |
| Xylolabs Q6_K | 3,306 GB | 0,006422 | 97,627% |
| Xylolabs Q4_K_M | 2,493 GB | 0,028130 | 93,319% |
| Xylolabs Q4_K_S | 2,383 GB | 0,035409 | 92,495% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,670 GB (IQ3_XXS) y 4,280 GB (Q8_0) solo para pesos; hay que sumar la caché KV para el contexto elegido (el ejemplo de la model card usa `-c 8192`).
- GPU recomendadas: la model card indica que cabe en GPUs de 8 GB o superiores con Q8_0 (4,3 GB) hasta 32K de contexto; no se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más con las cuantizaciones Q8_0 o inferiores; IQ3_XXS (1,670 GB) permite incluso GPUs de 4 GB con contextos reducidos.
- Apple Silicon: soportado vía Metal, según la model card, hasta 32K de contexto con Q8_0.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`) en CUDA, Metal o CPU; requiere el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de tareas para comparar con alternativas; se comparan solo características estructurales.

| Modelo | Parametros | Contexto | Formato | Licencia | Idiomas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-GGUF | 4,02B | hasta 32K (segun model card) | GGUF | Apache 2.0 | en, ko |
| Qwen/Qwen3-4B (original) | 4,02B | no disponible en esta informacion | BF16 (safetensors) | Apache 2.0 | no disponible en esta informacion |
| Otras cuantizaciones GGUF de Qwen3-4B | 4,02B | depende de la configuracion | GGUF | Apache 2.0 | depende de la publicacion |

La ventaja diferencial de esta publicación frente al modelo original es el tamaño reducido y la ejecución en llama.cpp; frente a otras cuantizaciones de Qwen3-4B, aporta métricas de KL y top-1 publicadas por cuantización e imatrix calibrado.

## Limitaciones y advertencias

- La cuantización introduce pérdida de precisión medible: IQ3_XXS cae a 82,760% de top-1 en WikiText-2 frente a 98,407% de Q8_0; no se recomienda para tareas sensibles a la fidelidad.
- Solo se declaran inglés y coreano como idiomas soportados; el rendimiento en castellano no está garantizado ni documentado.
- Riesgo de alucinación inherente a un modelo de 4B; no se aportan datos de evaluación de fiabilidad en la información disponible.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación del aviso de licencia; el repositorio incluye el fichero `LICENSE`.
- Requiere una versión concreta o posterior de llama.cpp (`cd959bae99ff4bed22bef2604f45241c09bbb8c8`); versiones antiguas pueden no cargar correctamente los ficheros.
- El contexto máximo de 32K está declarado en la model card para Q8_0; para cuantizaciones menores no se detalla el límite práctico.
- No se declara soporte de tool calling ni de modo de razonamiento explícito en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: ./BENCHMARKS.md (referenciado en la model card)
