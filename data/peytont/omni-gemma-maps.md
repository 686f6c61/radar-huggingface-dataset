# PeytonT/omni-gemma-maps

## Resumen

Omni Gemma · maps es un "checkpoint manifest" publicado por el usuario PeytonT dentro de un proyecto de investigación más amplio denominado Omni Gemma. No se trata de un modelo de lenguaje entrenado, sino de un fichero de configuración que describe las identidades de checkpoints de terceros utilizados para tareas de visión por computador: profundidad densa (dense depth), normales de superficie (surface normals), puntos en espacio de cámara (camera-space points) e instancias con nombre (named instances). El autor lo describe explícitamente como un manifiesto que no contiene ningún tensor de pesos de Gemma ajustado.

El modo "maps" se apoya en estimadores de terceros congelados (frozen third-party estimators) y requiere que el usuario aporte por separado los backends HYDEN y SAM3.1, cuyas identidades de checkpoint quedan registradas en el manifiesto. La carga se gestiona mediante una herramienta de línea de comandos (`omni_hub.py`) del runtime Omni Gemma, que permite adjuntar (`attach`) o desadjuntar (`detach`) este modo sobre un checkpoint Gemma existente.

Es relevante como ejemplo de patrón de distribución modular: separar el manifiesto de configuración de los pesos reales permite componer capacidades de percepción sobre un modelo base sin redistribuir tensores. No obstante, la información publicada es mínima: cero descargas, cero likes, sin licencia declarada ni idiomas especificados, y el propio autor indica que es una vista previa de investigación sin afirmaciones de benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (manifiesto de checkpoints, no un modelo con pesos propios) |
| Parametros totales | no disponible (el manifiesto no contiene tensores de pesos) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | manifiesto de checkpoints (sin safetensors ni GGUF propios); referencia backends HYDEN y SAM3.1 |
| Tareas cubiertas | profundidad densa, normales de superficie, puntos en espacio de cámara, instancias con nombre |
| Dependencias externas | runtime Omni Gemma, backend HYDEN, backend SAM3.1 |

## Arquitectura y entrenamiento

No se describe arquitectura de red neuronal propia. El artefacto es un manifiesto que registra las identidades de checkpoints de estimadores de terceros congelados, orientados a cuatro tareas de percepción geométrica: estimación de profundidad densa, predicción de normales de superficie, proyección de puntos en espacio de cámara y segmentación de instancias con nombre. El autor no aporta detalles sobre los datos de entrenamiento de dichos estimadores, ni sobre procesos de RLHF, DPO o ajuste fino, porque no forma parte del alcance del manifiesto.

La innovación técnica, si puede llamarse así, es de empaquetado: el modo se activa o desactiva mediante `python omni_hub.py attach maps --root model` y `python omni_hub.py detach maps --root model`, sin alterar otros adjuntos ni el checkpoint Gemma subyacente. Esto permite componer capacidades de percepción sobre un modelo base de forma reversible, siempre que el usuario disponga de los backends HYDEN y SAM3.1 por separado.

## Capacidades

- Estimación de profundidad densa a partir de imágenes, delegada en un estimador de terceros congelado.
- Predicción de normales de superficie, útil para reconstrucción geométrica y renderizado.
- Generación de puntos en espacio de cámara, orientada a reconstrucción 3D y odometría visual.
- Segmentación y etiquetado de instancias con nombre (named instances).
- Composición modular sobre un checkpoint Gemma mediante el gestor de adjuntos del runtime Omni Gemma.
- Activación y desactivación reversible del modo sin modificar el checkpoint base.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo propias de este artefacto.

## Casos de uso

- Reconstrucción 3D a partir de imágenes: combinando profundidad densa y puntos en espacio de cámara se puede generar una nube de puntos utilizable en pipelines de fotogrametría o modelado de escenas.
- Renderizado con iluminación realista: las normales de superficie permiten calcular sombreado y oclusión ambiental en motores gráficos o visores web.
- Anotación automática de datasets de visión: el etiquetado de instancias con nombre acelera la creación de ground truth para entrenar segmentadores propios.
- Robótica y navegación: los puntos en espacio de cámara y la profundidad densa sirven como entrada para planificación de trayectorias y evitación de obstáculos.
- Realidad aumentada: la combinación de profundidad y normales permite anclar objetos virtuales sobre superficies reales con oclusión correcta.
- Auditoría y reproducibilidad de experimentos: al registrar las identidades de los checkpoints de terceros, el manifiesto facilita verificar qué versión exacta de cada estimador se usó en un resultado.
- Prototipado de pipelines multimodales: integrado en el runtime Omni Gemma, permite experimentar con percepción geométrica junto a un modelo Gemma sin redistribuir pesos adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El propio autor declara que esta vista previa de investigación no incluye ninguna afirmación de paridad o superioridad respecto al modelo upstream.

## Requisitos de hardware

- VRAM estimada: no disponible; depende enteramente de los backends HYDEN y SAM3.1 que el usuario aporte, no del manifiesto.
- GPU recomendadas: no disponible para este artefacto; los requisitos vendrán determinados por los estimadores de terceros y por el checkpoint Gemma subyacente.
- Compatibilidad con GPU de consumo: no disponible; debe evaluarse por separado para cada backend.
- Opciones de despliegue: runtime Omni Gemma con el gestor `omni_hub.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este modo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables, dado que el artefacto es un manifiesto de configuración y no un modelo con pesos propios. Cualquier comparación con estimadores de profundidad, normales o segmentación requeriría datos que el autor no publica.

## Limitaciones y advertencias

- No es un modelo entrenado: no contiene tensores de pesos de Gemma ni de ningún estimador; quien espere un checkpoint listo para inferencia directa no lo encontrará aquí.
- Dependencia de terceros: requiere aportar por separado los backends HYDEN y SAM3.1, cuyas licencias y condiciones de uso no se detallan en esta ficha.
- Licencia no declarada: la ausencia de licencia explícita impide asumir permisos de uso comercial; debe consultarse al autor antes de cualquier despliegue en producción.
- Idiomas no especificados: aunque el artefacto es fundamentalmente visual, no se documenta el alcance lingüístico de las etiquetas de instancias.
- Sin benchmarks: no hay evidencia publicada de calidad, latencia o precisión; el autor renuncia explícitamente a cualquier afirmación de paridad con el modelo upstream.
- Riesgo de alucinación y sesgos: no evaluable para este artefacto; dependerá de los estimadores de terceros subyacentes.
- Madurez: cero descargas y cero likes en el momento de la consulta, lo que sugiere un proyecto incipiente sin validación comunitaria.
- Reproducibilidad: la estabilidad del manifiesto depende de que los checkpoints referenciados sigan disponibles en sus ubicaciones originales.

## Enlaces

- [Hugging Face: PeytonT/omni-gemma-maps](https://huggingface.co/PeytonT/omni-gemma-maps)
- [Runtime Omni Gemma](https://huggingface.co/PeytonT/omni-gemma)
- [Requisitos y ejemplos del runtime](https://huggingface.co/PeytonT/omni-gemma/blob/main/README.md)
