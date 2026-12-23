# wesjos/Qwen-Image2.1-ZenlessZoneZero-Lora

## Resumen

`wesjos/Qwen-Image2.1-ZenlessZoneZero-Lora` es un adaptador LoRA de estilo entrenado sobre el modelo de difusion Qwen-Image-2.1, orientado a la generacion de imagenes con la estetica del videojuego Zenless Zone Zero. Lo publica el usuario wesjos en Hugging Face y se distribuye como adaptador (no como modelo completo), con un tamano de repositorio de 1,6 GB y licencia Apache-2.0.

El adaptador funciona tanto en modo texto-a-imagen como en modo edicion imagen-a-imagen: en el segundo caso reestiliza la imagen de entrada conservando identidad del personaje, pose y composicion, mientras traslada paleta, iluminacion, linework y renderizado de vestuario hacia el estilo ZZZ. La palabra de activacion es `zenlesszonezero`, aunque segun el autor el estilo se transfiere tambien sin usarla.

Es relevante porque demuestra el flujo habitual de personalizacion de modelos de difusion de gran tamano mediante LoRA de bajo rango: un adaptador ligero (1,6 GB) que modifica el comportamiento estetico de un modelo base mucho mayor sin necesidad de reentrenarlo, y que se integra directamente en flujos de ComfyUI con pesos cuantizados en int8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion Qwen-Image-2.1 |
| Parametros totales | no disponible (tamano de repositorio: 1,6 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para el LoRA; el modelo base usado por el autor es `qwen_image_2.1_int8_convrot.safetensors` (int8) |
| Idiomas soportados | en, zh (prompts de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria `diffusers`), compatible con ComfyUI |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de estilo, no de un modelo generativo completo. El modelo base es Qwen/Qwen-Image-2.1, un modelo de difusion texto-a-imagen de la familia Qwen; el adaptador se aplica como relacion `adapter` sobre ese base. El autor indica que el entrenamiento se hizo sobre el checkpoint cuantizado `qwen_image_2.1_int8_convrot.safetensors` de ComfyUI.

No se detallan en la informacion disponible el rango del LoRA, el numero de pasos de entrenamiento, el volumen del dataset ni la composicion exacta del mismo. El autor menciona que planea ampliar el dataset aprovechando un evento de camara del juego para publicar una version posterior, lo que sugiere un entrenamiento iterativo con capturas del propio videojuego. Tampoco se documenta el uso de tecnicas como RLHF o DPO, que no aplican de forma habitual a adaptadores de difusion.

## Capacidades

- Generacion de imagenes texto-a-imagen (pipeline `text-to-image`) con estetica Zenless Zone Zero.
- Edicion imagen-a-imagen: reestilizado in-place de una imagen de entrada preservando identidad del personaje, pose y composicion.
- Transferencia de estilo sin palabra de activacion obligatoria; `zenlesszonezero` actua como trigger opcional.
- Aplicacion de estilo sobre personajes que no pertenecen al juego (los ejemplos del autor usan personajes de otros titulos), lo que indica que el adaptador captura estilo y no identidades concretas.
- Soporte de prompts en ingles y chino.
- Integracion con ComfyUI y con la libreria `diffusers`.
- No incluye capacidades de vision, audio, tool calling ni razonamiento; es exclusivamente un adaptador de generacion de imagen.

## Casos de uso

- Produccion de arte conceptual con estetica ZZZ: generar ilustraciones de personajes originales con el look del juego usando el LoRA en modo texto-a-imagen a 1920x1088, con fuerza 0.80 en el modelo y 0.85 en el text encoder.
- Reestilizado de material existente: pasar renders o capturas propias por el pipeline img2img con el prompt `re render this image in zenlesszonezero_style` para adaptar su paleta y linework al estilo del juego sin perder la composicion original.
- Creacion de contenido para comunidades de fans: generar ilustraciones de personajes de otros juegos o franquicias reinterpretados con la estetica ZZZ, un caso habitual en mods, fan art y thumbnails.
- Prototipado rapido de direccion artistica: evaluar variantes de una escena (cafe, playa, calle, cocina) con seeds y ajustes de sampler fijos para comparar resultados antes de encargar arte final.
- Assets para proyectos derivados no comerciales o comerciales bajo Apache-2.0: al heredar la licencia permisiva, el adaptador puede usarse en pipelines de generacion de imagenes para juegos indie o material promocional.
- Automatizacion en ComfyUI: integrar el LoRA como nodo en flujos por lotes para generar conjuntos de imagenes con estilo consistente, aprovechando los ajustes documentados (euler + simple, 30 pasos, CFG 4.0, AuraFlow shift 3.0).
- Edicion asistida de capturas de juego: aplicar el adaptador sobre capturas propias para homogeneizar el estilo visual de un portafolio o una galeria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo documenta parametros de generacion de ejemplo (30 pasos, CFG 4.0, sampler `euler`, scheduler `simple`, shift 3.0, fuerza LoRA 0.80/0.85, resolucion 1920x1088) y cinco imagenes de muestra con sus seeds, sin metricas cuantitativas de calidad (FID, CLIP score, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base Qwen-Image-2.1. El autor trabajo con un checkpoint int8 (`qwen_image_2.1_int8_convrot.safetensors`), lo que reduce el requisito respecto a fp16.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del modelo base y la resolucion de trabajo (1920x1088), se requiere una GPU con VRAM suficiente para el modelo de difusion completo; no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada en la documentacion; el uso de int8 sugiere que el autor busco reducir el consumo de memoria, pero no se indica si cabe en GPUs de consumo concretas.
- Opciones de despliegue: ComfyUI (flujo principal documentado) y `diffusers`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de otros LoRA de estilo comparables en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales frente al modelo base:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wesjos/Qwen-Image2.1-ZenlessZoneZero-Lora | LoRA de estilo sobre Qwen-Image-2.1 | no disponible (repo 1,6 GB) | no disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen-Image-2.1 | Modelo base de difusion texto-a-imagen | no disponible | no disponible | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- El autor advierte explicitamente de que es un modelo de estilo: no conoce a los personajes de Zenless Zone Zero, por lo que no debe esperarse fidelidad a personajes concretos del juego.
- El autor recomienda usar la version V1.7; las versiones previas pueden tener un comportamiento inferior.
- Riesgo de alucinacion visual y de artefactos propio de los modelos de difusion: las muestras del autor no son necesariamente representativas del material fuente en todos los aspectos.
- La transferencia de estilo en img2img depende de la fuerza del LoRA y del prompt; no hay garantia de preservacion perfecta de identidad.
- Los prompts de ejemplo estan en ingles; el soporte de chino esta declarado en los metadatos, pero no se documentan ejemplos en ese idioma.
- Licencia Apache-2.0: permisiva para uso comercial, pero conviene verificar la licencia del modelo base Qwen-Image-2.1, no disponible en la informacion proporcionada.
- El repositorio tiene pocas interacciones (8 likes) y el autor sigue iterando el dataset, por lo que la version actual puede quedar desactualizada.
- No hay documentacion sobre sesgos, comportamiento con contenido sensible ni filtros de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/wesjos/Qwen-Image2.1-ZenlessZoneZero-Lora
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Ejemplos de texto-a-imagen: https://huggingface.co/wesjos/Qwen-Image2.1-ZenlessZoneZero-Lora/resolve/main/examples/t2i_01.png (y `t2i_02.png` a `t2i_05.png` en la misma carpeta)
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
