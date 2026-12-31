# Rupert-Griffin12/Naidan-Crime-Scene

## Resumen
Naidan-Crime-Scene es un LoRA de un solo archivo (single-file) para generacion de imagenes con el modelo base MOSS Image, orientado a representar escenas delictivas: lugares realistas tras un asalto, robo o saqueo, con objetos revueltos, cristales rotos y marcadores de evidencia numerados. Lo publica el usuario Rupert-Griffin12 (portfolio "Naidan") dentro de una serie tematica de escenas policiales y forenses, y se distribuye como adaptador ligero que se aplica sobre un checkpoint de difusion compatible con ComfyUI.

Su interes practico es de nicho: permite obtener imagenes fotorrealistas de escenarios de investigacion coercitiva o policial (museos, apartamentos, farmacias, almacenes, andenes de tren, oficinas) de forma controlada mediante una palabra de activacion, sin reentrenar el modelo base. Al ser un LoRA de ~149 MB, su coste de almacenamiento e inferencia adicional es minimo frente al checkpoint base sobre el que se aplica.

El repositorio tiene un tamano total de 0,1 GB, 11 descargas y 1 like en el momento de la consulta, y se publico el 29 de diciembre de 2026. La ficha recoge unicamente la informacion disponible en la model card; la mayoria de parametros de arquitectura del modelo base no estan detallados en el repositorio.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion text-to-image; libreria `diffusion-single-file` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; es un modelo de difusion) |
| Tipos de cuantizacion | no disponible; el archivo se distribuye como `safetensors` (presumiblemente bf16/fp16); el autor indica usar el checkpoint base `pornmasterMoss_mix_v2_bf16` |
| Idiomas soportados | zh, en |
| Licencia | `mitnc-1.0` (licencia del autor; excluye a Anthropic y partes relacionadas segun su seccion 2) |
| Formato de pesos | `safetensors` (archivo unico `crimescenelocation_moss--v3486678.safetensors`, 148,7 MB) |

## Arquitectura y entrenamiento
El repositorio contiene exclusivamente un adaptador LoRA destinado a modelos de difusion de tipo MOSS Image. No se ha publicado informacion sobre el modelo base, el rango del adaptador, el numero de pasos de entrenamiento ni la composicion del dataset utilizado. La model card indica que el ajuste se ha probado sobre el checkpoint `pornmasterMoss_mix_v2_bf16` y que funciona mejor sobre la base "MOSS MIX_V2", lo que sugiere que el adaptador se ha entrenado o ajustado contra esa variante.

Los parametros de inferencia documentados son 35 pasos, CFG 3, sampler `er_sde` con schedule `simple`, y un peso de LoRA de 1,0 (rango recomendado 0,8–1,0). La palabra de activacion es `crimescenelocation`. El autor indica que la composicion del prompt debe empezar por ese token, describir el lugar y el estado de saqueo, incluir `numbered evidence markers` y terminar con hora y luz. No se documenta ningun tipo de entrenamiento (RLHF, DPO, teacher forcing) ni datos de tokens, dado que no aplica a este tipo de adaptador.

## Capacidades
- Generacion de imagenes fotorrealistas de escenas de crimen o saqueo en interiores y exteriores.
- Control del escenario mediante prompt en chino o ingles (`zh`, `en`).
- Colocacion de marcadores de evidencia numerados amarillos en la imagen.
- Variacion de iluminacion: amanecer, dia, atardecer y luz nocturna.
- Integracion con ComfyUI mediante la etiqueta `comfyui`.
- Aplicable sobre checkpoints de difusion compatibles (documentado sobre MOSS Image / MOSS MIX_V2).
- Permite combinar con otros LoRA cargados simultaneamente, segun la propia model card.
- No soporta tool calling, agentes ni razonamiento multi-paso; no es un modelo de lenguaje.

## Casos de uso
- Ilustracion para novelas policiacas y ficcion negra: generar imagenes de lugar del crimen para portadas o capitulos internos usando `crimescenelocation` como token inicial y describiendo el estado del local y la hora.
- Diseno de escenarios para videojuegos o juegos de mesa de investigacion: producir variantes de una misma escena (farmacia, almacen, anden) en distintas horas y con los marcadores de evidencia para montar tableros o minimapas.
- Prototipado visual para guiones y storyboards de series de crimen: obtener referencias rapidas de una escena antes de producir el plano real, con LoRA a 0,8–1,0 y CFG 3 sobre MOSS MIX_V2.
- Material didactico de criminalistica (ficcional): generar imagenes de ejemplo para explicar la senalizacion de evidencias y el orden de levantamiento en un aula, siempre que el uso cumpla la licencia MITNC-1.0.
- Contenido para marketing de eventos tematicos (escape rooms, exposiciones de novela negra): crear carteles con escenas de saqueo coherentes con una estetica comun gracias a la palabra de activacion.
- Iteracion artistica en ComfyUI: aplicar el LoRA sobre un flujo existente de MOSS Image y comparar resultados con distintos pesos (0,8 frente a 1,0) para afinar el estilo de los marcadores numerados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, evaluaciones humanas) ni comparaciones formales con otros LoRA.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. El LoRA anade solo ~149 MB a la memoria del modelo base; el requisito real depende del checkpoint MOSS Image sobre el que se aplique (el autor prueba con la variante bf16).
- GPU recomendadas: no disponible en la model card; se asume que las mismas que el modelo base MOSS Image.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: ComfyUI (etiqueta `comfyui`), y cualquier runtime que soporte `diffusion-single-file` con archivos `safetensors`.
- Latencia y throughput: no disponibles.
- Parametros de inferencia documentados: 35 pasos, CFG 3, sampler `er_sde`, schedule `simple`, LoRA a 0,8–1,0.

## Comparativa con modelos similares
| Modelo | Tipo | Tamano | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| Naidan-Crime-Scene | LoRA de difusion (escenas de crimen) | ~149 MB (adaptador) | MITNC-1.0 | zh, en | Hugging Face, Civitai |
| Naidan-Police-Lineup | LoRA de difusion (rueda de reconocimiento) | no disponible | no disponible | no disponible | Hugging Face |
| Naidan-Interrogation-Room | LoRA de difusion (sala de interrogatorio) | no disponible | no disponible | no disponible | Hugging Face |
| Naidan-Prison | LoRA de difusion (espacios penitenciarios) | no disponible | no disponible | no disponible | Hugging Face |

Las tres alternativas pertenecen a la misma serie del mismo autor y estan enlazadas en la model card como "related works"; no se han publicado tablas comparativas de rendimiento entre ellas en la informacion disponible.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados; un LoRA de tematica policial puede reforzar estereotipos visuales sobre lugares de crimen si no se controla el prompt.
- Riesgo de alucinacion: inherente a los modelos de difusion; los marcadores numerados y los objetos pueden aparecer con texto ilegible o numeros incoherentes.
- Limitaciones de idioma: la model card declara solo `zh` y `en`; no hay garantia de calidad con prompts en castellano.
- Restricciones de licencia: `mitnc-1.0` excluye explicitamente a Anthropic y partes relacionadas segun su seccion 2; conviene revisar el fichero LICENSE antes de uso comercial. Las condiciones de los derechos de terceros y de los modelos base subyacentes siguen vigentes.
- Dependencia del modelo base: el propio autor indica que funciona mejor sobre MOSS MIX_V2 (bf16); el rendimiento sobre otros checkpoints no esta documentado.
- Contenido sensible: la model card menciona que el LoRA se ha probado con personas y escenas de tematica adulta; conviene aplicar filtros y politicas de contenido en despliegues abiertos.
- Caveat de produccion: el repositorio es muy reciente (creado el 29 de diciembre de 2026), con 11 descargas y 1 like; el soporte y la estabilidad no estan contrastados.

## Enlaces
- Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Crime-Scene
- Licencia (MITNC-1.0): https://huggingface.co/Rupert-Griffin12/Naidan-Crime-Scene/blob/main/LICENSE
- SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Crime-Scene/blob/main/SHA256SUMS.txt
- Portfolio Naidan: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadisticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3063054
- Version MOSS Image: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3486678
- Serie "Scenes": https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes
- Serie "Investigation scenes": https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes/scenes-evidence
- Civitai (original): https://civitai.com/models/3063054
- Civitai (version): https://civitai.com/models/3063054?modelVersionId=3486678
- Ejemplos Civitai: https://civitai.com/images/150035027 , https://civitai.com/images/150035015 , https://civitai.com/images/150035031 , https://civitai.com/images/150035038 , https://civitai.com/images/150035039
- Coleccion HF: https://huggingface.co/collections/Rupert-Griffin12/naidan-05-scenes-6b339ce32304652f8bc89099
- Relacionados: https://huggingface.co/Rupert-Griffin12/Naidan-Police-Lineup , https://huggingface.co/Rupert-Griffin12/Naidan-Interrogation-Room , https://huggingface.co/Rupert-Griffin12/Naidan-Prison
- Descarga del adaptador: https://huggingface.co/Rupert-Griffin12/Naidan-Crime-Scene/resolve/main/crimescenelocation_moss--v3486678.safetensors?download=true
