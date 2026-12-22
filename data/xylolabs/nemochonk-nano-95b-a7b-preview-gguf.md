# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-GGUF es la version cuantizada en formato GGUF del modelo Mistral 5 Nano Preview, un modelo de lenguaje multimodal de tipo mixture-of-experts (MoE) con 95.200 millones de parametros totales y 6.700 millones activos por token. Lo desarrolla Mistral AI en colaboracion con NVIDIA dentro de la Nemotron Coalition, y esta publicacion concreta la firma Xylolabs con cuantizaciones calibradas mediante imatrix para su uso en llama.cpp.

El modelo resuelve el problema de servir capacidad de frontera en una sola GPU: gracias a sus 6,7B parametros activos y a la cuantizacion MXFP4, cabe en una H100 o H200 y mantiene un coste de inferencia bajo en cargas de alto volumen. Ademas ofrece una ventana de contexto de 1 millon de tokens, entrada multimodal (texto e imagen) y un nivel de esfuerzo de razonamiento configurable por peticion (low, high, max).

Esta ficha es relevante ahora porque la publicacion de Xylolabs amplia el acceso al modelo base a entornos sin GPUs de datacenter: las cuantizaciones van desde 53,35 GB (MXFP4_MOE) hasta 21,53 GB (IQ1_S), lo que permite ejecutar el modelo en hardware de consumo con degradacion controlada y documentada en terminos de perplejidad y KL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts) de tipo transformer, con atencion dispersa (sparse-attention) e indexer; arquitectura `nemochonk` en llama.cpp |
| Parametros totales | 95.192.439.439 (95,2B) |
| Parametros activos | 6,7B |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | MXFP4_MOE (4,48 bpw), Q3_K_XL (3,71 bpw), IQ3_XXS (3,41 bpw), IQ2_XS (2,73 bpw), IQ2_XXS (2,37 bpw), IQ1_M (2,08 bpw), IQ1_S (1,81 bpw) |
| Idiomas soportados | Aproximadamente 50 idiomas (segun la model card del modelo base); lista detallada no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (etiqueta Hub: `other`) |
| Formato de pesos | GGUF (llama.cpp); el modelo base usa MXFP4 |
| Tokenizer | n4-v6, vocabulario de ~262.000 tokens |
| Modalidades | Entrada de texto e imagen, salida de texto |
| Esfuerzo de razonamiento | Low / High / Max (por defecto: High) |
| Tamano del repo | 245,1 GB |
| Descargas | 25.359 |

## Arquitectura y entrenamiento

El modelo es un MoE con 95,2B parametros totales y 6,7B activos por token, lo que reduce el coste computacional de la inferencia sin renunciar a la capacidad de un modelo de mayor tamano. La model card menciona pesos especificos para el router, el indexer de atencion dispersa y las conexiones residuales ("hyper-connection"), lo que confirma una arquitectura con mecanismos de enrutamiento y atencion esparcida que permiten gestionar contextos de hasta 1M tokens. El modelo base se distribuye en precision MXFP4 y requiere una H100 o H200 en FP8 para su despliegue de referencia.

Mistral 5 Nano Preview es el primer modelo preentrenado conjuntamente por Mistral AI y NVIDIA a traves de la Nemotron Coalition. No se dispone de informacion publicada en esta ficha sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Las cuantizaciones de Xylolabs siguen una estrategia mixta: los expertos MoE enrutados se cuantizan desde MXFP4_MOE nativo hasta IQ1_S calibrado con imatrix, mientras que el router, el indexer de atencion dispersa y los pesos de hyper-connection se mantienen en F32/BF16 nativos, y las proyecciones no enrutadas se conservan entre BF16 y Q5_K. Esta preservacion selectiva de capas criticas es una innovacion tecnica destacable que limita la perdida de calidad en las cuantizaciones mas agresivas.

## Capacidades

- Generacion de texto y razonamiento con nivel de esfuerzo configurable (low, high, max).
- Procesamiento de imagenes como entrada (multimodal texto+imagen a texto).
- Generacion de codigo y resolucion de problemas matematicos.
- Ventana de contexto de 1M tokens para documentos largos y sesiones agenticas extendidas.
- Razonamiento multi-paso y flujos agenticos con descomposicion explicita de tareas.
- Soporte multilingue en aproximadamente 50 idiomas.
- Capacidad de traduccion y resumen de documentos extensos.
- No se dispone de informacion explicita sobre soporte de tool calling o function calling en la documentacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historial extenso gracias a su ventana de 1M tokens, manteniendo coherencia en sesiones largas y con coste reducido al activar solo 6,7B parametros por token.
- Generacion de codigo en produccion: con 95,2B parametros totales y 6,7B activos, puede integrarse en pipelines de CI/CD o asistentes de IDE que requieren baja latencia y alto volumen, usando el nivel de esfuerzo low para tareas bien definidas.
- Analisis de documentos largos: informes financieros, expedientes legales o libros tecnicos de cientos de miles de tokens caben en una sola ventana sin necesidad de troceado ni recuperacion externa.
- Asistentes con vision: interpretacion de capturas de pantalla, diagramas tecnicos o imagenes de producto combinadas con texto para soporte tecnico o documentacion.
- Traduccion y localizacion multilingue: cobertura de aproximadamente 50 idiomas en un unico modelo, util para plataformas de contenido global que necesitan traduccion de calidad frontera sin desplegar varios modelos.
- Investigacion y fine-tuning local: investigadores pueden ejecutar el modelo cuantizado en una sola GPU y experimentar con ajuste fino o evaluacion en dominios especificos.
- Flujos agenticos de larga duracion: sesiones de agente que acumulan contexto durante horas o dias, aprovechando la ventana de 1M tokens y el modo de razonamiento max para tareas complejas.
- Copilotos empresariales de alto volumen: el bajo numero de parametros activos permite servir muchas peticiones concurrentes en una H100/H200, adecuado para despliegues SaaS con coste por token contenido.

## Benchmarks y rendimiento

La model card de Xylolabs publica metricas de calidad de cuantizacion medidas con `llama-perplexity` sobre 160x512 tokens en WikiText-2, Mistral v15 chat y texto reservado, comparadas contra la referencia nativa MXFP4 + BF16:

| Cuantizacion | Tamano | bpw | Mean KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|
| MXFP4_MOE | 53,35 GB | 4,48 | 0,00243 | 98,04% | 7/7 |
| Q3_K_XL | 44,20 GB | 3,71 | 0,03340 | 92,75% | 7/7 |
| IQ3_XXS | 40,60 GB | 3,41 | 0,09464 | 87,91% | 7/7 |
| IQ2_XS | 32,44 GB | 2,73 | 0,34821 | 76,97% | 7/7 |
| IQ2_XXS | 28,21 GB | 2,37 | 0,52928 | 71,63% | 7/7 |
| IQ1_M | 24,74 GB | 2,08 | 0,85371 | 64,39% | 6/7 |
| IQ1_S | 21,53 GB | 1,81 | 1,15735 | 58,81% | 6/7 |

La model card del modelo base menciona un indice "Artificial Analysis Intelligence Index v5.0.2" y una tabla comparativa con Inkling 2 Small (594B total, 17B activos), Qwen4 35B A3B (35B total, 3B activos) y Qwen3.8-Flash-Next (125B total, 6B activos), pero los valores numericos de esa comparativa no aparecen en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 21,53 GB (IQ1_S) y 53,35 GB (MXFP4_MOE) solo para pesos; hay que anadir el espacio de la KV cache, que crece con la ventana de contexto (hasta 1M tokens).
- GPU recomendadas por el autor del modelo base: 1x H100 o 1x H200 en FP8 para el modelo sin cuantizar.
- Cabe en GPU de consumo: las cuantizaciones IQ2_XXS (28,21 GB), IQ1_M (24,74 GB) e IQ1_S (21,53 GB) caben en GPUs de 24-32 GB como RTX 4090 (24 GB, con IQ1_S justo en el limite) o RTX 5090 (32 GB) si se reduce la longitud de contexto para la KV cache.
- Opciones de despliegue: llama.cpp (`llama-server`) con soporte de arquitectura `nemochonk`; requiere `-fit off` y `--special` para tokenizacion `tekken` de Mistral v15. Ejemplo: `llama-server -hf Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GGUF:Q3_K_XL -ngl 99 -c 8192 -fit off --special`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Mistral 5 Nano Preview (NemoChonk 95B) | 95,2B | 6,7B | 1M | Mistral 5 Ecosystem Open-Weight License | Hugging Face (base y GGUF) |
| Inkling 2 Small | 594B | 17B | no disponible | no disponible | no disponible |
| Qwen4 35B A3B | 35B | 3B | no disponible | no disponible | no disponible |
| Qwen3.8-Flash-Next | 125B | 6B | no disponible | no disponible | no disponible |

Los tres modelos alternativos aparecen citados en la tabla comparativa de la model card del modelo base, pero no se han proporcionado sus especificaciones completas ni sus resultados numericos en la informacion disponible.

## Limitaciones y advertencias

- La model card advierte explicitamente de que el modelo no esta disenado para diagnostico medico, asesoramiento legal ni otras decisiones de alto riesgo sin revision humana.
- Riesgo de alucinacion: no se documentan tasas especificas, pero es un riesgo inherente a los modelos de lenguaje que debe mitigarse con verificacion en produccion.
- Las cuantizaciones por debajo de 4,5 bpw (IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S) muestran degradacion significativa: Mean KL de 0,35 a 1,16 y Top-1 entre 58,81% y 76,97%, frente al 98,04% de MXFP4_MOE. IQ1_M e IQ1_S solo aprueban 6 de 7 pruebas del answer check.
- La licencia Mistral 5 Ecosystem Open-Weight License impone restricciones especificas para uso comercial que deben revisarse antes de desplegar en produccion; no es una licencia permisiva tipo Apache o MIT.
- La lista detallada de idiomas soportados no esta disponible; solo se indica "aproximadamente 50 idiomas".
- El despliegue requiere una version de llama.cpp con soporte de la arquitectura `nemochonk` y los flags `-fit off` y `--special`; versiones antiguas no funcionaran.
- El repo ocupa 245,1 GB, por lo que la descarga completa de todas las cuantizaciones no es practica para la mayoria de usuarios; conviene descargar solo la variante deseada.
- No se dispone de informacion sobre sesgos conocidos del modelo en la documentacion proporcionada.

## Enlaces

- Repositorio GGUF (Xylolabs): https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base (Mistral AI): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio de Xylolabs en GitHub (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
- Documentacion de benchmarks de las cuantizaciones: BENCHMARKS.md y accuracy-by-size.csv dentro del repositorio GGUF
