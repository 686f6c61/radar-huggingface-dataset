# Xylolabs/kanana-2-o-1.3b-GGUF

## Resumen

kanana-2-o-1.3b es un modelo omnímodal desarrollado por Kakao Corp que comprende texto, imagen y audio, y responde en texto. Esta ficha describe la cuantización GGUF publicada por Xylolabs, que contiene únicamente el decodificador de texto del modelo original (se omiten el codificador visual `model.visual` y el codificador de audio `model.audio_tower`), por lo que las capacidades multimodales del modelo base no están disponibles en estos pesos.

El modelo base tiene aproximadamente 1.530 millones de parámetros incluyendo los codificadores de audio y visión; el decodificador de texto cuantizado contiene 1.455.663.936 parámetros. Está orientado a coreano e inglés y emplea una arquitectura `step35` con atención de ventana deslizante en proporción 3:1 (ventana de 1024 tokens) combinada con atención completa y RoPE escalado mediante YaRN, lo que permite extender el contexto hasta 32K tokens.

La relevancia de esta publicación es práctica: ofrece una escalera de cuantizaciones desde BF16 (2,92 GB) hasta IQ2_M (0,64 GB) con métricas de divergencia KL y acuerdo top-1 medidas contra la referencia BF16, lo que permite elegir el compromiso entre tamaño y fidelidad con datos concretos. Requiere `llama.cpp` b13072 o superior y funciona en CPU, Apple Silicon o GPUs con 4 GB o más de VRAM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura `step35`), atención híbrida 3:1 ventana deslizante 1024 / atención completa con YaRN |
| Parámetros totales | 1.455.663.936 (decodificador de texto; el modelo base completo ~1,53B incluye codificadores de visión y audio) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32K tokens (pruebas de humo superadas a 16K y 32K en Q4_K_M) |
| Tipos de cuantización | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XS, IQ2_M |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Kanana Open License Agreement (license: other) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Kanana-2-o de Kakao, diseñado como modelo omnímodal: procesa texto, imagen y audio mediante codificadores especializados y genera respuestas en texto. La arquitectura del decodificador se identifica como `step35` e intercala atención de ventana deslizante de 1024 tokens con atención completa en una proporción 3:1, usando YaRN para el escalado de RoPE que habilita contextos largos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

Esta publicación concreta es una cuantización post-entrenamiento realizada por Xylolabs. El proceso emplea una matriz de importancia bilingüe (coreano, inglés y código) de 1,05 millones de tokens con `c=4096`, calibrada sobre datos held-out limpios, y combina Full-Hessian Block-OBS con GPTQ intra-bloque y descenso de coordenadas por complemento de Schur. La selección de cada nivel de cuantización se hace minimizando la KL media sobre tres textos. Los codificadores visual y de audio se eliminan deliberadamente, de modo que solo se cuantiza el decodificador de texto.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Razonamiento general y respuesta a preguntas (el ejemplo de la model card es una pregunta en coreano sobre la capital de Corea del Sur).
- Comprensión de código como parte del corpus de calibración bilingüe.
- Contexto largo de hasta 32K tokens con atención híbrida ventana deslizante / completa.
- Plantillas de chat compatibles con `--jinja` en llama.cpp.
- Capacidades multimodales (visión, audio, reconocimiento de voz, transcripción multi-hablante): presentes en el modelo base, **no disponibles** en esta cuantización GGUF al haberse omitido los codificadores.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking): no disponible en la información proporcionada.

## Casos de uso

- Asistencia conversacional en coreano e inglés: el modelo gestiona diálogos multi-turno con hasta 32K tokens de contexto, adecuado para atención al cliente o asistentes donde el usuario alterna entre ambos idiomas.
- Despliegue en hardware de gama baja: con Q4_K_M (0,95 GB) o IQ4_XS (0,84 GB) cabe en CPU, Apple Silicon o GPUs con 4 GB de VRAM, lo que permite servir el modelo en portátiles o dispositivos embebidos sin GPU dedicada.
- Procesamiento por lotes en CPU: la versión Q8_0 (1,55 GB) ofrece paridad casi sin pérdida respecto a BF16 (KL 0,001280 en WikiText-2) y puede ejecutarse en servidores sin acelerador para tareas de clasificación, resumen o extracción.
- Prototipado rápido de aplicaciones de chat: `llama-server` con la opción `-hf` descarga y sirve el modelo en un solo comando, útil para validar ideas antes de invertir en infraestructura.
- Evaluación de técnicas de cuantización: la publicación incluye métricas KL y top-1 por nivel, CSV y gráficas, lo que la convierte en referencia para comparar métodos de cuantización sobre un modelo bilingüe pequeño.
- Filtrado y moderación de contenido en coreano: un modelo de 1,3B con contexto largo puede clasificar o resumir textos extensos en ese idioma con latencia baja en hardware modesto.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente a la referencia BF16 (control de auto-KL 0,000000, top-1 100,00%, 6/7 respuestas correctas), medidas con `-ngl 99` sobre WikiText-2 (80×512), Chat (33×512) y un conjunto held-out bilingüe coreano/inglés/código (39×512).

| Cuantización | Tamaño | KL WikiText-2 | top-1 | KL Chat | top-1 | KL held-out | top-1 | Verificación |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 1,55 GB | 0,001280 | 98,08% | 0,001007 | 98,24% | 0,001287 | 97,94% | 6/7 |
| Q6_K | 1,26 GB | 0,003979 | 96,28% | 0,003513 | 96,96% | 0,003609 | 96,67% | 6/7 |
| Q5_K_M | 1,08 GB | 0,009567 | 94,55% | 0,008914 | 95,56% | 0,009948 | 94,80% | 6/7 |
| Q4_K_M | 0,95 GB | 0,034470 | 89,98% | 0,033628 | 91,85% | 0,036189 | 90,50% | 6/7 |
| IQ4_XS | 0,84 GB | 0,036558 | 90,28% | 0,038066 | 91,31% | 0,040387 | 90,41% | 6/7 |
| Q3_K_M | 0,79 GB | 0,126906 | 82,75% | 0,127721 | 84,53% | 0,117037 | 83,89% | 6/7 |
| IQ3_XS | 0,71 GB | 0,198111 | 76,96% | 0,190549 | 81,44% | 0,205491 | 77,70% | 7/7 |
| IQ2_M | 0,64 GB | 0,453208 | 66,42% | 0,463775 | 69,72% | 0,485883 | 67,45% | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: desde ~0,64 GB (IQ2_M) hasta ~2,92 GB (BF16), más el espacio para el contexto KV cache (que crece con la longitud de contexto configurada, hasta 32K tokens).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para Q8_0; GPUs de gama alta (A100, H100, RTX 4090) no son necesarias para este tamaño, pero pueden usarse para servir muchas peticiones concurrentes.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en Apple Silicon y CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y por compatibilidad de formato GGUF, otros runtimes que lo soporten (Ollama, etc.), aunque la model card solo valida llama.cpp b13072 o superior.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kanana-2-o-1.3b (esta cuantización) | 1,46B (texto) | 32K | ko, en | Kanana Open License | GGUF |
| Modelo base kakaocorp/kanana-2-o-1.3b | ~1,53B (con visión y audio) | 32K | ko, en | Kanana Open License | safetensors |
| Alternativas de ~1-2B en GGUF | no disponible | no disponible | no disponible | no disponible | GGUF |

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, contexto, idiomas y licencia.

## Limitaciones y advertencias

- Esta cuantización es solo de texto: no incluye los codificadores de visión ni de audio del modelo base, por lo que no puede procesar imágenes ni audio.
- Solo soporta coreano e inglés de forma declarada; el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación inherente a modelos de 1,3B, especialmente en tareas de conocimiento factual y razonamiento complejo.
- Las cuantizaciones por debajo de 4,5 bits por peso (IQ4_XS e inferiores) degradan notablemente la fidelidad: IQ2_M baja al 66,42% de acuerdo top-1 en WikiText-2, lo que las hace aptas solo para entornos con memoria muy limitada.
- La licencia Kanana Open License no es una licencia de código abierto estándar; es necesario revisar sus términos antes de un uso comercial.
- Requiere llama.cpp b13072 o superior; versiones anteriores pueden no soportar la arquitectura `step35` ni la plantilla de chat.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de estas métricas.
- No se han publicado datos sobre sesgos, seguridad o evaluación de toxicidad en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-GGUF
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Revisión del modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/5112669c1f031c13c2e648c23fdaaa6e33ad88e3
- Blog de Kakao sobre kanana-2-o-1.3b: https://tech.kakao.com/posts/853
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (incluido en el repositorio)
- CSV de precisión por tamaño: accuracy-by-size.csv (incluido en el repositorio)
- Licencia: LICENSE (incluido en el repositorio)
- Aviso legal: NOTICE (incluido en el repositorio)
- Papers citados en los tags: arXiv:2605.27984, arXiv:2604.19782
