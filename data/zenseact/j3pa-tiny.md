# Zenseact/j3pa-tiny

## Resumen

J3PA-Tiny es un codificador auto-supervisado de nubes de puntos LiDAR desarrollado por Zenseact, pensado para generar características genéricas por punto que sirvan a tareas posteriores como segmentación semántica, segmentación panóptica y detección de objetos 3D. Forma parte de la familia J3PA, que incluye también los modelos Small (42,4 M), Large (134,6 M) y 1B (1,01 B); J3PA-Tiny, con 9,78 M de parámetros, se obtiene por destilación del modelo J3PA-1B.

El modelo resuelve el problema de obtener representaciones 3D reutilizables sin etiquetas: sus características pueden usarse congeladas (linear probing) o afinarse para tareas concretas de conducción autónoma. Una innovación destacable es que el tamaño de vóxel se pasa como entrada, de modo que un único modelo cubre vóxeles de 4 a 20 cm; vóxeles mayores aumentan el throughput con un coste menor en rendimiento de tareas posteriores.

La relevancia actual radica en su tamaño reducido (repo de 0,1 GB), su licencia Apache 2.0 y su capacidad de ejecutarse tanto en GPU NVIDIA con kernels Triton en bfloat16 como en CPU en float32 sin Triton, lo que facilita su integración en pipelines de percepción y en entornos sin aceleración dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de nubes de puntos LiDAR con voxelización jerárquica en cinco etapas y atención sobre curvas de relleno del espacio (space-filling curves); código y kernels personalizados incluidos en el repo |
| Parametros totales | 9.784.427 (9,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el input es una nube de N puntos con columnas age, x, y, z, intensity) |
| Tipos de cuantizacion | no disponible; el modelo se ejecuta en bfloat16 (GPU) y float32 (CPU) |
| Idiomas soportados | no disponible (modelo de percepción 3D, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

J3PA es una familia de codificadores LiDAR auto-supervisados que producen características generales para cada punto de un escaneo. El codificador voxeliza los puntos y los procesa en cinco etapas, de modo que los vóxeles de la etapa s son 2^s veces el tamaño de vóxel base. La salida por defecto concatena las características de las cinco etapas, empezando por la más profunda: 256 + 256 + 192 + 128 + 64 = 896 canales por punto, tal como se usa en la evaluación de linear probing del paper. El modelo agrupa la atención mediante curvas de relleno del espacio, cuyo orden se aleatoriza en modo entrenamiento.

J3PA-Tiny se destila a partir de J3PA-1B y, como el resto de modelos destilados, recibe el tamaño de vóxel como entrada, lo que permite cubrir vóxeles de 4 a 20 cm con un solo modelo. El paper asociado (arXiv:2611.35165) describe el enfoque predictivo de aprendizaje auto-supervisado de representaciones 3D sobre nubes de puntos. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Extracción de características por punto para nubes de puntos LiDAR: salida de 896 canales por punto en la configuración por defecto, o subconjuntos de etapas seleccionables.
- Extracción de características por vóxel de la primera etapa, más económica para tareas densas.
- Soporte de tamaño de vóxel configurable como entrada (4 a 20 cm), con un float global o un tensor con un valor por nube.
- Procesamiento por lotes: acepta una lista de nubes y permite dividir las características por nube.
- Entrada multi-sweep mediante la columna age (segundos desde el barrido del punto hasta el barrido más reciente).
- Uso congelado (linear probing) o afinado como cualquier módulo de PyTorch.
- Ejecución en GPU NVIDIA en bfloat16 con kernels Triton o en CPU en float32 sin Triton.
- No dispone de generación de texto, tool calling, capacidades de agente ni capacidades multilingües: es un modelo de representación 3D.

## Casos de uso

- Segmentación semántica de escenas LiDAR: usar las características por punto (896 canales) congeladas y entrenar una cabeza lineal o un decodificador ligero encima, aprovechando que el modelo ya produce representaciones generales sin etiquetas.
- Detección de objetos 3D en conducción autónoma: alimentar un detector con las características por vóxel de la primera etapa, que resultan más económicas para tareas densas.
- Segmentación panóptica: combinar las características por punto con las posiciones medias por vóxel (positions[s]) para agrupar instancias y clases en un mismo pipeline.
- Preprocesado en pipelines de percepción con requisitos de latencia: ajustar el tamaño de vóxel hasta 20 cm para aumentar el throughput con una pérdida menor de rendimiento en la tarea posterior.
- Prototipado en entornos sin GPU: ejecutar el modelo en CPU (aproximadamente 0,8 s por escaneo de nuScenes con 8 núcleos de un Intel Xeon Platinum 8268) para validar pipelines antes de desplegar en GPU.
- Extracción de características multi-sweep: apilar varios barridos con su columna age para dar al codificador información temporal agregada en una sola nube.
- Afinado para dominios específicos de sensor: ajustar el modelo con datos propios de un LiDAR concreto, ya que la intensidad se normaliza a 0-255 y las coordenadas se expresan en metros con ejes x adelante, y izquierda, z arriba.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta datos de latencia: aproximadamente 35 ms por escaneo de nuScenes en una A100 y aproximadamente 0,8 s en CPU con 8 núcleos de un Intel Xeon Platinum 8268, con features que coinciden con las de GPU hasta precisión bfloat16.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con 9,78 M de parámetros, los pesos en bfloat16 ocupan del orden de 20 MB, por lo que la VRAM vendrá dominada por las activaciones de la nube de puntos y el lote.
- GPU recomendadas: NVIDIA A100 (35 ms por escaneo de nuScenes según la model card); cualquier GPU NVIDIA compatible con Triton y bfloat16 debería poder ejecutarlo.
- Cabe en GPU de consumo: sí, por tamaño de parámetros; no se especifican modelos concretos de consumo en la información disponible.
- Opciones de despliegue: transformers con `trust_remote_code=True` (revisión v1.1), en GPU con Triton o en CPU con PyTorch para CPU únicamente; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 35 ms por escaneo en A100 y 0,8 s en CPU (8 núcleos Xeon Platinum 8268); vóxeles mayores aumentan el throughput con un coste menor en rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| J3PA-Tiny | 9,8 M | no disponible | no disponible | Apache 2.0 | Hugging Face (Zenseact/j3pa-tiny) |
| J3PA-Small | 42,4 M | no disponible | no disponible | no disponible | Hugging Face (Zenseact/j3pa-small) |
| J3PA-Large | 134,6 M | no disponible | no disponible | no disponible | Hugging Face (Zenseact/j3pa-large) |
| J3PA-1B | 1,01 B | no disponible | no disponible | no disponible | Hugging Face (Zenseact/j3pa-1b) |

No se dispone de datos de benchmarks ni de especificaciones de licencia de los modelos hermanos en la información proporcionada, por lo que la comparación se limita a los recuentos de parámetros indicados en la model card.

## Limitaciones y advertencias

- Modelo especializado en nubes de puntos LiDAR: no genera texto ni admite entradas lingüísticas, por lo que no debe evaluarse con benchmarks de lenguaje.
- Requiere `trust_remote_code=True` y ejecuta código y kernels personalizados incluidos en el repositorio; conviene revisar y fijar la revisión (v1.1) antes de usarlo en producción.
- El tamaño de vóxel debe estar en el rango de entrenamiento de 4 a 20 cm; fuera de ese rango el comportamiento no está garantizado.
- La entrada exige un formato concreto: tensor float32 de forma (N, 5) con columnas age, x, y, z, intensity, coordenadas en metros con ejes x adelante, y izquierda, z arriba, e intensidad en 0-255.
- En CPU el modelo funciona en float32 y sin Triton, con una latencia de aproximadamente 0,8 s por escaneo, lo que puede ser insuficiente para aplicaciones en tiempo real.
- No se detallan sesgos, tasas de alucinación ni limitaciones idiomáticas en la información disponible; al ser un modelo de representación, los riesgos se trasladan a las tareas posteriores que se construyan sobre sus características.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda conservar el aviso de licencia y la cita del paper.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zenseact/j3pa-tiny
- Paper: https://arxiv.org/abs/2611.35165
- Código: https://github.com/PaulineNasslander/J3PA
- J3PA-Small: https://huggingface.co/Zenseact/j3pa-small
- J3PA-Large: https://huggingface.co/Zenseact/j3pa-large
- J3PA-1B: https://huggingface.co/Zenseact/j3pa-1b
