# Sapiensinteticos/Sint-Angle-FLUX-3-Klein-LoRA

## Resumen

Sint Angle FLUX.3 Klein LoRA es un adaptador LoRA de edicion de imagen desarrollado por Sapiensinteticos que se aplica sobre el modelo base black-forest-labs/flux-3-image-klein. Su funcion es permitir la manipulacion controlada del punto de vista de la camara en una imagen existente mediante instrucciones en lenguaje natural: orbitar 90 o 180 grados alrededor del sujeto, elevar la camara a vista de pajaro, bajarla a vista de gusano o alejarla a plano general. El modelo resuelve el problema de la sintesis de vistas coherentes en edicion de imagen, un caso especialmente util para previsualizacion de personajes, diseno de producto y generacion de material de referencia multiangulo.

El adaptador es de tipo image-to-image y se distribuye con la libreria diffusers. El repositorio ocupa aproximadamente 0,1 GB, lo que es coherente con un LoRA de bajo rango y no con un modelo completo. La model card incluye un conjunto de frases disparadoras (trigger phrases) que actuan como instrucciones canonicas de camara, ademas de una galeria de ejemplos con pares de prompt y salida. El modelo se publico el 7 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta.

La relevancia del adaptador radica en que encapsula una tarea de edicion geometrica concreta en un unico LoRA, evitando que el usuario tenga que describir la transformacion de perspectiva desde cero en cada generacion. Al depender de FLUX.3 Klein, hereda las capacidades del modelo base, pero anade un vocabulario de instrucciones especifico y reproducible para el control de angulo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion transformer; el modelo base es FLUX.3 Klein |
| Parametros totales | no disponible (el repositorio pesa 0,1 GB, compatible con un adaptador LoRA) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | sint-fyi-model-license (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (formato habitual de diffusers para LoRA; no confirmado de forma explicita en la model card) |

## Arquitectura y entrenamiento

El adaptador es un LoRA pensado para inyectarse en el modelo base black-forest-labs/flux-3-image-klein, un modelo de difusion para edicion de imagen. La model card no detalla el rango del adaptador, las capas objetivo ni la configuracion exacta de entrenamiento. Tampoco se especifican el numero de imagenes de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de regularizacion o aumento de datos.

La innovacion principal no esta en la arquitectura del adaptador, sino en la interfaz de control: el LoRA asocia frases disparadoras muy especificas a transformaciones de camara concretas (orbitas de 90 y 180 grados, vistas aereas y contrapicadas, planos generales). El prompt de instancia declarado es "Orbit the camera 90 degrees to the right around the subject, so we now see the subject in profile, facing the left edge of the frame". Los ejemplos de la model card muestran que el adaptador funciona con distintos estilos visuales (fotografia realista, render 3D estilizado de personaje de videojuego e ilustracion digital con lineas de tinta), lo que sugiere un entrenamiento orientado a preservar la identidad del sujeto y el estilo de la imagen de referencia mientras se modifica la perspectiva.

## Capacidades

- Edicion de imagen image-to-image: recibe una imagen de referencia y una instruccion textual, y genera una nueva vista de la misma escena.
- Control de angulo de camara mediante frases disparadoras: orbita de 90 grados a izquierda y derecha, orbita de 180 grados, vista de pajaro (bird's-eye view), vista de gusano (worm's-eye view) y plano general (wide shot).
- Preservacion de la identidad del sujeto y del estilo visual entre la imagen de referencia y la salida, segun los ejemplos publicados.
- Compatibilidad con multiples estilos: fotografia realista, renders 3D de personajes y ilustracion digital con cel shading.
- Soporte de referencias visuales multiples en el prompt mediante la etiqueta `<ref_image_1>`, segun los ejemplos de la model card.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; las frases disparadoras publicadas estan en ingles.
- Capacidades especiales: no se documentan modos de pensamiento, vision adicional ni audio.

## Casos de uso

- Previsualizacion de personajes en videojuegos: a partir de un render frontal en A-pose, generar vistas de perfil, trasera y cenital para revisar la coherencia del diseno antes de modelar en 3D. El adaptador es adecuado porque sus frases disparadoras cubren exactamente esas vistas y el ejemplo de la model card emplea un render 3D estilizado.
- Fichas de producto multiangulo: dada una fotografia de producto, producir vistas laterales y superiores para un catalogo de comercio electronico sin volver a fotografiar el articulo. La preservacion de estilo fotografico realista que muestran los ejemplos lo hace apto para este escenario.
- Storyboarding y direccion de arte: convertir un plano existente en un plano contrapicado o general para explorar encuadres alternativos de una misma escena antes de rodar o ilustrar.
- Generacion de material de referencia para ilustracion: a partir de una ilustracion digital, obtener vistas alternativas que sirvan como referencia de perspectiva para el ilustrador, manteniendo el estilo de linea y el cel shading.
- Consistencia de personaje en narrativa visual: generar vistas de perfil y trasera de un personaje para mantener la coherencia geometrica entre paneles de comic o secuencias de animacion.
- Edicion asistida en flujos de diseno: integrar el LoRA en un pipeline de diffusers para que un disenador solicite cambios de camara sobre una imagen aprobada sin redibujar la escena desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica. Al ser un LoRA sobre FLUX.3 Klein, el requisito dominante es el del modelo base, no el del adaptador (0,1 GB).
- GPU recomendadas: no disponible en la model card. Por el tipo de modelo base, se espera que requiera GPU de gama alta o profesional, pero no se confirma en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: la libreria declarada es diffusers, por lo que el despliegue natural es mediante pipelines de diffusers en Python. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no aplicables directamente aqui).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sint Angle FLUX.3 Klein LoRA | LoRA de edicion de imagen sobre FLUX.3 Klein | no disponible (repo de 0,1 GB) | no disponible | sint-fyi-model-license | Hugging Face, 0 descargas |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre adaptadores LoRA alternativos de control de camara para FLUX.3 Klein ni sobre sus metricas, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del adaptador ni del modelo base; se desconoce el impacto en la representacion de personas y escenas.
- Riesgo de alucinacion visual: en ediciones de perspectiva, el modelo puede inventar geometria o detalles no presentes en la imagen de referencia, especialmente en zonas ocluidas que pasan a ser visibles tras la orbita.
- Las frases disparadoras publicadas estan en ingles; no se confirma el comportamiento con instrucciones en castellano ni con reformulaciones libres de las mismas.
- No se detalla la longitud de contexto ni el tamano de imagen soportado; el rendimiento puede degradarse fuera de las condiciones de los ejemplos.
- La licencia sint-fyi-model-license esta etiquetada como "other"; es imprescindible revisar el archivo LICENSE.md antes de cualquier uso comercial, ya que no se confirman permisos de redistribucion ni de explotacion.
- El modelo depende del modelo base black-forest-labs/flux-3-image-klein y hereda sus restricciones de licencia y de uso.
- El repositorio no registra descargas ni likes, por lo que no existe validacion de la comunidad sobre su calidad o estabilidad en produccion.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar un despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sapiensinteticos/Sint-Angle-FLUX-3-Klein-LoRA
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-image-klein
- Licencia: LICENSE.md en el repositorio del modelo (https://huggingface.co/Sapiensinteticos/Sint-Angle-FLUX-3-Klein-LoRA/blob/main/LICENSE.md)
- Galeria de ejemplos: media/01.jpeg a media/06.jpeg en el repositorio del modelo
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada
