# nvidia/FoundationFlow

## Resumen

FoundationFlow es un modelo de estimación de flujo de escena (scene flow) y flujo óptico con entrada RGB-D, desarrollado por NVIDIA y publicado en Hugging Face bajo el identificador `nvidia/FoundationFlow`. Está orientado a robótica y percepción 3D: su tarea es recuperar el movimiento denso en 3D de una escena a partir de pares de imágenes con profundidad, algo crítico para manipulación, navegación y seguimiento de objetos en entornos dinámicos.

El modelo se distribuye en un repositorio de 1,3 GB con licencia `nvidia-license` (marcada como `other` en Hugging Face) y acceso restringido (gated), por lo que es necesario aceptar las condiciones de uso antes de descargarlo. La librería asociada es `foundationflow`, lo que indica un stack de inferencia propio en lugar de una integración estándar de transformers. La información pública disponible no detalla la arquitectura interna, el número de parámetros ni la longitud de contexto.

Su relevancia radica en que NVIDIA lo publica como modelo fundacional para flujo de escena, una tarea donde históricamente los métodos han sido específicos por dominio y dataset; un modelo de propósito general con pesos abiertos y pipeline de robótica facilita integrarlo en pipelines de percepción sin entrenamiento desde cero. No obstante, la documentación pública disponible es mínima y muchos datos técnicos deben consultarse en el paper asociado (arXiv:2612.02196).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | nvidia-license (marcada como `other` en Hugging Face) |
| Formato de pesos | no disponible (repositorio de 1,3 GB en la librería `foundationflow`) |

Datos adicionales del repositorio: tamaño del repo 1,3 GB, pipeline `robotics`, biblioteca `foundationflow`, acceso restringido (gated), 13 likes, 0 descargas en el momento de la consulta, creado el 2026-11-12 y actualizado el 2026-12-23.

## Arquitectura y entrenamiento

No se ha publicado en la información disponible una descripción detallada de la arquitectura de FoundationFlow. Los tags del repositorio indican que el modelo opera sobre escena con flujo óptico y RGB-D (`scene-flow`, `optical-flow`, `rgb-d`), lo que implica una red de visión que toma como entrada pares de imágenes y mapas de profundidad y predice campos de movimiento denso en 3D. Se desconoce si emplea un backbone transformer, una arquitectura convolucional o un diseño híbrido, así como el número de parámetros.

Tampoco hay datos disponibles sobre el volumen de entrenamiento, la composición del dataset, el uso de RLHF o DPO (poco habitual en modelos de visión) ni innovaciones técnicas concretas como decodificación especulativa o atención lineal. El paper referenciado en los tags (arXiv:2612.02196) es la fuente indicada para obtener estos detalles.

## Capacidades

- Estimación de flujo de escena (scene flow) denso a partir de entradas RGB-D.
- Estimación de flujo óptico entre pares de imágenes.
- Procesamiento de información de profundidad (RGB-D), lo que permite reconstrucción y movimiento en 3D.
- Aplicación en robótica: percepción de movimiento de objetos y del propio robot en el entorno.
- Integración mediante la librería `foundationflow` y el pipeline `robotics` de Hugging Face.
- Capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, multilingüismo, visión generativa, audio o modo de razonamiento (thinking mode): no disponibles; el modelo es de visión y no se documentan capacidades de lenguaje.

## Casos de uso

- Manipulación robótica: estimar el movimiento 3D de objetos y de la pinza a partir de pares RGB-D para planificar agarres y trayectorias en tiempo real; el modelo está etiquetado para robótica y flujo de escena, que es exactamente la señal necesaria para control basado en percepción.
- Navegación de robots móviles en entornos dinámicos: detectar y seguir el movimiento de personas y obstáculos con entrada RGB-D para evitar colisiones y predecir trayectorias.
- Seguimiento de objetos en 3D: usar el flujo de escena para mantener la identidad y la pose de objetos a lo largo del tiempo en una secuencia de vídeo con profundidad.
- Análisis de vídeo industrial: cuantificar el movimiento de componentes en líneas de montaje o inspección visual de procesos, aprovechando el flujo óptico y la profundidad para medir desplazamientos.
- Investigación en percepción 3D: servir como modelo base para comparar métodos de scene flow y para fine-tuning en dominios específicos (interiores, exteriores, robótica de laboratorio).
- Simulación y gemelos digitales: extraer movimiento real de escenas capturadas con cámaras RGB-D para animar o validar simulaciones físicas y modelos de entorno.
- Robótica de servicio en interiores: combinación con planificación de movimiento para detectar objetos en movimiento y ajustar la navegación en espacios con personas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,3 GB, lo que sugiere que los pesos caben con holgura en GPUs de consumo, pero no se detalla el pico de memoria durante la inferencia ni el tamaño de entrada.
- GPU recomendadas: no disponible en la información proporcionada; al ser un modelo de NVIDIA para robótica, es esperable compatibilidad con GPUs NVIDIA (RTX, A100, H100), pero no está confirmado en la documentación disponible.
- Cabe en GPU de consumo: no confirmado; por el tamaño del repositorio (1,3 GB) es probable en tarjetas con 8 GB o más de VRAM, pero es una estimación, no un dato publicado.
- Opciones de despliegue: librería `foundationflow` (propia) y pipeline `robotics` de Hugging Face; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que son stacks de texto y no aplican a este tipo de modelo de visión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de FoundationFlow en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas como RAFT, FlowNet o métodos de scene flow específicos de robótica. Comparativa: no disponible.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que puede bloquear pipelines automatizados de CI/CD.
- Licencia `nvidia-license` (marcada como `other`): hay que revisar los términos concretos para uso comercial, redistribución y despliegue en productos; no es una licencia permisiva estándar como Apache 2.0 o MIT.
- Arquitectura, parámetros y datos de entrenamiento no documentados en la información disponible: dificulta evaluar el coste de inferencia y la calidad esperada.
- Riesgo de alucinación: en modelos de visión, el equivalente es la predicción de flujo incorrecto en oclusiones, superficies sin textura o regiones con poca profundidad válida; no hay datos publicados sobre robustez en esos casos.
- Dependencia de entrada RGB-D: requiere mapas de profundidad de calidad; con sensores ruidosos o sin profundidad, el rendimiento puede degradarse.
- Sin información sobre idiomas ni capacidades de lenguaje: no debe asumirse que el modelo procese texto.
- Sin benchmarks publicados en la información disponible: no hay evidencia cuantitativa para comparar su rendimiento con el estado del arte antes de desplegarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/FoundationFlow
- Paper referenciado: https://arxiv.org/abs/2612.02196
- Web de NVIDIA: https://www.nvidia.com/
- Descarga de drivers NVIDIA: https://www.nvidia.com/Download/index.aspx
