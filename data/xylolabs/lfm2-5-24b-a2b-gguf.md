# Xylolabs/LFM2.5-24B-A2B-GGUF

## Resumen

LFM2.5-24B-A2B-GGUF es la version cuantizada en formato GGUF del modelo LiquidAI/LFM2.5-24B-A2B, publicada por Xylolabs. Se trata de un modelo de razonamiento y generacion de texto de 24.000 millones de parametros totales con solo 2.450 millones de parametros activos por token, disenado por Liquid AI para ejecutar agentes de forma rapida y privada en dispositivo. La cuantizacion emplea imatrix y ofrece cuatro variantes (Q8_0, Q6_K, Q5_K_M e IQ4_XS) que permiten desplegarlo desde 16 GB de memoria hasta 32 GB o mas.

El modelo base es un Mixture of Experts (MoE) con 40 capas (30 bloques de convolucion corta con doble compuerta y 10 capas GQA), 64 expertos por bloque MoE y enrutamiento top-4. Con 131.072 tokens de contexto y 36 billones de tokens de entrenamiento, esta orientado a tareas agenticas, uso de herramientas y razonamiento en varios pasos, compitiendo con modelos MoE de mayor tamano como Qwen3.6-35B-A3B. Su relevancia actual radica en que permite ejecutar un modelo de 24B en GPUs de consumo o equipos Apple Silicon con alto rendimiento gracias a su baja activacion de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 30 bloques de convolucion corta con doble compuerta + 10 capas GQA |
| Parametros totales | 24.0B (23.971.587.712 segun metadatos del Hub) |
| Parametros activos | 2.45B |
| Longitud de contexto | 131.072 tokens (64K configurable en cuantizaciones pequenas) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, IQ4_XS (imatrix) |
| Idiomas soportados | Ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, espanol, vietnamita, tailandes, indonesio, hindi, ruso y polaco (segun model card del base) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF |

Detalles adicionales de cuantizacion segun la model card:

| Cuantizacion | Tamano | Contexto recomendado |
|---|---|---|
| Q8_0 | 26.45 GB | 128K |
| Q6_K | 20.89 GB | 64K |
| Q5_K_M | 18.85 GB | 64K |
| IQ4_XS | 13.64 GB | 64K |

## Arquitectura y entrenamiento

LFM2.5-24B-A2B es un modelo MoE de 24.000 millones de parametros totales y 2.450 millones activos por token, con 40 capas distribuidas en 30 bloques de convolucion corta con doble compuerta y 10 capas de attention con GQA (Grouped Query Attention). Cada bloque MoE cuenta con 64 expertos y enrutamiento top-4. El vocabulario es de 128.000 tokens y la ventana de contexto alcanza 131.072 tokens.

El presupuesto de entrenamiento es de 36 billones de tokens. La version post-entrenada esta orientada a cargas agenticas y uso de herramientas. No se detalla en la informacion disponible la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Una de las caracteristicas destacadas del modelo es que "siempre piensa antes de responder" (modo de razonamiento con etiquetas think), y con solo 2.450 millones de parametros activos cada token de razonamiento tiene un coste bajo. Esta cuantizacion GGUF de Xylolabs se ha generado con imatrix y se evalua frente a BF16 en WikiText-2, chat y texto reservado para medir divergencia KL.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking" (etiquetas think) siempre activo antes de responder.
- Tareas agenticas y de uso de herramientas: la model card lo describe como "best-in-class agent" y reporta 48.09 en LiveClaw frente a 38.19 de Qwen3.6-35B-A3B.
- Razonamiento multi-paso para flujos de agentes.
- Capacidad multilingue en 16 idiomas, incluyendo espanol, ingles, chino, japones, coreano, arabe, ruso y varios europeos e indios.
- Generacion eficiente: hasta 184 tok/s en Apple M5 Max y hasta 21K tokens de salida por segundo en una NVIDIA B300.
- Modelo solo texto (text-only): no hay soporte de vision ni audio en la informacion disponible.
- Compatible con endpoints de inferencia (tag endpoints_compatible en el Hub).

## Casos de uso

- Agentes de codigo en local: la cuantizacion Q6_K o Q8_0 permiten ejecutar un modelo de 24B con reasoning en una workstation con 24-32 GB de memoria, integrarlo en herramientas de desarrollo via llama.cpp y aprovechar el modo de razonamiento y el uso de herramientas. Adecuado porque el modelo activa solo 2.45B por token, manteniendo buena velocidad pese al modo thinking.
- Asistentes de atencion al cliente con contexto largo: la ventana de 131.072 tokens permite gestionar conversaciones multi-turno con historiales extensos y documentacion de soporte, sin perder contexto.
- Automatizacion de flujos con function calling: su evaluacion en LiveClaw (48.09) indica capacidad para invocar herramientas y encadenar llamadas, lo que lo hace apto para pipelines de agentes (RAG, consulta a APIs internas, orquestacion).
- Procesamiento de documentos multilingues: con 16 idiomas y contexto de 64K-128K pueden resumirse informes extensos y clasificar o extraer informacion en espanol y otras lenguas sin servicios externos.
- Inferencia en edge y dispositivos Apple: con IQ4_XS (13.64 GB) cabe en equipos de 16 GB y se ejecuta a 184 tok/s en Apple M5 Max, adecuado para asistentes de escritorio privados sin salida de datos.
- Despliegue en produccion con llama.cpp: los ficheros GGUF permiten usar llama-cli o el servidor de llama.cpp directamente, incluida la descarga con un solo comando (`llama-cli -hf Xylolabs/LFM2.5-24B-A2B-GGUF:Q5_K_M -p "Hello"`), lo que simplifica la integracion en contenedores.
- Chat de razonamiento para analisis tecnico: el modo thinking activo por defecto permite obtener respuestas razonadas en analisis de datos, revision de codigo o resolucion de problemas, con parametros recomendados (temperature 0.1, top_k 50, repetition_penalty 1.05).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se ofrecen metricas de fidelity respecto a BF16 para cada cuantizacion (divergencia KL sobre WikiText-2, chat y texto reservado, y acuerdo Top-1), medidas con llama.cpp b13270 y `-ngl 99`:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 26.45 GB | 0.03218 | 0.03625 | 0.02887 | 0.03243 | 93.05% |
| Q6_K | 20.89 GB | 0.03872 | 0.04406 | 0.03721 | 0.04000 | 92.30% |
| Q5_K_M | 18.85 GB | 0.04968 | 0.05351 | 0.04416 | 0.04911 | 91.25% |
| IQ4_XS | 13.64 GB | 0.10086 | 0.10328 | 0.09447 | 0.09953 | 87.34% |

El autor remite a BENCHMARKS.md y accuracy-by-size.csv para la tabla completa frente a competidores.

## Requisitos de hardware

- IQ4_XS (13.64 GB): cabe en 16 GB de memoria, con contexto de 64K; la opcion para equipos de gama media o con poca VRAM.
- Q6_K (20.89 GB): pensado para equipos de 24 GB (por ejemplo, RTX 3090/4090 o Apple Silicon de 24 GB), con 64K de contexto.
- Q8_0 (26.45 GB): requiere 32 GB o mas de memoria (A6000, A100 40 GB, H100, GPUs de 32 GB) y soporta 128K de contexto.
- Q5_K_M (18.85 GB): cubre el hueco entre Q6_K e IQ4_XS para equipos de unos 24 GB, con 64K de contexto.
- Cabe en GPU de consumo: si, IQ4_XS en 16 GB y Q6_K/Q5_K_M en 24 GB (RTX 4090, RTX 5090 o Apple Silicon).
- Opciones de despliegue: llama.cpp (llama-cli, servidor), etiqueta endpoints_compatible; no consta soporte nativo en la informacion disponible para vLLM, Ollama o TGI.
- Rendimiento declarado por el base model: 184 tok/s en Apple M5 Max y hasta 21K tokens de salida por segundo en una NVIDIA B300.

## Comparativa con modelos similares

| Modelo | Parametros (total / activos) | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-24B-A2B-GGUF (esta ficha) | 24B / 2.45B | 131.072 | LiveClaw 48.09 | LFM 1.0 | GGUF en HF, 1424 descargas |
| Qwen3.6-35B-A3B | ~35B / ~3B | no disponible en la informacion | LiveClaw 38.19 (segun la model card) | no disponible | no disponible |
| LiquidAI/LFM2.5-24B-A2B (BF16) | 24B / 2.45B | 131.072 | Referencia BF16 | LFM 1.0 | Pesos originales en HF |

El modelo se presenta como competitivo frente a Qwen3.6-35B-A3B (un modelo con alrededor de 50% mas de parametros totales y activos) en tareas agenticas y uso de herramientas, segun el dato de LiveClaw. La principal diferencia de esta ficha frente al base es el formato GGUF cuantizado, que reduce el tamano y permite ejecucion en hardware de consumo con una degradacion medible en KL y Top-1.

## Limitaciones y advertencias

- Sesgos conocidos: no se han publicado analisis de sesgo en la informacion disponible; al proceder de un modelo entrenado con 36 billones de tokens, es esperable heredar los sesgos de sus datos, sobre todo en dominios especializados.
- Riesgo de alucinacion: es un modelo de razonamiento y agentes; en tareas abiertas puede generar contenido plausible pero incorrecto, por lo que conviene validar respuestas en contextos sensibles.
- La cuantizacion introduce perdida de calidad medible: las divergencias KL aumentan al bajar de Q8_0 a IQ4_XS (Mean KL pasa de 0.03243 a 0.09953 y Top-1 cae del 93.05% al 87.34%), por lo que en aplicaciones criticas conviene Q8_0 o Q6_K.
- Contexto reducido a 64K en IQ4_XS, Q5_K_M y Q6_K frente a 128K/131.072 en Q8_0.
- Licencia LFM Open License v1.0: aunque permite uso comercial segun la model card, tiene condiciones especificas (por ejemplo, umbral de ingresos); es necesario revisar LICENSE antes de usarlo en produccion.
- El modelo es solo texto: no soporta vision ni audio.
- Si se requieren contextos mayores a 64K con cuantizaciones pequenas, hay que vigilar la memoria total (pesos + KV cache + 1 GB de buffers segun la model card).
- La model card no documenta el dataset ni si existe RLHF/DPO, lo que limita la evaluacion de riesgos de alineacion.

## Enlaces

- GGUF en Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-24B-A2B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- Version base (pre-entrenamiento): https://huggingface.co/LiquidAI/LFM2.5-24B-A2B-Base
- LFM2.5-230M (miembro de la familia): https://huggingface.co/LiquidAI/LFM2.5-230M
- Blog de Liquid AI: https://www.liquid.ai/blog/lfm2-5-24b-a2b
- Documentacion LFM: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground LFM: https://playground.liquid.ai/
- Discord de Liquid AI: https://discord.com/invite/liquid-ai
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/lfm2.5-24b-a2b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de Xylolabs (assets/tools): https://github.com/XylolabsInc/tensix-bfp-gptq
- Articulo arXiv referenciado: arxiv:2511.23404
