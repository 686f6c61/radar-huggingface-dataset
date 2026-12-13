# spratyey/sideeye-model

## Resumen

SideEye v1.0 es un modelo de clasificación de imágenes médicas desarrollado por el usuario spratyey, orientado a la detección de degeneración retiniana periférica (lattice y degeneraciones periféricas relacionadas) en fotografías de fondo de ojo ultra-widefield capturadas con cámaras Optos. El modelo se distribuye a través de Hugging Face con licencia Apache-2.0 y está pensado exclusivamente para uso en investigación: el autor lo declara explícitamente como no validado como dispositivo médico y fuera del entorno hospitalario y de la cámara concreta con los que se entrenó.

Técnicamente no es un modelo de lenguaje ni un transformer generativo, sino un ensemble de tres redes convolucionales ConvNeXt-Tiny (aproximadamente 28 millones de parámetros cada una) afinadas desde los pesos `timm/convnext_tiny.fb_in22k_ft_in1k`. Cada fotografía se procesa en ocho vistas (volteos, rotaciones de 10 grados y un zoom del 10 %), lo que supone 24 pasadas de red por imagen. La salida es una probabilidad calibrada mediante escalado de Platt, ajustada sobre 100 ojos de desarrollo.

Su relevancia radica en que aborda una tarea clínica concreta —la detección de degeneración periférica en imágenes ultra-widefield— con un AUC de 0,947 en un conjunto de test de 600 ojos, superando ampliamente a modelos de visión-lenguaje de frontera evaluados en las mismas imágenes (que se sitúan entre 0,53 y 0,75 sin ejemplos). Es un ejemplo de modelo pequeño, especializado y reproducible que compite con sistemas generalistas en un dominio acotado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Tiny (CNN), ensemble de 3 redes |
| Parámetros totales | 3 × ~28 millones (≈84 millones en total) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes) |
| Tipos de cuantización | no disponible; inferencia en bfloat16 (GPU) y float32 (CPU) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (carga mediante `predict.py`, no `timm.create_model`) |

## Arquitectura y entrenamiento

El modelo es un ensemble de tres redes ConvNeXt-Tiny. Dos de ellas corresponden a dos semillas de una misma receta y la tercera se entrenó añadiendo una pérdida de ranking por pares sobre la salida de degeneración. Todas parten de pesos preentrenados `timm/convnext_tiny.fb_in22k_ft_in1k` y se afinaron sobre 1.852 fotografías a resolución 512 × 648 para predecir simultáneamente los 79 hallazgos de OculoScope. El entrenamiento usó AdamW, 15 épocas, schedule coseno y aumentos de datos consistentes en volteos, rotaciones pequeñas, zoom y cambios de color.

La inferencia combina las tres redes mediante un promedio de logits sobre ocho vistas por fotografía (volteos, rotaciones de 10 grados y zoom del 10 %), y la probabilidad final se obtiene aplicando un escalado de Platt ajustado sobre 100 ojos de desarrollo. Existen dos rutas numéricas calibradas por separado: bfloat16 en GPU y float32 en CPU, con AUC de test de 0,947 y 0,946 respectivamente. Los datos provienen del split de test público de OculoScope (licencia MIT): 1.852 fotografías de entrenamiento (345 con degeneración), 100 ojos de desarrollo para calibración y 600 ojos de test (300 con degeneración, 300 sin ella), sin solapamiento de pacientes inferidos entre splits.

## Capacidades

- Clasificación binaria de probabilidad de degeneración retiniana periférica (lattice y degeneraciones relacionadas) en fotografías Optos ultra-widefield.
- Predicción simultánea de los 79 hallazgos de OculoScope durante el entrenamiento, aunque la salida publicada se centra en la degeneración periférica.
- Calibración probabilística mediante escalado de Platt, con rutas separadas para GPU (bfloat16) y CPU (float32).
- Procesamiento multi-vista (8 vistas por imagen) para robustez frente a orientación y encuadre.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No es un modelo generativo: no produce texto ni descripciones, solo una probabilidad.

## Casos de uso

- Triaje de retinopatía periférica en investigación: el modelo permite priorizar fotografías ultra-widefield con sospecha de degeneración periférica en estudios retrospectivos, gracias a su AUC de 0,947 y a su calibración probabilística.
- Selección de cohortes en estudios observacionales: con una probabilidad calibrada y ajustable mediante el cociente de odds q/(1−q), se puede reajustar la prevalencia esperada para filtrar imágenes candidatas antes de la revisión por especialistas.
- Herramienta de segunda lectura en entornos de investigación hospitalaria: integrado en un pipeline de análisis de imágenes Optos, puede señalar casos que requieran revisión oftalmológica detallada, siempre con recalibración sobre datos locales.
- Evaluación comparativa de modelos de visión en dominios médicos: sirve como referencia especializada frente a modelos de visión-lenguaje generalistas, que en las mismas imágenes obtienen AUC entre 0,53 y 0,75 sin ejemplos.
- Docencia y formación en oftalmología: permite ilustrar la detección automatizada de hallazgos periféricos y discutir sus fallos conocidos (miopía, cambios diabéticos) en sesiones formativas.
- Investigación en calibración y sesgo de modelos médicos: los análisis por subgrupo (sexo, edad, miopía) y la prueba de oclusión documentada ofrecen material para estudiar sesgos y estrategias de mitigación.
- Despliegue en hardware modesto para prototipos: con 1,3 GB de memoria y unos 7 segundos por imagen en CPU de 32 hilos, o 0,9 segundos en una RTX 4070, cabe en estaciones de trabajo sin GPU de datacenter.

## Benchmarks y rendimiento

Resultados sobre los 600 ojos de test de SideEye (300 con degeneración, 300 sin ella; intervalos bootstrap del 95 %):

| Métrica | Este modelo (3 ConvNeXt) | Modelo de referencia (añade 2 USPEC) |
|---|---|---|
| AUC | 0,947 [0,931, 0,961] | 0,953 [0,937, 0,966] |
| AUC frente a ojos normales / frente a otras enfermedades | 0,971 / 0,937 | 0,974 / 0,944 |
| AUC, degeneración sin otro hallazgo vs todos sin degeneración | 0,952 | 0,955 |
| Sensibilidad / especificidad a probabilidad 0,5 | 0,84 / 0,89 | 0,84 / 0,91 |
| Especificidad a 90 % / 95 % de sensibilidad | 0,82 / 0,76 | 0,83 / 0,77 |
| Brier score; error de calibración esperado | 0,095; 0,042 | 0,089; 0,041 |

Resultados por subgrupo (AUC; ojos con/sin degeneración entre paréntesis): mujeres 0,938 (192/154), hombres 0,955 (108/146); menores de 40 años 0,969 (94/99), de 40 a 59 años 0,952 (110/110), 60 o más 0,907 [0,862, 0,944] (96/91); ojos miopes 0,877 [0,800, 0,938] (129/20), resto 0,941 (171/280).

Comparación con modelos de visión-lenguaje en los mismos ojos: cinco de seis modelos de frontera obtienen entre 0,53 y 0,64 sin ejemplos y Gemini 4 Neon 0,753 (0,819 con 6 ejemplos); tres modelos con 30 ejemplos logran entre 0,67 y 0,71; un clasificador lineal sobre características USPEC congeladas entrenado con las mismas fotografías alcanza 0,86.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,3 GB de memoria en CPU; en GPU, suficiente para bfloat16 con las tres redes ConvNeXt-Tiny (cabe holgadamente en 8 GB).
- GPU recomendadas: cualquier GPU consumer moderna; el autor reporta 0,9 segundos por fotografía en una RTX 4070 de 8 GB (compartida con otras tareas). Para lotes grandes, A100 o H100 reducen el tiempo por imagen.
- Cabe en GPU consumer: sí, en RTX 4070 y superiores; también en GPUs de 8 GB o menos.
- Opciones de despliegue: el modelo se carga con el script `predict.py` incluido en el repositorio, no con `timm.create_model`, ya que las tres redes son ficheros separados. Requiere `torch`, `timm`, `safetensors` y `pillow`.
- Latencia y throughput: aproximadamente 7 segundos por fotografía en CPU de 32 hilos y 0,9 segundos en RTX 4070, con unos 13 segundos de arranque en GPU. Cada fotografía implica 24 pasadas de red.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | AUC en el test de SideEye | Licencia |
|---|---|---|---|---|---|
| SideEye v1.0 | Ensemble de 3 ConvNeXt-Tiny | ~84 M en total | Imagen 512 × 648, 8 vistas | 0,947 | Apache-2.0 |
| Modelo de referencia con USPEC | Ensemble que añade 2 redes USPEC | no disponible | Imagen ultra-widefield | 0,953 | no disponible (pesos no compartidos) |
| Gemini 4 Neon | Visión-lenguaje generalista | no disponible | Imagen + prompt | 0,753 (0,819 con 6 ejemplos) | propietaria |
| Clasificador lineal sobre USPEC congeladas | Clasificador lineal | no disponible | Características USPEC | 0,86 | no disponible |

## Limitaciones y advertencias

- No es un dispositivo médico: el autor lo declara de uso exclusivo en investigación y no validado fuera del hospital y la cámara Optos con los que se entrenó.
- Sesgo hacia fondos miópicos: entre ojos sin degeneración, un fondo miópico o teselado eleva la sospecha 20 puntos percentiles (IC 95 %: 14 a 27). Con umbral 0,5, 10 de los 20 ojos con miopía alta o patológica sin degeneración son falsos positivos, frente a 24 de los otros 280. La prueba de oclusión lo atribuye al centro del fondo, no a la periferia.
- Prior aprendido del dataset: el modelo puntúa más bajo los ojos con cambios diabéticos, 23 puntos percentiles menos (IC 95 %: 9 a 32), incluso entre ojos con degeneración; 5 de los 6 ojos de test con degeneración y cambios diabéticos se pierden con umbral 0,5.
- Peor rendimiento en mayores de 60 años (AUC 0,907) y en ojos miopes (AUC 0,877).
- La receta se eligió mediante validación cruzada sobre las 2.675 fotografías de OculoScope, incluyendo los ojos de test entre los folds retenidos: los resultados de test pueden ser ligeramente optimistas y los intervalos son válidos para esta receta, no para la búsqueda que la encontró.
- Los umbrales a 90 % y 95 % de sensibilidad se fijaron sobre los propios ojos de test y no están validados.
- La calibración asume que la prevalencia y el aspecto de las imágenes en el nuevo entorno son comparables; un cambio de centro, cámara o mezcla de casos exige recalibrar con datos locales mediante el factor q/(1−q).
- Las dos rutas numéricas (GPU bfloat16 y CPU float32) tienen calibraciones distintas; usar la ruta equivocada altera las probabilidades.
- Licencia Apache-2.0 permite uso comercial del código y los pesos, pero ello no exime de las responsabilidades regulatorias si se usa en contexto clínico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spratyey/sideeye-model
- Dataset SideEye: https://huggingface.co/datasets/spratyey/sideeye
- Pesos base ConvNeXt-Tiny: https://huggingface.co/timm/convnext_tiny.fb_in22k_ft_in1k
- Dataset OculoScope (split de test público, MIT): no disponible en la información proporcionada
