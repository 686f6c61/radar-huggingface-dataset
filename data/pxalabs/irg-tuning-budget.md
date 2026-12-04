# PxALabs/irg-tuning-budget

## Resumen

`PxALabs/irg-tuning-budget` es un artefacto de investigacion publicado por PxALabs dentro del proyecto *Interpretable Regulatory Genomics*. No es un modelo de lenguaje ni un modelo generativo: es un conjunto de pesos y tablas de resultados de un experimento de ajuste de hiperparametros (W2.4) sobre clasificacion binaria de ventanas genomicas de 1.000 pb en GRCh38. La tarea consiste en distinguir elementos reguladores candidatos de ENCODE SCREEN v4 (PLS, pELS, dELS) frente a ventanas negativas emparejadas por contenido GC, en un unico biosample (GM12878, linea celular linfoblastoide).

El repositorio contiene los mejores modelos por familia encontrados en una busqueda aleatoria de hiperparametros con presupuestos crecientes (N = 1, 2, 4, ..., 64 ensayos): un XGBoost sobre frecuencias de 6-meros, una CNN convolucional (`cnn_conv`) y una CNN con autoatencion (`cnn_attn`). El objetivo del experimento era comprobar si la ventaja de las CNN sobre el baseline de 6-meros se mantiene cuando ambas familias reciben el mismo esfuerzo de ajuste.

El resultado registrado es H0: la diferencia CNN menos XGBoost en el conjunto de test emparejado por GC+CpG no se reduce a cero con el presupuesto, sino que crece, y su intervalo del 95 % excluye el cero por el lado positivo en ambas familias CNN. Esta etiquetado como `negative-result` porque la hipotesis alternativa (H1, desaparicion de la ventaja con ajuste igualado) no se sostiene. Es material de reproduccion y de baseline para experimentos posteriores, no un componente desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tres familias: XGBoost sobre frecuencias de 6-meros; CNN convolucional (`cnn_conv`); CNN convolucional con autoatencion (`cnn_attn`) |
| Parametros totales | no disponible (los `state_dict` de PyTorch y el booster UBJSON no publican recuento en la model card) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica; entrada de 1.000 pb (ventanas GRCh38 de 1.000 pares de bases) |
| Tipos de cuantizacion | no disponible; pesos en `state_dict` PyTorch (fp32 por defecto) y booster XGBoost en UBJSON |
| Idiomas soportados | no aplica (datos genomicos, no texto) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch `state_dict`) para las CNN; `.ubj` (UBJSON) para XGBoost; JSON con indices de ensayo e hiperparametros |

## Arquitectura y entrenamiento

La familia XGBoost opera sobre caracteristicas de frecuencia de 6-meros, con un maximo de 1.500 arboles, paciencia de 40 y `max_bin` de 128. Las dos familias CNN consumen la secuencia en one-hot y se entrenan hasta un maximo de 12 epocas con paciencia de parada temprana de 3, promediando predicciones sobre ambas hebras. `cnn_attn` anade autoatencion sobre la representacion convolucional. Cada ensayo de la busqueda aleatoria corresponde a una unica semilla de entrenamiento.

Los datos provienen del dataset `PxALabs/encode-regulatory-elements` (cCREs de ENCODE SCREEN v4 frente a negativos emparejados por GC, ventanas de 1.000 pb, GRCh38). La particion es por cromosoma: entrenamiento en chr1-14, X e Y; validacion en chr15-18; test en chr19-22. Para GM12878 el reparto es de 91.717 ventanas de entrenamiento, 20.528 de validacion y 16.600 de test. La seleccion de ensayos usa exclusivamente AUROC de validacion; los cromosomas de test se puntuan despues de la busqueda y solo entran en las diferencias reportadas los ensayos seleccionados por validacion. La metrica primaria es AUROC en el test emparejado por GC+CpG, con intervalos bootstrap de 500 replicas sobre ventanas de test y curvas de presupuesto que remuestrean 2.000 ordenes de busqueda por familia. El entorno de ejecucion fue Kaggle sobre Tesla T4, con torch 2.11.0+cu130 y xgboost 3.4.1.

## Capacidades

- Clasificacion binaria de ventanas genomicas de 1.000 pb como similares a cCRE o no, en el biosample GM12878.
- Extraccion de senal predictiva a partir de secuencia one-hot (CNN) o de frecuencias de 6-meros (XGBoost).
- Modelado de dependencias locales mediante convoluciones y, en `cnn_attn`, mediante autoatencion sobre la representacion convolucional.
- Predicciones promediadas sobre ambas hebras del ADN.
- Reproduccion completa del experimento: pesos, hiperparametros por ensayo, tablas de resultados por ensayo, curvas de presupuesto y de diferencias, y checksums SHA-256.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, generacion de texto, vision ni audio.
- No tiene capacidades multilingues: no procesa lenguaje natural.

## Casos de uso

- Reproduccion del experimento W2.4: cargar `results/trials.csv`, `budget_curves.csv` y `gap_curves.csv` y verificar con `MANIFEST.sha256` que las tablas publicadas coinciden con los pesos, para auditar el resultado H0.
- Baseline en experimentos posteriores del proyecto: usar `gm12878_xgb_k6_best.ubj` como referencia de 6-meros frente a nuevas arquitecturas en el mismo split cromosomico.
- Estudio metodologico sobre presupuesto de ajuste: las curvas de presupuesto permiten analizar como escala la AUROC esperada con N ensayos en cada familia, util para dimensionar busquedas de hiperparametros en genomics.
- Analisis de la diferencia entre familias: `final_gap.csv` y `gap_curves.csv` sirven para discutir si las CNN mantienen ventaja bajo ajuste igualado, con intervalos bootstrap explicitos.
- Docencia y formacion en evaluacion rigurosa: el repositorio ejemplifica particion por cromosoma, emparejamiento por GC+CpG, regla precomprometida y reporte de resultado negativo.
- Punto de partida para transferencia a otros biosamples: los hiperparametros seleccionados (JSON por modelo) pueden reutilizarse como configuracion inicial en busquedas sobre otras lineas celulares, siempre reentrenando.
- Referencia para comparaciones de interpretabilidad: al haber tres familias con seleccion por validacion, sirve para contrastar metodos de atribucion de importancia sobre secuencia frente a 6-meros.

## Benchmarks y rendimiento

La model card incluye la tabla de diferencias en N_MAX (`final_gap.csv`), pero el contenido citado se interrumpe antes de los valores numericos, por lo que no se dispone de las cifras concretas de AUROC ni de los intervalos. No se han publicado en la informacion disponible los valores numericos de AUROC de validacion y test por familia, ni comparaciones con MMLU, HumanEval, GSM8K u otros benchmarks, que por otra parte no aplican a este tipo de modelo.

| CNN family | N_MAX | CNN val AUROC | XGB val AUROC | CNN matched-test AUROC | XGB matched-test AUROC | gap (matched) | 95% CI | gap (full test) | 95% CI (full) |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| `cnn_conv` | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| `cnn_attn` | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Resultado cualitativo registrado en `protocol.json`: H0, con intervalo del 95 % que excluye el cero por el lado positivo en ambas familias CNN; la diferencia crece con el presupuesto. `cnn_attn` se interrumpio tras 36 de los 64 ensayos previstos.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; por el tipo de modelo (CNN sobre ventanas de 1.000 pb y XGBoost de hasta 1.500 arboles) el entrenamiento cabe holgadamente en una GPU de consumo, y la inferencia puede ejecutarse en CPU.
- GPU empleada en el experimento: Tesla T4 (16 GB), en Kaggle.
- GPU recomendadas: cualquier GPU con al menos 16 GB para replicar el entrenamiento (T4, RTX 4090, A100, H100); para inferencia, CPU es suficiente.
- Cabe en GPU de consumo: si; el entorno original ya es una GPU de gama media de centro de datos.
- Opciones de despliegue: PyTorch para los `state_dict` de las CNN; xgboost (con soporte UBJSON) para el booster; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `PxALabs/irg-tuning-budget` (este) | XGBoost 6-meros + CNN + CNN con atencion | no disponible | ventanas de 1.000 pb | MIT | Hugging Face, 0 descargas |
| Baseline XGBoost 6-meros del proyecto | XGBoost sobre frecuencias de 6-meros | no disponible | ventanas de 1.000 pb | MIT (mismo proyecto) | incluido en este repositorio |
| `cnn_conv` / `cnn_attn` del proyecto | CNN y CNN con autoatencion | no disponible | ventanas de 1.000 pb | MIT (mismo proyecto) | incluido en este repositorio |
| Otros modelos genomicos de la literatura (p. ej. Enformer, Basenji) | CNN de secuencia a senal | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible |

No se dispone de comparaciones con modelos externos en la informacion proporcionada; las alternativas listadas son las propias familias internas del experimento, que es precisamente lo que W2.4 compara.

## Limitaciones y advertencias

- Resultado negativo: la hipotesis H1 (desaparicion de la ventaja CNN con ajuste igualado) no se sostiene; el resultado registrado es H0. No debe citarse como evidencia de que las CNN son generalmente superiores a los modelos de k-meros.
- Un unico biosample (GM12878); nada de lo reportado se extrapola a otras lineas celulares.
- Una sola semilla de entrenamiento por ensayo y una unica particion cromosomica; la variabilidad entre semillas no esta cuantificada.
- Busqueda interrumpida en `cnn_attn` (36 de 64 ensayos), lo que limita la comparacion de esa familia en presupuestos altos.
- Los negativos estan emparejados por GC y CpG y la tarea es un benchmark construido; la AUROC en test emparejado no representa el rendimiento sobre ventanas genomicas arbitrarias.
- No es apto para uso clinico, diagnostico ni ninguna decision: clasifica ventanas como similares a cCRE, no predice efectos de variantes ni riesgo de enfermedad.
- Riesgo de alucinacion: no aplica en el sentido de modelos generativos, pero si existe riesgo de sobreinterpretacion de las AUROC como evidencia biologica; los propios autores lo advierten.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero el caracter de artefacto de investigacion desaconseja cualquier uso en produccion.
- Sesgos conocidos: no documentados en la informacion disponible; cabe esperar sesgos derivados de la composicion del dataset ENCODE y de la linea celular GM12878.
- Limitaciones de idioma: no aplica, el modelo no procesa texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PxALabs/irg-tuning-budget
- Dataset: https://huggingface.co/datasets/PxALabs/encode-regulatory-elements
- Repositorio del proyecto: https://github.com/PxA-Labs/interpretable-regulatory-genomics
- ENCODE SCREEN v4: no disponible en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
