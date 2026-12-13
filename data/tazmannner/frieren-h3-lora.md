# tazmannner/Frieren-H3-LoRA

## Resumen

Frieren H3 LoRA (FRIEREN_H3_V1) es un adaptador de bajo rango (LoRA) de rango 16 desarrollado por el usuario tazmannner para el modelo de generacion de video MiniMax H3. Su funcion es transferir el estilo visual, el reparto de personajes y las voces del anime *Sousou no Frieren* al modelo base, de modo que este pueda generar clips de video con audio coherentes con esa obra. El LoRA se entreno de forma conjunta sobre imagenes, video y audio desde el primer paso, lo que lo convierte en un adaptador multimodal dentro del ecosistema ComfyUI.

El adaptador parte de la base H3 FL2VA (texto a video e imagen a video) y es compatible tambien con el modelo Ref2VA usando hojas de personaje como referencia visual. Se distribuye en tres checkpoints intermedios (pasos 3150, 3900 y 4200) en formato safetensors, con un tamano de repositorio de 1,6 GB. La model card funciona ademas como guia completa de construccion del dataset: corte de clips, subtitulado, balanceo y validacion.

Su relevancia radica en que documenta un flujo de trabajo reproducible para entrenar LoRAs multimodales (video mas audio) sobre modelos de difusion de video, un area con escasa documentacion practica. El autor declara 36 likes y cero descargas en el momento de la consulta, lo que indica un proyecto reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion de video MiniMax H3 |
| Parametros totales | no disponible (rango 16, alpha 16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clips de 73 fotogramas, ~3,04 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el dataset procede de un anime en japones; las voces aprendidas son del doblaje original) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El LoRA tiene rango 16 y alpha 16, y ataca los modulos de atencion, MLP y audio (`attention;mlp;audio`) del modelo base MiniMax H3. Se entreno sobre la variante H3 FL2VA y se valido tambien sobre Ref2VA. El entrenamiento duro 4.200 pasos (unas 5,5 epocas) en una unica RTX 5090 durante aproximadamente 14 horas, con guardado cada 150 pasos y validacion cada 300.

El dataset se compone de 672 clips de exactamente 73 fotogramas (3,04 s a 23,976 fps, 1920x1080, con audio AAC a 256 kbps) y 721 imagenes fijas a 1920x1080, de las cuales 299 se extrajeron de los clips (el fotograma mas nitido segun la varianza laplaciana) y 422 fueron capturas seleccionadas a mano. Las imagenes se entrenaron a 1376x768, resolucion superior a la de los clips (832x480), para preservar el detalle de linea y ojos. Se reservaron 30 clips y 30 imagenes para validacion. El subtitulado se genero con Gemini a partir de vision y audio, y despues se corrigio manualmente: tamanos de plano etiquetados a mano, movimientos de camara medidos y etiquetas de personaje verificadas facialmente. El corte de clips siguio un pipeline estricto: proxy a 270p para deteccion de escenas con PySceneDetect, ventana centrada de 73 fotogramas con guardas de 3 fotogramas en cada extremo, rechazo de planos con picos de cambio entre fotogramas y verificacion con tres detectores independientes.

## Capacidades

- Generacion de video texto a video con el estilo visual de *Sousou no Frieren* (linea 2D, paleta y composicion del anime).
- Generacion de video imagen a video usando hojas de personaje como referencia (modelo Ref2VA).
- Generacion de audio sincronizado: el LoRA aprende las voces de los personajes del doblaje original.
- Reproduccion del reparto: Frieren, Fern, Stark, Himmel, Aura, Serie, Methode y otros, con etiquetas de personaje verificadas.
- Generacion de imagenes fijas en el estilo del anime (renderizado de stills).
- Control de tamano de plano y movimiento de camara mediante prompting (aprendido de las etiquetas manuales).
- Seguimiento de indicaciones de iluminacion, especialmente en el checkpoint 3150.
- Integracion nativa en ComfyUI como nodo LoRA sobre el modelo H3.
- Soporte de la etiqueta de activacion `2d anime style, Frieren style,` al inicio del prompt.

## Casos de uso

- Prototipado de escenas de anime: generar clips de 3 segundos con dialogo y audio para previsualizar secuencias antes de producirlas en un estudio de animacion, aprovechando que el LoRA mantiene coherencia de personaje y estilo.
- Creacion de contenido para fans: producir cortos o supercuts con los personajes de la serie usando texto a video, sin necesidad de material de referencia, como demuestra el supercut del checkpoint 4200.
- Animacion de ilustraciones existentes: usar el modo imagen a video con una hoja de personaje o un still como referencia para animar un dibujo propio manteniendo el estilo del anime.
- Doblaje y prueba de voces: generar clips con las voces aprendidas para comparar tonos o probar guiones antes de grabar doblajes reales.
- Generacion de stills para guiones graficos: producir imagenes fijas en el estilo de la serie para storyboards o presentaciones, con el checkpoint 3150 como opcion para planos estaticos.
- Investigacion sobre LoRAs multimodales: reutilizar la guia de construccion del dataset (corte frame-exact, subtitulado con vision-language models, balanceo) como referencia metodologica para entrenar adaptadores similares sobre otros modelos de video.
- Educacion y divulgacion: ilustrar articulos o clases sobre anime y generacion de video con ejemplos generados por el propio modelo, respetando el aviso del autor sobre derechos de la obra original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta perdida de validacion comparativa entre checkpoints (el paso 4200 presenta la menor), pero no ofrece cifras numericas ni comparaciones cuantitativas con el modelo base.

## Requisitos de hardware

- El LoRA en si ocupa 1,6 GB en el repositorio; el requisito real de VRAM lo determina el modelo base MiniMax H3, cuyo tamano no esta disponible en la informacion proporcionada.
- GPU de entrenamiento documentada: una RTX 5090, con 14 horas para 4.200 pasos sobre el dataset completo.
- GPU recomendadas para inferencia: no disponible; depende del modelo H3 subyacente.
- Compatibilidad con GPU de consumo: el entrenamiento se realizo en una RTX 5090, lo que sugiere que la inferencia es viable en GPU de gama alta de consumo, aunque no se detalla la VRAM necesaria.
- Despliegue: ComfyUI (libreria declarada), colocando los safetensors en `ComfyUI/models/loras/` y cargandolos sobre el modelo H3 a fuerza 1.0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto / duracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Frieren H3 LoRA | LoRA de video y audio | MiniMax H3 (FL2VA / Ref2VA) | clips de 73 fotogramas (~3,04 s) | no disponible | Hugging Face, 0 descargas |
| Frieren Krea2 LoRA | LoRA de imagen | Krea2 | no aplica (imagen fija) | no disponible | Hugging Face (mismo autor) |
| Modelo base MiniMax H3 | Difusion de video | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial del adaptador ni del modelo base; conviene verificar ambas licencias antes de produccion.
- Derechos de la obra original: el autor declara explicitamente que no posee los derechos de *Sousou no Frieren*; el uso esta orientado a fines educativos e informativos.
- Dataset de nicho: el LoRA esta especializado en un unico anime, por lo que su capacidad de generalizacion a otros estilos es muy limitada.
- Duracion de clips corta: el entrenamiento se realizo con ventanas de 73 fotogramas, lo que puede degradar la coherencia en generaciones mas largas.
- Riesgo de sobreajuste a personajes concretos: el balanceo manual del dataset (mas Stark y personajes femeninos) sugiere posibles sesgos de representacion hacia ciertos personajes.
- Idiomas: no se documenta soporte multilingue; las voces aprendidas corresponden al audio original del anime.
- Riesgo de alucinacion visual y de audio: como todo modelo generativo, puede producir caras, lineas o voces inconsistentes, especialmente en poses o angulos poco representados en el dataset.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente al modelo base mas alla de la perdida de validacion.
- Proyecto con cero descargas: la validacion por parte de la comunidad es practicamente nula en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tazmannner/Frieren-H3-LoRA
- LoRA hermana de imagen (Krea2): https://huggingface.co/tazmannner/Frieren-Krea2-LoRA
- Supercut de ejemplo: https://huggingface.co/tazmannner/Frieren-H3-LoRA/resolve/main/media/supercut.mp4
- Rejilla de clips generados: https://huggingface.co/tazmannner/Frieren-H3-LoRA/resolve/main/media/clips_grid.mp4
- Imagen de revision de ventana: https://huggingface.co/tazmannner/Frieren-H3-LoRA/resolve/main/media/window_strip.jpg
- Rejilla de stills generados: https://huggingface.co/tazmannner/Frieren-H3-LoRA/resolve/main/media/stills_grid.jpg
- Ejemplo de seleccion de still: https://huggingface.co/tazmannner/Frieren-H3-LoRA/resolve/main/media/still_pick.jpg
