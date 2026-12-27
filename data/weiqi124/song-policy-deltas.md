# weiqi124/SONG-Policy-Deltas

## Resumen

SONG Policy Deltas es una colección de deltas de ajuste fino supervisado (SFT) para cinco políticas de navegación visual y navegación social, distribuidas como "policy deltas" sobre el marco SONG, publicado en el artículo arXiv:2607.25219. Lo desarrolla el usuario weiqi124 y se aloja en Hugging Face con el ID weiqi124/SONG-Policy-Deltas. El repositorio no incluye los modelos base ni los tensores congelados, los estados del optimizador, las entradas de entrenamiento ni credenciales; solo contiene las diferencias de parámetros y correcciones de redondeo FP32 dispersas necesarias para reproducir los checkpoints.

Las cinco políticas cubiertas son NavDP, SocialNav, CityWalker, FlowNav y NoMaD, y se ofrecen en dos condiciones de entrenamiento: STATIC (rutas sin peatones) y MIXED (rutas con y sin peatones). El modelo resuelve el problema de reproducir exactamente los pesos ajustados de políticas de navegación robótica en simulación sin redistribuir los pesos base de terceros, lo que es relevante ahora porque el artículo de SONG emplea estas dos condiciones de checkpoint en sus evaluaciones y los checkpoints se publican con hashes de verificación.

El tamaño del repositorio es de 4,9 GB. No se proporcionan datos sobre parámetros totales, longitud de contexto, idiomas ni benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (políticas de navegación visual heredadas de los modelos base NavDP, SocialNav, CityWalker, FlowNav y NoMaD) |
| Parametros totales | No disponible (el repositorio contiene solo deltas, no los pesos base) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (del tas en FP32 con correcciones de redondeo) |
| Idiomas soportados | No disponible (modelo de robótica; la model card no declara idiomas) |
| Licencia | other (términos en SOURCES.md) |
| Formato de pesos | `song-delta-v1` en ficheros `.pt` (PyTorch), cargables con `torch.load(path, map_location="cpu", weights_only=True)` |
| Frecuencia de replanificación | Variable por política (ver tabla de checkpoints) |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna de cada política; indica que los pesos base deben obtenerse de sus proveedores originales (el archivo SOURCES.md lista los proveedores y sus términos de acceso). Los archivos distribuidos son deltas `song-delta-v1`: un mapeo `delta` por nombre de parámetro y un mapeo `correction` para los valores donde sumar la diferencia FP32 por sí sola produce un redondeo incorrecto. La reconstrucción del checkpoint consiste en añadir el delta sobre el tensor base correspondiente en CPU y FP32, y, si existe corrección, desempaquetar los arrays de índice y error y sumar los errores en esos índices aplanados; el resto de parámetros permanece sin cambios. El cargador de SONG verifica un digest sobre los tensores restaurados antes de la evaluación.

Los checkpoints se definen por número de actualizaciones del optimizador. Según la model card, el artículo empleó las dos primeras columnas (STATIC y MIXED) y dos instantáneas posteriores de STATIC para SocialNav y CityWalker se ofrecen aparte. La tabla de checkpoints es la siguiente:

| Política | STATIC (updates) | MIXED (updates) | Later STATIC (updates) | Replanificación |
|---|---:|---:|---:|---:|
| NavDP | 227.610 | 227.610 | – | 5 Hz |
| SocialNav | 38.000 | 228.500 | 43.000 | 10 Hz |
| CityWalker | 39.000 | 187.225 | 43.500 | 1,7 Hz |
| FlowNav | 247.225 | 247.225 | – | 15 Hz |
| NoMaD | 247.225 | 247.225 | – | 4 Hz |

No se indican en la información disponible el número de tokens o pasos de entrenamiento totales, la composición del dataset, ni si se empleó RLHF o DPO.

## Capacidades

- Navegación visual en simulación mediante políticas derivadas de NavDP, SocialNav, CityWalker, FlowNav y NoMaD.
- Navegación social: la condición MIXED entrena sobre rutas con y sin peatones.
- Navegación estática: la condición STATIC entrena sobre rutas sin peatones.
- Replanificación en bucle cerrado a frecuencias distintas según la política (1,7 Hz para CityWalker hasta 15 Hz para FlowNav).
- Verificación de integridad mediante el manifiesto `checkpoints.json`, que incluye hashes SHA-256 del modelo base, la instantánea de entrenamiento, el archivo de actualización y los parámetros restaurados.
- Instalación por línea de comandos con el módulo `release.checkpoints`, con opciones `hf` o `modelscope` y verificación de hashes.
- No se describen capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, multilingüismo, visión general ni audio.

## Casos de uso

- Reproducción de resultados de SONG en simulación: aplicar los deltas sobre los modelos base de NavDP, SocialNav, CityWalker, FlowNav y NoMaD con el cargador de SONG para evaluar las condiciones STATIC y MIXED tal como se emplearon en el artículo.
- Evaluación comparativa de políticas de navegación social: usar los checkpoints MIXED de las cinco políticas para medir el comportamiento de cada modelo en entornos con peatones frente a los checkpoints STATIC.
- Investigación en navegación robótica en bucle cerrado: emplear las frecuencias de replanificación declaradas (entre 1,7 Hz y 15 Hz) para configurar simulaciones que se ajusten a las condiciones de cada política.
- Verificación de integración de checkpoints: usar el manifiesto `checkpoints.json` y `release.checkpoints --verify` en pipelines de investigación para comprobar los hashes de los modelos base y de la reconstrucción.
- Distribución interna reproducible de pesos ajustados sin redistribuir los modelos base: los deltas permiten compartir actualizaciones SFT mientras los modelos base se obtienen de los proveedores originales bajo sus propias condiciones.
- Evaluación de las instantáneas posteriores de STATIC (SocialNav en 43.000 updates y CityWalker en 43.500 updates): comparar las dos instantáneas disponibles frente a los checkpoints STATIC empleados en el artículo para analizar el efecto del número de updates.
- Laboratorio de robótica en simulación únicamente: las políticas actualizadas se declaran para investigación en simulación, y el rendimiento simulado no establece una operación segura en robots físicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única tabla cuantitativa de la model card son los números de actualizaciones del optimizador por política y condición, así como las frecuencias de replanificación (5 Hz, 10 Hz, 1,7 Hz, 15 Hz y 4 Hz).

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El repositorio ocupa 4,9 GB, pero incluye deltas de cinco políticas (dos condiciones y variantes posteriores), no un único modelo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: la reconstrucción de los checkpoints se indica en CPU y FP32 (`torch.load` con `map_location="cpu"` y suma de deltas en FP32); la carga en GPU no les especifica.
- Instalación y verificación: módulo `release.checkpoints` con `--source hf` o `--source modelscope`, y verificación con `--verify`.
- Latencia y throughput: no disponible; solo se indican frecuencias de replanificación por política en la evaluación (1,7 Hz a 15 Hz).
- No se mencionan frameworks de despliegue como vLLM, llama.cpp, Ollama o TGI, ya que se trata de políticas de robótica en PyTorch, no de modelos de lenguaje.

## Comparativa con modelos similares

No disponibles.

No disponibles modelos comparables en la información proporcionada. Las cinco políticas del paquete (NavDP, SocialNav, CityWalker, FlowNav y NoMaD) se pueden comparar entre sí en cuanto a número de updates y frecuencia de replanificación, junto con las variantes posteriores de STATIC para SocialNav y CityWalker.

| Política | STATIC (updates) | MIXED (updates) | Later STATIC (updates) | Replanificación |
|---|---:|---:|---:|---:|
| NavDP | 227.610 | 227.610 | – | 5 Hz |
| SocialNav | 38.000 | 228.500 | 43.000 | 10 Hz |
| CityWalker | 39.000 | 187.225 | 43.500 | 1,7 Hz |
| FlowNav | 247.225 | 247.225 | – | 15 Hz |
| NoMaD | 247.225 | 247.225 | – | 4 Hz |

## Limitaciones y advertencias

- Los archivos no contienen los modelos base, los tensores congelados, los estados del optimizador, las entradas de entrenamiento ni credenciales; sin los modelos base de los proveedores originales no es posible reconstruir las políticas.
- La licencia es "other"; las condiciones de acceso y uso de los modelos base se recogen en SOURCES.md y dependen de cada proveedor original, por lo que el uso comercial no está establecido en la información disponible.
- Uso restringido a investigación en simulación según la model card: el rendimiento en simulación no establece una operación segura en robots físicos.
- La reconstrucción debe hacerse en CPU y FP32 siguiendo el procedimiento indicado; los valores en los que la suma simple de la diferencia FP32 redondea incorrectamente se tratan mediante el mapeo `correction`.
- La evaluación requiere pasar el archivo original con `--checkpoint` y los ficheros instalados con `--static-checkpoint` y `--mixed-checkpoint` (por ejemplo, `navdp` para las dos condiciones de NavDP).
- Las instantáneas posteriores de STATIC solo están disponibles para SocialNav (`--variant latest-static`) y CityWalker; no se enumeran instantáneas posteriores para NavDP, FlowNav ni NoMaD.
- No se proporcionan datos sobre sesgos, riesgo de alucinación, idiomas ni restricciones adicionales.
- El modelo corresponde al artículo arXiv:2607.25219; conviene consultar el artículo y SOURCES.md para los términos de atribución y acceso exactos.

## Enlaces

- Hugging Face: https://huggingface.co/weiqi124/SONG-Policy-Deltas
- Artículo de SONG: https://arxiv.org/abs/2607.25219
- SOURCES.md (atribución y términos de acceso, mencionado en la model card): fichero del repositorio sin URL directa proporcionada
- Manifiesto de checkpoints (mencionado en la model card): `checkpoints.json`, sin URL directa proporcionada
- Repositorio de código de SONG (mencionado en la model card): sin URL directa proporcionada
