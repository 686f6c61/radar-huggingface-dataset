# nibagon/rc-kit-yolo-perception

## Resumen

rc-kit-yolo-perception es un conjunto de pesos de percepción publicado por el usuario nibagon dentro del proyecto Reality Check, un pipeline de robótica que combina percepción visual y refinamiento geométrico para manipulación de piezas. El repositorio no contiene un modelo de lenguaje ni un transformer generativo: agrupa dos componentes separados, un clasificador de píxeles basado en random forest con calibración de cámara de objetivo, y un detector YOLO11s-pose de 14 clases ajustado para localizar y estimar la pose de piezas del kit SimReady Hardware. Está pensado para montarse en modo de solo lectura en la ruta `/weights` del repositorio de código `nibagon/starter`, en las ramas `devin/c64-yolo-mesh` y `devin/c64-yolo-mesh-16de`.

El interés del artefacto es acotado y muy específico: sirve como pieza de percepción dentro de una arquitectura de "c64 perception + YOLO box-first lists + projected-mesh refiner", es decir, detección de cajas delimitadoras primero y refinamiento posterior mediante malla proyectada. No es un modelo de propósito general ni compite con los modelos fundacionales que suelen revisarse en este blog; es un artefacto de pesos para un pipeline concreto, con licencia AGPL-3.0 y un tamaño de repositorio de 0,1 GB.

La relevancia práctica depende enteramente de que el usuario trabaje con el stack Reality Check y con las trece piezas del kit SimReady Hardware. Fuera de ese contexto, el valor es limitado, ya que el detector está ajustado sobre 8.166 renders de esas piezas concretas y el clasificador de píxeles está entrenado para la cámara de objetivo del pipeline. La información publicada es escasa: no hay model card detallada, ni métricas, ni especificaciones de entrenamiento más allá de la descripción del ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos componentes: clasificador de píxeles con random forest y detector YOLO11s-pose (14 clases) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de percepción visual, no generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | no disponible (el repositorio contiene los directorios `part_masks_v1/` y `yolo_pose/`) |

## Arquitectura y entrenamiento

El repositorio agrupa dos bloques. El primero, `part_masks_v1/`, contiene un clasificador de píxeles basado en random forest junto con la calibración de la cámara de objetivo, procedente de `Shawn404/realitycheck-policy` en el commit `97c43f4`. El segundo, `yolo_pose/`, es un detector YOLO11s-pose de 14 clases, derivado de `nibagon/rc-modular-perception` en el commit `806fd58` y ajustado durante 15 épocas sobre 8.166 renders de las trece piezas del kit SimReady Hardware, generados a partir de tareas públicas y aleatorias.

La innovación declarada no está en la arquitectura del detector, que es un YOLO11 en variante small con cabeza de pose, sino en la composición del pipeline: percepción basada en c64, generación de listas de cajas "box-first" y un refinador de malla proyectada. No se detallan en la información disponible la composición exacta del dataset, el esquema de aumento de datos, la función de pérdida ni si hubo etapas de ajuste adicionales. Tampoco se especifica el número de parámetros del detector ni el coste de inferencia.

## Capacidades

- Detección de objetos con estimación de pose (keypoints) sobre 14 clases correspondientes a piezas del kit SimReady Hardware.
- Segmentación o clasificación por píxel mediante random forest, orientada a generar máscaras de piezas.
- Calibración de cámara de objetivo para proyectar detecciones al espacio del pipeline.
- Integración con el refinador de malla proyectada del stack Reality Check para obtener poses geométricamente consistentes.
- Generación de listas de cajas delimitadoras en el orden "box-first" que espera el pipeline.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: no es un modelo de lenguaje.
- Capacidades multilingües: no aplica.

## Casos de uso

- Manipulación robótica de piezas del kit SimReady Hardware: el detector localiza cada pieza y estima su pose, y el refinador de malla proyectada corrige la orientación antes de que el planificador genere la trayectoria de agarre.
- Pick-and-place en entornos simulados: al estar entrenado sobre renders, encaja de forma natural en pipelines de simulación a realidad (sim-to-real) donde las piezas son las trece del kit.
- Generación de máscaras de piezas para segmentación: el clasificador de píxeles de `part_masks_v1/` permite separar cada componente de la escena antes de pasarla al detector de poses.
- Calibración de cámara en montajes de laboratorio: el bloque de calibración de la cámara de objetivo se puede reutilizar para alinear la percepción con el marco del robot.
- Evaluación de políticas de percepción: al estar montado en solo lectura en `/weights`, sirve como referencia fija para comparar variantes del pipeline en las ramas `devin/c64-yolo-mesh` y `devin/c64-yolo-mesh-16de`.
- Prototipado de pipelines de percepción modular: la separación entre máscaras, detección de cajas y refinamiento de malla permite sustituir cada bloque de forma independiente durante el desarrollo.
- Docencia o experimentación con YOLO11-pose en robótica: el ajuste fino sobre 8.166 renders de 13 clases sirve como ejemplo reproducible de adaptación de un detector de pose a un dominio acotado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,1 GB, lo que sugiere que el detector y el clasificador caben holgadamente en memoria de GPU de consumo, pero no se publica el desglose por componente.
- GPU recomendadas: no disponible. Por el tamaño del artefacto, es plausible que una GPU de consumo media sea suficiente, pero no hay datos que lo confirmen.
- ¿Cabe en GPU de consumo? No confirmado; el tamaño del repositorio es compatible con ello, pero se desconoce el peso real de los pesos del detector.
- Opciones de despliegue: el artefacto está pensado para montarse en solo lectura en `/weights` dentro del stack `nibagon/starter`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de percepción visual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rc-kit-yolo-perception | YOLO11s-pose + random forest | no disponible | no aplica | AGPL-3.0 | Hugging Face |
| YOLO11s-pose (Ultralytics) | Detector de pose genérico | no disponible en la información | no aplica | AGPL-3.0 (Ultralytics) | Público |
| rc-modular-perception (nibagon) | Detector de percepción modular | no disponible | no aplica | no disponible | Hugging Face |

La comparación con alternativas genéricas es limitada: el valor de este repositorio está en el ajuste fino sobre las trece piezas del kit SimReady y en su integración con el pipeline Reality Check, no en métricas absolutas. No se dispone de datos de rendimiento para establecer una comparación cuantitativa con otros detectores de pose.

## Limitaciones y advertencias

- El detector está ajustado exclusivamente sobre 8.166 renders de las trece piezas del kit SimReady Hardware; generalizará mal a objetos, iluminaciones o cámaras distintas.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes. Cualquier expectativa en ese sentido es un error de categoría.
- La licencia AGPL-3.0 impone obligaciones copyleft fuertes: el uso en servicios en red puede requerir la publicación del código derivado. Conviene revisarlo antes de integrarlo en un producto comercial.
- El repositorio declara descargas y likes nulos y una model card mínima; no hay evidencia de validación externa ni de mantenimiento continuado.
- El clasificador de píxeles depende de la calibración de la cámara de objetivo; un cambio de montaje o de óptica invalidará las máscaras.
- No se documentan sesgos, tasas de alucinación ni límites de contexto porque no aplican a este tipo de artefacto, pero tampoco se documentan métricas de precisión, recall o error de pose.
- Riesgo de desalineación entre la versión de los pesos y las ramas del repositorio `nibagon/starter`: el artefacto está atado a commits concretos y puede quedar obsoleto si el pipeline evoluciona.

## Enlaces

- Hugging Face: https://huggingface.co/nibagon/rc-kit-yolo-perception
- Repositorio del pipeline: https://github.com/nibagon/starter (ramas `devin/c64-yolo-mesh` y `devin/c64-yolo-mesh-16de`)
- Modelo base del detector: https://huggingface.co/nibagon/rc-modular-perception (commit `806fd58`)
- Política de referencia: `Shawn404/realitycheck-policy` (commit `97c43f4`), sin URL directa en la información disponible
- Repositorio de Ultralytics YOLO11: https://github.com/ultralytics/ultralytics (no citado en la model card, referencia del detector base)
