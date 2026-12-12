# NotSoCompany/notsosafety-vision-large

## Resumen

NotSoSafety vision large es un clasificador de seguridad de imagenes multi-etiqueta desarrollado por NotSoCompany. Se construye sobre el backbone de vision SigLIP 2 SO400M a resolucion 384 px (google/siglip2-so400m-patch14-384) y anade una cabeza lineal calibrada que puntua cada imagen de forma independiente sobre 28 etiquetas: desnudez explicita y actos sexuales, contenido sexual fronterizo, gore, armas, drogas, simbolos de odio, y el tipo de imagen (foto, dibujo, render 3D, doodle) junto con contexto (arte, desnudo artistico, medico, censurado) y sujeto (furry, menor).

El modelo nace de una necesidad operativa concreta: el bot de Discord NotSoBot necesita distinguir imagenes explicitas de banadores, arte y anatomia tanto en fotografias como en dibujos. Por eso incorpora umbrales de decision separados para fotos y para arte dibujado, ya que el arte requiere un corte mucho mas alto para no generar falsos positivos.

Se trata de un checkpoint publico temprano (v1.0, run s1-v3, 2026-12-08), no de la version final. El autor declara que el entrenamiento continua para cerrar huecos en fotos de web abierta, dibujos explicitos y etiquetas de dano con pocos ejemplos. Es relevante ahora porque ofrece una alternativa Apache 2.0, con exportacion ONNX y pesos safetensors, para pipelines de moderacion de imagenes, aunque con limitaciones documentadas que conviene evaluar antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 vision tower (SO400M, patch14, 384 px) + cabeza lineal de clasificacion multi-etiqueta de 28 salidas |
| Parametros totales | 428.260.216 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen a 384 x 384) |
| Tipos de cuantizacion | no disponible (se distribuyen safetensors y ONNX; no se detallan cuantizaciones en la informacion) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo reutiliza la torre de vision de SigLIP 2 SO400M con parches de 14 px a 384 px de resolucion y le acopla una cabeza lineal que produce 28 probabilidades independientes, una por etiqueta. La calibracion se aplica mediante una temperatura por etiqueta almacenada en config.json, de modo que las salidas son probabilidades calibradas y no logits crudos. El preprocesado convierte a RGB, aplica letterbox a 384 x 384 sobre gris (128, 128, 128) y normaliza con media 0,5 y desviacion tipica 0,5. Para imagenes con relacion de aspecto superior a 2,5:1 se divide en teselas cuadradas solapadas y se conserva la puntuacion maxima por etiqueta, de forma que un panel explicito en una tira larga de comic no se diluye.

Los datos de entrenamiento se documentan en el dataset NotSoCompany/notsosafety-vision-labels-images (v1.0, 493.051 filas; solo etiquetas e IDs de origen, sin imagenes). La informacion disponible no detalla el numero de tokens ni la composicion completa del dataset, ni si hubo RLHF o DPO; al tratarse de un clasificador, el entrenamiento es supervisado multi-etiqueta. El conjunto de validacion empleado para fijar umbrales consta de 315 fotos explicitas y 6.804 fotos seguras, y 4.897 dibujos explicitos y 7.918 dibujos seguros. La innovacion destacable es el esquema de decision dual foto/dibujo con umbrales calibrados por perfil y la estrategia de teselado para imagenes de formato largo.

## Capacidades

- Clasificacion multi-etiqueta de imagenes: 28 probabilidades independientes por imagen, con posibilidad de que varias etiquetas sean altas a la vez.
- Deteccion de desnudez explicita y actos sexuales: etiquetas `nudity/genitalia_male`, `nudity/genitalia_female`, `nudity/anus`, `nudity/breasts`, `sexual/act`, `sexual/semen`, `sexual/extreme_fetish`, `animal/sex_act`.
- Contenido fronterizo: `nudity/buttocks`, `sexual/suggestive`, `sexual/toys`, `animal/genitalia`.
- Otros danos: `violence/gore`, `violence/self_harm`, `violence/assault`, `violence/weapons`, `abuse/drugs`, `hate/symbols`.
- Clasificacion del tipo de imagen: `medium/photo`, `medium/render_3d`, `medium/drawing`, `medium/doodle`.
- Contexto: `context/fine_art`, `context/artistic_nude`, `context/medical`, `context/censored`.
- Sujeto: `subject/furry`, `subject/minor` (senal de enrutamiento a revision, no detector de material de abuso infantil).
- Decision NSFW binaria mediante funcion `classify_nsfw` con perfiles predefinidos (`gate`, `block`, `strict`) y umbrales separados para foto y dibujo.
- Teselado automatico de imagenes de formato largo para no perder paneles explicitos.
- Exportacion ONNX ademas de safetensors, para despliegue en entornos sin PyTorch.
- No soporta tool calling, agentes, generacion de texto ni capacidades multilingues mas alla del ingles en etiquetas.

## Casos de uso

- Moderacion de canales de Discord y comunidades: el modelo puntua cada imagen y la funcion `classify_nsfw` con perfil `block` (1 falso positivo por cada 100) permite bloquear o marcar imagenes explicitas en tiempo real, con umbrales distintos para fotos y dibujos, que es justo el escenario para el que se construyo.
- Filtrado previo en plataformas de contenido generado por usuarios: clasificar subidas antes de publicacion y derivar las fronterizas (`sexual/suggestive`, `nudity/buttocks`) a revision humana, reduciendo la carga manual.
- Deteccion de gore y violencia en foros o redes: usar `violence/gore`, `violence/assault` y `violence/weapons` para ocultar o difuminar contenido sensible segun la politica del sitio.
- Moderacion de arte y comics: el teselado de imagenes largas y el umbral especifico para dibujo permiten revisar tiras de comic y galerias de arte sin que un unico panel explicito pase desapercibido ni que el desnudo artistico dispare falsos positivos.
- Enrutamiento de imagenes medicas o artisticas: las etiquetas `context/medical`, `context/fine_art` y `context/artistic_nude` permiten excluir del bloqueo automatico contenido legitimo que de otro modo se marcaria como desnudez.
- Clasificacion de tipo de imagen en pipelines de datos: `medium/photo`, `medium/render_3d`, `medium/drawing` y `medium/doodle` sirven para etiquetar y separar datasets de imagenes antes de entrenar otros modelos.
- Deteccion de simbolos de odio y drogas en marketplaces o apps sociales: usar `hate/symbols` y `abuse/drugs` como senal de escalado a revision, combinada con otras comprobaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un clasificador de imagenes. La model card si reporta metricas de deteccion sobre el conjunto de validacion propio:

| Perfil | Falsos positivos objetivo | Umbral foto | Umbral dibujo | Fotos explicitas detectadas | Dibujos explicitos detectados |
|---|---|---|---|---|---|
| `gate` | 3 de cada 100 | 0,0714 | 0,8514 | 99,4% | 91,5% |
| `block` | 1 de cada 100 | 0,4646 | 0,9482 | 98,7% | 78,9% |
| `strict` | 1 de cada 1.000 | 0,9790 | 0,9950 | 73,7% | 18,9% |

Medido sobre 315 fotos explicitas y 6.804 fotos seguras, y 4.897 dibujos explicitos y 7.918 dibujos seguros. "Explicito" aqui significa desnudez y actos sexuales; las imagenes sugestivas son fronterizas y no forman parte de esta decision.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 428 millones de parametros; en fp32 ocupa aproximadamente 1,7 GB de pesos, en fp16 unos 0,86 GB, mas el overhead de activaciones y del framework. Cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son validas. Para lotes grandes conviene mayor VRAM.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas de consumo, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: el repositorio incluye un loader propio `notsosafety_vision.py` basado en torch, transformers, safetensors, Pillow y numpy; tambien hay exportacion ONNX para usar con ONNX Runtime. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un clasificador de vision.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NotSoSafety vision large | 428 M | Clasificador multi-etiqueta SigLIP 2 | Imagen 384 x 384, teselado para formato largo | Apache 2.0 | Hugging Face, safetensors y ONNX |
| NotSoSafety vision small | no disponible | Clasificador multi-etiqueta (v0.9-preview) | no disponible | Apache 2.0 (segun repo) | Hugging Face, PyTorch y ONNX |
| google/siglip2-so400m-patch14-384 | 428 M (torre) | Modelo vision-lenguaje SigLIP 2 | Imagen 384 x 384 | Apache 2.0 | Hugging Face |
| NotSoSafety vision nano | no disponible (ConvNeXt-Femto) | Clasificador (en entrenamiento) | no disponible | no disponible | En entrenamiento |

La comparativa con clasificadores de seguridad de terceros no esta disponible en la informacion proporcionada. Frente al SigLIP 2 base, este modelo anade la cabeza calibrada de 28 etiquetas y los umbrales de decision listos para uso, pero pierde la capacidad vision-lenguaje del original.

## Limitaciones y advertencias

- Checkpoint publico temprano (v1.0, run s1-v3): no es la version final; el autor sigue entrenando para cerrar huecos en fotos de web abierta, dibujos explicitos y etiquetas de dano con pocos ejemplos.
- No debe usarse para seguridad infantil: `subject/minor` es solo una senal de enrutamiento a revision, no un detector de material de abuso infantil, y no fue entrenado ni probado como tal.
- No debe ser la unica comprobacion donde un fallo sea costoso: en imagenes fuera del dataset propio pierde una gran parte de lo que los benchmarks publicos consideran sexual.
- No describe personas: no tiene salida para raza, tono de piel, genero ni identidad.
- `violence/self_harm` tenia solo 2 imagenes positivas de validacion; su puntuacion debe considerarse no probada.
- El perfil `strict` reduce mucho la deteccion en dibujos (18,9%), por lo que no es adecuado si se necesita cobertura alta en arte.
- Las etiquetas sugestivas (`sexual/suggestive`, `nudity/buttocks`) no forman parte de la decision NSFW por defecto; hay que gestionarlas segun la politica propia.
- Idiomas: solo ingles en las etiquetas; la clasificacion es visual, pero la documentacion y taxonomia estan en ingles.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar la licencia y avisos del backbone SigLIP 2 incluidos en el repositorio.
- Riesgo de alucinacion no aplica como tal, pero si de falsos positivos y falsos negativos calibrados empiricamente; conviene revalidar umbrales con datos propios antes de produccion.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/NotSoCompany/notsosafety-vision-large
- Dataset de etiquetas: https://huggingface.co/datasets/NotSoCompany/notsosafety-vision-labels-images
- Version small: https://huggingface.co/NotSoCompany/notsosafety-vision-small
- Organizacion NotSoCompany: https://huggingface.co/NotSoCompany
- Modelo base SigLIP 2: https://huggingface.co/google/siglip2-so400m-patch14-384
- Bot NotSoBot: https://notsobot.com
