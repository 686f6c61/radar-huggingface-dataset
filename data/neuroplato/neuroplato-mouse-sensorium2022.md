# NeuroPlato/neuroplato-mouse-sensorium2022

## Resumen

NeuroPlato mouse sensorium2022 es un modelo de decodificación cerebral especializado en identificar la imagen o el segmento de vídeo que está viendo un ratón a partir de registros de su sistema visual. Lo desarrolla el proyecto NeuroPlato y se distribuye como un ajuste fino completo de NeuroPlato/neuroplato-base, entrenado sobre datos de calcium imaging y de electrofisiología (Neuropixels).

El modelo resuelve un problema clásico de neurociencia computacional: dado un conjunto de respuestas neuronales registradas en corteza visual (o en corteza y tálamo), recuperar el estímulo visual presentado entre un conjunto de candidatos. En el conjunto de test de Sensorium 2022 alcanza un 97,0 % de Top-1 promediando repeticiones (y un 67,4 % en un único ensayo) para una tarea de 1 entre 100 imágenes, frente a un 1 % de azar.

Su relevancia actual radica en que es uno de los cinco decodificadores de ratón publicados junto al artículo arXiv 2612.24909, con evaluaciones sobre ratones no vistos durante el preentrenamiento conjunto y sobre conjuntos de datos completamente nuevos, lo que permite evaluar la transferencia de representaciones neuronales entre individuos y modalidades de registro. El repositorio ocupa 11,4 GB y se distribuye en formato safetensors con la librería neuroplato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de decodificación neuronal ajustado desde NeuroPlato/neuroplato-base; la model card no detalla la arquitectura interna) |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; no debe inferirse del tamaño del repo de 11,4 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo no lingüístico; procesa señales neuronales) |
| Licencia | MITNC-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni del ajuste fino: no se indica si se trata de un transformer, de un modelo híbrido o de otra familia, ni el número de capas, dimensiones o parámetros. Lo que sí se documenta es el procedimiento de entrenamiento: todos los modelos del repositorio son ajustes finos completos (*fully fine-tuned*) de NeuroPlato/neuroplato-base, realizados en dos regímenes distintos.

El primer régimen cubre tres modelos ajustados sobre un ratón individual que el preentrenamiento conjunto había dejado fuera: Sens22 (calcium imaging; ratón 23964 con 8.098 neuronas; 2.793 imágenes de entrenamiento), Du25 (calcium imaging; ratón FX20 con 2.746 neuronas; 33.097 imágenes de entrenamiento) y MTSD (Neuropixels; un ratón con 16 registros en dos áreas visuales a lo largo de ocho días; 1.760 imágenes por registro). El segundo régimen cubre dos modelos ajustados sobre conjuntos de datos que no forman parte del preentrenamiento conjunto: AllenVC (Neuropixels, 24 ratones, una sesión por ratón, con seis modelos fold0 a fold5 para que cada una de las 118 imágenes se evalúe una vez) y Sens23 (calcium imaging, 8 ratones). No se especifican en la información disponible el número de tokens ni la composición del dataset de preentrenamiento, ni si hubo RLHF o DPO (procedimientos no aplicables a este tipo de modelo).

## Capacidades

- Decodificación de imagen a partir de actividad de corteza visual de ratón registrada con calcium imaging (dos fotones) y con electrofisiología (Neuropixels).
- Decodificación de estímulos a partir de registros combinados de corteza visual y tálamo (conjunto Allen Visual Coding Neuropixels).
- Identificación de segmentos de vídeo a partir de actividad de corteza visual (Sensorium 2023, tarea de 1 entre 48 y 312 candidatos).
- Recuperación Top-1 y Top-5 sobre conjuntos de candidatos, tanto promediando repeticiones del mismo estímulo como en un único ensayo.
- Generalización a ratones no vistos durante el preentrenamiento conjunto (Sens22, Du25, MTSD) y a conjuntos de datos nuevos (AllenVC, Sens23).
- Extracción de características (pipeline declarado: feature-extraction) mediante la librería neuroplato.
- No dispone de capacidades lingüísticas, de generación de texto, de visión artificial clásica ni de tool calling: no es un modelo de lenguaje ni un modelo multimodal de propósito general.

## Casos de uso

- Análisis de experimentos de dos fotones en corteza visual: el modelo permite, a partir de la matriz de fluorescencia de un ratón entrenado, recuperar qué imagen de un conjunto de 100 o 500 candidatos se presentó, con un 97,0 % y un 92,8 % de Top-1 promediando repeticiones en Sens22 y Du25 respectivamente.
- Evaluación de la fidelidad de preparaciones experimentales: comparar el Top-1 en un único ensayo (67,4 % en Sens22 y 61,9 % en Du25) frente al promedio de repeticiones da una medida directa de la relación señal-ruido del registro y de la estabilidad de las neuronas registradas.
- Decodificación en tiempo real con Neuropixels: el modelo MTSD, entrenado con 1.760 imágenes por registro en 16 grabaciones de un ratón, alcanza un 66,9 % de Top-1 promediando repeticiones (94,1 % Top-5), lo que lo hace utilizable en paradigmas de registro agudo en dos áreas visuales.
- Estudios comparativos corteza-tálamo: el modelo AllenVC permite identificar escenas naturales (1 entre 19 y 20) a partir de registros simultáneos de corteza visual y tálamo en 24 ratones, con seis modelos por pliegue de imagen para cubrir las 118 imágenes.
- Análisis de vídeo en neurociencia visual: el modelo Sens23 identifica segmentos de vídeo entre 48 y 312 candidatos (41,7 % Top-1 promediando repeticiones, 34,2 % en un único ensayo en la media de ocho ratones), útil para experimentos con estímulos dinámicos.
- Validación de modelos de codificación neuronal: usar el decodificador como referencia para comprobar si un modelo generativo de respuestas neuronales conserva información suficiente para invertir el estímulo, comparando su Top-1 con el de estos modelos ajustados.
- Selección y control de calidad de unidades neuronales: al ser un ajuste fino completo sobre neuronas concretas, permite analizar qué poblaciones contribuyen a la identificación correcta y detectar sesiones con deriva de registro.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados de forma independiente). Todas las métricas son accuracy Top-1 en tareas de identificación de estímulo; la columna "Repeticiones promediadas" agrupa las repeticiones de cada imagen de test y "Único ensayo" usa una sola presentación.

| Tarea | Dataset (split test) | Ratón / condiciones | Repeticiones promediadas | Único ensayo | Azar |
|---|---|---|---|---|---|
| Imagen (1 de 100) | Sensorium 2022 | Ratón no visto, 8.098 neuronas, calcium imaging | 97,0 % (Top-5: 100,0 %) | 67,4 % | 1 % |
| Imagen (1 de 500) | Du et al. 2025 | Ratón no visto FX20, 2.746 neuronas, calcium imaging | 92,8 % (Top-5: 99,2 %) | 61,9 % | 0,2 % |
| Imagen (1 de 100) | MTSD | Ratón no visto, 16 registros, Neuropixels | 66,9 % (Top-5: 94,1 %) | 21,1 % | 1 % |
| Imagen (1 de 19-20) | Allen Visual Coding Neuropixels, escenas naturales | 24 ratones, media de 24 sesiones y 6 pliegues de imagen | 52,9 % (Top-5: 90,4 %) | 27,7 % | no disponible |
| Segmento de vídeo (1 de 48-312) | Sensorium 2023 | Media de 8 ratones | 41,7 % (Top-5: 78,9 %) | 34,2 % | no disponible |

No se han publicado en la información disponible resultados comparativos con otros modelos en los mismos conjuntos.

## Requisitos de hardware

- VRAM para inferencia: no disponible. La información proporcionada no da el número de parámetros ni permite inferirlo del tamaño del repositorio (11,4 GB, que incluye los cinco modelos y sus ficheros auxiliares). Cualquier estimación de VRAM sería especulativa.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible por la misma razón; el repositorio agrupa varios modelos, por lo que el peso en memoria de un ajuste fino concreto (por ejemplo Sens22 o MTSD) será inferior al del conjunto del repositorio.
- Opciones de despliegue: la model card declara la librería `neuroplato` y pesos en safetensors, con pipeline de extracción de características. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- El modelo consume tensores de actividad neuronal como entrada, no texto ni imágenes, por lo que el cuello de botella práctico suele ser la carga y el preprocesado del registro (por ejemplo, 8.098 neuronas por ensayo en Sens22) más que la GPU.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Los decodificadores de este repositorio se comparan entre sí en la model card, pero no con alternativas externas de la misma categoría.

| Modelo | Señal | Tarea | Top-1 (repeticiones) | Top-1 (único ensayo) | Licencia |
|---|---|---|---|---|---|
| Sens22 | Calcium imaging | Imagen, 1 de 100 | 97,0 % | 67,4 % | MITNC-1.0 |
| Du25 | Calcium imaging | Imagen, 1 de 500 | 92,8 % | 61,9 % | MITNC-1.0 |
| MTSD | Neuropixels | Imagen, 1 de 100 | 66,9 % | 21,1 % | MITNC-1.0 |
| AllenVC | Neuropixels | Imagen, 1 de 19-20 | 52,9 % | 27,7 % | MITNC-1.0 |
| Sens23 | Calcium imaging | Vídeo, 1 de 48-312 | 41,7 % | 34,2 % | MITNC-1.0 |
| Modelos alternativos externos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de los benchmarks están declarados por el autor y marcados como no verificados de forma independiente en el model-index.
- Cada carpeta del repositorio corresponde a un ajuste fino sobre datos muy concretos (un ratón, unos días de registro, un número determinado de neuronas); el uso fuera de esas condiciones no está documentado y no cabe esperar el mismo rendimiento.
- La caída entre repeticiones promediadas y único ensayo es pronunciada (por ejemplo, de 97,0 % a 67,4 % en Sens22 y de 66,9 % a 21,1 % en MTSD), lo que indica que el rendimiento depende críticamente de disponer de varias presentaciones del mismo estímulo.
- El número de neuronas registradas varía enormemente entre modelos (de 2.746 a 8.098 en calcium imaging), y la compatibilidad de la entrada entre modelos no está detallada en la información disponible.
- La licencia MITNC-1.0 está etiquetada como "other" en Hugging Face y no se describe en la información proporcionada; hay que revisar el fichero LICENSE antes de cualquier uso comercial o de redistribución.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas, dado que el modelo no procesa lenguaje.
- No hay información sobre la arquitectura interna, lo que dificulta auditar el modelo o adaptarlo a otros fines distintos de la extracción de características y la decodificación.
- El estado de mantenimiento es incierto: el modelo se actualizó el 31 de diciembre de 2026 y cuenta con 185 descargas y 1 like en el momento de redactar esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeuroPlato/neuroplato-mouse-sensorium2022
- Modelo base: https://huggingface.co/NeuroPlato/neuroplato-base
- Artículo (arXiv 2612.24909): https://arxiv.org/abs/2612.24909
- Página del proyecto: https://neuroplato.github.io
- Repositorio de código: https://github.com/NeuroPlato/NeuroPlato
- Licencia: https://huggingface.co/NeuroPlato/neuroplato-mouse-finetuned/blob/main/LICENSE
- Referencia adicional citada en las etiquetas (arXiv 2206.08666): https://arxiv.org/abs/2206.08666
