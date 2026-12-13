# RunningHubAI/rh-wan21-causvid-bidirect2-t2v-1-3b-lora-rank32-lora

## Resumen

`rh-wan21-causvid-bidirect2-t2v-1-3b-lora-rank32-lora` es un adaptador LoRA de rango 32 publicado por RunningHubAI, derivado del modelo de generacion de video texto-a-video Wan 2.1 en su variante de 1.300 millones de parametros. El nombre del archivo (`Wan21_CausVid_bidirect2_T2V_1_3B_lora_rank32.safetensors`) indica que se trata de un ajuste fino orientado a la destilacion de pasos de difusion segun el esquema CausVid, aplicado sobre la variante bidireccional del modelo base. El repositorio contiene unicamente los pesos del adaptador (87 MiB), no el modelo completo.

El adaptador se distribuye en formato safetensors y esta pensado para cargarse en ComfyUI o en la plataforma RunningHub, donde el autor mantiene el flujo de trabajo original. No se trata de un modelo autonomo: requiere el checkpoint base Wan 2.1 T2V 1.3B para funcionar, y su utilidad practica es reducir el numero de pasos de muestreo necesarios para generar video, acelerando la inferencia sin reentrenar el modelo completo.

La relevancia de este tipo de LoRA radica en que la generacion de video con modelos de difusion es computacionalmente costosa; los adaptadores de destilacion como CausVid permiten pasar de decenas de pasos a un numero reducido, lo que hace viable la generacion de video en GPUs de consumo. No obstante, la informacion publicada por el autor es minima y no incluye detalles de entrenamiento, benchmarks ni licencia explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion texto-a-video Wan 2.1 T2V 1.3B |
| Parametros totales | no disponible (el adaptador ocupa 87 MiB; el modelo base tiene 1.300 millones de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de video, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base Wan 2.1 soporta prompts en ingles y chino) |
| Licencia | no disponible (la model card remite a la licencia del proyecto original) |
| Formato de pesos | safetensors |
| Rango LoRA | 32 |
| Tamano del repositorio | 0,1 GB |
| Modelo base | Wan 2.1 T2V 1.3B (variante bidireccional) |
| Plataformas compatibles | ComfyUI, RunningHub, Hugging Face |

## Arquitectura y entrenamiento

El adaptador es una LoRA de rango 32 aplicada sobre Wan 2.1, un modelo de difusion para generacion de video texto-a-video. La variante base citada es la de 1.300 millones de parametros en su configuracion bidireccional (`bidirect2`), lo que implica atencion completa sobre la secuencia temporal en lugar de una atencion causal estricta. El sufijo `CausVid` hace referencia a la tecnica de destilacion de pasos de difusion (consistencia de trayectoria) que permite reducir drasticamente el numero de pasos de muestreo necesarios para producir video.

No se ha publicado informacion sobre el dataset de entrenamiento, el numero de pasos de destilacion, la composicion de los datos ni si se emplearon tecnicas de RLHF o DPO (no aplicables en este contexto de difusion). Tampoco se detalla la configuracion exacta de la LoRA (modulos objetivo, alpha, dropout). El unico dato tecnico confirmado es el rango 32 y el tamano del archivo de pesos (87 MiB), coherente con un adaptador de ese rango sobre un modelo de 1.3B.

## Capacidades

- Generacion de video texto-a-video a partir de prompts descriptivos, heredada del modelo base Wan 2.1 T2V.
- Aceleracion del muestreo mediante destilacion CausVid, reduciendo el numero de pasos necesarios para generar un clip.
- Integracion en flujos de trabajo de ComfyUI mediante nodos de carga de LoRA.
- Compatibilidad con la plataforma RunningHub y su API para ejecucion en la nube.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No se documentan capacidades multilingues especificas del adaptador; depende del modelo base.
- No se documentan modos especiales (thinking, vision adicional, audio) mas alla de la generacion de video.

## Casos de uso

- Prototipado rapido de video generativo: al reducir los pasos de muestreo, el adaptador permite iterar sobre prompts y estilos en minutos en lugar de horas, adecuado para equipos que exploran conceptos visuales.
- Generacion de clips para redes sociales: con el modelo base Wan 2.1 T2V 1.3B y esta LoRA se pueden producir clips cortos en GPUs de consumo, utiles para contenido de marketing o previsualizaciones.
- Integracion en pipelines de ComfyUI: el adaptador se carga como nodo LoRA dentro de un grafo existente, lo que facilita incorporarlo a flujos de postproduccion automatizados.
- Ejecucion en la nube via RunningHub API: equipos sin GPU local pueden invocar el modelo a traves de la API del autor, integrandolo en aplicaciones web o servicios backend.
- Investigacion en destilacion de difusion: sirve como referencia practica de como una LoRA de rango 32 modifica el comportamiento de muestreo de un modelo de video, util para estudiar tecnicas CausVid.
- Generacion de video en entornos con VRAM limitada: al mantener el modelo base en 1.3B y anadir solo 87 MiB de adaptador, es viable en GPUs de gama media frente a alternativas de mayor tamano.
- Creacion de variaciones estilisticas: combinado con otras LoRA sobre el mismo base, permite explorar estilos visuales sin reentrenar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad de video (FVD, CLIP score), latencia ni comparaciones cuantitativas con otras LoRA o modelos base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base Wan 2.1 T2V 1.3B requiere tipicamente entre 8 y 16 GB de VRAM en funcion de la resolucion y la cuantizacion, pero este dato no lo confirma el autor.
- GPU recomendadas: no especificadas por el autor; por el tamano del modelo base (1.3B), cabria esperar viabilidad en RTX 3060 12 GB, RTX 4070, RTX 4090 y GPUs de datacenter (A100, H100) para mayor throughput.
- Compatibilidad con GPU de consumo: probable segun el tamano del base, pero no confirmada en la model card.
- Opciones de despliegue: ComfyUI (principal), RunningHub (plataforma del autor) y su API. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusion de video en la mayoria de casos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto / duracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rh-wan21-causvid-bidirect2-t2v-1-3b-lora-rank32-lora | LoRA rango 32 sobre base 1.3B | Adaptador de difusion video | no disponible | no disponible | Hugging Face, RunningHub |
| Wan 2.1 T2V 1.3B (base) | 1.300 M | Difusion video T2V | no disponible | no disponible en esta ficha | Hugging Face (Kijai/WanVideo_comfy) |
| Otras LoRA CausVid para Wan | no disponible | Adaptador de difusion video | no disponible | no disponible | Hugging Face |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas de la misma categoria. La comparacion se limita a aspectos estructurales.

## Limitaciones y advertencias

- La model card es extremadamente escueta: no especifica licencia, dataset de entrenamiento, hiperparametros ni limitaciones conocidas.
- Al ser un adaptador, no funciona de forma autonoma; requiere el checkpoint base Wan 2.1 T2V 1.3B y la configuracion correcta en ComfyUI.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar contenido incoherente o artefactos, especialmente con prompts ambiguos.
- Sesgos: no documentados, pero heredados del dataset de entrenamiento del modelo base Wan 2.1, sobre el que no se aporta informacion.
- Restricciones de licencia para uso comercial: no disponibles; la model card remite a la licencia del proyecto original, que debe consultarse por separado.
- Idiomas: no se documenta soporte multilingue del adaptador; depende del tokenizador del modelo base.
- Numero de descargas y likes cero en el momento de la consulta, lo que indica escasa validacion por parte de la comunidad.
- Fecha de creacion del repositorio futura (2026-12-13) segun los metadatos, lo que sugiere posible error en los mismos o publicacion programada; conviene verificar la integridad del repositorio antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/RunningHubAI/rh-wan21-causvid-bidirect2-t2v-1-3b-lora-rank32-lora
- Modelo original en RunningHub: https://www.runninghub.cn/model/public/1924659802377474049
- Pagina del autor: https://www.runninghub.cn/user-center/1819214514410942465
- RunningHub International: https://www.runninghub.ai
- RunningHub China: https://www.runninghub.cn
- Documentacion API (EN): https://www.runninghub.cn/runninghub-api-doc-en/
- Documentacion API (CN): https://www.runninghub.cn/runninghub-api-doc-cn/
- Pesos base WanVideo (Kijai): https://huggingface.co/Kijai/WanVideo_comfy/tree/main
- Entrenamiento en RunningHub: https://www.runninghub.ai/page-model
