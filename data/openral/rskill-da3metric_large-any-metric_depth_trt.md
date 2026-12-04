# OpenRAL/rskill-da3metric_large-any-metric_depth_trt

## Resumen

rskill-da3metric_large-any-metric_depth_trt es una skill de estimación de profundidad monocular métrica empaquetada dentro del ecosistema OpenRAL, un marco orientado a dotar de habilidades perceptivas a sistemas robóticos y agentes. El modelo se publica como un artefacto reutilizable (rskill) que actúa en el rol s1 dentro de una pipeline de percepción, y está diseñado para funcionar con cualquier embodiment, es decir, sin estar atado a una plataforma robótica concreta.

La nomenclatura indica que se deriva de Depth Anything 3 en su variante métrica large, adaptada para producir profundidad absoluta en unidades del mundo real en lugar de profundidad relativa. El sufijo trt sugiere una exportación optimizada para TensorRT, orientada a inferencia de baja latencia en GPUs. El modelo acepta entradas de cualquier resolución y se distribuye bajo licencia Apache 2.0, aunque con acceso restringido que requiere aceptar condiciones en Hugging Face.

Por su naturaleza de skill especializada y su publicación muy reciente (diciembre de 2026), la información pública disponible es limitada: no se detallan parámetros, contexto de entrenamiento ni resultados de benchmarks en la información proporcionada. Es relevante para quienes construyen stacks de robótica o percepción 3D que necesiten profundidad métrica densa a partir de una sola imagen, con despliegue optimizado en GPU.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Depth Anything 3, variante métrica; familia transformer de estimación de profundidad) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (exportación orientada a TensorRT, precisión no especificada) |
| Idiomas soportados | en (etiqueta de idioma del repositorio) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (sufijo trt sugiere artefacto TensorRT; no confirmado) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna en la información proporcionada. Por la nomenclatura y el pipeline declarado (depth-estimation), se trata de un estimador de profundidad monocular denso de la familia Depth Anything 3 en su variante métrica large, que produce mapas de profundidad absoluta. El sufijo trt apunta a una conversión a TensorRT para despliegue optimizado.

Tampoco se especifican datos de entrenamiento (número de tokens o imágenes, composición del dataset, uso de RLHF/DPO, que en un modelo de visión no aplicaría del mismo modo). No se han publicado detalles sobre innovaciones técnicas como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Estimación de profundidad monocular densa a partir de una sola imagen RGB.
- Profundidad métrica (absoluta, en unidades del mundo real) frente a profundidad relativa.
- Entrada de resolución arbitraria ("any" en el nombre), sin reescalado fijo obligatorio.
- Independiente del embodiment: usable en cualquier plataforma robótica o agente.
- Rol s1 dentro de una pipeline de skills OpenRAL, pensada para encadenarse con otras habilidades.
- Optimización para inferencia en GPU vía TensorRT (según el sufijo trt).
- No se documentan capacidades de texto, tool calling, agentes multi-paso ni multilingüismo más allá de la etiqueta en.

## Casos de uso

- Navegación robótica: el modelo genera mapas de profundidad métrica que permiten a un robot móvil estimar distancias reales a obstáculos y planificar trayectorias evitando colisiones, sin depender de sensores LiDAR.
- Reconstrucción 3D y fotogrametría: a partir de imágenes individuales se obtienen nubes de puntos métricas que pueden fusionarse en pipelines de reconstrucción de escenas para gemelos digitales o inspección.
- Manipulación robótica: la profundidad absoluta permite calcular la posición 3D de objetos para tareas de agarre y pick-and-place con cámaras monoculares de bajo coste.
- Realidad aumentada: inserción de objetos virtuales con oclusión y escala correctas al conocer la profundidad métrica de la escena capturada por la cámara del dispositivo.
- Automoción y ADAS: estimación de distancia a peatones, vehículos y bordillos desde una cámara frontal como canal redundante o de bajo coste frente a otros sensores.
- Inspección industrial y drones: cálculo de distancias a superficies y estructuras en vuelo o inspección, aprovechando la inferencia TensorRT para operar en tiempo real en GPUs embarcadas.
- Generación de datos sintéticos y etiquetado: uso del modelo para anotar automáticamente profundidad en grandes volúmenes de imágenes y alimentar otros modelos de percepción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifican parámetros ni precisión del artefacto TensorRT).
- GPU recomendadas: no disponible; por la exportación a TensorRT se espera despliegue en GPUs NVIDIA (desde RTX hasta A100/H100), pero no se confirma.
- Compatibilidad con GPU de consumo: no confirmada; dependerá del tamaño real del modelo, que no se detalla.
- Opciones de despliegue: TensorRT (por el sufijo trt); no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de visión de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo de profundidad | Licencia | Disponibilidad |
|---|---|---|---|---|
| rskill-da3metric_large-any-metric_depth_trt | no disponible | Métrica monocular | apache-2.0 | Gated en Hugging Face |
| Depth Anything 3 (variante métrica) | no disponible | Métrica monocular | no disponible | Repositorio público |
| Depth Anything V2 (metric) | no disponible | Métrica monocular | no disponible | Repositorio público |
| MiDaS / DPT | no disponible | Relativa (mayoritariamente) | no disponible | Repositorio público |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparativa se limita a categoría y licencia.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Información técnica escasa: no se publican número de parámetros, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su calidad frente a alternativas.
- Modelo de visión: no procesa texto ni mantiene conversaciones; no debe tratarse como un LLM.
- Profundidad métrica dependiente de calibración: los estimadores métricos monoculares pueden degradarse ante dominios visuales distintos al de entrenamiento (iluminación, sensores, escalas).
- Riesgo de error en escenas ambiguas: superficies reflectantes, texturas repetitivas o baja iluminación pueden producir mapas de profundidad inexactos.
- Uso comercial: la licencia Apache 2.0 lo permite, pero conviene verificar las condiciones adicionales del acceso gated.
- Idioma: la etiqueta del repositorio es únicamente en, sin documentación multilingüe declarada.
- Fecha de publicación muy reciente y sin adopción (0 descargas, 0 likes): madurez y soporte comunitario no contrastados.

## Enlaces

- Hugging Face: https://huggingface.co/OpenRAL/rskill-da3metric_large-any-metric_depth_trt
- Paper referenciado (arXiv): https://arxiv.org/abs/2511.10647
