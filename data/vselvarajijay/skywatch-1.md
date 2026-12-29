# vselvarajijay/skywatch-1

## Resumen

Skywatch-1 es un modelo de series temporales orientado a la predicción de trayectorias de tráfico aéreo, desarrollado por el usuario vselvarajijay y publicado en Hugging Face bajo el pipeline `time-series-forecasting`. Emplea una arquitectura de tipo JEPA (Joint Embedding Predictive Architecture) con aprendizaje autosupervisado, un enfoque de modelado del mundo (world model) que aprende representaciones latentes del espacio aéreo en lugar de reconstruir directamente las señales de entrada. El modelo está especializado en datos ADS-B, la tecnología de radiodifusión que emiten las aeronaves para reportar su posición, altitud y velocidad.

Con 47.206.391 parámetros y un repositorio de 0,4 GB, Skywatch-1 es un modelo compacto pensado para investigación más que para despliegue comercial a gran escala. Su relevancia actual radica en la creciente demanda de sistemas de predicción de trayectorias para gestión del espacio aéreo, planificación de rutas y análisis de congestión, donde los enfoques autosupervisados permiten aprovechar grandes volúmenes de trazas ADS-B sin necesidad de etiquetado manual. El acceso está restringido (gated) y la licencia es de tipo "research-preview" con cláusula `license:other`, lo que condiciona su uso a la aceptación previa de condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JEPA (Joint Embedding Predictive Architecture), aprendizaje autosupervisado |
| Parametros totales | 47.206.391 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (modelo de series temporales, no de texto) |
| Licencia | research-preview (license:other) |
| Formato de pesos | safetensors (PyTorch) |
| Tamano del repositorio | 0.4 GB |
| Pipeline | time-series-forecasting |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

Skywatch-1 se basa en JEPA, una familia de arquitecturas de modelado del mundo que predicen representaciones latentes de estados futuros en lugar de reconstruir las observaciones brutas. En el contexto de tráfico aéreo, esto implica aprender un espacio latente donde las trayectorias de aeronaves se codifican de forma compacta y predecible, lo que suele mejorar la generalización y la eficiencia computacional frente a modelos generativos que reconstruyen secuencias completas. El entrenamiento es autosupervisado, aprovechando las trazas ADS-B como señal de supervisión sin etiquetas manuales.

No se dispone de información detallada sobre el número de tokens o pasos de entrenamiento, la composición exacta del dataset, ni sobre el uso de técnicas de ajuste como RLHF o DPO (poco habituales en modelos de series temporales). Tampoco se documentan innovaciones específicas como decodificación especulativa o atención lineal. El modelo está etiquetado con los conceptos `world-model`, `aviation`, `ads-b`, `air-traffic` y `trajectory-forecasting`, lo que confirma su dominio de aplicación.

## Capacidades

- Predicción de trayectorias de aeronaves a partir de secuencias de datos ADS-B (posición, altitud, velocidad y rumbo).
- Modelado de series temporales con enfoque de world model mediante representaciones latentes.
- Aprendizaje autosupervisado, lo que facilita el ajuste con datos no etiquetados de tráfico aéreo.
- Análisis de tráfico aéreo y detección de patrones de congestión o desviaciones.
- Integración en pipelines de forecasting mediante la librería PyTorch y pesos en safetensors.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni multilingüismo.

## Casos de uso

- Predicción de trayectorias para gestión del espacio aéreo: el modelo proyecta posiciones futuras de aeronaves a partir de trazas ADS-B, útil para planificación de sectores y detección temprana de conflictos.
- Análisis de congestión en rutas: al pronosticar la evolución de múltiples trayectorias, permite identificar cuellos de botella en corredores aéreos y optimizar la asignación de niveles de vuelo.
- Investigación en modelos del mundo para series temporales: sirve como referencia para estudiar cómo las arquitecturas JEPA se comportan en dominios físicos con dinámicas complejas.
- Detección de anomalías en trazas: comparando la trayectoria predicha con la observada, se pueden señalar desviaciones relevantes para monitorización operativa.
- Simulación y aumento de datos para entrenamiento de sistemas ATC: las trayectorias generadas pueden emplearse para ampliar datasets de entrenamiento de otros modelos de tráfico aéreo.
- Análisis retrospectivo de incidentes: reconstruir y proyectar trayectorias para entender la evolución de un evento y evaluar alternativas de maniobra.
- Docencia y prototipado en aviación digital: modelo compacto (47M de parámetros) adecuado para experimentos académicos sin grandes recursos de cómputo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 47,2 millones de parámetros en precisión completa (fp32), el modelo ocupa aproximadamente 189 MB de pesos; en fp16 unos 95 MB. La VRAM total dependerá de la longitud de las secuencias de entrada, no disponible en la información proporcionada.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM debería ser suficiente para inferencia en fp16, incluyendo GTX 1660, RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de GPUs consumer modernas, dado el reducido tamaño del modelo.
- Opciones de despliegue: PyTorch nativo (el repo incluye pesos safetensors); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Skywatch-1 | 47,2 M | No disponible | Predicción de trayectorias ADS-B | research-preview (other) | Gated en Hugging Face |
| Alternativas JEPA para series temporales | No disponible | No disponible | Series temporales genéricas | Variable | No disponible |
| Modelos de forecasting de tráfico aéreo (p. ej. basados en LSTM/Transformer) | No disponible | No disponible | Predicción de trayectorias | Variable | No disponible |

No se dispone de información suficiente para establecer una comparativa cuantitativa con modelos concretos de la misma categoría; los datos de benchmarks y de modelos comparables no están publicados en la información disponible.

## Limitaciones y advertencias

- Licencia "research-preview" con cláusula `license:other`: el uso comercial no está garantizado y requiere revisar los términos completos y aceptar las condiciones de acceso (modelo gated).
- Acceso restringido: es necesario solicitar acceso en Hugging Face antes de descargar los pesos.
- Especialización de dominio: el modelo está orientado a datos ADS-B y aviación; su utilidad fuera de ese dominio no está documentada.
- Riesgo de alucinación en el sentido de predicciones plausibles pero incorrectas: como todo modelo de forecasting, puede generar trayectorias verosímiles que no reflejen la dinámica real, especialmente ante maniobras atípicas o datos de entrada ruidosos.
- Sin información sobre sesgos: no se documentan sesgos conocidos, pero la ausencia de datos sobre la composición del dataset impide evaluar su cobertura geográfica o temporal.
- Longitud de contexto no disponible: se desconoce cuántas observaciones pasadas puede procesar el modelo para condicionar la predicción.
- No apto para uso operativo crítico sin validación: no hay benchmarks publicados que respalden su fiabilidad en producción.
- Idiomas: al ser un modelo de series temporales, la dimensión lingüística no aplica; no se documentan capacidades multilingües.

## Enlaces

- Hugging Face: https://huggingface.co/vselvarajijay/skywatch-1
