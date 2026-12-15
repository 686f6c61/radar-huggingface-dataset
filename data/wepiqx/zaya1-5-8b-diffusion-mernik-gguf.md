# wepiqx/ZAYA1.5-8B-Diffusion-MERNIK-GGUF

## Resumen

ZAYA1.5-8B-Diffusion-MERNIK-GGUF es una cuantización en formato GGUF del modelo base Zyphra/ZAYA1.5-8B-Diffusion, publicada por el usuario wepiqx. El modelo base es un transformer de arquitectura MoE (mixture-of-experts) con 8.840.069.624 parámetros totales, orientado a generación de texto en inglés y distribuido bajo licencia Apache 2.0. Esta versión GGUF está pensada para su uso con llama.cpp y motores compatibles, con cuantizaciones de 4 a 8 bits y variantes con calibración imatrix mediante la herramienta MERNIK del propio autor.

La relevancia de esta ficha radica en que la model card documenta con detalle el proceso de cuantización y las métricas de fidelidad (KLD, RMS Δp, same-top) frente a una referencia Q8_0, además de resultados de HumanEval en modo autoregresivo. Es importante señalar que, según la propia model card, la cabeza de difusión del modelo base no está soportada en llama.cpp: solo funciona el modo autoregresivo (AR), por lo que la aceleración multi-token que motivaba la variante "Diffusion" no está disponible en esta distribución.

El repositorio ocupa 12,1 GB e incluye cinco archivos GGUF: Q4_K_M, Q5_K_M, Q8_0 y dos variantes MERNIK-Gnom (v531-5200 y v531-6140). La model card incluye además una comparación externa con una cuantización Q4_K_M GPTQ de Xylolabs, que obtiene mejor fidelidad KLD que la variante Gnom-5200 del repositorio a cambio de 63 MiB adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), clase `ZayaForCausalLM`, tipo `zaya1` |
| Parametros totales | 8.840.069.624 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; en las pruebas de HumanEval se usó `-c 32768` en el servidor llama.cpp |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0, MERNIK-Gnom v531-5200 (Q4_K/Q5_K/Q6_K/Q8_0/F16/F32), MERNIK-Gnom v531-6140 (Q4_K/Q5_K/Q6_K/Q8_0/F16/F32) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Zyphra/ZAYA1.5-8B-Diffusion emplea una arquitectura MoE (mixture-of-experts) identificada en los metadatos como `zaya1` y `ZayaForCausalLM`. La model card de esta cuantización no detalla el número de expertos, el número de parámetros activos por token ni la composición del dataset de entrenamiento del modelo base; tampoco indica si hubo fases de RLHF o DPO. El modelo base se distribuye en BF16, y la cuantización aquí descrita parte de esa fuente BF16 mediante la herramienta MERNIK v1.0.

La innovación técnica más destacable del modelo base es la presencia de una cabeza de difusión (`diffusion_output_layer`, `diffusion_markov_head`) orientada a decodificación multi-token. Sin embargo, el conversor de llama.cpp filtra esas capas y la model card indica explícitamente que solo funciona el modo autoregresivo: la aceleración por difusión no está soportada actualmente. El proceso de cuantización MERNIK documenta una distribución de tensores por tipo (F32, F16, Q4_K, Q5_K, Q6_K, Q8_0) y métricas de fidelidad KLD frente a una referencia Q8_0, con `mismatch=0` en las variantes Gnom.

## Capacidades

- Generación de texto en inglés en modo conversacional (tag `conversational`).
- Razonamiento y generación de código: la model card reporta resultados de HumanEval (154/164 en la variante Gnom-5200, es decir, 0,939).
- Modo autoregresivo únicamente; la decodificación por difusión multi-token no está operativa en llama.cpp.
- Compatible con endpoints (tag `endpoints_compatible`).
- Soporte de cuantización para GPU de consumo (tag `consumer-gpu`).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo thinking en la información disponible.
- Capacidades multilingües: limitadas a inglés según el campo `language: [en]`.

## Casos de uso

- Generación de código en local: el modelo obtiene 154/164 en HumanEval con muestreo temp 0,6, top_p 0,95, top_k 40, min_p 0,05 y `--reasoning-effort high`, lo que lo hace adecuado para asistentes de código en estaciones de trabajo con GPU de consumo usando la cuantización Q4_K_M o Q5_K_M.
- Asistencia conversacional en inglés: el tag `conversational` y el pipeline `text-generation` permiten integrarlo en chatbots de un solo idioma con llama.cpp como backend.
- Despliegue en GPU de consumo: las variantes Q4_K_M (5.354,4 MiB) y Q5_K_M (6.178,1 MiB) caben en GPUs con 8-12 GB de VRAM, lo que facilita su uso en equipos de desarrollador.
- Evaluación de cuantizaciones: el repositorio incluye métricas KLD, RMS Δp y same-top frente a referencia Q8_0, útil para investigadores que comparan estrategias de cuantización (MERNIK vs GPTQ/OBS).
- Prototipado de pipelines con llama.cpp: la integración con `llama.cpp` y la compatibilidad con endpoints permiten montar servicios locales de generación de texto sin infraestructura en la nube.
- Investigación sobre modelos MoE cuantizados: la distribución detallada de tensores por tipo de cuantización sirve como referencia para estudiar el impacto de la asignación de bits en modelos MoE.

## Benchmarks y rendimiento

La model card reporta métricas de fidelidad de cuantización (KLD frente a referencia Q8_0, `wiki.test.raw`, `n_ctx=1024`) y resultados de HumanEval. No se reportan MMLU, GSM8K ni otros benchmarks estándar.

| Metrica | Q4_K_M | Q5_K_M | Gnom-5200 | Gnom-6140 |
|---|---:|---:|---:|---:|
| KLD mean | 1,2006 | 0,4737 | 0,5597 | 0,4334 |
| KLD med | 0,2450 | 0,0866 | 0,0931 | 0,0662 |
| KLD max | 121,300 | 318,529 | 156,418 | 133,380 |
| KLD99,9% | 44,447 | 30,924 | 36,824 | 33,845 |
| KLD99% | 22,429 | 9,861 | 11,626 | 9,104 |
| KLD95% | 5,473 | 1,267 | 1,652 | 1,129 |
| KLD90% | 1,567 | 0,494 | 0,568 | 0,429 |
| RMS Δp % | 16,432 | 12,185 | 12,915 | 11,670 |
| Same top % | 45,864 | 63,103 | 62,322 | 66,711 |
| Mean Δp % | -1,347 | 0,105 | -0,069 | -0,028 |

Resultados de HumanEval (sampling temp 0,6, top_p 0,95, top_k 40, min_p 0,05, max_tokens 16384, `-ngl 99 -c 32768 --cache-ram 1024 --reasoning-effort high`):

| Modelo | HE | HE+ | empties |
|---|---:|---:|---:|
| Gnom-5200 (este repo) | 154/164 (0,939) | 141/164 (0,860) | 3 |
| Gnom-5200 + smooth α=0,2 | 154/164 (0,939) | 143/164 (0,872) | 4 |
| Gnom-5200 + smooth α=0,3 | 154/164 (0,939) | 142/164 (0,866) | 4 |
| Xylolabs Q4_K_M GPTQ (externo) | 154/164 (0,939) | 145/164 (0,884) | 7 |

La model card advierte que la comparación por pares (McNemar) no separa estadísticamente ninguna de las variantes en las tres columnas (HE, HE+, empties), y que el PPL del modelo "explota" en la wiki, por lo que recomienda usar KLD y no PPL como criterio de calidad de la cuantización. También señala que el suavizado de `gate_up_exps` empeora el KLD de forma monótona sin mejorar las puntuaciones de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño de archivo):
  - Q4_K_M: 5.354,4 MiB de archivo (5.339,3 MiB de tensores), apto para GPUs de 8 GB con margen.
  - Q5_K_M: 6.178,1 MiB de archivo (6.163,0 MiB de tensores), apto para GPUs de 8-12 GB.
  - Gnom-5200: 5.289,8 MiB de archivo (5.275,0 MiB de tensores), la variante más ligera del repositorio.
  - Gnom-6140: 6.222,8 MiB de archivo (6.208,0 MiB de tensores).
  - Q8_0: 9.085,8 MiB de archivo (9.070,7 MiB de tensores), requiere GPUs de 12 GB o más.
- GPU recomendadas: no se especifican modelos concretos en la model card; las pruebas se hicieron con `-ngl 99`, es decir, descargando todas las capas a GPU. Por tamaño, caben en RTX 3060 12 GB, RTX 4070, RTX 4090 y GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: sí, las variantes Q4_K_M, Q5_K_M y Gnom-5200 caben en GPUs de 8 GB; Q8_0 requiere 12 GB o más.
- Opciones de despliegue: llama.cpp (librería declarada), servidor llama.cpp con `-ngl 99 -c 32768 --cache-ram 1024 --reasoning-effort high`, y motores compatibles con GGUF (no se mencionan vLLM, Ollama o TGI en la información disponible).
- Latencia y throughput: no disponibles. La model card menciona que los archivos cuantizados pueden tardar en cargar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ZAYA1.5-8B-Diffusion-MERNIK-GGUF (este repo) | 8.840.069.624 | no disponible (pruebas con `-c 32768`) | apache-2.0 | GGUF | Cuantización MERNIK v1.0; modo AR únicamente |
| Zyphra/ZAYA1.5-8B-Diffusion (base) | 8.840.069.624 | no disponible | apache-2.0 | BF16 | Modelo base con cabeza de difusión; KLD de referencia no es BF16 sino Q8_0 |
| Xylolabs Q4_K_M GPTQ (externo) | no disponible | no disponible | no disponible | Q4_K_M GPTQ/OBS | KLD mean 0,3248, same-top 69,842, 5.352,5 MiB; mejor fidelidad que Gnom-5200 a +63 MiB |

No se dispone de datos de otros modelos comparables de la misma categoría (MoE de ~8B) en la información proporcionada.

## Limitaciones y advertencias

- La cabeza de difusión del modelo base no funciona en llama.cpp: solo está operativo el modo autoregresivo, por lo que se pierde la aceleración multi-token que motivaba la variante "Diffusion".
- El modelo está entrenado y etiquetado únicamente en inglés (`language: [en]`); no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- La model card advierte de que el PPL del modelo "explota" en la wiki y recomienda no usarlo como criterio de calidad; las métricas de fidelidad son KLD frente a una referencia Q8_0, no frente a BF16.
- El suavizado de `gate_up_exps` empeora el KLD de forma monótona sin mejorar las puntuaciones de HumanEval, por lo que no debe aplicarse sin validación.
- La comparación estadística por pares (McNemar) no separa ninguna de las variantes en HumanEval, HE+ ni empties; las diferencias observadas son ruido.
- La cuantización Gnom-5200 tiene peor fidelidad KLD que la Q4_K_M GPTQ externa de Xylolabs (0,5597 frente a 0,3248) a pesar de ocupar menos espacio, lo que sugiere que la estrategia de asignación de bits de MERNIK puede no ser óptima en este modelo.
- Riesgo de alucinación: no se documenta en la model card; al ser un modelo de 8B con cuantización de 4-5 bits, se recomienda validación en producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Zyphra/ZAYA1.5-8B-Diffusion.
- No se documentan sesgos conocidos ni capacidades de tool calling o agentes en la información disponible.
- Los archivos cuantizados pueden tardar en cargar, según advierte la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wepiqx/ZAYA1.5-8B-Diffusion-MERNIK-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Herramienta MERNIK: https://github.com/wepiqx/MERNIK
