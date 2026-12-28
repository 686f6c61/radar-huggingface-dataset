# wesjos/Anima-Genshin-TCG-Lora

## Resumen

Anima-Genshin-TCG-Lora es un adaptador LoRA de estilo para la familia de modelos de difusion Anima, desarrollado por el usuario wesjos. Su proposito es aplicar una direccion artistica de ilustracion de cartas coleccionables y gacha (marcos de carta, cartas elementales flotantes, composicion tipo banner) a las imagenes generadas por los checkpoints oficiales de Anima, un modelo base de CircleStone Labs en colaboracion con Comfy Org. Se publica como un repositorio de 0,2 GB bajo licencia "other" y la libreria diffusers.

El adaptador no es un modelo fundacional autonomo: requiere cargarse sobre Anima-Base-v1.0 (donde se entreno y ofrece la mayor fidelidad) o sobre Anima-Aesthetic-v1.1 y Anima-Turbo-v1.1, que heredan el linaje de Base. Es relevante porque demuestra un patron practico de personalizacion ligera (LoRA) para fijar un estilo concreto sin reentrenar el UNET, y porque incluye parametros de muestreo reproducibles (sampler er_sde, scheduler simple, CFG 4,0-4,5, 30-40 pasos) y una galeria de seis ejemplos verificados con semillas y fuerzas de LoRA. A fecha de actualizacion del repositorio acumula 740 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo de difusion (base: circlestone-labs/Anima) |
| Parametros totales | no disponible (peso del adaptador en un repositorio de 0,2 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible (el prompt textual se procesa segun el modelo base) |
| Licencia | other |
| Formato de pesos | safetensors (archivo genshintcg_anima.safetensors) |

## Arquitectura y entrenamiento

No se proporciona en la informacion disponible la arquitectura interna del modelo base Anima ni los detalles del procedimiento de entrenamiento del adaptador: no hay datos sobre el numero de imagenes del dataset, epocas, learning rate, resolucion de entrenamiento ni si se emplearon tecnicas de regularizacion. Lo unico documentado es que el adaptador se entreno sobre `anima-base-v1.0.safetensors`, y que su efecto se transfiere limpiamente a `anima-aesthetic-v1.1.safetensors` y `anima-turbo-v1.1.safetensors` por derivar ambos de Base.

Como LoRA, el adaptador modifica un subconjunto de pesos del modelo de difusion mediante matrices de bajo rango, sin requerir reentrenar ni sustituir el checkpoint base. El autor documenta una palabra de activacion de uso opcional (`genshintcg_style`): el estilo se activa a partir de la descripcion textual del prompt, por lo que la palabra solo se anade si se desea forzar el efecto o combinarlo con otro adaptador. Para encadenar varios LoRA hermanos (por ejemplo, `Anima-PantyAndStocking-Lora` o `Anima-SexyFeet-Lora`) recomienda bajar la fuerza a 0,6-0,7. Tambien documenta un prompt negativo recomendado (`worst quality, low quality, score_1, score_2, score_3, artist name, blurry, jpeg artifacts, chromatic aberration`).

## Capacidades

- Generacion de imagenes text-to-image con direccion artistica de carta coleccionable o gacha: marcos de carta, cartas elementales flotantes y composicion tipo banner.
- Aplicacion de estilo azarosa: funciona sin palabra de activacion obligatoria ni prompt especial, solo describiendo la escena.
- Compatibilidad con resoluciones variables: 512x512 a 1536x1536; el autor cita 768x1344, 832x1216, 1024x1024 y 1920x1280 como validas.
- Transferencia entre checkpoints de la familia Anima (Base, Aesthetic y Turbo); en Turbo el autor indica reducir a 8-12 pasos y CFG 1.
- Combinacion en pila (stacking) con otros LoRA hermanos del mismo autor a fuerza reducida (0,6-0,7).
- Integracion en flujos de diffusers mediante `load_lora_weights` y en ComfyUI mediante `LoraLoaderModelOnly`.
- No documenta capacidades de edicion de imagen, inpainting, vision, audio, tool calling ni agentes: es un adaptador generativo unico de imagenes.

## Casos de uso

- Direccion artistica de caratulas y cartas para juegos de cartas coleccionables o proyectos gacha: el adaptador impone marcos de carta y composicion tipo banner de forma consistente sobre el modelo base, lo que acelera la produccion de prototipos visuales sin encargar ilustraciones externas.
- Generacion de material promocional con estetica de carta: posters y banners para eventos, guiados con prompts descriptivos y los parametros de muestreo documentados (er_sde/simple, 30-40 pasos, CFG 4,0-4,5).
- Atributos de personajes sobre imagenes existentes del modelo base: el LoRA se aplica en pila sobre checkpoints Anima para mantener la fidelidad del personaje y anadir el encuadre de carta, util para fichas de personajes de proyectos de rol o juegos de mesa.
- Prototipado rapido en pipelines de difusion: mediante la API de diffusers (`hf_hub_download` + `load_lora_weights`) se puede integrar en un script de generacion por lotes para explorar variaciones con semillas distintas, ignorando el resto del sistema.
- Generacion acelerada en entornos con presupuesto limitado: sobre `anima-turbo-v1.1` el adaptador funciona con 8-12 pasos y CFG 1, lo que reduce el coste por imagen en comparacion con los 30-40 pasos de Base.
- Expansion de estilos tematicos para usuarios de ComfyUI: el flujo `LoraLoaderModelOnly -> UNETLoader(anima-base-v1.0) -> KSampler` permite a artistas tecnicos aplicar el estilo sin cambiar de pipeline, con galerias de referencia para calibrar la fuerza entre 0,8 y 1,0.
- Estudio comparativo de adaptadores: el autor publica LoRA hermanos del mismo linaje, lo que sirve para comparar estilos y practicar el encadenamiento de multiples LoRA con fuerzas reducidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio del adaptador ocupa 0,2 GB, pero la VRAM necesaria depende del checkpoint base Anima que se cargue debajo, cuyos requisitos no se detallan en la informacion proporcionada.
- No se documentan GPU recomendadas (A100, H100, RTX 4090 u otras) ni si el modelo cabe en GPU de consumo.
- Opciones de despliegue documentadas: ComfyUI (con `LoraLoaderModelOnly`, `UNETLoader` y `KSampler`) y diffusers (con `DiffusionPipeline` en `bfloat16` y `load_lora_weights`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion.
- Rendimiento: el autor indica 30-40 pasos (se aceptan 24) a CFG 4,0-4,5 en Base y Aesthetic, y 8-12 pasos a CFG 1 en Turbo. No se publican cifras de latencia ni de throughput.
- Resoluciones de trabajo documentadas: 768x1344, 832x1216, 1024x1024 y 1920x1280, todas dentro del rango 512x512-1536x1536.

## Comparativa con modelos similares

| Modelo | Tipo | Checkpoint base | Licencia | Disponibilidad |
|---|---|---|---|---|
| wesjos/Anima-Genshin-TCG-Lora | LoRA de estilo | circlestone-labs/Anima | other | Hugging Face, 740 descargas |
| wesjos/Anima-PantyAndStocking-Lora | LoRA de estilo | circlestone-labs/Anima | no disponible | Hugging Face |
| wesjos/Anima-SexyFeet-Lora | LoRA de estilo | circlestone-labs/Anima | no disponible | Hugging Face |
| circlestone-labs/Anima | Modelo base de difusion | no aplica | no disponible | Hugging Face |

Los tres adaptadores hermanos pertenecen al mismo autor y comparten linaje de modelo base; el autor indica que pueden combinarse en pila con fuerzas de 0,6-0,7. No se dispone de datos de rendimiento comparativo ni de otros adaptadores externos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia "other": no se especifican los terminos exactos de uso comercial, por lo que hay que consultar el archivo de licencia del repositorio antes de emplearlo en produccion.
- Al ser un LoRA, no puede usarse de forma aislada: requiere el checkpoint base Anima y hereda sus limitaciones y requisitos, no documentados aqui.
- El autor advierte de que uno de los ejemplos de la galeria se genero con un prompt que incluye el termino `naked`; el modelo no incorpora filtros de seguridad documentados.
- No se han documentado sesgos conocidos ni evaluaciones de robustez, alucinacion (concepto no aplicable a difusion, pero si el riesgo de artefactos y coherencia anatomica o de texto en la imagen).
- El estilo solo se ha validado sobre la familia Anima; en otros modelos base no hay garantia de transferencia.
- Para encadenar varios LoRA hay que moderar la fuerza (0,6-0,7), con riesgo de artefactos o saturacion del estilo si se sube.
- Las recomendaciones de muestreo (sampler `er_sde`, scheduler `simple`) estan ligadas a ComfyUI; en diffusers pueden necesitar ajustes de pasos y CFG.
- El repositorio tiene 0 likes y 740 descargas, lo que indica una validacion comunitaria escasa.

## Enlaces

- Hugging Face: https://huggingface.co/wesjos/Anima-Genshin-TCG-Lora
- Modelo base: https://huggingface.co/circlestone-labs/Anima
- Checkpoint diffusers del base: circlestone-labs/Anima-Base-v1.0-Diffusers (referenciado en el ejemplo de codigo de diffusers)
- LoRA hermano: https://huggingface.co/wesjos/Anima-PantyAndStocking-Lora
- LoRA hermano: https://huggingface.co/wesjos/Anima-SexyFeet-Lora
- Imagenes de demo: https://huggingface.co/wesjos/Anima-Genshin-TCG-Lora/resolve/main/demo/genshintcg_01.png (y genshintcg_02.png a genshintcg_06.png)
