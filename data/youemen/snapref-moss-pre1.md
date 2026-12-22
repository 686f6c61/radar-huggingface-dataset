# youemen/SnapRef-Moss-PRE1

## Resumen

SnapRef Moss PRE1 es un adaptador de referencia de imagen para el modelo de difusion MOSS-Image, desarrollado por el usuario youemen y publicado en Hugging Face. Su funcion es mantener la consistencia de un personaje a lo largo de nuevas generaciones: se le proporcionan entre una y cuatro imagenes de referencia de un mismo personaje y un prompt que describe unicamente la escena, la pose y la camara, sin necesidad de entrenar un LoRA ni de escribir una descripcion del personaje.

El adaptador se apoya en el modelo base OpenMOSS-Team/MOSS-Image-Base y se distribuye como un unico archivo safetensors (0,6 GB) para su uso en ComfyUI mediante un nodo personalizado. Es una version preview con un unico modo de funcionamiento: el personaje se genera junto con el estilo visual de la imagen de referencia, de modo que el resultado hereda la estetica de la foto aportada.

Su relevancia radica en que elimina el coste de entrenamiento de LoRA para consistencia de personajes en flujos de generacion de imagen, algo especialmente util en produccion de contenido con personajes recurrentes (anime, ilustracion, storyboards) y en entornos donde se requiere iteracion rapida con multiples vistas del mismo personaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de difusion sobre MOSS-Image (modelo base de difusion texto-a-imagen); arquitectura interna no disponible |
| Parametros totales | no disponible (peso del archivo: 0,6 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors de precision completa o media, no especificada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (archivo unico, `snapref_moss_v1_pre1.safetensors`) |

## Arquitectura y entrenamiento

SnapRef Moss PRE1 es un adaptador de referencia (reference adapter) para el modelo de difusion MOSS-Image, segun se indica en la model card (`base_model_relation: adapter`). No se detalla en la informacion disponible la arquitectura interna del adaptador (bloques de atencion cruzada, inyeccion de caracteristicas de la imagen de referencia, etc.), ni el numero de parametros, ni la composicion del dataset de entrenamiento, ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal descrita por el autor es la transferencia conjunta de identidad y estilo: el adaptador no solo conserva los rasgos del personaje de la imagen de referencia, sino tambien su estilo de dibujo (desde colores planos tipo cut-out hasta pintura suave). Ademas, admite hasta cuatro imagenes de referencia del mismo personaje y un parametro de Weight por referencia para elegir entre dos looks distintos, asi como un parametro Fidelity para atenuar el anclaje al vestuario de la referencia.

## Capacidades

- Generacion de imagenes texto-a-imagen con un personaje consistente a partir de una a cuatro imagenes de referencia.
- Transferencia del estilo visual de la imagen de referencia junto con la identidad del personaje.
- Composicion de multiples vistas del mismo personaje (primeros planos y cuerpo entero) en una misma generacion.
- Control de peso por referencia (Weight) para seleccionar entre dos looks o vestuarios distintos.
- Control de fidelidad (Fidelity) para permitir cambios de vestuario manteniendo la identidad.
- Integracion en ComfyUI mediante un nodo personalizado (ComfyUI-SnapRef-Moss).
- Generacion de escenas, poses y encuadres arbitrarios mediante prompt, sin describir al personaje.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de audio.

## Casos de uso

- Produccion de contenido con personaje recurrente en anime: el adaptador permite generar el mismo personaje en multiples escenas (cafeteria, campo de flores, tren, puente nocturno) a partir de una unica imagen de referencia, sin entrenar un LoRA por personaje, lo que reduce drasticamente el tiempo de configuracion en pipelines de ilustracion.
- Storyboards y narrativa visual: con un prompt que solo describe lugar, luz, pose y encuadre, se pueden generar secuencias de planos coherentes de un mismo personaje, util para previsualizacion de guiones o comics.
- Diseno de personajes y hojas de personaje: combinando hasta cuatro imagenes de referencia (primer plano del rostro y cuerpo entero), se pueden obtener vistas complementarias del personaje manteniendo consistencia entre ellas.
- Cambio de vestuario manteniendo identidad: nombrando la nueva prenda en el prompt y bajando Fidelity a un rango de 0,5 a 0,75, el modelo permite cambiar la ropa del personaje sin perder su rostro ni su estilo.
- Seleccion entre dos estilos o atuendos: asignando un Weight distinto a cada imagen de referencia, el modelo interpola entre dos looks del mismo personaje, util para exploracion de variantes de diseno.
- Prototipado rapido en ComfyUI: al distribuirse como archivo safetensors unico y nodo personalizado, se integra en flujos de trabajo existentes de ComfyUI para iterar sobre escenas con el mismo personaje sin reentrenamiento.
- Generacion de material promocional o fan art con personaje fijo: la transferencia de estilo de la referencia permite mantener la estetica de la obra original en nuevas ilustraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el archivo del adaptador ocupa 0,6 GB, pero la inferencia requiere ademas cargar el modelo base MOSS-Image, cuyo requisito de VRAM no se especifica en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base MOSS-Image, no documentado aqui.
- Opciones de despliegue: ComfyUI mediante el nodo personalizado ComfyUI-SnapRef-Moss; tambien existe una demo en Hugging Face Spaces. No se documentan otros backends (vLLM, llama.cpp, Ollama, TGI no aplican a un modelo de difusion de imagen).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SnapRef Moss PRE1 | Adaptador de referencia para MOSS-Image | no disponible (0,6 GB) | no disponible | no disponible | Apache 2.0 | Hugging Face, Civitai, ComfyUI, Space |
| SnapRef para Anima | Adaptador de referencia para Anima | no disponible | no disponible | no disponible | no disponible | GitHub del proyecto (archivos y nodos no intercambiables) |
| MOSS-Image-Base | Modelo base de difusion texto-a-imagen | no disponible | no disponible | no disponible | no disponible | Hugging Face (OpenMOSS-Team) |

Nota: el autor indica explicitamente que SnapRef Moss PRE1 es un adaptador separado de SnapRef para Anima y que los archivos y nodos no son intercambiables entre ambos.

## Limitaciones y advertencias

- Es una version preview con un unico modo de funcionamiento: el personaje se genera siempre junto con el estilo visual de la imagen de referencia, sin opcion documentada de desacoplar ambos.
- Inconsistencias observadas por el propio autor: en una serie de ocho escenas generadas desde una unica referencia, el sombrero desaparece en cuatro de las ocho imagenes y el traje se convierte en camisa en una de ellas.
- El cambio de vestuario puede no aplicarse de forma completa si la prenda original persiste; se recomienda bajar Fidelity entre 0,5 y 0,75.
- No se documentan sesgos conocidos, riesgos de alucinacion ni limitaciones de idioma en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base MOSS-Image tiene su propia licencia que debe verificarse por separado antes de uso en produccion.
- El adaptador depende del modelo base OpenMOSS-Team/MOSS-Image-Base; no es un modelo autonomo y no puede ejecutarse sin el.
- Los archivos y nodos de SnapRef Moss no son intercambiables con los de SnapRef para Anima.
- No se dispone de datos de rendimiento, benchmarks ni requisitos de hardware verificados.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/youemen/SnapRef-Moss-PRE1
- Hugging Face (pesos alternativos): https://huggingface.co/0ppxnhximxr/SnapRef-Moss-PRE1
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/0ppxnhximxr/snapref-moss
- GitHub del proyecto: https://github.com/ArcAnima/SnapRef
- Nodo ComfyUI: https://huggingface.co/0ppxnhximxr/SnapRef-Moss-PRE1/tree/main/comfyui/ComfyUI-SnapRef-Moss
- Civitai: https://civitai.com/models/3028191/snapref?modelVersionId=3497592
- Ko-fi del autor: https://ko-fi.com/luis3207
- Discord: https://discord.gg/9JfBRpAmPZ
