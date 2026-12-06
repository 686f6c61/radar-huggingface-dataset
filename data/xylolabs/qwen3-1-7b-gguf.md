# Xylolabs/Qwen3-1.7B-GGUF

## Resumen

Xylolabs/Qwen3-1.7B-GGUF es una familia de cuantizaciones GGUF del modelo base Qwen/Qwen3-1.7B, publicada por Xylolabs para su uso con llama.cpp. El modelo original Qwen3-1.7B es un transformer decoder-only de 2.031.739.904 parámetros (aproximadamente 1,7 mil millones) desarrollado por Alibaba Qwen, orientado a generación de texto y conversación. Esta ficha describe la versión cuantizada, que preserva la licencia Apache 2.0 del modelo base.

La relevancia de esta publicación radica en que ofrece una escalera completa de cuantizaciones (desde Q2_K hasta Q8_0) calibradas con imatrix y evaluadas con divergencia KL frente a la referencia BF16, lo que permite elegir el compromiso entre tamaño y fidelidad con datos medidos. Los ficheros van de 0,88 GB (Q2_K) a 2,17 GB (Q8_0), lo que hace que el modelo quepa en GPUs de consumo y en equipos Apple Silicon.

El contexto declarado en la model card es de 32K tokens para los despliegues de hardware listados. La información disponible no detalla la composición del dataset de entrenamiento original ni los resultados de benchmarks de capacidad, por lo que estos apartados se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3-1.7B); cuantización GGUF para llama.cpp |
| Parámetros totales | 2.031.739.904 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens (según tabla de hardware de la model card) |
| Tipos de cuantización | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen3-1.7B es un transformer decoder-only de aproximadamente 1,7 mil millones de parámetros. Esta publicación no entrena un modelo nuevo: genera cuantizaciones GGUF del checkpoint `70d244cc` de Qwen/Qwen3-1.7B mediante llama.cpp, con calibración imatrix para reducir la pérdida de fidelidad en las cuantizaciones bajas. La model card no detalla la arquitectura interna del modelo base (número de capas, dimensión oculta, cabezas de atención), ni el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; esos datos corresponden a la documentación oficial de Qwen y no se incluyen en la información proporcionada.

La innovación técnica destacable de esta publicación es la evaluación de fidelidad: se reporta divergencia KL media y acuerdo top-1 frente a la referencia BF16 en WikiText-2 y en prosa reservada, lo que permite comparar cuantizaciones con métricas objetivas en lugar de solo por tamaño. No se mencionan técnicas como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Generación de texto y conversación multi-turno, según la etiqueta `conversational` del repositorio.
- Inferencia local con llama.cpp, incluido el comando `llama-cli -hf Xylolabs/Qwen3-1.7B-GGUF:Q4_K_M`.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que permite servir el modelo a través de infraestructura compatible con GGUF.
- Cuantizaciones desde Q2_K hasta Q8_0 para ajustar el equilibrio entre memoria y fidelidad.
- Capacidades específicas del modelo base (razonamiento, código, matemáticas, tool calling, modo thinking) no están documentadas en esta model card; deben consultarse en la ficha de Qwen/Qwen3-1.7B.
- Idiomas soportados no disponibles en la información proporcionada.

## Casos de uso

- Prototipado local en portátil: usar Q4_K_M (1,28 GB) con llama.cpp para probar pipelines de generación de texto sin GPU dedicada, gracias a que el fichero cabe en memoria RAM convencional.
- Asistente conversacional en el borde: desplegar Q4_K_S o IQ4_XS en una GPU de consumo para un chatbot de atención al cliente con contexto de hasta 32K tokens, donde el coste de memoria es el factor limitante.
- Generación de texto en lote sobre CPU: emplear Q2_K (0,88 GB) para tareas de clasificación o resumen donde la fidelidad top-1 del 71 % en WikiText-2 sea aceptable y se priorice el throughput.
- Evaluación de cuantizaciones: usar la tabla de divergencia KL y acuerdo top-1 de la model card para seleccionar la cuantización adecuada según el presupuesto de memoria y la tolerancia a degradación, sin necesidad de re-evaluar.
- Despliegue en Apple Silicon: ejecutar Q8_0 (2,17 GB) en un Mac Studio con 128 GB de memoria unificada para inferencia con contexto de 32K, según la tabla de hardware del autor.
- Servicio compatible con endpoints: integrar el GGUF en un servidor compatible para exponer el modelo como API interna en entornos de desarrollo o pruebas.
- Fine-tuning ligero o destilación: usar el modelo base Qwen3-1.7B (no la cuantización) como punto de partida para ajuste, ya que las cuantizaciones GGUF no están pensadas para entrenamiento.

## Benchmarks y rendimiento

La model card no publica benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.). Sí publica métricas de fidelidad de cuantización frente a la referencia BF16:

| Cuantización | Tamaño | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q2_K | 0,88 GB | 0,535481 | 71,05 % | 0,696087 | 65,39 % |
| Q3_K_M | 1,07 GB | 0,173089 | 83,28 % | 0,201476 | 80,96 % |
| IQ4_XS | 1,18 GB | 0,077986 | 88,36 % | 0,083841 | 87,41 % |
| Q4_K_S | 1,24 GB | 0,064579 | 89,28 % | 0,065105 | 88,60 % |
| Q4_K_M | 1,28 GB | 0,060707 | 89,83 % | 0,060003 | 89,14 % |
| Q5_K_M | 1,47 GB | 0,023418 | 93,45 % | 0,023577 | 92,66 % |
| Q6_K | 1,67 GB | 0,010279 | 95,67 % | 0,009906 | 95,56 % |
| Q8_0 | 2,17 GB | 0,003164 | 97,50 % | 0,003146 | 97,47 % |

No se han publicado resultados de benchmarks de capacidad en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde menos de 1 GB (Q2_K, 0,88 GB) hasta 2,17 GB (Q8_0), más el espacio para la caché KV según la longitud de contexto.
- GPU recomendadas según la model card: RTX 4090 / 3090 (24 GB) con Q8_0 y contexto de 32K; RTX 5090 (32 GB); RTX 6000 Ada (48 GB); H100 (80 GB); RTX PRO 6000 (96 GB).
- Cabe en GPU de consumo: sí, cualquier cuantización cabe en GPUs con 4 GB o más de VRAM; la tabla del autor valida Q8_0 con 32K de contexto en RTX 4090/3090.
- Apple Silicon: Mac Studio M5 Max (128 GB) con Q8_0 y 32K de contexto, según la model card.
- Opciones de despliegue: llama.cpp (`llama-cli`, servidor compatible con endpoints); no se mencionan vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

La información proporcionada no incluye datos de otros modelos comparables. Se indica a continuación lo que puede afirmarse con los datos disponibles:

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-GGUF | 2.031.739.904 | 32K | Apache 2.0 | GGUF | Cuantizaciones con imatrix y evaluación KL |
| Qwen/Qwen3-1.7B (base) | 2.031.739.904 | no disponible en esta ficha | Apache 2.0 | safetensors | Modelo original sin cuantizar |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible | Sin datos en la información proporcionada |

## Limitaciones y advertencias

- Las cuantizaciones bajas degradan la fidelidad: Q2_K alcanza solo un 65,39 % de acuerdo top-1 en held-out y una KL de 0,696087, frente al 97,47 % y 0,003146 de Q8_0; para producción se recomienda Q5_K_M o superior.
- Riesgo de alucinación inherente al modelo base Qwen3-1.7B; no se documenta en esta ficha ninguna mitigación específica.
- Sesgos conocidos del modelo base no disponibles en la información proporcionada.
- Idiomas soportados no disponibles; conviene verificar el comportamiento multilingüe en la ficha del modelo base antes de desplegar en producción.
- Las cuantizaciones GGUF están pensadas para inferencia, no para entrenamiento ni fine-tuning.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen3-1.7B para confirmar condiciones adicionales.
- El contexto de 32K está validado en la tabla de hardware del autor; contextos mayores no están documentados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: no enlazado explícitamente en la información disponible
