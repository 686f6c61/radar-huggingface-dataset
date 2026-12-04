# VoidEclipseAI/MiniMax-H3-ReFrame-VideoInpainting-LoRA

## Resumen

MiniMax-H3-ReFrame-VideoInpainting-LoRA es un adaptador LoRA desarrollado por VoidEclipseAI sobre el modelo de vídeo MiniMax H3 (variante Ref2VA). Su función es convertir un montaje aproximado de vídeo (rough cut) en un clip final coherente: el usuario recoloca, escala o elimina elementos como capas en un editor, y la LoRA enseña al modelo base a interpretar las zonas vacías pintadas en gris (RGB 128) como regiones a regenerar, rellenándolas con contenido de fondo coherente con el plano y fusionando los bordes de los sujetos desplazados.

El adaptador resuelve un problema concreto de los flujos de edición de vídeo generativo: sin él, MiniMax H3 tiende a conservar o copiar las áreas grises como si formaran parte de la imagen. La LoRA se integra en ComfyUI y forma parte del proyecto de código abierto ReFrameVideo, que incluye el editor y el nodo de enmascarado necesarios para preparar las entradas que espera el modelo.

El repositorio ocupa 0,7 GB y contiene un único archivo de pesos en formato safetensors. Se distribuye bajo la MiniMax H3 Community License Agreement, la misma licencia del modelo base, y está pensado para edición de vídeo en posproducción, cambio de relación de aspecto y reencuadre de planos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre MiniMax H3 Ref2VA, modelo de difusión vídeo-a-vídeo |
| Parametros totales | no disponible (el adaptador se distribuye como archivo safetensors de 0,7 GB; los parámetros del modelo base no se detallan en la información disponible) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El modelo base recomendado se distribuye en int8 (`minimax_h3_ref2va_int8_convrot.safetensors`); la LoRA se usa en precisión nativa sobre ese peso |
| Idiomas soportados | no disponible |
| Licencia | MiniMax H3 Community License Agreement (license: other) |
| Formato de pesos | safetensors (`ReFrameVideo-H3-LoRA-v1.safetensors`) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de bajo rango aplicado sobre MiniMax H3 Ref2VA, un modelo de generación y edición de vídeo del que no se detallan en la información disponible ni el número de parámetros, ni la arquitectura interna (transformer de difusión, atención, etc.), ni el volumen de tokens de entrenamiento. La LoRA modifica el comportamiento del modelo base para que asocie el valor de píxel gris 128 con una instrucción implícita de relleno: las regiones marcadas como vacías se regeneran con contenido de escena, mientras que los sujetos recolocados se preservan y sus bordes se mezclan con el nuevo entorno.

El flujo de entrenamiento e inferencia depende de dos entradas preparadas por el editor ReFrameVideo: un rough cut con los sujetos en su nueva posición y las zonas vacías en gris exacto RGB 128, y una máscara por píxel de redibujado que cubre las áreas vacías más una banda fina de fusión. La máscara se convierte a la rejilla latente de H3 mediante el nodo `ReframeH3InpaintMask` del paquete `ComfyUI-Reframe`. El autor indica que la LoRA se entrenó únicamente con metraje de acción real, sin contenido generado por IA. No se especifican en la información disponible detalles sobre RLHF, DPO ni la composición exacta del dataset.

## Capacidades

- Relleno de vídeo (video inpainting) sobre regiones enmascaradas, interpretando el gris RGB 128 como zona vacía a regenerar.
- Reencuadre y cambio de relación de aspecto: amplía el plano rellenando el espacio nuevo con fondo coherente.
- Recolocación, escalado y eliminación de sujetos por capas, manteniendo al sujeto movido y regenerando su entorno.
- Fusión de bordes entre los sujetos desplazados y el fondo regenerado.
- Uso opcional de una imagen de primer fotograma como referencia para estabilizar el fondo durante el clip.
- Soporte de imágenes de referencia adicionales (`<Picture N>`) para fondo o personajes.
- Integración con ComfyUI mediante el nodo pack ComfyUI-Reframe y el editor ReFrameVideo.
- Generación vídeo-a-vídeo (pipeline `video-to-video`) con prompts en el formato de seis secciones Ref2VA de H3.
- No dispone de tool calling, function calling, razonamiento multi-paso ni capacidades de agente: es un adaptador de generación de vídeo.

## Casos de uso

- Reencuadre de plano a otra relación de aspecto: se cambia el aspect ratio en el editor, se generan las zonas nuevas en gris y la LoRA rellena el espacio adicional con fondo coherente, útil para adaptar material rodado en 16:9 a formatos verticales de redes sociales.
- Eliminación de objetos o personas del plano: se borra el elemento en el editor, la zona queda en gris y la LoRA regenera el fondo que había detrás, aprovechando su capacidad de inpainting sobre máscaras por píxel.
- Recolocación de sujetos dentro del encuadre: se mueve o escala un sujeto como capa y la LoRA conserva al sujeto en su nueva posición mientras rellena el hueco que deja y fusiona los bordes.
- Posproducción de planos estáticos o con movimiento suave: el autor indica que este tipo de planos funcionan mejor, por lo que encaja en correcciones de encuadre y composición en montaje final.
- Flujos de trabajo en ComfyUI: el adaptador se puede cargar en un grafo propio con el nodo `ReframeH3InpaintMask` y el formato de prompt Ref2VA, integrándose en pipelines de edición automatizados.
- Prototipado rápido de variantes de plano: con la LoRA de aceleración Pika H3 Flex a 6 pasos y resolución 768p, un clip de unos 5 segundos se genera en 4-5 minutos en una RTX 4090, lo que permite iterar sobre varias versiones de un encuadre.
- Estabilización con primer fotograma de referencia: cuando el fondo deriva durante el clip, se aporta un primer fotograma limpio como `<Picture 1>` para mantener la coherencia del fondo a lo largo de la secuencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El autor reporta que un clip de unos 5 segundos a 768p (por ejemplo 1344×768 en 16:9) tarda aproximadamente 4-5 minutos en una RTX 4090 con la LoRA de aceleración Pika H3 Flex y 6 pasos.
- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base recomendado es una cuantización int8, lo que reduce los requisitos frente a precisión completa.
- GPU recomendadas: RTX 4090 confirmada por el autor; no se detallan otras GPU en la información disponible.
- Cabe en GPU de consumo: sí, al menos en RTX 4090 según el dato del autor.
- Opciones de despliegue: ComfyUI (vía el nodo pack ComfyUI-Reframe y el editor ReFrameVideo); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vídeo de este tipo.
- Latencia y throughput: aproximadamente 4-5 minutos por clip de 5 segundos a 768p en RTX 4090 con los ajustes recomendados.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-ReFrame-VideoInpainting-LoRA (este) | LoRA de inpainting de vídeo | MiniMax H3 Ref2VA | 768p, clips de ~5 s en el ejemplo del autor | MiniMax H3 Community License Agreement | Hugging Face y ModelScope |
| MiniMax H3 Ref2VA (modelo base) | Modelo de generación/edición de vídeo | — | no disponible | MiniMax H3 Community License Agreement | Hugging Face |
| Pika H3 Flex | LoRA de aceleración para H3 | MiniMax H3 Ref2VA | no disponible | no disponible | Hugging Face (Pika-Labs) |

No se dispone en la información proporcionada de otros adaptadores de inpainting de vídeo comparables ni de datos de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Sin comprensión 3D real: con movimiento de cámara fuerte, la profundidad, la oclusión y el contacto pueden ser incorrectos (por ejemplo, un objeto que debería pasar por delante de una persona movida queda detrás).
- Entrenada solo con metraje de acción real, sin contenido generado por IA; puede generalizar peor a material estilizado como animación, dibujos o renders 3D.
- Los huecos grandes con forma de persona pueden rellenarse con una persona nueva; las manos y los detalles finos pueden degradarse.
- El fondo puede derivar a lo largo del clip si no se aporta una imagen de primer fotograma de referencia.
- El vídeo final es la salida completa del modelo, por lo que las zonas fuera de la máscara pueden diferir ligeramente del original.
- Es la versión v1 de un proyecto personal y sigue siendo experimental.
- Licencia MiniMax H3 Community License Agreement: es necesario revisar sus términos para uso comercial y cumplir el aviso NOTICE exigido para derivados de MiniMax H3.
- No se documentan sesgos específicos, pero al ser un modelo de generación visual puede reproducir sesgos presentes en los datos de entrenamiento del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/VoidEclipseAI/MiniMax-H3-ReFrame-VideoInpainting-LoRA
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Repositorio ReFrameVideo: https://github.com/VoidEclipseAI/ReFrameVideo
- Guía de instalación de ReFrameVideo: https://github.com/VoidEclipseAI/ReFrameVideo/blob/main/docs/安装.md
- LoRA de aceleración Pika H3 Flex: https://huggingface.co/Pika-Labs/Pika-H3-Flex
- Copia en ComfyUI de MiniMax-H3: https://huggingface.co/Comfy-Org/MiniMax-H3
- Mirror en ModelScope: https://modelscope.cn/models/VoidEclipseAI/ReFrameVideo-LoRA
- Vídeo promocional: https://huggingface.co/VoidEclipseAI/ReFrameVideo-LoRA/resolve/main/assets/reframevideo_promo.mp4
