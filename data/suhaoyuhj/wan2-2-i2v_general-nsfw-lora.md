# suhaoyuhj/Wan2.2-I2V_General-NSFW-LoRA

## Resumen

Wan2.2-I2V_General-NSFW-LoRA es un adaptador LoRA de difusion disenado para el modelo base Wan-AI/Wan2.2-I2V-A14B, un modelo de generacion de video imagen-a-video de la familia Wan 2.2. Lo publica el usuario suhaoyuhj en Hugging Face como espejo de un modelo alojado en Civitai, y su proposito declarado es anadir capacidad de generacion de contenido para adultos (NSFW) sobre el modelo base.

El adaptador se distribuye en formato diffusers con un peso de repositorio de 1,2 GB, lo que es coherente con un LoRA de rango completo o de rango relativamente alto sobre un transformer de gran tamano. Se entrena sobre siete conjuntos de datos etiquetados en la model card, todos ellos de tematica explicita, y utiliza la palabra de activacion `nsfwsks`.

Su relevancia practica es limitada pero concreta: sirve para investigadores y desarrolladores que trabajan en generacion de video con modelos abiertos y necesitan evaluar como se comporta un LoRA especializado sobre Wan 2.2 I2V, o para quienes documentan el ecosistema de adaptadores comunitarios. La licencia MIT y la disponibilidad abierta de pesos permiten su estudio, aunque el propio repositorio lleva la marca `not-for-all-audiences`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer de difusion Wan2.2-I2V-A14B |
| Parametros totales | no disponible (repositorio de 1,2 GB en safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | diffusers (safetensors) |

## Arquitectura y entrenamiento

El adaptador es un LoRA que se acopla al modelo base Wan-AI/Wan2.2-I2V-A14B. Wan 2.2 I2V-A14B es un modelo de difusion para generacion de video a partir de una imagen de referencia, con una arquitectura de transformer de difusion de aproximadamente 14.000 millones de parametros. El LoRA no modifica la arquitectura del modelo base, sino que inyecta matrices de bajo rango en las capas de atencion y proyeccion para especializar el comportamiento generativo hacia el dominio NSFW.

Los datos de entrenamiento declarados en la model card son siete conjuntos de datos de Hugging Face de tematica explicita: `vBogdan/blowjob_dataset`, `d14945921/wan_blowjob-dataset`, `d14945921/blowjob`, `Deenchik/blowjob_1`, `Amberamberamber/LoraNsfwRedLSP_extracted_lora_full_rank`, `yesidobyte/nsfw1024` e `Intuit-GenSRF/sexting-nsfw-adultconten`. No se documenta el numero de pasos de entrenamiento, la tasa de aprendizaje, el rango del LoRA ni si se aplico algun proceso de destilacion o regularizacion. La model card indica que se trata de un espejo de un modelo publicado en Civitai y que existe una version nueva en el repositorio `lopi999/Wan2.2-I2V_General-NSFW-LoRA`.

## Capacidades

- Generacion de video imagen-a-video: el modelo base Wan2.2-I2V-A14B produce clips de video a partir de una imagen de entrada, y este LoRA especializa esa salida hacia contenido explicito.
- Activacion mediante palabra clave: la model card especifica `nsfwsks` como unico trigger word documentado.
- Generacion de imagenes fijas: la pipeline declarada en los metadatos es `text-to-image`, aunque el modelo base es imagen-a-video.
- Carga con la libreria diffusers: los pesos estan en formato diffusers y se pueden integrar en pipelines de la libreria.
- Soporte multilingue: solo ingles (`en`); no se declaran otros idiomas.
- Capacidades de tool calling, agentes o razonamiento multi-paso: no aplica, es un modelo generativo de difusion, no un modelo de lenguaje.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Estudio de adaptadores LoRA sobre modelos de difusion de video: el repositorio permite analizar como un LoRA de rango completo (o casi) afecta a la distribucion generativa de Wan 2.2 I2V, midiendo deriva de estilo y coherencia temporal.
- Evaluacion de seguridad y filtrado de contenido: investigadores que desarrollan clasificadores o modulos de moderacion pueden usar este adaptador para generar muestras positivas de contenido explicito y entrenar detectores sobre ellas.
- Comparativa de ecosistema de adaptadores comunitarios: frente a otros LoRA publicados para Wan 2.2, este ejemplo permite documentar el estado del arte en adaptadores especializados publicados por la comunidad.
- Reproduccion de resultados: la model card enlaza datasets concretos, lo que facilita reproducir el pipeline de entrenamiento y medir la contribucion de cada conjunto de datos.
- Integracion en pipelines de diffusers: al cargarse como LoRA en diffusers, puede incorporarse a un pipeline de inferencia local para pruebas automatizadas de generacion de video con imagen de entrada.
- Analisis de licencias y cumplimiento: con licencia MIT y marca `not-for-all-audiences`, el modelo sirve como caso de estudio para equipos juridicos que evalúan como conciliar licencias de codigo abierto con politicas de contenido para adultos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, el modelo base Wan 2.2 I2V-A14B con 14.000 millones de parametros requiere cargar el transformer completo, lo que habitualmente implica decenas de gigabytes de VRAM en precision bf16; el LoRA anade 1,2 GB adicionales.
- GPU recomendadas: no disponible en la informacion proporcionada. El modelo base, por su tamano, no es viable en GPUs de consumo de gama media; se necesitarian GPUs de centro de datos o GPUs de consumo de gama alta con offloading.
- Si cabe en consumer GPU: no disponible de forma explicita. El repositorio pesa 1,2 GB, pero la inferencia requiere el modelo base, por lo que no cabe en la mayoria de consumer GPU sin tecnicas de offloading y cuantizacion.
- Opciones de despliegue: diffusers (formato declarado en la libreria). No se documentan soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de difusion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-I2V_General-NSFW-LoRA (este) | LoRA sobre Wan2.2-I2V-A14B | no disponible (1,2 GB) | no disponible | MIT | Hugging Face y Civitai |
| Wan-AI/Wan2.2-I2V-A14B | Modelo base I2V | ~14.000 M | no disponible | no disponible en la informacion | Hugging Face |
| lopi999/Wan2.2-I2V_General-NSFW-LoRA | Version nueva del mismo LoRA | no disponible | no disponible | no disponible | Hugging Face (enlazado en la model card) |

No se proporcionan datos de rendimiento de ninguno de los tres, por lo que la comparativa se limita a disponibilidad, licencia y tamano de repositorio.

## Limitaciones y advertencias

- Contenido para adultos: el repositorio lleva la marca `not-for-all-audiences` y los datasets de entrenamiento son de tematica explicita; su uso puede infringir politicas de plataformas y legislaciones locales.
- Sesgos conocidos: los datasets de entrenamiento son pequenos, tematicos y en ingles, por lo que el adaptador probablemente refleje sesgos de esos conjuntos; no se documenta ningun analisis de sesgo.
- Riesgo de alucinacion: al ser un modelo de difusion, el riesgo se traduce en artefactos visuales e incoherencias temporales en el video, no en alucinacion textual.
- Limitaciones de idioma y contexto: solo se declara ingles; no se documenta la ventana de contexto ni la resolucion o duracion maxima de los clips generados.
- Restricciones de licencia: licencia MIT para el adaptador, pero el uso comercial podria estar restringido por las licencias y politicas del modelo base Wan-AI/Wan2.2-I2V-A14B, no disponibles en la informacion proporcionada.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, no hay documentacion de hiperparametros de entrenamiento y la model card remite a una version nueva (`lopi999/...`), lo que sugiere que este repositorio es un espejo y no la fuente principal.

## Enlaces

- Hugging Face: https://huggingface.co/suhaoyuhj/Wan2.2-I2V_General-NSFW-LoRA
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Version nueva: https://huggingface.co/lopi999/Wan2.2-I2V_General-NSFW-LoRA
- Fuente original en Civitai: https://civitai.com/models/1307155
- Datasets de entrenamiento:
  - https://huggingface.co/datasets/vBogdan/blowjob_dataset
  - https://huggingface.co/datasets/d14945921/wan_blowjob-dataset
  - https://huggingface.co/datasets/d14945921/blowjob
  - https://huggingface.co/datasets/Deenchik/blowjob_1
  - https://huggingface.co/datasets/Amberamberamber/LoraNsfwRedLSP_extracted_lora_full_rank
  - https://huggingface.co/datasets/yesidobyte/nsfw1024
  - https://huggingface.co/datasets/Intuit-GenSRF/sexting-nsfw-adultconten
