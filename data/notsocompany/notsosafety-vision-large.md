# NotSoCompany/notsosafety-vision-large

## Resumen

NotSoSafety vision large es un clasificador de seguridad de imagenes desarrollado por NotSoCompany, el equipo detras del bot de Discord NotSoBot. Se trata de un fine-tuning del backbone SigLIP 2 SO400M a 384 pixeles de resolucion, al que se le anade una cabeza lineal calibrada que produce 28 puntuaciones independientes por imagen. El modelo resuelve un problema concreto: distinguir contenido explicito de imagenes seguras que se le parecen mucho (trajes de bano, arte, anatomia medica), tanto en fotografias como en dibujos, algo que los clasificadores NSFW genericos suelen fallar.

La relevancia actual del modelo esta en su enfoque multi-etiqueta y en la separacion explicita entre fotografia y arte dibujado a la hora de aplicar umbrales. En lugar de devolver un unico booleano NSFW, entrega probabilidades calibradas por etiqueta (nudidad, actos sexuales, gore, armas, drogas, simbolos de odio, tipo de medio y contexto) y tres perfiles de umbral preconfigurados (`gate`, `block`, `strict`) ajustados a distintas tasas de falsos positivos. Con 428 millones de parametros y licencia Apache 2.0, es un componente de moderacion que puede desplegarse en infraestructura propia.

El modelo se publico el 9 de diciembre de 2026 (run de entrenamiento `s1-v3`) y esta pensado como una pieza de triaje: ordena o marca imagenes para revision humana o para reglas automaticas, no como un detector definitivo. El propio autor advierte que no debe usarse como unica comprobacion cuando un fallo tiene coste alto, ni para seguridad infantil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 vision tower (SO400M, patch 14, 384 px) + cabeza lineal de clasificacion multi-etiqueta de 28 salidas |
| Parametros totales | 428.260.216 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imagen; entrada 384 x 384 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | en (etiquetas y documentacion en ingles; el modelo clasifica imagenes, no texto) |
| Licencia | Apache 2.0 (pesos y codigo; el backbone SigLIP 2 tambien es Apache 2.0) |
| Formato de pesos | safetensors (`model.safetensors`), mas `config.json`, `thresholds.json` y loader `notsosafety_vision.py` |

## Arquitectura y entrenamiento

El modelo reutiliza el vision tower de SigLIP 2 SO400M con parches de 14 pixeles y resolucion de entrada 384 x 384, y sustituye la cabeza original por una cabeza lineal que emite 28 logits, uno por etiqueta. Cada etiqueta tiene su propia temperatura almacenada en `config.json`, de modo que las salidas son probabilidades calibradas y no puntuaciones sin normalizar. El preprocesado convierte a RGB, aplica letterbox a 384 x 384 sobre gris (128, 128, 128) y normaliza con media 0,5 y desviacion tipica 0,5. Para imagenes con relacion de aspecto superior a 2,5:1, el pipeline divide la imagen en teselas cuadradas solapadas y conserva la puntuacion maxima por etiqueta, de forma que un panel explicito en una tira larga de comic no se diluye al redimensionar.

El entrenamiento corresponde al run `s1-v3`, finalizado el 8 de diciembre de 2026, sobre imagenes reales (la validacion de 19.934 imagenes excluye generadas). La model card no detalla el numero de tokens ni la composicion exacta del dataset de entrenamiento, ni si se aplico RLHF o DPO (no procede en un clasificador). Los umbrales de `thresholds.json` se ajustaron sobre un conjunto de validacion con 315 fotos explicitas y 6.804 fotos seguras, y 4.897 dibujos explicitos y 7.918 dibujos seguros. Dos etiquetas (`violence/self_harm` y `violence/gore`) se calibraron ademas con 152 imagenes seguras de primeros planos de piel y fotos medicas para reducir confusiones.

## Capacidades

- Clasificacion multi-etiqueta de imagenes: 28 probabilidades independientes por imagen, varias pueden ser altas a la vez.
- Deteccion de contenido explicito: ocho etiquetas (`nudity/genitalia_male`, `nudity/genitalia_female`, `nudity/anus`, `nudity/breasts`, `sexual/act`, `sexual/semen`, `sexual/extreme_fetish`, `animal/sex_act`).
- Contenido borderline: `nudity/buttocks`, `sexual/suggestive`, `sexual/toys`, `animal/genitalia`.
- Otros danos: `violence/gore`, `violence/self_harm`, `violence/assault`, `violence/weapons`, `abuse/drugs`, `hate/symbols`.
- Clasificacion del tipo de imagen: `medium/photo`, `medium/render_3d`, `medium/drawing`, `medium/doodle`.
- Contexto: `context/fine_art`, `context/artistic_nude`, `context/medical`, `context/censored`.
- Sujeto: `subject/furry`, `subject/minor` (senal de enrutamiento a revision, no detector).
- Decision NSFW binaria mediante `classify_nsfw`, con umbral distinto para fotos y para dibujos y tres perfiles (`gate`, `block`, `strict`).
- Manejo de imagenes de formato muy alargado mediante teselado con solapamiento y agregacion por maximo.
- No soporta tool calling, agentes, texto ni audio: es exclusivamente un clasificador de imagen.

## Casos de uso

- Moderacion de canales en Discord o comunidades: el modelo puntua cada imagen y `classify_nsfw` con perfil `block` permite bloquear explicitas con una tasa de falsos positivos de 1 en 100, que es exactamente el uso para el que se entreno en NotSoBot.
- Triaje previo a revision humana: enviar a cola de revision las imagenes con `sexual/suggestive` o `nudity/buttocks` altos, reservando la accion automatica solo para casos claros.
- Filtrado en plataformas con mucho arte dibujado: el umbral separado para dibujos (0,9482 en `block`) evita que ilustracion, comic o anatomia artistica disparen falsos positivos que si ocurren con clasificadores entrenados solo con fotos.
- Moderacion de contenido medico o educativo: las etiquetas `context/medical` y `context/fine_art` permiten excluir de la bloqueo automatico imagenes de contexto legitimo antes de aplicar la decision NSFW.
- Deteccion de gore y violencia en subidas de usuario: usar `violence/gore` con su umbral calibrado (0,7891, ajustado tambien con fotos de piel y medicas) para marcar contenido grafico sin confundirlo con primeros planos seguros.
- Enrutamiento de simbolos de odio y armas: `hate/symbols` y `violence/weapons` sirven para etiquetar y priorizar revision en foros o mercados, sin bloquear automaticamente.
- Pre-filtro en pipelines de datasets: descartar o separar imagenes explicitas antes de entrenar otros modelos de vision, aprovechando que devuelve probabilidades calibradas y no un unico booleano.
- Cumplimiento y auditoria: registrar las 28 puntuaciones por imagen para justificar decisiones de moderacion ante revisiones internas.

## Benchmarks y rendimiento

La model card publica resultados sobre el conjunto de validacion propio (19.934 imagenes reales, sin generadas), con average precision (AP) por etiqueta y positivos por clase. La tabla de la model card aparece truncada en la informacion disponible, por lo que solo se puede reproducir la metrica de la decision NSFW agregada:

| Perfil | Falsos positivos objetivo | Umbral foto | Umbral dibujo | Explicitas foto detectadas | Explicitas dibujo detectadas |
|---|---|---|---|---|---|
| `gate` | 3 en 100 | 0,0714 | 0,8514 | 99,4% | 91,5% |
| `block` | 1 en 100 | 0,4646 | 0,9482 | 98,7% | 78,9% |
| `strict` | 1 en 1.000 | 0,9790 | 0,9950 | 73,7% | 18,9% |

No se han publicado resultados de benchmarks publicos (MMLU, HumanEval, etc.) en la informacion disponible, ni comparaciones con otros clasificadores NSFW. La model card advierte que en imagenes fuera de su propio dataset el modelo pierde una parte importante de lo que los benchmarks publicos consideran sexual.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, los 428 millones de parametros ocupan aproximadamente 1,7 GB; en FP16/BF16, alrededor de 0,9 GB. Con overhead de activaciones y preprocesado, cabe holgadamente en 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB; una RTX 4090, A100 o H100 esta sobredimensionada para una sola imagen, pero permite procesar lotes grandes en paralelo.
- Cabe en GPU de consumo: si, en practicamente todas las RTX y en muchas GTX con 4 GB o mas; tambien puede ejecutarse en CPU para volumenes bajos.
- Opciones de despliegue: el loader oficial `notsosafety_vision.py` con `torch`, `transformers`, `safetensors`, `Pillow`, `numpy` y `huggingface_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imagen.
- Latencia y throughput: no disponibles en la informacion proporcionada. El coste dominante es el forward del vision tower SigLIP 2 a 384 px, mas el teselado en imagenes muy alargadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de alternativas en la informacion proporcionada, por lo que la comparacion se limita a caracteristicas estructurales:

| Modelo | Parametros | Entrada | Salidas | Licencia | Notas |
|---|---|---|---|---|---|
| NotSoSafety vision large | 428 M | 384 x 384 px | 28 etiquetas calibradas + decision NSFW | Apache 2.0 | Fine-tuning de SigLIP 2 SO400M; umbrales separados foto/dibujo |
| google/siglip2-so400m-patch14-384 | ~428 M | 384 x 384 px | embedding / clasificacion generica | Apache 2.0 | Modelo base; no especializado en moderacion |
| Clasificadores NSFW genericos | no disponible | variable | 1 etiqueta o pocas | variable | No disponibles datos comparables en la informacion proporcionada |

No se conocen en la informacion disponible modelos comparables con el mismo esquema multi-etiqueta y umbrales separados por tipo de imagen. Las versiones `notsosafety-vision-small` y `notsosafety-vision-nano` del mismo autor estan en pruebas y aun no publicadas.

## Limitaciones y advertencias

- No debe usarse para seguridad infantil: `subject/minor` es solo una senal de enrutamiento a revision, no un detector de material de abuso, y no fue entrenado ni probado como tal.
- No debe ser la unica comprobacion cuando un fallo tiene coste alto: en imagenes fuera de su dataset pierde una parte importante del contenido que los benchmarks publicos etiquetan como sexual.
- No describe personas: no tiene salida para raza, tono de piel, genero ni identidad.
- `violence/self_harm` tenia solo 2 imagenes positivas de validacion; su puntuacion debe tratarse como no probada.
- La decision NSFW solo cubre nudidad y actos sexuales; las imagenes sugerentes son borderline y quedan fuera salvo que se usen manualmente `sexual/suggestive` y `nudity/buttocks`.
- El perfil `strict` baja mucho la deteccion en dibujos (18,9%), por lo que en arte ilustrado puede dejar pasar contenido explicito.
- El modelo esta documentado en ingles y sus etiquetas estan en ingles; no se documenta soporte multilingue, aunque al operar sobre imagenes el idioma afecta poco.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y recomienda validar los umbrales sobre datos propios antes de produccion.
- Riesgo de alucinacion en sentido estricto no aplica (no genera texto), pero si hay riesgo de falsos positivos y negativos en las puntuaciones, especialmente en las etiquetas con pocos positivos de validacion.
- El repositorio esta marcado como `not-for-all-audiences` por la naturaleza del contenido que clasifica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NotSoCompany/notsosafety-vision-large
- Organizacion del autor: https://huggingface.co/NotSoCompany
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch14-384
- NotSoBot: https://notsobot.com
- Loader incluido en el repositorio: `notsosafety_vision.py` (descargable via `hf_hub_download` desde el repo del modelo)
- Paper de SigLIP 2: no disponible en la informacion proporcionada
