# wk666/ContinuLoc

## Resumen

ContinuLoc es un sistema de geo-localización visual para vehículos aéreos no tripulados (UAV) que estima la pose continua de cuatro grados de libertad de una imagen de dron combinando un codificador visual preentrenado con un campo neuronal específico de escena. Lo desarrolla el autor identificado como wk666 y se publica bajo licencia Apache 2.0 en Hugging Face, con un repositorio de 19,5 GB que incluye pesos y configuraciones de reproducción de paper para cuatro escenas.

El modelo no es un modelo de lenguaje: es un componente de inferencia de pose sobre representaciones neuronales de escena (neural fields), orientado a tareas de localización geográfica de UAV. Resuelve el problema de estimar posición y orientación de un dron a partir de una imagen, apoyándose en un campo neuronal entrenado por escena en lugar de en un emparejamiento clásico de imágenes contra un mapa.

La relevancia actual reside en que la geo-localización de UAV con campos neuronales permite inferencia continua de pose, y este release incluye pesos preentrenados y configuraciones reproducibles para cuatro escenas (VisLoc 03, VisLoc 04, Zurich y Zuchwil), lo que facilita la evaluación y replicación por parte de investigadores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador visual preentrenado + campo neuronal específico de escena (neural field) para inferencia de pose continua de 4 grados de libertad |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de imagen) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no aplica; entrada visual) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (repo de 19,5 GB con directorios de pesos y bundle de reproducción) |

## Arquitectura y entrenamiento

ContinuLoc combina un codificador visual preentrenado con un campo neuronal específico de escena para estimar la pose continua de cuatro grados de libertad de una imagen de UAV. La inferencia se realiza sobre representaciones neuronales de escena, lo que permite una estimación continua en lugar de discreta. El release incluye dos grupos de experimentos, ambos con división por intervalos (interval split) y filtrado de escala MAD.

Los datos de entrenamiento provienen del dataset ContinuScenes, con configuraciones de partición train/test de 80/20 para las escenas VisLoc 03 y 04, y de 90/10 para Zurich y Zuchwil. No se especifican en la información disponible el número de tokens, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables a este tipo de modelo). Tampoco se detallan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Estimación de pose continua de cuatro grados de libertad de una imagen de UAV.
- Geo-localización visual sobre campos neuronales específicos de escena.
- Inferencia con codificador visual preentrenado.
- Reproducción de experimentos de paper para cuatro escenas (VisLoc 03, VisLoc 04, Zurich, Zuchwil).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (entrada visual).
- Capacidades especiales: inferencia de pose continua sobre neural fields; no se documentan modos de pensamiento, visión adicional ni audio.

## Casos de uso

- Navegación de UAV en entornos conocidos: el sistema estima la pose de 4 grados de libertad de la imagen del dron contra un campo neuronal de escena, útil para posicionamiento en zonas previamente modeladas (VisLoc, Zurich, Zuchwil).
- Reproducción de investigación en geo-localización: el bundle de reproducción y las configuraciones por escena permiten replicar los resultados del paper con divisiones train/test definidas (80/20 y 90/10).
- Evaluación comparativa de métodos de localización: al liberar pesos y splits, sirve como referencia para comparar codificadores visuales y campos neuronales en tareas de pose.
- Inspección y monitorización aérea: con un campo neuronal de la zona de operación, el dron puede localizarse de forma continua durante vuelos de inspección.
- Desarrollo de pipelines de percepción para UAV: integración del codificador visual y el campo neuronal en sistemas de estimación de pose en tiempo de inferencia.
- Docencia y experimentación: el tamaño del repo (19,5 GB) y la estructura por escenas permiten estudiar el flujo completo de entrenamiento e inferencia sobre datos de ContinuScenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: el repositorio de código de ContinuLoc (GitHub) para entorno e instrucciones de inferencia; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ContinuLoc | no disponible | no aplica | no disponible | apache-2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo es específico de escena: requiere un campo neuronal entrenado para cada zona (VisLoc 03/04, Zurich, Zuchwil), por lo que no generaliza a escenas no modeladas.
- No es un modelo de lenguaje ni un modelo multimodal general; no admite entradas de texto ni tareas de generación.
- No se documentan sesgos conocidos, pero al depender de datos de dron y de escenas concretas, el rendimiento puede degradarse fuera de las condiciones de captura del dataset.
- Riesgo de alucinación no aplicable en el sentido de generación de texto; sí existe riesgo de estimaciones de pose erróneas en zonas con poca cobertura del campo neuronal.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las licencias de los datos de ContinuScenes y de los codificadores visuales preentrenados utilizados.
- Para producción se requiere el release de código con soporte de bundle de reproducción; sin él, el bundle no es ejecutable.
- No se especifican limitaciones de contexto o idioma por no aplicar a este tipo de modelo.

## Enlaces

- Hugging Face: https://huggingface.co/wk666/ContinuLoc
- Dataset ContinuScenes: https://huggingface.co/datasets/wk666/ContinuScenes
- Repositorio de código: https://github.com/ZhouWeikun/ContinuLoc
- Pesos VisLoc (visloc_interval_train80_mad): https://huggingface.co/wk666/ContinuLoc/tree/main/visloc_interval_train80_mad
- Pesos Wingtra (wingtra_interval_train90_mad): https://huggingface.co/wk666/ContinuLoc/tree/main/wingtra_interval_train90_mad
- Bundle de reproducción: https://huggingface.co/wk666/ContinuLoc/tree/main/paper_reproduction_bundle
