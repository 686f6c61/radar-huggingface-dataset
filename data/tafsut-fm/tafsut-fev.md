# Tafsut-FM/tafsut-fev

## Resumen

Tafsut-FEV es un modelo fundacional para pronóstico probabilístico de series temporales univariantes, desarrollado por Tafsut-FM. Dado el historial observado de una serie, devuelve una mediana y ocho deciles circundantes en las unidades originales, lo que permite cuantificar la incertidumbre de la predicción sin necesidad de ajuste específico por tarea. El modelo combina un backbone preentrenado sobre series generadas sintéticamente con un ajuste posterior sobre ventanas reales y sintéticas.

El sufijo FEV identifica la selección de datos reales empleada para la evaluación zero-shot en FEV-Bench. El checkpoint publicado tiene 102.904.770 parámetros (102,9 millones), incluyendo una cabeza de cuantiles extendida, y se distribuye bajo licencia MIT. Está implementado en PyTorch y se sirve mediante el paquete de inferencia `tafsut` (versión 0.2.0 o superior), con pesos en formato safetensors.

Su relevancia radica en que aborda el pronóstico probabilístico zero-shot con una ventana de historia de hasta 32.768 pasos y un horizonte de hasta 1.024 pasos en un único forward pass, sin reentrenamiento por serie. Esto lo sitúa como alternativa práctica frente a métodos estadísticos clásicos y modelos específicos por dominio en escenarios donde no hay datos etiquetados suficientes para ajustar un modelo dedicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de 14 bloques con atención bidireccional con compuertas, RoPE y feed-forward SwiGLU; parcheo temporal de 16 pasos |
| Parametros totales | 102.904.770 (incluye cabeza de cuantiles extendida); el backbone del informe técnico declara 102,7 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32.768 pasos de historia; horizonte de hasta 1.024 pasos por forward pass |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numérico de series temporales, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer de 14 bloques con ancho de modelo 768 y feed-forward SwiGLU de 2.048 unidades. La atención usa 12 cabezas de 64 dimensiones con embeddings posicionales rotatorios (RoPE) y self-attention bidireccional con compuertas. La entrada se agrupa en parches no solapados de 16 pasos; cada parche histórico codifica valores, máscaras de observación y tiempo relativo. El encoder procesa los parches históricos junto con parches futuros en blanco, de modo que todo el horizonte se predice en una sola pasada. La serie se normaliza usando su propia historia observada y las cuantiles se devuelven a la escala original.

La cabeza de salida produce nueve cuantiles por paso (deciles de 0,1 a 0,9). El backbone original del informe técnico se entrenó para predecir los percentiles 10, 50 y 90; la cabeza extendida conserva esa mediana y aprende los ocho deciles circundantes. El preentrenamiento se realizó sobre series generadas sintéticamente y después se adaptó sobre ventanas reales y sintéticas. La model card no detalla el número exacto de tokens de entrenamiento ni la composición completa del dataset, ni si se emplearon RLHF o DPO (no aplicables a este dominio). El modelo admite observaciones faltantes mediante `NaN` o una máscara de contexto, y dispone de un adaptador separado para covariables dinámicas pasadas y futuras.

## Capacidades

- Pronóstico probabilístico univariante: devuelve mediana y ocho deciles por paso, con intervalos centrales del 60 % y 80 %.
- Pronóstico zero-shot sin ajuste específico por tarea sobre series no vistas durante el entrenamiento.
- Manejo de historia larga: hasta 32.768 observaciones de contexto.
- Predicción de horizontes largos en un único forward pass: hasta 1.024 pasos futuros.
- Tratamiento de valores faltantes mediante `NaN` o máscara de contexto explícita.
- Soporte de lotes: entrada con forma `(batch, time)` y salida `(batch, horizon, 9)`.
- Covariables dinámicas mediante adaptador separado (`tafsut-adapter`) con `past_covariates` y `future_covariates`.
- Ejecución en CPU y GPU; inferencia offline pasando la ruta local del checkpoint.
- No soporta generación de texto, código, visión, audio ni tool calling: es un modelo puramente numérico de series temporales.

## Casos de uso

- Pronóstico de demanda energética: con dos semanas de demanda diaria se pueden predecir los siete días siguientes y obtener intervalos para dimensionar reservas; el modelo normaliza por historia y devuelve cuantiles en unidades originales.
- Precios de electricidad: la model card cita ventanas zero-shot sobre precios eléctricos alemanes, útiles para estrategias de compra/venta con bandas de incertidumbre.
- Generación solar y eólica: los ejemplos de FEV-Bench incluyen series de generación solar y potencia eólica, adecuadas para planificación de despacho y gestión de baterías.
- Pedidos de supermercado: la model card muestra ventanas de pedidos de alimentación, aplicables a previsión de stock con intervalos para reducir roturas y excesos.
- Planificación de capacidad en infraestructura: con horizontes de hasta 1.024 pasos se pueden proyectar métricas operativas (tráfico, carga) y dimensionar recursos con bandas de confianza.
- Detección de anomalías basada en intervalos: comparar observaciones reales con los deciles predichos permite marcar desviaciones fuera del rango central del 80 %.
- Pronóstico con covariables: usando el adaptador, incorporar calendario, festivos o variables exógenas conocidas en el origen del pronóstico para mejorar la precisión en retail y energía.

## Benchmarks y rendimiento

La información proporcionada menciona evaluación zero-shot en FEV-Bench con 16 ventanas de ejemplo (precios eléctricos alemanes, pedidos de alimentación, generación solar y eólica), pero no incluye una tabla con métricas numéricas (MAE, CRPS, etc.) ni comparaciones cuantitativas con otros modelos.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 102,9 millones de parámetros en fp32 el peso ronda los 0,41 GB, y en fp16/bf16 unos 0,21 GB, a lo que hay que sumar activaciones y memoria del encoder para contextos largos (hasta 32.768 pasos).
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para contextos moderados; para contextos máximos y lotes grandes se recomienda A100, H100 o RTX 4090 por memoria y ancho de banda.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 y superiores para contextos y lotes moderados; el ejemplo de la model card se ejecuta en CPU.
- Opciones de despliegue: paquete oficial `tafsut` (pip, Python 3.10+), PyTorch nativo, checkpoint local para uso offline. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos cuantitativos de modelos comparables de pronóstico zero-shot (por ejemplo, familias tipo Chronos, TimesFM o Moirai) para establecer una comparación rigurosa de parámetros, contexto y rendimiento.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tafsut-FEV | 102,9 M | 32.768 pasos de historia / 1.024 de horizonte | MIT | Hugging Face, paquete `tafsut` |
| Alternativas de pronóstico zero-shot | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo univariante: el pronóstico es por serie individual; las relaciones multivariantes solo se abordan mediante el adaptador de covariables.
- Sin datos publicados sobre sesgos; al ser un modelo numérico, los riesgos de sesgo se trasladan a la distribución de los datos de entrenamiento (series sintéticas y ventanas reales seleccionadas).
- Riesgo de calibración deficiente de los deciles en dominios alejados de la distribución de entrenamiento; conviene validar los intervalos sobre datos propios antes de usarlos en producción.
- La ventana de contexto es amplia pero finita (32.768 pasos); series con estacionalidades más largas o regímenes cambiantes pueden requerir truncado o transformación.
- No procesa texto ni idiomas; no es aplicable a tareas de NLP.
- Licencia MIT: permite uso comercial y modificación, pero se recomienda revisar las condiciones del paquete `tafsut` y del adaptador de covariables por separado.
- El informe técnico declara 102,7 millones de parámetros para el backbone frente a los 102,9 millones del checkpoint publicado; la diferencia corresponde a la cabeza de cuantiles extendida.
- No hay información sobre cuantizaciones oficiales ni sobre soporte en motores de inferencia de alto rendimiento, lo que limita el despliegue a gran escala sin trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tafsut-FM/tafsut-fev
- Informe técnico (arXiv): https://arxiv.org/pdf/2611.38847
- Paquete de inferencia (GitHub): https://github.com/Tafsut-FM/tafsut
- Adaptador de covariables: https://huggingface.co/Tafsut-FM/tafsut-adapter
- Configuración del checkpoint: https://huggingface.co/Tafsut-FM/tafsut-fev/blob/main/config.json
