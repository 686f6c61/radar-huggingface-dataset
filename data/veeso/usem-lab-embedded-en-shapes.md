# veeso/usem-lab-embedded-en-shapes

## Resumen

µSEM Lab embedded en shapes es un artefacto de investigación publicado por el desarrollador veeso dentro del estudio µSEM Lab (issue `veeso/esp-agent#87`), no un modelo destinado a producción. Se trata de un conjunto de embeddings estáticos de tipo model2vec, es decir, tablas de vectores por token sin transformer ni mecanismo de atención, pensadas para ejecutarse en un dispositivo embebido con presupuestos de memoria muy ajustados (500 KB y 1 MB). El modelo deriva de `veeso/usem-lab-embedded-en-vocab-size` mediante destilación de un teacher (`BAAI/bge-base-en-v1.5`) y entrenamiento con `MultipleNegativesRankingLoss`.

El objetivo concreto es responder qué combinación de anchura (dimensión del vector) y tamaño de vocabulario ofrece el mejor compromiso calidad/recursos en INT8 por fila para dos presupuestos de almacenamiento. Se exploran cuatro formas: 16.000×32 y 8.000×64 para el presupuesto de 500 KB, y 16.000×64 y 8.000×128 para el de 1 MB. El veredicto del autor selecciona 8.000×64 para 500 KB y 16.000×64 para 1 MB, con reservas explícitas sobre el rendimiento en test.

Es relevante ahora porque documenta con rigor metodológico (límites fijados antes de ver resultados, validación y test separados, reproducibilidad byte a byte) el proceso de compresión extrema de embeddings para agentes en hardware restringido, un nicho poco cubierto por los modelos convencionales. No obstante, su ámbito es el inglés y su tarea objetivo es el enrutamiento de comandos, no la generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estáticos (model2vec), sin transformer ni atención |
| Parametros totales | Tabla de embeddings; 8.000×64 o 16.000×64 según variante (no son parámetros de red neuronal en sentido estricto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de embeddings por token, sin ventana de contexto definida) |
| Tipos de cuantizacion | F32 e INT8 por fila (exportaciones separadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería model2vec); tamaño del repo 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es de embeddings estáticos: cada token del vocabulario tiene asociado un vector fijo y la representación de una secuencia se obtiene por agregación de esos vectores, sin capas de atención ni cómputo dependiente del contexto. Esto permite inferencia en CPU con huella de memoria mínima, apta para dispositivos embebidos. Las formas entrenadas son 16.000×32 (inicializada por PCA o por columnas destiladas del teacher), 8.000×64 (copiada de `v8k-f32`), 16.000×64 (copiada de `v16k-f32`) y 8.000×128 (columnas copiadas más columnas destiladas del teacher).

El entrenamiento usa `MultipleNegativesRankingLoss` con comandos negativos como hard negatives (variante triplet), learning rate 0,2, 3 épocas, batch 2.048, semilla 42 y ejecución en CPU. El teacher es `BAAI/bge-base-en-v1.5`, del que se destilan columnas adicionales con ponderación PCA y SIF, escaladas a la norma media de las filas copiadas y con filas a cero para los tokens especiales. El dataset de splits es `veeso/usem-lab-en-splits` y solo se lee el split de entrenamiento. El empaquetado lo realiza `esp-agent-pack`. El autor verificó la reproducibilidad: una segunda ejecución de `shapes-build` reprodujo los 20 ficheros `model.safetensors` byte a byte.

## Capacidades

- Generación de embeddings estáticos para búsqueda y recuperación (retrieval) sobre texto en inglés.
- Enrutamiento de comandos y acciones (routing) en el contexto del agente esp-agent.
- Similitud semántica por producto escalar o coseno entre representaciones agregadas.
- Ejecución en CPU y en hardware embebido con presupuestos de memoria de 500 KB o 1 MB.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni function calling en el sentido de los LLM generativos.
- No soporta agentes multi-step reasoning por sí mismo; se usa como componente de recuperación dentro de un pipeline mayor.
- Capacidades multilingües: únicamente inglés.

## Casos de uso

- Enrutamiento de comandos en un agente embebido: el modelo clasifica la intención del usuario comparando el embedding de la consulta con los de un conjunto de comandos predefinidos, gracias a su tabla compacta y a la inferencia sin transformer.
- Búsqueda semántica en dispositivos con memoria limitada: permite recuperar fragmentos relevantes en microcontroladores o sistemas con menos de 1 MB de presupuesto para el índice, donde un modelo transformer no cabría.
- Clasificación de intenciones en asistentes de voz offline: al no requerir GPU ni conexión, se integra en firmware para decidir la acción a ejecutar a partir de una transcripción en inglés.
- Filtrado y deduplicación de textos en pipelines de datos: sus embeddings permiten agrupar documentos similares en entornos con recursos escasos.
- Componente de recuperación en sistemas RAG de borde: actúa como primer nivel de recuperación antes de un modelo mayor, reduciendo el coste computacional en el dispositivo.
- Estudio comparativo de compromisos anchura/vocabulario: sirve como referencia metodológica y artefacto reproducible para investigar compresión de embeddings, no como modelo de producción.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la validación frente al control C3 (modelo `usem-lab-potion-2m-embedded-en`, F32), no a benchmarks estándar como MMLU o HumanEval, que no se han publicado. Se recogen las filas con resultados completos en la información proporcionada:

| Carpeta | Routing | Acciones erróneas | Hit@3 | Hit@3 general | Δ routing (pts) | Δ Hit@3 (pts) |
|---|---:|---:|---:|---:|---:|---:|
| C3 (control) | 19,12% | 10 | 62,95% | 58,24% | — | — |
| v16k-d32-pca-start-f32 | 13,96% | 11 | 40,29% | 43,96% | -5,16 | -22,66 |
| v16k-d32-pca-start-int8-row | 13,77% | 10 | 40,29% | 43,96% | -5,35 | -22,66 |

El resto de candidatos (v8k-d64, v16k-d64, v8k-d128 y las variantes teacher) no aparecen con resultados completos en la información disponible. El autor indica que la forma 8.000×128 obtuvo 68,71% Hit@3 en validación (entrenada) pero incumplió dos límites de placa: latencia de búsqueda en caliente y heap máximo. La forma 16.000×64 empaquetada ocupa 1.336.616 bytes, por encima del techo de 1.000.000 bytes para release.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU y no requiere GPU.
- Memoria: el artefacto de 8.000×64 empaquetado ocupa 666.244 bytes; el de 16.000×64, 1.336.616 bytes. El presupuesto de heap en placa es un límite explícito del estudio (1.024 bytes adicionales como máximo respecto a la primera ejecución de referencia).
- GPU recomendadas: ninguna; el diseño apunta a dispositivos embebidos y CPU.
- Cabe en GPU de consumo: sí, con holgura absoluta, aunque no es su entorno objetivo.
- Opciones de despliegue: librería model2vec; el empaquetado específico lo realiza `esp-agent-pack` de esp-agent. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a embeddings estáticos.
- Latencia y throughput: el estudio mide latencia media de búsqueda en caliente y de turno en caliente, con un límite de 1,25× respecto a la referencia; no se publican valores absolutos en la información disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros / tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| veeso/usem-lab-embedded-en-shapes | Embeddings estáticos model2vec | Tabla 8.000×64 o 16.000×64 | No disponible | MIT | Hugging Face |
| veeso/usem-lab-embedded-en-vocab-size (base) | Embeddings estáticos model2vec | No disponible | No disponible | No disponible | Hugging Face |
| veeso/usem-lab-potion-2m-embedded-en (control C3) | Embeddings estáticos model2vec | No disponible | No disponible | No disponible | Hugging Face |
| BAAI/bge-base-en-v1.5 (teacher) | Transformer de embeddings | ~109 M (no confirmado en la información) | No disponible | No disponible | Hugging Face |

La comparación se limita al ecosistema del propio estudio; no se dispone de datos de benchmarks homogéneos frente a alternativas externas.

## Limitaciones y advertencias

- No es un release: el autor lo describe explícitamente como un estudio, con preguntas de release abiertas (issue #89).
- Rendimiento en test inferior al control: 11 acciones erróneas frente a 10 de C3 para la forma de 500 KB, brecha que el autor deja abierta.
- La forma 16.000×32 queda bloqueada: ninguno de sus cuatro candidatos supera la validación (el mejor falla routing y Hit@3).
- La forma 8.000×128 obtiene el mejor Hit@3 en validación pero incumple límites de placa (latencia en caliente y heap máximo).
- Solo inglés; no apta para otros idiomas sin reentrenamiento.
- Sin contexto: al ser embeddings estáticos, no modela dependencias de largo alcance ni desambiguación contextual fina.
- Riesgo de errores de enrutamiento en comandos ambiguos o fuera de distribución; el propio estudio cuantifica acciones erróneas.
- Licencia MIT, que permite uso comercial, pero el estado de investigación y la falta de validación en producción desaconsejan su despliegue directo.
- El tamaño empaquetado de 16.000×64 supera el techo de 1.000.000 bytes fijado para release.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veeso/usem-lab-embedded-en-shapes
- Modelo base: https://huggingface.co/veeso/usem-lab-embedded-en-vocab-size
- Control C3: https://huggingface.co/veeso/usem-lab-potion-2m-embedded-en
- Dataset de splits: https://huggingface.co/datasets/veeso/usem-lab-en-splits
- Teacher: https://huggingface.co/BAAI/bge-base-en-v1.5
- Issue del estudio: https://github.com/veeso/esp-agent/issues/87
