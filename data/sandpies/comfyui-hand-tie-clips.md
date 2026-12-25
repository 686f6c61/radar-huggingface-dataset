# sandpies/ComfyUI-Hand-Tie-Clips

## Resumen

ComfyUI-Hand-Tie-Clips es un paquete de nodos personalizados (custom nodes) para ComfyUI, desarrollado por el usuario sandpies, que actua como estudio multi-toma para el modelo de generacion de video MiniMax H3. No es un modelo de pesos en si, sino una capa de orquestacion que anade a ComfyUI funcionalidades de produccion: tarjetas de plano (shot cards), rail de referencias, cache sin perdidas por salto con retakes individuales, planos largos en una sola toma, intercambios guiados y reescalado a 2 MP. El repo tiene un tamano de 0,3 GB y esta etiquetado con la libreria `minimax-h3` y el pipeline `image-to-video`.

La version 5.0 reescribe el proyecto e incorpora un asistente conversacional (la antigua pestana Write) que conoce el nodo y ve el proyecto en curso, la funcion "Fix a part" para redibujar una fraccion de un plano ya generado cambiando incluso una palabra hablada, conversaciones que atraviesan los empalmes entre saltos en `sand_tie`, y la posibilidad de renderizar con una sola tarjeta grafica. Su relevancia actual radica en que convierte un pipeline de generacion de video en un flujo de edicion no destructivo con deshacer, algo poco comun en el ecosistema open source de video generativo.

La licencia es MIT y el proyecto se actualiza con frecuencia (ultima actualizacion el 23 de diciembre de 2026). La documentacion incluye guias de prompting, una pagina de modelos y un changelog, ademas de una demo navegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: paquete de nodos personalizados para ComfyUI que orquesta MiniMax H3 (modelo de video subyacente no descrito en la model card) |
| Parametros totales | No disponible (no es un modelo de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (el repo contiene codigo de nodos y medios de documentacion; tamano 0,3 GB) |

## Arquitectura y entrenamiento

El proyecto no entrena ni distribuye pesos propios: es un conjunto de custom nodes para ComfyUI que envuelven el modelo MiniMax H3 y anaden logica de orquestacion. Entre los componentes descritos en la model card destacan un asistente conversacional que conoce el nodo y el estado de la pelicula, tarjetas de plano aplicables con opcion de deshacer, un rail de referencias para mantener consistencia visual, y una cache sin perdidas por salto que permite regenerar solo una parte de un plano ("solo retakes"). La version 5.0 incluye tambien soporte de "sand_tie" para conversacion continua entre saltos, "Fix a part" para redibujar un fragmento y cambiar palabras habladas, y un modo de reescalado hasta 2 MP.

La arquitectura concreta del modelo subyacente (MiniMax H3), sus datos de entrenamiento, numero de tokens y tecnicas de entrenamiento como RLHF o DPO no se documentan en la informacion disponible. La model card se centra en la experiencia de usuario del nodo y en los flujos de trabajo, no en la arquitectura del modelo de video. El modo "one graphics card is enough" sugiere que el asistente (probablemente un LLM local) se suspende durante el render para liberar VRAM, aunque no se detallan los mecanismos tecnicos.

## Capacidades

- Generacion de video texto-a-video e imagen-a-video mediante MiniMax H3 a traves de ComfyUI.
- Produccion multi-toma con tarjetas de plano (shot cards) y rail de referencias para consistencia entre tomas.
- Cache sin perdidas por salto con retakes individuales: regenerar un unico plano sin repetir el resto.
- Funcion "Fix a part": redibujar un fragmento de un plano ya generado y cambiar palabras habladas (indicando las nuevas palabras entre comillas).
- Planos largos en una sola toma (one-take): se muestran ejemplos de 65 s y de un videoclip de 2:03 sin cortes.
- Intercambios guiados (guided swaps) y conversacion que atraviesa empalmes entre saltos en `sand_tie`.
- Asistente conversacional integrado que interpreta ordenes en lenguaje natural, propone cambios como tarjetas aplicables y permite deshacer.
- Reescalado (upsample) hasta 2 MP.
- Edicion de montaje al ritmo de la cancion con `motion_context` y cortes `restart` (ejemplo de videoclip de 2:14 cortado al tema musical).
- Interfaz con cinco areas de trabajo y cuatro temas visuales, mas una demo navegable en el navegador.

## Casos de uso

- Videoclips musicales: el proyecto demuestra varios videoclips completos (2:03 sin cortes y 2:14 cortado al ritmo de la cancion) usando `motion_context` y cortes `restart`, lo que permite sincronizar la generacion con la pista musical.
- Produccion publicitaria: la showcase de "Editorial Ad Studio" de 20 s con cortes a tiempo de beat muestra el uso para anuncios cortos con estructura ritmica, apoyandose en el asistente para iterar planos.
- Correccion de dialogos en postproduccion: "Fix a part" permite cambiar una palabra hablada (por ejemplo, "watch" por "locket") sin alterar la imagen, algo adecuado para ajustes de guion de ultima hora.
- Planos secuencia largos: los ejemplos de 65 s de selfie caminando en una toma y el one-take de 2:03 muestran su utilidad para planos secuencia que requieren coherencia temporal prolongada.
- Flujos de trabajo con referencias consistentes: el rail de referencias y las tarjetas de plano sirven para mantener la apariencia de personajes concretos (la model card cita el reparto de Momo y Floyd de H3 Studio 2 de Lora-Daddy) a lo largo de varias tomas.
- Prototipado rapido en navegador: la demo web permite probar la interfaz antes de instalar el nodo en ComfyUI, util para evaluar la experiencia de usuario en un equipo.
- Render en hardware modesto: la funcion de suspender el asistente durante el render permite generar en una sola tarjeta grafica, orientado a creadores individuales sin estaciones de trabajo dedicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. La model card indica que "una tarjeta grafica es suficiente" para renderizar, pero no concreta modelos ni cuantizaciones.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: la documentacion afirma que basta una GPU, sin especificaciones de modelos concretos.
- Opciones de despliegue: ComfyUI (nodo personalizado), con la libreria `minimax-h3`; existe una demo web independiente en navegador.
- Latencia y throughput: no disponibles. El repo ocupa 0,3 GB, lo que no representa el peso del modelo de video subyacente.

## Comparativa con modelos similares

| Proyecto | Enfoque | Licencia | Relacion con este proyecto |
|---|---|---|---|
| ComfyUI-Hand-Tie-Clips (este) | Estudio multi-toma para MiniMax H3 con retakes y cache por salto | MIT | Es el objeto de esta ficha |
| ComfyUI (base) | Interfaz de nodos para modelos de difusion y video | GPL-3.0 (segun proyecto ComfyUI) | Plataforma anfitriona; aqui no se documentan detalles adicionales |
| MiniMax H3 (modelo subyacente) | Generacion de video | No disponible | Modelo orquestado por estos nodos; su ficha no se incluye en la informacion disponible |

No se han facilitado datos sobre proyectos comparables de orquestacion multi-toma para video generativo en ComfyUI.

## Limitaciones y advertencias

- Al ser un nodo y no un modelo de pesos, sus prestaciones dependen completamente de MiniMax H3 y de ComfyUI; la documentacion no describe el modelo subyacente ni sus limitaciones.
- La model card no detalla sesgos conocidos del modelo de video ni riesgos de alucinacion visual; conviene asumirlos como riesgos habituales de los modelos generativos de video.
- No se documentan los idiomas soportados, ni la calidad de la voz o dialogos hablados en idiomas distintos del ingles (los ejemplos de la model card estan en ingles).
- La licencia MIT cubre el codigo de los nodos, pero las licencias del modelo MiniMax H3 o de los assets de ejemplo (personajes, clips) no se detallan en la informacion disponible; verificar antes de uso comercial.
- El proyecto se actualiza de forma muy activa (version 5.0 con reescritura completa) y la model card incluye avisos en tono informal sobre su fiabilidad ("should work, don't ask questions"), lo que desaconseja confiar en la estabilidad para produccion sin pruebas previas.
- La cache sin perdidas y los retakes parciales pueden depender de ficheros temporales o de la version de ComfyUI; no se especifican requisitos de version.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sandpies/ComfyUI-Hand-Tie-Clips
- Demo de la interfaz en navegador: https://sandpies.github.io/ComfyUI-Hand-Tie-Clips/demo.html
- Guia de prompting (PROMPTING.md): https://huggingface.co/sandpies/ComfyUI-Hand-Tie-Clips/blob/main/PROMPTING.md
- Documentacion de modelos (docs/MODELS.md): https://huggingface.co/sandpies/ComfyUI-Hand-Tie-Clips/blob/main/docs/MODELS.md
- Changelog (CHANGELOG.md): https://huggingface.co/sandpies/ComfyUI-Hand-Tie-Clips/blob/main/CHANGELOG.md
