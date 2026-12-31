# Rupert-Griffin12/Naidan-Interrogation-Room

## Resumen

Naidan-Interrogation-Room (询问室 · Interrogation Room) es un LoRA de generacion de imagenes para la familia de modelos MOSS Image, publicado por Rupert-Griffin12 (Naidan) como parte de su serie de escenas realistas. Su proposito es reproducir de forma consistente la puesta en escena de una sala de interrogatorio policial: mesa rectangular, sillas de malla negra, ventana de observacion de un solo sentido, puerta gris, camara de seguridad y opciones de iluminacion controlada.

El repositorio contiene un unico archivo safetensors de aproximadamente 148,7 MB (repo de 0,1 GB), disenado para cargarse como LoRA de un solo archivo en ComfyUI o en cualquier flujo compatible con safetensors sobre un checkpoint base de MOSS Image. No se trata de un modelo completo con pesos propios, sino de un adaptador que modifica el comportamiento de un modelo de difusion subyacente.

Su relevancia actual es acotada: es un recurso de nicho con muy baja adopcion (11 descargas, 1 like) orientado a creadores que necesitan escenas forenses o policiales coherentes sin describir toda la arquitectura de la habitacion en cada prompt, mediante el uso de la palabra de activacion `interrogationroomconcept`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion de tipo text-to-image, formato diffusion-single-file |
| Parametros totales | no disponible (archivo safetensors de 148,7 MB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a un modelo text-to-image) |
| Tipos de cuantizacion | no disponible; el adaptador se distribuye en safetensors |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | other / MITNC-1.0 (con exclusion explicita de Anthropic y partes relacionadas segun la seccion 2) |
| Formato de pesos | safetensors (diffusion-single-file, compatible con ComfyUI) |

## Arquitectura y entrenamiento

El artefacto es una LoRA de rango bajo pensada para superponerse a un checkpoint base de MOSS Image; el propio autor documenta los ajustes de ejemplo con el checkpoint `pornmasterMoss_v1`. No se han publicado en la informacion disponible datos sobre el modelo base, el numero de tokens o imagenes de entrenamiento, la composicion del dataset ni si se empleo tecnicas de refinamiento como RLHF o DPO, que por otra parte no son habituales en adaptadores de difusion.

La principal innovacion practica es la organizacion del prompt que el autor propone: se activa con `interrogationroomconcept,` y se ordena la descripcion primero por espacio (mesa, sillas, ventana de observacion, puerta, camara, paredes y suelo), despues por fuente de luz (flexo, bombilla desnuda, paneles de techo o CCTV en vision nocturna), luego por cada persona (aspecto, edad descrita como "an adult man aged 23", posicion, accion y expresion) y por ultimo por los objetos sobre la mesa (grabadora, carpeta, bolsa de pruebas, poligrafo). Para escenas de presion, el autor recomienda una unica fuente de luz dejando el resto de la sala en penumbra. Los ajustes de ejemplo registrados usan pasos 50, CFG 3 y sampler Euler con schedule sgm_uniform, con una intensidad de LoRA de 0.6 y otros LoRA superpuestos.

## Capacidades

- Generacion de imagenes realistas de texto a imagen en formato horizontal (landscape) de salas de interrogatorio.
- Control de consistencia de escena: estructura fija de habitacion con ventana de observacion de un solo sentido, camara de seguridad en esquina y puerta cerrada.
- Control de iluminacion narrativa: iluminacion uniforme de sala de entrevistas o luz unica dura para atmosfera de interrogatorio.
- Vision nocturna / CCTV simulado como opcion de estilo.
- Composicion de multiples personajes con atributos de edad, posicion, accion y expresion descritos en el prompt.
- Colocacion de atrezzo sobre la mesa: grabadora, carpeta, bolsa de pruebas y poligrafo.
- Prompts bilingues en chino e ingles.
- Integracion en ComfyUI como LoRA de archivo unico, combinable con otros LoRA.
- No dispone de tool calling, agentes, razonamiento multi-paso ni modos de pensamiento: es un adaptador de generacion de imagenes.

## Casos de uso

- Conceptualizacion visual para produccion audiovisual: generar rapidamente referencias de una sala de interrogatorio con iluminacion uniforme para decidir disposicion de mobiliario antes de construir el decorado.
- Novela negra y ficcion criminal: ilustrar escenas de interrogatorio con varios personajes y coherencia de espacio entre capitulos, fijando la habitacion con `interrogationroomconcept`.
- Documentales y true crime: crear recreaciones atmosfericas de interrogatorios con luz unica o vision nocturna, evitando mostrar material real sensible.
- Diseno de interfaces y prototipado de videojuegos: generar fondos de sala de entrevistas para aventuras graficas o juegos narrativos ambientados en comisarias.
- Fotografia de previsualizacion (previz) para storyboards: testear variantes de encuadre y luz (flexo, bombilla, paneles de techo) antes de un rodaje.
- Material formativo para cursos de criminologia o derecho procesal: ilustrar como se distribuye una sala de entrevista con mobiliario y camara de seguridad.
- Experimentacion artistica con LoRA combinados en ComfyUI: al ser un adaptador ligero de 148,7 MB, se puede apilar con otros LoRA de la serie de escenas del mismo autor (Crime Scene, Police Lineup, Prison).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 148,7 MB en safetensors, pero el requisito real de VRAM viene determinado por el checkpoint base de MOSS Image sobre el que se carga, cuyo tamano no esta disponible en la informacion proporcionada.
- GPU recomendadas: no disponible para el modelo base; al cargarse como LoRA no anade requisitos propios de memoria significativos.
- No es posible confirmar si cabe en GPU de consumo (RTX 4090, etc.) sin conocer el checkpoint base; la carga en ComfyUI con un modelo de difusion tipico suele ser viable en GPU consumer de 12-24 GB, pero este dato no esta verificado en la informacion disponible.
- Opciones de despliegue: ComfyUI (etiqueta declarada), y en general cualquier runtime que admita LoRA en safetensors. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Naidan-Interrogation-Room | LoRA de difusion sobre MOSS Image | no disponible (148,7 MB) | no aplica | no disponible | MITNC-1.0 | Hugging Face y Civitai |
| Naidan-Crime-Scene | LoRA de escenas del mismo autor | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Naidan-Police-Lineup | LoRA de escenas del mismo autor | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Naidan-Prison | LoRA de escenas del mismo autor | no disponible | no aplica | no disponible | no disponible | Hugging Face |

Los unicos comparables documentados son los otros adaptadores de la misma serie tematica del autor; no se dispone de datos de terceros no relacionados ni de resultados numericos para comparar rendimiento.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: sin el checkpoint base MOSS Image no genera nada.
- Adopcion minima (11 descargas, 1 like) y creado apenas dos dias antes de la ultima actualizacion, lo que implica poca validacion por parte de la comunidad.
- Licensing con exclusion: la licencia MITNC-1.0 excluye en su seccion 2 a Anthropic y a las partes relacionadas que dicha seccion define; conviene revisar el texto completo del LICENSE antes de usos comerciales o corporativos.
- Riesgo de contenido sensible: reproduce espacios policiales y escenas de interrogatorio con personas, lo que puede derivar en imagenes de presion, detencion o violencia que deben gestionarse con controles de prompt y politicas de uso.
- Solo se documentan prompts en chino e ingles; no hay garantia de seguimiento correcto de prompts en castellano.
- El propio ejemplo usa el checkpoint `pornmasterMoss_v1` y otros LoRA superpuestos, por lo que las muestras publicadas no aislan el efecto del adaptador.
- Riesgo de alucinacion de objetos no pedidos (atrezzo, mobiliario o distribucion de la sala) inherente a los modelos de difusion.
- No hay informacion sobre sesgos de representacion (nacionalidad, genero, edad) ni sobre el dataset de entrenamiento.
- Licencia de terceros y terminos del modelo base MOSS Image permanecen vigentes y prevalecen sobre la licencia del adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Interrogation-Room
- Licencia MITNC-1.0: https://huggingface.co/Rupert-Griffin12/Naidan-Interrogation-Room/blob/main/LICENSE
- Pesos (interrogationroomconcept--v3439043.safetensors): https://huggingface.co/Rupert-Griffin12/Naidan-Interrogation-Room/resolve/main/interrogationroomconcept--v3439043.safetensors
- Checksums SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Interrogation-Room/blob/main/SHA256SUMS.txt
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Serie de escenas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes
- Escenas de investigacion: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes/scenes-evidence
- Version MOSS Image: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3439043
- Estadisticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3027864
- Ejemplos: https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/147318246.jpg , https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/147318245.jpg , https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/147318271.jpg
- Civitai (listado original): https://civitai.com/models/3027864
- Civitai (ejemplos): https://civitai.com/images/147318246 , https://civitai.com/images/147318245 , https://civitai.com/images/147318271
- Coleccion HF: https://huggingface.co/collections/Rupert-Griffin12/naidan-05-scenes-6b339ce32304652f8bc89099
- Obras relacionadas: https://huggingface.co/Rupert-Griffin12/Naidan-Crime-Scene , https://huggingface.co/Rupert-Griffin12/Naidan-Police-Lineup , https://huggingface.co/Rupert-Griffin12/Naidan-Prison
