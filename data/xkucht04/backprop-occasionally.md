# xkucht04/backprop-occasionally

## Resumen

Backprop, Occasionally es un artefacto de investigación publicado por el usuario xkucht04 en Hugging Face. No es un modelo de lenguaje pensado para uso general, sino un conjunto de checkpoints y mediciones de validación para el método **Anticipated Feedback (AF)**, una variante de entrenamiento que explora si un modelo puede seguir aprendiendo entre pasos backward ocasionales. El repositorio contiene pesos en formato nativo de PyTorch de un modelo de 124M de parámetros (AF-124M) junto con su control entrenado con retropropagación convencional (Backprop-124M), además de gráficas y ficheros de mediciones.

El interés del artefacto es empírico: compara el rendimiento de AF frente a backprop estándar en distintos hitos de entrenamiento (40×, 100× y 110×), medido en bits por byte (BPB) sobre 250 documentos de validación. El resultado principal muestra que el control por backprop supera a AF en el hito de 100× (1,14575 BPB frente a 1,20411 BPB), y la brecha se mantiene en la continuación a 110×.

No se dispone de información sobre la arquitectura interna más allá de que se trata de un transformer de 12 capas y 124M de parámetros, ni sobre el dataset de entrenamiento, tokenizador o idiomas soportados. La licencia no está declarada en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de 12 capas (según la model card, experimento K = 10) |
| Parámetros totales | 124M (AF-124M y Backprop-124M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en float32 nativo de PyTorch) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Checkpoints nativos de PyTorch (`torch.load`), organizados en cuatro etapas para AF y un único snapshot para el control |

## Arquitectura y entrenamiento

La información disponible indica que se trata de un transformer de 12 capas con 124M de parámetros, entrenado con el método Anticipated Feedback (AF). Los checkpoints de AF contienen los parámetros promediados de ocho réplicas, ensamblados en cuatro etapas que deben cargarse en orden; el peso de salida de la etapa final se usa como embedding de tokens atado. El checkpoint principal de 100× corresponde al paso 59.400 y se entrenó sobre 7.785.676.800 tokens.

El control se entrenó con retropropagación convencional al mismo número de tokens. La model card menciona además experimentos con distintos valores de K (K = 1, K = 10) y comparaciones con métodos de estilo ProxyProp, con dos semillas frescas (una de ellas la semilla 101). No se detalla la composición del dataset, el tokenizador ni si hubo fases de RLHF o DPO. La evaluación se realizó en CPU en float32 sobre 250 documentos retenidos, midiendo bits por byte.

## Capacidades

- Generación de texto condicionada por los checkpoints de 124M, sin documentación sobre calidad o ámbitos de uso.
- Entrenamiento experimental: el artefacto sirve para reproducir y auditar el método AF frente a backprop estándar.
- Evaluación comparativa: incluye mediciones de pérdida de validación por paso, semilla y método.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio, modo de razonamiento con etiquetas think ni capacidades multilingües.
- No se documenta ninguna capacidad especial más allá del propio método de entrenamiento.

## Casos de uso

- Reproducción de investigación: cargar los checkpoints de AF-124M y Backprop-124M en PyTorch para replicar las curvas de validación reportadas en las figuras 2, 3, 4, 6 y 8.
- Auditoría de métodos de entrenamiento: comparar el BPB de AF frente a backprop en los hitos de 40×, 100× y 110× usando los ficheros CSV y JSON de mediciones incluidos.
- Estudio de eficiencia de retropropagación: analizar si el método AF permite mantener el aprendizaje con pasos backward ocasionales y en qué condiciones la brecha se mantiene o se cierra.
- Experimentación con promediado de réplicas: examinar el efecto del promedio de ocho réplicas en los cuatro stages de AF sobre la pérdida de validación.
- Docencia y divulgación: usar el par de checkpoints y las gráficas como material didáctico sobre dinámica de entrenamiento y evaluación en BPB.
- Base para extensiones: partir del código y los pesos para probar variantes de AF con otros valores de K o con continuaciones de learning rate constante, como la incluida a 110×.

## Benchmarks y rendimiento

Los únicos datos publicados son mediciones de bits por byte (BPB) sobre 250 documentos retenidos, evaluadas en CPU en float32. Menor es mejor.

| Hito de entrenamiento | AF-124M (BPB) | Backprop-124M (BPB) |
|---|---|---|
| 40× · brecha más estrecha medida | 1,25554 | 1,24936 |
| 100× · resultado principal (7.785.676.800 tokens) | 1,20411 | 1,14575 |
| 110× · continuación con learning rate constante | 1,20956 | 1,15137 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 124M de parámetros en float32, los pesos ocupan aproximadamente 0,5 GB, pero no se documenta el pipeline de inferencia.
- GPU recomendadas: no disponibles; la evaluación reportada se ejecutó en CPU.
- Compatibilidad con GPU de consumo: probable por tamaño (124M de parámetros), pero no confirmada en la documentación.
- Opciones de despliegue: carga mediante `torch.load(path, map_location="cpu", weights_only=True)`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BPB (evaluación propia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AF-124M (este artefacto) | 124M | No disponible | 1,20411 (100×) | No disponible | Hugging Face |
| Backprop-124M (control incluido) | 124M | No disponible | 1,14575 (100×) | No disponible | Hugging Face |
| GPT-2 small | 124M | 1.024 tokens | No comparable (otra evaluación) | MIT | Pública |
| Pythia-160M | 160M | 2.048 tokens | No comparable (otra evaluación) | Apache 2.0 | Pública |

La comparación con GPT-2 small y Pythia-160M es solo orientativa por tamaño; no se dispone de mediciones en BPB bajo el mismo protocolo para establecer una comparación directa.

## Limitaciones y advertencias

- No es un modelo listo para producción: es un artefacto de investigación con fines de reproducción y auditoría.
- El resultado principal muestra que el control por backprop supera a AF en BPB en todos los hitos publicados; la brecha no se cierra a 100× ni a 110×.
- Los pesos de AF requieren ensamblar cuatro stages en orden y usar el peso de salida de la etapa final como embedding atado; un uso incorrecto produce resultados inválidos.
- La licencia no está declarada, por lo que no se puede confirmar el uso comercial.
- No se documentan idiomas, sesgos, riesgo de alucinación ni limitaciones de contexto, al no tratarse de un modelo conversacional evaluado.
- Los intentos con K = 1 se detuvieron antes de la validación, según la model card.
- El almacenamiento de checkpoints se agotó antes de que AF alcanzara los 100.000 pasos en el experimento de semillas frescas.
- La evaluación se limita a 250 documentos retenidos y a una métrica única (BPB); no hay evaluación en tareas downstream.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xkucht04/backprop-occasionally
- Pesos AF-124M 100×: https://huggingface.co/xkucht04/backprop-occasionally/tree/main/AF-124M/100x
- Pesos de control 100×: https://huggingface.co/xkucht04/backprop-occasionally/tree/main/Backprop-124M/100x
- Pesos AF-124M 40×: https://huggingface.co/xkucht04/backprop-occasionally/tree/main/AF-124M/40x
- Pesos AF-124M 110×: https://huggingface.co/xkucht04/backprop-occasionally/tree/main/AF-124M/110x
- Sumas de verificación SHA256: https://huggingface.co/xkucht04/backprop-occasionally/resolve/main/SHA256SUMS
- Figura 3 (brecha K = 10, dos semillas): https://huggingface.co/xkucht04/backprop-occasionally/resolve/main/figures/af124-k10-gap.svg
- Figura 8 (AF y backprop a 100×): https://huggingface.co/xkucht04/backprop-occasionally/resolve/main/figures/af124-100x.svg
- Figura 5 (comparación con ProxyProp, semilla 101): https://huggingface.co/xkucht04/backprop-occasionally/resolve/main/figures/af48-seed101.svg
- Mediciones de validación por paso, semilla y método: https://huggingface.co/xkucht04/backprop-occasionally/resolve/main/measurements/af124-feedback.json
- Hitos emparejados a 100×: https://huggingface.co/xkucht04/backprop-occasionally/resolve/main/measurements/af124-100x.csv
- Semillas frescas y su media: https://huggingface.co/xkucht04/backprop-occasionally/resolve/main/measurements/af48-projected.csv
- Continuación de la semilla 101: https://huggingface.co/xkucht04/backprop-occasionally/resolve/main/measurements/af48-recovery-101.csv
- Mediciones de AF y control hasta 110×: https://huggingface.co/xkucht04/backprop-occasionally/resolve/main/measurements/af124-110x.csv
- Mediciones de la figura 11: https://huggingface.co/xkucht04/backprop-occasionally/resolve/main/measurements/finish.json
