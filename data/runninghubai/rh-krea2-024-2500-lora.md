# RunningHubAI/rh-krea2-024-2500-lora

## Resumen

rh-krea2-024-2500-lora es un adaptador LoRA de edicion de imagen publicado por RunningHubAI, una plataforma comercial china orientada a la formacion y el despliegue de modelos generativos dentro de ComfyUI. El modelo no es un modelo base autonomo, sino un conjunto de pesos de bajo rango (218 MiB en formato safetensors) que se aplica sobre el modelo base krea2 para modificar su comportamiento generativo en una direccion concreta: la produccion de retratos de mujeres jovenes con estetica "qingchun" (juvenil, candida), segun la denominacion interna del autor.

El nombre interno del artefacto, Krea2-美女024-清纯少女-2500, indica que se trata de la iteracion 024 de una serie de LoRAs de retrato femenino, entrenada con 2500 pasos o imagenes (el dato exacto no se especifica). El pipeline declarado es image-text-to-image, es decir, edicion o generacion de imagen condicionada por texto y una imagen de referencia, y esta empaquetado para su uso en ComfyUI, RunningHub y Hugging Face.

La relevancia de esta ficha es limitada desde el punto de vista de la investigacion en IA: no hay model card tecnica, no se documentan datos de entrenamiento, licencia ni benchmarks, y el repositorio no registra descargas ni interacciones. Su interes es practico para flujos de trabajo de generacion de imagen en ComfyUI que necesiten un estilo de retrato concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base krea2; arquitectura del base no disponible |
| Parametros totales | no disponible (pesos del adaptador: 218 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible; se distribuye en safetensors (presumiblemente fp16/bf16) |
| Idiomas soportados | no disponible; los prompts parecen orientados a chino e ingles |
| Licencia | no disponible; la model card remite a la licencia del proyecto original o upstream |
| Formato de pesos | safetensors (Krea2-美女024-清纯少女-2500.safetensors) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, tecnica que congela los pesos del modelo base e inyecta matrices de descomposicion de bajo rango en determinadas capas para especializar la generacion con un coste de almacenamiento y computo muy reducido. El modelo base declarado es krea2, del que no se aporta informacion sobre arquitectura (presumiblemente un transformer de difusion para imagen, dado el pipeline image-text-to-image), numero de parametros ni longitud de contexto visual.

No se documentan datos de entrenamiento: ni numero de imagenes, ni composicion del dataset, ni si hubo tecnicas de alineacion como RLHF o DPO (poco habituales en difusion). El sufijo 2500 del nombre sugiere 2500 pasos de entrenamiento o 2500 imagenes de dataset, pero es una inferencia no confirmada. Tampoco se especifican hiperparametros del LoRA (rango, alpha, tasa de aprendizaje) ni la resolucion de entrenamiento.

## Capacidades

- Edicion y generacion de imagen condicionada por texto e imagen de referencia (pipeline image-text-to-image).
- Especializacion en retratos de mujer joven con estetica "qingchun" (juvenil y candida), segun la denominacion del autor.
- Integracion nativa con ComfyUI mediante carga de nodos LoRA.
- Ejecucion en la plataforma RunningHub, tanto en la nube como via API.
- Compatibilidad con el ecosistema de pesos safetensors para difusion.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision analitica, audio ni modo thinking: no aplica a un modelo de imagen.

## Casos de uso

- Generacion de retratos para contenido editorial: aplicar el LoRA sobre krea2 en ComfyUI para producir retratos de estilo juvenil con coherencia estetica en series de imagenes.
- Edicion de imagen de referencia: usar el pipeline image-text-to-image para transformar una foto base manteniendo la identidad y aplicando el estilo del adaptador.
- Prototipado rapido de personajes: iterar variaciones de un personaje femenino para guiones o storyboards sin reentrenar el modelo base.
- Pruebas de concepto en la nube: ejecutar el LoRA directamente en RunningHub via API para validar resultados antes de integrarlo en un pipeline propio.
- Automatizacion de catalogos visuales: generar variaciones de retrato para pruebas A/B de creatividades publicitarias con un estilo homogeneo.
- Formacion y experimentacion: usar el adaptador como ejemplo de LoRA de bajo rango (218 MiB) para estudiar el efecto del fine-tuning sobre un modelo de difusion en entornos docentes.
- Integracion en flujos ComfyUI existentes: sustituir o combinar con otros LoRAs de retrato para ajustar el estilo final sin cambiar el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende enteramente del modelo base krea2, no disponible. El adaptador en si ocupa 218 MiB y se suma a la VRAM del base.
- GPU recomendadas: no disponible para el base; para difusion de imagen de gama alta se suele requerir entre 8 y 24 GB de VRAM, pero no hay dato confirmado para krea2.
- Cabe en GPU de consumo: no confirmado; probablemente si el base cabe, pero no hay especificacion.
- Opciones de despliegue: ComfyUI (soporte nativo declarado), plataforma RunningHub y su API; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a difusion de imagen en este formato).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rh-krea2-024-2500-lora | LoRA sobre krea2 (imagen) | no disponible (218 MiB) | no aplica | no disponible | Hugging Face, RunningHub |
| LoRAs de retrato en Civitai (p. ej. estilos SDXL) | LoRA sobre SDXL/SD1.5 | cientos de MiB | no aplica | variable por autor | Civitai, Hugging Face |
| Adaptadores oficiales de Flux (p. ej. Flux.1-dev LoRA) | LoRA sobre Flux | variable | no aplica | no comercial (Flux.1-dev) | Hugging Face, BFL |

No se dispone de datos de rendimiento comparativo porque no hay benchmarks publicados ni informacion sobre el modelo base krea2 que permita una comparacion rigurosa.

## Limitaciones y advertencias

- Ausencia total de model card tecnica: no se documentan datos de entrenamiento, hiperparametros ni evaluacion, lo que impide auditar sesgos o calidad.
- Sesgo tematico evidente: el adaptador esta entrenado para un unico tipo de sujeto (mujer joven, estetica concreta), lo que limita su generalidad y puede reforzar estereotipos de genero y edad.
- Riesgo de alucinacion visual: como todo modelo generativo de imagen, puede producir anatomias incorrectas, artefactos en manos y rostros, o incoherencias con el prompt.
- Licencia no disponible: la model card remite a la licencia del proyecto upstream (krea2), que no se especifica; el uso comercial queda en un limbo legal hasta verificar la licencia del modelo base.
- Dependencia del modelo base: el LoRA no funciona de forma autonoma; requiere cargar krea2 con la version y configuracion correctas, no documentadas.
- Idiomas: no se declaran idiomas soportados; los prompts en chino e ingles son la unica referencia.
- Repositorio sin traccion: cero descargas y cero likes en el momento de la consulta, sin senales de validacion por la comunidad.
- Posible contenido sensible: la tematica de retratos de mujeres jovenes exige politicas de uso responsable y verificacion de edad en aplicaciones reales.

## Enlaces

- Hugging Face: https://huggingface.co/RunningHubAI/rh-krea2-024-2500-lora
- Modelo original en RunningHub: https://www.runninghub.ai/model/public/2130338757982298114
- Pagina del autor en RunningHub: https://www.runninghub.ai/user-center/2086779936668495874
- RunningHub International: https://www.runninghub.ai
- RunningHub China: https://www.runninghub.cn
- Documentacion de la API (en): https://www.runninghub.cn/runninghub-api-doc-en/
- Documentacion de la API (cn): https://www.runninghub.cn/runninghub-api-doc-cn/
- Entrenamiento en RunningHub: https://www.runninghub.ai/page-model
