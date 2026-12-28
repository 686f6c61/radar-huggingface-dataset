# VoidEclipseAI/ReFrameVideo-LoRA

## Resumen

ReFrameVideo-LoRA es un adaptador LoRA desarrollado por VoidEclipseAI para el modelo de generacion de video MiniMax H3 (variante Ref2VA), orientado a edicion de video y video inpainting. Su proposito concreto es convertir un montaje aproximado ("rough cut") en un plano terminado: el LoRA ensena a H3 que las zonas pintadas en gris plano RGB 128 representan areas vacias que deben regenerarse, de modo que el modelo rellena huecos, conserva los sujetos reubicados y mezcla sus bordes con el entorno.

Forma parte de ReFrameVideo, un proyecto personal de codigo abierto compuesto por este LoRA y un editor de video complementario en el que los elementos de un plano se manejan como capas, al estilo de Photoshop: se mueven, escalan, recortan o eliminan, y se cambia la relacion de aspecto. Tras la edicion, el LoRA permite que H3 regenere el clip completo y complete las zonas afectadas.

Es relevante ahora porque cubre un caso de uso practico muy demandado (reencuadre, ampliacion de plano, borrado de objetos y "AI Reenact") sobre un modelo de video de ultima generacion, con integracion directa en ComfyUI y un coste de inferencia contenido: unos 4-5 minutos por clip de 5 segundos en una RTX 4090 con 6 pasos y el LoRA de aceleracion Pika H3 Flex. El repositorio acumula 7039 descargas y 65 likes desde su publicacion en noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base MiniMax H3 Ref2VA (arquitectura del base: no disponible) |
| Parametros totales | No disponible (repo de 0,8 GB; el fichero principal es `ReFrameVideo-H3-LoRA-v1.safetensors`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el LoRA; el modelo base recomendado se distribuye en int8 (`minimax_h3_ref2va_int8_convrot.safetensors`) y el LoRA de aceleracion en bf16 |
| Idiomas soportados | No disponible |
| Licencia | MiniMax H3 Community License Agreement (`license_name: minimax-h3-community-license-agreement`, etiqueta `license: other`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un LoRA, no de un modelo completo: un conjunto de matrices de bajo rango que se aplican sobre los pesos del modelo base MiniMaxAI/MiniMax-H3 en su variante Ref2VA (referencia a video). El autor no publica detalles sobre la arquitectura interna del transformer base, el rango del adaptador ni el numero de parametros entrenados.

El entrenamiento se realizo especificamente sobre entradas preparadas igual que las genera ReFrameVideo: un rough cut con los sujetos en su nueva posicion y las zonas vacias pintadas en gris RGB 128, junto con una mascara de redibujado por pixel que cubre las areas vacias mas una banda fina de mezcla. El objetivo del adaptador es que H3 interprete el gris 128 como "vacio, rellename", en lugar de tratarlo como contenido de la imagen. Opcionalmente se puede aportar una imagen de referencia del primer fotograma: el LoRA funciona sin ella, pero con ella el fondo permanece mucho mas estable durante el clip. No hay informacion sobre volumen de datos, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Edicion de video mediante regeneracion completa del plano: rellena las zonas vacias con fondo o contenido coherente con el plano circundante.
- Video inpainting con mascara por pixel (conversion a la rejilla de latentes de H3 mediante el nodo `ReframeH3InpaintMask`).
- Conservacion y recolocacion de sujetos: mantiene a los sujetos movidos y mezcla sus bordes con el nuevo entorno.
- Reencuadre y cambio de relacion de aspecto (por ejemplo, ampliacion de plano a 16:9 sin perder continuidad visual).
- Borrado de objetos y elementos del plano (al eliminarlos como capa, el LoRA rellena el hueco).
- Movimiento de camara virtual y animacion: push, pan, roll, dolly zoom, plano de seguimiento y distorsion de lente, con relleno de lo que la camara revela.
- Edicion por capas con linea de tiempo: corte, desplazamiento, cambio de velocidad, congelado e inversion, con relleno de lo eliminado; habilita "AI Reenact" (una toma, una persona, varias interpretaciones).
- Condicionamiento por imagenes de referencia para controlar el plano final.
- Integracion con ComfyUI mediante el node pack `ComfyUI-Reframe` y con el editor ReFrameVideo.
- No hay informacion sobre tool calling, razonamiento multimodal, audio ni capacidades textuales propias, al tratarse de un adaptador de video.

## Casos de uso

- Reencuadre de material existente: a partir de un plano rodado en una relacion de aspecto, se amplia o cambia a otra (por ejemplo, 1344x768 para 16:9) y el LoRA rellena el area nueva que revela el encuadre.
- Borrado de objetos en postproduccion: se elimina una capa (un cartel, un transeunte, un reflector) y el modelo regenera el fondo coherente con el resto del plano.
- Ampliacion de decorado o extension de plano: se escala o desplaza la capa del sujeto y el LoRA pinta el fondo adicional necesario para cubrir el hueco.
- Movimiento de camara virtual sobre metraje fijo: se anade un push, pan o dolly zoom a una toma existente y el LoRA genera lo que la camara revela fuera del encuadre original.
- AI Reenact en publicidad y contenido: con edicion por capas y linea de tiempo, se generan varias interpretaciones del mismo plano con una sola persona y una sola toma.
- Flujos de trabajo en ComfyUI para estudios pequenos: el LoRA se coloca en `ComfyUI/models/loras/` y se combina con el modelo base int8 y el LoRA de aceleracion Pika H3 Flex para producir clips de unos 5 segundos en 4-5 minutos en una RTX 4090.
- Prototipado rapido de montaje: el editor ReFrameVideo prepara automaticamente el rough cut, la mascara, las referencias y el prompt, y encola el workflow, lo que permite iterar sobre un plano sin construir el pipeline a mano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica referencia de rendimiento es la del autor: con el modelo base `minimax_h3_ref2va_int8_convrot.safetensors`, el LoRA a fuerza 1.0, el LoRA de aceleracion Pika H3 Flex a 1.0 y 6 pasos, un clip de unos 5 segundos a 768p se genera en aproximadamente 4-5 minutos en una RTX 4090.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base recomendado es una variante int8, y el autor reporta ejecucion funcional en una RTX 4090 (24 GB), por lo que el conjunto cabe en 24 GB de VRAM con esa configuracion.
- GPU recomendadas: RTX 4090 (configuracion validada por el autor). No hay datos publicados para A100, H100 u otras GPU.
- GPU de consumo: si, cabe en una RTX 4090 segun la configuracion recomendada del autor. No hay informacion sobre GPUs con menos VRAM.
- Opciones de despliegue: ComfyUI (via el node pack `ComfyUI-Reframe` y el editor ReFrameVideo); el LoRA se instala en `ComfyUI/models/loras/`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un pipeline de video de este tipo.
- Latencia y throughput estimados: aproximadamente 4-5 minutos por clip de unos 5 segundos a 768p en RTX 4090 con 6 pasos y el LoRA de aceleracion.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ReFrameVideo-LoRA (VoidEclipseAI) | LoRA sobre MiniMax H3 Ref2VA, video-to-video / inpainting | No disponible (repo 0,8 GB) | No disponible | ~4-5 min por clip de 5 s a 768p en RTX 4090 (6 pasos) | MiniMax H3 Community License Agreement | Hugging Face y espejo en ModelScope |
| MiniMax H3 Ref2VA (MiniMaxAI) | Modelo base de generacion/edicion de video | No disponible | No disponible | No disponible | MiniMax H3 Community License Agreement | Hugging Face (`MiniMaxAI/MiniMax-H3`), copia en `Comfy-Org/MiniMax-H3` |
| Pika H3 Flex (Pika-Labs) | LoRA de aceleracion sobre MiniMax H3 Ref2VA | No disponible | No disponible | No disponible | No disponible | Hugging Face (`Pika-Labs/Pika-H3-Flex`) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a tipo, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: el modelo regenera el plano completo, no solo las zonas enmascaradas; el autor advierte de que, sin imagen de referencia del primer fotograma, el fondo puede derivar a lo largo del clip. Con una referencia limpia la estabilidad mejora notablemente.
- Dependencia de las condiciones de entrenamiento: los resultados son mejores cuando la entrada coincide con la preparada por ReFrameVideo (rough cut con zonas vacias exactamente en RGB 128 y mascara sin perdida, por ejemplo en `.mov` codificado en PNG para que 255 siga siendo 255). Desviarse de ese formato degrada el resultado.
- La mascara debe convertirse a la rejilla de latentes de H3 con el nodo `ReframeH3InpaintMask`; no hacerlo rompe el condicionamiento esperado.
- Restricciones de licencia: el LoRA es una modificacion de MiniMax H3 y se distribuye bajo la MiniMax H3 Community License Agreement, con un fichero `NOTICE` obligatorio para derivados. Es imprescindible revisar los terminos antes de un uso comercial.
- Longitud de contexto e idiomas: no disponibles; al ser un adaptador de video, no hay informacion sobre soporte linguistico.
- No se publican detalles sobre el rango del LoRA, el numero de parametros entrenados ni el dataset utilizado, lo que dificulta evaluar su robustez fuera de los casos demostrados.
- En produccion conviene validar la consistencia temporal del fondo y los bordes de mezcla en cada plano, ya que la regeneracion completa puede introducir variaciones no deseadas en elementos que no se querian tocar.

## Enlaces

- Hugging Face: https://huggingface.co/VoidEclipseAI/ReFrameVideo-LoRA
- Repositorio GitHub de ReFrameVideo: https://github.com/VoidEclipseAI/ReFrameVideo
- Changelog: https://github.com/VoidEclipseAI/ReFrameVideo/blob/main/CHANGELOG.md
- Guia de instalacion: https://github.com/VoidEclipseAI/ReFrameVideo/blob/main/docs/安装.md
- Espejo en ModelScope: https://modelscope.cn/models/VoidEclipseAI/ReFrameVideo-LoRA
- Modelo base MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- LoRA de aceleracion Pika H3 Flex: https://huggingface.co/Pika-Labs/Pika-H3-Flex
- Copia para ComfyUI de MiniMax H3: https://huggingface.co/Comfy-Org/MiniMax-H3
