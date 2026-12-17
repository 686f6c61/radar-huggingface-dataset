# Omega-Factory/DeepSeek-V4.1-Flash-1214-Turbo-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Turbo-GGUF es una compilación cuantizada y podada del modelo multimodal deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por Omega-Factory. El modelo original emplea una arquitectura MoE (mixture of experts) de 40 capas con 384 expertos enrutados reducidos a 328 y selección top-6, con una longitud de contexto declarada de 1.048.576 tokens. La variante GGUF está pensada para su despliegue con llama.cpp y Ollama en hardware de gama alta, y añade capacidades de visión mediante un proyector multimodal incluido (`mmproj` en BF16).

La relevancia de esta ficha radica en su escala: el repositorio ocupa 961,8 GB y los metadatos del Hub indican 666.379.259.984 parámetros totales, mientras que la model card cita 443.556.010.416 parámetros para el modelo base. El autor indica que el proceso incluyó poda de expertos seguida de cuantización, con tres variantes publicadas (Q8_0, Q4_K_M y Q2_K) y una matriz de precisión con evaluación emparejada frente al BF16 de referencia.

Se trata, por tanto, de un artefacto de compresión más que de un modelo nuevo: no añade capacidades respecto al base, sino que reduce el espacio en disco y facilita la ejecución local o en clústeres con llama.cpp, manteniendo, según el autor, la precisión dentro del error de medida en las tareas evaluadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), 40 capas, 384 expertos enrutados reducidos a 328, top-6 |
| Parámetros totales | 666.379.259.984 (metadatos del Hub); la model card cita 443.556.010.416 para el modelo base |
| Parámetros activos | no disponible (top-6 expertos por token, sin cifra de parámetros activos publicada) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantización | Q8_0 (recomendada), Q4_K_M, Q2_K; proyector multimodal en BF16 |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | GGUF (8 shards para Q8_0) más `DeepSeek-V4.1-Flash-1214-Turbo-mmproj-BF16.gguf` |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos: 40 capas y 384 expertos enrutados, de los cuales esta compilación conserva 328 tras un proceso de poda. La selección por token es top-6. El pipeline declarado es `image-text-to-text`, con soporte de texto y visión gracias al proyector multimodal incluido en el repositorio.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación. El autor documenta el proceso de derivación: poda de expertos sobre el modelo base seguida de cuantización a GGUF, con tres niveles de compresión. La model card advierte de que el campo `base_model_relation` del Hub solo admite `adapter`, `finetune`, `merge` o `quantized`, por lo que se usa `quantized` como valor más cercano aunque la derivación real sea poda más cuantización.

Como innovación técnica destacable, el autor publica una matriz de precisión con evaluación emparejada (200 ítems por tarea) y recuento de flips McNemar (Broke/Fixed) frente al BF16, lo que permite medir el deterioro real por cuantización más allá de la precisión agregada.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento y resolución de problemas matemáticos (evaluado en GSM8K y MATH-500).
- Comprensión de imágenes y texto (pipeline `image-text-to-text`, con proyector multimodal incluido).
- Razonamiento de tipo ARC-Challenge según la matriz de evaluación publicada.
- Soporte de contexto largo de hasta 1.048.576 tokens.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y con llama.cpp, llama-server, llama-mtmd-cli y Ollama.
- No se documenta soporte explícito de tool calling, function calling ni de agentes multi-paso en la información disponible.
- No se documenta modo de pensamiento ni capacidades de audio.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1.048.576 tokens), lo que permite mantener historiales extensos o documentación de referencia en la misma ventana sin truncar.
- Análisis de documentos e imágenes: gracias al proyector multimodal incluido, se puede usar para describir imágenes, extraer información de capturas o combinar texto e imagen en un mismo flujo con `llama-mtmd-cli`.
- Evaluación de modelos en investigación: la matriz de precisión con evaluación emparejada y flips McNemar permite reproducir comparativas de cuantización frente a BF16 en tareas como ARC-Challenge, GSM8K y MATH-500.
- Despliegue local en clústeres de GPU: con 8 shards y soporte de `-ngl 99 -fa on`, el modelo está pensado para servirse en hosts con múltiples GPU (el autor cita 8x NVIDIA H200 como host evaluado) mediante `llama-server`.
- Razonamiento matemático en pipelines de análisis: los resultados publicados (97,5 % en GSM8K y 58 % en MATH-500 para Q8_0) lo hacen adecuado para tareas de cálculo y resolución de problemas donde se requiere precisión verificada.
- Experimentación con cuantización extrema: las variantes Q4_K_M y Q2_K permiten estudiar el compromiso entre tamaño en disco y degradación de precisión (hasta -4,00 pp en MATH-500 con Q2_K) en entornos con restricciones de almacenamiento.
- Integración en flujos con Ollama: la etiqueta `ollama run hf.co/...` facilita prototipado rápido de asistentes conversacionales en inglés.

## Benchmarks y rendimiento

| Variante | Tamaño en disco | Compresión | ARC-MC | GSM8K | MATH-500 | Estado |
|---|---:|---|---:|---:|---:|---|
| Base-BF16 | 698,85 GB | 1,00x | 98,00 % | 98,00 % | 57,50 % | Referencia |
| Q8_0 (recomendada) | 463,07 GB | 1,51x | 98,00 % (+0,00 pp) | 97,50 % (-0,50 pp) | 58,00 % (+0,50 pp) | Recomendada |
| Q4_K_M | 389,34 GB | 1,79x | 98,00 % (+0,00 pp) | 97,00 % (-1,00 pp) | 55,00 % (-2,50 pp) | Provisional |
| Q2_K | 361,85 GB | 1,93x | 98,00 % (+0,00 pp) | 96,50 % (-1,50 pp) | 53,50 % (-4,00 pp) | Provisional |

Evaluación emparejada (200 ítems por tarea) con intervalos de confianza del 95 %:

| Capacidad | Base | Esta build | Cambio | IC 95 % |
|---|---:|---:|---:|---:|
| ARC-MC | 98,00 % | 98,00 % | +0,00 pp | [-1,39, 1,39] |
| GSM8K | 98,00 % | 97,50 % | -0,50 pp | [-1,48, 0,48] |
| MATH-500 | 57,50 % | 58,00 % | +0,50 pp | [-4,60, 5,60] |

El autor advierte de que los intervalos que cruzan cero indican que la build no se separa estadísticamente del BF16 a ese tamaño de muestra, no que el comportamiento sea idéntico en todos los prompts.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra medida. El autor indica que el tamaño del artefacto es uso en disco, no requisito de VRAM, y que la memoria en tiempo de ejecución y la caché KV dependen de la arquitectura, el backend, el batch y la longitud de contexto; recomienda validar con perfilado de memoria pico.
- GPU recomendadas: el host evaluado por el autor es 8x NVIDIA H200. Para Q8_0 (463,07 GB en 8 shards) se requiere un clúster multi-GPU de gama alta; Q4_K_M (389,34 GB) y Q2_K (361,85 GB) reducen el espacio en disco pero siguen siendo despliegues de gran escala.
- Cabe en GPU de consumo: no, por el tamaño del modelo (cientos de GB en cualquier cuantización publicada).
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama-mtmd-cli`), Ollama (`ollama run hf.co/Omega-Factory/DeepSeek-V4.1-Flash-1214-Turbo-GGUF`) y descarga directa con `huggingface-cli`. Se recomienda `-ngl 99 -fa on` para descargar todas las capas en GPU con Flash Attention.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Turbo-GGUF (esta ficha) | 666.379.259.984 (metadatos Hub); 443.556.010.416 citados para el base | 1.048.576 | ARC-MC 98,00 %, GSM8K 97,50 %, MATH-500 58,00 % (Q8_0) | MIT | Hugging Face, GGUF |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (BF16) | 443.556.010.416 | 1.048.576 | ARC-MC 98,00 %, GSM8K 98,00 %, MATH-500 57,50 % | no disponible en la información | Hugging Face |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible en la información proporcionada es frente al modelo base BF16 del que deriva; no se han encontrado datos de terceros comparables en el material consultado.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos específicos.
- Riesgo de alucinación: no se documenta una evaluación específica de alucinación; los benchmarks publicados se limitan a ARC-Challenge, GSM8K y MATH-500.
- Limitaciones de contexto o idioma: el modelo está etiquetado únicamente en inglés (`en`); no se garantiza un rendimiento equivalente en castellano u otros idiomas. El contexto declarado es de 1.048.576 tokens, pero la memoria y la caché KV escalan con la longitud real utilizada.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución y sin garantías; el modelo base debe verificarse por separado si se redistribuye.
- Caveats para producción: el tamaño del repositorio (961,8 GB) y de cada variante (361,85–463,07 GB) implica infraestructura de clúster; el autor recomienda validar la memoria pico con perfilado real antes de desplegar. Las variantes Q4_K_M y Q2_K están marcadas como provisionales y muestran degradación en MATH-500 (-2,50 pp y -4,00 pp respectivamente). La poda de expertos (384 a 328) es una modificación estructural del modelo base y no está cubierta por el campo `base_model_relation` del Hub.
- La información de benchmarks procede del propio autor y no ha sido verificada de forma independiente en el material disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Omega-Factory/DeepSeek-V4.1-Flash-1214-Turbo-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Página de release y benchmarks del autor: https://omega-factory.ai/models/deepseek-v41-flash-1214-turbo-gguf-v1
- Licencia MIT: https://opensource.org/license/mit
