# Xylolabs/d1-3B-GGUF

## Resumen

Xylolabs/d1-3B-GGUF es una cuantización en formato GGUF de LiquidAI/d1-3B, un modelo de decisión multimodal de 3.120 millones de parámetros (2.697.198.592 parámetros en los pesos del repositorio) desarrollado originalmente por Liquid AI sobre la base de LFM2.5-VL-3B. El modelo recibe un estado multimodal —texto, JSON, imágenes o una mezcla— junto con un conjunto de preguntas y devuelve respuestas tipadas y calibradas en un único pase hacia adelante, sin generar tokens de salida.

Este repositorio concreto ha sido cuantizado con la metodología imatrix por Xylolabs, ofrece múltiples niveles de cuantización (desde Q8_0 de 2,87 GB hasta Q3_K_M de 1,37 GB) y añade un proyector de visión en `mmproj-d1-3B-Q8_0.gguf` de 0,58 GB. Su relevancia actual radica en que permite ejecutar un modelo de decisión con capacidad visual en hardware de consumo (Q8_0 cabe en una GPU de 8 GB con contexto de 32K) con latencias declaradas de 8 ms por decisión en RTX 4090, además de exponer un endpoint específico `/v1/systemone` en llama.cpp para integrarlo en pipelines de agentes y routers.

El modelo está pensado para tareas de clasificación, enrutado, moderación y evaluación, no como modelo conversacional: no escribe texto libre y no debe usarse como chatbot general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; modelo base LFM2.5-VL-3B con codificador de visión SigLIP2 NaFlex optimizado por forma (400M), post-entrenado para decisiones en un solo pase |
| Parametros totales | 3.120 millones (metadatos del Hub: 2.697.198.592 parámetros en pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M (todas con imatrix) |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (identificada como "other" en el Hub) |
| Formato de pesos | GGUF (incluye `mmproj-d1-3B-Q8_0.gguf` para el proyector de visión) |

Datos adicionales relevantes: vocabulario de 128.000 tokens, tamaño del repositorio de 17,3 GB, pipeline declarado `image-text-to-text`, 2.584 descargas y 0 likes en el Hub, creado el 20 de diciembre de 2026 y actualizado el 28 de diciembre de 2026.

## Arquitectura y entrenamiento

El modelo base es LiquidAI/d1-3B, construido sobre LFM2.5-VL-3B (3,1B parámetros) y post-entrenado específicamente para emitir decisiones calibradas en un único pase hacia adelante con cero tokens de salida. La entrada es un estado (texto, JSON, imágenes o mezcla) acompañado de preguntas tipadas; la salida son respuestas estructuradas (por ejemplo, sí/no, selección entre opciones con nombre o una puntuación) mediante mecanismos internos de puntuación. El componente visual es un codificador SigLIP2 NaFlex de 400M optimizado por forma, que se carga aparte como proyector `mmproj-d1-3B-Q8_0.gguf` en el ecosistema GGUF.

No se dispone de información sobre volumen de tokens de entrenamiento, composición del dataset ni sobre el uso concreto de RLHF o DPO. La cuantización realizada por Xylolabs emplea calibración imatrix y está orientada a preservar la fidelidad respecto al modelo en BF16; las métricas de fidelidad se midieron en GPU NVIDIA CUDA con llama.cpp b13270 y `-ngl 99` sobre WikiText-2, chat y texto held-out usando divergencia KL y acuerdo top-1.

## Capacidades

- Evaluación multimodal en una sola pasada: acepta texto, JSON e imágenes combinados en el mismo estado de entrada.
- Respuestas tipadas y calibradas: sí/no, elección entre opciones nombradas y puntuaciones numéricas.
- Clasificación de intención y tema, y moderación de contenido.
- Enrutado y triaje de peticiones en pipelines y sistemas de agentes.
- Verificación de extracciones y reranking.
- Puntuación tipo LLM-as-a-judge (selección de la mejor respuesta entre candidatas).
- Guardrails para agentes: evaluación de si una acción o salida cumple una política.
- Inspección visual: evaluación de imágenes o capturas junto con una pregunta tipada.
- No soporta generación de texto libre ni conversación multi-turno como modelo de chat.
- No se documentan capacidades de tool calling tradicional, audio ni modo de razonamiento extendido; la interacción se realiza mediante el formato de estado y preguntas.

## Casos de uso

- Enrutado de peticiones en agentes: dado un mensaje del usuario como estado y una pregunta de tipo selección sobre el destino (soporte, ventas, facturación), devuelve la categoría en un solo pase de 8-30 ms según hardware, lo que permite interponer un router antes de cualquier LLM de generación.
- Moderación de contenido: con texto e imágenes en el mismo estado, se formulan preguntas sí/no sobre políticas (violencia, contenido sexual, spam) y se obtienen etiquetas calibradas sin coste de generación.
- Triaje de tickets de soporte: el modelo clasifica cada ticket con preguntas tipadas (¿es sobre entrega? ¿requiere escalado?) y reduce el coste de procesar miles de tickets diarios al evitar la generación de tokens.
- Guardrails de agentes: antes de ejecutar una acción, se pasa la propuesta como estado y se consulta si cumple una regla en formato sí/no; con 8 ms por decisión en RTX 4090, es viable en bucles multi-paso.
- Reranking y LLM-as-a-judge: se presentan pregunta y respuestas candidatas como estado y se obtiene la selección o una puntuación, útil para filtrar salidas de modelos generativos.
- Inspección visual de calidad: dado un screenshot de interfaz o una foto de producto con preguntas tipadas (¿es un error de software? ¿el producto cumple el criterio?), el codificador SigLIP2 permite evaluación visual en el mismo pase.
- Verificación de extracciones estructuradas: con el JSON extraído y el documento original como estado, se consulta el tipo de error o la corrección necesaria, sirviendo de control de calidad en pipelines de parsing.

## Benchmarks y rendimiento

El repositorio publica métricas de fidelidad de cada cuantización frente al modelo en BF16 (métricas internas de cuantización, medidas con llama.cpp b13270 y `-ngl 99`):

| Cuantizacion | Fichero | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | d1-3B-Q8_0.gguf | 2,87 GB | 0,00159 | 0,00054 | 0,00140 | 0,00118 | 98,31% |
| Q6_K | d1-3B-Q6_K.gguf | 2,22 GB | 0,00565 | 0,00218 | 0,00636 | 0,00473 | 96,52% |
| Q5_K_M | d1-3B-Q5_K_M.gguf | 1,94 GB | 0,01561 | 0,00537 | 0,01271 | 0,01123 | 94,74% |
| Q5_K_S | d1-3B-Q5_K_S.gguf | 1,90 GB | 0,01729 | 0,00584 | 0,01324 | 0,01212 | 94,44% |
| Q4_K_M | d1-3B-Q4_K_M.gguf | 1,67 GB | 0,05071 | 0,01779 | 0,04180 | 0,03676 | 90,38% |
| Q4_K_S | d1-3B-Q4_K_S.gguf | 1,60 GB | 0,05154 | 0,01921 | 0,04227 | 0,03767 | 90,17% |
| IQ4_NL | d1-3B-IQ4_NL.gguf | 1,59 GB | 0,06502 | 0,02402 | 0,05290 | 0,04731 | 89,26% |
| IQ4_XS | d1-3B-IQ4_XS.gguf | 1,52 GB | 0,06747 | 0,02492 | 0,05421 | 0,04887 | 89,25% |
| Q3_K_M | d1-3B-Q3_K_M.gguf | 1,37 GB | 0,14985 | 0,05906 | 0,12217 | 0,11036 | 83,75% |

Datos del modelo base recogidos en la model card:
- Decision Index 0.2.1: 48,57, declarado como el mejor modelo de decisión por debajo de 10B, por delante de todos los modelos de 4B y 9B y de Decider 35B-A3B (47,11).
- Media de 74,1 en 11 benchmarks públicos de imagen, frente a 73,9 de LFM2.5-VL-3B.
- Latencia declarada: 8 ms por decisión en NVIDIA RTX 4090, 9 ms en AMD MI325X y 30 ms en Apple M5 Pro.

No se han publicado resultados de benchmarks estándar de texto (MMLU, HumanEval, GSM8K) en la información disponible; el modelo no está orientado a esas tareas.

## Requisitos de hardware

- VRAM para inferencia: Q8_0 ocupa 2,87 GB de pesos y cabe en una GPU de 8 GB con contexto de 32K, según la model card; hay que sumar el proyector de visión `mmproj-d1-3B-Q8_0.gguf` (0,58 GB) cuando se procesan imágenes.
- Cuantizaciones para memoria limitada: IQ4_XS (1,52 GB) y Q3_K_M (1,37 GB) están marcadas como opciones por debajo de 4,5 bpw para entornos con poca memoria, con la penalización de fidelidad que refleja la tabla (Top-1 de 89,25% y 83,75% respectivamente).
- GPU recomendadas: la card cita NVIDIA RTX 4090 (8 ms/decisión), AMD MI325X (9 ms) y Apple M5 Pro (30 ms).
- Cabe en GPU de consumo: sí, desde 8 GB con Q8_0 y contexto 32K.
- Opciones de despliegue: llama.cpp v1.2.0 con `llama-server` es el flujo documentado; el endpoint de decisiones es `/v1/systemone`, y el comando de ejemplo es `llama-server -hf Xylolabs/d1-3B-GGUF:Q4_K_M --port 9931`. También se referencia `modelzoo.xylolabs.com` con una guía de ejecución.
- Throughput y latencia: 8-9 ms por decisión en GPU de gama alta y 30 ms en Apple M5 Pro; no hay datos de throughput para lotes ni para el resto de cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/d1-3B-GGUF (este) | 3,12B | 32.768 | Decision Index 48,57; 74,1 en 11 benchmarks de imagen | LFM Open License v1.0 | GGUF en HF con 9 cuantizaciones y proyector de visión |
| LiquidAI/d1-3B (base sin cuantizar) | 3,12B | 32.768 | Igual que el modelo en BF16 de referencia | LFM Open License v1.0 | Original en HF; requiere transformers >= 5.14 |
| Decider 35B-A3B | No disponible (MoE, 35B nominales) | No disponible | Decision Index 47,11 | No disponible | Modelo de decisión diferente, citado en la card |
| LFM2.5-VL-3B | 3,1B | No disponible | 73,9 en 11 benchmarks de imagen | LFM Open License v1.0 | Modelo generalista multimodal; no es un modelo de decisión |

Los únicos comparables con datos numéricos en la información disponible son los citados en la card: Decider 35B-A3B y LFM2.5-VL-3B. Para estos últimos no se dispone de tamaño de contexto, licencia ni formato de pesos en esta ficha.

## Limitaciones y advertencias

- No es un modelo de chat: la card lo indica expresamente; no escribe texto libre y no debe usarse para generación conversacional ni de código.
- Riesgo de alucinación: no aplica en el sentido clásico porque no genera texto, pero las decisiones calibradas pueden ser erróneas ante entradas fuera de distribución, estados ambiguos o preguntas mal formuladas; conviene validar calibración en el dominio concreto.
- Sesgos: no se documenta en la información disponible un análisis de sesgos por idioma, demografía o contenido de imagen.
- Idiomas: no se documentan los idiomas soportados;强国 aunque el modelo base tiene capacidades multilingües, no hay lista oficial.
- Cuantización y pérdida de fidelidad: Q3_K_M baja a 83,75% de acuerdo top-1 frente a BF16 (Mean KL 0,11036), por lo que su uso en producción con decisiones críticas debería reconsiderarse o verificarse por tarea; Q4_K_M (90,38%, KL 0,03676) ya introduce una degradación perceptible.
- Licencia: LFM Open License v1.0 con restricciones específicas; hay que revisar `LICENSE` y `NOTICE` antes de uso comercial o redistribución. El clasificador del Hub la marca como "other".
- Despliegue: requiere llama.cpp v1.2.0 o superior para el endpoint `/v1/systemone`; el uso en transformers exige `transformers>=5.14` y ejecutar el código propio del modelo (`trust_remote_code`).
- Proyector de visión: el funcionamiento multimodal requiere cargar también `mmproj-d1-3B-Q8_0.gguf`, lo que consume memoria adicional y no está cubierto por el cálculo de 8 GB de la card para solo texto.
- Entorno: las métricas de latencia y fidelidad son declaradas por los autores y no han sido verificadas de forma independiente en esta ficha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/d1-3B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/d1-3B
- Modelo base del que deriva: https://huggingface.co/LiquidAI/LFM2.5-VL-3B
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/d1-3b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release de llama.cpp v1.2.0: https://github.com/ggml-org/llama.cpp/releases/tag/v1.2.0
- Blog de Liquid AI sobre d1: https://www.liquid.ai/blog/open-d1
- Demo Open d1 Arcade: https://huggingface.co/spaces/LiquidAI/system-one-arcade
- Playground de Liquid AI: https://playground.liquid.ai/
- Documentación de LFM: https://docs.liquid.ai/lfm/getting-started/welcome
- Discord de Liquid AI: https://discord.com/invite/liquid-ai
- Ficheros de benchmarks del repo: BENCHMARKS.md y accuracy-by-size.csv (dentro del repositorio)
- Paper citado en los tags del Hub: arxiv:2511.23404 (https://arxiv.org/abs/2511.23404)
