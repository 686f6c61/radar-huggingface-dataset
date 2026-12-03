# shreenidhics13/sarvam-30b-GGUF

## Resumen

Sarvam-30B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Sarvam AI, orientado a despliegue práctico con razonamiento y generación de código sólidos, además de calidad conversacional en lenguas índicas. La versión aquí descrita es una conversión a formato GGUF publicada por el usuario shreenidhics13 para su uso con llama.cpp y aplicaciones compatibles, no el modelo original en safetensors. El modelo base cuenta con aproximadamente 32.152 millones de parámetros totales y unos 2.400 millones de parámetros activos por token (excluyendo embeddings), lo que permite inferencia en equipos con recursos limitados.

La arquitectura es `SarvamMoEForCausalLM` (tipo `sarvam_moe`), con 19 capas que combinan bloques densos y MoE, 128 expertos enrutados con enrutamiento top-6 más un experto compartido, atención GQA con 4 cabezas KV y un `rope_theta` elevado (8e6) pensado para contexto largo. La conversión a GGUF se realiza mediante la ruta Sarvam → `bailingmoe2` de llama.cpp, por lo que requiere una versión reciente de llama.cpp o una aplicación que la incluya.

El interés de esta ficha radica en que ofrece un conjunto amplio de cuantizaciones (desde Q8_0 hasta Q1_0, pasando por Q4_K_M, IQ4_XS, MXFP4_MOE y recetas ternarias/binarias experimentales) que permiten ejecutar un modelo de ~30B en máquinas de 16–32 GB de RAM, algo relevante para desarrolladores que necesitan capacidades multilingües índicas sin infraestructura de GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SarvamMoEForCausalLM (`sarvam_moe`), Mixture-of-Experts con 19 capas, FFN densa + MoE |
| Parametros totales | 32.152.650.368 (~32,15B) |
| Parametros activos | ~2,4B no-embedding por token |
| Longitud de contexto | no disponible (el `rope_theta=8e6` sugiere contexto largo, pero no se especifica la ventana exacta) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_1, Q5_K_M, Q5_K_S, Q5_0, Q4_1, Q4_K_M, MXFP4_MOE, IQ4_NL, Q4_K_S, Q4_0, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, TQ2_0, TQ1_0, Q1_0 |
| Idiomas soportados | en, hi, bn, ta, te, mr, gu, kn, ml, pa, or, as, ur, sa, ne, sd, kok, mai, doi, mni, sat, ks, bo |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base original en safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 19 capas que intercalan bloques de FFN densa (`intermediate_size=8192`) y bloques MoE (`moe_intermediate_size=1024`). Cada bloque MoE dispone de 128 expertos enrutados con enrutamiento top-6 y un experto compartido adicional, con gating sigmoide y escalado de expertos enrutados según la model card upstream. La atención usa GQA con `num_key_value_heads=4` y un `rope_theta` de 8e6, lo que apunta a un diseño para contexto largo. La conversión a GGUF se realiza a través de la ruta `bailingmoe2` de llama.cpp, con manejo del sesgo de expertos en tiempo de conversión.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada; la model card remite a la model card upstream y al blog de Sarvam AI para benchmarks y notas de entrenamiento oficiales. La model card indica que el entrenamiento enfatizó el contexto y las lenguas índicas, y que el modelo está diseñado para soportar flujos multilingües con tool calling.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y generación de código, según la model card upstream.
- Soporte de tool calling / function calling (indicado en la model card).
- Capacidades multilingües amplias: 23 idiomas listados, con foco en lenguas índicas (hindi, bengalí, tamil, telugu, maratí, gujarati, kannada, malayalam, punyabí, oriya, asamés, urdu, sánscrito, nepalí, sindhi, konkani, maithili, dogri, manipuri, sánscrito, cachemir, bodo).
- Diseñado para despliegue en entornos con recursos limitados gracias a su ratio de parámetros activos (~2,4B).
- No se mencionan capacidades de visión, audio ni modo "thinking" explícito en la información disponible.

## Casos de uso

- Atención al cliente en lenguas índicas: el modelo puede mantener conversaciones multi-turno en hindi, bengalí, tamil, telugu y otras lenguas listadas, lo que permite desplegar un asistente único para varios mercados del sur de Asia sin modelos separados por idioma.
- Generación de código en producción: con soporte de tool calling, puede integrarse en pipelines de CI/CD o en asistentes de IDE que necesiten invocar funciones y generar parches en un modelo de ~2,4B activos, apto para servidores sin GPU de datacenter.
- Procesamiento de documentos multilingües: resumen, extracción y reescritura de textos en 23 idiomas, útil para backends de gestión documental en organismos con corpus en lenguas índicas.
- Despliegue en edge o portátil: con cuantizaciones IQ4_XS (16,62 GiB) o Q3_K_S (13,55 GiB) puede ejecutarse en un portátil de 24 GB de RAM, lo que habilita prototipos y demos locales sin conexión.
- Asistentes conversacionales on-premise: al ser Apache 2.0 y ejecutable con llama.cpp, encaja en entornos con requisitos de soberanía de datos donde no se puede enviar tráfico a APIs externas.
- Traducción y localización asistida: combinación de capacidades multilingües con contexto largo (rope_theta alto) para traducir y adaptar contenido entre inglés y lenguas índicas en lotes.
- Investigación en eficiencia MoE: el conjunto de cuantizaciones extremas (TQ2_0, TQ1_0, Q1_0) permite estudiar el impacto de la compresión agresiva en un MoE de 128 expertos con top-6.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card upstream (`sarvamai/sarvam-30b`) y al blog de Sarvam AI para los benchmarks oficiales.

## Requisitos de hardware

- VRAM/RAM estimada según cuantización (la RAM sigue el tamaño del fichero, ya que los expertos inactivos permanecen en disco/memoria):
  - Q8_0: 31,86 GiB de fichero, 36–40 GB de RAM recomendada.
  - Q6_K: 24,85 GiB, 28–34 GB.
  - Q5_K_M: 21,57 GiB, 24–30 GB.
  - Q4_K_M (recomendada): 18,48 GiB, 22–28 GB.
  - IQ4_XS: 16,62 GiB, 18–24 GB.
  - Q3_K_S: 13,55 GiB, 16–22 GB.
  - Q2_K: 11,64 GiB, 16–22 GB.
  - TQ2_0 (experimental): 8,88 GiB, 12–16 GB.
  - TQ1_0 (experimental): 7,57 GiB, 8–12 GB.
  - Q1_0 (experimental): 5,18 GiB, 10–14 GB.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, Q4_K_M (18,48 GiB) encaja en GPUs de 24 GB (RTX 4090, A10G, L4 24 GB); Q8_0 requiere ~32 GiB y apunta a A100 40 GB o H100.
- Cabe en GPU de consumo: sí, con cuantizaciones Q4_K_M o inferiores en tarjetas de 24 GB; las variantes IQ4_XS y Q3_K_S permiten incluso configuraciones con 16–24 GB.
- Opciones de despliegue: llama.cpp (requiere versión reciente con soporte Sarvam/`bailingmoe2`), y aplicaciones que empaqueten llama.cpp. No se mencionan otras opciones (vLLM, TGI, Ollama) en la información disponible.
- Latencia y throughput: no disponibles. La model card solo indica núcleos de CPU recomendados (8–16 cores en la mayoría de cuantizaciones, 12+ para Q8_0).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base comparte categoría con otros MoE de ~30B totales y pocos parámetros activos, pero no se aportan cifras de rendimiento para una comparación rigurosa.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Sarvam-30B (esta ficha) | ~32,15B | ~2,4B | no disponible | Apache 2.0 | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Esta ficha describe una conversión GGUF de terceros (`shreenidhics13/sarvam-30b-GGUF`), no el modelo oficial; la calidad puede variar respecto al original y conviene validar contra la model card upstream.
- Requiere una versión reciente de llama.cpp con soporte Sarvam/`bailingmoe2`; versiones antiguas no cargarán el modelo.
- Las cuantizaciones de 2 bits y menores (TQ2_0, TQ1_0, Q1_0) están marcadas como experimentales y pueden degradar notablemente la calidad; Q1_0 además está pensada para contexto corto.
- Riesgo de alucinación: no se documentan tasas de alucinación ni evaluaciones de fidelidad en la información disponible.
- Sesgos: no se documentan sesgos específicos; al estar entrenado con énfasis en lenguas índicas, el rendimiento en otras lenguas puede ser desigual.
- Contexto máximo no especificado: aunque el `rope_theta` alto sugiere soporte de contexto largo, no se confirma la ventana exacta, por lo que no debe asumirse un límite concreto en producción.
- Licencia Apache 2.0 permite uso comercial, pero al tratarse de una conversión de terceros conviene verificar la licencia del modelo base y las obligaciones de atribución.
- El tamaño del repositorio (370,4 GB) implica que descargar todas las cuantizaciones es costoso; conviene bajar solo el fichero necesario.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido, por lo que no deben asumirse.

## Enlaces

- Repositorio GGUF: https://huggingface.co/shreenidhics13/sarvam-30b-GGUF
- Modelo base: https://huggingface.co/sarvamai/sarvam-30b
- Blog de Sarvam AI: https://www.sarvam.ai/blogs/sarvam-30b-105b
- Web de Sarvam AI: https://www.sarvam.ai/
- llama.cpp: https://github.com/ggml-org/llama.cpp
