# Xylolabs/MiniCPM5-2B-GGUF

## Resumen

MiniCPM5-2B-GGUF es la colección de cuantizaciones en formato GGUF del modelo base openbmb/MiniCPM5-2B, publicada por Xylolabs. El modelo base es un transformer denso de 2.516.756.480 parámetros (aproximadamente 2,5 mil millones) desarrollado por OpenBMB, orientado a conversación y generación de texto. Esta versión GGUF permite ejecutar el modelo en CPU y GPU de consumo mediante llama.cpp, con un abanico de cuantizaciones que va desde BF16 (5,04 GB) hasta IQ1_S (0,69 GB).

La relevancia de esta ficha radica en que ofrece una vía práctica para desplegar un modelo de 2,5B en hardware modesto: la cuantización MIX-Q4_K_M ocupa 1,56 GB, lo que lo hace viable en portátiles y equipos sin GPU dedicada. El repositorio incluye además una matriz de calibración (imatrix.gguf) y métricas de fidelidad (KL y top-1) frente a BF16 sobre WikiText-2, chat y texto reservado, lo que permite elegir la cuantización con criterio medido y no solo por tamaño.

La licencia es Apache 2.0, lo que facilita el uso comercial. El modelo se publicó en diciembre de 2026 y acumula más de 11.000 descargas, señal de adopción temprana en la comunidad de inferencia local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (detalles internos no disponibles en la información proporcionada) |
| Parámetros totales | 2.516.756.480 (aprox. 2,5B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (según el ejemplo de ejecución con `-c 32768`) |
| Tipos de cuantización | BF16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, IQ4_NL, Q4_K_S, Q4_0, IQ4_XS, Q3_K_L, Q3_K_M, IQ3_M, IQ3_S, Q3_K_S, Q2_K, IQ3_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de aproximadamente 2,5B parámetros. La información proporcionada no detalla la composición del dataset de entrenamiento, el número de tokens, ni si se aplicaron fases de RLHF, DPO u otras técnicas de alineación. Tampoco se especifican innovaciones arquitectónicas concretas (atención lineal, decodificación especulativa, etc.) más allá de que se trata de un modelo conversacional.

Lo que sí documenta esta ficha es el proceso de cuantización: Xylolabs emplea cuantizaciones mixtas (etiquetadas MIX) calibradas con una matriz de importancia (imatrix.gguf, 6,3 MB) y validadas frente a BF16 con métricas de divergencia KL y precisión top-1 sobre tres particiones (WikiText-2, chat y texto reservado). El criterio de aceptación exige, para cuantizaciones de 4,5 bits por peso o más, conservar todos los ítems correctos en BF16, un KL medio como máximo 1,5 veces el de Q4_K_M estándar y perder como mucho un ítem adicional; por debajo de 4,5 bits se exige retención mínima del 80 % a partir de 3 bits y del 60 % por debajo de 3 bits.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta `conversational` del repositorio.
- Razonamiento y respuesta a instrucciones en formato chat (el ejemplo de ejecución usa `--min-p 0`, parámetro de muestreo típico de decodificación).
- Ejecución local en CPU y GPU mediante llama.cpp, con soporte de offload de capas a GPU (`-ngl 99`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que sugiere integración con servicios de inferencia estándar.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling, agentes y modos de razonamiento explícito (etiquetas think): no disponibles en la información proporcionada.
- Visión y audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en portátil: con la cuantización MIX-Q4_K_M (1,56 GB) el modelo cabe en equipos sin GPU dedicada y permite conversaciones multi-turno de hasta 32.768 tokens de contexto, adecuado para atención al usuario en entornos con requisitos de privacidad.
- Prototipado rápido de aplicaciones de chat: la variedad de cuantizaciones (desde IQ1_S de 0,69 GB) permite iterar en máquinas con poca memoria y escalar a BF16 cuando se necesite máxima fidelidad.
- Generación de texto en dispositivos de borde (edge): las variantes Q3 e inferiores, por debajo de 1,4 GB, son viables en Raspberry Pi o mini-PC con 4-8 GB de RAM, para tareas de resumen o clasificación de texto.
- Despliegue en pipelines de CI/CD: al ser GGUF y Apache 2.0, puede integrarse en flujos de generación de documentación o revisión de texto sin coste de licencia.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas KL y top-1 por fichero, lo que permite a un equipo de investigación medir la degradación real de cada cuantización antes de elegir una para producción.
- Servicio de inferencia con llama.cpp server o endpoints compatibles: la etiqueta `endpoints_compatible` facilita exponer el modelo tras una API HTTP para aplicaciones web internas.
- Fine-tuning ligero o destilación: el modelo base de 2,5B es un candidato manejable para experimentos de ajuste con recursos limitados (aunque esta ficha describe la versión cuantizada, no el checkpoint de entrenamiento).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El repositorio sí incluye métricas de fidelidad de cuantización frente a BF16:

| Cuantización | Bytes | bpw | KL media | Wiki KL / top-1 | Chat KL / top-1 | Ítems BF16 conservados |
|---|---|---|---|---|---|---|
| BF16 | 5.039.005.120 | 16,0175 | 0,000000 | 0,000000 / 100,000 % | 0,000000 / 100,000 % | 4/4 |
| Q8_0 (stock) | 2.679.709.600 | 8,5180 | 0,001273 | 0,001249 / 98,172 % | 0,001076 / 98,596 % | 4/4 |

El resto de cuantizaciones (Q6_K, Q5_K_M, Q4_K_M, etc.) figuran en la model card con sus métricas, pero la información proporcionada se trunca en la tabla de precisión, por lo que no se reproducen aquí sus valores completos.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: desde aproximadamente 0,7 GB (IQ1_S) hasta 5,04 GB (BF16). La opción equilibrada MIX-Q4_K_M requiere unos 1,56 GB de memoria.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para Q4_K_M; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobradamente suficientes. El modelo también funciona enteramente en CPU.
- Cabe en GPU de consumo: sí, en todas las variantes; incluso las cuantizaciones de 2-3 bits caben en iGPU y en sistemas con 4 GB de RAM.
- Opciones de despliegue: llama.cpp (versión b12847 o superior, según la model card), y por extensión cualquier frontend compatible con GGUF (Ollama, LM Studio, llama-cpp-python, servidores compatibles con endpoints). vLLM y TGI no soportan GGUF de forma nativa, por lo que no se recomiendan para esta versión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-GGUF (esta ficha) | 2,5B | 32.768 | Apache 2.0 | GGUF | Hugging Face |
| openbmb/MiniCPM5-2B (base) | 2,5B | no disponible | Apache 2.0 | safetensors | Hugging Face |
| Alternativas de ~2-3B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de rendimiento comparativo con otros modelos de tamaño similar (Qwen2.5-3B, Llama-3.2-3B, Gemma-2-2B, etc.), por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; al ser un modelo conversacional de propósito general, es esperable heredar sesgos del corpus de entrenamiento, pero no hay evidencia concreta en esta ficha.
- Riesgo de alucinación: no cuantificado en la información disponible; los modelos de 2,5B suelen mostrar mayor propensión a la alucinación que modelos de mayor tamaño en tareas de conocimiento factual.
- Limitaciones de contexto e idioma: el contexto máximo documentado es de 32.768 tokens; los idiomas soportados no están especificados, por lo que conviene validar el comportamiento en castellano antes de usarlo en producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, siempre que se conserve el aviso de licencia y se indique si se han hecho cambios.
- Caveats para producción: las cuantizaciones por debajo de 4,5 bits por peso (Q3 y menores) están marcadas explícitamente "for memory-limited use" y no superan el criterio estricto de fidelidad; además, varias variantes (IQ3_XXS, IQ2_XS, IQ2_S, IQ1_M, IQ1_S, IQ2_XXS, IQ2_M) figuran como "pending", es decir, sin validación completa en el momento de la publicación.
- Dependencia de versión: requiere llama.cpp b12847 o superior; versiones anteriores pueden no cargar correctamente los tensores mixtos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-2B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper referenciado (arXiv:2506.07900): https://arxiv.org/abs/2506.07900
- Paper referenciado (arXiv:2602.09003): https://arxiv.org/abs/2602.09003
