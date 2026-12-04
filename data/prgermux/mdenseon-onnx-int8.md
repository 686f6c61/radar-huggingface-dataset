# prgermux/mDenseOn-ONNX-int8

## Resumen

mDenseOn-ONNX-int8 es una exportación a ONNX con pesos cuantizados a int8 del modelo de embeddings multilingüe lightonai/mDenseOn, desarrollado originalmente por LightOn. Se trata de un modelo de representación de frases (sentence-similarity y feature-extraction) basado en la arquitectura ModernBERT, con 307 millones de parámetros y una dimensionalidad de salida de 768. Esta versión concreta, publicada por el usuario prgermux, no modifica el modelo original: solo cambia el formato de archivo y la precisión de los pesos para facilitar su despliegue en entornos locales con ONNX Runtime.

La relevancia de esta ficha radica en que el modelo se emplea como motor de emparejamiento de ofertas de empleo en AJAS, una aplicación de búsqueda de trabajo que se ejecuta íntegramente en el ordenador del usuario. Es decir, el modelo está pensado para inferencia local, sin GPU dedicada y sin conexión a servicios en la nube, lo que lo convierte en un caso práctico de embeddings multilingües ligeros. La cuantización estática de pesos a int8 reduce el tamaño del encoder a 308 MB, manteniendo la similitud coseno con el modelo original en un rango de 0,993 a 0,997.

El modelo conserva la licencia Apache-2.0 del original y se distribuye en un repositorio de 0,7 GB. No se dispone de información sobre los idiomas exactos soportados más allá de la etiqueta "multilingual" y de los idiomas usados en la validación (inglés, alemán, francés y español).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), base mmBERT-base |
| Parametros totales | 307 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la model card menciona entradas de 512 tokens en la validación) |
| Tipos de cuantizacion | int8 simétrico por fila en las matrices de pesos; activaciones en float32 |
| Idiomas soportados | multilingüe (no se detalla la lista completa; validado en inglés, alemán, francés y español) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (model.onnx, 308 MB); tokenizer en JSON |
| Dimension de embedding | 768 |
| Pooling | CLS (primer token), normalizado a longitud unitaria |
| Similitud | producto escalar |
| Opset ONNX | 18 |
| Tamano del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

El modelo subyacente es lightonai/mDenseOn, un encoder ModernBERT de 307 millones de parámetros y 768 dimensiones de salida, entrenado por LightOn para generar embeddings de frases multilingües. ModernBERT sustituye la atención tradicional por atención con rotación posicional (RoPE) y combina capas de atención local y global, lo que permite procesar secuencias más largas con menor coste computacional que un transformer clásico. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esa información corresponde al modelo original y no se reproduce en esta exportación.

La innovación técnica de esta versión concreta es el proceso de cuantización. El modelo original se exportó con torch.onnx.export (opset 18, atención eager, batch y longitud de secuencia dinámicos), reproduciendo exactamente los vectores de sentence-transformers (coseno 1,000000), incluso con entradas de 512 tokens en lotes con padding. Después, las 89 matrices de pesos se almacenaron como int8 simétrico por fila y se reconstruyen a float32 mediante un nodo DequantizeLinear. Este enfoque es una cuantización estática de solo pesos: las activaciones permanecen en float32, a diferencia de la cuantización dinámica, cuyos resultados dependen del lote, del procesador y de la versión de ONNX Runtime. El resultado es determinista entre máquinas y mantiene una similitud coseno de 0,993 a 0,997 respecto al original.

## Capacidades

- Generación de embeddings de frases y documentos para tareas de similitud semántica (sentence-similarity).
- Extracción de características (feature-extraction) a partir de texto: devuelve last_hidden_state de forma [batch, secuencia, 768].
- Búsqueda semántica y recuperación de información mediante producto escalar entre vectores normalizados.
- Emparejamiento y ranking de pares consulta-documento, con prefijos recomendados `query: ` y `document: `.
- Procesamiento multilingüe, validado en inglés, alemán, francés y español.
- Inferencia local en CPU mediante ONNX Runtime, sin necesidad de GPU.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un encoder de embeddings, no un modelo generativo.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Búsqueda de empleo local: AJAS utiliza este modelo para comparar el perfil de un candidato con las descripciones de ofertas de trabajo en el propio ordenador del usuario. El modelo es adecuado porque genera embeddings de 768 dimensiones con buena calidad semántica y cabe en memoria sin GPU.
- Búsqueda semántica en documentación interna: indexar fragmentos de manuales o bases de conocimiento y recuperar los más relevantes ante una consulta en lenguaje natural, usando los prefijos `query: ` y `document: ` y producto escalar.
- Deduplicación de contenido multilingüe: detectar artículos, tickets o publicaciones duplicadas o casi duplicadas calculando la similitud coseno entre embeddings, con umbrales ajustables según el dominio.
- Clasificación y clustering de textos: agrupar correos, reseñas o incidencias por temática mediante clustering sobre los embeddings, sin necesidad de entrenar un modelo supervisado adicional.
- Filtrado de candidatos en procesos de selección: ordenar currículos frente a una descripción de puesto usando similitud semántica, con la ventaja de que los datos no salen del equipo del reclutador.
- Sistemas de recomendación de contenido: calcular la afinidad entre el historial de un usuario y nuevos artículos o productos representados como embeddings, en un pipeline de recuperación previo a un re-ranking.
- Moderación o triaje de soporte: agrupar y priorizar tickets de soporte por similitud con casos previos resueltos, ejecutando el modelo en CPU en el propio servidor de atención.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de fidelidad respecto al modelo original:

| Metrica | Resultado |
|---|---|
| Similitud coseno frente al original (vectores de frases) | 0,993–0,997 |
| Fidelidad de la exportación ONNX previa a la cuantización | 1,000000 (coseno) |
| Matrices de pesos cuantizadas | 89 |
| Tamano del encoder ONNX | 308 MB |

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el encoder ocupa 308 MB en disco y se ejecuta en CPU con ONNX Runtime.
- GPU recomendadas: no aplica; cualquier GPU compatible con ONNX Runtime sirve, pero el modelo está diseñado para CPU.
- Cabe en cualquier equipo de consumo: el tamaño del modelo (308 MB en int8) permite ejecutarlo en portátiles convencionales y equipos de gama baja.
- Opciones de despliegue: ONNX Runtime (uso principal, según la model card), y por compatibilidad de formato, Text Embeddings Inference (el tag `text-embeddings-inference` aparece en el repositorio) y otros runners que acepten ONNX. No se menciona soporte de llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La model card no proporciona cifras de rendimiento por lote ni por longitud de secuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embedding | Licencia | Formato |
|---|---|---|---|---|---|
| mDenseOn-ONNX-int8 (esta ficha) | 307 M | no disponible | 768 | Apache-2.0 | ONNX int8 |
| lightonai/mDenseOn (original) | 307 M | no disponible | 768 | Apache-2.0 | safetensors / sentence-transformers |
| Otros encoders multilingües de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con alternativas de la misma categoría no está disponible en la información proporcionada. La diferencia principal frente al modelo original es el formato (ONNX int8 frente a safetensors) y una ligera pérdida de fidelidad (coseno 0,993–0,997 frente a 1,000000).

## Limitaciones y advertencias

- Es un encoder de embeddings, no un modelo generativo: no produce texto, no razona de forma multi-paso y no soporta tool calling.
- La cuantización int8 introduce una pérdida de fidelidad medible (coseno 0,993–0,997 frente al original); para aplicaciones que exijan máxima precisión conviene usar el modelo original.
- No se detalla la lista completa de idiomas soportados ni el rendimiento por idioma; la validación se limita a inglés, alemán, francés y español.
- No se dispone de información sobre sesgos del modelo original ni sobre riesgos de alucinación en tareas de recuperación.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el archivo LICENSE del repositorio y la licencia del modelo base.
- El modelo está pensado para ejecución local en CPU; no se han publicado cifras de latencia o throughput que permitan dimensionar un despliegue en producción de alta concurrencia.
- El repositorio tiene un número muy bajo de descargas (31) y ningún "like", por lo que la validación comunitaria es limitada.
- La fecha de creación del repositorio (2026-12-02) debe tratarse con cautela; no se ha verificado de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prgermux/mDenseOn-ONNX-int8
- Modelo base: https://huggingface.co/lightonai/mDenseOn
- Aplicación AJAS: https://ajas.cc
