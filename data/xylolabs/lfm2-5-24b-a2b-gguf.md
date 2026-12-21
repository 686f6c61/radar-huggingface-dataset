# Xylolabs/LFM2.5-24B-A2B-GGUF

## Resumen

LFM2.5-24B-A2B es un modelo de razonamiento de tipo Mixture-of-Experts (MoE) desarrollado por Liquid AI, con 24.000 millones de parametros totales y solo 2,45B activos por token. Disenado para agentes rapidos y privados en dispositivo, es el modelo mas grande y el ultimo de la familia LFM2.5, que abarca desde 230M hasta estos 24B. La arquitectura combina 30 bloques de convolucion corta con doble compuerta y 10 capas de atencion GQA, con 64 expertos por bloque MoE y enrutamiento top-4, y una ventana de contexto de 131.072 tokens.

Esta ficha corresponde a la version cuantizada en GGUF publicada por Xylolabs, que ofrece pesos con cuantizacion imatrix derivados del checkpoint original de LiquidAI. El modelo esta orientado a cargas de trabajo agenticas y de tool-use, con una ventana de contexto de 128K y soporte para 16 idiomas. Su relevancia actual radica en que ofrece un rendimiento competitivo con modelos MoE significativamente mas grandes (como Qwen3.6-35B-A3B) manteniendo un coste de inferencia reducido gracias a sus 2,45B parametros activos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 30 bloques de convolucion corta con doble compuerta + 10 capas de atencion GQA, 64 expertos por bloque, top-4 routing |
| Parametros totales | 24,0B (23.971.587.712 en metadatos del Hub) |
| Parametros activos | 2,45B |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, IQ4_XS (imatrix) |
| Idiomas soportados | Ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, espanol, vietnamita, tailandes, indonesio, hindi, ruso, polaco |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida que combina bloques de convolucion corta con doble compuerta (30) y capas de atencion grouped-query (10), organizadas en 40 capas. El componente MoE cuenta con 64 expertos por bloque y enrutamiento top-4, lo que permite activar solo 2,45B parametros por token de un total de 24B. El presupuesto de entrenamiento fue de 36 billones de tokens y el vocabulario es de 128.000 tokens.

El modelo base fue pre-entrenado y posteriormente post-entrenado especificamente para cargas de trabajo agenticas. Incluye un modo de razonamiento ("always thinks before it answers") con etiquetas think, lo que permite generar cadenas de razonamiento a bajo coste computacional gracias a los pocos parametros activos. Los parametros de generacion recomendados son temperature 0.1, top_k 50 y repetition_penalty 1.05.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento previo a la respuesta (etiquetas think)
- Soporte de tool calling y function calling
- Capacidades agenticas y de razonamiento multi-paso
- Multilingue: 16 idiomas, incluido espanol
- Contexto largo de 131.072 tokens
- Optimizado para despliegue en dispositivo con inferencia rapida
- Modelo solo texto (no multimodal)

## Casos de uso

- **Agentes autonomos en dispositivo**: el modelo puede ejecutar bucles de razonamiento multi-paso con tool calling gracias a su modo de pensamiento y sus 2,45B parametros activos, lo que permite desplegarlo en portatiles o estaciones de trabajo locales sin GPU de datacenter.
- **Atencion al cliente automatizada**: con 131.072 tokens de contexto, puede mantener conversaciones multi-turno largas con historial extenso y documentacion de referencia, en 16 idiomas incluido el espanol.
- **Generacion de codigo asistida**: el soporte de function calling permite integrarlo en pipelines de CI/CD o IDE para autocompletado, revision de codigo y generacion de pruebas, con latencia baja gracias a los pocos parametros activos.
- **Procesamiento de documentos largos**: el contexto de 128K permite resumir, extraer informacion y responder preguntas sobre contratos, informes o articulos extensos sin troceado agresivo.
- **Asistentes de investigacion locales**: para investigadores que necesitan un modelo privado que no envie datos a la nube, con cuantizacion IQ4_XS que cabe en 13,64 GB de VRAM.
- **Automatizacion de flujos con herramientas**: como agente que decide que herramienta invocar (busqueda, calculo, API externa) en tareas de automatizacion empresarial, con el rendimiento agentico medido en LiveClaw (48,09 frente a 38,19 de Qwen3.6-35B-A3B).
- **Traduccion y atencion multilingue**: cobertura de 16 idiomas para tareas de traduccion, clasificacion y generacion en entornos internacionales.

## Benchmarks y rendimiento

La model card del cuantizador Xylolabs proporciona metricas de fidelidad de cuantizacion (divergencia KL frente a BF16, medida con llama.cpp b13270 y `-ngl 99`), no benchmarks de tareas estandar como MMLU o HumanEval:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 26,45 GB | 0,03218 | 0,03625 | 0,02887 | 0,03243 | 93,05% |
| Q6_K | 20,89 GB | 0,03872 | 0,04406 | 0,03721 | 0,04000 | 92,30% |
| Q5_K_M | 18,85 GB | 0,04968 | 0,05351 | 0,04416 | 0,04911 | 91,25% |
| IQ4_XS | 13,64 GB | 0,10086 | 0,10328 | 0,09447 | 0,09953 | 87,34% |

Dato de rendimiento agentico citado en la model card del modelo base: 48,09 en LiveClaw frente a 38,19 de Qwen3.6-35B-A3B. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: entre 13,64 GB (IQ4_XS) y 26,45 GB (Q8_0), segun la cuantizacion elegida.
- **GPU recomendadas**: NVIDIA B300 (hasta 21K tokens de salida por segundo segun la model card), A100/H100 para despliegue en servidor; Apple M5 Max alcanza 184 tok/s en dispositivo.
- **Cabe en GPU de consumo**: si, con cuantizaciones IQ4_XS (13,64 GB) o Q5_K_M (18,85 GB) en GPUs de 16-24 GB como RTX 4090 o RTX 3090; Q8_0 requiere 32 GB o mas.
- **Opciones de despliegue**: llama.cpp (via `llama-cli -hf Xylolabs/LFM2.5-24B-A2B-GGUF:Q5_K_M`), Ollama, vLLM y SGLang (estos dos para el checkpoint original en formato nativo), Transformers.
- **Latencia y throughput**: hasta 1,7x mas rapido que MoEs comparables en dispositivo; 184 tok/s en Apple M5 Max; hasta 21K tok/s de salida en una sola NVIDIA B300.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Rendimiento agentico |
|---|---|---|---|---|---|
| LFM2.5-24B-A2B | 24B | 2,45B | 131.072 | LFM Open License v1.0 | LiveClaw 48,09 |
| Qwen3.6-35B-A3B | ~35B | ~3B | no disponible | no disponible | LiveClaw 38,19 |
| LFM2.5-230M | 230M | no disponible | no disponible | LFM Open License v1.0 | no disponible |

El modelo se posiciona frente a Qwen3.6-35B-A3B con aproximadamente un 50% menos de parametros totales y activos, superandolo en la metrica agentica LiveClaw (48,09 frente a 38,19). Dentro de la propia familia LFM2.5, el 230M es la alternativa de menor tamano para escenarios con restricciones severas de memoria.

## Limitaciones y advertencias

- Modelo solo texto: no soporta vision, audio ni otras modalidades.
- La licencia LFM Open License v1.0 es de tipo "other" (lfm1.0) e impone restricciones de uso comercial que deben revisarse antes de desplegar en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el modo de razonamiento con etiquetas think no elimina este riesgo.
- Los datos de fidelidad de cuantizacion corresponden a pruebas con llama.cpp b13270; el comportamiento puede variar con otras versiones o backends.
- La cuantizacion IQ4_XS reduce la fidelidad notablemente (Mean KL 0,09953 frente a 0,03243 de Q8_0), por lo que se recomienda solo en entornos con memoria limitada.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, lo que limita la evaluacion comparativa objetiva.
- El repo cuantizado tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente y poco validada por la comunidad.
- La cobertura de idiomas es amplia (16), pero no se detalla el nivel de calidad por idioma.

## Enlaces

- Repositorio GGUF cuantizado: https://huggingface.co/Xylolabs/LFM2.5-24B-A2B-GGUF
- Modelo base original: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- Modelo base pre-entrenado: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B-Base
- Version FP8: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B-FP8
- Modelo de menor tamano de la familia: https://huggingface.co/LiquidAI/LFM2.5-230M
- Blog post de Liquid AI: https://www.liquid.ai/blog/lfm2-5-24b-a2b
- Playground: https://playground.liquid.ai/
- Documentacion: https://docs.liquid.ai/lfm/getting-started/welcome
- Discord de Liquid AI: https://discord.com/invite/liquid-ai
- Paper (arXiv): https://arxiv.org/abs/2511.23404
- Repositorio de herramientas de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
