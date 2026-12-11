# VoidEclipseAI/MiniMax-H3-ReFrame-VideoInpainting-LoRA

## Resumen

ReFrameVideo H3 LoRA es un adaptador de tipo LoRA desarrollado por VoidEclipseAI sobre el modelo base MiniMaxAI/MiniMax-H3, concretamente sobre la variante Ref2VA (referencia a vídeo). No es un modelo de lenguaje ni un modelo generativo completo, sino un ajuste fino especializado en edición e inpainting de vídeo: convierte un montaje aproximado (un "rough cut" con sujetos recolocados y zonas vacías pintadas en gris RGB 128) en un clip final coherente, rellenando los huecos con contenido de fondo o escena que encaja con el plano circundante.

El adaptador forma parte de ReFrameVideo, un proyecto personal de código abierto que incluye este LoRA y un editor de vídeo complementario. En el editor, los elementos del vídeo se tratan como capas que se pueden mover, escalar o eliminar, o se puede cambiar la relación de aspecto con imágenes de referencia para controlar el plano final; el LoRA permite entonces que H3 regenere el clip completo y rellene los huecos que deja la edición. La versión de diciembre de 2026 añade edición por capa y línea temporal (cortar, mover, cambiar velocidad, congelar o invertir), lo que habilita funciones como AI Reenact.

El modelo tiene 2.641 descargas y 45 likes en Hugging Face, con un repositorio de 0,8 GB. Se distribuye bajo la MiniMax H3 Community License Agreement, lo que condiciona su uso comercial. Está pensado para integrarse en flujos de ComfyUI y no para inferencia de texto genérica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de vídeo MiniMax H3 Ref2VA |
| Parametros totales | no disponible (el adaptador pesa 0,8 GB en safetensors; los parámetros del modelo base no se detallan) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende de la ventana temporal del modelo base H3) |
| Tipos de cuantizacion | no disponible para el LoRA; el modelo base recomendado se distribuye en int8 (`minimax_h3_ref2va_int8_convrot.safetensors`) |
| Idiomas soportados | no disponible |
| Licencia | MiniMax H3 Community License Agreement |
| Formato de pesos | safetensors (`ReFrameVideo-H3-LoRA-v1.safetensors`) |

## Arquitectura y entrenamiento

El LoRA se entrena sobre MiniMax H3 Ref2VA, un modelo de generación y edición de vídeo condicionado por referencias. El adaptador enseña al modelo base una convención concreta: que el gris RGB 128 en la entrada significa "zona vacía, rellénala". Sin el LoRA, H3 tiende a tratar esas áreas grises como parte de la imagen y las conserva o copia; con el LoRA, las rellena con fondo o contenido de escena coherente con el plano, mantiene los sujetos recolocados y difumina sus bordes en el nuevo entorno.

El entrenamiento se realizó con entradas preparadas de la misma forma en que las genera ReFrameVideo: un rough cut como vídeo base con ruido, una máscara de redibujado por píxel (zonas vacías más una banda fina de mezcla) convertida a la rejilla latente de H3 mediante el nodo `ReframeH3InpaintMask`, un vídeo de referencia `<Video 1>` con el rough cut reescalado a 768 px de ancho y, opcionalmente, imágenes `<Picture N>` de primer fotograma, fondo o personajes. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

Como innovación técnica destacable, el flujo admite un LoRA de aceleración (Pika H3 Flex) que reduce la generación a 6 pasos, y una configuración recomendada de 768p de resolución (lado corto 768, por ejemplo 1344×768 en 16:9).

## Capacidades

- Inpainting de vídeo: rellena zonas marcadas como vacías (gris RGB 128) con fondo o contenido de escena coherente con el plano.
- Edición por capas: permite mover, escalar o eliminar elementos de un vídeo tratándolos como capas, y regenerar el clip completo.
- Cambio de relación de aspecto (reframe): reencuadra un vídeo a otro formato rellenando las nuevas áreas.
- Edición por capa y línea temporal: cortar, mover, cambiar velocidad, congelar o invertir cada capa, con relleno automático de lo eliminado.
- AI Reenact: una sola toma, una persona y varias interpretaciones distintas mediante edición temporal.
- Condicionamiento por imagen de referencia: admite primer fotograma limpio, placa de fondo o referencias de personaje para estabilizar el resultado.
- Integración con ComfyUI mediante el nodo pack ComfyUI-Reframe y exportación de `workflow_api.json` con todos los insumos.
- No se documentan capacidades de tool calling, agentes, texto, matemáticas ni audio.

## Casos de uso

- Reencuadre de vídeo a distintos formatos: a partir de un plano 16:9 se genera una versión vertical u horizontal; el LoRA rellena las bandas nuevas con contenido de escena coherente, útil para adaptar catálogos a redes sociales.
- Eliminación de objetos o personas: se borra un elemento del plano en el editor y el LoRA rellena el hueco con el fondo circundante, sin necesidad de rodar de nuevo.
- Recolocación de sujetos: se mueve a un actor o producto dentro del encuadre y el modelo reconstruye el fondo que queda al descubierto, manteniendo la iluminación del plano.
- Postproducción de bajo presupuesto: un montaje aproximado hecho a mano se convierte en un clip pulido con 6 pasos de inferencia y un LoRA de aceleración, reduciendo el tiempo de generación.
- AI Reenact para variaciones de interpretación: con edición por línea temporal se generan varias tomas de una misma persona con actuaciones distintas a partir de un único plano.
- Creación de placas de fondo y extensiones de escena: usando una imagen de referencia de fondo se generan áreas nuevas que encajan con el plano original para composiciones VFX.
- Prototipado rápido en ComfyUI: el flujo exportado permite iterar sobre un grafo reproducible con el rough cut, la máscara y las referencias ya empaquetados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta un dato de rendimiento práctico: en una RTX 4090, un clip de unos 5 segundos tarda aproximadamente 4-5 minutos con la configuración recomendada (6 pasos, LoRA de aceleración a 1.0, 768p).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del modelo base H3 en int8 y de la resolución y duración del clip.
- GPU recomendada según la model card: RTX 4090, con la que un clip de ~5 s tarda 4-5 minutos a 768p y 6 pasos.
- Cabe en GPU de consumo: sí, al menos en RTX 4090 según el dato del autor; no se confirma para GPUs con menos VRAM.
- Opciones de despliegue: ComfyUI (flujo recomendado), con el nodo pack ComfyUI-Reframe de ReFrameVideo; el modelo base se carga como `minimax_h3_ref2va_int8_convrot.safetensors` y el LoRA en `ComfyUI/models/loras/`.
- Aceleración: LoRA Pika H3 Flex a 1.0 con 6 pasos para reducir el coste de inferencia.
- Latencia y throughput: solo se conoce el dato de ~4-5 minutos por clip de 5 s en RTX 4090; no hay cifras de throughput por segundo de vídeo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se trata de un LoRA especializado para un modelo base concreto (MiniMax H3 Ref2VA), por lo que su comparación directa requeriría alternativas de inpainting de vídeo o adaptadores equivalentes sobre el mismo modelo base, datos que no se han facilitado.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ReFrameVideo H3 LoRA | no disponible (adaptador de 0,8 GB) | no disponible | MiniMax H3 Community License | Hugging Face, ModelScope |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card advierte de que el LoRA no tiene comprensión 3D real; el texto de limitaciones está truncado en la información disponible.
- El fondo puede derivar durante el clip si no se proporciona un primer fotograma de referencia limpio; con referencia la estabilidad mejora notablemente.
- Los resultados son mejores cuando los insumos coinciden exactamente con el formato de ReFrameVideo: rough cut con zonas exactamente en RGB 128, máscara guardada sin pérdida (por ejemplo PNG dentro de `.mov`) y prompt en el formato de seis secciones de H3 Ref2VA.
- Requiere el modelo base MiniMax H3 y, para el flujo completo, el editor ReFrameVideo y su nodo pack de ComfyUI; no es autónomo.
- Licencia MiniMax H3 Community License Agreement: es una licencia "other" con condiciones específicas para derivados; hay que revisar el archivo LICENSE y la NOTICE antes de un uso comercial.
- No se documentan idiomas soportados ni sesgos conocidos; al ser un modelo de vídeo, los riesgos de alucinación se refieren a contenido visual inventado en las zonas rellenadas.
- No hay datos publicados de benchmarks que permitan evaluar su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/VoidEclipseAI/MiniMax-H3-ReFrame-VideoInpainting-LoRA
- Repositorio GitHub de ReFrameVideo: https://github.com/VoidEclipseAI/ReFrameVideo
- Changelog: https://github.com/VoidEclipseAI/ReFrameVideo/blob/main/CHANGELOG.md
- Guía de instalación: https://github.com/VoidEclipseAI/ReFrameVideo/blob/main/docs/安装.md
- Espejo en ModelScope: https://modelscope.cn/models/VoidEclipseAI/ReFrameVideo-LoRA
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- LoRA de aceleración Pika H3 Flex: https://huggingface.co/Pika-Labs/Pika-H3-Flex
- Copia de ComfyUI del modelo base: https://huggingface.co/Comfy-Org/MiniMax-H3
