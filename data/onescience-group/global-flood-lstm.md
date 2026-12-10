# OneScience-Group/Global-Flood-LSTM

## Resumen

Global-Flood-LSTM es un modelo hidrológico probabilístico diseñado para predecir caudales y eventos de inundación extrema en cuencas sin datos de aforo (ungauged basins) en todo el mundo. Fue propuesto originalmente por investigadores de Google Research, ECMWF, el Helmholtz Centre for Environmental Research y RAND Corporation, y publicado en Nature en 2024. El repositorio de OneScience-Group es una reproducción de ingeniería independiente de las especificaciones públicas del modelo, no un checkpoint oficial entrenado.

El modelo combina forzamiento meteorológico histórico (365 días), forzamiento de pronóstico (7 días) y atributos estáticos de cuenca (HydroATLAS) mediante una arquitectura encoder-decoder LSTM con salida probabilística. Predice distribuciones de caudal condicionales por horizonte temporal de hasta siete días, lo que permite estimar no solo el valor esperado sino la incertidumbre asociada y la fiabilidad en la detección de crecidas extremas.

Es relevante porque aborda uno de los problemas abiertos de la hidrología operativa: la predicción fiable en cuencas sin instrumentación, donde los modelos calibrados localmente no pueden aplicarse. La reproducción incluye código de entrenamiento, inferencia y evaluación, aunque no distribuye pesos preentrenados del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder LSTM con salida probabilística (distribución de Laplace asimétrica) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 365 días de historial meteorológico + 7 días de forzamiento de pronóstico |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en (documentación y metadatos) |
| Licencia | Apache 2.0 (código); paper original bajo CC BY 4.0 |
| Formato de pesos | checkpoint PyTorch (`.pt`); no se distribuyen pesos del modelo original |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura encoder-decoder LSTM. El encoder procesa 365 días de historial meteorológico junto con atributos estáticos de cuenca, y el decoder genera una distribución de caudal para cada uno de los siete días de horizonte, condicionada además por el forzamiento de pronóstico. La salida es probabilística: se optimiza la log-verosimilitud negativa de una distribución de Laplace asimétrica, lo que permite generar miembros de ensamble y distribuciones condicionales por tiempo de adelanto.

El modelo original se entrenó con observaciones de caudal diario de 5.680 estaciones GRDC y entradas de HRES, ERA5-Land, CPC, IMERG y HydroATLAS. La reproducción de OneScience no incluye los datos reales ni los pesos originales: proporciona un pipeline con datos sintéticos que preserva el protocolo (365 días de historial, 14 canales dinámicos, salida a siete días y distribución probabilística) pero reduce el número de cuencas, el ancho oculto y las iteraciones de entrenamiento. Los resultados de la reproducción sintética verifican el flujo de trabajo, no el rendimiento del paper.

## Capacidades

- Predicción probabilística de caudal con distribuciones condicionales por horizonte de hasta siete días.
- Pronóstico de crecidas extremas con métricas de precisión, recall y F1 sobre eventos.
- Aplicación a cuencas no vistas durante el entrenamiento (ungauged basins) mediante un modelo compartido.
- Generación de múltiples miembros de ensamble (la inferencia por defecto produce tres miembros sobre doce cuencas sintéticas).
- Evaluación hidrológica con RMSE y KGE, además de curvas de error por tiempo de adelanto y de habilidad por evento.
- Entrenamiento distribuido multi-GPU mediante `torchrun` (verificado con dos procesos DDP).
- Ejecución en GPU, DCU o CPU (la CPU solo para la configuración de conectividad con muestra pequeña).

## Casos de uso

- Predicción en cuencas sin aforo: aplicar el modelo compartido a cuencas excluidas del entrenamiento para obtener caudales probabilísticos donde no existen series históricas de caudal.
- Alertas tempranas de inundación extrema: usar las distribuciones predichas y las métricas de precisión, recall y F1 para umbralizar avisos con antelación de hasta siete días.
- Evaluación de incertidumbre en gestión de embalses: las distribuciones condicionales por tiempo de adelanto permiten cuantificar el riesgo en la operación de infraestructuras hidráulicas.
- Benchmarking hidrológico: comparar modelos propios contra RMSE y KGE en un protocolo estandarizado con forzamiento histórico y de pronóstico.
- Investigación en reproducibilidad: validar pipelines de entrenamiento, inferencia y evaluación con datos sintéticos antes de escalar a datos reales de GRDC, ERA5-Land o IMERG.
- Formación y prototipado en ciencia de la Tierra: ejecutar el flujo completo en ModelScope o OneCode, incluyendo validación de datos estructurados, entrenamiento, inferencia y visualización.
- Entrenamiento distribuido a escala: usar `torchrun` para escalar el entrenamiento a múltiples GPU o DCU en entornos de cómputo científico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados de la reproducción con datos sintéticos verifican únicamente el flujo de trabajo y no representan el rendimiento del paper. Las métricas reportadas por el pipeline (RMSE, precisión, recall, F1, KGE) se calculan sobre datos sintéticos con un proxy de percentil, no con los umbrales de periodo de retorno del Bulletin 17B usados en el estudio original.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del ancho oculto y del tamaño de lote, que no se especifican.
- GPU recomendadas: no se indican modelos concretos; la model card recomienda GPU o DCU para entrenamiento e inferencia.
- GPU de consumo: no se confirma compatibilidad; el modelo es una LSTM pequeña en comparación con LLM, por lo que es plausible que quepa en GPU de consumo, pero no hay datos publicados.
- DCU: requiere DTK 25.04.2 o versión compatible recomendada por OneScience.
- Opciones de despliegue: scripts de PyTorch (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`), entrenamiento distribuido con `torchrun`, paquete `onescience[earth-gpu]` o `onescience[earth-dcu]`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto temporal | Cuencas de entrenamiento | Licencia | Pesos disponibles |
|---|---|---|---|---|---|
| Global-Flood-LSTM (OneScience) | Encoder-decoder LSTM probabilística | 365 días + 7 días | 5.680 (paper); sintéticas (reproducción) | Apache 2.0 (código) | No (reproducción) |
| Global-Flood-LSTM (original, Nature 2024) | Encoder-decoder LSTM probabilística | 365 días + 7 días | 5.680 GRDC | Paper CC BY 4.0; pesos con licencia separada | No confirmado |
| Modelos LSTM locales calibrados (p. ej. NeuralHydrology) | LSTM por cuenca | Variable | Una cuenca por modelo | Según implementación | Sí, por cuenca |

La comparación con alternativas de la misma categoría (modelos hidrológicos globales o LSTM regionales) no está disponible con datos numéricos en la información proporcionada.

## Limitaciones y advertencias

- La reproducción no incluye pesos preentrenados del modelo original; la model card indica que no se confirmó un checkpoint original con licencia separada.
- Los resultados del pipeline se obtienen con datos sintéticos y no son extrapolables al rendimiento del paper.
- El modelo original depende de datos con licencias propias (GRDC, HRES, ERA5-Land, CPC, IMERG, HydroATLAS); su uso comercial queda sujeto a los términos de cada fuente.
- La evaluación sintética usa un proxy de percentil en lugar de los umbrales de periodo de retorno del Bulletin 17B, lo que afecta a la comparabilidad de las métricas de eventos extremos.
- El modelo está orientado a cuencas y variables hidrológicas; no es un modelo de lenguaje y no soporta generación de texto, código ni tool calling.
- Riesgo de sesgo por la distribución geográfica de las estaciones GRDC y por la cobertura desigual de datos en regiones con escasa instrumentación.
- La documentación está en inglés y chino; no hay soporte oficial en castellano.
- No se especifican parámetros totales, VRAM ni latencia, lo que dificulta el dimensionamiento previo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/Global-Flood-LSTM
- Paper (Nature): https://doi.org/10.1038/s41586-024-07145-1
- OneScience GitHub: https://github.com/onescience-ai/OneScience
- OneScience Gitee: https://gitee.com/onescience-ai/onescience
- OneSkills GitHub: https://github.com/onescience-ai/oneskills
- OneSkills Gitee: https://gitee.com/onescience-ai/oneskills
