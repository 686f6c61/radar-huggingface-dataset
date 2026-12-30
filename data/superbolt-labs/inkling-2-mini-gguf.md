# superbolt-labs/Inkling-2-Mini-GGUF

## Resumen

Inkling-2-Mini en formato GGUF es una recopilación de cuantizaciones publicada por superbolt-labs sobre el modelo base thinkingmachines/Inkling-2-Mini, un modelo MoE híbrido con bucle ("hybrid looped MoE") y 1M de contexto nativo. El artefacto está orientado a inferencia local con llama.cpp y suma un proyector visual BF16 que habilita entrada multimodal (imagen + texto).

La colección se distingue por su escalera de cuantizaciones calibradas con una matriz de importancia de cinco dominios disjunta y verificadas frente a la referencia BF16 mediante divergencia KL en FP64 exacta. Además de las cuantizaciones K-quant e i-quant habituales, incluye variantes nativas para GPU Blackwell: SB-NVFP4 (construida desde un checkpoint W4A16 NVFP4 y que preserva expertos y tensores de escala nativos) y SB-MXFP4.

Es relevante ahora porque reduce un modelo de 26.070.385.152 parámetros a ficheros de 11-26 GiB ejecutables en hardware de consumo y de gama de estación de trabajo, con un contexto de hasta 1M tokens y datos de rendimiento medidos en GB10. La licencia es Apache-2.0 y el repo pesa 50,2 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido con bucle ("hybrid looped MoE"); 8 capas de atención global completa y 40 capas de sliding-window con ventana w=1024 |
| Parametros totales | 26.070.385.152 (metadatos del Hub); parámetros activos no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens nativos (límite por petición individual) |
| Tipos de cuantizacion | Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL, IQ4_XS, Q3_K_XL, IQ3_XXS, Q2_K_XL, SB-NVFP4 y SB-MXFP4; KV cache en Q8_0, Q4_0 o BF16; proyector multimodal en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un MoE híbrido con bucle que combina capas de atención global completa con 40 capas de atención de ventana deslizante limitadas a 1.024 tokens, lo que abarata el coste del contexto largo: el consumo de KV cache declarado es de 17,00 KiB/token en Q8_0 (32,00 KiB/token en BF16 y 9,00 KiB/token en Q4_0). El contexto nativo declarado es de 1M tokens; los totales superiores que aparecen en la tabla de cuantizaciones corresponden a capacidad agregada de KV entre flujos concurrentes, no a una petición individual.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO en el modelo original. En el proceso de cuantización, superbolt-labs aplica una matriz de importancia de cinco dominios disjunta (model.imatrix.gguf, 87 MiB) y una selección de precisión guiada por sensibilidad ("SuperBolt Dynamic"). La variante SB-NVFP4 se construye desde un checkpoint W4A16 NVFP4 con MAE 4/6, preservando expertos y tensores de escala nativos mientras protege atención, embeddings y routers en mayor precisión. La verificación se realiza con divergencia KL exacta en FP64 frente a la referencia BF16.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta "conversational").
- Entrada multimodal imagen + texto mediante el proyector Inkling-2-Mini-mmproj-BF16.gguf (613 MiB, BF16 sin pérdida).
- Procesamiento de contexto muy largo: hasta 1M tokens nativos por petición, con atención de ventana deslizante para reducir el coste de memoria.
- Compatibilidad con endpoints y con la plantilla de chat vía --jinja en llama-server.
- Uso con llama.cpp, incluida atención flash (-fa 1) y cuantización del KV cache.
- Razonamiento multilingüe, soporte de tool calling o agentes: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos en local: un repositorio completo, una tesis o expedientes jurídicos pueden introducirse hasta 1M tokens en una sola petición; la combinación de 8 capas globales y 40 capas de ventana de 1.024 tokens mantiene un consumo de KV de solo 17 KiB/token en Q8_0.
- Asistente multimodal de diagnóstico técnico: con mmproj-BF16 se pueden adjuntar capturas de errores, diagramas de arquitectura o fotografías de equipos y pedir explicaciones junto a texto en la misma conversación.
- Despliegue en estación de trabajo con GPU Blackwell: la variante SB-NVFP4 (14,92 GiB, KLD 0,0073 y 97,40% de Top-1%) aprovecha las unidades FP4 nativas del hardware, con 883 tok/s de prefill y 31,3 tok/s de decodificación medidos en GB10.
- Generación aumentada por recuperación (RAG) sobre corpus grandes: el contexto de 1M tokens permite apilar muchos documentos recuperados sin segmentación agresiva; la cuantización Q4_K_XL ocupa 16,97 GiB y conserva un 98,03% de Top-1%.
- Servicio de chat multi-turno con llama-server: el ejemplo oficial arranca con -c 131072, KV en Q8_0, atención flash y --jinja, exponiendo una API HTTP en el puerto 8080 apta para integración en aplicaciones internas.
- Prototipado en una sola GPU de 24 GB: según la tabla, con Q5_K_XL (19,52 GiB) quedan 3,0 GiB disponibles para KV (172K tokens), suficiente para contextos medianos sin recurrir a offload.
- Evaluación de calidad de cuantizaciones: los recibos publicados (gguf_5domain_kld.json y gb10_speed_benchmarks.json) permiten reproducir la comparativa KLD/Top-1% y decidir el punto de la escalera adecuado a cada restricción de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos medidos que sí se aportan son de fidelidad frente al modelo BF16 (KLD y porcentaje de Top-1%) y de velocidad en GB10:

| GGUF | Tamano | KLD medio | Top-1% | Decode tg128 (GB10) | Prefill pp2048 (GB10) | KV disponible (24G / 32G, Q8_0) |
|---|---:|---:|---:|---:|---:|---|
| SB-Q8_0 | 26,31 GiB | 0,0024 | 98,87% | 28,1 tok/s | 697 tok/s | — / 4,2G (244K) |
| SB-Q6_K_XL | 23,25 GiB | 0,0018 | 98,78% | 28,8 tok/s | 661 tok/s | — / 7,3G (429K) |
| SB-Q5_K_XL | 19,52 GiB | 0,0030 | 98,30% | 31,2 tok/s | 670 tok/s | 3,0G (172K) / 11,0G (654K) |
| SB-Q4_K_XL | 16,97 GiB | 0,0042 | 98,03% | 31,2 tok/s | 693 tok/s | 5,5G (325K) / 13,5G (807K) |
| SB-NVFP4 | 14,92 GiB | 0,0073 | 97,40% | 31,3 tok/s | 883 tok/s | 7,6G (448K) / 15,6G (930K) |
| SB-MXFP4 | 14,21 GiB | 0,0287 | 94,36% | 33,5 tok/s | 777 tok/s | 8,3G (491K) / 16,3G (973K) |
| SB-IQ4_XS | 14,44 GiB | 0,0056 | 97,66% | 35,8 tok/s | 712 tok/s | 8,1G (478K) / 16,1G (960K) |
| SB-Q3_K_XL | 13,92 GiB | 0,0096 | 96,85% | 33,5 tok/s | 670 tok/s | 8,6G (509K) / 16,6G (1,01M) |
| SB-IQ3_XXS | 12,48 GiB | 0,0135 | 96,14% | 32,0 tok/s | 699 tok/s | 10,0G (596K) / 18,0G (1,10M) |
| SB-Q2_K_XL | 11,21 GiB | 0,0315 | 94,20% | 36,3 tok/s | 663 tok/s | 11,3G (672K) / 19,3G (1,18M) |

## Requisitos de hardware

- Memoria: las cuantizaciones van de 11,21 GiB (Q2_K_XL) a 26,31 GiB (Q8_0), a lo que hay que sumar el KV cache (17 KiB/token en Q8_0, 32 KiB/token en BF16) y los 613 MiB del proyector visual si se usa multimodal.
- GPU de consumo: las variantes de 11-14 GiB (Q2_K_XL, IQ3_XXS, Q3_K_XL, Q4_K_XL en parte) caben en tarjetas de 16 GB; Q5_K_XL (19,52 GiB) y Q4_K_XL (16,97 GiB) son el límite práctico para tarjetas de 24 GB, donde según el autor quedan 3,0 y 5,5 GiB de KV respectivamente. Q8_0 y Q6_K_XL requieren 32 GB de VRAM.
- GPU de estación de trabajo: los datos de velocidad se midieron concretamente en GB10 (GPU Blackwell). Las variantes SB-NVFP4 y SB-MXFP4 requieren hardware Blackwell para aprovechar las unidades FP4 nativas.
- Despliegue: llama.cpp es el runtime de referencia (llama-server); las etiquetas incluyen endpoints_compatible, por lo que el GGUF es servible desde clientes compatibles con endpoints. vLLM, TGI u Ollama no aparecen en la información disponible como soportados explícitamente.
- Rendimiento medido en GB10: decodificación entre 28,1 y 36,3 tok/s según cuantización; prefill entre 661 y 883 tok/s, con el máximo en SB-NVFP4.
- Opciones de ahorro: cuantizar el KV cache a Q8_0 (17 KiB/token) o Q4_0 (9 KiB/token) multiplica la capacidad de contexto a igualdad de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad/rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini SuperBolt Dynamic GGUF (este) | 26,07B (MoE híbrido) | 1M | KLD 0,0018-0,0315 según cuantización; 28,1-36,3 tok/s en GB10 | Apache-2.0 | GGUF en Hugging Face + recetas en GitHub |
| thinkingmachines/Inkling-2-Mini (base) | 26,07B | 1M | Referencia BF16 de la que derivan las cuantizaciones | no disponible en la información proporcionada | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: solo se dispone del modelo base como punto de comparación directo; no hay datos de otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- No se dispone de resultados de benchmarks de tareas (razonamiento, código, matemáticas) del modelo base ni de las cuantizaciones, por lo que la calidad se respalda únicamente en métricas de fidelidad frente al BF16 (KLD y Top-1%).
- Las cuantizaciones agresivas degradan de forma notoria: SB-Q2_K_XL baja al 94,20% de Top-1% y SB-MXFP4 al 94,36%, frente al 98,87% de Q8_0. Para producción conviene validar la cuantización elegida con evaluaciones propias.
- El contexto de 1M tokens es por petición, pero la capacidad real depende de la VRAM libre; en 24 GB con Q5_K_XL solo hay KV para unos 172K tokens en Q8_0.
- Las variantes SB-NVFP4 y SB-MXFP4 están pensadas para GPU Blackwell; su ventaja no se materializa en arquitecturas anteriores.
- La multimodalidad requiere cargar el proyector mmproj-BF16 (613 MiB), que suma memoria y solo está disponible en BF16 (no hay versiones cuantizadas del proyector publicadas).
- No consta información sobre idiomas soportados ni sobre sesgos conocidos; el campo de idiomas está vacío en el Hub.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base no expone su licencia en la información disponible y conviene verificarla antes de redistribuir.
- Riesgo de alucinación inherente a modelos de lenguIlaje generativos; no hay datos de mitigación específicos en la model card.
- El repo tiene apenas 0 descargas y 0 likes y fue creado el mismo día de la ficha (30 de diciembre de 2026), por lo que la comunidad todavía no ha validado las cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/superbolt-labs/Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Colección de la familia: https://huggingface.co/collections/superbolt-labs/inkling-2-mini-6b2fcc2d2164d6df3f06cf88
- Recetas de despliegue: https://github.com/superbolt-labs/recipes
- Arte adicional del repo: assets/overview_light.png, assets/quality_frontier_light.png, assets/speed_throughput_light.png (rutas dentro del repositorio de Hugging Face)
