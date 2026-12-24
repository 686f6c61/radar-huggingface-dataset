# yj0942/H3MD-Director

## Resumen

H3MD Director (H3MD 导演台) v0.7.4 es un paquete de nodos open source para ComfyUI, publicado por el usuario yj0942, que orquesta la generación de vídeos largos con el modelo MiniMax H3. Su propuesta principal es renderizar vídeos de entre 2 y 3 minutos a 1080P en una sola ejecución, y clips individuales de 15 segundos a 2K, mediante un sistema de planificación por segmentos y un modo de vídeo largo sin cortes ("Seamless long video") que requiere ComfyUI 0.44 o superior.

No se trata de un modelo de pesos en sí, sino de un node pack más un conjunto de planes de ejemplo y skills de prompting. El repositorio de Hugging Face funciona como espejo de descarga de los ZIP versionados (desde la v0.1.1 hasta la v0.7.4) y del material de demostración; el código fuente, la documentación y las actualizaciones se mantienen en GitHub. El paquete incluye una interfaz de director con panel de control, previsualización, gestión de LoRA y soporte para escritura de acciones con marcas temporales, orientado a flujos de trabajo de producción de vídeo.

Su relevancia actual radica en que resuelve el problema de la coherencia temporal en vídeo generado de larga duración: en lugar de encadenar clips independientes, propone un plan con tomas, duraciones y acciones sincronizadas que se renderiza por ventanas solapadas. El proyecto está en desarrollo activo, con versiones publicadas casi semanalmente entre 2026 y el momento de la última actualización del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (paquete de nodos ComfyUI sobre MiniMax H3; nodos de planificacion y renderizado por segmentos) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (ventana de renderizado por segmentos; 15 s por clip a 2K, 2–3 min por ejecucion a 1080P) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (documentacion en ingles y chino) |
| Licencia | AGPL-3.0 |
| Formato de pesos | No aplica: distribucion en ZIP (`ComfyUI-H3MD-Director_v0.7.4.zip`); archivos de ejemplo y planes en ZIP |

## Arquitectura y entrenamiento

El componente es un conjunto de nodos para ComfyUI denominado "H3MD Director", con una interfaz de director que incluye panel de control, previsualización y un sistema de importación de planes. El flujo de trabajo se apoya en MiniMax H3 como modelo generador de vídeo y añade capas de orquestación: planificación de tomas y duraciones, gestión de LoRA (con filas de LoRA desactivables y dos LoRA de aceleración dentro del subgrafo), y renderizado por ventanas para el modo de vídeo largo sin cortes.

En el modo "Seamless long video", el sistema divide el vídeo en ventanas y permite anotar acciones con marcas temporales en el prompt (por ejemplo, `At 00:08.000 she sits down.` o `[8s] she sits down.`), de modo que cada ventana lee solo los tramos que le corresponden; la v0.7.3 añade un aviso no bloqueante cuando una toma larga carece de marcas temporales. El proyecto también incluye skills de prompting en texto, entre ellas `h3md-multiswap-ref2va` para intercambio multi-persona sin keyframes, y una versión anterior basada en keyframes (v0.6.0). No se publican datos sobre el entrenamiento de los modelos subyacentes ni sobre el conjunto de datos empleado en la construcción de estos nodos.

## Capacidades

- Generación de vídeo largo: vídeos de 2 a 3 minutos a 1080P en una sola ejecución y clips únicos de 15 segundos a 2K.
- Modo de vídeo largo sin cortes ("Seamless long video"), con renderizado por ventanas y control de repetición de acciones mediante marcas temporales en el prompt.
- Planificación de escenas: importación y exportación de planes con esquema de tomas, duraciones, imágenes de referencia, música y ajustes completos.
- Intercambio de personas: sustitución de una o varias figuras del vídeo original por personajes aportados mediante fotografías, tanto por la vía de keyframes (v0.6.0) como sin keyframes mediante la skill `h3md-multiswap-ref2va` (v0.7.1).
- Integración con ComfyUI: nodos, workflows de ejemplo, soporte de ComfyUI Manager y Comfy Registry.
- Gestión de LoRA por fila dentro del grafo, con filas de LoRA desactivables y dos LoRA de aceleración en el subgrafo.
- Compatibilidad con el nodo dedicado "H3MD Director Remake.json" para la importación de planes.
- Asistencia mediante skills de prompting escritas para agentes de IA, con flujo de doble agente (uno escribe, otro revisa) mencionado en la documentación.

## Casos de uso

- Producción de vídeos musicales de larga duración: el repositorio incluye como ejemplo el MV "Above the Clouds" de Eve, con 11 tomas y 2 minutos 40 segundos, y un plan reexportado con ajustes completos. El modelo es adecuado porque el sistema de planes permite fijar música, imágenes y duraciones por toma y renderizar el conjunto en una única ejecución.
- Intercambio de reparto en piezas de danza: el plan de ejemplo `H3MD_multiswap_3dancers_0.6.0_plan.zip` sustituye tres bailarines por tres personajes en 28,5 segundos, con dos cambios de posición y un apagón, a partir de 14 keyframes de recasteo. El flujo con keyframes permite un control preciso del resultado sobre material existente.
- Sustitución sin keyframes para proyectos donde no hay assets de referencia: la skill `h3md-multiswap-ref2va` parte de un vídeo fuente y una fotografía por persona para generar un plan zip que se importa en el director. Es útil cuando el material de partida es escaso.
- Generación de tomas individuales en alta resolución: clips de 15 segundos a 2K para piezas puntuales que se integran en piezas mayores, usando el renderizado por segmentos.
- Pipelines de producción iterativa en estudio: la previsualización y el panel de control permiten lanzar primero un segmento (aproximadamente 8 minutos en una RTX 5090 según la documentación) y, si el resultado es correcto, desbloquear el renderizado completo desde el aviso naranja del panel.
- Prototipado con agentes de IA: las skills de prompting permiten que un agente escriba el plan de tomas y otro lo revise antes de importarlo, lo que encaja con flujos de trabajo asistidos por modelos de lenguaje.
- Edición y rehabilitación de clips: la fila de LoRA "Motion Repair" a 0,5 y el ajuste "High motion" se mencionan como mecanismos para corregir movimiento en material existente durante el intercambio de personajes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM mínima: 16 GB; recomendada 24 GB o más, según la documentación de instalación.
- El ejemplo de referencia de tiempo de ejecución indica aproximadamente 8 minutos para el primer segmento en una RTX 5090.
- ComfyUI 0.43 o superior; la función "Seamless long video" exige ComfyUI 0.44 o superior.
- Despliegue: instalación como `custom_nodes` en ComfyUI, mediante ComfyUI Manager o Comfy Registry; el paquete incluye workflows de ejemplo en `example_workflows/`.
- No se documentan opciones de despliegue fuera de ComfyUI (vLLM, llama.cpp, Ollama o TGI no son aplicables al paquete de nodos).
- Latencia y throughput de otros modelos de MiniMax H3 no disponibles.

## Comparativa con modelos similares

No disponible.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial obliga a liberar el código derivado bajo la misma licencia, lo que puede ser determinante para integraciones en producto cerrado.
- El repositorio se describe explícitamente como espejo de descarga; la versión oficial y las actualizaciones se mantienen en GitHub, por lo que este espacio puede quedar desactualizado.
- El proyecto está en desarrollo muy activo (versiones cada pocas semanas entre v0.1.1 y v0.7.4), con cambios de interfaz y de comportamiento que pueden romper flujos existentes; la v0.7.2 corrigió restricciones de rutas en tres campos de entrada que ahora se ciñen a las carpetas de ComfyUI y a las listadas en la configuración de H3MD.
- En el modo de vídeo largo sin cortes, las tomas largas sin marcas temporales pueden reproducir la primera acción en una ventana posterior o en un redibujado; la interfaz avisa pero no bloquea la ejecución.
- En el intercambio de personas, la documentación recomienda activar "High motion" y desactivar todas las filas de LoRA (manteniendo los dos LoRA de aceleración del subgrafo a 1,0), lo que sugiere sensibilidad del resultado a ajustes concretos.
- No se ofrece información sobre sesgos, idiomas del modelo subyacente ni políticas de seguridad; los idiomas de la ficha de Hugging Face aparecen como no disponibles.
- El tamaño del repositorio es de 3,4 GB, mayoritariamente acumulación de versiones del ZIP; los pesos de MiniMax H3 se descargan por separado y no están cubiertos por esta licencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yj0942/H3MD-Director
- Código fuente y documentación: https://github.com/1113800942/comfy-h3md-director
- Sección de intercambio multi-persona: https://github.com/1113800942/comfy-h3md-director#multi-person-swap
- Skill `h3md-multiswap-ref2va`: https://github.com/1113800942/comfy-h3md-director/blob/main/skills/h3md-multiswap-ref2va/SKILL.md
- Proyecto "Cuddlepuff" (agente de escritorio gratuito citado en la documentación): https://github.c (enlace truncado en la fuente)
