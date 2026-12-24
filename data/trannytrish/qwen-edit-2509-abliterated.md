# TrannyTrish/Qwen-Edit-2509-abliterated

## Resumen
Qwen-Edit-2509-abliterated es un modelo de edicion de imagenes publicado por el usuario TrannyTrish en Hugging Face que parte del checkpoint Qwen/Qwen-Image-Edit-2509 de Alibaba y le aplica una fusion (merge) de LoRAs de la comunidad. El objetivo declarado por el autor es eliminar los mecanismos de moderacion (de ahi el termino "abliterated") e incorporar LoRAs centrados en contenido NSFW y en funcionalidades utiles para la edicion, como transformacion de angulo de camara, referencia de tono de color y mejora de calidad de imagen.

El problema que pretende resolver es, segun la model card, la perdida de capacidad semantica que se produce cuando se acumulan LoRAs NSFW con pesos arbitrarios sobre Qwen-Image-Edit. Para ello, el autor mantiene pesos bajos (0,2-0,3) y utiliza el acelerador original de Qwen-Image (no el de Qwen-Image-Edit), que segun sus pruebas funciona mejor para acelerar los LoRAs de contenido NSFW. El resultado se ofrece como un unico checkpoint con VAE, CLIP y UNet fusionados, en FP8 y con soporte de muestreo acelerado en 4 pasos.

Es relevante ahora porque el repo es reciente (creado el 24 de diciembre de 2026), tiene 0 descargas y 0 likes, y su tamano de 49,4 GB indica que contiene el modelo completo (no un diff). Se trata, por tanto, de una variante derivada no oficial, con etiqueta NSFW y con aviso explicito de que el autor no se responsabiliza de los outputs generados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | difusion (UNet/DiT) sobre Qwen-Image-Edit base, no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de imagen, no textual) |
| Tipos de cuantizacion | FP8 (segun la model card) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint unico con VAE, CLIP y UNet fusionados (formato no especificado) |

## Arquitectura y entrenamiento
El modelo se obtiene a partir de Qwen/Qwen-Image-Edit-2509 y se construye mediante merge de LoRAs de la comunidad: LoRAs NSFW junto con LoRAs funcionales de transformacion de angulo de camara, referencia de tono de color y mejora de calidad de imagen. Los pesos de los LoRAs se mantienen en rangos bajos (habitualmente 0,2-0,3) segun la model card, con el fin de preservar la comprension semantica original del modelo base.

El autor documenta dos decisiones tecnicas: primero, el uso del acelerador de Qwen-Image (el modelo de generacion) en lugar del acelerador nativo de Qwen-Image-Edit, porque las pruebas indicaron que este ultimo fallaba en generacion NSFW y producia personajes incompletos o imagenes rotas; segundo, la integracion en un solo checkpoint (VAE, CLIP, UNet fusionados) en v1.2 para facilitar el despliegue. Se indica soporte de muestreo acelerado en 4 pasos. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO.

## Capacidades
- Edicion de imagenes guiada por lenguaje natural, heredada de Qwen-Image-Edit-2509.
- Fusion de LoRAs con capacidades de transformacion de angulo de camara.
- Referencia de tono de color y ajuste de estetica.
- Mejora de calidad de imagen.
- Generacion de contenido NSFW y sin moderacion (etiqueta NSFW/not-for-all-anatages en el repo).
- Consistencia mejorada en estilo anime segun el changelog v1.2.
- Generacion de cuerpos masculinos anatomicamente mas completos (segun el changelog).
- No se documenta tool calling, uso agente, soporte multilingue ni capacidades de audio.

## Casos de uso
- Edicion de fotografia de producto con control de angulo de camara: el LoRA de perspectiva permite rotar ligeramente el punto de vista de una imagen ya existente sin regenerar el objeto, util para catalogos e-commerce.
- Reetiquetado creativo de tono de color: aplicacion de referencias cromaticas por estilo (vintage, cinematografico) a conjuntos de imagenes manteniendo consistencia entre lotes.
- Investigacion sobre moderacion y "abliteration" en modelos generativos: el checkpoint sirve como caso de estudio de hasta que punto la fusion de LoRAs puede levantar filtros de seguridad y con que coste en la calidad semantica del modelo base.
- Generacion de arte de personaje en estilo anime: la mejora de consistencia v1.2 permite series con el mismo personaje en poses y encuadres distintos, util para ilustracion y prototipado visual.
- Prototipado de workflows de difusion acelerada: con soporte de 4 pasos, sirve para validar pipelines rapidos en SD/ComfyUI antes de decidir si migrar al modelo oficial Qwen-Image-Edit.
- Auditoria de seguridad de merges de LoRAs: permite a equipos deวิจัย y desarrollo evaluar como las fusions comunitarias afectan a la fidelidad de edicion frente al checkpoint limpio del que derivan.
- Experimentacion artisticica en contenido adulto con consentimiento y para uso personal: el modelo esta liberado bajo Apache 2.0 pero restringido por su etiqueta NSFW, por lo que solo resultaria adecuado en entornos privados y con controles de edad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Tamanio del repo: 49,4 GB, coherente con un checkpoint completo de un modelo de edicion de imagen de gran escala.
- VRAM estimada para inferencia en FP8: no disponible; el repo esta en FP8, lo que sugiere un consumo de al menos las decenas de GB en funcion del pipeline y resolucion.
- GPU recomendadas: no disponible; no se especifican A100, H100, RTX 4090 u otras.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan; por la naturaleza del checkpoint (VAE, CLIP y UNet fusionados) encajaria en pipelines tipo diffusers o ComfyUI, aunque no se confirma.
- Latencia y throughput: no disponible; el autor afirma soporte de muestreo acelerado en 4 pasos, pero no aporta tiempos.

## Comparativa con modelos similares

| Modelo | Base | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Edit-2509-abliterated | Qwen/Qwen-Image-Edit-2509 | n/a (imagen) | sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen-Image-Edit-2509 | Qwen | n/a (imagen) | sin benchmarks recogidos aqui | Apache 2.0 | oficial |
| Qwen/Qwen-Image | Qwen | n/a (imagen) | sin benchmarks recogidos aqui | no disponible | oficial |
| LoRAs NSFW comunitarios sobre Qwen-Image | Qwen | n/a (imagen) | variable, no auditado | variable | comunidad |

No se dispone de datos comparativos de rendimiento; la tabla recoge solo datos de disponibilidad y licencia cuando han sido proporcionados.

## Limitaciones y advertencias
- Contenido NSFW: el modelo elimina mecanismos de moderacion e incorpora LoRAs de contenido adulto; su repo esta marcado como `not-for-all-anatages`. No debe usarse en entornos no supervisados ni con menores.
- El autor declina explicitamente cualquier responsabilidad sobre los outputs generados.
- Riesgo de alucinacion visual y de degradacion semantica: al ser un merge de LoRAs de terceros, puede perder fidelidad en la edicion de instrucciones respecto al Qwen-Image-Edit-2509 original; el propio autor advierte de que merges mal construidos dan "imagenes rotas".
- El acelerador utilizado es el de Qwen-Image, no el de Qwen-Image-Edit; segun la model card, esto "aun requiere validacion adicional".
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente al modelo base ni frente a otros merges.
- 0 descargas y 0 likes en el momento de redactar esta ficha, lo que susgiere un modelo sin validacion comunitaria.
- Licencia Apache 2.0 heredada del base, pero el propio modelo esta marcado como NSFW; revisar politicas legales de la jurisdiccion de uso.
- No se documentan idiomas soportados, parametros, contexto ni opciones de despliegue; no hay informacion para asegurar uso comercial en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/TrannyTrish/Qwen-Edit-2509-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-Edit-2509
