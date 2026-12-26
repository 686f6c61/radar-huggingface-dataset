# WrythmAI/Alok-30B-assistant

## Resumen

Alok-30B-assistant es un modelo borrador (drafter) de decodificación especulativa desarrollado por WrythmAI (fundada por Shivraj Gurjar) como complemento oficial del modelo Qwen3 de codificación abierta Alok-30B. El repositorio contiene una arquitectura de 5 capas en paralelo basada en difusión de bloques (block-diffusion), con un tamaño de bloque de 16 tokens y extracción de estados ocultos intermedios en las capas 1, 13, 25, 37 y 49. Su función es generar candidatos de tokens que el modelo objetivo Alok-30B después verifica mediante decodificación especulativa, reduciendo la latencia de inferencia sin pérdida de fidelidad en la salida.

El modelo se distribuye en cuantización 4 bits fraccionada (`fractional_q4`), ocupando un total de 1,75 GB, lo que lo hace adecuado para despliegue en memoria reducida como componente auxiliar dentro de un pipeline de servidor de inferencia. Su propósito práctico es acelerar la decodificación autoregresiva de Alok-30B en un contexto de producción, manteniendo la coherencia exacta de la verificación codiciosa («0-drift») certificada mediante DTW.

El aviso de WrythmAI indica que la decodificación con este borrador ha sido verificada por paridad exacta con `alok_metal_decoder_v4.py`. A fecha de su publicación, el modelo acumula 0 descargas y 0 «likes» en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer paralelo de 5 capas tipo block-diffusion (drafter especulativo), con extraccion de estados ocultos en capas [1, 13, 25, 37, 49] |
| Parametros totales | no disponible (el alcance del recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (`fractional_q4`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`fractional_q4` + `d3tree_survival_head.safetensors`) |

## Arquitectura y entrenamiento

Alok-30B-assistant implementa una arquitectura de 5 capas paralelas de tipo block-diffusion, con un `block_size` de 16 tokens propuesto por bloque. El borrador extrae estados ocultos intermedios de las capas 1, 13, 25, 37 y 49 del modelo objetivo Alok-30B como entradas de condicionamiento, lo que permite generar propuestas de tokens en paralelo en lugar de de forma estrictamente autoregresiva. Adicionalmente, incluye una cabeza de supervivencia de árbol (`d3tree_survival_head`) que estima la probabilidad de supervivencia de cada candidato propuesto a lo largo del árbol de decodificación especulativa.

El modelo está diseñado para verificación sin pérdida (`0-drift`, decodificación codiciosa exacta certificada con `alok_metal_decoder_v4.py`), por lo que los tokens finales coinciden con los producidos por una decodificación codiciosa directa sobre el modelo objetivo. Los datos de entrenamiento (número de tokens, composición del corpus, si hubo ajuste mediante RLHF o DPO) no se detallan en la model card. En la alineación con secuencias no vistas se reportan métricas medias de `Tau = 2.36`, `Pos-1 = 77,0 %` y precisión de supervivencia del árbol D3Tree de `81,4 %`.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa en bloques de 16 tokens en paralelo.
- Aceleración de la inferencia de Alok-30B mediante verificación lossless (0-drift) de la salida.
- Estimación de supervivencia de candidatos mediante la cabeza D3Tree para podar ramas del árbol de decodificación.
- Extracción de estados ocultos condicionantes en capas [1, 13, 25, 37, 49] del modelo objetivo.
- Funcionamiento como componente auxiliar dentro de un servidor de decodificación especulativa.
- Capacidades multimodales, de razonamiento o de tool calling: no disponibles (el modelo es un borrador, no un modelo de chat o generación autónoma).

## Casos de uso

- Acelerar la latencia de respuesta en despliegues de producción de Alok-30B: al integrar el borrador en un servidor de decodificación especulativa, la propuesta de bloques de 16 tokens reduce el número de pasos secuenciales por token generado.
- Atención al cliente en tiempo real sobre Alok-30B: el borrador mantiene la paridad exacta con decodificación codiciosa, evitando que la aceleración introduzca cambios en el contenido de la respuesta.
- Ensayos de rendimiento en pipeline de inferencia: el borrador se puede evaluar en un entorno aislado usando `alok_metal_decoder_v4.py` para certificar la paridad de verificación antes de desplegar en producción.
- Servidores con memoria restringida: el peso de 1,75 GB del borrador permite añadirlo junto a una instancia cuantizada de Alok-30B sin sobrecargar el nodo de inferencia.
- Búsqueda de secuencias controlada por el árbol de decodificación: la cabeza D3Tree permite estimar la supervivencia de candidatos y decidir dinámicamente el ancho del árbol en tareas de generación de código.
- Investigación en decodificación especulativa de bloques: el modelo sirve como referencia experimental para métodos de block-diffusion y para replicar los resultados de alineación (`Tau = 2,36`, Pos-1 = 77,0 %).
- Generación de código con latencia reducida: en casos de autocompletado y generación de funciones largas en IDE, el borrador reduce el tiempo de respuesta manteniendo la fidelidad con Alok-30B.

## Benchmarks y rendimiento

El autor reporta las siguientes métricas de alineación del borrador con el modelo objetivo en secuencias no vistas:

| Metrica | Valor |
|---|---|
| Mean Tau (tokens aceptados por paso de verificación) | 2,36 |
| Pos-1 (tasa de acierto en la primera posición) | 77,0 % |
| D3Tree Survival Accuracy | 81,4 % |
| Paridad de verificación | Lossless (0-drift, decodificación codiciosa certificada con `alok_metal_decoder_v4.py`) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,75 GB por los pesos en `fractional_q4`, más el estado KV del modelo objetivo con el que se empareja.
- GPU recomendadas: no disponibles; el nombre del decodificador (`alok_metal_decoder_v4.py`) sugiere ejecución en Apple Silicon mediante Metal, aunque la model card no detalla el hardware de referencia.
- Cabe en GPU de consumo: no se especifica, pero el tamaño de 1,75 GB indica que es viable en una GPU consumer como complemento del modelo objetivo, sujeto al espacio disponible.
- Opciones de despliegue: no se menciona integración con vLLM, llama.cpp, Ollama o TGI; el único componente mencionado es `alok_metal_decoder_v4.py`.
- Latencia y throughput estimados: no disponibles; la única referencia es `Mean Tau = 2,36`, que permite estimar 2,36 tokens aceptados por paso de verificación en promedio.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alok-30B-assistant (WrythmAI) | Drafter block-diffusion de Alok-30B | 1,75 GB en `fractional_q4` | no disponible | Apache 2.0 | Hugging Face |
| Alok-30B (WrythmAI) | Modelo objetivo | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de drafter especulativo para Qwen3 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información de otros drafter especulativos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo es un borrador auxiliar, no un modelo generativo autónomo; su uso requiere el modelo objetivo Alok-30B y la infraestructura de decodificación correspondiente.
- El alcance del recuento de parámetros no está verificado, por lo que no se debe inferir tamaño de pesos ni VRAM a partir de él.
- La model card no declara idiomas soportados; la cobertura idiomática dependerá enteramente de la del modelo objetivo.
- No se detallan datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO), lo que impide evaluar sesgos o riesgos de alucinación específicos del borrador (aunque la paridad lossless mitiga el riesgo de alterar la salida del objetivo).
- No se publica información sobre latencia ni throughput en producción.
- La documentación menciona exclusivamente un decodificador para Metal (`alok_metal_decoder_v4.py`), por lo que la compatibilidad con ecosistemas basados en CUDA o con servidores estándar (vLLM, TGI, llama.cpp) no está confirmada.
- Licencia Apache 2.0: permite uso comercial, siempre que se cumplan las obligaciones de atribución y distribución del aviso de licencia.
- A la fecha de la ficha, el modelo no tiene descargas ni «likes» en Hugging Face, por lo que carece de validación externa de la comunidad.

## Enlaces

- Repositorio del modelo: https://huggingface.co/WrythmAI/Alok-30B-assistant
- Modelo base: https://huggingface.co/WrythmAI/Alok-30B
- Paper, blog, demo y repositorio de código: no disponibles en la información proporcionada.
