# TieuDaoChanNhan/egolabel-robocerebra

## Resumen

EgoLabel: RoboCerebra policies es un conjunto de políticas VLA (Vision-Language-Action) publicadas por el usuario TieuDaoChanNhan en Hugging Face, entrenadas sobre demostraciones del benchmark RoboCerebra cuyos subtítulos paso a paso fueron generados automáticamente con el método EgoLabel. El repositorio, de 3,4 GB en formato safetensors, contiene el checkpoint denominado `rc-ours-s0`, resultado de 30.000 pasos de entrenamiento y con una tasa de éxito media del 9,0 % en el benchmark según el propio autor.

El modelo resuelve el problema de aprendizaje de políticas robóticas a partir de demostraciones etiquetadas de forma más barata y automática (mediante generación de descripciones por paso) en lugar de anotaciones manuales o subtítulos propios del conjunto de datos. Su relevancia actual radica en que se enmarca en la línea de modelos VLA de robótica de manipulación, donde la calidad de las etiquetas lingüísticas que acompañan a las trayectorias condiciona directamente el rendimiento de la política.

Se trata de un proyecto de investigación temprana (publicado el 17 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta). La model card declara uso exclusivamente investigador y no aporta detalle sobre arquitectura, parámetros, contexto ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA-Adapter (política visión-lenguaje-acción construida sobre un adaptador de un modelo preentrenado; arquitectura interna detallada no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (uso exclusivamente investigador; se aplican los términos de VLA-Adapter y de RoboCerebra) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se describe como una política VLA-Adapter, es decir, un adaptador añadido a un modelo visión-lenguaje preentrenado para emitir acciones de control en tareas de robótica de manipulación. No se proporcionan en la model card datos sobre el backbone concreto, el número de parámetros, la resolución de las observaciones ni la representación de las acciones.

El entrenamiento se realizó sobre demostraciones del benchmark RoboCerebra, con 30.000 pasos de optimización, usando como condicionamiento lingüístico subtítulos por paso generados por EgoLabel en lugar de los subtítulos originales del dataset. El autor indica que la política base entrenada con los subtítulos nativos del dataset (13,6 % de éxito medio) aún no está publicada, de modo que la comparación entre ambas condiciones no puede reproducirse solo con lo disponible. La política `rc-ours-s0` alcanza, según la model card, un 9,0 % de éxito medio en el benchmark.

## Capacidades

- Control robótico de manipulación condicionado por instrucciones en lenguaje natural (políticas VLA).
- Generación de acciones a partir de observaciones visuales y de contexto lingüístico.
- Reentrenamiento o ajuste mediante el framework de EgoLabel para generar automáticamente subtítulos por paso.
- Evaluación sobre el benchmark RoboCerebra tal como reporta la model card.
- Soporte de tool calling: no disponible.
- Capacidades de agentes y razonamiento multiturno: no disponible (el modelo es una política de control, no un asistente conversacional).
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo de razonamiento, visión, audio): visión sí por tratarse de una política VLA; el resto, no disponible.

## Casos de uso

- Simulación de tareas de manipulación con instrucciones en lenguaje natural: serviría como política de referencia para reproducir la tarea RoboCerebra en un entorno simulado, comparando su 9,0 % de éxito frente a baselines.
- Estudio de la calidad de las etiquetas lingüísticas: uso experimental para medir cómo cambia el rendimiento de una política VLA al sustituir los subtítulos manuales por captions generados automáticamente con EgoLabel.
- Investigación en adaptadores de bajo coste para modelos VLA: el formato VLA-Adapter permite partir de un backbone preentrenado y añadir un adaptador de entrenamiento ligero sin reentrenar toda la red.
- Generación de un pipeline de anotación automática reutilizable: el código de EgoLabel descrito en el repositorio puede aplicarse a otros datasets de demostraciones robóticas para producir descripciones paso a paso.
- Análisis de curvas de entrenamiento y reproducibilidad: el autor publica archivos de resultados junto al código, útiles para depurar y comparar puntos de control intermedios.
- Desarrollo académico y tesis sobre VLA: como checkpoint de referencia con licencia no comercial, sirve de base para ablaciones y comparaciones de arquitectura sin exponer un modelo a producción.

## Benchmarks y rendimiento

| Modelo | Dataset de entrenamiento | Pasos | Éxito medio (% en RoboCerebra) |
|---|---|---|---|
| `rc-ours-s0` (este modelo) | Demostraciones de RoboCerebra con subtítulos EgoLabel | 30k | 9,0 |
| Política base con subtítulos del dataset (no publicada) | Demostraciones de RoboCerebra con sus subtítulos originales | no disponible | 13,6 |

No se han publicado en la información disponible resultados de benchmarks estándar de modelos de lenguajes (MMLU, HumanEval, GSM8K, etc.), ya que se trata de una política robótica y no de un modelo de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño total del repositorio (3,4 GB en safetensors) sugiere un checkpoint de tamaño moderado, pero la model card no especifica cuántos de esos bytes corresponden a pesos frente a otros ficheros.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no hay datos concretos sobre si cabe en RTX 3090, RTX 4090 u otras.
- Opciones de despliegue: no disponible; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, lo cual es coherente con una política de control VLA en lugar de un modelo generativo de texto.
- Latencia y throughput: no disponible.
- Nota: el entorno de ejecución esperado es el de la infraestructura de RoboCerebra (simulador y control robótico), no un servidor de texto.

## Comparativa con modelos similares

| Modelo | Categoría | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EgoLabel: RoboCerebra (`rc-ours-s0`) | Política VLA sobre RoboCerebra | no disponible | no disponible | other (solo investigación) | Hugging Face, 0 descargas en la consulta |
| VLA-Adapter | Adaptador VLA base | no disponible | no disponible | términos propios de VLA-Adapter | Referencia de la arquitectura; la model card remite a sus términos |
| Política base RoboCerebra | Política VLA sobre RoboCerebra | no disponible | no disponible | no disponible | No subida todavía según la model card |

## Limitaciones y advertencias

- Rendimiento muy bajo: 9,0 % de éxito medio en RoboCerebra, inferior al 13,6 % de la política base entrenada con los subtítulos del dataset. No está pensado para aplicación práctica fuera de investigación.
- Licencia `other`: la model card señala explícitamente uso solo para investigación y que se aplican los términos de VLA-Adapter y RoboCerebra, lo que bloquea su uso comercial de forma directa.
- Comparación incompleta: el baseline de referencia no está publicado, por lo que la afirmación sobre el 9,0 % frente al 13,6 % no es verificable de forma independiente con el contenido del repositorio.
- Falta de metadatos: no hay parámetros, contexto, idiomas, datos de entrenamiento, funcionamiento de cuantización ni descripción de la arquitectura interna; cualquier evaluación propia requiere inspeccionar los safetensors.
- Riesgo de alucinación y sesgos: no evaluado; al ser una política de acción, los fallos se manifiestan como acciones erróneas en el entorno, no como texto, y la model card no reporta análisis de sesgos ni de robustez ante cambios de iluminación, objetos u entorno.
- Estado experimental: creado el 17 de diciembre de 2026 y actualizado al día siguiente, sin descargas ni likes; debe tratarse como artefacto de investigación no validado.
- Ausencia de pipeline declarado en Hugging Face (`pipeline: no disponible`), lo que puede dificultar el uso directo con herramientas estándar.

## Enlaces

- Hugging Face: https://huggingface.co/TieuDaoChanNhan/egolabel-robocerebra
- Repositorio de código y resultados: https://github.com/TieuDaoChanNhan/EgoLabel
- VLA-Adapter: no disponible (referenciado en la model card sin enlace)
- RoboCerebra: no disponible (referenciado en la model card sin enlace)
