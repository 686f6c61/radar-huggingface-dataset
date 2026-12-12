# xkucht04/AF-3B-research-checkpoints

## Resumen

AF-3B research checkpoints es una colección de estados intermedios de entrenamiento publicada por el usuario xkucht04 en Hugging Face. No se trata de un modelo listo para usar, sino de artefactos de investigación pensados para reproducir trayectorias de optimización concretas: por un lado, un experimento denominado Anticipated Feedback (AF) y, por otro, un control basado en retropropagación convencional (BP). El autor advierte explícitamente de que son modelos de lenguaje incompletos, no aptos para despliegue ni para conversación.

El repositorio ocupa 1.260,5 GB e incluye pesos embebidos dentro de estados de entrenamiento de PyTorch, junto con momentos del optimizador, gradientes y datos de decodificación y de replay. Ambos experimentos se entrenaron hasta 46.400 actualizaciones de 65.536 tokens cada una, aunque con topologías distribuidas distintas, lo que condiciona cualquier comparación de calidad entre ellos.

La relevancia es puramente metodológica: permite a investigadores inspeccionar cómo evoluciona el entrenamiento en un esquema con réplicas y sincronización externa (estilo DiLoCo), y contrastarlo con un control de retropropagación. No hay información pública sobre arquitectura, número de parámetros efectivos ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, segun el nombre "3B"; no confirmado en la model card) |
| Parametros totales | no disponible (la nomenclatura "AF-3B" sugiere ~3.000 millones, no confirmado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el entrenamiento usa secuencias de 65.536 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el autor no concede licencia de redistribucion de los datos de entrenamiento subyacentes) |
| Formato de pesos | estados de entrenamiento de PyTorch (pickles) con pesos embebidos; no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Lo que sí detalla es el esquema de entrenamiento distribuido. El experimento AF emplea ocho réplicas con cuatro etapas por réplica y sincronización externa cada 50 pasos. El control de retropropagación usa cuatro réplicas con sincronización cada 200 pasos. Ambos apuntan a 46.400 actualizaciones de 65.536 tokens por actualización, lo que equivale a aproximadamente 3,04 billones de tokens procesados por ejecución.

Cada generación de checkpoint AF se reparte en ocho réplicas y cuatro etapas; cada ranura contiene un fichero principal ordenado y un fichero de replay troceado en partes de hasta 1 GiB. El estado incluye momentos del optimizador, gradientes y datos de decodificación y replay. La publicación elimina hosts, puertos, rutas de credenciales y la configuración de lanzamiento completa, y excluye deliberadamente los documentos fuente, el flujo de entrenamiento y los registros de infraestructura. El control de retropropagación se reanudó en el paso 26.000 tras verificar los ficheros locales y publicados, y cada generación ocupa unos 177 GB.

## Capacidades

- No es un modelo desplegable: el autor lo describe como modelo de lenguaje incompleto, no apto para despliegue ni para chat.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas ni visión.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documentan capacidades multilingües.
- El interés técnico reside en la reproducibilidad de la trayectoria de optimización y en la comparación entre el esquema AF y el control de retropropagación.

## Casos de uso

- Reproducción de trayectorias de optimización: descargando una generación con índice `complete.json` y la revisión fijada de 40 caracteres, un investigador puede reanudar el entrenamiento con su propio trainer y su propia configuración para estudiar la dinámica del optimizador.
- Estudio de sincronización distribuida: comparar el esquema AF (ocho réplicas, cuatro etapas, sincronización cada 50 pasos) con el control BP (cuatro réplicas, sincronización cada 200 pasos) permite analizar el coste de comunicación frente a la calidad resultante.
- Análisis de estados del optimizador: los momentos y gradientes publicados permiten inspeccionar la evolución de las magnitudes de actualización a lo largo de 46.400 pasos.
- Auditoría de robustez de checkpoints: el lector `af3b_public_read.py` verifica cada parte contra sumas de comprobación fijadas y no ejecuta datos de modelo serializados con pickle, lo que sirve como caso práctico de carga segura de artefactos de entrenamiento.
- Recuperación tras fallos: el uso de un manifiesto completado permite reconstruir una ranura concreta, un escenario útil para estudiar estrategias de checkpointing en entrenamientos largos.
- Investigación sobre aprendizaje anticipado: el experimento AF está diseñado para estudiar el mecanismo de Anticipated Feedback, por lo que estos estados intermedios sirven como material de partida para réplicas académicas del método.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: el repositorio completo ocupa 1.260,5 GB; cada ranura AF requiere entre 23 y 26 GB libres, y cada generación del control BP ocupa unos 177 GB.
- VRAM para inferencia: no disponible, ya que no es un modelo de inferencia.
- GPU recomendadas: no disponibles; el entrenamiento se asocia a un entorno con GPUs B300 según la ruta `bp-diloco4-b300`, sin más detalles publicados.
- Compatibilidad con GPU de consumo: no aplica; no hay pesos en formatos GGUF ni safetensors.
- Opciones de despliegue: no aplica (vLLM, llama.cpp, Ollama y TGI no son viables con estados de entrenamiento en pickle).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (publicaciones de checkpoints intermedios para reproducibilidad de optimización).

## Limitaciones y advertencias

- Modelo incompleto: el autor indica explícitamente que no es apto para despliegue ni para chat.
- Sin licencia declarada: no se concede licencia de redistribución de los datos de entrenamiento subyacentes, lo que impide un uso comercial claro.
- Riesgo de seguridad: los pesos están embebidos en estados de PyTorch serializados; solo deben cargarse ficheros de confianza tras verificar las sumas de comprobación, y el lector oficial evita ejecutar datos pickleados.
- Generaciones parciales: las revisiones intermedias pueden contener generaciones incompletas; debe usarse únicamente un índice `complete.json` y fijar la revisión completa de 40 caracteres.
- Una sola ranura no basta para reanudar una ejecución completa; se requiere el conjunto de réplicas y etapas.
- Disponibilidad variable: los estados intermedios pueden cambiar de disponibilidad a medida que avanza la investigación.
- Sin datos de sesgos, alucinación, idioma ni evaluación de calidad, al no existir evaluaciones publicadas.
- Comparaciones AF frente a BP condicionadas: la diferencia en número de réplicas y frecuencia de sincronización (50 frente a 200 pasos) invalida una comparación directa de calidad sin control experimental adicional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xkucht04/AF-3B-research-checkpoints
- Script de lectura de checkpoints AF: `af3b_public_read.py` (incluido en el repositorio)
- Ruta del control de retropropagación: `experiments/AF3B-1x/bp-diloco4-b300` (dentro del repositorio)
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada.
