# XformAI-india/all-MiniLM-L6-v2-xrt

## Resumen

`all-MiniLM-L6-v2-xrt` es un paquete de pesos derivado de `sentence-transformers/all-MiniLM-L6-v2`, el conocido modelo de embeddings de frases de 6 capas y 384 dimensiones desarrollado originalmente por Sentence Transformers (UKP Lab / Hugging Face). Lo publica XformAI-india y su función no es reentrenar el modelo, sino reempaquetar sus pesos en el formato propietario `.xrt` que consume el runtime de XformAI, con el objetivo de generar vectores de frase para búsqueda semántica en dispositivos de borde.

El interés práctico del paquete está en que ofrece seis variantes con anchos de bits distintos (16, 8, 6, 5, 4 y 3 bits) para las matrices de las capas, manteniendo la tabla de palabras a 16 bits. Esto permite reducir el tamaño del artefacto desde 45,6 MB hasta 29,6 MB y medir el impacto en la calidad de recuperación y en la latencia sobre un portátil y sobre un teléfono con SoC MediaTek Dimensity 1200.

Es relevante ahora porque ejemplifica una tendencia clara: empaquetar modelos pequeños de embeddings para inferencia en móvil y entornos sin GPU, donde el tamaño del binario y el tiempo por frase importan más que unas décimas de punto en una métrica de ranking. No obstante, el propio autor advierte de que la evaluación es muy reducida (24 preguntas) y de que las variantes de baja precisión no se han probado en la aplicación real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (MiniLM, 6 capas), heredado de `all-MiniLM-L6-v2` |
| Parametros totales | no disponible en la informacion proporcionada (el modelo base tiene ~22,7 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base admite 256 tokens) |
| Tipos de cuantizacion | anchos de 16, 8, 6, 5, 4 y 3 bits para las matrices de las capas; tabla de palabras fija a 16 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.xrt` (formato propietario del runtime XformAI); no se publican safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base: un transformer encoder MiniLM de 6 capas con hidden size 384 y 12 cabezas de atención, entrenado por destilación de conocimiento desde modelos mayores y afinado con objetivos de similitud de frases (pares pregunta-respuesta y NLI) para producir embeddings normalizados de 384 dimensiones. El paquete `.xrt` no introduce cambios arquitectónicos: solo serializa esos pesos en el formato del runtime y aplica cuantización por capas.

La innovación técnica del artefacto es la cuantización selectiva: únicamente se estrechan las matrices de las capas, mientras que la tabla de embeddings de palabras se mantiene a 16 bits. Eso explica que el tamaño caiga lentamente (de 45,6 MB a 16 bits hasta 29,6 MB a 3 bits) y que la degradación sea más suave que en una cuantización uniforme agresiva. No hay información sobre datos de entrenamiento adicionales ni sobre RLHF/DPO: los pesos son los del checkpoint original.

## Capacidades

- Generación de embeddings de frase de 384 dimensiones para búsqueda semántica y recuperación densa.
- Similitud semántica entre pares de textos (pregunta-pasaje, frase-frase).
- Búsqueda de vecino más cercano sobre índices de vectores (recuperación de pasajes que responden a una pregunta).
- Ejecución en CPU y en dispositivos móviles mediante el runtime XformAI, con hilos configurables (el autor cita 4 hilos).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de embeddings, no un modelo generativo.
- No tiene modo de pensamiento, visión ni audio.
- Capacidades multilingües: no disponibles según la información proporcionada (el modelo base está orientado principalmente a inglés).

## Casos de uso

- Búsqueda semántica en aplicaciones móviles: embeber consultas y pasajes en el propio teléfono con la variante de 8 o 6 bits, evitando enviar texto a un servidor; el autor reporta 24-25 ms por frase en un Dimensity 1200.
- Deduplicación y agrupación de textos en el cliente: calcular similitudes coseno entre frases para agrupar tickets, reseñas o mensajes sin salir del dispositivo.
- Recuperación aumentada sobre corpus pequeños: indexar documentación de producto (cientos o pocos miles de fragmentos) y recuperar los pasajes más relevantes antes de pasarlos a un LLM.
- Filtrado previo en pipelines de atención al cliente: clasificar y enrutar consultas por similitud con plantillas conocidas usando la variante de 16 bits como referencia de calidad.
- Detección de duplicados en ingesta de datos: comparar embeddings de registros para marcar candidatos a duplicado antes de una revisión manual.
- Prototipado de sistemas de recomendación basados en contenido: representar ítems y perfiles de usuario como vectores y ordenar por cercanía.
- Evaluación comparativa de cuantización: usar las seis variantes para medir la pérdida de calidad de ranking al reducir bits en un corpus propio, siempre sin mezclar anchos en un mismo índice.

## Benchmarks y rendimiento

Los únicos datos publicados son del autor, sobre un conjunto de 24 preguntas y 24 pasajes, en portátil y en un Dimensity 1200 con 4 hilos:

| Variante | Bits | Tamano | Aciertos portatil | Aciertos movil | Coseno medio / minimo vs. 16 bits | Latencia movil por frase |
|---|---|---|---|---|---|---|
| `minilm-f16.xrt` | 16 | 45,6 MB | 24/24 | 24/24 | referencia | 27-31 ms |
| `minilm-q8.xrt` | 8 | 35,0 MB | 24/24 | 24/24 | 0,9995 / 0,9992 | 24-25 ms |
| `minilm-q6.xrt` | 6 | 33,6 MB | 24/24 | 24/24 | 0,998 / 0,997 | 24-25 ms |
| `minilm-q5.xrt` | 5 | 32,3 MB | 24/24 | 24/24 | 0,994 / 0,990 | 20-24 ms |
| `minilm-q4.xrt` | 4 | 31,0 MB | 24/24 | 24/24 | 0,977 / 0,968 | 21-24 ms |
| `minilm-q3.xrt` | 3 | 29,6 MB | 24/24 | 24/24 | 0,913 / 0,888 | 20-26 ms |

No se han publicado resultados de benchmarks estándar (MTEB, MMLU, etc.) en la información disponible. El propio autor advierte que el test es pequeño y fácil y que no demuestra que las variantes estrechas ordenen una colección grande igual que la de 16 bits.

## Requisitos de hardware

- Inferencia en CPU: el modelo base es de ~22,7 M de parámetros y los paquetes ocupan entre 29,6 y 45,6 MB, por lo que cabe holgadamente en RAM de cualquier portátil o teléfono actual.
- VRAM en GPU: no aplica al runtime documentado; no se proporcionan requisitos de GPU.
- GPU recomendadas: no disponibles; el artefacto está pensado para ejecución en CPU y móvil.
- Cabe en cualquier GPU de consumo si se exporta a otro runtime, pero este repo no ofrece pesos en safetensors ni GGUF para ello.
- Despliegue: exclusivamente mediante el runtime XformAI (`.xrt`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 20-31 ms por frase en un Dimensity 1200 a 4 hilos según el ancho de bits; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `all-MiniLM-L6-v2-xrt` | ~22,7 M (heredados) | no disponible | `.xrt` | Apache 2.0 | Cuantización por capas, foco en movil |
| `sentence-transformers/all-MiniLM-L6-v2` | ~22,7 M | 256 tokens | safetensors, PyTorch | Apache 2.0 | Modelo base original, ecosistema amplio |
| `BAAI/bge-small-en-v1.5` | ~33 M | 512 tokens | safetensors, GGUF, ONNX | MIT | Mejor rendimiento en MTEB, más pesado |
| `intfloat/e5-small-v2` | ~33 M | 512 tokens | safetensors, ONNX | MIT | Buen equilibrio calidad/tamano |

La comparación de rendimiento con estas alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El conjunto de evaluación es de 24 pares: no es evidencia suficiente para afirmar que las variantes de 4 o 3 bits mantienen la calidad en una colección real.
- El autor indica que los vectores de 3 bits se han desplazado alrededor de un 9 %; una búsqueda difícil mostraría la degradación.
- No se deben mezclar anchos de bits en un mismo índice: los espacios vectoriales difieren entre variantes.
- Las variantes cuantizadas no se han probado en la aplicación real según la model card.
- El formato `.xrt` es propietario: no hay pesos en safetensors ni GGUF en este repo, lo que limita la portabilidad a otros runtimes.
- Es un modelo de embeddings, no generativo: no produce texto ni razona; usarlo para tareas generativas sería un error de diseño.
- Riesgo de sesgo y alucinación semántica heredado del modelo base, que está orientado principalmente a inglés y no documenta idiomas soportados.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y del runtime XformAI por separado.
- Repo con 0 descargas y 0 likes: sin validación comunitaria ni mantenimiento demostrado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XformAI-india/all-MiniLM-L6-v2-xrt
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
