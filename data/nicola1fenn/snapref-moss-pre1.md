# Nicola1Fenn/SnapRef-Moss-PRE1

## Resumen

SnapRef Moss PRE1 es un adaptador de referencia de personaje para el modelo de difusion MOSS-Image, publicado por Nicola1Fenn (identidad asociada al proyecto SnapRef de ArcAnima). Su funcion es permitir la generacion de imagenes de un personaje concreto en escenas nuevas a partir de una a cuatro imagenes de referencia, sin necesidad de entrenar una LoRA ni de escribir una descripcion del personaje en el prompt. El adaptador se acopla al modelo base OpenMOSS-Team/MOSS-Image-Base y esta pensado para su uso dentro de ComfyUI mediante un nodo personalizado.

Se trata de una version preview (PRE1) con un unico modo de funcionamiento: el personaje se reconstruye junto con el estilo visual de la imagen de referencia, de forma que el resultado hereda la estetica de la foto aportada (desde colores planos hasta pintura suave). El autor lo presenta como un adaptador independiente del SnapRef para Anima, con ficheros y nodos no intercambiables entre ambos.

El repositorio ocupa 0,6 GB y se distribuye como fichero unico de difusion en formato safetensors bajo licencia Apache 2.0. No se dispone de informacion sobre arquitectura interna, numero de parametros, contexto ni idiomas soportados en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador de difusion sobre MOSS-Image-Base) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (diffusion-single-file) |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura interna del adaptador en la model card proporcionada. Por los tags y la libreria declarada (`diffusion-single-file`), se trata de un adaptador que se carga junto al modelo base MOSS-Image-Base dentro de un pipeline de difusion texto-a-imagen. El adaptador acepta entre una y cuatro imagenes de referencia de un mismo personaje y combina la informacion de identidad con el prompt de escena.

El autor indica que no requiere entrenamiento de LoRA ni caption de la imagen de referencia, y que cada imagen se procesa de forma independiente, lo que permite combinar un primer plano del rostro con una imagen de cuerpo entero. No se especifican datos de entrenamiento, numero de pasos, composicion del dataset ni si hubo tecnicas de ajuste tipo RLHF o DPO (no aplicables habitualmente a modelos de difusion). Tampoco se detalla si emplea atencion de referencia cruzada, inyeccion de embeddings de identidad u otro mecanismo.

## Capacidades

- Generacion de imagenes texto-a-imagen condicionada por una a cuatro imagenes de referencia de un personaje.
- Consistencia de personaje entre escenas: el mismo personaje puede colocarse en poses, lugares y encuadres distintos manteniendo su identidad.
- Transferencia de estilo implicita: el resultado adopta la estetica de la imagen de referencia (desde colores planos tipo cut-out hasta pintura suave), sin parametro adicional para controlarlo.
- Soporte de multiples referencias del mismo personaje (hasta cuatro), utiles para combinar primer plano y cuerpo entero.
- Seleccion entre dos looks: permite aportar dos imagenes del mismo personaje con atuendos distintos y asignar un peso (Weight) a cada una.
- Cambio de atuendo mediante prompt, con ajuste de Fidelity entre 0,5 y 0,75 si el atuendo original persiste.
- Integracion con ComfyUI mediante nodo personalizado (ComfyUI-SnapRef-Moss).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de audio o vision mas alla de la referencia de imagen.

## Casos de uso

- Ilustracion de personajes recurrentes para webcomic o novela ligera: se aporta una imagen del personaje y se generan multiples escenas (cafe, campo de flores, anden de tren) manteniendo la identidad, lo que reduce el trabajo de redibujado manual.
- Previsualizacion de storyboards: con una sola referencia y prompts que describen solo lugar, luz, pose y encuadre, se producen variaciones rapidas de una misma escena para decidir composicion antes de la produccion final.
- Creacion de contenido para redes sociales con personaje fijo: el adaptador permite publicar al mismo personaje en contextos distintos sin reentrenar un modelo por cada publicacion.
- Prototipado de merchandising o arte promocional: se generan al personaje en poses y situaciones (concierto de jazz, azotea al atardecer) para evaluar lineas de producto o campanas.
- Iteracion de diseno de vestuario: usando dos referencias con atuendos distintos y pesos por imagen, el disenador compara looks o explora variantes nombrando la prenda en el prompt.
- Integracion en pipelines de generacion por lotes en ComfyUI: el nodo SnapRef Moss permite encadenar el adaptador con otros nodos del grafo para producir series de imagenes de un mismo personaje de forma automatizada.
- Ilustracion de fan art o proyectos derivados: al estar bajo Apache 2.0, puede emplearse en proyectos personales y comerciales respetando las condiciones de la licencia y del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente galerias cualitativas de ejemplos (diecisiete salidas en una galeria, ocho escenas a partir de una sola referencia) sin metricas cuantitativas de similitud de identidad, FID, CLIP score ni comparaciones numericas con otros adaptadores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base MOSS-Image-Base, no documentado en la informacion proporcionada. El adaptador en si ocupa 0,6 GB en disco.
- GPU recomendadas: no disponibles. Al tratarse de un adaptador sobre un modelo de difusion de imagen, el requisito real lo marca el modelo base; se recomienda consultar la model card de OpenMOSS-Team/MOSS-Image-Base.
- Compatibilidad con GPU de consumo: no confirmada en la documentacion; depende del modelo base y de la precision de carga.
- Opciones de despliegue: ComfyUI mediante el nodo personalizado ComfyUI-SnapRef-Moss; existe una demo en Hugging Face Spaces (snapref-moss).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SnapRef Moss PRE1 | Adaptador de referencia para MOSS-Image | no disponible | no aplica | Apache 2.0 | Hugging Face, Civitai, ComfyUI |
| SnapRef para Anima | Adaptador de referencia para Anima | no disponible | no aplica | no disponible | Referenciado por el autor como no intercambiable |
| MOSS-Image-Base | Modelo base texto-a-imagen | no disponible | no aplica | no disponible | Hugging Face (OpenMOSS-Team) |

No se dispone de datos cuantitativos de rendimiento que permitan una comparacion numerica con alternativas como IP-Adapter, InstantID o adaptadores de referencia similares; la informacion proporcionada no incluye tales comparaciones.

## Limitaciones y advertencias

- Es una version preview (PRE1) con un unico modo de funcionamiento; no se documentan modos adicionales ni ajustes finos mas alla de Weight y Fidelity.
- El estilo de la imagen de referencia se transfiere de forma inevitable: no es posible separar identidad y estetica en esta version.
- Inconsistencias observadas por el propio autor: en la galeria de ocho escenas, el sombrero desaparece en cuatro de ellas y el traje se convierte en camisa en el campo de flores; los detalles pequenos pueden cambiar entre escenas.
- No es intercambiable con SnapRef para Anima: ficheros y nodos son distintos y no deben mezclarse.
- No se documentan sesgos conocidos, riesgo de alucinacion (en el sentido de fidelidad del personaje) ni limitaciones de idioma; los prompts de la model card estan en ingles.
- Licencia Apache 2.0 para el adaptador, pero el uso comercial queda sujeto tambien a las condiciones del modelo base MOSS-Image-Base, no detalladas en esta informacion.
- No hay datos publicados de benchmarks, por lo que la evaluacion de calidad depende de inspeccion cualitativa.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy temprana y escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nicola1Fenn/SnapRef-Moss-PRE1
- Pesos (descarga directa): https://huggingface.co/0ppxnhximxr/SnapRef-Moss-PRE1/resolve/main/snapref_moss_v1_pre1.safetensors
- Repositorio espejo en Hugging Face: https://huggingface.co/0ppxnhximxr/SnapRef-Moss-PRE1
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/0ppxnhximxr/snapref-moss
- Repositorio GitHub del proyecto SnapRef: https://github.com/ArcAnima/SnapRef
- Nodo ComfyUI: https://huggingface.co/0ppxnhximxr/SnapRef-Moss-PRE1/tree/main/comfyui/ComfyUI-SnapRef-Moss
- Pagina en Civitai: https://civitai.com/models/3028191/snapref?modelVersionId=3497592
- Apoyo al autor (Ko-fi): https://ko-fi.com/luis3207
- Modelo base MOSS-Image-Base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
