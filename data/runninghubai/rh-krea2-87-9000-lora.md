# RunningHubAI/rh-krea2-87-9000-lora

## Resumen

rh-krea2-87-9000-lora es un adaptador LoRA de edicion de imagen publicado por RunningHubAI en Hugging Face. Se presenta como un ajuste fino (finetune) sobre el modelo base krea2 y esta pensado para su uso en ComfyUI, en la plataforma RunningHub o directamente desde Hugging Face. El repositorio contiene un unico archivo de pesos en formato safetensors de 224 MiB, lo que es coherente con un adaptador LoRA y no con un modelo completo.

El modelo pertenece a la categoria image-text-to-image, es decir, edicion o generacion de imagenes condicionada por texto (y potencialmente por una imagen de entrada). El nombre interno del archivo, "Krea2-美女87-都市名媛-9000", sugiere un ajuste orientado a un estilo o tematica visual concreta (retrato urbano de estilo "socialite"), aunque la model card no detalla el dataset de entrenamiento ni la metodologia empleada.

La relevancia practica es limitada fuera de su nicho: es un adaptador especializado, sin informacion publica sobre licencia, idiomas, benchmarks ni especificaciones tecnicas del modelo base. Su utilidad principal es permitir a usuarios de ComfyUI aplicar un estilo concreto sobre el modelo krea2 sin reentrenar. Para cualquier evaluacion seria de produccion seria necesario consultar la documentacion del modelo base krea2, que no se incluye en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo base krea2 (arquitectura del base no disponible) |
| Parametros totales | no disponible (adaptador LoRA de 224 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card remite a la licencia del proyecto original o upstream) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio contiene exclusivamente pesos LoRA (Low-Rank Adaptation) en un archivo safetensors de 224 MiB, entrenados como ajuste fino sobre el modelo base krea2. No se especifica en la informacion disponible ni la arquitectura exacta del modelo base (difusion, transformer de difusion u otra), ni el rango del LoRA, ni las capas a las que se aplica.

Tampoco se detallan los datos de entrenamiento: no hay informacion sobre el numero de imagenes, la composicion del dataset, el uso de tecnicas como RLHF/DPO (poco habituales en modelos de imagen), ni hiperparametros de entrenamiento. La model card unicamente indica que el modelo se puede entrenar en RunningHub y enlaza a su plataforma de entrenamiento, sin aportar detalles tecnicos del proceso seguido para este adaptador concreto.

## Capacidades

- Edicion y generacion de imagenes condicionada por texto, dentro del pipeline image-text-to-image.
- Aplicacion de un estilo o tematica visual especifica (retrato urbano de estilo "socialite") sobre el modelo base krea2.
- Integracion en flujos de trabajo de ComfyUI mediante carga del archivo safetensors.
- Ejecucion en la plataforma RunningHub, tanto en su version internacional como en la china.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking, ya que no es un modelo de lenguaje.
- Capacidades multilingues: no disponibles (no aplica como modelo de imagen, aunque el prompt de texto dependera del codificador de texto del base).

## Casos de uso

- Generacion de retratos con estilo "socialite" urbano: el adaptador aplica un estilo visual concreto sobre krea2, util para crear imagenes de personajes con una estetica definida sin reentrenar el modelo base.
- Edicion de imagenes en ComfyUI: al ser un LoRA de edicion, puede integrarse en grafos de ComfyUI para modificar imagenes existentes aplicando el estilo aprendido.
- Prototipado rapido de conceptos visuales: para disenadores que necesiten explorar variaciones de un personaje o ambientacion urbana antes de produccion.
- Pruebas de estilo en pipelines de generacion: util para evaluar como responde krea2 a un ajuste fino concreto antes de invertir en un entrenamiento propio.
- Demostraciones y ejemplos en la plataforma RunningHub: el modelo se puede probar online sin infraestructura local.
- Experimentacion academica o de hobby: como ejemplo de adaptador LoRA de bajo peso (224 MiB) para estudiar el efecto de ajustes finos en modelos de difusion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador por si solo; depende del modelo base krea2, que no se especifica. El adaptador ocupa 224 MiB en disco y anade una sobrecarga minima de memoria al base.
- GPU recomendadas: no disponibles para el base; el adaptador en si no impone requisitos adicionales relevantes.
- Compatibilidad con GPU de consumo: no determinable sin conocer el modelo base. Si krea2 cabe en una GPU de consumo, el LoRA anadira una carga despreciable.
- Opciones de despliegue: ComfyUI (principal), plataforma RunningHub (online), Hugging Face. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de imagen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (LoRA de edicion de imagen sobre krea2) ni datos de rendimiento que permitan establecer una comparacion rigurosa.

## Limitaciones y advertencias

- Licencia no disponible: la model card remite a la licencia del proyecto original o upstream, por lo que el uso comercial no esta claro y requiere consultar la licencia de krea2 y de RunningHub.
- Ausencia total de documentacion tecnica: no hay informacion sobre dataset, hiperparametros, rango del LoRA ni capas afectadas, lo que dificulta evaluar su calidad o reproducibilidad.
- Especializacion estrecha: el adaptador esta orientado a un estilo y tematica concretos ("美女87-都市名媛-9000"), por lo que su utilidad fuera de ese nicho es limitada.
- Riesgo de sesgos: al tratarse de un ajuste fino sobre un estilo de retrato concreto, puede heredar y amplificar sesgos de representacion del modelo base y del dataset de entrenamiento (no documentado).
- Dependencia del modelo base: su comportamiento y calidad dependen completamente de krea2, cuyas especificaciones no se incluyen.
- Sin datos de benchmarks ni evaluaciones: no es posible verificar su rendimiento frente a alternativas.
- Riesgo de alucinacion visual: como todo modelo generativo de imagen, puede producir artefactos o resultados inconsistentes con el prompt, especialmente en manos y detalles finos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/RunningHubAI/rh-krea2-87-9000-lora
- Modelo original en RunningHub: https://www.runninghub.cn/model/public/2097564210724171777
- Pagina del autor: https://www.runninghub.cn/user-center/1989901688414875650
- RunningHub International: https://www.runninghub.ai
- RunningHub China: https://www.runninghub.cn
- Documentacion API (EN): https://www.runninghub.cn/runninghub-api-doc-en/
- Documentacion API (CN): https://www.runninghub.cn/runninghub-api-doc-cn/
- Entrenamiento en RunningHub: https://www.runninghub.ai/page-model
