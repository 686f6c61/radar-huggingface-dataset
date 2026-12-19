# wesjos/fairface-smokecake-3task-224

## Resumen

FairFace-SmokeCake-3Task-224 es un modelo de clasificación de atributos faciales desarrollado por el usuario wesjos, construido sobre el backbone EVA02-L/14 (MIM-22K) y entrenado con el conjunto de datos FairFace. Predice de forma simultánea tres atributos a partir de una imagen RGB de 224x224: raza (7 clases), género (2 clases) y edad (8 umbrales ordenados que definen 9 tramos). El modelo cuenta con 303.286.225 parámetros y se distribuye como pesos PyTorch (fichero `model.pt`) bajo licencia CC BY 4.0.

El modelo está orientado a investigación sobre atributos faciales y auditoría de sesgo, no a aplicaciones comerciales de alto riesgo. Su interés radica en que ofrece métricas desglosadas por tarea y por subgrupo sobre un test set congelado y deduplicado por SHA-256, lo que facilita análisis de equidad. La model card advierte explícitamente de su uso restringido a investigación.

Al tratarse de un modelo de visión por computador para clasificación de atributos y no de un modelo de lenguaje, varias filas de la ficha técnica (contexto, cuantización, tool calling, agentes) no aplican o no están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EVA02-L/14 (MIM-22K), transformer de visión |
| Parametros totales | 303.286.225 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224 RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificación de imagen); etiquetas en inglés |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch (`model.pt`) |
| Entrada | RGB 224x224, normalización mean=(0.4815, 0.4578, 0.4082), std=(0.2686, 0.2613, 0.2758) |
| Salidas | raza (7 clases), género (2 clases), edad (8 umbrales ordenados / 9 tramos) |
| Librería | PyTorch (dependencias: torch, timm, torchvision, pillow) |
| Tamaño del repositorio | 2,4 GB |

## Arquitectura y entrenamiento

El backbone es EVA02-L/14 preentrenado con MIM-22K (masked image modeling sobre 22.000 clases de ImageNet-22K). Sobre esa representación se añaden cabeceras de clasificación para las tres tareas: raza con 7 clases, género con 2 clases y edad modelada como clasificación ordinal con 8 umbrales. La entrada es una imagen RGB redimensionada a 224x224 con la normalización indicada en la tabla.

El entrenamiento se realizó sobre FairFace (Karkkainen & Joo, WACV 2021), que originalmente contiene 97.698 imágenes. El autor deduplicó el dataset por contenido SHA-256, obteniendo 77.926 imágenes de entrenamiento, 8.659 de selección y 10.931 de test, con intersección nula entre particiones y ninguna imagen del train oficial en el test. La model card menciona un modelo profesor ("MonkeyCake", misma arquitectura reentrenada con datos RACE tras limpieza race_clean_v1) con métricas en clean test de race 79,52 %, gender 96,95 % y age 63,77 % (media 80,08 %), 303M de parámetros y 345 img/s; no se detalla si el modelo publicado es destilado de ese profesor ni el procedimiento exacto de destilación. El entrenamiento se ejecutó con una única semilla aleatoria.

## Capacidades

- Clasificación de raza en 7 clases a partir de una cara.
- Clasificación de género en 2 clases.
- Estimación de edad en 9 tramos mediante 8 umbrales ordenados, con MAE de 0,3851 tramos y una tasa de acierto de ±1 tramo del 98,00 %.
- Inferencia por imagen individual mediante la función `inference.predict(model, "face.jpg")`.
- Procesamiento por lotes no documentado explícitamente, aunque el throughput reportado (345 img/s) sugiere soporte batch en GPU.
- No dispone de generación de texto, razonamiento, código, tool calling, capacidades de agente ni multilingüismo más allá de las etiquetas en inglés.

## Casos de uso

- Auditoría de sesgo en datasets de reconocimiento facial: el modelo permite etiquetar automáticamente raza, género y edad en grandes conjuntos de imágenes para medir disparidades de rendimiento entre subgrupos, aprovechando las métricas desglosadas que publica la model card.
- Investigación académica sobre atributos faciales: sirve como línea base reproducible sobre FairFace con particiones deduplicadas y test congelado, útil para comparar nuevas arquitecturas o métodos de mitigación de sesgo.
- Evaluación de calidad de datasets: clasificar imágenes de un corpus facial para detectar desequilibrios de representación por raza, género o edad antes de usarlo en otros entrenamientos.
- Análisis demográfico agregado en estudios de imagen: estimar la distribución aproximada de atributos en un conjunto de fotografías con fines estadísticos, siempre que el uso cumpla las restricciones de la licencia y la model card.
- Docencia y experimentación con modelos de visión: ejemplo práctico de fine-tuning de EVA02 con múltiples cabeceras y clasificación ordinal de edad, con código mínimo de inferencia.
- Validación de pipelines de preprocesado: comprobar que el redimensionado a 224x224 y la normalización aplicada son correctos comparando las predicciones con las métricas de referencia del test set congelado.

## Benchmarks y rendimiento

| Tarea | Accuracy | macro-F1 |
|---|---:|---:|
| Raza (7 clases) | 79,52 % | 79,30 % |
| Género (2 clases) | 96,95 % | 96,94 % |
| Edad (9 tramos ordenados) | 63,77 % | 60,88 % |
| Media de las tres tareas | 80,08 % | no disponible |

Métricas adicionales de edad: MAE de 0,3851 tramos y acierto dentro de ±1 tramo del 98,00 %. Test set: 10.931 imágenes (FairFace val oficial deduplicado y congelado). No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,2 GB solo para pesos (303M parámetros x 4 bytes), más activaciones; en FP16/BF16 bajaría a unos 0,6 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en precisión reducida; el throughput reportado de 345 img/s corresponde presumiblemente a una GPU de gama alta (no se especifica el modelo exacto).
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4070 o superiores con precisión FP16; en CPU es viable pero más lento.
- Opciones de despliegue: inferencia directa con PyTorch y `timm`; no se documentan exportaciones a ONNX, TensorRT ni integraciones con servidores de inferencia.
- Latencia y throughput: 345 img/s reportados por el autor (hardware no especificado); no hay datos de latencia por imagen.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. Como referencias del mismo dominio podrían considerarse otros clasificadores de atributos faciales entrenados sobre FairFace, pero no se dispone de datos de rendimiento de esos modelos en la documentación proporcionada.

## Limitaciones y advertencias

- Uso restringido a investigación y auditoría de equidad; la model card prohíbe explícitamente su uso en vigilancia, verificación de identidad, contratación, crédito y otras decisiones automatizadas de alto riesgo.
- Reutilización del test set: el conjunto congelado se ha empleado al menos 8 veces en el proyecto, por lo que las métricas son descriptivas y no constituyen una validación independiente.
- Entrenamiento con una sola semilla: diferencias inferiores a 0,3 puntos porcentuales deben considerarse ruido.
- Sesgos conocidos: los límites entre razas (especialmente Latino, Middle Eastern, Indian y White) son ambiguos; la edad es la tarea más débil; algunos subgrupos género x raza presentan tasas de error significativamente más altas.
- Las etiquetas provienen de la anotación de FairFace y no representan la identidad real ni la autopercepción de las personas fotografiadas.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero las restricciones éticas de la model card deben respetarse igualmente; las imágenes originales de YFCC100M tienen licencias diversas.
- El modelo no debe usarse para inferir identidad individual ni para decisiones que afecten a personas.

## Enlaces

- Hugging Face: https://huggingface.co/wesjos/fairface-smokecake-3task-224
- Paper FairFace (Karkkainen & Joo, WACV 2021): https://arxiv.org/abs/1908.04913
- Repositorio FairFace: https://github.com/joojs/fairface
- Backbone EVA02 (paper): https://arxiv.org/abs/2303.11331
