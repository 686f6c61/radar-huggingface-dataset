# tryentist/jetti-fey

## Resumen

Jetti Fey (v2) es un adaptador LoRA de difusion entrenado sobre el modelo base Tongyi-MAI/Z-Image-Turbo, publicado por el usuario tryentist en Hugging Face. No es un modelo de lenguaje ni un modelo generativo independiente: es un conjunto de pesos de ajuste fino de bajo rango (0,1 GB en el repositorio) que modifica el comportamiento del modelo de difusion Z-Image-Turbo para reproducir un concepto o personaje concreto, activado mediante la palabra clave `jetti_fey`.

El adaptador se distribuye en formato safetensors con el archivo `jettiV2_zimage_turbo_v1_000002000.safetensors` y esta pensado para su uso directo en ComfyUI o en la plataforma Runware, con un peso recomendado de 0,8 y una configuracion de inferencia de aproximadamente 8-9 pasos con CFG 1,0. El repositorio tiene un tamano de 0,1 GB e incluye imagenes de muestra generadas en los pasos 1000, 1500, 1750 y 2000 del entrenamiento.

Su relevancia es limitada y acotada: se trata de un adaptador de nicho, sin descargas ni valoraciones en el momento de la consulta, cuya utilidad depende por completo del modelo base Z-Image-Turbo. No hay informacion publicada sobre licencia, idiomas ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion Z-Image-Turbo (arquitectura del modelo base no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a un modelo de difusion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`jettiV2_zimage_turbo_v1_000002000.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) de difusion etiquetado con la arquitectura `z-image-turbo` y el modelo base `Tongyi-MAI/Z-Image-Turbo`. El entrenamiento se realizo con la herramienta `ai-toolkit`, segun las etiquetas del repositorio, y el archivo de pesos corresponde al paso 2000 del entrenamiento. El autor recomienda aplicar el adaptador con un peso de 0,8 sobre el modelo base y no cargar el adaptador de entrenamiento en la fase de inferencia.

No se proporcionan datos sobre el numero de pasos de difusion del modelo base, el tamano del dataset de entrenamiento, la composicion de las imagenes utilizadas, ni si se aplicaron tecnicas de regularizacion o aumentos de datos. Tampoco hay informacion sobre la arquitectura interna de Z-Image-Turbo (tipo de U-Net o transformer de difusion, text encoder, VAE) en la informacion disponible.

## Capacidades

- Generacion de imagenes condicionada por texto: el adaptador modifica la salida del modelo base Z-Image-Turbo para reproducir el concepto activado por la palabra clave `jetti_fey`.
- Activacion mediante trigger word: el autor indica que debe usarse el termino `jetti_fey` en el prompt.
- Integracion en ComfyUI: el autor indica que se cargue directamente sobre Z-Image-Turbo, sin cargar el adaptador de entrenamiento en inferencia.
- Uso en Runware: el repositorio incluye el identificador AIR `discoveryalley:jetti-fey@1`.
- Configuracion de inferencia recomendada: entre 8 y 9 pasos con CFG 1,0.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni vision, al ser un adaptador de difusion.
- Soporte multilingue: no disponible.

## Casos de uso

- Generacion de imagenes de personaje con identidad consistente: el adaptador permite reproducir el concepto `jetti_fey` en distintas composiciones manteniendo coherencia visual, siempre que se use el modelo base Z-Image-Turbo y el peso recomendado de 0,8.
- Produccion de ilustraciones para proyectos creativos personales: el flujo de 8-9 pasos con CFG 1,0 en ComfyUI reduce el tiempo de generacion frente a configuraciones de mayor numero de pasos.
- Prototipado rapido en estudios de diseno: al ser un LoRA de 0,1 GB, puede cargarse y descargarse en un nodo de ComfyUI sin necesidad de sustituir el modelo base, lo que agiliza la comparacion de variantes estilisticas.
- Integracion en pipelines de generacion por API: el identificador AIR de Runware permite invocar el adaptador de forma remota sin gestionar pesos localmente.
- Generacion de variaciones controladas en series de imagenes: el autor incluye muestras en los pasos 1000, 1500, 1750 y 2000, lo que permite evaluar la progresion del entrenamiento y seleccionar el checkpoint mas adecuado.
- Evaluacion de adaptadores LoRA para investigacion en ajuste fino de modelos de difusion: el repositorio sirve como ejemplo de entrenamiento con ai-toolkit sobre Z-Image-Turbo para comparar hiperparametros como el peso del adaptador y el numero de pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion del repositorio; depende del modelo base Z-Image-Turbo, cuyos requisitos no se detallan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (carga directa sobre Z-Image-Turbo) y Runware mediante el identificador AIR `discoveryalley:jetti-fey@1`.
- Latencia y throughput estimados: no disponible; el autor solo indica una configuracion de 8-9 pasos con CFG 1,0.
- Espacio en disco: el repositorio ocupa 0,1 GB, al margen del modelo base necesario para la inferencia.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada otros adaptadores LoRA de la misma categoria ni resultados que permitan comparar parametros, contexto, rendimiento, licencia o disponibilidad.

## Limitaciones y advertencias

- Licencia no especificada: el repositorio no indica licencia, por lo que no puede asumirse permiso para uso comercial ni redistribucion; debe consultarse al autor antes de cualquier uso en produccion.
- Dependencia total del modelo base: el adaptador no funciona de forma autonoma y requiere Z-Image-Turbo; su rendimiento y sus restricciones de licencia heredan las del modelo base.
- Sin metricas de calidad publicadas: no hay benchmarks, evaluaciones objetivas ni comparaciones que permitan validar la fidelidad del concepto ni la calidad de las imagenes generadas.
- Sin informacion sobre el dataset de entrenamiento: se desconoce la procedencia de las imagenes, lo que impide evaluar sesgos, riesgo de memorizacion o problemas de derechos de terceros.
- Riesgo de sobreajuste o artefactos: al tratarse de un LoRA entrenado hasta el paso 2000 con un peso recomendado alto (0,8), puede producir artefactos o rigidez en las composiciones; el autor no documenta evaluaciones al respecto.
- Sin soporte documentado de cuantizacion ni de formatos alternativos: solo se ofrece safetensors y no hay datos sobre compatibilidad con otros backends distintos de ComfyUI y Runware.
- Repositorio sin traccion: cero descargas y cero valoraciones en el momento de la consulta, sin historial de mantenimiento ni soporte del autor.
- No aplica a tareas de texto, codigo, razonamiento, agentes ni tool calling: es un adaptador de difusion, no un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/tryentist/jetti-fey
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Imagenes de muestra en el repositorio: `samples/step_2000_jetti_fey.jpg`, `samples/step_1750_jetti_fey.jpg`, `samples/step_1500_jetti_fey.jpg`, `samples/step_1000_jetti_fey.jpg`
