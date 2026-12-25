# Xylolabs/Nanbeige4.3-3B-GGUF

## Resumen

Nanbeige4.3-3B-GGUF es la colección de cuantizaciones GGUF, publicada por Xylolabs, del modelo Nanbeige4.3-3B de Nanbeige. El modelo original es un transformer compacto de tipo "Looped Transformer" con 3B de parámetros no de embedding y 22 capas que se ejecutan dos veces en cada pasada; esta versión GGUF está preparada para llama.cpp y reproduce esas dos pasadas de bucle de forma nativa.

La relevancia de esta ficha radica en que permite ejecutar en local, con cuantizaciones desde Q8_0 hasta IQ3_M, un modelo orientado a agentes, uso de herramientas, programación, tareas de oficina, investigación profunda y razonamiento. Según la model card, el modelo supera a las referencias de 4B o menos y compite con modelos de 9B-15B, algo que se consigue mediante destilación on-policy (OPD) desde el modelo profesor Nanbeige4.3-33B.

El repositorio ocupa 22,5 GB e incluye ocho variantes de cuantización con mediciones de divergencia KL frente a BF16. La licencia es Apache-2.0, lo que facilita el uso comercial y la integración en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Looped Transformer (22 capas con dos pasadas por inferencia), formato GGUF para llama.cpp |
| Parámetros totales | 4.169.800.704 (metadatos del Hub); 3B parámetros no de embedding según la model card |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_M |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con mapas de precisión por tensor e imatrix |

## Arquitectura y entrenamiento

El modelo base es un Looped Transformer de 22 capas que aplica dos pasadas sobre las mismas capas en cada inferencia, lo que aumenta la profundidad efectiva sin incrementar el número de parámetros. Los pesos GGUF de Xylolabs están construidos para que llama.cpp ejecute esos dos bucles de forma nativa. La arquitectura exacta (tipo de atención, normalización, embeddings) no se detalla en la información disponible.

Según la model card del modelo base, el entrenamiento combina SFT, destilación on-policy (OPD) desde Nanbeige4.3-33B y refinamiento con RL. La OPD empareja alineamiento denso a nivel de token con ponderación de recompensa a nivel de respuesta, y concentra la curación de datos en turnos críticos y propensos a error donde el profesor es fuerte y el estudiante aún falla. No se especifican el número de tokens de entrenamiento, la composición del dataset ni los detalles de RLHF/DPO.

Las cuantizaciones de Xylolabs se validaron en una NVIDIA H200 con llama.cpp (`-ngl 99`) frente a BF16 sobre WikiText-2, chat y texto reservado. Los resultados de divergencia KL son los siguientes:

| Cuantización | Bytes | KL WikiText-2 | KL chat | KL reservado | KL medio | Respuestas |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 4.434.786.880 | 0,008232 | 0,003208 | 0,008309 | 0,006583 | 26/33 + 6/7 |
| Xylolabs Q6_K | 3.424.529.600 | 0,022754 | 0,010169 | 0,029544 | 0,020822 | 23/33 + 6/7 |
| Xylolabs Q5_K_M | 2.986.579.136 | 0,043774 | 0,021923 | 0,051387 | 0,039028 | 27/33 + 5/7 |
| Xylolabs Q4_K_M | 2.574.390.464 | 0,086346 | 0,054876 | 0,126961 | 0,089394 | 25/33 + 6/7 |
| Xylolabs IQ4_NL | 2.490.193.088 | 0,095328 | 0,063469 | 0,126649 | 0,095149 | 26/33 + 5/7 |
| Xylolabs IQ4_XS | 2.378.003.648 | 0,099032 | 0,070198 | 0,161883 | 0,110371 | 27/33 + 5/7 |
| Xylolabs Q3_K_M* | 2.165.046.464 | 0,192053 | 0,149633 | 0,276922 | 0,206203 | 22/33 + 5/7 |
| Xylolabs IQ3_M* | 2.081.819.840 | 0,247320 | 0,185166 | 0,384907 | 0,272464 | 24/33 + 5/7 |

*Las variantes por debajo de 4,5 bpw están pensadas para entornos con memoria limitada.

## Capacidades

- Generación de texto conversacional en modo chat, con etiquetas think para el modo de razonamiento.
- Modo Non-Thinking para flujos locales de baja latencia.
- Capacidades orientadas a agentes: uso de herramientas, trabajo multietapa y tareas de investigación profunda según la model card.
- Programación y tareas de oficina profesional, según la model card.
- Razonamiento y resolución de problemas, con un modo de pensamiento rápido y otro profundo.
- Compatibilidad con servidor de endpoints (tag `endpoints_compatible`) y despliegue mediante llama-server.
- No se documentan capacidades de visión, audio ni multilingüismo específico.

## Casos de uso

- Asistente de programación en local: el modelo puede servir de backend en IDE o agentes de código mediante llama-server y tool calling, con un tamaño de 2-4 GB que cabe en cualquier equipo moderno.
- Automatización de tareas de oficina: generación y edición de documentos, resúmenes y correos en flujos conversacionales donde el modo Non-Thinking reduce la latencia.
- Agentes multietapa con uso de herramientas: la model card indica que el modelo generaliza entre distintos arneses de agente, lo que permite integrarlo en pipelines con llamadas a APIs y ejecución de comandos.
- Investigación profunda asistida: el modo de razonamiento con etiquetas think permite descomponer preguntas complejas en pasos y sintetizar resultados antes de responder.
- Servicio de chat en producción en hardware consumer: con Q4_K_M (2,57 GB) o IQ4_XS (2,38 GB) se obtiene un equilibrio razonable entre calidad (KL medio 0,089 y 0,110) y huella de memoria.
- Evaluación y prototipado de modelos destilados: los ficheros con mapas de precisión por tensor y checksums permiten reproducir experimentos de cuantización y comparar contra BF16.
- Despliegue en entornos con memoria muy limitada: las variantes IQ3_M (2,08 GB) y Q3_K_M (2,17 GB) permiten ejecutar el modelo en dispositivos con menos de 4 GB de VRAM, asumiendo mayor pérdida de fidelidad.

## Benchmarks y rendimiento

La información disponible no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). La model card del modelo base afirma que supera a todas las referencias de 4B o menos y lidera frente a modelos de 9B-15B en conjunto, pero no se proporcionan cifras concretas en la información disponible.

Los únicos datos cuantitativos son las mediciones de divergencia KL y acuerdo top-1 de las cuantizaciones frente a BF16, recogidas en la tabla de la sección de arquitectura.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,1 GB (IQ3_M) y 4,5 GB (Q8_0) solo para los pesos; hay que añadir la caché KV, cuyo tamaño depende de la longitud de contexto (no disponible).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para Q8_0 con contexto moderado; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son adecuadas. Las mediciones de precisión se realizaron en una NVIDIA H200.
- Cabe en GPU consumer: sí, en todas las variantes; las cuantizaciones Q4_K_M e inferiores caben incluso en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp (llama-server, requiere la versión `1579b025` o posterior), Ollama, y cualquier frontend compatible con GGUF y la etiqueta `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-GGUF (esta ficha) | 4,17B totales / 3B no embedding | No disponible | KL medio 0,089 (Q4_K_M) frente a BF16; supera a referencias ≤4B según la model card | Apache-2.0 | Hugging Face, 6.851 descargas |
| Nanbeige4.3-3B (BF16) | 3B no embedding | No disponible | Referencia de precisión completa | Apache-2.0 | Hugging Face |
| Nanbeige4.3-33B | 33B (aproximado por nombre) | No disponible | Modelo profesor de la destilación OPD | No disponible | Hugging Face |
| Nanbeige4.2-3B | 3B | No disponible | Modelo base de la generación 4.3 | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: no se han publicado evaluaciones específicas de fidelidad factual; como modelo de 3B destilado, es esperable una tasa superior a la de modelos grandes.
- Idiomas: no se documentan los idiomas soportados; el nombre y el ecosistema del modelo base (Nanbeige) sugieren un foco en chino e inglés, pero no está confirmado en la información disponible.
- Contexto: la longitud de contexto no está documentada, por lo que no se puede garantizar el comportamiento en ventanas largas.
- Cuantizaciones por debajo de 4,5 bpw (Q3_K_M, IQ3_M) muestran un KL medio de 0,206 y 0,272, respectivamente, con degradación notable en texto reservado; no se recomiendan para tareas sensibles a la precisión.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del NOTICE incluido en el repositorio.
- La versión mínima de llama.cpp requerida (`1579b025`) implica que instalaciones antiguas no podrán cargar el modelo o no ejecutarán correctamente las dos pasadas del bucle.
- No se documentan sesgos conocidos, pero al no haber datos de evaluación no pueden descartarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Modelo profesor: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Generación anterior: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/nanbeige4.3-3b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- GitHub de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Organización Nanbeige en GitHub: https://github.com/Nanbeige/
- Organización Nanbeige en ModelScope: https://modelscope.cn/organization/nanbeige
- Documentación de cuantizaciones: BENCHMARKS.md, accuracy-by-size.csv y MANIFEST en el repositorio de Hugging Face
