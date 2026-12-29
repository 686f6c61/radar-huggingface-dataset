# tkhshtsh0917/torenia-4B-relevance

## Resumen

torenia-4B-relevance (v0.2.0) es un modelo de decisión especializado en ordenar pasajes japoneses según la probabilidad de que respondan al menos parcialmente a una pregunta. Lo desarrolla el usuario de Hugging Face tkhshtsh0917 y se obtiene mediante ajuste fino por LoRA sobre el modelo base Qwen3.5-4B, con un cabezal de decisión congelado y un formato de salida binario del que se extrae una puntuación de relevancia.

El modelo no es un generador de respuestas ni un reranker generalista: su interfaz espera un par pregunta-pasaje y devuelve una decisión cuya segunda opción se interpreta como score, pensada para que un revisor humano inspeccione primero los candidatos más prometedores. Su relevancia ahora radica en que ofrece una alternativa small-4B (4.841 millones de parámetros) para pipelines de búsqueda en japonés con contexto limitado a 2.048 tokens, licencia Apache 2.0 y exportaciones GGUF para llama.cpp.

Aviso operativo: el repositorio original quedará privado el 26 de enero de 2027 a las 09:00 UTC. Los scripts y URLs deben apuntar a `tkhshtsh0917/torenia-4B` con `--revision v0.3.0`; los pesos son idénticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B, tipo `qwen3_5_text`) con cabezal de decisión congelado y ajuste LoRA |
| Parametros totales | 4.841.450.496 (4.841 millones) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens, incluyendo prompt y esquema; rechazar entradas que lo excedan |
| Tipos de cuantizacion | BF16 (export Transformers de este repo); Q8_0 (GGUF de referencia en repo separado) |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers); GGUF en el repositorio `torenia-4B-relevance-GGUF` |

Datos adicionales: pipeline declarado `text-ranking`, biblioteca `transformers`, tamaño del repositorio 9,7 GB, descargas 70, likes 0, creado el 23 de diciembre de 2026 y actualizado el 27 de diciembre de 2026. No se ha publicado más precisión de cuantización (INT4, INT8, etc.) en la información disponible.

## Arquitectura y entrenamiento

El backbone textual es Qwen3.5-4B, revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`. Sobre él se añade un cabezal de decisión que permanece congelado durante el ajuste. El entrenamiento consiste en cuatro ejecuciones LoRA de una época con semillas 42, 7, 1 y 2; los pesos LoRA resultantes se fusionan promediando en float32 los exports finales y volviendo a BF16. Hiperparámetros: rango 16, alpha 32, dropout 0,05, learning rate 0,00005. La función de pérdida combina entropía cruzada más 0,5 veces un término Brier.

El conjunto de entrenamiento contiene 16.500 decisiones repartidas en 1.870 grupos: 1.000 ejemplos de relevancia, 4.001 decisiones de suficiencia, 750 de subpregunta, 750 de soporte de frase, 4.999 comprobaciones de afirmación en tres categorías y 5.000 valoraciones de utilidad en cuatro niveles. 2.195 ejemplos usan objetivos exclusivamente del "teacher" con la mitad de peso y 1.158 mezclan etiquetas de construcción y objetivos del "teacher" a partes iguales. No se añadieron a este conjunto juicios de MIRACL ni etiquetas de la evaluación web.

El uso previsto se estrechó tras la evaluación: un estudio web separado juzgado por IA sobre 101 preguntas mixtas arrojó una diferencia de MAP frente al mismo modelo base de +0,0116 (intervalo de confianza al 95 % de −0,0149 a +0,0404), de modo que la generalización fuera de los conjuntos evaluados es incierta.

## Capacidades

- Puntuación de relevancia pasaje-pregunta en japonés: recibe un par pregunta-pasaje y produce una decisión binaria cuya segunda opción se usa como score.
- Ordenación descendente de candidatos: el helper `examples/rank_passages.py` ordena por score conservando IDs y rangos originales.
- Detección de respuesta parcial: el modelo comprueba si el pasaje responde explícitamente a alguna parte de la pregunta, aunque otros requisitos queden sin responder.
- Interfaz de decisión multitéta (evaluada en entrenamiento con tareas de relevancia, suficiencia, subpregunta, soporte de frase, afirmaciones en tres categorías y utilidad en cuatro niveles).
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multietapa: no disponible; el modelo está orientado a decisiones de ranking puntuales.
- Capacidades multilingües: solo japonés.
- Capacidades especiales: no se documentan visión, audio ni etiquetas "think".

## Casos de uso

- Reranking en buscadores corporativos japoneses: tras una primera recuperación (BM25 o embeddings) se pasa cada pasaje por el modelo y se ordenan los candidatos por score, presentando primero los más prometedores al revisor e inspeccionando igualmente los de cola baja.
- Asistencia a revisores humanos en atención al cliente: en bases de conocimiento japonesas, el sistema propone los pasajes con mayor score para que un agente confirme antes de responder, apoyándose en los 2.048 tokens de contexto por pareja.
- Clasificación de utilidad documental: el ajuste incluye 5.000 valoraciones en cuatro niveles de utilidad, por lo que puede reordenar documentación interna según su utilidad esperada antes de su revisión manual.
- Verificación de afirmaciones en flujos de QA: las tareas de soporte de frase y comprobación de afirmaciones en tres categorías del entrenamiento permiten priorizar pasajes que respaldan o contradicen afirmaciones candidatas.
- Descomposición de consultas complejas: las 750 decisiones de subpregunta del conjunto de entrenamiento permiten priorizar qué pasaje responde a cada parte de una pregunta compuesta en idioma japonés.
- Despliegue local reproducible en llama.cpp: las exportaciones GGUF y la cuantización Q8_0 de referencia permiten integrar el ranking en entornos con CPU o en GPUs modestas, fijando la revisión del repositorio y verificando `SHA256SUMS`.
- Filtrado previo en pipelines de RAG japonés limitado a 2.048 tokens: el modelo admite entradas dentro de ese límite, pero no es un generador de respuestas ni debe usarse para detener la búsqueda.

## Benchmarks y rendimiento

Los datos provienen de la evaluación de referencia con la cuantización Q8_0 (GGUF) sobre el conjunto de desarrollo de Japanese MIRACL: 7.663 pasajes juzgados, 1.594 positivos y 738 preguntas.

| Modelo | Mean AP | Recall de positivos en la mitad superior |
|---|---:|---:|
| torenia 4B relevance Q8_0 | 0,8324 | 89,02 % |
| Qwen3.5-4B antes del entrenamiento torenia, misma interfaz de decisión | 0,7674 | 84,76 % |
| Ruri v3 310M (similitud de embeddings) | 0,7819 | 83,06 % |

Detalles de la medición: la comparación predeclarada frente al modelo base dio +0,0650 de MAP (intervalo emparejado al 95 % de +0,0476 a +0,0823, 4.000 remuestreos sobre 647 grupos de preguntas conectadas). Ruri fue una comparación exploratoria. El AP promedio cuenta los empates conjuntamente y cada pregunta tiene el mismo peso. No se midió el MAP con el runtime de Transformers. Estas medidas cubren solo el reranking sobre un conjunto fijo de pasajes juzgados, no la recuperación sobre un índice completo, la latencia ni el ahorro de tiempo humano. Al revisar la mitad superior por pregunta (3.942 pasajes con desempate aleatorio en el corte) quedan sin detectar 175 positivos; de los scores ≥0,9, 878 de 2.134 son negativos según juicio, y de los scores ≤0,1, 201 de 4.950 son positivos.

## Requisitos de hardware

- VRAM estimada: alrededor de 9 GiB para los pesos BF16 más memoria de inferencia, según el ejemplo oficial; la cuantización Q8_0 en GGUF reduce ese requisito aunque no se especifica la cifra.
- GPUs recomendadas: cualquier GPU compatible con la inferencia CUDA del repositorio de torenia; no se enumeran modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Consumer GPU: el ejemplo admite `--device cpu --bf16` y `--device cuda`; no se detalla qué tarjetas de consumo caben con certeza.
- Opciones de despliegue: script `examples/rank_passages.py` del repositorio torenia (con uv y Hugging Face CLI), llama.cpp mediante los GGUF de `tkhshtsh0917/torenia-4B-relevance-GGUF`; las pipelines estándar de text-generation y sequence-classification de Transformers no implementan la interfaz de decisión.
- Latencia y throughput: no disponibles en la información proporcionada; la evaluación declara no haber medido latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (MAP MIRACL ja dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| torenia 4B relevance Q8_0 | 4.841 M | 2.048 tokens | 0,8324 | Apache 2.0 | Hugging Face (repos Transformers y GGUF) |
| Qwen3.5-4B base con la misma interfaz | 4B (referencia) | no disponible | 0,7674 | no disponible en la ficha | Hugging Face (Qwen/Qwen3.5-4B) |
| Ruri v3 310M | 310 M | no disponible | 0,7819 | no disponible en la ficha | Hugging Face |

La comparación con Ruri v3 310M es exploratoria según el autor. La comparación con el base es la única predeclarada con intervalo emparejado.

## Limitaciones y advertencias

- El uso previsto es ranking parcial: no debe usarse para asignación automática de etiquetas de acierto ni para detener la búsqueda; hay que revisar también los candidatos de las posiciones inferiores.
- Calibración imperfecta de scores: 878 de 2.134 scores ≥0,9 son negativos según juicio, y 201 de 4.950 scores ≤0,1 son positivos; tratar los scores como señales de ordenación y mantener revisión humana.
- Aumento de rendimiento incierto fuera de los pools evaluados: en el estudio web de 101 preguntas mixtas juzgado por IA la ganancia sobre el base fue de +0,0116 con intervalo que cruza cero (−0,0149 a +0,0404).
- Exposición previa de MIRACL durante el preentrenamiento del base: posible fuga aunque no se añadieron juicios de MIRACL al conjunto de entrenamiento.
- Contexto máximo estricto de 2.048 tokens incluyendo prompt y esquema; las entradas superiores deben rechazarse y no se debe recortar evidencia en silencio.
- Idioma limitado a japonés; no hay evaluación documentada en otras lenguas.
- Licencia Apache 2.0: permite uso comercial, siempre citando términos y avisos; no hay restricciones adicionales documentadas en la ficha.
- El repositorio original se hará privado el 26 de enero de 2027 a las 09:00 UTC; actualice scripts y URLs fijadas a `tkhshtsh0917/torenia-4B` con `--revision v0.3.0` para seguir descargando los mismos pesos.
- Interfaz no estándar: las pipelines convencionales de Transformers no implementan el flujo de decisión; es necesario usar el helper del repositorio o el export GGUF.
- La sección final del README sobre la evaluación conjunta de tres tareas quedó truncada en la información disponible, por lo que no se pueden presentar esos resultados.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/tkhshtsh0917/torenia-4B-relevance
- Nuevo repo recomendado (v0.3.0): https://huggingface.co/tkhshtsh0917/torenia-4B/tree/v0.3.0
- GGUF (llama.cpp): https://huggingface.co/tkhshtsh0917/torenia-4B-relevance-GGUF
- GGUF v0.1.0: https://huggingface.co/tkhshtsh0917/torenia-4B-GGUF/tree/d4cd8e66e0bec4270e2517388f24dc14d1a7a435
- Repositorio de código torenia: https://github.com/tkhshtsh0917/torenia
- Guía de relevancia: https://github.com/tkhshtsh0917/torenia/blob/main/docs/guides/relevance.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset Japanese MIRACL dev: https://huggingface.co/datasets/miracl/miracl/tree/5be20db9509754dadad47689368639fcec739c00/miracl-v1.0-ja
- Corpus MIRACL (revisión usada): https://huggingface.co/datasets/miracl/miracl-corpus/tree/d921ec7e349ce0d28daf30b2da9da5ee698bef0d
