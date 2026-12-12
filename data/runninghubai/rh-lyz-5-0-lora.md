# RunningHubAI/rh-lyz-5.0-lora

## Resumen

rh-lyz-5.0-lora es un adaptador LoRA para edición de imágenes (pipeline image-text-to-image) publicado por RunningHubAI en nombre del autor mamei tang. No es un modelo base, sino un conjunto de pesos de ajuste fino (164 MiB en formato safetensors) que se carga sobre un modelo subyacente identificado en la model card como "krea2", presumiblemente la familia Krea de generación de imágenes. Su función es introducir un estilo o concepto concreto activado mediante la palabra de disparo "lyz", entrenado con 2800 pasos.

El modelo está pensado para su uso dentro de ComfyUI y de la plataforma RunningHub, que ofrece tanto ejecución en la nube como API. La relevancia es limitada: se trata de un LoRA de nicho, con cero descargas en el momento de la consulta y sin documentación técnica sobre arquitectura, dataset o evaluación. No hay información pública sobre licencia, idiomas ni benchmarks.

Dado que la información disponible es mínima, esta ficha documenta lo que la model card declara explícitamente y marca como "no disponible" todo aquello que el autor no especifica. No debe confundirse con un modelo de lenguaje: es un adaptador de difusión para imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión krea2; no se detalla la arquitectura del modelo base |
| Parametros totales | no disponible (pesos LoRA de 164 MiB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (los prompts dependen del modelo base) |
| Licencia | no disponible; la model card remite a la licencia del proyecto original o upstream |
| Formato de pesos | safetensors (`lyz_krea2_v5.safetensors`) |

## Arquitectura y entrenamiento

La model card indica que es un LoRA de edición de imágenes ajustado a partir de "krea2" y entrenado durante 2800 pasos. No se especifica el rango del LoRA, las capas objetivo, el tamaño del dataset, la composición de las imágenes de entrenamiento ni si se emplearon técnicas como regularización o captions automáticos. Tampoco se detalla el optimizador, la tasa de aprendizaje ni el hardware utilizado.

La única innovación documentada es el flujo de entrenamiento en la propia plataforma RunningHub, que permite entrenar modelos sin infraestructura local. No hay información sobre decodificación, atención u otras técnicas internas, dado que el adaptador hereda el comportamiento del modelo base.

## Capacidades

- Edición de imágenes guiada por texto sobre el modelo base krea2, con la palabra de disparo "lyz" para activar el concepto o estilo aprendido.
- Integración nativa con ComfyUI mediante el nodo de carga de LoRA.
- Ejecución en la nube a través de RunningHub y su API.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión analítica, tool calling ni agentes.
- No se documentan capacidades multilingües específicas; la calidad de los prompts depende del codificador de texto del modelo base.
- No se documentan modos especiales (thinking, audio, vídeo).

## Casos de uso

- Edición de imágenes con estilo consistente: cargar el LoRA en ComfyUI y usar el token "lyz" para aplicar el estilo aprendido a imágenes de entrada, aprovechando el pipeline image-text-to-image.
- Prototipado rápido de variaciones visuales: iterar sobre un concepto concreto sin reentrenar, gracias al bajo peso del adaptador (164 MiB) y a su carga ligera.
- Producción de assets para marketing: generar variantes de una imagen base manteniendo una estética coherente mediante el trigger word.
- Automatización vía API: integrar el LoRA en un flujo de RunningHub para generar imágenes bajo demanda desde una aplicación externa.
- Experimentación en investigación de difusión: estudiar cómo un LoRA de 2800 pasos modifica el comportamiento de krea2 en tareas de edición.
- Flujos de trabajo en equipo dentro de ComfyUI: compartir el adaptador como componente reutilizable en pipelines de generación de imágenes ya existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el LoRA de forma aislada; depende del modelo base krea2 y de la resolución de generación.
- GPU recomendadas: no disponibles; el modelo está pensado para ejecutarse en RunningHub (infraestructura en la nube) o localmente con ComfyUI.
- Cabe en GPU consumer: probablemente sí, dado el tamaño reducido del adaptador (164 MiB), pero el requisito real lo marca el modelo base, cuyo tamaño no se especifica.
- Opciones de despliegue: ComfyUI, plataforma RunningHub y su API. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros LoRA comparables ni datos de rendimiento que permitan una comparación rigurosa. Como referencia cualitativa, otros adaptadores LoRA para edición de imágenes en ComfyUI (por ejemplo, los publicados en Civitai o en el propio ecosistema RunningHub) comparten el mismo enfoque de bajo rango, pero no se dispone de cifras verificables para contrastar.

## Limitaciones y advertencias

- Información muy escasa: la model card no detalla dataset, licencia, idiomas ni evaluación, lo que dificulta su uso en producción con garantías.
- Licencia no disponible: la card remite a la licencia del proyecto original o upstream, por lo que el uso comercial queda condicionado a verificar la licencia de krea2.
- Dependencia del modelo base: el comportamiento y la calidad final dependen enteramente de krea2; el LoRA no es autónomo.
- Riesgo de sobreajuste o sesgos: al ser un ajuste de 2800 pasos sobre un concepto concreto ("lyz"), puede reproducir sesgos del dataset de entrenamiento, no documentado.
- Sin benchmarks ni métricas de fidelidad: no hay forma objetiva de evaluar su rendimiento frente a alternativas.
- Cero descargas y un solo like en el momento de la consulta: ecosistema de validación prácticamente nulo.
- No apto para tareas de texto, razonamiento o agentes: es exclusivamente un adaptador de imagen.

## Enlaces

- Hugging Face: https://huggingface.co/RunningHubAI/rh-lyz-5.0-lora
- Modelo original en RunningHub: https://www.runninghub.ai/model/public/2131493898362028034
- Página del autor: https://www.runninghub.ai/user-center/2084979883150749697
- RunningHub International: https://www.runninghub.ai
- RunningHub China: https://www.runninghub.cn
- Documentación API (EN): https://www.runninghub.cn/runninghub-api-doc-en/
- Documentación API (CN): https://www.runninghub.cn/runninghub-api-doc-cn/
- Entrenamiento en RunningHub: https://www.runninghub.ai/page-model
