# VoidEclipseAI/MiniMax-H3-ReFrame-VideoInpainting-LoRA

## Resumen

ReFrameVideo H3 LoRA es un adaptador LoRA para el modelo de generacion de video MiniMax H3 (variante Ref2VA) que convierte un montaje preliminar ("rough cut") en un plano final coherente. Lo desarrolla VoidEclipseAI como proyecto personal de codigo abierto, formado por este LoRA y un editor de video complementario, ReFrameVideo, donde los elementos del video se tratan como capas: se mueven, escalan, eliminan o se cambia la relacion de aspecto, y el LoRA hace que H3 regenere el clip completo y rellene los huecos dejados por la edicion.

La innovacion clave es el convenio de relleno: las zonas vacias del rough cut se pintan en gris plano (RGB 128) y se acompanan de una mascara por pixel. Sin el LoRA, H3 tiende a interpretar ese gris como parte de la imagen; el LoRA ensena al modelo base que ese valor significa "vacio, rellenalo", reconstruyendo fondo y contenido coherentes con el plano circundante y mezclando los bordes de los sujetos desplazados.

Es relevante ahora porque habilita edicion de video con control de composicion y camara virtual (push, pan, roll, dolly zoom, follow shot) sin reentrenar el modelo base, con un flujo accesible en ComfyUI. La version publicada del LoRA es la v1 y el repositorio ocupa 0,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre difusion de video (base: MiniMax H3 Ref2VA) |
| Parametros totales | no disponible para el LoRA; los del modelo base MiniMax H3 no se detallan en la informacion |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo base y de las capacidades de duracion del clip de H3) |
| Tipos de cuantizacion | no disponible para el LoRA (safetensors); el setup recomendado usa un checkpoint base INT8 con rotacion de convolucion (`minimax_h3_ref2va_int8_convrot.safetensors`) y un LoRA de aceleracion en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MiniMax H3 Community License Agreement (`minimax-h3-community-license-agreement`, marcada como `other`) |
| Formato de pesos | safetensors (`ReFrameVideo-H3-LoRA-v1.safetensors`), empaquetado de LoRA para ComfyUI |

## Arquitectura y entrenamiento

El artefacto es un LoRA (adaptador de bajo rango) aplicado sobre MiniMax H3 en su variante Ref2VA, un modelo de generacion y edicion de video con referencias de imagen, condicionado a mascara. La informacion no describe la arquitectura interna del modelo base ni del adaptador (rango, modulos atacados, numero de capas), ni el volumen de datos de entrenamiento o el esquema de optimizacion utilizado.

Lo que si se detalla es el diseno del condicionamiento: el LoRA fue entrenado con los mismos tipos de entrada que prepara la herramienta ReFrameVideo, es decir, un rough cut con los sujetos situados en su nueva posicion y las areas vacias rellenas exactamente con RGB 128, junto con una mascara de redibujado por pixel mas una banda fina de fusion. La mascara se convierte a la rejilla latente de H3 mediante el nodo `ReframeH3InpaintMask` del pack de nodos `ComfyUI-Reframe`, y se recomienda almacenarla sin perdida (por ejemplo, `.mov` codificado en PNG) para que el valor 255 no se degrade. Se puede suministrar opcionalmente una imagen de referencia del primer fotograma: sin ella el LoRA funciona, pero el fondo puede derivar a lo largo del clip.

## Capacidades

- Edicion de video video-a-video: regenera el clip completo a partir de un montaje preliminar y rellena las zonas marcadas como vacias.
- Relleno condicionado por mascara de inpainting con convenio de gris RGB 128.
- Reposicionamiento y reescalado de sujetos movidos dentro del plano, con fusion de bordes en el nuevo entorno.
- Cambio de relacion de aspecto (reframe) manteniendo el contenido del plano.
- Camara virtual: generacion de movimientos de camara nuevos (push, pan, roll, dolly zoom, follow shot) y distorsion de lente sobre metraje existente.
- Edicion por capas con linea de tiempo independiente por capa: corte, desplazamiento, cambio de velocidad, congelado e inversion.
- "AI Reenact": a partir de un plano y una persona, producir varias interpretaciones distintas.
- Control por imagenes de referencia y prompt (construidos automaticamente por ReFrameVideo).
- Integracion en ComfyUI mediante el nodo pack ComfyUI-Reframe.
- No se dispone de informacion sobre soporte de tool calling, agentes, capacidades multilingues o modos de razonamiento.

## Casos de uso

- Reencuadre de contenido existente para multiples plataformas: a partir de un plano rodado en 16:9 se generan versiones 9:16 o 1:1 con el LoRA rellenando el area descubierta, util para publicar el mismo material en vertical y horizontal sin volver a rodar.
- Sincronizacion de plano y fondo tras mover un sujeto: en piezas de producto o corporativas, mover una figura y ampliar el encuadre sin dejar huecos visibles, gracias al relleno con gris 128 y mascara por pixel.
- Limpieza y extension de escenarios en postproduccion: eliminar un elemento indeseado de una capa concreta y dejar que el LoRA reconstruya el fondo coherente con la escena circundante.
- Creacion de movimientos de camara en metraje de archivo: anadir push, pan, roll o dolly zoom a material sin esa cinematografia, con la camara virtual sobre la capa correspondiente.
- AI Reenact para pruebas de casting o prevision de actuacion: editar la linea de tiempo de un plano con una persona para obtener varias interpretaciones y comparar sin rodaje adicional.
- Prototipado rapido de montajes: validar la composicion y el encuadre con un rough cut barato antes de acometer un rodaje, generando un plano final previo con las referencias del primer fotograma.
- Flujos automatizados en ComfyUI: encolar generaciones desde una interfaz o script, con 6 pasos y un LoRA de aceleracion, para procesar lotes de clips cortos en una estacion de trabajo con RTX 4090.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento operativo proporcionado es una estimacion de tiempo de generacion: en una RTX 4090, un clip de unos 5 s a 768p (lado corto 768, por ejemplo 1344x768 en 16:9) tarda aproximadamente 4-5 minutos con los ajustes recomendados (6 pasos, LoRA a 1.0 y LoRA de aceleracion a 1.0).

## Requisitos de hardware

- El LoRA en si ocupa el repositorio completo de 0,8 GB, por lo que su carga en VRAM es marginal frente al modelo base.
- El requisito real de VRAM lo impone MiniMax H3 Ref2VA: la informacion no cuantifica la VRAM necesaria, pero el setup recomendado usa el checkpoint base en INT8 con rotacion de convolucion, lo que reduce la huella frente a BF16.
- GPU recomendada por el autor: RTX 4090, con la que un clip de ~5 s a 768p se genera en unos 4-5 minutos.
- No se confirma que quepa en GPU consumer de gama inferior; no disponible informacion para RTX 3090, 4080, 4070 o tarjetas con menos de 24 GB.
- Opciones de despliegue: ComfyUI con el modelo base MiniMax H3, el LoRA en `ComfyUI/models/loras/` y el nodo pack `ComfyUI-Reframe`; tambien es posible usarlo en un workflow propio de ComfyUI replicando el formato de las entradas.
- No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no aplican a un modelo de difusion de video.
- Se dispone de espejo en ModelScope para descargas mas rapidas en China continental.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / duracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReFrameVideo H3 LoRA (este) | LoRA de inpainting de video sobre MiniMax H3 Ref2VA | no disponible (LoRA, repo de 0,8 GB) | no disponible; clips de ~5 s a 768p en las pruebas del autor | MiniMax H3 Community License Agreement | Hugging Face y espejo en ModelScope |
| MiniMax H3 (Ref2VA) | Modelo base de video con referencias | no disponible en la informacion | no disponible | MiniMax H3 Community License Agreement | Hugging Face (MiniMaxAI/MiniMax-H3) y Comfy-Org/MiniMax-H3 |
| Pika H3 Flex | LoRA de aceleracion para H3 | no disponible | no aplica (adaptador) | no disponible en la informacion | Hugging Face (Pika-Labs/Pika-H3-Flex) y copia en Comfy-Org/MiniMax-H3 |

No hay datos de benchmarks ni de otros LoRA de inpainting de video comparables en la informacion proporcionada; la comparativa con alternativas de la misma tarea queda como no disponible.

## Limitaciones y advertencias

- Dependencia estricta del formato de entrada: si el rough cut no usa exactamente RGB 128 en las zonas vacias o la mascara no se convierte con `ReframeH3InpaintMask` y se guarda sin perdida, los resultados se degradan.
- Sin imagen de referencia del primer fotograma, el fondo puede derivar durante el clip; se recomienda aportar un primer fotograma limpio.
- Sesgos conocidos del modelo base no documentados en la informacion; al ser un adaptador de un modelo de difusion, puede reproducir sesgos presentes en el modelo y en los datos de referencia.
- Riesgo de alucinacion visual: al regenerar el clip completo, el relleno de las zonas vacias es una invencion plausible del fondo, no una reconstruccion del material original; conviene revisar los planos generados antes de darlos por buenos.
- Uso comercial sujeto a la MiniMax H3 Community License Agreement, no a una licencia permisiva; hay que revisar el archivo `LICENSE` del repositorio y mantener el archivo `NOTICE` exigido para derivados de MiniMax H3.
- El LoRA es la version v1 y no se ha actualizado desde su publicacion: las funciones nuevas del editor (camara virtual, edicion por capas de linea de tiempo) no implican nueva version del adaptador.
- Coste de generacion alto: minutos por cada clip de ~5 s incluso en una RTX 4090, lo que condiciona su uso interactivo en produccion.
- Idioma y cobertura geopolitica: no hay datos sobre rendimiento multilingue ni sobre calidad del condicionamiento textual en castellano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VoidEclipseAI/MiniMax-H3-ReFrame-VideoInpainting-LoRA
- Modelo base MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Repositorio ReFrameVideo en GitHub: https://github.com/VoidEclipseAI/ReFrameVideo
- Changelog de ReFrameVideo: https://github.com/VoidEclipseAI/ReFrameVideo/blob/main/CHANGELOG.md
- Guia de instalacion: https://github.com/VoidEclipseAI/ReFrameVideo/blob/main/docs/安装.md
- Espejo en ModelScope: https://modelscope.cn/models/VoidEclipseAI/ReFrameVideo-LoRA
- Pika H3 Flex (LoRA de aceleracion): https://huggingface.co/Pika-Labs/Pika-H3-Flex
- Copia de MiniMax H3 para ComfyUI: https://huggingface.co/Comfy-Org/MiniMax-H3
