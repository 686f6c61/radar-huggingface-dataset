# veoaris/bge-m3-gguf

## Resumen

veoaris/bge-m3-gguf es una conversión al formato GGUF del modelo de embeddings multilingüe BAAI/bge-m3, publicada por el usuario Veoaris. El modelo original lo desarrolla el Beijing Academy of Artificial Intelligence (BAAI) y está pensado para generar representaciones vectoriales densas de texto, es decir, para tareas de búsqueda semántica, similitud entre frases y extracción de características. Esta versión concreta cuantiza los pesos a 8 bits (q8_0) para poder ejecutarse con llama.cpp en hardware modesto, incluido el propio dispositivo del usuario.

La relevancia de esta ficha radica en que permite desplegar un modelo de embeddings multilingüe de calidad en entornos donde no hay GPU o donde la privacidad impide enviar documentos a un servicio externo. Con 566,7 millones de parámetros y un repositorio de 0,6 GB, es un candidato realista para indexación local de documentación, RAG en el borde y sistemas de búsqueda por significado sin conexión.

La conversión no introduce cambios en la arquitectura ni en los datos de entrenamiento: solo aplica cuantización de 8 bits sobre los pesos originales. El autor declara que, en pruebas internas con 21 preguntas en italiano sobre documentos mixtos italiano/inglés, la versión GGUF ofrece los mismos resultados que el modelo original en precisión completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (modelo de embeddings, base BAAI/bge-m3) |
| Parametros totales | 566.703.104 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 512 tokens segun la model card de esta conversion |
| Tipos de cuantizacion | q8_0 (8 bits) |
| Idiomas soportados | multilingue |
| Licencia | MIT |
| Formato de pesos | GGUF (archivo `bge-m3-q8_0.gguf`, 634.553.888 bytes) |

## Arquitectura y entrenamiento

El modelo base BAAI/bge-m3 es un encoder transformer orientado a la generación de embeddings de texto. Esta conversión mantiene la arquitectura intacta y solo aplica cuantización q8_0 mediante `convert_hf_to_gguf.py` de llama.cpp (commit `94be107`). El uso previsto es la extracción de embeddings con pooling CLS y vectores normalizados, con un límite práctico de 512 tokens por fragmento según la model card.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de ajuste con RLHF o DPO en el modelo original. La model card de esta conversión tampoco documenta innovaciones técnicas adicionales más allá de la propia cuantización a 8 bits, que reduce el tamaño del archivo y permite inferencia en CPU sin pérdida apreciable de calidad según las pruebas del autor.

## Capacidades

- Generación de embeddings densos para similitud semántica entre frases y documentos.
- Extracción de características (feature extraction) para pipelines de recuperación de información.
- Búsqueda semántica multilingüe, con soporte declarado para múltiples idiomas.
- Pooling CLS con vectores normalizados, adecuado para cálculo de similitud por producto escalar o coseno.
- Compatible con llama.cpp y con endpoints compatibles según los tags del repositorio.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Búsqueda semántica local en documentación interna: se indexan fragmentos de hasta 512 tokens y se consultan por significado, sin que los documentos salgan del equipo del usuario.
- RAG en el borde: el modelo genera los vectores de recuperación en un pipeline con llama.cpp y un LLM generativo local, útil en entornos con requisitos estrictos de privacidad.
- Deduplicación y agrupación de textos: comparar embeddings normalizados permite detectar documentos casi idénticos en corpus multilingües.
- Clasificación de tickets o correos por similitud: asignar etiquetas comparando el embedding del mensaje con prototipos previamente vectorizados.
- Motor de recomendación de contenidos: calcular similitud entre artículos, productos o preguntas frecuentes sin depender de servicios externos.
- Filtrado previo en pipelines de moderación o curación de datos: descartar fragmentos redundantes antes de pasarlos a un modelo mayor, reduciendo coste computacional.
- Evaluación de calidad de traducciones o paráfrasis: medir la proximidad semántica entre original y variante mediante distancia coseno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona pruebas internas con 21 preguntas en italiano sobre documentos mixtos italiano/inglés, en las que la versión q8_0 iguala al modelo original en precisión completa, sin ofrecer métricas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa aproximadamente 0,6 GB; la inferencia puede ejecutarse íntegramente en CPU con unos 1-2 GB de RAM disponibles.
- GPU recomendadas: no requiere GPU; cualquier GPU con al menos 1-2 GB de memoria libre puede alojar el modelo, incluidas GTX 1650, RTX 3050 o superiores.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo actual e incluso en sistemas sin GPU dedicada.
- Opciones de despliegue: llama.cpp, servidores compatibles con endpoints de llama.cpp y herramientas que consuman GGUF para embeddings.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del hardware y del tamaño de los fragmentos (hasta 512 tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| veoaris/bge-m3-gguf | 566,7 M | hasta 512 tokens (segun model card) | GGUF q8_0 | MIT | Hugging Face |
| BAAI/bge-m3 (original) | 566,7 M | no disponible en la informacion | safetensors | MIT | Hugging Face |
| Otros modelos de embeddings multilingues | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación relevante es con el modelo original BAAI/bge-m3: misma arquitectura y mismos pesos, con la diferencia de la cuantización q8_0 y el formato GGUF, que facilita el despliegue en llama.cpp a cambio de un archivo algo menor y de la pérdida mínima asociada a 8 bits. No se dispone de datos de benchmarks para comparar el rendimiento frente a otras alternativas.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, código ni respuestas; solo embeddings.
- Límite práctico de 512 tokens por fragmento según la model card, lo que obliga a trocear documentos largos.
- Riesgo de que la similitud semántica falle en dominios muy especializados o con jerga no representada en el entrenamiento original.
- La model card no documenta sesgos específicos del modelo base ni del proceso de cuantización; conviene evaluar en el dominio concreto antes de producción.
- Las pruebas de equivalencia con el modelo original son internas y limitadas (21 preguntas en italiano), por lo que no constituyen una validación exhaustiva.
- Licencia MIT: permite uso comercial, pero se recomienda conservar el archivo LICENSE incluido en el repositorio y atribuir al modelo original de BAAI.
- Al ser una conversión de un tercero (Veoaris) y no del equipo de BAAI, la garantía de mantenimiento y soporte es limitada.
- El repositorio tiene pocas descargas (356) y ningún like en el momento de la consulta, lo que reduce la validación comunitaria disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/veoaris/bge-m3-gguf
- Modelo base BAAI/bge-m3: https://huggingface.co/BAAI/bge-m3
- Sitio del autor de la conversión: https://veoaris.com
- Herramienta de conversión llama.cpp (`convert_hf_to_gguf.py`): https://github.com/ggerganov/llama.cpp
