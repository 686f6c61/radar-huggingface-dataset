# siraxe/FUSION_ideogram_4.6

## Resumen

FUSION Ideogram-4.6 es un adaptador LoRA (training adapter) publicado por el usuario siraxe sobre el modelo base ideogram-ai/Ideogram-4.6-dev, orientado a la edicion e integracion de objetos en imagenes generadas o existentes. Su funcion principal es la mezcla ("blend") de un objeto en una escena de forma coherente, corrigiendo perspectiva e iluminacion, y anadiendo elementos de entorno como agua, niebla, luz de luna o luces de contorno.

El adaptador se distribuye en formato compatible con ComfyUI y esta etiquetado para el pipeline de Ideogram 4.6, con salidas de ejemplo en la propia model card para prompts de mezcla, correccion de perspectiva e iluminacion. Su relevancia radica en que permite un control fino de la composicion sin desplazamiento de pixel o color (pixel/color shift) en un rango de pesos de 0.7 a 1.4, lo que lo hace util para flujos de retoque e integracion de producto.

El repositorio ocupa 0.4 GB y se actualizo el 24 de diciembre de 2026. La model card indica dos versiones: v0.1, con menor calidad que el trabajo previo H3_Image_experiments del mismo autor pero sin desplazamiento de color, y v0.2, mas fuerte pero menos estable y mas oscura. No se proporcionan datos de licencia ni de arquitectura interna del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (training-adapter) sobre el modelo base ideogram-ai/Ideogram-4.6-dev; arquitectura interna del adaptador no disponible |
| Parametros totales | No disponible (tamano del repositorio: 0.4 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; la model card menciona una conversion de LoRA DMD2 de 2 pasos a ComfyUI |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | Compatible con ComfyUI; formato de fichero concreto no disponible |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA que se aplica sobre el difusor ideogram-ai/Ideogram-4.6-dev. La model card no detalla la arquitectura interna del adaptador (rango, dimensión de las matrices, capas objetivo) ni los datos de entrenamiento utilizados. Se indica que el rango de pesos recomendado para inferencia es de 0.7 a 1.4 y que el adaptador se ha probado con una conversion DMD2 de 2 pasos (distilacion por destilacion de coincidencia de distribucion) publicada por linoyts y convertida a ComfyUI.

Las dos versiones descritas difieren en su comportamiento: v0.1 se describe como menos potente que el trabajo previo H3_Image_experiments pero estable y sin desplazamiento de pixel o color; v0.2 se describe como mas fuerte pero menos estable y con una tendencia a oscurecer la imagen resultante. La model card incluye ejemplos de prompts orientados a instrucciones de edicion compuestas (mezclar, iluminar, anadir elementos), lo que sugiere que el adaptador se entrena o ajusta para seguir instrucciones de edicion sobre la imagen de entrada.

## Capacidades

- Edicion de imagenes guiada por instrucciones de texto: mezcla de objetos en escenas existentes, correccion de perspectiva e integracion de iluminacion (luz de contorno, iluminacion frontal, sombras oscuras).
- Adicion de elementos de entorno: agua, salpicaduras, niebla, luna.
- Preservacion de pixel y color en el rango de pesos recomendado (0.7 a 1.4), segun la model card.
- Compatibilidad con flujos de trabajo de ComfyUI mediante LoRA.
- Compatibilidad con configuraciones destiladas de 2 pasos (DMD2) convertidas a ComfyUI.
- Soporte de prompt en ingles (unico idioma declarado).
- No se documentan capacidades de tool calling, agentes, vision de entrada ni modo de razonamiento.

## Casos de uso

- Integracion de producto en escenas publicitarias: se parte de una fotografia de producto y una escena generada y se aplica el LoRA con instrucciones de mezcla e iluminacion para que el objeto quede integrado sin bordes recortados; el rango de pesos 0.7-1.4 permite ajustar la fuerza de la edicion sin alterar el color del producto.
- Correccion de perspectiva en composiciones: prompts que piden corregir la perspectiva permiten alinear objetos insertados con la geometria de la escena, util en trabajos de bricolaje y retoque.
- Creacion de escenas con atmosfera: la model card demuestra prompts que anaden agua, nebulizacion, luz de luna y salpicaduras, adecuados para ilustraciones de fantasia o bodegones.
- Retoque fotografico con iluminacion controlada: instrucciones como "front lighting, dark shadows" permiten rehacer la iluminacion de una imagen existente sin regenerar toda la imagen.
- Flujos acelerados en ComfyUI: al combinar el adaptador con la variante DMD2 de 2 pasos, es posible generar editaciones en pocos pasos, lo que reduce el coste por imagen en entornos de previsualizacion.
- Pruebas de integracion de marca: para equipos que validan como se ve un objeto en distintos entornos antes de una campana, el LoRA permite iterar sobre escenas sin desplazamiento de color del producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa 0.4 GB en disco; la VRAM necesaria depende del difusor base ideogram-ai/Ideogram-4.6-dev, cuyos requisitos no se detallan en la ficha.
- No se indican GPU recomendadas ni VRAM estimada para el modelo base.
- Compatible con ComfyUI; no se documentan otros motores de despliegue (vLLM, llama.cpp, TGI, Ollama no aplican a un difusor).
- Se menciona la conversion DMD2 de 2 pasos a ComfyUI, que reduce el numero de pasos de inferencia y, por tanto, el tiempo de generacion frente a configuraciones de mas pasos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| FUSION Ideogram-4.6 (siraxe) | LoRA de edicion | ideogram-ai/Ideogram-4.6-dev | en | no disponible | Mezcla de objetos, iluminacion y perspectiva; pesos 0.7-1.4 |
| H3_Image_experiments (siraxe) | Trabajo previo del mismo autor | No disponible | no disponible | no disponible | El autor indica que es de mayor calidad que FUSION v0.1 |
| Ideogram-4.6-dev-DMD2-2steps (linoyts) | Configuracion destilada de 2 pasos | ideogram-ai/Ideogram-4.6-dev | no disponible | no disponible | Usado como base para la conversion mencionada por el autor |

## Limitaciones y advertencias

- La version v0.1 se describe como inferior en calidad al trabajo previo H3_Image_experiments del mismo autor.
- La version v0.2 es menos estable y tiende a oscurecer la imagen.
- El adaptador solo declara soporte de ingles.
- La licencia no esta especificada, por lo que no se puede confirmar el uso comercial sin consultar con el autor y con los terminos del modelo base.
- No hay informacion sobre sesgos, riesgo de alucinacion visual o limitaciones de resolucion.
- El repositorio no tiene descargas registradas en el momento de la consulta, por lo que no existe validacion comunitaria amplia.
- Al ser un adaptador sobre un difusor, la calidad final depende del modelo base ideogram-ai/Ideogram-4.6-dev y de sus propias restricciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/siraxe/FUSION_ideogram_4.6
- Modelo base: https://huggingface.co/ideogram-ai/Ideogram-4.6-dev
- Trabajo previo del autor: https://huggingface.co/siraxe/H3_Image_experiments
- LoRA DMD2 de 2 pasos de linoyts: https://huggingface.co/linoyts/Ideogram-4.6-dev-DMD2-2steps
