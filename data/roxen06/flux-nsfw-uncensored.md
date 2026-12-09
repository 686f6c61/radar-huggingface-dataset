# Roxen06/Flux-NSFW-uncensored

## Resumen

Flux-NSFW-uncensored es un ajuste fino (LoRA) del modelo de difusion texto-a-imagen FLUX.1-dev de Black Forest Labs, publicado por el usuario Roxen06 en Hugging Face. Su proposito declarado es reducir las restricciones de censura del modelo base para explorar los limites tecnicos de la generacion de imagenes con IA. Se distribuye como un adaptador LoRA que se carga sobre FLUX.1-dev mediante la libreria PEFT y diffusers, no como un modelo completo independiente.

El repositorio tiene un tamano de 0,7 GB, coherente con un adaptador LoRA sobre un modelo de difusion de gran tamano, y esta etiquetado como `not-for-all-audiences` por su contenido explicito. La model card esta redactada en coreano en su codigo de ejemplo y en ingles en la descripcion, y no aporta informacion sobre el dataset de entrenamiento, el numero de pasos, el rango del LoRA ni los hiperparametros utilizados.

Es relevante unicamente en el ambito de la investigacion sobre filtrado y alineacion de modelos generativos, y no como modelo de produccion: no cuenta con descargas ni valoraciones, no incluye benchmarks y su licencia CreativeML OpenRAIL-M impone restricciones de uso. La informacion tecnica disponible es muy escasa y la mayor parte de los parametros de esta ficha deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre FLUX.1-dev, modelo de difusion transformer (segun el modelo base) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base FLUX.1-dev tiene 12 000 millones de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen; el texto de entrada se tokeniza con el codificador T5 del modelo base) |
| Tipos de cuantizacion | no disponible (el ejemplo usa float16 para el modelo base) |
| Idiomas soportados | en (ingles) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (`lora.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA pensado para cargarse sobre `black-forest-labs/FLUX.1-dev`. FLUX.1-dev es un modelo de difusion con arquitectura transformer (flow matching) que combina un codificador de texto T5 y CLIP para la condicion textual. El adaptador modifica los pesos del modelo base para relajar el filtrado de contenido explicito, pero la model card no especifica el rango del LoRA, las capas objetivo, el numero de pasos de entrenamiento, el optimizador ni la composicion del dataset.

No se documenta ningun proceso de RLHF, DPO ni ajuste por preferencias. Tampoco se describe ninguna innovacion tecnica adicional mas alla del propio ajuste. El codigo de ejemplo de la model card emplea `AutoPipelineForText2Image` de diffusers con `torch_dtype=torch.float16`, `guidance_scale=7.0`, `num_inference_steps=28` y resolucion de 1024x1024, ademas de un `negative_prompt` orientado a evitar texto, marcas de agua y estilos no fotograficos.

## Capacidades

- Generacion de imagenes fotorrealistas a partir de descripciones textuales en ingles, heredando las capacidades del modelo base FLUX.1-dev.
- Ajuste orientado a reducir el filtrado de contenido explicito o NSFW, segun declara el autor.
- Soporte de prompt negativo para control de estilo y calidad.
- Control mediante semilla (`generator`) para reproducibilidad.
- Resolucion de salida configurable; el ejemplo usa 1024x1024.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni otras capacidades propias de modelos de lenguaje.
- Capacidad multilingue limitada al ingles segun la etiqueta de idioma.

## Casos de uso

- Investigacion sobre alineacion y filtrado: el adaptador permite estudiar hasta que punto el filtrado del modelo base puede eludirse mediante ajuste fino, comparando salidas con y sin el LoRA.
- Pruebas de robustez de clasificadores de contenido: generar imagenes con el adaptador para evaluar la eficacia de sistemas de moderacion automatica.
- Creacion artistica para adultos en entornos controlados: generacion de imagenes de desnudo o contenido sugerente para ilustracion profesional, siempre que se cumplan los terminos de la licencia y la legislacion aplicable.
- Estudio de sesgos y representacion: analisis de como el ajuste afecta a la diversidad de cuerpos, etnias y composiciones en las salidas.
- Evaluacion de tecnicas LoRA: el adaptador sirve como caso practico para medir el impacto de un LoRA de bajo rango sobre un modelo de difusion grande.
- Docencia sobre generacion de imagenes: demostracion de carga de adaptadores PEFT con diffusers en un entorno formativo, con las advertencias de contenido correspondientes.
- Pruebas de pipelines de inferencia: integracion en flujos con diffusers para medir latencia y consumo de VRAM al cargar un LoRA adicional sobre FLUX.1-dev.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,7 GB, pero requiere cargar el modelo base FLUX.1-dev completo, de 12 000 millones de parametros.
- En float16, el modelo base necesita del orden de 24 GB de VRAM solo para los pesos, mas memoria para activaciones y el codificador de texto; en la practica se recomienda una GPU con 24 GB o mas.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para resolucion 1024x1024 en float16.
- En GPUs de consumo con menos VRAM (RTX 3090, 4080, 4070 Ti) puede requerirse cuantizacion del modelo base o descarga por capas (offloading) a CPU, con penalizacion de velocidad.
- Opciones de despliegue: diffusers con PEFT (metodo documentado en la model card), ComfyUI y Automatic1111/Forge con soporte de FLUX y LoRA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flux-NSFW-uncensored | LoRA sobre FLUX.1-dev | adaptador (base 12 000 M) | prompt de texto en ingles | creativeml-openrail-m | Hugging Face, 0 descargas |
| FLUX.1-dev | Modelo de difusion base | 12 000 M | prompt de texto | FLUX.1-dev Non-Commercial License | Hugging Face, muy popular |
| FLUX.1-schnell | Modelo de difusion base | 12 000 M | prompt de texto | Apache 2.0 | Hugging Face |
| Stable Diffusion XL | Modelo de difusion base | 3500 M (UNet) + codificadores | prompt de texto | CreativeML OpenRAIL++-M | Hugging Face, ampliamente adoptado |

No se dispone de datos de rendimiento comparativo del adaptador frente a estas alternativas.

## Limitaciones y advertencias

- Contenido explicito: el modelo esta disenado para reducir la censura y puede generar imagenes NSFW; no es apto para entornos sin control de edad ni para uso publico sin advertencias.
- Licencia CreativeML OpenRAIL-M: incluye restricciones de uso (prohibicion de usos daninos, de suplantacion y de generacion de contenido ilegal) y obliga a propagar las restricciones a los usuarios finales; el uso comercial esta permitido con condiciones, pero debe revisarse el texto completo.
- El modelo base FLUX.1-dev tiene su propia licencia no comercial; la combinacion con el LoRA puede generar conflictos de licencia que deben verificarse antes de un uso comercial.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar anatomia incorrecta, texto ilegible y artefactos, especialmente en manos y rostros.
- Sesgos conocidos: no documentados por el autor; es probable que herede los sesgos del modelo base en cuanto a representacion de genero, etnia y cuerpo.
- Idiomas: solo se declara soporte de ingles; los prompts en otros idiomas pueden degradar la calidad.
- Falta de documentacion: no se detallan datos de entrenamiento, hiperparametros ni evaluaciones, lo que impide reproducir el ajuste o valorar su calidad de forma objetiva.
- Sin adopcion: cero descargas y cero valoraciones en el momento de la consulta; no hay evidencia de uso en produccion.
- Riesgo legal: la generacion de imagenes de personas reales o de contenido sexual no consentido puede ser ilegal en muchas jurisdicciones, incluidas la Union Europea y Espana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Roxen06/Flux-NSFW-uncensored
- Modelo base FLUX.1-dev: https://huggingface.co/black-forest-labs/FLUX.1-dev
- Repositorio diffusers: https://github.com/huggingface/diffusers
- Libreria PEFT: https://github.com/huggingface/peft
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
- Referencia alternativa citada en el codigo de la model card (Heartsync/Flux-NSFW-uncensored): https://huggingface.co/Heartsync/Flux-NSFW-uncensored
