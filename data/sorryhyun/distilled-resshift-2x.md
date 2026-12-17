# sorryhyun/Distilled-ResShift-2x

## Resumen

Distilled-ResShift-2x es un modelo de superresolución de imagen en espacio de píxeles, empaquetado como nodo `IMAGE → IMAGE` para ComfyUI, que realiza el salto de superresolución completo en un único paso estocástico de red, sin sampler multi-paso ni CFG. Lo desarrolla el usuario de Hugging Face sorryhyun y es un estudiante destilado (1-step ResShift) a partir de un profesor ResShift de 15 pasos, según el artículo *One-Step Residual Shifting Diffusion via Distillation* (arXiv 2603.22490 / 2503.13358) y el repositorio RSD de Daniil-Selikhanovych.

El modelo es agnóstico al contenido: se inserta tras `VAEDecode` y antes de `SaveImage` y escala cualquier imagen RGB, no solo salidas de modelos de difusión. La versión ×2 por defecto desde la release 0.6.0 es `rsd_student_12k_v2`, destilada de un profesor ×2 reentrenado en anime, con los píxeles de la imagen de baja resolución inyectados junto al latente (`cond_lq = latent+lr`) y un discriminador sobre la imagen decodificada. En 24 teselas de 12 imágenes de anime fuera del conjunto de entrenamiento, mejora la primera release de PSNR 28,31 a 30,15 dB y de LPIPS 0,083 a 0,059.

El repositorio ocupa 2,4 GB e incluye cuatro ficheros safetensors: dos estudiantes ×2 (`rsd_student_12k_v2` y `rsd_student_18k`), la primera release (`rsd_student_2k`) y un decodificador VQGAN vq-f4 afinado en anime (`res_decoder_261216`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Estudiante de difusion ResShift destilado a 1 paso (1-step ResShift), con decodificador VQGAN vq-f4; opera en espacio de pixeles como upscaler IMAGE a IMAGE |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente textual) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (`rsd_student_12k_v2.safetensors`, `res_decoder_261216.safetensors`, `rsd_student_18k.safetensors`, `rsd_student_2k.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un estudiante de difusion ResShift destilado a un solo paso a partir de un profesor ResShift de 15 pasos. La destilacion elimina la necesidad de un sampler multi-paso y de classifier-free guidance: la red ejecuta todo el salto de superresolucion en una unica pasada estocastica. El factor de escala (×4 o ×2) se selecciona mediante un desplegable `scale` en el nodo cargador de ComfyUI.

La variante ×2 `rsd_student_12k_v2` se destilo de un profesor ×2 reentrenado sobre anime. Durante el entrenamiento se alimentaron al estudiante los pixeles de la imagen de baja resolucion junto al latente (`cond_lq = latent+lr`, declarado en la cabecera del safetensors) y se aplico un discriminador sobre la imagen decodificada. El decodificador asociado, `res_decoder_261216`, es un VQGAN vq-f4 completo con decodificador afinado en anime que tambien lee la imagen de baja resolucion. El estudiante se entreno solo con imagenes de baja resolucion limpias (sin compresion JPEG).

## Capacidades

- Superresolucion de imagen ×2 y ×4 en un unico paso de red, sin sampler multi-paso ni CFG.
- Upscaling de cualquier imagen RGB, independientemente de su origen (salidas de difusion, fotografia, ilustracion).
- Integracion como nodo `IMAGE → IMAGE` en ComfyUI (`ResShiftUpscale` + `ResShiftLoader`), insertable tras `VAEDecode` y antes de `SaveImage`.
- Seleccion de variante de estudiante por nombre (`student_name`), con descarga automatica desde el repo -2x si falta.
- Decodificador VQGAN vq-f4 afinado en anime con lectura de la imagen de baja resolucion.
- No dispone de generacion de texto, tool calling, agentes ni capacidades multilingues: es un modelo exclusivamente de imagen.

## Casos de uso

- Upscaling de salidas de difusion en ComfyUI: insertar `ResShiftUpscale` tras `VAEDecode` permite ampliar ×2 o ×4 la imagen generada en un solo paso, reduciendo el coste frente a un upscaler multi-paso.
- Restauracion de ilustracion anime: el estudiante `rsd_student_12k_v2` y el decodificador `res_decoder_261216` estan afinados en anime, con mejoras medidas de PSNR (28,31 a 30,15 dB) y LPIPS (0,083 a 0,059) frente a la primera release.
- Ampliacion de fotografias y material grafico general: al ser agnostico al contenido, escala cualquier RGB, no solo imagenes sinteticas.
- Pipelines de produccion de imagen en lote: al no requerir sampler multi-paso ni CFG, el coste por imagen es de una sola pasada de red, adecuado para procesar lotes grandes.
- Prototipado rapido de superresolucion en nodos de ComfyUI: el desplegable de escala ×2/×4 y la seleccion de estudiante por nombre permiten comparar variantes sin reconfigurar el grafo.
- Integracion en flujos de restauracion de archivo con baja resolucion: util para ampliar material escaneado o comprimido, aunque para entradas JPEG conviene seleccionar `rsd_student_2k` con el decodificador liberado, que segun el autor resiste mejor la compresion.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (24 teselas de 12 imagenes de anime fuera del conjunto de entrenamiento, LR = HR bicubica ×½):

| Metrica | Primera release (`rsd_student_2k`) | `rsd_student_12k_v2` |
|---|---|---|
| PSNR | 28,31 dB | 30,15 dB |
| LPIPS | 0,083 | 0,059 |

En el nodo de ComfyUI, sobre seis de esas imagenes a unos 1200 px, `rsd_student_12k_v2` supera en 0,2 dB al valor por defecto de la version 0.5.0 (`rsd_student_18k` con el decodificador entrenado). No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repo completo ocupa 2,4 GB, pero no se detalla el peso de cada fichero ni el consumo en ejecucion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: nodo de ComfyUI (`sorryhyun/ComfyUI-Distilled-ResShift`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de imagen de este tipo).
- Latencia y throughput: no disponibles; el autor solo indica que la inferencia es de un unico paso de red.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. El unico punto de comparacion interno es frente a las releases anteriores del propio modelo (`rsd_student_2k` y `rsd_student_18k`) y frente al profesor ResShift de 15 pasos, del que se destila.

## Limitaciones y advertencias

- Entrenado solo con imagenes de baja resolucion limpias: sobre entradas con compresion JPEG, la primera release (`rsd_student_2k` con el decodificador liberado) resiste mejor segun el autor.
- El estudiante ×2 por defecto esta afinado en anime; su comportamiento fuera de ese dominio no esta documentado.
- Riesgo de artefactos de alucinacion en superresolucion: al ser un modelo generativo de un paso, puede inventar detalle fino no presente en la imagen original.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero impone atribucion y compartir derivados bajo la misma licencia (copyleft).
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, por lo que la validacion comunitaria es muy limitada.
- No se publican datos de parametros, cuantizacion ni requisitos de VRAM, lo que dificulta planificar el despliegue.
- La model card cita dos identificadores de arXiv distintos (2603.22490 en el texto y 2503.13358 en los tags); conviene verificar cual corresponde al articulo de referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sorryhyun/Distilled-ResShift-2x
- Nodo de ComfyUI: https://github.com/sorryhyun/ComfyUI-Distilled-ResShift
- Repositorio RSD (One-Step Residual Shifting Diffusion via Distillation): https://github.com/Daniil-Selikhanovych/RSD
- Articulo citado en los tags: https://arxiv.org/abs/2503.13358
- Articulo citado en la model card: https://arxiv.org/abs/2603.22490
