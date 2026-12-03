# Tafsut-FM/tafsut-gift

## Resumen

Tafsut-GIFT es un modelo de prediccion probabilistica de series temporales univariantes desarrollado por Tafsut-FM. Dado el historial de una serie, predice en cada paso futuro una mediana y ocho cuantiles circundantes (del decil 0,1 al 0,9), expresados en las mismas unidades que la entrada. El modelo se preentreno sobre series sinteticas y posteriormente se adapto sobre ventanas reales y sinteticas; el sufijo GIFT identifica las reglas empleadas para seleccionar los datos reales de cara a la evaluacion zero-shot en GIFT-Eval.

La arquitectura es un encoder Transformer de 14 bloques con anchura 768, atencion bidireccional con puertas (gated) y embeddings posicionales rotatorios, que procesa la historia agrupada en parches no solapados de 16 pasos. Con 102,9 millones de parametros en el checkpoint liberado (incluida la cabeza de cuantiles extendida), acepta hasta 32.768 pasos de historial y emite hasta 1.024 pasos futuros en un unico forward pass, lo que cubre horizontes largos sin ajuste especifico por tarea.

Su relevancia actual reside en la combinacion de contexto muy largo, salida probabilistica nativa y capacidad zero-shot sobre dominios diversos (carga electrica, trafico, actividad hospitalaria, generacion solar, natalidad), con licencia MIT y un paquete de inferencia propio. Es una alternativa ligera y desplegable en CPU frente a enfoques de forecasting que requieren ajuste por serie o infraestructura GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de 14 bloques, anchura 768, atencion bidireccional con puertas y RoPE, parches de 16 pasos |
| Parametros totales | 102.904.770 (102,9 M, incluye cabeza de cuantiles extendida) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 32.768 pasos de historial de entrada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de series temporales, sin entrada de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `tafsut`, PyTorch) |

## Arquitectura y entrenamiento

El modelo normaliza cada serie usando su historial observado y divide la entrada en parches no solapados de 16 pasos. Cada parche historico codifica valores, mascaras de observacion y tiempo relativo. El encoder procesa estos parches junto con parches futuros en blanco (y un token de registro aprendido), de modo que puede pronosticar todo el horizonte en una sola pasada; despues desnormaliza los cuantiles a la escala original. La atencion usa 12 cabezas de anchura 64, con embeddings posicionales rotatorios y self-attention bidireccional con puertas. La anchura del feed-forward SwiGLU es 2.048. La cabeza de salida produce nueve cuantiles por paso, hasta 1.024 pasos futuros.

El checkpoint liberado tiene 102,9 M de parametros, mientras que el informe tecnico cifra en 102,7 M el backbone entrenado para predecir los percentiles 10, 50 y 90; la cabeza extendida conserva la mediana de ese backbone y aprende los ocho deciles restantes. El preentrenamiento se realizo sobre series sinteticas y la adaptacion sobre ventanas reales y sinteticas. El sufijo GIFT indica que se excluyo el split oficial de entrenamiento de GIFT-Eval en la seleccion de datos reales, lo que permite una evaluacion zero-shot limpia. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables de forma convencional a este dominio).

## Capacidades

- Pronostico probabilistico univariante: mediana mas ocho cuantiles (deciles 0,1 a 0,9) por cada paso futuro.
- Manejo nativo de valores faltantes mediante `NaN` o mascara de contexto (`context_mask`).
- Contexto de historial muy largo (hasta 32.768 pasos) y horizonte de hasta 1.024 pasos en un unico forward pass.
- Prediccion zero-shot sin ajuste por tarea, con normalizacion automatica por serie.
- Entrada por lotes con forma `(batch, time)` y salida `(batch, horizon, 9)`.
- Ejecucion en CPU o GPU mediante el paquete `tafsut` y carga offline desde directorio local.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues: es un modelo puramente numerico de series temporales.

## Casos de uso

- Prevision de demanda energetica: con hasta 32.768 pasos de historial horario, el modelo puede pronosticar carga electrica a varios dias vista con intervalos de incertidumbre utiles para planificacion de red.
- Gestion de trafico: prediccion de aforos o tiempos de viaje con bandas del 60% y 80%, adecuada para sistemas de alerta temprana y enrutamiento dinamico.
- Planificacion hospitalaria: pronostico de actividad asistencial (ingresos, ocupacion) a partir de series historicas, aprovechando la robustez zero-shot en dominios sin ajuste previo.
- Generacion solar renovable: estimacion de produccion fotovoltaica horaria con cuantiles para dimensionar reservas y gestionar desvíos respecto a la prevision central.
- Demanda minorista e inventario: prevision de ventas diarias o semanales con intervalos que informan decisiones de stock y reposicion.
- Series demograficas y socioeconomicas: proyeccion de indicadores como natalidad o metricas publicas con incertidumbre cuantificada, sin entrenamiento adicional.
- Deteccion de anomalias: comparar observaciones reales con las bandas de cuantiles predichas para marcar desviaciones significativas en monitorizacion industrial o de servicios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluacion zero-shot sobre GIFT-Eval (16 conjuntos de datos, con ejemplos de carga electrica, trafico de Seattle, actividad hospitalaria, generacion solar y natalidad en EE. UU.), pero no incluye cifras numericas de metricas como MASE, CRPS o similares.

## Requisitos de hardware

- VRAM estimada para inferencia: con 102,9 M de parametros en precision completa (fp32) el peso ronda los 0,4 GB; en fp16 aproximadamente 0,2 GB. El repo ocupa 0,4 GB.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo es muy ligero. No requiere A100 ni H100.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4090, etc.) y tambien en CPU, como demuestra el ejemplo de la model card con `device="cpu"`.
- Opciones de despliegue: paquete oficial `tafsut` (version 0.2.0, Python 3.10+), con carga desde Hub o desde checkpoint local para uso offline. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Modelo univariante: pronostica una sola serie; no modela covariable ni correlaciones entre series de forma nativa.
- Solo salida numerica: no procesa texto, imagenes ni audio, y no dispone de capacidades multilingues.
- Riesgo de extrapolacion fuera de distribucion: al haberse adaptado sobre ventanas reales y sinteticas concretas, el rendimiento puede degradarse en dominios o frecuencias poco representados.
- Incertidumbre calibrada solo hasta donde permiten los datos: los cuantiles son estimaciones y pueden no cubrir eventos extremos o cambios estructurales.
- Ausencia de cifras publicas de benchmarks en la informacion disponible, lo que limita la comparacion objetiva con alternativas.
- Licencia MIT: permite uso comercial, pero conviene revisar el informe tecnico y las dependencias del paquete `tafsut` antes de produccion.
- Requiere gestionar valores faltantes explicitamente (`NaN` o mascara) para obtener resultados correctos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tafsut-FM/tafsut-gift
- Informe tecnico (arXiv): https://arxiv.org/pdf/2611.38847
- Paquete de inferencia (GitHub): https://github.com/Tafsut-FM/tafsut
- Configuracion del checkpoint: https://huggingface.co/Tafsut-FM/tafsut-gift/blob/main/config.json
