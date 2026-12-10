# robrrrrt/Qwen3.8-Flash-Next-REAP-288-oQ2h

## Resumen

Qwen3.8-Flash-Next-REAP-288-oQ2h es una cuantización de precisión mixta del checkpoint Qwen3.8-Flash-Next-REAP-288-bf16, publicado por el usuario robrrrrt. Parte de los pesos originales de Qwen (arquitectura MoE con 48 capas y 512 expertos enrutados en origen) sobre los que sh0wie aplicó poda de expertos mediante REAP, conservando 288 de los 512 expertos por capa. El resultado es un modelo de 61.452.704.675 parámetros totales con 10 expertos activos por token y capa.

La aportación de esta ficha concreta es la cuantización: los expertos enrutados se almacenan a 2 y 3 bits (2,50 bits por peso original en promedio), la tabla de embeddings n-gram a 4 bits y el resto de tensores del modelo entre 8 bits y BF16. El payload total en disco es de 58,479 GB repartidos en 12 shards de safetensors. El objetivo declarado por el autor es ejecutar el modelo en un MacBook Pro con M5 Max y 48 GB de memoria unificada, desactivando el offload de expertos y haciendo streaming de la tabla n-gram desde SSD.

Es relevante porque demuestra una ruta práctica para servir un MoE de gran tamaño en hardware de consumo Apple Silicon, a costa de eliminar la torre de visión y la cabeza de predicción multi-token (MTP), y de asumir una pérdida de precisión agresiva en los expertos. La licencia es la Qwen Community License 1.0, no una licencia permisiva estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con poda REAP (288 de 512 expertos enrutados por capa, 48 capas, 10 expertos activos por token) |
| Parámetros totales | 61.452.704.675 |
| Parámetros activos | 10 expertos enrutados por token y capa (el número exacto de parámetros activos no está disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Expertos enrutados a 2 y 3 bits (74 tensores a 2 bits, 70 a 3 bits); tabla n-gram a 4 bits afín con grupo 32; resto de tensores a 8 bits afín y BF16 |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (etiquetada como "other") |
| Formato de pesos | safetensors (12 shards), librería mlx |
| Bits efectivos en expertos | 2,50 bits por peso original sobre 67,95 mil millones de pesos |
| Payload en disco | 58,479 GB (54,463 GiB) |
| Payload fuera de la tabla n-gram | 26,48 GB (con streaming de la tabla) |
| Modelo base | sh0wie/Qwen3.8-Flash-Next-REAP-288-bf16 |
| Runtime | oMLX v0.8.5 con soporte oQh |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) con 48 capas. El modelo original de Qwen contiene 512 expertos enrutados por capa; sh0wie aplicó REAP (pruning de expertos guiado por relevancia) para conservar 288, calibrando la selección sobre aproximadamente 686.000 tokens de tráfico de codificación agéntica y materializando después los pesos supervivientes desde BF16 nativo. El router selecciona 10 expertos por token y capa. El checkpoint BF16 de origen contiene 124,52 mil millones de elementos lógicos, de los cuales 51,20 mil millones corresponden a la tabla n-gram.

Esta cuantización concreta no entrena ni ajusta el modelo: solo convierte los pesos BF16 con oMLX v0.8.5. Los expertos enrutados se empaquetan por proyección y capa (los 288 expertos de una proyección en un único tensor), con bloques de rotación de 256 para las proyecciones a 2 bits y bloques de 128 (48 proyecciones) o 256 (22 proyecciones) para las de 3 bits. La matriz de importancia usada en la calibración se recogió de 128 muestras de 512 tokens del dataset `oqe_code_multilingual`; las 288 expertos registraron actividad en las 144 proyecciones enrutadas durante la calibración, y el pase oQh refinó 722 tensores afines. El autor advierte que contar cada palabra empaquetada como un peso lógico sobrestimaría la precisión media; el cálculo correcto es 2,50 bits por peso original.

Se eliminaron dos componentes respecto al modelo original: la torre de visión (333 tensores excluidos, por lo que el checkpoint es solo texto) y la cabeza MTP de predicción multi-token, ausente tanto en el BF16 de sh0wie como en esta cuantización. sh0wie publica la cabeza MTP como drafter BF16 independiente para decodificación especulativa.

## Capacidades

- Generación de texto conversacional y continuaciones de contexto largo (la longitud exacta de contexto no está disponible).
- Razonamiento con modo thinking habilitable, según la evaluación del autor (temperatura 0.6, top-p 0.95, top-k 20, límite de salida de 32.768 tokens).
- Codificación y revisión de código: el modelo base se podó calibrando con tráfico de codificación agéntica, lo que orienta la selección de expertos hacia esa tarea.
- Recuperación cerrada de conocimiento (closed-book recall), evaluada en el conjunto de pruebas del autor.
- Entrada solo de texto: sin visión, audio ni otras modalidades.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponibles.
- Decodificación especulativa: no integrada; requiere el drafter MTP externo de sh0wie.

## Casos de uso

- Asistencia de codificación en local sobre Apple Silicon: un MacBook Pro con M5 Max y 48 GB puede cargar el checkpoint con offload de expertos desactivado y streaming de la tabla n-gram desde SSD, lo que permite revisar código o generar parches sin enviar datos a la nube. El modelo está calibrado sobre tráfico de codificación, lo que favorece este escenario.
- Revisión de código automatizada en CI: el modelo puede analizar diffs y señalar problemas de corrección o estilo en un pipeline, siempre que el runner disponga de memoria unificada suficiente o de un servidor con oMLX.
- Prototipado de agentes de codificación en estación de trabajo: al conservar 10 expertos activos por token, el coste por token es menor que el de un modelo denso equivalente, lo que abarata iteraciones largas de razonamiento.
- Recuperación de conocimiento cerrada: útil para preguntas sobre documentación técnica o bases de conocimiento internas cuando no se dispone de un sistema RAG y el contexto cabe en la ventana del modelo.
- Experimentación con cuantización extrema: sirve como referencia para estudiar el impacto de 2-3 bits en expertos MoE frente a alternativas de 4 y 8 bits del mismo linaje (MLX 4-bit y Q8E de sh0wie).
- Generación de texto conversacional en entornos con restricciones de privacidad: al ejecutarse íntegramente en local, evita la exposición de prompts y datos a APIs externas.
- Evaluación comparativa de poda REAP: permite medir en hardware de consumo cómo afecta la poda de 512 a 288 expertos a tareas de código y recall, usando el mismo conjunto de pruebas que el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta una evaluación focalizada sobre 24 generaciones (seis de recall cerrado y tres por cada una de seis afirmaciones de revisión de código), con thinking activado y un límite de salida de 32.768 tokens. La tabla de esa evaluación está incompleta en la información proporcionada: se conocen las columnas (build REAP-288, hardware y serving, generaciones que alcanzan el límite, mediana de tokens de salida) pero no los valores numéricos.

El autor sí documenta un problema cualitativo: en el build MLX 4-bit de sh0wie, con el 63 % de los expertos residentes, varias respuestas repetían el mismo razonamiento hasta agotar el presupuesto de salida; seis ejecuciones de ese tipo tardaron entre 22 y 37 minutos cada una. También cita una medición de sh0wie para Q8E: 70,4 GiB de pico en MLX con la tabla n-gram en streaming, por encima del presupuesto de memoria del portátil objetivo.

## Requisitos de hardware

- VRAM/memoria unificada: el autor apunta a un MacBook Pro con M5 Max y 48 GB. Con offload de expertos desactivado y la tabla n-gram en streaming desde SSD, quedan unos 26,48 GB de payload tensorial en memoria, más KV cache, buffers del runtime y macOS.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (M5 Max de 48 GB como referencia declarada). Para GPUs NVIDIA no hay datos de compatibilidad: el checkpoint es de librería mlx.
- GPU de consumo: cabe en Apple Silicon de gama alta con 48 GB o más; no hay información sobre su funcionamiento en RTX 4090 u otras GPUs de consumo.
- Despliegue: runtime oMLX con soporte oQh (versión de conversión v0.8.5). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Streaming: la tabla n-gram (32,000 GB) debe servirse desde SSD; el resto del modelo permanece residente.
- Latencia y throughput: no disponibles de forma agregada. Como referencia indirecta, el autor reporta ejecuciones de 22 a 37 minutos en el build 4-bit con repeticiones patológicas, no representativas del rendimiento normal.

## Comparativa con modelos similares

| Modelo | Parámetros | Expertos | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-REAP-288-oQ2h (esta ficha) | 61,45 B | 288 enrutados, 10 activos | no disponible | 2/3 bits expertos, 4 bits n-gram, 8 bits/BF16 resto | Qwen Community License 1.0 | Hugging Face, 91 descargas |
| sh0wie/Qwen3.8-Flash-Next-REAP-288-MLX-4bit | no disponible | 288 enrutados | no disponible | 4 bits | Qwen Community License 1.0 | Hugging Face |
| sh0wie/Qwen3.8-Flash-Next-REAP-288-Q8E-MLX | no disponible | 288 enrutados | no disponible | 8 bits en expertos | Qwen Community License 1.0 | Hugging Face |
| sh0wie/Qwen3.8-Flash-Next-REAP-288-bf16 | 124,52 B elementos lógicos (incluye tabla n-gram de 51,20 B) | 288 enrutados | no disponible | BF16 | Qwen Community License 1.0 | Hugging Face |

Los tres modelos comparables pertenecen al mismo linaje y comparten la poda REAP; la diferencia principal es la precisión de los expertos y, por tanto, el tamaño en disco y la memoria necesaria. No se dispone de datos de rendimiento comparables entre ellos más allá de las observaciones cualitativas del autor sobre repeticiones en el build 4-bit.

## Limitaciones y advertencias

- Solo entrada de texto: la torre de visión fue excluida (333 tensores), por lo que no admite imágenes.
- Sin cabeza MTP: no hay decodificación especulativa integrada; requiere el drafter externo de sh0wie.
- Cuantización muy agresiva: 2,50 bits por peso original en los expertos enrutados, con riesgo de degradación en tareas que dependan de matices finos; el propio autor documenta repeticiones patológicas en el build 4-bit, aunque no confirma si persisten en este.
- Requiere streaming desde SSD de la tabla n-gram: sin SSD rápido, la latencia se degrada y el modelo no cabe en memoria.
- Dependencia de un runtime específico: oMLX con soporte oQh; no hay constancia de compatibilidad con vLLM, llama.cpp u otros.
- Licencia Qwen Community License 1.0: no es una licencia permisiva estándar; conviene revisar sus condiciones antes de uso comercial.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingüe.
- Longitud de contexto no disponible: limita la planificación de cargas con documentos largos.
- Riesgo de alucinación: inherente a los modelos generativos; el autor no reporta evaluaciones de factualidad más allá del conjunto de recall cerrado.
- Sesgos: no documentados en la información proporcionada.
- Trazabilidad: es una cuantización de terceros sobre una poda de terceros sobre pesos de Qwen; los cambios de comportamiento respecto al modelo original no están cuantificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/robrrrrt/Qwen3.8-Flash-Next-REAP-288-oQ2h
- Modelo base BF16: https://huggingface.co/sh0wie/Qwen3.8-Flash-Next-REAP-288-bf16
- Índice de pesos BF16: https://huggingface.co/sh0wie/Qwen3.8-Flash-Next-REAP-288-bf16/blob/main/model.safetensors.index.json
- Procedencia de la poda: https://huggingface.co/sh0wie/Qwen3.8-Flash-Next-REAP-288-bf16#provenance
- Colección REAP de sh0wie: https://huggingface.co/collections/sh0wie/qwen38-flash-next-reap
- Build MLX 4-bit: https://huggingface.co/sh0wie/Qwen3.8-Flash-Next-REAP-288-MLX-4bit
- Build Q8E MLX: https://huggingface.co/sh0wie/Qwen3.8-Flash-Next-REAP-288-Q8E-MLX
- Mediciones Q8E (modo n-gram en NVMe): https://huggingface.co/sh0wie/Qwen3.8-Flash-Next-REAP-288-Q8E-MLX#the-nvme-n-gram-mode
- Drafter MTP: https://huggingface.co/sh0wie/Qwen3.8-Flash-Next-MTP-Drafter-MLX-bf16
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Runtime oMLX: https://github.com/jundot/omlx
