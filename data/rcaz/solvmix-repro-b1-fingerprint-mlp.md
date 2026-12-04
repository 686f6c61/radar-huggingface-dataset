# RCaz/solvmix-repro-b1-fingerprint-mlp

## Resumen

El modelo `solvmix-repro-b1-fingerprint-mlp` es una red neuronal de tipo perceptrón multicapa (MLP) publicada por RCaz como parte de una reproducción a pequeña escala del artículo arXiv:2504.18728, centrado en la predicción de conductividad de electrolitos. No se trata de un modelo de lenguaje, sino de un modelo de regresión química supervisada que predice el logaritmo decimal de la conductividad iónica (log₁₀σ) de una formulación de electrolito a partir de descriptores moleculares de sus disolventes y de parámetros de la sal.

Concretamente, este repositorio alberga la "Baseline 1" del estudio: la línea base de descriptores moleculares del propio artículo, elevada al nivel de formulación. Toma huellas Morgan de 512 bits (radio 2) de cada disolvente, las agrega mediante OR bit a bit, AND bit a bit y media ponderada por fracción molar, y las concatena con un one-hot de la sal, el log₁₀ de la concentración y la temperatura. Esa entrada alimenta una MLP de dos capas (512→256) que devuelve el valor de log₁₀σ.

El interés de este modelo es metodológico más que de uso directo en producción: sirve como referencia contra la que se comparan los modelos de mezcla (Model 1) de la misma reproducción. Con 925.697 parámetros, su rendimiento es competitivo en distribución pero queda claramente por detrás de los modelos de mezcla en los dos escenarios de generalización fuera de distribución (temperatura y disolvente).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de dos capas (512→256→1) sobre descriptores agregados |
| Parametros totales | 925.697 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de secuencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | cc-by-4.0 |
| Formato de pesos | checkpoints en PyTorch (`.pt`) |

## Arquitectura y entrenamiento

La arquitectura es una MLP de dos capas con una entrada de dimensión 512 construida a partir de la concatenación de tres agregados de las huellas Morgan (OR bit a bit, AND bit a bit y media ponderada por fracción molar) más variables adicionales (one-hot de la sal, log₁₀ de la concentración y temperatura). La salida es un único escalar correspondiente a log₁₀σ. El número total de parámetros es de 925.697, coherente con una capa oculta de 256 unidades.

El entrenamiento se realiza sobre datos de formulaciones de electrolitos del artículo de referencia (arXiv:2504.18728). La model card no detalla el número de tokens ni la composición exacta del dataset, ni indica si se emplearon técnicas de regularización más allá del entrenamiento supervisado estándar. Se publican tres checkpoints correspondientes a tres particiones de evaluación: `b1_fp__random.pt`, `b1_fp__temp_ood.pt` y `b1_fp__solvent_ood.pt`, lo que sugiere un protocolo de validación cruzada con divisiones aleatoria, fuera de distribución por temperatura y fuera de distribución por disolvente.

## Capacidades

- Regresión supervisada de conductividad iónica (log₁₀σ) para formulaciones de electrolitos.
- Codificación de disolventes mediante huellas Morgan de 512 bits (radio 2) con agregación OR, AND y media ponderada por fracción molar.
- Incorporación de la identidad de la sal mediante one-hot encoding.
- Incorporación de condiciones de operación: concentración (log₁₀c) y temperatura (T).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo de razonamiento ni de visión ni de audio.

## Casos de uso

- Filtrado rápido de formulaciones de electrolitos: dado un conjunto de disolventes, una sal y unas condiciones de concentración y temperatura, el modelo devuelve una estimación de conductividad con un coste computacional mínimo (menos de un millón de parámetros), útil para descartar candidatos antes de simulaciones más caras.
- Línea base en estudios de reproducción: sirve como referencia cuantitativa contra la que medir la mejora de modelos de mezcla o de arquitecturas más complejas en el mismo conjunto de datos.
- Generación de datos sintéticos de conductividad para preentrenar o aumentar otros modelos de regresión química en dominios con pocos datos experimentales.
- Análisis de sensibilidad de la conductividad frente a la fracción molar de disolventes: al ser un modelo diferenciable y ligero, permite calcular gradientes aproximados respecto a la composición.
- Integración en pipelines de cribado virtual: el modelo se puede ejecutar en CPU en milisegundos por muestra, lo que permite evaluar miles de formulaciones por segundo en un bucle de optimización.
- Docencia y validación de metodologías: por su simplicidad y su licencia permisiva (cc-by-4.0), es adecuado como ejemplo reproducible de cómo construir descriptores agregados a nivel de formulación a partir de descriptores moleculares.

## Benchmarks y rendimiento

Resultados de log-RMSE en test publicados en la model card:

| Particion | log-RMSE |
|---|---|
| Aleatoria (random) | 0,598 |
| Fuera de distribución por temperatura (temp-OOD) | 0,788 |
| Fuera de distribución por disolvente (solvent-OOD) | 0,511 |

La model card indica que el rendimiento es competitivo en distribución pero claramente inferior al de los modelos de mezcla (Model 1) en ambas particiones fuera de distribución. No se proporcionan resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) porque el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en FP32 (925.697 parámetros × 4 bytes ≈ 3,7 MB de pesos, más buffers de activación).
- GPU recomendadas: cualquier GPU, incluida una GTX 1050 o una iGPU; también funciona en CPU sin problema.
- Cabe en cualquier GPU de consumo, incluso en las de gama baja, y en Raspberry Pi.
- Opciones de despliegue: inferencia directa con PyTorch (`torch.load` de los checkpoints `.pt`), exportación a ONNX o TorchScript para servir con ONNX Runtime, o integración en un script de Python.
- Latencia y throughput estimados: no disponibles en la información proporcionada, aunque por el tamaño del modelo se espera un throughput de miles de muestras por segundo en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `solvmix-repro-b1-fingerprint-mlp` (este) | 925.697 | no aplica | log-RMSE 0,598 / 0,788 / 0,511 | cc-by-4.0 | Hugging Face |
| Model 1 (modelos de mezcla de la misma reproducción) | no disponible | no aplica | mejor que la baseline en ambas particiones OOD según la model card | no disponible | report bucket de RCaz |
| Modelos de descriptores moleculares del artículo arXiv:2504.18728 | no disponible | no aplica | no disponible | no disponible | paper |

No se dispone de datos suficientes para comparar con alternativas externas de la misma categoría (regresión de propiedades de electrolitos) más allá de las mencionadas en la propia reproducción.

## Limitaciones y advertencias

- Modelo de regresión química, no un modelo de lenguaje: no genera texto ni mantiene conversaciones.
- Rendimiento degradado fuera de distribución, especialmente en la partición temp-OOD (log-RMSE 0,788 frente a 0,598 en la partición aleatoria).
- Dependencia fuerte de la calidad y cobertura de las huellas Morgan: disolventes ausentes del conjunto de entrenamiento pueden producir predicciones poco fiables.
- No se documenta el tamaño ni la composición del conjunto de entrenamiento, lo que dificulta evaluar su aplicabilidad a dominios distintos.
- Riesgo de extrapolación incorrecta fuera del rango de concentraciones y temperaturas cubierto en entrenamiento.
- Licencia cc-by-4.0: permite uso comercial y modificación con atribución, pero no se ofrece garantía alguna sobre los resultados.
- No apto para producción sin validación previa contra datos experimentales del dominio concreto de aplicación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RCaz/solvmix-repro-b1-fingerprint-mlp
- Artículo de referencia: https://arxiv.org/abs/2504.18728
- Report bucket de la reproducción: https://huggingface.co/buckets/RCaz/solvmix-repro
- Herramienta ML Intern: https://hf.co/chat?mode=ml-intern
