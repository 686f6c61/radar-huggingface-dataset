# Sapiensinteticos/Sint-Turntable-H3-Workflow

## Resumen

Sint-Turntable-H3-Workflow es un flujo de trabajo (workflow) para ComfyUI publicado por Sapiensinteticos bajo la etiqueta `minimax-h3`, orientado a la generacion de videos de tipo "turntable" o giro de 360 grados a partir de una unica imagen de entrada (pipeline `image-to-video`). Su proposito concreto es producir rotaciones continuas y rigidas de assets 3D estilizados —cofres de botin, robots, personajes y otros game assets— sobre un fondo de estudio uniforme, lo que lo convierte en una herramienta de soporte al desarrollo de videojuegos y a la creacion de hojas de personaje y fichas de producto.

El repositorio tiene un tamano de 0,0 GB, sin descargas ni "likes" registrados en el momento de la consulta, y fue creado el 28 de noviembre de 2026 con ultima actualizacion el 28 de diciembre de 2026. No se trata de un modelo de pesos en el sentido clasico, sino de un paquete de configuracion y ejemplos (la model card incluye prompts de ejemplo detallados con salidas en `media/01.mp4`, `media/02.mp4`, `media/03.mp4` y `media/04.jpeg`) que orquesta capacidades del modelo subyacente MiniMax H3 dentro de ComfyUI.

Es relevante ahora porque automatiza una tarea tradicionalmente manual en pipelines de gamedev: la generacion de vistas rotacionales consistentes de un asset a partir de una sola imagen de referencia, con instrucciones de rigidez, velocidad angular constante y camara bloqueada, evitando artefactos de deriva morfologica tipicos de los modelos de imagen-a-video genericos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (workflow para ComfyUI sobre el modelo MiniMax H3, segun tags y libreria `minimax-h3`) |
| Parametros totales | No disponible (el repositorio no contiene pesos; tamano 0,0 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | `sint-fyi-model-license` (declarada como `license: other` en la model card) |
| Formato de pesos | No aplica / no disponible: el repositorio contiene un workflow y ficheros de ejemplo, no pesos |

## Arquitectura y entrenamiento

No se dispone de informacion sobre arquitectura interna, datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de alineacion como RLHF o DPO. El proyecto se presenta como un workflow de terceros que envuelve el modelo MiniMax H3 dentro de ComfyUI: la libreria declarada es `minimax-h3` y el pipeline es `image-to-video`, por lo que la generacion real la realiza el modelo subyacente y no un modelo propio del autor.

La innovacion practica del paquete reside en la ingenieria de prompts y en la estructura de control: los ejemplos de la model card describen de forma muy detallada el comportamiento esperado en cada cuarto de vuelta (1,25 s, 2,5 s, 3,75 s y 5 s), exigen velocidad angular constante, indican que solo rota el objeto mientras el resto de la geometria permanece rigida y fijan una camara bloqueada con fondo gris uniforme. El resultado es un esquema reproducible para generar giros de 360 grados coherentes a partir de una unica imagen.

## Capacidades

- Generacion de video image-to-video de tipo turntable o giro de 360 grados sobre el eje vertical.
- Control explicito de la velocidad de rotacion: el prompt especifica una revolucion completa constante en 5 segundos, sin pausas ni frenados.
- Mantenimiento de rigidez del objeto: la tapa, paneles, guarnecidos, accesorios y detalles (numero 12, triangulo de aviso, luces indicadoras) permanecen fijos durante toda la rotacion.
- Camara bloqueada y encuadre estable: distancia, altura y centrado del sujeto constantes sobre fondo de estudio gris uniforme.
- Capacidad de modelar el contenido de las vistas laterales y traseras (rejillas, correas, capa, mochila propulsora) mediante descripcion textual detallada en el prompt.
- Descripcion multimodal integrada con secciones de sonido ambiente y musica no diegetica (`overall_soundscape`, `non_diegetic_music`), orientada a salida con audio.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible (no es un modelo conversacional, es un workflow de imagen-a-video).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Generacion de vistas de 360 grados para assets de videojuego: a partir de una unica imagen del asset (por ejemplo, un cofre de botin con candado y mapa) se produce un video rotacional continuo de 5 segundos que sirve como referencia visual para modeladores y artistas.
- Fichas de producto o turntables de e-commerce: la camara bloqueada, el fondo gris uniforme y la iluminacion de estudio constante permiten obtener clips de producto listos para insertar en fichas o catalogos sin edicion posterior.
- Hojas de personaje (character sheets) rotacionales: el ejemplo del personaje "ranger woman" en pose A demuestra la generacion de vistas frontal, laterales y trasera con elementos como el carcaj y la capa descritos textualmente, util para previsualizar personajes antes del modelado.
- Previsualizacion de robots y criaturas estilizadas: el ejemplo del robot blanco y naranja con mochila propulsora y numero 7 en el pecho muestra la generacion de vistas laterales y traseras que revelan detalles no visibles en la imagen inicial.
- Prototipado rapido en pipelines de gamedev dentro de ComfyUI: al ser un workflow de ComfyUI, se integra en grafos ya existentes de generacion de assets y permite encadenar la generacion de la imagen base con el giro rotacional.
- Documentacion tecnica y presentaciones: los clips de 5 segundos con rotacion constante funcionan como material de soporte para documentacion de assets, trailers internos o revisones de arte.
- Creacion de datos sinteticos de entrenamiento para reconstruccion 3D: secuencias multi-vista controladas de un mismo objeto, con vistas intermedias en 1,25 s, 2,5 s, 3,75 s y 5 s, utiles como referencias para pipelines de vision por computador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio no contiene pesos (0,0 GB), por lo que el consumo dependera del modelo MiniMax H3 subyacente y de la configuracion del workflow en ComfyUI.
- GPU recomendadas: no disponibles. No se especifican modelos como A100, H100 o RTX 4090 en la documentacion facilitada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (el paquete esta etiquetado como `comfyui` y `workflow`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. Las salidas de ejemplo son clips de 5 segundos y una imagen (`media/04.jpeg`), sin datos de tiempos de generacion.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (workflows de image-to-video para turntables 3D) ni datos de rendimiento que permitan establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni codigo documentado en la informacion disponible: es un paquete de workflow con ejemplos, por lo que su utilidad depende de disponer del modelo MiniMax H3 y de ComfyUI correctamente configurados.
- No hay informacion sobre idiomas soportados, sesgos conocidos ni comportamiento fuera de los dominios descritos (assets 3D estilizados sobre fondo de estudio).
- Riesgo de alucinacion: no evaluable con los datos disponibles; en image-to-video el riesgo se manifiesta como deriva geometrica o cambios no deseados en el objeto, precisamente lo que los prompts de ejemplo intentan mitigar con instrucciones de rigidez extrema.
- La licencia `sint-fyi-model-license` (declarada como `other` en la model card) no esta detallada en la informacion proporcionada: es imprescindible revisar `LICENSE.md` antes de cualquier uso comercial.
- Sin descargas ni "likes" registrados: no existe validacion comunitaria del workflow en el momento de la consulta.
- Los ejemplos de la model card corresponden a prompts muy largos y especificos; resultados fuera de ese patron de prompt no estan documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sapiensinteticos/Sint-Turntable-H3-Workflow
- Licencia: https://huggingface.co/Sapiensinteticos/Sint-Turntable-H3-Workflow/blob/main/LICENSE.md
- Salidas de ejemplo citadas en la model card: `media/01.mp4`, `media/02.mp4`, `media/03.mp4`, `media/04.jpeg` (rutas relativas al repositorio)
