# oberoi12/son-river-sand-pit-detector

## Resumen

El modelo `son-river-sand-pit-detector`, publicado por el usuario oberoi12, es un sistema de segmentación de imágenes satelitales orientado a la detección de pozas de extracción de arena (sand mining pits) en el río Son, en la India. Se construye como un ensamblado de dos modelos que votan por consenso: un ResNet-34 ajustado y un Prithvi-EO-2.0-300M de IBM y NASA con una cabeza de clasificación entrenada. Una celda de 320 m se marca como poza únicamente si ambos modelos coinciden.

El modelo parte de la arquitectura Prithvi-EO-2.0-300M, un transformer de visión para observación de la Tierra, y se especializa en un caso de uso concreto: monitorizar la minería ilegal de arena a partir de imágenes Sentinel-2. Es relevante porque demuestra cómo un modelo fundacional geoespacial puede adaptarse con una cabeza ligera a una tarea de vigilancia ambiental, aunque con limitaciones importantes de generalización.

La ficha se basa en la información pública disponible en Hugging Face y en la model card del autor; muchos datos técnicos no están publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ensemble: ResNet-34 (CNN) + Prithvi-EO-2.0-300M (transformer de visión) con cabeza entrenada |
| Parámetros totales | No disponible (el repo ocupa 0,2 GB; el backbone Prithvi-EO-2.0-300M tiene ~300 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen; entrada de parches Sentinel-2) |
| Tipos de cuantización | No disponible (pesos en media precisión) |
| Idiomas soportados | Inglés (etiquetas y documentación) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ResNet-34 completos y cabezas de Prithvi) |

## Arquitectura y entrenamiento

El sistema combina dos aproximaciones. Por un lado, un ResNet-34 ajustado sobre imágenes Sentinel-2; por otro, el backbone Prithvi-EO-2.0-300M de IBM y NASA, sobre el que se entrena una cabeza pequeña. La decisión final se toma por consenso: una celda de 320 m se clasifica como poza solo si ambos modelos coinciden. El autor publica cinco ejecuciones por modelo (`resnet34_0..4` y `prithvi_head_0..4`), todas con la misma receta de entrenamiento, y los pesos van en media precisión.

La entrada son las bandas B02, B03, B04, B8A, B11 y B12 a 10 m de resolución, con los valores L2A y el desplazamiento de +1000 eliminado. El conjunto de datos de entrenamiento es `oberoi12/india-river-sand-areas`, etiquetado automáticamente por un modelo de IA sin revisión humana. El entrenamiento se realizó sobre un único río (el Son) y un único mes, lo que condiciona fuertemente su generalización.

## Capacidades

- Segmentación de imágenes satelitales para identificar pozas de extracción de arena.
- Clasificación por celdas de 320 m mediante consenso de dos modelos.
- Procesamiento de imágenes Sentinel-2 L2A en seis bandas espectrales.
- Integración con la librería timm.
- No soporta tool calling ni function calling (es un modelo de visión, no un LLM).
- No dispone de modo de razonamiento ni capacidades de agente.
- Capacidades multilingües no aplicables; documentación solo en inglés.

## Casos de uso

- Vigilancia ambiental de minería de arena: el modelo permite generar mapas de pozas en el río Son a partir de imágenes Sentinel-2, facilitando la monitorización periódica de una actividad con impacto ecológico.
- Investigación académica en teledetección: sirve como ejemplo reproducible de ajuste de un modelo fundacional geoespacial (Prithvi-EO-2.0) a una tarea concreta con una cabeza ligera.
- Prototipado de pipelines de detección de cambios: al procesar series temporales de imágenes, puede señalar zonas donde aparecen nuevas pozas entre dos fechas.
- Validación de metodologías de etiquetado automático: el dataset asociado permite estudiar el rendimiento de etiquetas generadas por IA frente a revisión humana.
- Educación y divulgación: el mapa interactivo y el vídeo publicados por el autor facilitan explicar el problema de la minería ilegal de arena con datos abiertos.
- Análisis de falsos positivos en entornos fluviales: útil para estudiar cómo se confunden estanques, minas de carbón, barrancos y lechos rocosos con pozas de arena.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 11 imágenes de test de un tramo del río Son no usado en entrenamiento (54 celdas con poza, 926 celdas limpias):

| Modelo | F1 | Encontradas | Perdidas | Falsas alarmas |
|---|---|---|---|---|
| ResNet-34 | 0,85 | 48 | 6 | 11 |
| Prithvi (cabeza entrenada) | 0,81 | 49 | 5 | 18 |
| Consenso (ambos coinciden) | 0,85 | 48 | 6 | 11 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 0,2 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no especificadas; por tamaño, cualquier GPU con ≥4 GB de VRAM debería ser suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: inferencia directa con timm/PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| son-river-sand-pit-detector | Ensemble CNN + transformer de visión | No disponible (~300 M backbone) | No aplica | Apache 2.0 | Hugging Face |
| Prithvi-EO-2.0-300M (base) | Transformer de visión geoespacial | ~300 M | No aplica | No disponible en la información | Hugging Face (IBM-NASA) |
| ResNet-34 estándar | CNN de clasificación | ~21 M | No aplica | Disponible en torchvision | Ampliamente disponible |

No se dispone de comparativas con otros detectores específicos de minería de arena en la información proporcionada.

## Limitaciones y advertencias

- Entrenado en un único río (Son) y un único mes: en otros ríos marcó 342 lugares, de los que solo 111 eran pozas claras de arena. Requiere revisión visual de cada resultado.
- Estanques, minas de carbón, barrancos y lechos rocosos generan falsas alarmas.
- Las pozas de menos de ~30 m son difíciles de detectar.
- Las etiquetas fueron generadas por un modelo de IA y no han sido verificadas por personas.
- El modelo no dice nada sobre la legalidad de las extracciones; no debe usarse como evidencia contra nadie.
- Riesgo de alucinación y sesgo derivado del etiquetado automático y del entrenamiento en una sola región.
- Uso comercial permitido por la licencia Apache 2.0, pero con las cautelas anteriores sobre fiabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/oberoi12/son-river-sand-pit-detector
- Dataset: https://huggingface.co/datasets/oberoi12/india-river-sand-areas
- Código: https://github.com/ratishoberoi/sand-from-space
- Mapa y vídeo: https://ratishoberoi.github.io/sand-from-space/
- Modelo base: https://huggingface.co/ibm-nasa-geospatial/Prithvi-EO-2.0-300M
