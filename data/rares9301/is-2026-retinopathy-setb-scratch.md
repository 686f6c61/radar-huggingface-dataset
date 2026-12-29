# rares9301/is-2026-retinopathy-setb-scratch

## Resumen

`rares9301/is-2026-retinopathy-setb-scratch` es un ensemble de clasificación de imágenes para retinopatía diabética entrenado íntegramente desde cero (sin pesos preentrenados de ImageNet, RETFound ni datos retinianos externos) sobre las 7.993 imágenes del split de entrenamiento del Dataset B. Lo publica el usuario rares9301 como variante "conservadora" de un proyecto académico de la asignatura IS 2026, cuya entrega principal es la versión con backbones preentrenados en ImageNet (`rares9301/is-2026-retinopathy-setb`, 81,08 % en test). El modelo resuelve la pregunta de hasta dónde se puede llegar en clasificación de grado de retinopatía con solo unos ocho mil ejemplos y arquitecturas convolucionales clásicas.

Técnicamente es un ensemble de ocho modelos multiclase (ResNet-50 de 23,52 M de parámetros, ResNet-34 de 21,29 M y EfficientNet-B0 de 4,01 M) más dos especialistas binarios 0-vs-2, entrenados con AdamW, cosine schedule, mixup/cutmix y RandAugment. La variante sin preentrenamiento alcanza 71,57 % de accuracy en test (999 imágenes), frente al 81,08 % de la variante preentrenada, una brecha de unos 9,5 puntos que cuantifica el valor de las representaciones preentrenadas con solo ocho mil imágenes.

Es relevante ahora como referencia reproducible de un caso negativo bien documentado: el repositorio incluye snapshot completo del proyecto, scripts, probabilidades cacheadas, análisis de bootstrap y un informe de 16 páginas, lo que permite auditar el pipeline completo. No obstante, la licencia es privada y restringida a la evaluación de la asignatura, y el modelo no es apto para uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de CNN convolucionales: ResNet-50, ResNet-34 y EfficientNet-B0 (ocho componentes multiclase + dos especialistas binarios 0-vs-2) |
| Parametros totales | 23,52 M (ResNet-50), 21,29 M (ResNet-34) y 4,01 M (EfficientNet-B0) por componente; total del ensemble no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificación de imagen; entrada 512 x 512, un ResNet-50 a 448 x 448) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de visión, sin componente de texto) |
| Licencia | other (privada, solo para corrección y revisión de la asignatura IS 2026; no para uso clínico) |
| Formato de pesos | PyTorch `.pt` (`best.pt`, `last.pt` con estado del optimizador, `ema.pt` para especialistas) |

## Arquitectura y entrenamiento

El ensemble combina backbones convolucionales estándar inicializados aleatoriamente: ResNet-50 (23,52 M), ResNet-34 (21,29 M) y EfficientNet-B0 (4,01 M). La resolución de entrada es 512 x 512, salvo un ResNet-50 entrenado a 448 x 448. El entrenamiento usa batch 32/40, optimizador AdamW, cosine schedule con warmup de 4-5 épocas, label smoothing 0,1 y class-weight power 0,35. La aumentación es agresiva: RandAugment, rotación/flip/affine, color jitter, blur, RandomErasing y mixup 0,2 / cutmix 1,0 aplicados en el 30-50 % de los batches. Los cinco primeros modelos se entrenaron 70 épocas, los tres últimos 55 y el mejor especialista 45, en tres H100 de 80 GB con tres oleadas paralelas en unos 90 minutos totales.

El pipeline posterior selecciona los pesos del ensemble por rango en validación, ajusta el umbral del especialista 0-vs-2 (que resuelve a 1,0, es decir, desactivado, porque el especialista entrenado desde cero solo alcanzó 67,2 % en el conjunto binario de validación) y ajusta el umbral de una regla paciente/ojo par a 0,40 sobre validación. En test esa regla modifica 16 imágenes: 10 corregidas, 5 empeoradas y 1 que sigue incorrecta, con un beneficio neto de +5. El intervalo de confianza bootstrap del 95 % (consciente de grupos, 5.000 remuestreos) para la accuracy final en test es 68,65 %-74,55 %.

## Capacidades

- Clasificación de imagen de fondo retiniano en grados de retinopatía diabética (tarea multiclase).
- Clasificación binaria auxiliar 0-vs-2 mediante especialistas dedicados (aunque desactivados por umbral en esta variante).
- Agregación por ensemble de ocho modelos con selección de pesos basada en rango de validación.
- Regla post-hoc de coherencia paciente/ojo par para corregir predicciones inconsistentes entre imágenes del mismo paciente.
- Salida de probabilidades cacheadas y métricas (accuracy, F1 macro, QWK, matrices de confusión) listas para análisis.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de imagen puro.

## Casos de uso

- Evaluación académica reproducible: el repositorio incluye `project/`, `code/`, `submission/` y `pipeline/`, de modo que un evaluador puede reconstruir el pipeline completo con `scripts/30_scratch_analysis.py` a partir de las probabilidades cacheadas sin necesidad de reentrenar.
- Estudio del impacto del preentrenamiento: comparar esta variante (71,57 % en test) con la versión ImageNet-pretrained (81,08 %) permite cuantificar en ~9,5 puntos el valor de los pesos preentrenados con solo 7.993 imágenes de entrenamiento.
- Línea base de referencia para clasificación de retinopatía con datos limitados: sirve como punto de partida "from scratch" frente al que medir técnicas como transfer learning desde RETFound o modelos fundacionales de retina.
- Análisis de calibración y umbrales: el pipeline incluye curvas de umbral, bootstrap y matrices de confusión que permiten estudiar el compromiso entre accuracy, F1 macro (0,499) y QWK (0,738) en un problema con clases desbalanceadas.
- Auditoría de reglas post-hoc: el caso del especialista 0-vs-2 y de la regla paciente/ojo par (umbral 0,40, +5 imágenes netas en test) es un ejemplo concreto de cómo una regla de dominio puede aportar o degradar según el umbral elegido.
- Docencia e investigación en visión médica: el snapshot completo con EDA (`image_checks.csv`), figuras y dos informes (TeX y PDF) sirve como material didáctico sobre pipelines de clasificación médica y control de fugas de datos.
- Integración como clasificador de imagen en un servicio interno: es un modelo `image-classification` de PyTorch con pesos `best.pt`/`last.pt`, aunque su licencia privada limita su despliegue a contextos de revisión de la asignatura.

## Benchmarks y rendimiento

| Variante | Validacion (1.000) | Test (999) | F1 macro | QWK |
|---|---:|---:|---:|---:|
| Ensemble de ocho modelos | 70,90 % | 71,07 % | 0,494 | 0,729 |
| + especialista 0-vs-2 | 70,90 % | 71,07 % | 0,494 | 0,729 |
| + regla paciente/ojo par | 71,60 % | 71,57 % | 0,499 | 0,738 |

| Variante | Val acc | Test acc | F1 | QWK |
|---|---:|---:|---:|---:|
| Ensemble preentrenado en ImageNet | 83,20 % | 81,08 % | 0,626 | 0,847 |
| Desde cero (este repo) | 71,60 % | 71,57 % | 0,499 | 0,738 |

El especialista 0-vs-2 entrenado desde cero solo alcanzó 67,2 % en el conjunto binario de validación, por lo que su umbral se fijó en 1,0 (desactivado) sobre validación. La regla paciente/ojo par usa umbral 0,40, también seleccionado en validación, y en test cambia 16 imágenes: 10 corregidas, 5 empeoradas y 1 que sigue incorrecta (neto +5). Intervalo de confianza bootstrap del 95 % para la accuracy final en test: 68,65 %-74,55 % (consciente de grupos, 5.000 remuestreos).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; cada componente es una CNN de 4-24 M de parámetros, por lo que el coste de inferencia por modelo es reducido, pero no se publica el consumo del ensemble completo.
- GPU de entrenamiento utilizadas: tres H100 de 80 GB, con tres oleadas paralelas y unos 90 minutos totales para las ocho corridas multiclase y dos especialistas.
- GPU recomendadas para inferencia: no disponible; por el tamaño de los backbones caben en GPUs de consumo (una RTX 4090 o incluso una GPU con 8-16 GB sería suficiente para un componente individual), pero el dato no está documentado.
- Opciones de despliegue: los pesos están en PyTorch `.pt`; no se mencionan exportaciones a ONNX, TorchScript, GGUF ni integraciones con vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.
- Reproducción: el script `scripts/30_scratch_analysis.py` requiere numpy, pandas, scikit-learn, matplotlib y seaborn, y trabaja sobre las probabilidades cacheadas (`outputs/scratch_binary/q_val_v2.npz`, `q_test_v2.npz`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rares9301/is-2026-retinopathy-setb-scratch` (este) | 4,01-23,52 M por backbone | 512 x 512 (un ResNet-50 a 448) | 71,57 % test, F1 0,499, QWK 0,738 | other (privada, evaluación docente) | Repo HF 3,2 GB, 0 descargas |
| `rares9301/is-2026-retinopathy-setb` | Mismos backbones con preentrenamiento ImageNet | 512 x 512 | 81,08 % test, F1 0,626, QWK 0,847 | other (privada) | Repo HF (entrega principal) |
| Alternativas externas (RETFound, modelos fundacionales de retina) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa relevante es con la variante preentrenada del mismo autor: misma arquitectura, mismo split y mismas reglas, con una diferencia de ~9,5 puntos de accuracy en test a favor de los pesos ImageNet. No se ha encontrado en la información disponible una comparación con otros modelos de clasificación de retinopatía.

## Limitaciones y advertencias

- Licencia privada, restringida a la corrección y revisión de la asignatura IS 2026; no está permitido el uso comercial ni, explícitamente, el uso clínico.
- Las imágenes del Dataset B no se redistribuyen en el repositorio, por lo que no se puede reproducir el entrenamiento desde cero sin acceso independiente al dataset.
- El modelo solo realiza clasificación de imagen; no procesa texto y no tiene capacidades de razonamiento, agentes ni tool calling.
- Accuracy de test 71,57 % (CI 95 %: 68,65 %-74,55 %) y F1 macro 0,499 indican un rendimiento limitado en clases minoritarias, con alto riesgo de error en grados poco representados.
- La brecha de ~9,5 puntos respecto a la variante preentrenada muestra que sin pesos externos el modelo tiene capacidad generalizadora reducida con solo 7.993 imágenes de entrenamiento.
- El especialista 0-vs-2 quedó desactivado (umbral 1,0) por su bajo rendimiento (67,2 % en validación binaria); la regla paciente/ojo par se ajustó a un umbral de 0,40 y su efecto en test es marginal (+5 imágenes netas sobre 999).
- No se ha publicado información sobre sesgos demográficos, calibración por subgrupos ni comportamiento en poblaciones distintas de la del Dataset B.
- Los resultados se han medido sobre un único conjunto de test de 999 imágenes; no hay evidencia de robustez fuera de esa partición.
- No es un dispositivo médico ni sustituye la evaluación de un oftalmólogo.

## Enlaces

- Hugging Face: https://huggingface.co/rares9301/is-2026-retinopathy-setb-scratch
- Variante preentrenada en ImageNet (entrega principal): https://huggingface.co/rares9301/is-2026-retinopathy-setb
- Resultado de búsqueda web no relacionado (previsión meteorológica de Serris, Météo-France): https://meteofrance.com/previsions-meteo-france/serris/77700
- No se han encontrado papers, blogs, repositorios de código adicionales ni demos en la búsqueda web proporcionada.
