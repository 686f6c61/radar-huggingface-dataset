# royaltapis/underlay-models

## Resumen

Underlay es un repositorio de archivos de modelo publicado por Royal Tapis para el visualizador de suelos de habitacion Underlay, en fase beta. El repositorio se distribuye bajo la etiqueta de licencia "other" y ocupa aproximadamente 0,1 GB, lo que sugiere un conjunto de pesos de pequeno tamano o un paquete de artefactos auxiliares mas que un modelo de lenguaje de gran escala.

La model card es minima: no declara tarea, arquitectura, idiomas ni parametros, y remite a un archivo NOTICE.txt para creditos de terceros y terminos de licencia. Por tanto, la mayor parte de las especificaciones tecnicas no esta disponible y debe obtenerse del propio repositorio o del autor antes de cualquier uso en produccion.

Su relevancia actual es limitada para la comunidad de IA abierta: no hay descargas ni valoraciones registradas, no se publican benchmarks y la licencia no es estandar. Se incluye aqui como ficha de referencia para evaluar rapidamente si el artefacto merece analisis adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (terminos en NOTICE.txt) |
| Formato de pesos | no disponible (tamano de repo: 0,1 GB) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la model card ni en los metadatos del repositorio. No consta si se trata de un transformer, un modelo de vision, un modelo de difusion o un conjunto de pesos especializados para la tarea de visualizacion de suelos.

Tampoco hay datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO. El unico elemento tecnico verificable es el tamano del repositorio (0,1 GB) y la existencia de un archivo NOTICE.txt con creditos de terceros y condiciones de licencia.

## Capacidades

- Uso previsto declarado: visualizador de suelos de habitacion (Underlay), en fase beta, segun la model card.
- Generacion de texto: no disponible.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Visualizacion de suelos en aplicaciones de decoracion: el artefacto esta declarado para el visualizador Underlay de Royal Tapis, de modo que su uso natural seria integrarlo en esa herramienta beta para mostrar revestimientos de suelo en imagenes de habitaciones.
- Demostraciones comerciales de producto: al estar asociado a una marca de tapices y suelos, podria emplearse en catalogos o configuradores web para previsualizar materiales antes de una compra.
- Prototipado interno de la propia empresa: el repositorio puede servir como punto de partida para iterar sobre el visualizador antes de una version estable.
- Evaluacion de licencias de terceros: el archivo NOTICE.txt permite auditar que componentes de terceros incorpora el paquete antes de redistribuirlo.
- Integracion en pipelines de renderizado: si el contenido son pesos de un modelo de imagen, podria conectarse a un pipeline de generacion o edicion de imagenes, aunque no hay documentacion que lo confirme.
- Estudio comparativo de artefactos beta: util como ejemplo de repositorio con licencia no estandar y documentacion minima, para definir criterios de admision en un catalogo interno de modelos.

En todos los casos, la ausencia de especificaciones obliga a inspeccionar el repositorio y contactar con el autor antes de un despliegue real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano de repositorio (0,1 GB) no permite inferirla sin conocer la arquitectura.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable con los datos actuales.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; no se declara formato de pesos compatible con estos motores.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible: la model card no identifica categoria de modelo ni alternativas comparables.

## Limitaciones y advertencias

- Documentacion minima: la model card no describe arquitectura, tarea, idiomas ni parametros, lo que impide evaluar el modelo con rigor.
- Licencia "other": los terminos reales estan en NOTICE.txt; es imprescindible leerlos antes de cualquier uso comercial o redistribucion.
- Estado beta: el propio autor etiqueta el visualizador como beta, por lo que cabe esperar cambios de API, pesos o comportamiento.
- Sin metricas de calidad: no hay benchmarks, evaluaciones ni valoraciones de usuarios (0 descargas, 0 likes en el momento de la consulta).
- Riesgo de alucinacion y sesgos: no evaluables sin informacion sobre el entrenamiento.
- Repositorio de 0,1 GB: si se esperaba un modelo de lenguaje, el tamano es incompatible con modelos de parametros elevados; conviene verificar el contenido real de los archivos.
- Fecha de creacion registrada en 2026-12-18: conviene confirmar la fecha real de publicacion y el estado de mantenimiento del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/royaltapis/underlay-models
- No se han encontrado otros enlaces (paper, blog, repositorio de codigo o demo) en la informacion disponible.
