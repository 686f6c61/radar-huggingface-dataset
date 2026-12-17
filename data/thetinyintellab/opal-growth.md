# TheTinyIntelLab/opal-growth

## Resumen

Opal Growth es un conjunto de seis checkpoints de inferencia (seleccionados en validación, fold-0) publicados por TheTinyIntelLab para predecir respuestas de crecimiento en experimentos de doble CRISPRi a nivel de ensayo local. Cada checkpoint estima la media de dos mediciones de gamma específicas de infección para un par de genes soportados dentro de su contexto de ensayo registrado, combinando una referencia calibrada de efecto principal con un residuo de par aprendido y simétrico.

No es un modelo de lenguaje: se trata de un modelo numérico de respuesta a perturbaciones (perturbation-response) orientado a investigación biológica. La arquitectura descrita en la model card indica que el histórico "rank 8" corresponde a la anchura de factores, con rango algebraico como máximo de 16. El repositorio no incluye pesos en formato estándar de transformers: los checkpoints usan cargadores personalizados de Opal v1.0.3 y requieren Python 3.11-3.14 con Torch 2.9.1.

Su relevancia actual es metodológica: documenta de forma explícita los criterios de promoción fallidos (Jurkat no alcanza el 5% de mejora exigido) y el fracaso de la transferencia externa, lo que lo convierte en un caso de estudio sobre evaluación rigurosa y trazabilidad de procedencia en modelos de biología computacional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de factores con referencia calibrada de efecto principal más residuo de par simétrico aprendido (anchura de factores 8, rango algebraico máximo 16); cargadores personalizados de Opal v1.0.3, no compatible con `transformers.AutoModel` |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo numérico, no de secuencia); contexto de ensayo registrado por checkpoint |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo numérico de biología) |
| Licencia | opal-mixed-source-terms (términos mixtos de fuentes; ver LICENSE.md) |
| Formato de pesos | Checkpoints propios de Opal con cargadores personalizados; arrays de singles medidos y soporte adjuntos |

Tareas y cobertura de genes por checkpoint:

| Tarea | Contexto requerido | Genes soportados |
|---|---|---:|
| `horlbeck_K562` | `K562` | 427 |
| `horlbeck_Jurkat` | `Jurkat` | 427 |
| `environment1` | `K562_environment1` | 313 |
| `environment2` | `K562_environment2` | 313 |
| `parp2022` | `K562_parp2022` | 539 |
| `parp2023` | `K562_parp2023` | 537 |

## Arquitectura y entrenamiento

La model card describe un esquema de predicción en dos componentes: una referencia calibrada de efecto principal (single/main-effect) que se combina con un residuo de par aprendido y simétrico. El "rank 8" histórico se refiere a la anchura de factores, con rango algebraico acotado a 16 como máximo. Cada checkpoint predice la media de dos mediciones de gamma específicas de infección para un par de genes dentro de su contexto de ensayo registrado.

El procedimiento de entrenamiento reportado utiliza 16.000 etiquetas de pares para entrenamiento y 4.000 para validación por procedimiento, con resultados agregados de cinco folds. Los datos provienen de Horlbeck 2018 (GSE116198), cohortes ambientales (GSE312636) y cohortes PARPi (GSE284018). La cobertura es del 100% en las poblaciones registradas entre genes con soporte en entrenamiento. El soporte exige al menos dos parejas TRAIN distintas; los genes desconocidos o no soportados, los auto-pares, los nombres mal formados y los desajustes de contexto producen abstenciones explícitas. No se menciona RLHF, DPO ni entrenamiento por preferencias, al no tratarse de un modelo generativo de lenguaje.

## Capacidades

- Predicción de respuesta de crecimiento (gamma) para pares de genes bajo doble CRISPRi, en el ámbito local de un ensayo concreto.
- Predicción simétrica: el par (A, B) y el par (B, A) producen la misma salida, verificada en el ejemplo de humo incluido.
- Abstenciones explícitas ante genes desconocidos o no soportados, auto-pares, nombres mal formados y contextos no coincidentes.
- Uso de singles medidos almacenados y arrays de soporte adjuntos a cada checkpoint; las consultas no pueden sustituir esos singles.
- Verificación de integridad mediante hash del manifiesto original y comprobación de ficheros (`verify_files.py`).
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: es un modelo numérico de dominio biológico.
- No dispone de intervalos de predicción calibrados por consulta.

## Casos de uso

- Priorización de pares genéticos en cribados de doble CRISPRi: dado un contexto de ensayo registrado (por ejemplo `K562_parp2022`), el modelo estima el crecimiento esperado para pares de genes soportados y permite ordenar candidatos antes de validación experimental, con la ventaja de que las abstenciones evitan extrapolaciones fuera del soporte.
- Análisis de interacciones genéticas en cohortes PARPi: con 539 y 537 genes soportados en `parp2022` y `parp2023`, el modelo puede comparar el residuo de par aprendido frente al efecto principal para identificar pares con desviación respecto a la referencia aditiva.
- Reproducción y auditoría de resultados: el repositorio incluye manifiesto con hashes de fuentes, contextos y checkpoints, lo que permite reejecutar predicciones almacenadas (se reporta la reproducción exacta de 17.176 predicciones) en flujos de verificación de resultados publicados.
- Estudio de transferencia entre ensayos: los resultados documentados de transferencia externa fallida (MSE de finalización entre 1,08% y 2,15% peor que los efectos principales congelados en cuatro cohortes) sirven como caso práctico para diseñar protocolos de validación externa en modelos de perturbación.
- Docencia e investigación metodológica: el modelo ejemplifica cómo reportar criterios de promoción fallidos y cobertura de soporte en publicaciones de biología computacional, útil en cursos de evaluación de modelos científicos.
- Integración en pipelines de análisis locales: al ejecutarse en CPU con Torch 2.9.1 y un wheel fijado de Opal v1.0.3, puede incorporarse a scripts de análisis reproducibles sin dependencia de GPU ni de servicios externos.
- Control de calidad de consultas: el mecanismo de abstención explícita permite usarlo como validador previo de pares de genes y contextos en bases de datos internas de cribados.

## Benchmarks y rendimiento

La model card no incluye `model-index` con resultados de benchmarks (`[]`). Los datos de evaluación disponibles son los reportados por el autor en la sección Evaluation:

| Tarea de crecimiento | Pares retenidos en cinco bloques | Reducción relativa de MSE frente a la referencia simple seleccionada |
|---|---:|---:|
| K562 | 16.210 | 5,80% |
| Jurkat | 16.210 | 4,11% |
| Environmental 1 | 9.833 | 25,14% |
| Environmental 2 | 9.833 | 28,75% |
| PARPi 2022 | 29.016 | 17,56% |
| PARPi 2023 | 28.651 | 13,95% |

Advertencias del propio autor sobre estas cifras: son resultados agregados de procedimientos de entrenamiento con cinco folds, no puntuaciones de los checkpoints exportados individualmente (fold-0). El criterio sin cambios exige al menos un 5% de ganancia en todas las tareas; Jurkat falla con 4,11%, por lo que el criterio de promoción global permanece incumplido. La transferencia externa congelada también falló, con MSE de finalización entre 1,08% y 2,15% peor que los efectos principales congelados en cuatro cohortes externas, y el reentrenamiento local sobre esas fuentes expuestas no rescata el resultado. `benchmark.json` conserva la comparación agregada completa y no constituye una nueva puntuación.

## Requisitos de hardware

- VRAM estimada: no disponible; el procedimiento de verificación local documentado usa Torch en CPU, lo que indica que la inferencia puede ejecutarse sin GPU.
- GPU recomendadas: no se especifican; no hay requisitos de GPU documentados.
- Compatibilidad con GPU de consumo: no disponible como requisito; el flujo oficial es CPU con `torch==2.9.1` desde el índice de wheels de CPU.
- Despliegue: instalación mediante wheel fijado de Opal v1.0.3 y `requirements.txt`, con `verify_files.py` y `example.py` como comprobaciones de humo. No se mencionan vLLM, llama.cpp, Ollama ni TGI; los checkpoints usan cargadores personalizados y no `transformers.AutoModel`.
- Latencia y throughput: no disponibles. El único dato de ejecución es la reproducción exacta de 17.176 predicciones almacenadas en la verificación de entrega local, sin nueva reestimación de parámetros.
- Entorno: Python 3.11-3.14 (verificación local con Python 3.14.0). No se ejecuta entrenamiento durante la instalación ni la predicción.

## Comparativa con modelos similares

No se han identificado en la información disponible modelos comparables de predicción de respuesta a perturbaciones con doble CRISPRi a nivel de ensayo local. La model card no incluye comparativas con alternativas; únicamente compara contra una referencia simple de efectos principales seleccionada, con las reducciones de MSE de la tabla anterior.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Opal Growth (este modelo) | no disponible | contexto de ensayo registrado por checkpoint | reducción de MSE del 4,11% al 28,75% frente a la referencia simple (agregado de cinco folds) | opal-mixed-source-terms | Hugging Face, repo de 0,0 GB |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La predicción es local al ensayo y no establece descubrimiento biológico, comprensión causal ni transferencia fiable a estudios independientes.
- Los checkpoints no pueden predecir genes en frío arbitrarios ni intercambiar contextos de ensayo; los genes fuera de soporte, auto-pares, nombres mal formados y desajustes de contexto generan abstención.
- Las dos mediciones de infección son lecturas dependientes del ensayo, no réplicas independientes.
- No hay intervalos de predicción calibrados por consulta.
- La sensibilidad condicional de genes es únicamente evidencia agregada.
- Las predicciones no tienen validación para uso clínico.
- El criterio de promoción global está incumplido (Jurkat, 4,11% frente al 5% exigido) y la transferencia externa falló en cuatro cohortes.
- Licencia de términos mixtos: las contribuciones originales del modelo se rigen por el aviso de distribución, mientras que las referencias medidas incluidas conservan términos de origen con incertidumbre de licencia divulgada; la autorización de publicación no reclama permisos de terceros nuevos. Es necesario revisar LICENSE.md y SOURCE_NOTICES.md antes de cualquier uso comercial.
- El repositorio tiene un tamaño de 0,0 GB y no incluye el archivo histórico completo de experimentos; el wheel contiene el código de ejecución de Python, no el archivo de experimentos.
- El ejemplo incluido es una comprobación de humo de inferencia y no una nueva evaluación biológica.
- No se dispone de información sobre sesgos, idiomas ni rendimiento en dominios fuera de los ensayos registrados.

## Enlaces

- Hugging Face: https://huggingface.co/TheTinyIntelLab/opal-growth
- Preprint de investigación: https://github.com/TheTinyIntelLab/opal/blob/v1.0.3/paper/main.pdf
- Código fuente (v1.0.3): https://github.com/TheTinyIntelLab/opal/tree/v1.0.3
- Release v1.0.3: https://github.com/TheTinyIntelLab/opal/releases/tag/v1.0.3
- The Tiny Intelligence Lab: https://thetinyintelligencelab.vercel.app/
- Licencia: https://huggingface.co/TheTinyIntelLab/opal-growth/blob/main/LICENSE.md
- Avisos de fuentes: https://huggingface.co/TheTinyIntelLab/opal-growth/blob/main/SOURCE_NOTICES.md
- Autorización de publicación: https://huggingface.co/TheTinyIntelLab/opal-growth/blob/main/RELEASE_AUTHORIZATION.json
- Fuentes de datos citadas: Horlbeck 2018 (GSE116198), cohortes ambientales (GSE312636), cohortes PARPi (GSE284018)
