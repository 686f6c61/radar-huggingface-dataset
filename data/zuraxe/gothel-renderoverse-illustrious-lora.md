# zuraxe/gothel-renderoverse-illustrious-lora

## Resumen

Mother Gothel - Rapunzel es un adaptador LoRA de personaje para generacion de imagenes con modelos SDXL, publicado por el usuario zuraxe en Hugging Face como espejo de una version original distribuida a traves de la plataforma Renderoverse. El autor original del adaptador es NSFWstudio y la version preservada es la 1.0.0, sin modificaciones en el archivo de pesos. El modelo representa al personaje Mother Gothel de la franquicia Rapunzel y esta pensado para su uso con checkpoints base compatibles con SDXL, en concreto AnyIllustrious XL v011.

El adaptador no es un modelo autonomo: es un fichero safetensors de 185.719.296 bytes (aproximadamente 177 MiB) que debe cargarse junto a un checkpoint base SDXL mediante un nodo Load LoRA en ComfyUI o el mecanismo equivalente del entorno de inferencia. Incorpora dos tokens de activacion documentados por el autor: `gothel_renderoverse` para el personaje y `Gotheloutfit` para el vestuario.

La relevancia de esta ficha es limitada en terminos de investigacion: se trata de un LoRA de personaje de nicho, con cero descargas y cero likes en el momento de la consulta, sin evaluacion de calidad ni benchmarks publicados. Su interes practico reside en documentar el formato, los requisitos de uso y las advertencias de licencia y contenido asociadas a un adaptador de este tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre SDXL / AnyIllustrious XL v011 |
| Parametros totales | no disponible (adaptador de 185.719.296 bytes en safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image) |
| Tipos de cuantizacion | no disponible; el adaptador se distribuye en safetensors, la cuantizacion depende del checkpoint base |
| Idiomas soportados | no disponible (los prompts dependen del codificador de texto del checkpoint base) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El artefacto es un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del checkpoint base para modificar su comportamiento sin reentrenar los pesos completos. Los metadatos embebidos en el fichero identifican como base AnyIllustrious XL v011 sobre SDXL, una familia de modelos de difusion latente para text-to-image. El tamano del adaptador (unos 177 MiB) es coherente con un LoRA de rango moderado sobre un UNet SDXL.

No se dispone de informacion sobre el dataset de entrenamiento: numero de imagenes, composicion, resolucion, pasos de entrenamiento, learning rate ni si se aplicaron tecnicas de regularizacion. La model card indica unicamente que el conjunto de entrenamiento incluye imagenes vestidas y desnudas del personaje, lo que motiva la etiqueta not-for-all-audiences. No se documenta ninguna innovacion tecnica adicional ni proceso de evaluacion.

## Capacidades

- Generacion de imagenes del personaje Mother Gothel mediante el token de activacion `gothel_renderoverse`.
- Control del vestuario del personaje mediante el token `Gotheloutfit`.
- Integracion como adaptador en pipelines SDXL, incluyendo ComfyUI mediante el nodo Load LoRA.
- Ajuste de intensidad del efecto LoRA (strength) para modular la fidelidad al personaje frente al estilo del checkpoint base.
- Compatibilidad declarada con checkpoints de la familia Illustrious XL / SDXL.
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje natural mas alla del prompt de texto del pipeline base.
- No dispone de capacidades multilingues propias; dependen del codificador de texto del checkpoint base.

## Casos de uso

- Ilustracion de fan art: el adaptador permite generar representaciones consistentes del personaje aplicando el token `gothel_renderoverse` sobre un checkpoint Illustrious XL, util para artistas que necesitan mantener la identidad visual del personaje en una serie de imagenes.
- Creacion de variaciones de vestuario: combinando `Gotheloutfit` con descripciones textuales adicionales en el prompt, se pueden explorar distintas indumentarias manteniendo el rostro y la identidad del personaje.
- Prototipado de personajes para proyectos creativos: estudios pequenos pueden usar el LoRA para generar bocetos de referencia antes de encargar ilustraciones definitivas, aprovechando la licencia MIT del adaptador.
- Pruebas de pipelines de difusion: desarrolladores que evaluan flujos de trabajo en ComfyUI pueden emplear este LoRA como caso de prueba para validar la carga de adaptadores, la gestion de tokens de activacion y el ajuste de strength.
- Generacion de contenido para comunidades de fan art: el adaptador sirve para producir material grafico destinado a comunidades que ya trabajan con la franquicia, siempre que se respeten los derechos de terceros sobre el personaje.
- Investigacion sobre LoRA de personaje: el fichero, con hash SHA-256 documentado y metadatos embebidos, puede usarse como muestra reproducible en estudios sobre adaptadores de bajo rango y su efecto en la generacion condicionada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se suministra ninguna evaluacion de calidad de imagen ni benchmark con este espejo.

## Requisitos de hardware

- VRAM estimada: el adaptador anade un consumo marginal (menos de 1 GB) sobre el checkpoint base SDXL. La VRAM efectiva la determina el checkpoint base: en torno a 8-10 GB para SDXL en fp16 con optimizaciones, y 6-8 GB con cuantizacion o tecnicas de offloading.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090 para uso en consumer; A100 o H100 para despliegues por lotes de alta concurrencia.
- Cabe en GPU consumer: si, siempre que el checkpoint base SDXL quepa; el LoRA en si no es el factor limitante.
- Opciones de despliegue: ComfyUI (nodo Load LoRA, ruta `ComfyUI/models/loras`), Automatic1111 / Forge, Diffusers con `load_lora_weights`, y servidores de inferencia basados en Diffusers.
- Latencia y throughput: no disponibles; dependen enteramente del checkpoint base, la GPU y la configuracion de muestreo.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gothel-renderoverse-illustrious-lora (este) | LoRA de personaje | AnyIllustrious XL v011 / SDXL | 185.719.296 bytes | MIT | Hugging Face (espejo), Renderoverse |
| LoRA de personaje generico en Illustrious XL | LoRA de personaje | SDXL / Illustrious | variable, tipicamente 50-200 MB | variable segun autor | Civitai, Hugging Face |
| Checkpoint SDXL completo | Modelo base | SDXL | varios GB | CreativeML Open RAIL++-M | Hugging Face, Stability AI |

No se dispone de datos de rendimiento comparativo entre este adaptador y alternativas, ya que no se han publicado evaluaciones. La comparacion se limita a aspectos de formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Contenido no apto para todas las audiencias: los metadatos embebidos describen imagenes de entrenamiento vestidas y desnudas, y el repositorio esta marcado como not-for-all-audiences.
- Derechos de terceros: la licencia MIT cubre el adaptador, pero no concede derechos sobre el personaje, nombre o marcas asociadas a Mother Gothel ni sobre la franquicia Rapunzel. No es un lanzamiento oficial de los titulares de derechos.
- Dependencia del checkpoint base: los resultados varian significativamente segun el checkpoint SDXL utilizado, el prompt y los parametros de muestreo; el autor no garantiza calidad consistente.
- Sin evaluacion: no existe benchmark ni evaluacion de calidad de imagen publicada, por lo que la fidelidad al personaje no esta cuantificada.
- Riesgo de sobreajuste o contaminacion de estilo: como todo LoRA de personaje, puede arrastrar sesgos estilisticos del dataset de entrenamiento y afectar a la generacion de otros elementos de la imagen.
- Riesgo de alucinacion visual: el modelo puede generar atributos inconsistentes del personaje cuando el prompt se aleja de las condiciones de entrenamiento.
- Adopcion nula: cero descargas y cero likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- Uso comercial: permitido por la licencia MIT del adaptador, pero sujeto a las restricciones de derechos de terceros sobre el personaje y a la licencia del checkpoint base empleado.

## Enlaces

- Hugging Face: https://huggingface.co/zuraxe/gothel-renderoverse-illustrious-lora
- Listado original en Renderoverse: https://renderoverse.com/model/mother-gothel-rapunzel
- Renderoverse (plataforma): https://renderoverse.com/
