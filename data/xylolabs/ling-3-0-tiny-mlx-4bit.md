# Xylolabs/Ling-3.0-tiny-MLX-4bit

## Resumen

Ling-3.0-tiny-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo inclusionAI/Ling-3.0-tiny, una arquitectura híbrida denominada bailing_hybrid. La publicación corre a cargo de Xylolabs, que ofrece un paquete de cuantizaciones en 3, 4, 6 y 8 bits orientadas a ejecución local en Apple Silicon mediante la librería ml-explore/mlx-lm.

El modelo resuelve el problema de desplegar un modelo conversacional de texto en equipos con memoria unificada limitada (MacBook Air, Mac mini), reduciendo el tamaño del repositorio a 5,5 GB y permitiendo un contexto de 32K tokens en configuraciones de 16 GB o superiores. La cuantización se ha calibrado con Hessian OBS en 4 bits y se evalúa frente a la referencia BF16 mediante divergencia KL y acuerdo top-1.

Es relevante para desarrolladores que necesitan inferencia local en macOS sin GPU dedicada, con licencia MIT y compatibilidad con el ecosistema MLX. Los datos de arquitectura, parámetros y contexto del modelo base no están detallados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_hybrid (modelo base inclusionAI/Ling-3.0-tiny) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (según tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit MLX (con variantes 3-bit, 6-bit y 8-bit publicadas por el mismo autor) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, cuantizado) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida identificada en los tags como bailing_hybrid. No se dispone de información sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de alineación como RLHF o DPO.

La innovación destacable de esta publicación es el proceso de cuantización: Xylolabs aplica calibración Hessian OBS a 4 bits sobre el checkpoint BF16 de inclusionAI/Ling-3.0-tiny (commit 9a98e35f) y evalúa la degradación con divergencia KL y acuerdo top-1 frente a la referencia BF16 en WikiText-2, datos de chat y prosa reservada. El tamaño resultante es de 5,521 GB, por debajo de 4,5 bits por peso.

## Capacidades

- Generación de texto conversacional (pipeline text-generation).
- Ejecución local en Apple Silicon mediante mlx-lm.
- Contexto de 32K tokens según la tabla de hardware de la model card.
- Cuantización de 4 bits calibrada con Hessian OBS para reducir pérdida de precisión.
- No se documentan capacidades de tool calling, agentes, visión, audio, matemáticas o razonamiento multi-paso en la información disponible.
- No se documenta soporte multilingüe específico.

## Casos de uso

- Asistente conversacional local en MacBook Air o Mac mini de 16 GB: el modelo cabe en memoria unificada y soporta 32K de contexto, lo que permite mantener conversaciones multi-turno sin servicios en la nube.
- Prototipado de aplicaciones de texto en macOS: integración directa con mlx-lm mediante `mlx_lm.generate` para pruebas rápidas de prompts y flujos conversacionales.
- Evaluación de cuantizaciones: el paquete incluye variantes 3, 4, 6 y 8 bits con métricas KL y top-1, útil para comparar compromisos entre tamaño y fidelidad antes de elegir una configuración de producción.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local con licencia MIT, es adecuado para procesar texto sensible sin salida a internet.
- Generación de texto en pipelines de investigación: uso como modelo de referencia cuantizado para experimentos de decodificación o evaluación de prompts en equipos Apple.
- Aplicaciones educativas y demos offline: el tamaño de 5,5 GB y la licencia MIT facilitan distribuirlo en talleres o entornos sin conectividad.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente a la referencia BF16 (divergencia KL y acuerdo top-1), no benchmarks de tareas estándar como MMLU o HumanEval.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 5,521 | 0,061203 | 89,65% | 0,027711 | 93,25% | 0,038613 | 90,60% | 6/7 |
| Xylolabs MLX 8-bit | 8,868 | 0,011073 | 95,44% | 0,005724 | 96,97% | 0,008039 | 95,87% | 6/7 |
| Xylolabs MLX 6-bit | 6,607 | 0,016817 | 94,14% | 0,008599 | 96,29% | 0,012662 | 94,72% | 6/7 |
| Xylolabs MLX 3-bit | 4,062 | 0,189333 | 81,98% | 0,090432 | 87,89% | 0,130691 | 83,74% | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Memoria unificada mínima: 16 GB en MacBook Air o Mac mini para la variante 4-bit con contexto de 32K.
- Configuraciones soportadas según la model card: 16, 24, 36, 48, 64, 128 y 256 GB de memoria unificada (MacBook Air, MacBook Pro, Mac mini, Mac Studio, Mac Studio Ultra), todas con 32K de contexto.
- No está orientado a GPU NVIDIA; la ejecución se realiza sobre Apple Silicon con MLX.
- Despliegue: mlx-lm (`mlx_lm.generate --model Xylolabs/Ling-3.0-tiny-MLX-4bit`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Licencia | Notas |
|---|---:|---:|---|---|
| Xylolabs Ling-3.0-tiny-MLX-4bit | 5,521 GB | 32K | MIT | Cuantización 4-bit, KL WikiText-2 0,061203 |
| Xylolabs Ling-3.0-tiny-MLX-6bit | 6,607 GB | 32K | MIT | Mayor fidelidad (KL 0,016817), más memoria |
| Xylolabs Ling-3.0-tiny-MLX-8bit | 8,868 GB | 32K | MIT | Máxima fidelidad de la familia (KL 0,011073) |
| inclusionAI/Ling-3.0-tiny (BF16) | no disponible | no disponible | MIT (según modelo base) | Referencia sin cuantizar |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización 4-bit introduce degradación medible: KL de 0,061203 en WikiText-2 y acuerdo top-1 del 89,65%, inferior a las variantes 6 y 8 bits.
- El autor etiqueta la variante 4-bit como "below 4.5 bpw; for memory-limited setups", es decir, prioriza memoria sobre fidelidad.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del modelo base.
- El modelo está restringido al ecosistema MLX/Apple Silicon; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño del modelo a partir de él.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base inclusionAI/Ling-3.0-tiny.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-4bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Variante 8-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-8bit
- Guía de ejecución: https://modelzoo.xylolabs.com/m/ling-3.0-tiny-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
