# Rupert-Griffin12/Naidan-Dim-Intimate-Scene

## Resumen

Naidan-Dim-Intimate-Scene (暗光近景 · Dim Intimate Scene) es un LoRA de estilo para modelos de difusion de texto a imagen, distribuido en formato single-file compatible con ComfyUI. Lo firma el usuario Rupert-Griffin12 dentro de la familia de adaptadores "Naidan" orientada a control de iluminacion y atmosfera. El problema que aborda es la generacion consistente de escenas interiores poco iluminadas con una unica fuente de luz local calida y sombras texturadas, un caso donde los checkpoints generalistas suelen producir imagenes planas o sobreexpuestas.

Se publica en dos variantes segun el checkpoint base: una para Krea 2 (234,7 MB) y otra para MOSS Image (148,7 MB), activadas ambas con el mismo disparador textual `dimintimatescene`. El entrenamiento cubre escenas de hasta dos personas en habitaciones pequenas (habitaciones de hotel, salones de apartamentos antiguos, camerinos, estudios, salas de musica y salas de proyeccion) con encuadre de cuerpo completo de estilo cinematografico.

Es relevante para desarrolladores de pipelines de generacion de imagen porque el autor documenta ajustes de inferencia concretos para cada checkpoint (pasos, CFG, sampler y scheduler), lo que reduce la busqueda de hiperparametros. La ficha se ha redactado con la informacion disponible a 31 de diciembre de 2026: el modelo acumula 22 descargas y 1 like, y no se han publicado benchmarks ni especificaciones del checkpoint base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adapter de bajo rango) para modelos de difusion de texto a imagen; checkpoint base no fijado por el autor (probado sobre Krea 2 / Dark Beast 5C K2T y MOSS Image / MOSS MIX_V2) |
| Parametros totales | no disponible (solo se informa el tamano del fichero: 234,7 MB en la variante Krea 2 y 148,7 MB en la variante MOSS Image) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; la ventana de prompt depende del checkpoint base) |
| Tipos de cuantizacion | no disponible; el autor recomienda checkpoints bf16 en las pruebas (Dark Beast 5C K2T bf16, MOSS MIX_V2 bf16) |
| Idiomas soportados | zh, en (idiomas de los prompts documentados) |
| Licencia | other; license_name: mitnc-1.0 (texto en el fichero LICENSE del repositorio) |
| Formato de pesos | safetensors, fichero unico (libreria diffusion-single-file) |

## Arquitectura y entrenamiento

El artefacto es un LoRA que se aplica sobre checkpoints de difusion texto-a-imagen de terceros, no un modelo autonomo. Cada version se publica como un unico `.safetensors` y se carga como modificador de pesos con intensidad recomendada de 1.0. No se dispone de datos sobre el rango del LoRA, el numero de matrices modificadas, la dimension interna del modelo base ni la estrategia de entrenamiento (tiempo de entrenamiento, numero de pasos, dataset, si hubo captions auto-generadas o anotacion manual).

El autor si documenta el diseno del dataset a nivel de caption y el patron de prompting esperado: el disparador `dimintimatescene` seguido de una de dos plantillas de entrenamiento ("One adult pauses in <small room>, in a quiet low-light portrait." o "A woman and a man share a tender, quiet moment in <small room>."), la descripcion de las personas y la accion, y un cierre literal ("Full-length film-style framing with dim, localized light and textured interior shadows."). Advierte que el dataset no describe la apariencia de las personas, por lo que los rasgos fisicos deben escribirse en el prompt. El autor tambien indica que el modelo esta disenado para "limitar el numero de fuentes de luz principal" y "explicar donde la luz tenue golpea un objeto o un contorno".

## Capacidades

- Generacion de imagen de texto a imagen como LoRA sobre checkpoints de tercera generacion (Krea 2 y MOSS Image).
- Control de iluminacion localizada: una unica fuente calida (lampara de escritorio, lampara de mesilla, pantalla) y sombras texturadas en el resto de la escena.
- Encuadre de cuerpo completo con estetica de fotograma cinematografico.
- Escenas intimas de una o dos personas en interiores pequenos (habitaciones de hotel, salones de apartamento, camerinos, estudios, salas de musica, salas de proyeccion).
- Prompting bilingue zh/en documentado; el disparador es en ingles.
- Compatibilidad con el ecosistema ComfyUI mediante fichero safetensors unico y cargador de LoRA estandar.
- Composicion con otros LoRA: los ejemplos publicados marcan con un simbolo "+" los que llevan otros adaptadores cargados, y la intensidad indicada es solo la de este fichero.
- Integridad verificable: el repositorio incluye `SHA256SUMS.txt`.
- No dispone de capacidades de vision, audio, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Ilustracion editorial nocturna: generar escenas de interior con una unica lampara calida y sombras marcadas para articulos sobre intimidad, arquitectura de interiores o fotografia de bajo consumo luminico. El LoRA garantiza el vocabulario de iluminacion sin necesidad de describirlo entero en cada prompt.
- Storyboards cinematograficos: producir fotogramas clave de cuerpo completo con look de cine para secuencias nocturnas en habitaciones de hotel o camerinos, respetando la continuidad de una sola fuente de luz por plano.
- Previsualizacion de conceptos de escenario: visualizar salas de musica, estudios o salas de proyeccion en baja luminosidad para decidir la disposicion de una lampara como unico punto calido antes de renderizar en 3D.
- Prototipado de prompts en ComfyUI: usar los parametros documentados (Krea 2: 8 pasos, CFG 1, euler/simple; MOSS Image: 35 pasos, CFG 3, er_sde/simple) como linea base reproducible en pipelines de generacion por lotes.
- Series de portafolio con dos variantes: mantener un mismo prompt y el mismo disparador y comparar la salida entre Krea 2 y MOSS Image para elegir el checkpoint que mejor se ajusta a un estilo editorial o a otro.
- Ilustracion de ficcion en interiores: escenas de una o dos personas en momentos tranquilos dentro de habitaciones pequenas, con rasgos fisicos redactados manualmente por no estar descritos en el dataset.
- Composicion con LoRA de personaje o vestuario: al tener intensidad indicada de forma independiente, permite cargar este adaptador en 1.0 para la iluminacion y otro adaptador a distinta intensidad para el sujeto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos numericos de rendimiento documentados por el autor son las configuraciones de inferencia usadas en las imagenes de muestra:

| Version | Checkpoint de prueba | LoRA | Pasos | CFG | Sampler / scheduler |
|---|---|---|---|---|---|
| Krea 2 | `darkbeast5C_K2T_bf16` | 1.0 | 8 | 1 | euler / simple |
| MOSS Image | `pornmasterMoss_mix_v2_bf16` | 1.0 | 35 | 3 | er_sde / simple |

## Requisitos de hardware

- VRAM estimada para el LoRA en si: minima, 234,7 MB (variante Krea 2) o 148,7 MB (variante MOSS Image) en disco; en VRAM solo se anade la huella de las matrices de adaptador, despreciable frente al checkpoint base.
- La VRAM real de inferencia la determina el checkpoint base y el scheduler, no este LoRA; no se ha publicado esa cifra para Krea 2 ni para MOSS Image en la informacion disponible.
- GPU recomendadas: no disponibles para estos checkpoints base. Como guia generica de difusion de texto a imagen en bf16 de gama alta, se requiere un acelerador con suficiente memoria para el checkpoint completo mas el espacio de activaciones; el autor solo referencia el uso de ficheros bf16.
- Compatibilidad con GPU de consumo: no confirmada. No hay datos de que los checkpoints base (Dark Beast 5C K2T, MOSS MIX_V2) entren en tarjetas de consumo de 8-24 GB.
- Opciones de despliegue: ComfyUI (etiqueta explicita) mediante cargador de LoRA estandar; no se documentan instrucciones para diffusers, Automatic1111, Forge, vLLM, TGI ni llama.cpp (este ultimo no aplica a difusion).
- Latencia y throughput: no disponibles. Las imagenes de muestra se generaron con 8 pasos en Krea 2 y 35 pasos en MOSS Image, lo cual orienta sobre el coste relativo entre ambas variantes pero no sobre tiempo por imagen.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Naidan-Dim-Intimate-Scene (Krea 2) | LoRA de iluminacion, texto a imagen | no disponible (234,7 MB) | depende del base | no documentado | mitnc-1.0 | HF, Civitai |
| Naidan-Dim-Intimate-Scene (MOSS Image) | LoRA de iluminacion, texto a imagen | no disponible (148,7 MB) | depende del base | no documentado | mitnc-1.0 | HF, Civitai |
| Naidan-Freeze-Flash-Shot | LoRA de la misma serie (flashes) | no disponible | depende del base | no documentado | no disponible | HF |
| Naidan-Better-Light-&-Shadow | LoRA de la misma serie (luz y sombra) | no disponible | depende del base | no documentado | no disponible | HF |

Fuera de la serie del autor no se han identificado en la informacion disponible LoRAs comparables en tarea y formato con datos de parametros y rendimiento.

## Limitaciones y advertencias

- El dataset no describe la apariencia de las personas: si el prompt no define rasgos fisicos, el resultado depende por completo del checkpoint base y puede derivar en caracterizaciones incoherentes.
- Disparador obligatorio: sin `dimintimatescene` al inicio y sin la plantilla de cierre, el estilo de iluminacion no se reproduce de forma fiable segun las notas del autor.
- El LoRA esta validado con un unico juego de parametros por checkpoint (8 pasos/CFG 1 en Krea 2, 35 pasos/CFG 3 en MOSS Image); otros valores pueden degradar el resultado.
- Riesgo de alucinacion visual: como difusion, puede generar anatomias, manos, objetos o textos inconsistentes; no hay evaluacion cuantitativa publicada.
- Sesgos conocidos: no documentados, pero el dataset se centra en escenas intimas de una o dos personas en interiores, lo que puede limitar la diversidad de cuerpos, edades, etnias y configuraciones de genero no contempladas.
- Ambito de idioma: prompts documentados solo en chino e ingles; el comportamiento en castellano no esta verificado.
- Licencia: `mitnc-1.0` con clausula `license: other`. No se ha analizado el texto legal en la informacion disponible, por lo que el uso comercial debe verificarse leyendo el fichero LICENSE antes de integrar el LoRA en produccion.
- Compatibilidad de licencia con el checkpoint base: el LoRA se aplica sobre Dark Beast 5C K2T y MOSS MIX_V2, cuyas licencias propias pueden imponer restricciones adicionales al resultado.
- Fichero de ejemplo y nombre de checkpoint de test (`pornmasterMoss_mix_v2_bf16`) indican contenido para adultos en el ecosistema donde se publica; es responsabilidad del operador aplicar politicas de filtrado de contenido.
- Adopcion muy baja (22 descargas, 1 like) y ultima actualizacion el mismo 31 de diciembre de 2026: el mantenimiento futuro no esta garantizado.
- El tamano del repositorio es de 0,4 GB, incluido material de muestra; no hay garantia de versiones futuras compatibles con APIs de ComfyUI.

## Enlaces

- Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Dim-Intimate-Scene
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Dim-Intimate-Scene/blob/main/LICENSE
- Checksums SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Dim-Intimate-Scene/blob/main/SHA256SUMS.txt
- Descarga variante Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-Dim-Intimate-Scene/resolve/main/dimintimatescene_krea2--v3486696.safetensors?download=true
- Descarga variante MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-Dim-Intimate-Scene/resolve/main/dimintimatescene_moss--v3486637.safetensors?download=true
- Portafolio y guia: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Serie Luz y clima: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/light
- Serie Flash y sombras: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/light/light-exposure
- Estadisticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3063020
- Civitai (version Krea 2): https://civitai.com/models/3063020?modelVersionId=3486696
- Civitai (version MOSS Image): https://civitai.com/models/3063020?modelVersionId=3486637
- Modelo relacionado Freeze Flash Shot: https://huggingface.co/Rupert-Griffin12/Naidan-Freeze-Flash-Shot
