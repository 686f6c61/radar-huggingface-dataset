# Nie3624/PDD-Dirttaste-Meme-Ad-LoRA

## Resumen

PDD-Dirttaste Meme Ad LoRA es un adaptador de bajo rango (LoRA) de caracter estetico para generacion de imagen, publicado por el usuario Nie3624 en Hugging Face. Su proposito es replicar el estilo visual de los anuncios de comercio electronico chinos de baja calidad: saturacion alta, recortes toscos, texto grande con contorno en rojo, amarillo y azul, y plantillas de "remedio milagroso", "liquidacion por cierre" o "comparativa exagerada". Segun la model card, el LoRA incluye dos variantes para dos modelos base distintos: MOSS-Image Base y Qwen-Image 2.1.

El proyecto se presenta explicitamente como un modelo de entretenimiento ("整活"), no como una herramienta comercial. La model card destaca una capacidad poco habitual en LoRA de estilo: el renderizado preciso de caracteres chinos grandes directamente en la imagen, de modo que basta cambiar el texto del prompt para generar un anuncio nuevo. El repositorio ocupa 1,6 GB e incluye tres ficheros de pesos safetensors (dos de 138 MB para MOSS-Image Base y uno de 76 MB para Qwen-Image 2.1).

No hay informacion sobre arquitectura del modelo base, numero de parametros, contexto ni datos de entrenamiento en la informacion proporcionada. Todos esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelos base de difusion de imagen; arquitectura del base no disponible |
| Parametros totales | no disponible (tamano de los pesos: 138 MB por fichero en la variante MOSS-Image Base y 76 MB en la variante Qwen-Image 2.1) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (aplica a modelos de imagen, no a texto) |
| Tipos de cuantizacion | pesos en safetensors; la model card recomienda int8_convrot para ~12-16 GB de VRAM y bf16 para ~24 GB |
| Idiomas soportados | chino (renderizado de texto en imagen); no se detallan otros idiomas |
| Licencia | MIT para el LoRA; se debe cumplir la licencia de los modelos base (Qwen-Image 2.1 y MOSS-Image) |
| Formato de pesos | safetensors |

Ficheros de pesos citados en la model card:

| Fichero | Tamano | Modelo base | Version |
|---|---|---|---|
| `nie3624_pddad_moss_base_1250.safetensors` | 138 MB | MOSS-Image Base | 1250 pasos |
| `nie3624_pddad_moss_base_1000.safetensors` | 138 MB | MOSS-Image Base | 1000 pasos |
| `nie3624_pddad_qwen21_v1.safetensors` | 76 MB | Qwen-Image 2.1 | 1500 pasos |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA pensado para inyectarse en modelos base de generacion de imagen (text-to-image y, en la variante Qwen-Image 2.1, tambien image-to-image). La model card no describe la arquitectura interna del LoRA ni del modelo base, ni tampoco proporciona detalles sobre el dataset de entrenamiento, el numero de imagenes, la composicion de los datos, la funcion de perdida o si hubo etapas de refinamiento tipo RLHF/DPO.

Los unicos datos de entrenamiento inferibles son los propios nombres de los ficheros (1250 pasos y 1000 pasos en la variante MOSS-Image Base; 1500 pasos en la variante Qwen-Image 2.1) y las comparativas antes/despues publicadas en la model card, que muestran los resultados con esos checkpoints. La model card indica compatibilidad con decodificacion acelerada de 8 pasos DMD en la variante MOSS-Image Base (10 pasos con CFG=3.0, alrededor de 6 segundos por imagen en una RTX 5090), pero no detalla el mecanismo tecnico. No se describe ninguna innovacion de atencion, decodificacion especulativa ni arquitectura hibrida.

## Capacidades

- Generacion text-to-image en el estilo "anuncio de comercio electronico de baja calidad" con saturacion alta, recortes toscos y tipografia grande.
- Renderizado de texto en chino de gran tamano directamente en la imagen (capacidad destacada por el autor).
- En la variante Qwen-Image 2.1: image-to-image, es decir, edicion de una foto de entrada para convertirla en un anuncio de este estilo.
- Plantillas de estilo reconocibles: "remedio milagroso" con juramentos, "liquidacion por cierre" con llanto, comparativas exageradas y llamas de efecto "guai".
- Compatibilidad con ComfyUI mediante nodos nativos (sin plugins): versiones >= 0.50.0 para MOSS-Image Base y >= 0.44.0 (recomendado 0.50.0+) para Qwen-Image 2.1.
- Compatibilidad con aceleracion de 8 pasos DMD en la variante MOSS-Image Base.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada, audio ni modo "thinking".

## Casos de uso

- Prototipado de estilo para campanas de humor: generar variantes de anuncios absurdos con texto chino modificable para series de memes en redes sociales, aprovechando el renderizado de texto grande sin retoques posteriores.
- Edicion de fotos de amigos o productos para contenido de entretenimiento: la variante Qwen-Image 2.1 permite pasar una imagen y convertirla en un anuncio de este estilo, lo que resulta adecuado para edicion rapida en ComfyUI.
- Generacion de conjuntos de datos sinteticos para investigacion en deteccion de spam publicitario: el LoRA puede producir muestras etiquetables de anuncios de baja calidad con texto, utiles para entrenar o evaluar clasificadores.
- Estudio de tipografia y composicion en publicidad de comercio electronico: permite aislar visualmente el efecto de saturar, recortar y sobretipografiar para analisis de percepcion o de diseno grafico.
- Pruebas de robustez de modelos de OCR: las imagenes generadas con texto chino de gran tamano en contornos y fondos ruidosos sirven para evaluar el rendimiento de lectores automaticos en condiciones adversas.
- Demos y talleres de ComfyUI: al usar nodos nativos y no depender de plugins, el flujo se puede compartir en formacion o charlas como ejemplo de aplicacion de LoRAs.
- Creacion de material para juegos o videos de humor: combinando el LoRA con otros adaptadores de estilo para generar ilustraciones meme con texto fijo en chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 12-16 GB con cuantizacion int8_convrot; alrededor de 24 GB en bf16 (cifras proporcionadas en la model card para ambas variantes).
- GPU recomendadas: la model card menciona una RTX 5090 como referencia de rendimiento (alrededor de 6 segundos por imagen en la variante MOSS-Image Base con 10 pasos DMD y CFG=3.0). No se indican otras GPU concretas.
- Cabe en GPU de consumo: si, segun las cifras de 12-16 GB en int8_convrot y 24 GB en bf16, lo que encajaria en tarjetas de gama alta con esas capacidades de memoria; no se confirman modelos concretos.
- Opciones de despliegue: ComfyUI con nodos nativos (version >= 0.50.0 para MOSS-Image Base; >= 0.44.0, recomendado 0.50.0+, para Qwen-Image 2.1). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: un dato puntual, alrededor de 6 segundos por imagen en una RTX 5090 con 10 pasos y CFG=3.0 en la variante MOSS-Image Base; no se ofrece throughput general ni latencias para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Tamano de pesos | Texto en chino | Licencia | Observaciones |
|---|---|---|---|---|---|---|
| PDD-Dirttaste Meme Ad LoRA (MOSS-Image Base) | LoRA de estilo | MOSS-Image Base | 138 MB (x2 checkpoints) | Si, destacado por el autor | MIT (LoRA) + licencia del base | Compatible con DMD 8 pasos; ComfyUI >= 0.50.0 |
| PDD-Dirttaste Meme Ad LoRA (Qwen-Image 2.1) | LoRA de estilo + edicion | Qwen-Image 2.1 | 76 MB | Si, destacado por el autor | MIT (LoRA) + licencia del base | Image-to-image; no usar con Turbo de 8 pasos |
| Otros LoRA de estilo en Civitai | LoRA de estilo | Diversos | no disponible | no disponible | Variable | No disponible en la informacion proporcionada |

No se dispone de datos cuantitativos de modelos comparables en la informacion proporcionada; la tabla recoge solo lo que la model card declara sobre las dos variantes del propio proyecto.

## Limitaciones y advertencias

- Uso previsto de entretenimiento: la model card advierte explicitamente contra su uso en publicidad medica o de producto falsa o en vulneraciones de derechos de imagen.
- La licencia MIT cubre el LoRA y los flujos de trabajo, pero el uso de los modelos base esta sujeto a las licencias de MOSS-Image y Qwen-Image 2.1, que no se detallan en la informacion disponible.
- En la variante Qwen-Image 2.1 se desaconseja combinar con aceleracion Turbo de 8 pasos por riesgo de artefactos y texto corrupto; se recomienda el flujo nativo de 25 pasos.
- El renderizado de texto chino puede degradarse con configuraciones de cuantizacion o aceleracion no recomendadas (la propia model card lo advierte).
- No hay informacion sobre sesgos, riesgo de alucinacion visual, idiomas distintos del chino ni evaluaciones de calidad objetivas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad que respalde las afirmaciones de rendimiento.
- No hay garantia de que las imagenes generadas eviten contenido ofensivo o difamatorio; la responsabilidad recae en el usuario.

## Enlaces

- Hugging Face: https://huggingface.co/Nie3624/PDD-Dirttaste-Meme-Ad-LoRA
- GitHub (releases v2.0, MOSS-Image Base): https://github.com/nieTVT/PDD-Dirttaste-Meme-Ad-LoRA/releases/tag/v2.0
- GitHub (releases v1.0, Qwen-Image 2.1): https://github.com/nieTVT/PDD-Dirttaste-Meme-Ad-LoRA/releases/tag/v1.0
- Civitai: https://civitai.com/models/3099410
- Copia en Quark (codigo de acceso 6CZY): https://pan.quark.cn/s/c086fd34a063?pwd=6CZY
- Documentacion de la variante MOSS-Image Base: docs/MOSS-Image-Base.md (dentro del repositorio)
- Documentacion de la variante Qwen-Image 2.1: docs/Qwen-Image-2.1.md (dentro del repositorio)
- Licencia: LICENSE (dentro del repositorio)
