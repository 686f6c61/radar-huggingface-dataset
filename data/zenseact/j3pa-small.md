# Zenseact/j3pa-small

## Resumen

J3PA-Small es un codificador auto-supervisado de nubes de puntos LiDAR desarrollado por Zenseact, pensado para generar características genéricas por punto que sirvan como base para tareas posteriores de percepción en conducción autónoma, como segmentación semántica, segmentación panóptica y detección 3D de objetos. Forma parte de una familia de cuatro modelos (Tiny, Small, Large y 1B), y esta variante concreta se ha obtenido por destilación a partir de J3PA-1B.

El modelo resuelve el problema de disponer de representaciones 3D reutilizables sin necesidad de etiquetar grandes volúmenes de datos LiDAR. Con 42,4 millones de parámetros y un repositorio de solo 0,2 GB, es lo bastante ligero para integrarse en pipelines de investigación y despliegues con requisitos moderados de memoria. Una de sus características diferenciadoras es que acepta el tamaño de vóxel como entrada, de modo que un único conjunto de pesos cubre vóxeles de 4 a 20 cm, permitiendo intercambiar precisión por rendimiento sin cambiar de modelo.

Es relevante ahora porque la familia J3PA se presenta como una alternativa auto-supervisada y de propósito general frente a codificadores LiDAR específicos por tarea, con licencia Apache 2.0 y pesos en safetensors compatibles con la librería transformers. No obstante, conviene señalar que el modelo es un extractor de características, no un generador de texto, y que requiere ejecutar código personalizado del repositorio.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de nubes de puntos LiDAR con voxelización jerárquica en cinco etapas y atención agrupada mediante curvas de llenado del espacio (space-filling curves); detalles completos no disponibles |
| Parametros totales | 42.380.739 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa nubes de puntos de tamaño variable, no secuencias de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo multimodal 3D; no procesa lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

J3PA-Small es un codificador que voxeliza la nube de puntos y la procesa en cinco etapas, donde los vóxeles de la etapa s tienen un tamaño 2^s veces el tamaño de vóxel base. La atención se organiza en grupos definidos por curvas de llenado del espacio, y durante el entrenamiento se aleatoriza el orden de dichas curvas para construir los grupos de atención. El modelo se ha destilado desde J3PA-1B, el miembro de mayor tamaño de la familia, y acepta el tamaño de vóxel como entrada, habiéndose entrenado con valores de 4 a 20 cm.

El entrenamiento es auto-supervisado, en la línea del enfoque predictivo descrito en el artículo asociado (arXiv:2611.35165), aunque la información disponible no detalla el número de tokens ni la composición exacta del dataset. La salida por punto concatena las características de las cinco etapas (704 + 512 + 256 + 128 + 64 = 1664 canales), y también se pueden solicitar etapas concretas o las características por vóxel de la primera etapa, más económicas para tareas densas.

## Capacidades

- Extracción de características por punto para nubes de puntos LiDAR, en el mismo orden que la entrada.
- Extracción de características por vóxel de la primera etapa, útil para tareas densas.
- Soporte de tamaño de vóxel configurable entre 4 y 20 cm, con un único conjunto de pesos.
- Procesamiento por lotes de varias nubes de puntos, con separación posterior de características por nube.
- Entrada con múltiples barridos apilados mediante la columna de edad (age), lo que permite agregar información temporal.
- Uso en modo congelado (frozen) para evaluación por linear probing o con ajuste fino como cualquier módulo de PyTorch.
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Segmentación semántica de escenas LiDAR: usar las características por punto o por vóxel como entrada a una cabeza de segmentación ligera, aprovechando que el modelo ya aporta representaciones ricas sin reentrenar el codificador.
- Detección 3D de objetos: congelar el codificador y entrenar un detector sobre las características de las cinco etapas, reduciendo el coste de anotación frente a un entrenamiento desde cero.
- Segmentación panóptica: emplear las características por vóxel de la primera etapa, más baratas computacionalmente, para tareas densas a resolución fina.
- Preprocesado en pipelines de percepción para vehículos autónomos: integrar el codificador como extractor de características dentro de un sistema mayor, ajustando el tamaño de vóxel para equilibrar latencia y precisión.
- Investigación en representación 3D auto-supervisada: utilizar el modelo como línea base congelada y evaluar mediante linear probing, tal como propone la model card.
- Ajuste fino en dominios específicos: reentrenar el modelo sobre datos propios de un sensor o entorno concreto, aprovechando que se comporta como un módulo PyTorch estándar y que en modo entrenamiento aleatoriza el orden de las curvas de llenado del espacio.
- Prototipado con recursos limitados: al ocupar solo 0,2 GB y 42,4 M de parámetros, es adecuado para experimentación en una única GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 42,4 M de parámetros en float32 los pesos ocupan aproximadamente 170 MB, aunque el consumo real depende del número de puntos y del tamaño de vóxel.
- GPU recomendadas: el ejemplo de la model card usa CUDA; no se especifican modelos concretos de GPU.
- Compatibilidad con GPU de consumo: probable por el reducido tamaño del modelo, aunque no se confirma en la información disponible.
- Opciones de despliegue: librería transformers con `trust_remote_code=True`, ya que el modelo incluye kernels personalizados de GPU que se distribuyen con el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; la model card indica únicamente que tamaños de vóxel mayores ofrecen mayor throughput con un coste menor en rendimiento de tareas posteriores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| J3PA-Tiny | 9,8 M | No aplica | No disponible | Apache 2.0 | Hugging Face |
| J3PA-Small | 42,4 M | No aplica | No disponible | Apache 2.0 | Hugging Face |
| J3PA-Large | 134,6 M | No aplica | No disponible | Apache 2.0 | Hugging Face |
| J3PA-1B | 1,01 B | No aplica | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a codificadores LiDAR de otros autores.

## Limitaciones y advertencias

- Es un extractor de características, no un modelo generativo: no produce texto ni responde a instrucciones.
- Requiere `trust_remote_code=True` y ejecuta kernels personalizados de GPU incluidos en el repositorio, lo que implica revisar y confiar en el código remoto antes de usarlo en producción.
- La entrada debe ser un tensor float32 en CUDA con cinco columnas (age, x, y, z, intensity) y un formato de intensidad concreto (0 a 255); un preprocesado incorrecto degrada los resultados.
- El rendimiento depende del tamaño de vóxel elegido; valores fuera del rango de entrenamiento (4 a 20 cm) no están garantizados.
- No se han publicado datos de sesgos, tasas de alucinación ni evaluación multilingüe, ya que el modelo no opera sobre lenguaje.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las dependencias y los kernels incluidos en el repositorio.
- El número de descargas (67) y de likes (0) es bajo, por lo que la validación por parte de la comunidad es todavía limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zenseact/j3pa-small
- Artículo: https://arxiv.org/abs/2611.35165
- Código: https://github.com/PaulineNasslander/J3PA
- J3PA-Tiny: https://huggingface.co/Zenseact/j3pa-tiny
- J3PA-Large: https://huggingface.co/Zenseact/j3pa-large
- J3PA-1B: https://huggingface.co/Zenseact/j3pa-1b
