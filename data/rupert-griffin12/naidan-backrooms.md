# Rupert-Griffin12/Naidan-Backrooms

## Resumen

Naidan-Backrooms ("黄色迷宫 · Backrooms") es un LoRA de estilo para generación de imagen a partir de texto (pipeline `text-to-image`) publicado por el usuario Rupert-Griffin12 dentro de su serie de escenas "Naidan". El adaptador inyecta la estética de los Backrooms según la lore original: papel pintado amarillo monocromo, moqueta beige húmeda, paneles fluorescentes con zumbido y habitaciones idénticas repetidas, además de los poolrooms de azulejo blanco con agua turquesa quieta. El aspecto por defecto es el de una fotografía de cámara digital antigua, ligeramente sobreexpuesta, con dominante verdosa-amarillenta y grano.

Se distribuye en formato de archivo único (safetensors) y en dos variantes compatibles con checkpoints distintos: una para Krea 2 (234,7 MB) y otra para MOSS Image (148,7 MB). No es un modelo base con pesos propios, sino un adaptador de bajo rango (LoRA) que debe cargarse junto a un modelo de difusión subyacente; el repo ocupa 0,4 GB en total y no registra descargas ni likes en el momento de la consulta.

Su relevancia es acotada: es un recurso de nicho para creadores que trabajan con ComfyUI o ecosistemas compatibles (Civitai, Krea 2, MOSS Image) y quieren replicar de forma consistente un estilo temático muy concreto sin reentrenar un checkpoint completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion de texto a imagen; libreria `diffusion-single-file` |
| Parametros totales | No disponible (adaptador de 234,7 MB en la variante Krea 2 y 148,7 MB en la variante MOSS Image) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica; la entrada es un prompt de texto, sin datos publicados de longitud maxima) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Zh, en (segun metadatos; los prompts de ejemplo estan en chino e ingles) |
| Licencia | No disponible |
| Formato de pesos | Safetensors en archivo unico (`backroomstyle_krea2--v3476061.safetensors`, `backroomstyle--v3441279.safetensors`) |

## Arquitectura y entrenamiento

Se trata de un LoRA, no de una red neuronal completa. El autor no publica en la model card ni la arquitectura del modelo subyacente ni detalles del entrenamiento (conjunto de datos, número de imágenes, pasos, learning rate, rangos o dims del adaptador). Los únicos indicios arquitectónicos son los checkpoints con los que se ha validado: `darkbeast5C_K2T_bf16` (familia Krea 2, pesos bf16) y `pornmasterMoss_v1` (familia MOSS Image).

Los ajustes de muestreo documentados en los ejemplos públicos son: para Krea 2, 8 pasos, CFG 1, sampler Euler con schedule simple y fuerza de LoRA 1 (el ejemplo suma otros LoRA); para MOSS Image, 50 pasos, CFG 3, sampler Euler con schedule `sgm_uniform` y fuerza 0,8 (el ejemplo también suma otros LoRA). El autor recomienda un peso de 0,8 por defecto, subiendo a 0,9 si el estilo resulta débil.

## Capacidades

- Generación de imagen a partir de texto con estética Backrooms: habitaciones amarillas de Level 0, poolrooms, Level 1, Level 2 y Level Fun.
- Control de la composición mediante prompt estructurado: esquinas y giros de pasillo repetidos, separación y tonalidad de las luces fluorescentes, paredes, suelo y figuras.
- Estilo fotográfico por defecto: cámara digital antigua, sobreexposición, grano y dominante amarillo-verdosa.
- Palabra de activación: `backroomstyle` (se recomienda abrir el prompt con `backroomstyle,`).
- Soporte multilingüe limitado a chino e inglés en los prompts de ejemplo.
- Compatible con flujos de ComfyUI y con la carga de LoRA adicionales en paralelo.
- No dispone de tool calling, agentes, visión ni modo de razonamiento: es exclusivamente un adaptador de generación de imagen.

## Casos de uso

- Ilustración temática de terror: generar escenas de los Backrooms con estética coherente y repetible usando `backroomstyle,` seguido de nombre de nivel y descripción de paredes, suelo y luces.
- Producción de fondos para vídeo o juegos: fondos de pasillos infinitos y poolrooms en serie, controlando la repetición de esquinas y la cadencia de las luminarias mediante el prompt.
- Creación de assets para proyectos de criaturas fantásticas: el autor indica describir la edad ("an adult man aged 23"), posición y acción de cada entidad, lo que permite poblar escenas con figuras pequeñas y aisladas.
- Mockups de estética amateur/analógica: replicar el aspecto de cámara digital barata sobreexpuesta para proyectos que busquen un look feo deliberado y reconocible.
- Bocetado rápido de conceptos de nivel: iterar con pocos pasos en Krea 2 (8 pasos, CFG 1) para explorar composiciones antes de renderizar con más pasos en MOSS Image (50 pasos, CFG 3).
- Integración en pipelines de ComfyUI: encadenar el LoRA con otros LoRA (los ejemplos del autor los combinan) para mezclar este estilo con otros temas del mismo autor, como Male Experiment Subject o Penitent Engine Concept.
- Estudio de estilo y aprendizaje: analizar cómo cambia la salida al variar la fuerza de 0,8 a 0,9 y al mantener la escena vacía (el autor señala que "vacío es más aterrador").

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador pesa 234,7 MB (Krea 2) y 148,7 MB (MOSS Image); el requisito real de VRAM lo determina el checkpoint base sobre el que se aplique, no el LoRA.
- No se publica VRAM estimada ni throughput para ninguno de los dos checkpoints.
- El checkpoint de referencia para Krea 2 se distribuye en bf16 (`darkbeast5C_K2T_bf16`), lo que apunta a GPUs de gama alta con suficiente memoria para inferencia en precisión de 16 bits; no hay confirmación de funcionamiento en GPU de consumo.
- Opciones de despliegue mencionadas de forma explícita: ComfyUI (etiqueta `comfyui`) y el formato `diffusion-single-file`; no se documenta vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de difusión en este formato).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Naidan-Backrooms | Otros LoRA de escena del mismo autor (Male Experiment Subject, Penitent Engine Concept) | Checkpoints generativos completos (familia Krea 2 / MOSS Image) |
|---|---|---|---|
| Tipo | LoRA de estilo | LoRA de estilo | Modelo base de difusión |
| Parametros | No disponible | No disponible | No disponible |
| Contexto | No aplica | No aplica | No aplica |
| Licencia | No disponible | No disponible | Depende del checkpoint |
| Disponibilidad | HF y Civitai | HF y Civitai | Según distribuidor |
| Rendimiento | Sin benchmarks | Sin benchmarks | Sin benchmarks en esta ficha |

No se dispone de datos de parámetros ni de benchmarks para establecer una comparación cuantitativa; las alternativas se limitan a los recursos vinculados por el propio autor.

## Limitaciones y advertencias

- La licencia no está declarada en Hugging Face; el autor enlaza a sus términos de uso en Civitai (`https://civitai.com/models/3029551`) para condiciones de uso, incluido el comercial. No es posible confirmar aquí permiso de uso comercial.
- Los metadatos indican soporte solo para chino e inglés; el rendimiento con prompts en español no está documentado.
- Al ser un LoRA, la calidad y la reproducibilidad dependen del checkpoint base y de la combinación con otros LoRA, como muestran los ejemplos del autor (fuerza de LoRA 1 en Krea 2 y 0,8 en MOSS Image, ambos con otros LoRA cargados).
- Los parámetros de muestreo de los ejemplos difieren drásticamente entre versiones (8 pasos frente a 50), por lo que una misma receta no es transferible entre Krea 2 y MOSS Image.
- Riesgo de deriva de estilo por encima de la fuerza recomendada (0,8; el autor sugiere 0,9 como máximo), con posible saturación cromática o degradación de la composición.
- Es un adaptador de nicho, sin descargas ni validación comunitaria registrada (0 descargas, 0 likes en el momento de la consulta), lo que limita el conocimiento sobre fallos en producción.
- El contenido temático de terror y los nombres de modelo de referencia sugieren que algunas combinaciones de checkpoints pueden estar sesgadas hacia contenido no apto para entornos corporativos; conviene revisar la salida antes de publicarla.

## Enlaces

- Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Backrooms
- Portfolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Serie Scenes: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadísticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3029551
- Colección HF (Naidan 05 Scenes): https://huggingface.co/collections/Rupert-Griffin12/naidan-05-scenes-6b339ce32304652f8bc89099
- Ficha de Krea 2: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3476061
- Ficha de MOSS Image: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3441279
- Ejemplo en Civitai (Krea 2): https://civitai.com/images/149282135
- Civitai, modelo y términos de uso: https://civitai.com/models/3029551
- Versión Krea 2 en Civitai: https://civitai.com/models/3029551?modelVersionId=3476061
- Versión MOSS Image en Civitai: https://civitai.com/models/3029551?modelVersionId=3441279
- Relacionado: https://huggingface.co/Rupert-Griffin12/Naidan-Male-Experiment-Subject
- Relacionado: https://huggingface.co/Rupert-Griffin12/Naidan-Penitent-Engine-Concept
