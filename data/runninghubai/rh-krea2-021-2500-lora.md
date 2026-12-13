# RunningHubAI/rh-krea2-021-2500-lora

## Resumen

rh-krea2-021-2500-lora es un adaptador LoRA de edicion de imagen publicado por RunningHubAI, una plataforma de alojamiento y entrenamiento de modelos generativos. El adaptador se ha entrenado sobre el modelo base krea2 y esta orientado a la generacion y edicion de imagenes fotorrealistas de retratos femeninos, segun indica el nombre interno del archivo de pesos (Krea2-美女021-初恋女友-2500). No se trata de un modelo de lenguaje, sino de un modulo de pesos que se carga junto al modelo base dentro de ComfyUI o de la plataforma RunningHub.

El repositorio contiene un unico archivo safetensors de 218 MiB, coherente con el tamano tipico de un LoRA de rango bajo aplicado a un modelo de difusion. La model card no documenta el rango, el numero de pasos de entrenamiento, el dataset ni la configuracion de entrenamiento, por lo que la mayor parte de las especificaciones tecnicas no estan disponibles. El pipeline declarado es image-text-to-image y las etiquetas del repositorio lo clasifican como recurso para ComfyUI.

Su relevancia es limitada fuera del ecosistema RunningHub/ComfyUI: se trata de un adaptador de nicho, con cero descargas en el momento de la consulta y sin licencia explicita publicada, lo que condiciona su uso comercial. Resulta util como ejemplo de la practica habitual en la plataforma de publicar LoRAs de estilizacion y retrato entrenados sobre modelos base de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base krea2; arquitectura del modelo base no disponible |
| Parametros totales | no disponible (pesos del adaptador: 218 MiB en safetensors) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible; el adaptador se distribuye en safetensors, presumiblemente en fp16/bf16 |
| Idiomas soportados | no disponible (los prompts dependen del modelo base; la model card no los declara) |
| Licencia | no disponible; la model card remite a la licencia del proyecto original o del modelo base |
| Formato de pesos | safetensors (archivo unico Krea2-美女021-初恋女友-2500.safetensors) |

## Arquitectura y entrenamiento

Se trata de un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del modelo base krea2 para especializarlo en un estilo o concepto concreto. La model card no especifica el rango del adaptador, las capas objetivo (atencion, MLP o ambos), ni si se ha entrenado con tecnicas adicionales como LoRA con descomposicion, DoRA o entrenamiento de texto inverso. Tampoco se documenta el numero de pasos, la tasa de aprendizaje ni el hardware utilizado.

El unico dato de entrenamiento disponible es que el adaptador se ha afinado a partir de krea2 y que se ha entrenado en la plataforma RunningHub, que ofrece un servicio de entrenamiento de modelos. No hay informacion sobre el dataset (numero de imagenes, resolucion, composicion, uso de captions), sobre el uso de RLHF o preferencias, ni sobre innovaciones tecnicas destacables. El nombre del archivo sugiere un entrenamiento orientado a un unico concepto de retrato femenino, lo que en la practica implica un dataset pequeno y homogeneo.

## Capacidades

- Generacion de imagenes a partir de texto (image-text-to-image) cuando se combina con el modelo base krea2.
- Edicion y estilizacion de imagenes, segun la clasificacion "LoRA (image edit)" de la model card.
- Especializacion en retratos femeninos fotorrealistas, presumiblemente con un sesgo fuerte hacia el concepto concreto del dataset de entrenamiento.
- Integracion con ComfyUI como nodo de carga de LoRA.
- Carga y ejecucion en la plataforma RunningHub y en Hugging Face.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de codigo: no es un modelo de lenguaje.
- Capacidades multilingues: no documentadas; dependen del codificador de texto del modelo base.

## Casos de uso

- Generacion de retratos de estudio: cargando el LoRA en ComfyUI sobre krea2, se pueden producir retratos fotorrealistas con un estilo consistente para pruebas de concepto o moodboards.
- Edicion de imagenes existentes: el adaptador puede aplicarse a flujos de image-to-image para reestilizar fotografias manteniendo la composicion original.
- Prototipado rapido de personajes: util para generar variaciones de un mismo personaje en distintas poses o iluminaciones antes de encargar un trabajo de mayor calidad.
- Pruebas de pipelines de difusion: sirve como caso de prueba para validar la carga de LoRAs, la gestion de pesos y la resolucion de dependencias en ComfyUI.
- Experimentacion con la API de RunningHub: permite probar el flujo de llamada a la API con un adaptador concreto sin necesidad de infraestructura propia.
- Docencia y demostraciones: ejemplo practico de como un LoRA de bajo rango modifica el comportamiento de un modelo base de difusion.
- Generacion de material de referencia para ilustracion: variaciones rapidas que un ilustrador puede usar como base antes de trabajar manualmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador aislado; depende por completo del modelo base krea2, cuyos requisitos no se documentan en la model card. Como referencia general, un LoRA de 218 MiB anade un consumo marginal de VRAM frente al modelo base.
- GPU recomendadas: no disponibles; dependen del modelo base. Para modelos de difusion de imagen de gran tamano suele ser habitual disponer de 12-24 GB de VRAM, pero este dato no se confirma en la informacion proporcionada.
- Compatibilidad con GPU de consumo: probable si el modelo base cabe en la GPU, pero no confirmado.
- Opciones de despliegue: ComfyUI, plataforma RunningHub (web y API) y carga directa desde Hugging Face. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no identifica alternativas comparables ni se dispone de datos de rendimiento que permitan una comparacion rigurosa con otros LoRAs de retrato para krea2 u otros modelos base de difusion.

## Limitaciones y advertencias

- Sesgos conocidos: el adaptador esta entrenado sobre un concepto muy concreto (retratos femeninos), por lo que probablemente generaliza mal fuera de ese dominio y puede reproducir sesgos esteticos y demograficos del dataset.
- Riesgo de sobreajuste: con un unico concepto y un dataset presumiblemente pequeno, es esperable que el LoRA fuerce el estilo incluso cuando el prompt pida otra cosa; conviene ajustar la escala del LoRA.
- Alucinacion visual: como cualquier modelo de difusion, puede generar anatomia incorrecta, manos deformadas, texto ilegible y artefactos en zonas de detalle.
- Licencia: no hay licencia explicita publicada; la model card remite a la licencia del proyecto original o del modelo base. El uso comercial no esta garantizado y requiere verificar la licencia de krea2 y del autor.
- Restricciones de uso: al tratarse de un modelo de retratos, existen riesgos de uso para generar imagenes de personas sin consentimiento; no se documentan salvaguardas.
- Idioma: no se declaran idiomas soportados; los prompts en castellano pueden funcionar peor que en ingles si el codificador de texto del modelo base esta entrenado principalmente en ese idioma.
- Produccion: sin benchmarks, sin licencia clara y con cero descargas, no es un componente recomendable para sistemas en produccion sin una evaluacion previa.
- Metadatos incompletos: no se documentan rango, capas objetivo ni configuracion de entrenamiento, lo que dificulta la reproducibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RunningHubAI/rh-krea2-021-2500-lora
- Proyecto original en RunningHub: https://www.runninghub.ai/model/public/2131627372666683393
- Pagina del autor en RunningHub: https://www.runninghub.ai/user-center/2086779936668495874
- RunningHub International: https://www.runninghub.ai
- RunningHub China: https://www.runninghub.cn
- Documentacion de la API (ingles): https://www.runninghub.cn/runninghub-api-doc-en/
- Documentacion de la API (chino): https://www.runninghub.cn/runninghub-api-doc-cn/
- Entrenamiento en RunningHub: https://www.runninghub.ai/page-model
