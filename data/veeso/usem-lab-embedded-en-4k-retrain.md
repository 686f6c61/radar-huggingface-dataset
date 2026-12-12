# veeso/usem-lab-embedded-en-4k-retrain

## Resumen

µSEM Lab embedded en 4k retrain es un experimento de investigación publicado por el usuario veeso en Hugging Face, no un modelo destinado a producción. Se trata de un modelo de embeddings estáticos (static embeddings) construido con la librería model2vec, cuyo objetivo es evaluar si reentrenar las filas de un vocabulario de 4.000 entradas produce un modelo útil para enrutamiento de comandos en un agente embebido. El estudio se asocia a la incidencia veeso/esp-agent#117 y parte del modelo base veeso/usem-lab-embedded-en-vocab-size.

El modelo pertenece a la familia de embeddings estáticos: no es un transformer generativo, sino una tabla de vectores por token que produce representaciones mediante pooling, lo que permite inferencia en CPU con huella de memoria muy reducida. La variante principal evaluada es de 4.000 entradas por 128 dimensiones, empaquetada en INT8 por fila (587.820 bytes). El veredicto del autor es explícito: el vocabulario de 4.000 entradas se descarta porque no supera los límites de enrutamiento ni de acciones incorrectas en validación frente a la referencia de 16.000 entradas.

La relevancia de esta ficha es documental: muestra un caso de estudio con protocolo experimental fijado de antemano (grid de recetas, regla de selección y criterios de parada), resultados negativos reproducibles y comparación contra controles. Resulta útil para investigadores que diseñan experimentos de embeddings compactos para dispositivos con restricciones de heap y latencia, más que para quien busque un modelo listo para desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estaticos (model2vec), tabla de vectores por token con pooling |
| Parametros totales | 4.000 entradas x 128 dimensiones (512.000 valores empaquetados en INT8 por fila, 587.820 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | INT8 por fila (formato empaquetado del estudio); pesos de origen en float32 |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria model2vec) |

## Arquitectura y entrenamiento

El modelo es un embedding estático de tipo model2vec: cada token del vocabulario tiene asociado un vector y la representación de una secuencia se obtiene por pooling de los vectores de sus tokens. No hay atención ni capas transformer en inferencia, lo que explica su idoneidad para entornos embebidos con límites estrictos de heap y latencia. Se evaluaron tres formas: v4k-d128 (4.000 entradas, 128 dimensiones, partiendo de las 64 columnas de v4k-f32 más 64 columnas destiladas del profesor BAAI/bge-base-en-v1.5), v8k-d64 (8.000 entradas, 64 dimensiones, control que debía superarse) y v4k-d64 (4.000 entradas, 64 dimensiones, diagnóstico). Las columnas añadidas usan PCA y ponderación SIF con escala 13,171 respecto a la norma media de fila del bloque copiado; las filas especiales ([PAD], [UNK], [CLS], [SEP], [MASK]) tienen columnas añadidas a cero.

El entrenamiento consiste en un fine-tuning con MultipleNegativesRankingLoss (batch 2.048, semilla 42, CPU) sobre el split de entrenamiento de veeso/usem-lab-en-splits, incorporando negativos de entrenamiento como hard negatives (modo triplet) o mediante una ContrastiveLoss que empuja los comandos negativos por debajo del umbral de enrutamiento (distancia coseno 0,8, modo margin). El grid se fijó antes de entrenar: modo (triplet o margin) × tasa (0,05, 0,2, 1,0) × épocas (1, 3), es decir 12 recetas, más seis ejecuciones de referencia sin negativos que nunca podían seleccionarse. La regla de selección también se fijó de antemano: en validación con INT8 por fila, una receta cualifica si v4k-d128 y v8k-d64 cometen como máximo tantas acciones incorrectas como la referencia C3; entre las que cualifican se toma la mayor media de routing y Hit@3. Ninguna receta cualificó, por lo que se aplicó el criterio de reserva y se eligió triplet, tasa 0,2, 3 épocas.

## Capacidades

- Generación de embeddings de frases en inglés para búsqueda semántica y enrutamiento de comandos.
- Clasificación de intención por similitud coseno contra un conjunto de comandos de referencia, con umbral de enrutamiento fijado en distancia coseno 0,8.
- Recuperación de candidatos (Hit@3) para selección de acciones en un agente embebido.
- Inferencia en CPU sin GPU, con huella de memoria de 587.820 bytes empaquetados en INT8.
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No soporta tool calling ni function calling en el sentido de los modelos generativos.
- No soporta razonamiento multi-paso ni modo thinking.
- Capacidad multilingüe limitada al inglés; no se reportan otros idiomas.

## Casos de uso

- Enrutamiento de comandos en un agente embebido: el modelo compara la representación de una frase del usuario con los vectores de comandos predefinidos y selecciona la acción por similitud coseno; su tamaño de 587.820 bytes en INT8 permite integrarlo en firmware con heap restringido, aunque el estudio documenta que la variante de 4.000 entradas no alcanza los límites de acciones incorrectas.
- Búsqueda semántica de vocabulario cerrado en dispositivos: útil para mapear consultas a un conjunto fijo de etiquetas en un asistente local sin conexión, siempre que el vocabulario no requiera la precisión de la referencia de 16.000 entradas.
- Filtrado previo de intenciones en pipelines de voz: como primera etapa de clasificación en CPU para descartar comandos irrelevantes antes de invocar un modelo mayor.
- Reproducción de experimentos de embeddings compactos: sirve como punto de partida documentado para comparar vocabularios de 4.000, 8.000 y 16.000 entradas bajo el mismo protocolo de validación.
- Evaluación de destilación de columnas: el método de añadir 64 columnas destiladas de BAAI/bge-base-en-v1.5 con PCA y SIF puede reutilizarse para ampliar la anchura de embeddings existentes.
- Docencia y auditoría de metodología: el repositorio incluye el grid de recetas, la regla de selección y el registro runs.jsonl, lo que permite estudiar cómo se diseña un experimento con criterios de parada fijados antes de ver los resultados.
- Prototipado de agentes con restricciones de latencia: la búsqueda en caliente sobre 4.000 vectores es rápida en CPU, aunque el estudio señala que no cumple el límite de latencia de búsqueda en caliente del tablero de referencia.

## Benchmarks y rendimiento

Los datos disponibles son de validación con INT8 por fila, no benchmarks estándar (MMLU, HumanEval, GSM8K). Se presentan los resultados de la receta finalmente seleccionada (triplet, tasa 0,2, 3 épocas) junto con la referencia C3 cuando el autor la menciona.

| Metrica (validacion, INT8 por fila) | v4k-d128 (seleccionada) | v8k-d64 | v4k-d64 | Referencia C3 |
|---|---:|---:|---:|---:|
| Acciones incorrectas | 19 | 11 | 22 | 10 |
| Routing accuracy | 17,21% | 17,97% | 16,25% | No disponible en el extracto |
| Hit@3 | 66,19% | 63,31% | 61,87% | No disponible en el extracto |
| Acciones incorrectas en test | 21 | No disponible | No disponible | 10 |

El autor indica además que la variante de 4.000 entradas gana 3,6 puntos de Hit@3 en test respecto a la referencia, pero incumple dos límites del tablero: pico de heap y latencia de búsqueda en caliente. La primera regla de parada que falla es "validation limits: routing_accuracy, wrong_actions".

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo empaquetado ocupa 587.820 bytes en INT8 por fila.
- GPU recomendadas: no aplica; el entrenamiento y la inferencia del estudio se ejecutaron en CPU.
- Cabe en cualquier GPU de consumo e incluso en microcontroladores con heap suficiente, aunque el estudio reporta que incumple el límite de pico de heap del tablero de referencia.
- Opciones de despliegue: librería model2vec con pesos safetensors; el empaquetado se realizó con esp-agent-pack de esp-agent en el commit 8751e222e8eded566dcaddad3de1f202eeb8cd72.
- Latencia y throughput: no se publican cifras concretas; el autor señala que la latencia de búsqueda en caliente no cumple el límite del tablero.

## Comparativa con modelos similares

| Modelo | Entradas | Dimensiones | Acciones incorrectas (validacion) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| veeso/usem-lab-embedded-en-4k-retrain (v4k-d128) | 4.000 | 128 | 19 | MIT | Hugging Face |
| veeso/usem-lab-embedded-en-vocab-size (v8k-d64) | 8.000 | 64 | 11 | No disponible en el extracto | Hugging Face |
| Referencia C3 (veeso/usem-lab-potion-2m-embedded-en, carpeta c3-embedded-adapted) | 16.000 | No disponible | 10 | No disponible en el extracto | Hugging Face |
| BAAI/bge-base-en-v1.5 (profesor de destilacion) | No aplica | No aplica | No aplica | No disponible en el extracto | Hugging Face |

La comparación se limita al mismo protocolo experimental del autor; no se dispone de resultados de benchmarks estándar para situar estos embeddings frente a alternativas comerciales o de mayor tamaño.

## Limitaciones y advertencias

- Modelo experimental, no un release: el propio autor lo declara como estudio para la incidencia esp-agent#117 y descarta el vocabulario de 4.000 entradas.
- No supera los límites de validación de routing accuracy y acciones incorrectas fijados en el protocolo; en test comete 21 acciones incorrectas frente a 10 de la referencia C3.
- Incumple dos límites del tablero de referencia: pico de heap y latencia de búsqueda en caliente.
- Solo inglés; no se reportan capacidades multilingües.
- No es un modelo generativo: no produce texto, código ni razonamiento; su uso se restringe a representaciones vectoriales.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificación errónea de comandos cuando la similitud coseno queda cerca del umbral de 0,8.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Licencia MIT, que permite uso comercial, pero al tratarse de un experimento sin validación externa no se recomienda su uso en producción.
- Los resultados negativos están acotados al dataset veeso/usem-lab-en-splits y al protocolo del autor; no deben generalizarse a otros dominios sin reevaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veeso/usem-lab-embedded-en-4k-retrain
- Modelo base: https://huggingface.co/veeso/usem-lab-embedded-en-vocab-size/tree/b9d9351b6186e4a582987ccdb2e5b6f9d83c2967
- Referencia C3: https://huggingface.co/veeso/usem-lab-potion-2m-embedded-en/tree/24153ed1a280396342271b3163d1174b1764e4cb
- Dataset de splits: https://huggingface.co/datasets/veeso/usem-lab-en-splits/tree/fe1cb89b2a2ae34fc2c6e22122ed3fd32f2cfdcd
- Profesor de destilación: https://huggingface.co/BAAI/bge-base-en-v1.5/tree/a5beb1e3e68b9ab74eb54cfd186867f64f240e1a
- Incidencia del estudio: https://github.com/veeso/esp-agent/issues/117
