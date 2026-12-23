# soumickmj/MIRTO-UCCD

## Resumen

MIRTO-UCCD es un modelo de segmentación de anomalías en resonancia magnética cerebral (MRI) desarrollado por el usuario soumickmj como parte del proyecto MIRTO. Implementa el método UCCD (Unsupervised Contrastive Conditional Diffusion), un enfoque no supervisado que utiliza un modelo de difusión condicionado por un codificador entrenado de forma contrastiva para reconstruir una versión "sana" de cada corte de MRI; el mapa de anomalías se obtiene como la diferencia entre la imagen original y la reconstruida.

El modelo está entrenado sobre datos T2 de IXI (1,5 T y 3 T) y procesa únicamente los 100 cortes centrales de cerebros con cráneo eliminado en espacio SRI24. Con 67,7 millones de parámetros y un peso de 271 MB en formato safetensors, está pensado para investigación en detección de anomalías cerebrales no supervisada, no como dispositivo médico.

Su relevancia radica en que ofrece una implementación reproducible (ruido con semilla fija) de un método publicado en arXiv (2406.00772 y 2610.02136) dentro de un ecosistema de inferencia (MIRTO) con contenedor incluido, lo que facilita la evaluación comparativa de técnicas de detección de anomalías en neuroimagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión condicionado por codificador contrastivo (UCCD) |
| Parametros totales | 67.691.025 |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC BY-SA 4.0 (pesos); código de los autores sin licencia declarada |
| Formato de pesos | safetensors (model.safetensors, 271 MB) |

## Arquitectura y entrenamiento

UCCD combina un modelo de difusión condicional con un codificador entrenado de forma contrastiva. Durante la inferencia, el codificador guía al modelo de difusión para reconstruir una versión "sana" de cada corte de MRI; el mapa de anomalías resulta de la diferencia entre la imagen de entrada y la reconstrucción. El proceso es repetible porque el ruido de difusión está sembrado, aunque los resultados pueden variar entre CPU y GPU.

El entrenamiento se realizó sobre el dataset IXI, con imágenes T2 de 1,5 T (Guys) y 3 T (Hammersmith). El modelo opera sobre cerebros con cráneo eliminado en espacio SRI24 y solo procesa los 100 cortes centrales. Los detalles completos del entrenamiento (número de tokens, composición exacta del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada; se remite a los papers arXiv:2406.00772 y arXiv:2610.02136.

## Capacidades

- Segmentación de anomalías en MRI cerebral T2 (mapa de diferencia entre imagen original y reconstrucción sana).
- Detección no supervisada: no requiere etiquetas de anomalías durante el entrenamiento.
- Inferencia reproducible mediante semilla de ruido fija (puede diferir entre CPU y GPU).
- Procesamiento de cortes axiales centrales (100 cortes) en espacio SRI24 con cráneo eliminado.
- Integración con el pipeline MIRTO para preparación de escaneos raw y ejecución de inferencia.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de imagen).

## Casos de uso

- Investigación en detección de anomalías cerebrales no supervisada: el modelo permite generar mapas de anomalías sobre cohortes T2 sin necesidad de anotaciones, facilitando estudios comparativos entre métodos.
- Evaluación reproducible de técnicas de difusión en neuroimagen: gracias al ruido sembrado, distintos grupos pueden replicar los mismos mapas sobre el mismo escaneo y dispositivo.
- Benchmarking de pipelines MIRTO: el modelo sirve como referencia dentro del ecosistema MIRTO para comparar métodos de segmentación de anomalías con el mismo preprocesado (SRI24, skull-stripped).
- Docencia y formación en neuroimagen computacional: el contenedor y los comandos `mirto weights fetch` / `mirto infer` permiten reproducir el flujo completo en entornos controlados.
- Desarrollo de prototipos de análisis cuantitativo: los mapas de diferencia pueden alimentar estudios de volumetría o métricas de intensidad en investigación, siempre con validación externa.
- Integración en estudios multicéntricos T2: al estar entrenado con datos de 1,5 T y 3 T, puede aplicarse a escaneos de distintos campos magnéticos tras el preprocesado adecuado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el peso del modelo es de 271 MB en safetensors, por lo que la huella en memoria es reducida.
- GPU recomendadas: no disponible; el modelo puede ejecutarse en CPU y GPU (los resultados pueden diferir entre ambos).
- Cabe en GPU de consumo: sí, por el tamaño reducido de los pesos (271 MB), aunque no se especifican requisitos mínimos.
- Opciones de despliegue: pipeline MIRTO (`mirto weights fetch`, `mirto infer`) y contenedor oficial en `soumickmj/MIRTO-containers`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la información recibida.

## Limitaciones y advertencias

- Investigación únicamente: no es un dispositivo médico; no debe usarse para diagnóstico ni decisiones de tratamiento.
- Un mapa limpio no implica un cerebro sano; el modelo puede producir falsos negativos.
- Solo procesa los 100 cortes centrales; los cortes periféricos no se analizan.
- Requiere entrada T2 con cráneo eliminado en espacio SRI24; el preprocesado lo realiza MIRTO.
- Los resultados pueden diferir entre CPU y GPU pese al ruido sembrado.
- Licencia CC BY-SA 4.0 para los pesos (obliga a compartir derivados con la misma licencia); el código de los autores no declara licencia.
- No se dispone de información sobre sesgos, idiomas ni cuantizaciones.
- Riesgo de alucinación en el sentido de reconstrucciones plausibles pero incorrectas: el modelo genera una versión "sana" sintética, por lo que la diferencia puede reflejar artefactos de reconstrucción y no solo patología.

## Enlaces

- Hugging Face: https://huggingface.co/soumickmj/MIRTO-UCCD
- Paper UCCD: https://arxiv.org/abs/2406.00772
- Paper MIRTO: https://arxiv.org/abs/2610.02136
- Código MIRTO: https://github.com/soumickmj/MIRTO
- Código de los autores del método: https://github.com/CristianoPatricio/unsupervised-contrastive-cond-diff
- Contenedor: https://huggingface.co/soumickmj/MIRTO-containers
