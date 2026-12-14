# s3lcukk/selcuk

## Resumen

`s3lcukk/selcuk` es un adaptador LoRA de tipo DreamBooth para el modelo de generacion de imagenes Krea 2, entrenado sobre Krea 2 RAW y publicado por el usuario s3lcukk. Su proposito es ensenar al modelo base un concepto visual concreto (un sujeto identificado por el token `selcuk`) sin necesidad de reentrenar los pesos completos, lo que permite generar imagenes fieles a ese concepto en distintos escenarios y encuadres.

El adaptador se distribuye en formato diffusers y se carga sobre el pipeline `Krea2Pipeline` del modelo Krea 2 Turbo. Segun la model card, las muestras publicadas se generaron con Turbo en 8 pasos de inferencia y `guidance_scale=0.0`, lo que indica que el LoRA esta pensado para funcionar en el regimen de inferencia rapida del modelo base.

Es relevante ahora porque ilustra el flujo habitual de personalizacion ligera de modelos text-to-image: un adaptador pequeno (repo de 0,8 GB) que se superpone a un modelo base grande y permite reutilizar toda la capacidad generativa del original con un coste de entrenamiento y almacenamiento muy reducido. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre modelo de difusion text-to-image Krea 2; libreria diffusers |
| Parametros totales | no disponible (tamano del repo: 0,8 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image) |
| Tipos de cuantizacion | no disponible; la model card usa `torch_dtype=torch.bfloat16` en el pipeline |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos) |
| Licencia | apache-2.0 |
| Formato de pesos | pesos LoRA compatibles con diffusers (`load_lora_weights`) |
| Modelo base | krea/Krea-2-Raw (entrenamiento); inferencia de ejemplo sobre krea/Krea-2-Turbo |
| Token de activacion | `selcuk` |
| Pasos de inferencia de ejemplo | 8 (`guidance_scale=0.0`) |
| Tamano del repo | 0,8 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El artefacto es un LoRA de DreamBooth, es decir, un conjunto de matrices de bajo rango insertadas en las capas del modelo de difusion Krea 2 que modulan la generacion para reproducir un concepto visual especifico. El entrenamiento se realizo sobre Krea 2 RAW, la variante no destilada del modelo base, y las muestras de la model card se generaron aplicando el adaptador sobre Krea 2 Turbo con 8 pasos.

No se dispone de informacion sobre el numero de imagenes del dataset de entrenamiento, el numero de pasos, la tasa de aprendizaje, el rango del LoRA ni la composicion del dataset. Tampoco se documenta si hubo regularizacion, tecnicas de preservacion de conocimiento previo o ajuste de hiperparametros. La unica innovacion tecnica documentada es el propio mecanismo LoRA: permite especializar el modelo base sin modificar sus pesos y con un artefacto de 0,8 GB.

## Capacidades

- Generacion de imagenes text-to-image condicionada por el token `selcuk`, que activa el concepto aprendido.
- Personalizacion de un sujeto concreto en distintos escenarios: la model card muestra ejemplos en interior sobre una mesa de madera, en exterior sobre hierba y en primer plano sobre fondo liso.
- Composicion con el modelo base Krea 2 Turbo para inferencia rapida (8 pasos, `guidance_scale=0.0`).
- Integracion directa con la libreria diffusers mediante `load_lora_weights`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada, audio ni modo thinking: es un modelo puramente generativo de imagenes.
- Capacidades multilingues: no disponibles; los prompts de ejemplo estan en ingles.

## Casos de uso

- Generacion de retratos personalizados de un sujeto concreto: el token `selcuk` permite producir imagenes del concepto en interiores, exteriores o fondos neutros, util para avatares y material de marca personal.
- Creacion de material grafico para redes sociales: con 8 pasos en Turbo se pueden generar variaciones rapidas de un mismo sujeto manteniendo consistencia visual entre publicaciones.
- Prototipado de storyboards o ilustraciones con un personaje recurrente: el LoRA fija la identidad del sujeto mientras el prompt controla escena, iluminacion y encuadre.
- Pruebas de concepto de personalizacion de modelos de difusion: sirve como ejemplo reproducible de un flujo DreamBooth-LoRA sobre Krea 2 para equipos que quieran evaluar la tecnica.
- Generacion de imagenes de catalogo o mockups con un sujeto fijo: por ejemplo, un producto o personaje presentado sobre mesa de madera o fondo liso, cambiando solo el prompt.
- Integracion en pipelines de generacion por lotes con diffusers: el adaptador se carga una vez y se reutiliza para multiples prompts, lo que simplifica la automatizacion en scripts de Python.
- Experimentacion docente o de investigacion sobre adaptadores de bajo rango: el tamano reducido del repo (0,8 GB) facilita su inspeccion y comparacion con otros LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye tres imagenes de muestra generadas con Krea 2 Turbo en 8 pasos, sin metricas cuantitativas (FID, CLIP score, similitud de sujeto, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base Krea 2 Turbo cargado en `bfloat16` y del pipeline `Krea2Pipeline`. El adaptador LoRA en si anade una sobrecarga minima sobre el modelo base.
- GPU recomendadas: no disponibles en la informacion proporcionada; el ejemplo de la model card usa `torch_dtype=torch.bfloat16` y `.to("cuda")`, lo que sugiere GPU con soporte bfloat16 (Ampere o superior).
- Cabe en GPU de consumo: no confirmado; al ser un LoRA sobre un modelo de difusion grande, la viabilidad en GPU consumer dependera del modelo base y de las tecnicas de ahorro de memoria aplicadas (no documentadas).
- Opciones de despliegue: diffusers con `Krea2Pipeline` y `load_lora_weights`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion).
- Latencia y throughput: no disponibles; la model card indica 8 pasos de inferencia con `guidance_scale=0.0` sobre Krea 2 Turbo, sin tiempos medidos.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa cuantitativa con otros LoRA o modelos de personalizacion. A continuacion se indican alternativas de la misma categoria (adaptadores LoRA de personalizacion sobre modelos text-to-image) con la informacion disponible:

| Modelo | Tipo | Modelo base | Licencia | Datos comparativos |
|---|---|---|---|---|
| s3lcukk/selcuk | LoRA DreamBooth | krea/Krea-2-Raw | apache-2.0 | 0,8 GB, 0 descargas, sin benchmarks |
| Otros LoRA de Krea 2 | LoRA | krea/Krea-2-Raw | variable | no disponible |
| LoRA de personalizacion sobre SDXL / Flux | LoRA DreamBooth | SDXL / Flux | variable | no disponible en esta busqueda |

No se han encontrado en la informacion proporcionada resultados de rendimiento ni especificaciones de modelos comparables que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al ser un LoRA entrenado sobre un sujeto concreto, puede heredar los sesgos del modelo base Krea 2 y del dataset de entrenamiento del adaptador.
- Riesgo de alucinacion visual: como todo modelo generativo de imagenes, puede producir detalles inconsistentes del sujeto fuera de los encuadres vistos en entrenamiento; no se documenta la fidelidad fuera de los tres ejemplos publicados.
- Limitaciones de contexto o idioma: no hay informacion sobre el numero de imagenes de entrenamiento ni sobre el rango de prompts soportados; los ejemplos estan en ingles y no se confirma el comportamiento con prompts en castellano.
- Restricciones de licencia: el adaptador declara Apache 2.0, pero el uso comercial depende tambien de la licencia del modelo base krea/Krea-2-Raw y de krea/Krea-2-Turbo, que no se detalla en la informacion proporcionada; conviene verificarla antes de un uso en produccion.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el mismo dia, por lo que no hay evidencia de uso comunitario ni de validacion externa; no se documentan hiperparametros de entrenamiento ni evaluaciones cuantitativas.
- El token `selcuk` es obligatorio para activar el concepto; sin el, el LoRA puede no tener efecto o introducir artefactos.
- La inferencia de ejemplo usa `guidance_scale=0.0` sobre Krea 2 Turbo; no se documenta el comportamiento con otros valores de guidance ni con Krea 2 RAW en inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/s3lcukk/selcuk
- Modelo base (entrenamiento): https://huggingface.co/krea/Krea-2-Raw
- Modelo base (inferencia de ejemplo): https://huggingface.co/krea/Krea-2-Turbo
- Libreria diffusers: https://github.com/huggingface/diffusers
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
