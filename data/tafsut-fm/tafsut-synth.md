# Tafsut-FM/tafsut-synth

## Resumen

Tafsut-Synth es un modelo de series temporales desarrollado por Tafsut-FM, orientado a la previsión probabilística univariante. Dado el historial observado de una serie, devuelve una mediana y ocho deciles adicionales en las unidades originales, lo que permite construir intervalos de predicción sin calibración posterior. El modelo se distribuye bajo licencia MIT y se integra mediante el paquete de inferencia `tafsut` (Python 3.10 o superior).

La arquitectura es un encoder Transformer de 14 bloques con anchura 768, atención bidireccional con embeddings posicionales rotatorios y anchura de feed-forward SwiGLU de 2.048, sumando 102.903.234 parámetros en el checkpoint publicado. La entrada se agrupa en parches no solapados de 16 pasos, admitiendo hasta 32.768 pasos de historial, y la salida cubre hasta 1.024 pasos futuros en un único forward pass.

El sufijo "Synth" indica que tanto el backbone como la cabeza de cuantiles se entrenaron exclusivamente con series temporales generadas sintéticamente. El informe técnico evalúa la transferencia de esas predicciones a observaciones reales en los benchmarks GIFT-Eval y FEV-Bench, lo que convierte al modelo en un caso de estudio sobre zero-shot forecasting entrenado con datos sintéticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder, 14 bloques, anchura 768, SwiGLU FFN 2.048, atención bidireccional con RoPE |
| Parametros totales | 102.903.234 (incluye cabeza de cuantiles extendida) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32.768 pasos de historial; salida de hasta 1.024 pasos futuros |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de series temporales) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo procesa la serie de entrada dividiéndola en parches no solapados de 16 pasos. Cada parche codifica los valores, una máscara de observación y el tiempo relativo, lo que permite manejar huecos en los datos (valores `NaN` o entradas falsas en `context_mask`). El encoder de 14 bloques con 12 cabezas de atención de anchura 64 procesa estos parches junto con parches futuros en blanco y un token de registro aprendido, de modo que la predicción de todo el horizonte se realiza en una sola pasada. La cabeza de cuantiles lee los tokens futuros y produce nueve cuantiles por paso (del 0,1 al 0,9), que después se reescalan a las unidades originales deshaciendo la normalización aplicada sobre el historial observado.

El entrenamiento se realizó íntegramente sobre series temporales generadas sintéticamente, tanto para el backbone como para la cabeza de cuantiles. El informe técnico describe un backbone de 102,7 millones de parámetros entrenado para predecir los percentiles 10, 50 y 90; la cabeza extendida del checkpoint publicado conserva esa mediana y aprende los ocho deciles intermedios. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset sintético ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Previsión probabilística univariante: devuelve mediana y ocho deciles por paso futuro.
- Manejo de valores ausentes mediante `NaN` o máscara de contexto.
- Predicción multi-horizonte en un único forward pass (hasta 1.024 pasos).
- Contexto largo de hasta 32.768 observaciones históricas.
- Normalización interna por serie basada en el historial observado.
- Soporte de inferencia por lotes con tensores de forma `(batch, time)`.
- Capacidad zero-shot: no requiere ajuste específico por tarea según la model card.
- No soporta tool calling, agentes, visión, audio ni generación de texto.
- Capacidades multilingües: no aplica.

## Casos de uso

- Previsión de demanda eléctrica: con hasta 32.768 observaciones históricas y salida de 1.024 pasos, el modelo puede generar previsiones horarias con intervalos de confianza para planificación de carga.
- Previsión de precios energéticos: los ejemplos de la model card incluyen precios eléctricos alemanes; el modelo devuelve deciles que permiten cuantificar el riesgo de precio en mercados mayoristas.
- Predicción de tráfico urbano: aplicable a series de tráfico como las de Seattle mostradas en la model card, con horizontes cortos y bandas de incertidumbre para gestión de semáforos o rutas.
- Previsión de pedidos en retail: los ejemplos incluyen pedidos de supermercado; la salida probabilística facilita la planificación de stock con niveles de servicio ajustables por decil.
- Generación solar fotovoltaica: la model card muestra ejemplos de generación solar; el modelo puede integrarse en sistemas de gestión energética que necesiten intervalos de predicción a 48 horas.
- Detección de anomalías en sensores: comparando observaciones reales con los intervalos de predicción, se pueden identificar desviaciones significativas en series industriales o de monitorización.
- Investigación en forecasting zero-shot: útil como referencia para estudiar la transferencia de datos sintéticos a series reales en GIFT-Eval y FEV-Bench.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card menciona evaluación en GIFT-Eval y FEV-Bench y remite al informe técnico (arXiv:2611.38847), pero no incluye tablas de resultados en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 102,9 millones de parámetros en safetensors, el checkpoint ocupa aproximadamente 0,4 GB en precisión completa, por lo que la inferencia en FP32 requeriría del orden de 0,5-1 GB de VRAM considerando activaciones.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, cualquier GPU con al menos 2 GB de VRAM debería ser suficiente en FP32.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna (GTX 1060 6 GB, RTX 3060, RTX 4090, etc.), aunque no se confirma en la documentación.
- Opciones de despliegue: paquete oficial `tafsut==0.2.0` (PyTorch); el ejemplo de la model card usa `device="cpu"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de forecasting univariante (como Chronos, TimesFM, Moirai o Lag-Llama), ni datos de rendimiento que permitan establecer una comparación rigurosa.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos: el rendimiento en dominios reales depende de la fidelidad del generador sintético, y la model card no cuantifica esa brecha en el contenido disponible.
- Modelo univariante: no admite covariantes ni series multivariantes de forma nativa.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse con datos sintéticos, los sesgos dependerán del proceso de generación.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de predicciones mal calibradas fuera de la distribución de entrenamiento.
- Limitaciones de contexto: aunque admite hasta 32.768 pasos de historial, no se documenta el rendimiento en función de la longitud del contexto.
- Licencia MIT: permite uso comercial sin restricciones adicionales conocidas, pero conviene revisar el informe técnico por si hubiera condiciones adicionales.
- Dependencia de la librería `tafsut`: requiere Python 3.10 o superior y el paquete oficial; no hay soporte documentado para otros runtimes.
- Repositorio con 99 descargas y 0 likes en el momento de la consulta: ecosistema pequeño, menor probabilidad de soporte comunitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tafsut-FM/tafsut-synth
- Informe técnico (arXiv): https://arxiv.org/pdf/2611.38847
- Repositorio del paquete de inferencia: https://github.com/Tafsut-FM/tafsut
- Configuración del checkpoint: https://huggingface.co/Tafsut-FM/tafsut-synth/blob/main/config.json
