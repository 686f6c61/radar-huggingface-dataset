# Xylolabs/LFM3-Omni-2B-GGUF

## Resumen

LFM3-Omni-2B-GGUF es la cuantizacion en formato GGUF del modelo multimodal LiquidAI/LFM3-Omni-2B, publicada por Xylolabs. El modelo original lo desarrolla Liquid AI, y esta version lo adapta para su uso con llama.cpp, permitiendo inferencia local de texto, imagen, audio y video en hardware de consumo. El repositorio ofrece 18 variantes de cuantizacion (desde IQ1_S de 0.487 GB hasta Q8_0 de 1.846 GB) junto con sidecars auxiliares (`imatrix.gguf` y `mmproj-LFM3-Omni-2B-Q8_0.gguf`).

La relevancia inmediata esta en que un modelo multimodal "omni" de 1.73 mil millones de parametros pueda ejecutarse en GPU de 6 GB o superior y en Apple Silicon con contextos de hasta 32K tokens, algo poco habitual en la categoria omni. La model card publica tablas detalladas de degradacion por cuantizacion (KL divergence y top-1 agreement frente a BF16 en WikiText-2, chat y held-out).

El modelo base emplea la arquitectura LFM3 de Liquid AI y se distribuye bajo la LFM Open License v1.0, con requisitos de atribucion y declaracion de modificaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (familia Liquid Foundation Models, arquitectura del modelo base no detallada en la informacion disponible) |
| Parametros totales | 1.728.801.600 (1.73B) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 32K tokens (segun notas de hardware de la model card) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, MIX-Q2_K, IQ3_S, IQ3_M, MIX-Q3_K_M, MIX-IQ4_XS, IQ4_NL, Q4_K_S, MIX-Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | GGUF (llama.cpp), con sidecar `mmproj-LFM3-Omni-2B-Q8_0.gguf` para entradas multimodales |

## Arquitectura y entrenamiento

El modelo base es `LiquidAI/LFM3-Omni-2B`, de la familia LFM3 de Liquid AI. La informacion disponible no detalla la arquitectura interna (transformer denso, MoE, hibrida o SSM), el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se especifica si el modelo tiene pesos recurrentes o de atencion pura. Se conoce unicamente el identificador de arquitectura "lfm3" en las etiquetas y el paper asociado `arxiv:2612.00514`, citado en los tags del repositorio.

Esta publicacion es una cuantizacion, no un entrenamiento nuevo. Xylolabs aplica cuantizacion por importancia (imatrix) y metodologias propias (etiquetadas como "MIX") a las matrices de pesos del modelo base para producir las 18 variantes GGUF. La model card compara cada variante frente a los pesos BF16 originales midiendo KL divergence y top-1 agreement en tres conjuntos (WikiText-2, chat y held-out). Por ejemplo, Q8_0 alcanza un KL de 0.002278 (top-1 97.8%) en WikiText-2, mientras IQ1_S cae a un KL de 2.051563 (top-1 40.3%). Los sidecars incluyen `imatrix.gguf` (3.66 MB) para reimportar la matriz de importancia y `mmproj-...` (0.507 GB) para el proyector multimodal.

## Capacidades

- Generacion de texto condicionada por entrada de texto, imagen, video o audio (la salida es siempre texto).
- Descripcion de imagenes mediante `llama-mtmd-cli` con `--image`.
- Transcripcion y razonamiento sobre audio mediante `llama-mtmd-cli` con `--audio`.
- Procesamiento de video (requiere llama.cpp b11960 o superior).
- Conversacion multi-turno (etiqueta "conversational").
- Compatible con endpoints (tag `endpoints_compatible`).
- Idiomas soportados: no disponible en la informacion proporcionada.
- Tool calling / function calling / capacidades de agente: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito o thinking mode: no disponible en la informacion proporcionada.

## Casos de uso

- **Asistente de escritorio local con vision**: ejecutar `llama-mtmd-cli` sobre GPU de 6 GB o Mac Apple Silicon para responder preguntas sobre capturas de pantalla o fotos, algo adecuado por el tamano reducido del Q4_K_M (1.07 GB) y el sidecar mmproj.
- **Transcripcion local de audio**: usar el modelo con `--audio audio.wav` para generar transcripciones y resumenes de reuniones sin enviar datos a la nube, aprovechando que el Q5_K_M pesa 1.26 GB.
- **Analisis de video offline**: procesar clips con `llama-mtmd-cli` en llama.cpp b11960+ para generar descripciones o etiquetas de contenido, util en flujos de catalogacion que requieren ejecucion local.
- **Prototipado multimodal en portatiles**: IQ3_M (0.87 GB) o MIX-Q4_K_M (1.07 GB) permiten experimentar con un modelo omni en equipos sin GPU dedicada, manteniendo KL divergence por debajo de 0.25 en los conjuntos medidos.
- **Servidor de inferencia compatible con la API de endpoints**: el tag `endpoints_compatible` facilita integrar el GGUF en infraestructura existente tipo llama-server sin reentrenar.
- **Tareas de chat conversacional con presupuesto de memoria ajustado**: Q4_K_S (1.06 GB, top-1 91.2% en chat) ofrece un equilibrio entre calidad y tamano para asistentes conversacionales multi-turno.
- **Evaluacion comparativa de cuantizaciones**: la tabla publicada de KL/top-1 sirve como base para elegir variante segun el presupuesto de VRAM en pipelines de investigacion.

## Benchmarks y rendimiento

La model card no publica benchmarks academicos (MMLU, HumanEval, GSM8K, etc.). Lo que si publica es la fidelidad de cada cuantizacion frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| IQ1_S | 0.487 GB | 2.052 | 40.33% | 1.830 | 49.20% | 2.499 | 33.03% |
| IQ1_M | 0.519 GB | 1.555 | 47.13% | 1.386 | 54.95% | 1.871 | 41.78% |
| IQ2_XXS | 0.572 GB | 1.120 | 55.04% | 0.807 | 66.50% | 1.117 | 54.59% |
| IQ2_XS | 0.616 GB | 0.836 | 60.30% | 0.610 | 70.45% | 0.788 | 61.28% |
| IQ2_S | 0.628 GB | 0.722 | 63.47% | 0.521 | 73.30% | 0.659 | 64.10% |
| IQ2_M | 0.671 GB | 0.558 | 67.52% | 0.416 | 75.72% | 0.504 | 67.89% |
| IQ3_XXS | 0.750 GB | 0.419 | 71.52% | 0.269 | 80.40% | 0.349 | 72.76% |
| MIX-Q2_K | 0.750 GB | 0.417 | 71.57% | 0.267 | 79.16% | 0.349 | 72.82% |
| IQ3_S | 0.855 GB | 0.271 | 76.70% | 0.178 | 83.59% | 0.221 | 78.41% |
| IQ3_M | 0.869 GB | 0.240 | 77.93% | 0.144 | 85.26% | 0.196 | 79.97% |
| MIX-Q3_K_M | 0.873 GB | 0.152 | 81.78% | 0.091 | 86.95% | 0.131 | 82.96% |
| MIX-IQ4_XS | 0.972 GB | 0.076 | 86.79% | 0.052 | 90.32% | 0.066 | 87.29% |
| IQ4_NL | 1.049 GB | 0.103 | 85.13% | 0.062 | 90.38% | 0.077 | 86.81% |
| Q4_K_S | 1.056 GB | 0.072 | 87.49% | 0.044 | 91.23% | 0.060 | 88.03% |
| MIX-Q4_K_M | 1.071 GB | 0.049 | 89.75% | 0.031 | 92.67% | 0.041 | 90.33% |
| Q5_K_M | 1.259 GB | 0.022 | 92.90% | 0.014 | 95.24% | 0.016 | 93.95% |
| Q6_K | 1.428 GB | 0.008 | 95.86% | 0.005 | 96.97% | 0.008 | 95.94% |
| Q8_0 | 1.846 GB | 0.002 | 97.80% | 0.002 | 98.43% | 0.002 | 97.83% |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de estas metricas de fidelidad de cuantizacion.

## Requisitos de hardware

- **VRAM estimada para inferencia**: entre ~0.5 GB (IQ1_S) y ~1.85 GB (Q8_0) solo para los pesos. Sumar ~0.51 GB del sidecar `mmproj-LFM3-Omni-2B-Q8_0.gguf` cuando se usen entradas multimodales. Con contexto de 32K, la KV cache anade memoria adicional no cuantificada en la model card.
- **GPU recomendadas**: la model card indica que cabe en GPU de 6 GB o superiores; tambien funciona en Apple Silicon. GPU como RTX 3060 6 GB, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo, aunque para este tamano las consumer son suficientes.
- **Consumer GPU**: si, cabe en cualquier GPU de 6 GB o superior con cuantizaciones Q4 a Q8; variantes IQ1/IQ2 caben incluso en GPUs de 4 GB.
- **Opciones de despliegue**: llama.cpp (versiones b11941+ para texto/imagen/audio y b11960+ para video) mediante `llama-cli` y `llama-mtmd-cli`. La informacion disponible no confirma soporte de Ollama, vLLM o TGI para este GGUF concreto.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Formato |
|---|---|---|---|---|---|
| LFM3-Omni-2B-GGUF (Xylolabs) | 1.73B | 32K (segun model card) | Texto, imagen, audio, video | LFM Open License v1.0 | GGUF |
| LiquidAI/LFM3-Omni-2B (base) | 1.73B | 32K (segun model card) | Texto, imagen, audio, video | LFM Open License v1.0 | Pesos originales del autor |
| LFM3-1.7B (LiquidAI) | 1.7B | no disponible | Solo texto (segun nombre) | LFM Open License v1.0 | Pesos del autor |

Rendimiento comparativo entre estos modelos: no disponible en la informacion proporcionada. Otros modelos "omni" de tamano similar no se referencian en el material aportado.

## Limitaciones y advertencias

- **Degradacion fuerte en cuantizaciones bajas**: IQ1_S e IQ1_M pierden mas de la mitad de la fidelidad top-1 en WikiText-2 (40.33% y 47.13% respectivamente), por lo que no son recomendables para uso en produccion.
- **Riesgo de alucinacion**: no evaluado en la informacion disponible; como modelo de 1.73B, es esperable un riesgo superior al de modelos mayores, pero no hay datos que lo cuantifiquen.
- **Idiomas soportados**: no esta documentado; no conviene asumir cobertura multilingue amplia.
- **Licencia LFM Open License v1.0**: requiere atribucion y declarar modificaciones (ver NOTICE); las condiciones concretas de uso comercial deben consultarse en el fichero LICENSE del repositorio.
- **Dependencia de versiones recientes de llama.cpp**: para video es necesario b11960+ y para texto/imagen/audio b11941+. Con versiones anteriores la multimodalidad puede no funcionar.
- **Sesgos**: no documentados en la informacion proporcionada.
- **Uso de sidecars obligatorio para multimodal**: sin cargar `mmproj-LFM3-Omni-2B-Q8_0.gguf`, las entradas de imagen, audio y video no estan disponibles.
- **Tamano del repositorio (17.7 GB)**: incluye todas las cuantizaciones; hay que descargar solo la variante y los sidecars necesarios.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/LFM3-Omni-2B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Paper asociado: https://arxiv.org/abs/2612.00514
- llama.cpp release b11941 (texto, imagen, audio): https://github.com/ggml-org/llama.cpp/releases/tag/b11941
- llama.cpp release b11960 (video): https://github.com/ggml-org/llama.cpp/releases/tag/b11960
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- API de Liquid AI: https://console.liquid.ai/dashboard
- Playground de Liquid AI: https://playground.liquid.ai/talk
- Documentacion de Liquid AI: https://docs.liquid.ai/lfm/getting-started/welcome
