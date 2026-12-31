# vselvarajijay/Airspace-JEPA

## Resumen

Airspace-JEPA es un modelo de mundo (world model) auto-supervisado basado en la arquitectura Joint Embedding Predictive Architecture (JEPA), desarrollado por vselvarajijay y publicado en Hugging Face bajo acceso restringido. Está especializado en predicción de trayectorias y series temporales de tráfico aéreo a partir de datos ADS-B, un dominio donde los modelos generativos convencionales suelen fallar al modelar la incertidumbre y las dependencias espacio-temporales de vuelos reales.

El modelo cuenta con 47.206.391 parámetros (aproximadamente 47,2 M) y un repositorio de 0,4 GB en formato safetensors con pesos en PyTorch. Su pipeline declarado es `time-series-forecasting` y su licencia es de tipo "research-preview" (research-only), lo que lo orienta a investigación académica y prototipado en lugar de despliegue comercial directo.

Su relevancia actual radica en la combinación de aprendizaje auto-supervisado aplicado a un dominio de infraestructura crítica como la gestión del espacio aéreo, donde la predicción precisa de trayectorias tiene implicaciones directas en seguridad operacional y eficiencia de rutas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Joint Embedding Predictive Architecture (JEPA), auto-supervisada para modelado de mundo |
| Parámetros totales | 47.206.391 (~47,2 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; cuantización a FP16/INT8/INT4 no documentada) |
| Idiomas soportados | No disponible (modelo de series temporales, no de texto) |
| Licencia | Research preview (research-only, `license:other`) |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

Airspace-JEPA sigue el paradigma JEPA, que entrena un codificador para predecir representaciones latentes de contexto futuro en lugar de reconstruir señales de entrada píxel a píxel o token a token. En este caso, el dominio de aplicación es la trayectoria de aeronaves obtenida de señales ADS-B, modelada como series temporales espacio-temporales. El modelo aprende un mundo latente de dinámicas de vuelo que puede usarse para pronóstico de trayectorias, detección de anomalías o planificación.

No se dispone de información detallada sobre el número de tokens o muestras de entrenamiento, la composición del dataset ADS-B utilizado, ni si se aplicaron etapas de ajuste fino supervisado, RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de la propia arquitectura JEPA y su aplicación al dominio aeronáutico.

## Capacidades

- Predicción de trayectorias de aeronaves a partir de observaciones ADS-B.
- Pronóstico de series temporales multivariantes en el dominio del espacio aéreo.
- Modelado auto-supervisado de dinámicas de vuelo en espacio latente.
- Detección potencial de anomalías en patrones de tráfico aéreo (implícita en el aprendizaje de mundo).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no aplica (no es un modelo de lenguaje).
- Capacidades especiales: ninguna documentada adicionalmente.

## Casos de uso

- Predicción de trayectorias a corto y medio plazo en torres de control y centros de gestión de tráfico aéreo: el modelo puede integrarse en sistemas de apoyo a la decisión para anticipar posiciones futuras de aeronaves y detectar conflictos potenciales.
- Detección de anomalías operacionales: usando las representaciones latentes del modelo JEPA, se pueden señalar vuelos con desviaciones atípicas respecto a patrones aprendidos, útil en monitorización de seguridad.
- Planificación de rutas y optimización de tráfico: los pronósticos de trayectoria sirven como entrada para optimizadores de flujo aéreo y gestión de capacidad en aeropuertos.
- Investigación en modelado de mundo aplicado a infraestructura crítica: sirve como referencia para estudiar cómo JEPA transfiere a dominios de series temporales físicas.
- Evaluación de modelos de forecasting en datos ADS-B: puede usarse como baseline en benchmarks académicos de predicción de trayectorias.
- Prototipado de sistemas de alerta temprana: la capacidad de pronosticar desviaciones permite construir demos de alertas tempranas en entornos simulados de tráfico aéreo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tener ~47,2 M de parámetros, en FP32 ocupa aproximadamente 190 MB y en FP16 aproximadamente 95 MB; el repo completo suma 0,4 GB.
- GPU recomendadas: cualquier GPU moderna es suficiente; para entrenamiento o lotes grandes se recomienda A100 o H100, aunque para inferencia bastan GPUs de gama media.
- Cabe en GPU de consumo: sí, en cualquier RTX serie 30/40 o incluso GPUs integradas modernas con al menos ~1 GB libre.
- Opciones de despliegue: PyTorch (transformers o código nativo); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, pues no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Airspace-JEPA | ~47,2 M | No disponible | Series temporales ADS-B | Research preview | Gated en Hugging Face |
| I-JEPA (Meta) | ~300 M (ViT-B) | N/A | Visión | CC BY-NC 4.0 | Abierto |
| V-JEPA (Meta) | ~300 M – 1 B | N/A | Vídeo | CC BY-NC 4.0 | Abierto |
| Modelos de predicción de trayectorias ADS-B clásicos (LSTM/Transformer) | Variable | No disponible | Tráfico aéreo | Variable | Depende del repositorio |

La comparación directa con alternativas del mismo dominio es limitada porque Airspace-JEPA es un modelo de nicho con documentación escasa y acceso restringido.

## Limitaciones y advertencias

- Licencia research-preview: uso comercial restringido o no permitido; revisar los términos exactos antes de cualquier despliegue productivo.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y la evaluación independiente.
- Documentación mínima: no hay detalles sobre datos de entrenamiento, composición del dataset, ni métricas de evaluación, lo que dificulta auditar sesgos o robustez.
- Riesgo de sesgo de dominio: el modelo está entrenado sobre datos ADS-B concretos; su rendimiento en regiones, densidades de tráfico o épocas distintas no está validado.
- Riesgo de alucinación de trayectorias: como modelo predictivo, puede generar pronósticos plausibles pero incorrectos en escenarios anómalos o fuera de distribución.
- Limitaciones de contexto: no se documenta la ventana temporal máxima soportada.
- No apto para uso operacional en aviación real sin validación exhaustiva y certificación correspondiente.

## Enlaces

- Hugging Face: https://huggingface.co/vselvarajijay/Airspace-JEPA
- Paper de I-JEPA (referencia de arquitectura): https://arxiv.org/abs/2301.08243
- Paper de V-JEPA (referencia de arquitectura): https://arxiv.org/abs/2404.13501
