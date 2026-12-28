# wesjos/Qwen-Image2.1-ZenlessZoneZero-Lora

## Resumen

Qwen-Image2.1-ZenlessZoneZero-Lora es un adaptador LoRA de estilo entrenado sobre el modelo de difusion Qwen/Qwen-Image-2.1 y publicado por el usuario wesjos en Hugging Face. Su proposito es transferir la estetica visual del videojuego Zenless Zone Zero (ilustracion anime urbana, paleta saturada, iluminacion de escena contemporanea) a las generaciones del modelo base, tanto en modo texto-a-imagen como en edicion imagen-a-imagen.

El adaptador es ligero: el repositorio ocupa 1,6 GB y contiene unicamente pesos LoRA, no un modelo completo. Se distribuye bajo licencia Apache-2.0, con la etiqueta de modelo base Qwen/Qwen-Image-2.1 y compatibilidad declarada con la libreria diffusers y con flujos de ComfyUI. La model card indica que funciona con la palabra activadora `zenlesszonezero`, aunque esta es opcional y el estilo se transfiere tambien sin ella.

Es relevante ahora porque demuestra el patron de especializacion por LoRA sobre modelos de generacion de imagen abiertos: un unico modelo base grande sirve a muchos estilos concretos con adaptadores de bajo coste, sin reentrenar. La model card advierte explicitamente de que se trata de un modelo de estilo, no de un modelo de personajes: no conoce a los personajes de Zenless Zone Zero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion Qwen/Qwen-Image-2.1 |
| Parametros totales | no disponible (el repo pesa 1,6 GB, compatible con un adaptador LoRA) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible; el autor indica que uso como base qwen_image_2.1_int8_convrot.safetensors de ComfyUI |
| Idiomas soportados | en, zh (segun las etiquetas de la model card; el campo de idiomas de la ficha de HF no esta disponible) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA, libreria diffusers) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo base Qwen/Qwen-Image-2.1 en la informacion disponible. El repositorio contiene un adaptador LoRA que se aplica sobre ese modelo base, con la relacion `base_model_relation: adapter`. Segun la model card, el autor lo entreno usando como checkpoint de partida `qwen_image_2.1_int8_convrot.safetensors` de ComfyUI.

Tampoco se documentan el numero de imagenes de entrenamiento, la composicion del dataset ni el metodo de optimizacion. La model card menciona que el autor planea ampliar el dataset y reentrenar cuando el juego publique un evento de camara que permita recopilar mas material, y referencia una version previa del adaptador (v1.7) como la usada para generar los ejemplos publicados. No se indica si hubo tecnicas de preferencia humana (RLHF/DPO) ni detalles de regularizacion.

Las recetas de inferencia publicadas en los ejemplos son: resolucion 1920 x 1088 (latente 1920 x 1080 en ComfyUI), fuerza LoRA 0,80 en el modelo y 0,85 en el codificador de texto, KSampler `euler` con scheduler `simple`, 30 pasos, CFG 4,0 y AuraFlow shift 3,0, con prompt negativo vacio.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con el estilo visual de Zenless Zone Zero.
- Edicion de imagenes (image-to-image) aplicando el mismo estilo sobre imagenes existentes.
- Transferencia de estilo sin palabra activadora: los cinco ejemplos publicados se generaron sin incluir `zenlesszonezero` en el prompt.
- Palabra activadora opcional `zenlesszonezero`.
- Soporte de prompts en ingles y chino, segun las etiquetas del modelo.
- Compatibilidad con ComfyUI y con la libreria diffusers, incluyendo, segun la model card, workflows con metadatos embebidos en los PNG.
- No incluye conocimiento de los personajes concretos del juego; el adaptador solo transfiere la estetica.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento (no aplica a un modelo de difusion de imagen).

## Casos de uso

- Ilustracion de portada para articulos y videos sobre videojuegos: el LoRA aplica la paleta y el tratamiento de iluminacion del juego a escenas cotidianas descritas en texto, util para thumbnails y cabeceras con identidad visual reconocible.
- Creacion de key art y fondos de escena para proyectos derivados o fan art: con prompts en ingles o chino y resolucion 1920 x 1088, el modelo produce escenas con personajes originales, pero con la estetica del juego.
- Edicion de estilo sobre imagenes existentes (image-to-image): permite reconvertir renders, capturas o fotos en una estetica anime urbana sin partir de cero, usando el mismo adaptador con fuerza 0,8.
- Prototipado rapido de arte conceptual: los 30 pasos con CFG 4,0 y sampler euler permiten iterar sobre composicion y paleta antes de pasar a produccion con artistas humanos.
- Generacion de material para redes sociales y comunidad: variaciones controladas con semilla fija (la model card publica semillas concretas) para mantener consistencia entre piezas de una misma campana.
- Linea base de comparacion en investigacion sobre LoRA de estilo: el repositorio documenta receta de muestreo, fuerzas LoRA y metadatos embebidos en los PNG, lo que facilita reproducir y comparar resultados con otros adaptadores de estilo.
- Integracion en pipelines de ComfyUI: al ser un adaptador LoRA sobre un checkpoint int8, se puede cargar en un grafo existente como nodo de LoRA sin cambiar el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye ejemplos visuales, parametros de muestreo y semillas, sin metricas cuantitativas (FID, CLIP score, evaluaciones humanas ni comparaciones numericas).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al ser un adaptador LoRA de 1,6 GB sobre Qwen-Image-2.1, los requisitos vienen determinados por el modelo base y por la resolucion de salida (los ejemplos usan 1920 x 1088), no por el adaptador.
- GPU recomendadas: no disponible. La model card usa un checkpoint int8 (`qwen_image_2.1_int8_convrot.safetensors`) en ComfyUI, lo que sugiere despliegue en GPU con cuantizacion de 8 bits, pero no se indican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible; no se especifica si cabe en tarjetas tipo RTX 4090 o inferiores.
- Opciones de despliegue: diffusers (libreria declarada) y ComfyUI (citas explicitas en la model card y en las etiquetas). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible. Solo se documentan 30 pasos de muestreo con sampler euler y CFG 4,0 por imagen.

## Comparativa con modelos similares

| Modelo | Tipo | Modelo base | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image2.1-ZenlessZoneZero-Lora (wesjos) | LoRA de estilo | Qwen/Qwen-Image-2.1 | no aplica | apache-2.0 | Hugging Face, 15.962 descargas, 8 likes |
| Qwen/Qwen-Image-2.1 | Modelo de difusion base | no aplica | no disponible | no disponible | Hugging Face |
| Otros LoRA de estilo sobre Qwen-Image-2.1 | LoRA de estilo | Qwen/Qwen-Image-2.1 | no aplica | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos de rendimiento ni de otros adaptadores comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros estructurales y disponibilidad.

## Limitaciones y advertencias

- La model card indica explicitamente que es un modelo de estilo y no conoce a los personajes de Zenless Zone Zero: los prompts con nombres de personajes del juego no se representaran de forma fiel.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar detalles anatomicos, texto o elementos de escena incoherentes; no se documenta ninguna mitigacion distinta del prompt negativo vacio.
- Sesgos: no se documenta analisis de sesgos demograficos ni de representacion; el estilo anime urbano puede reproducir sesgos de genero y etnia propios del dataset.
- Limitaciones de idioma: las etiquetas indican solo en y zh; no hay evidencia de buen comportamiento con prompts en castellano.
- Restriccion de licencia: la licencia Apache-2.0 se declara para el adaptador, pero no se detalla la licencia del modelo base Qwen/Qwen-Image-2.1, que debe verificarse por separado antes de uso comercial.
- Uso de la marca del juego: el nombre Zenless Zone Zero esta asociado a un videojuego comercial; la licencia tecnica no implica permiso de uso de marcas o personajes.
- Caveat de produccion: los resultados publicados usan una version anterior (v1.7) del adaptador, en resolucion 1920 x 1088 y con recetas de ComfyUI concretas; los parametros del commit actual y de versiones futuras pueden diferir.
- No hay informacion sobre calidad con otras resoluciones, sobre el numero de pasos minimo recomendable ni sobre el comportamiento de las fuerzas LoRA fuera del rango 0,8/0,85 documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wesjos/Qwen-Image2.1-ZenlessZoneZero-Lora
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Ejemplos publicados (texto-a-imagen):
  - https://huggingface.co/wesjos/Qwen-Image2.1-ZenlessZoneZero-Lora/resolve/main/examples/t2i_01.png
  - https://huggingface.co/wesjos/Qwen-Image2.1-ZenlessZoneZero-Lora/resolve/main/examples/t2i_02.png
  - https://huggingface.co/wesjos/Qwen-Image2.1-ZenlessZoneZero-Lora/resolve/main/examples/t2i_03.png
  - https://huggingface.co/wesjos/Qwen-Image2.1-ZenlessZoneZero-Lora/resolve/main/examples/t2i_04.png
  - https://huggingface.co/wesjos/Qwen-Image2.1-ZenlessZoneZero-Lora/resolve/main/examples/t2i_05.png
- No se han encontrado papers, blogs, repositorios adicionales ni demos interactivas en la informacion proporcionada.
