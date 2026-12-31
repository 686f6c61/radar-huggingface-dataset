# Rupert-Griffin12/Naidan-Gas-Station-Photo-or-CCTV-Angle

## Resumen

Naidan-Gas-Station-Photo-or-CCTV-Angle es un LoRA de generacion de imagen texto-a-imagen publicado por Rupert-Griffin12 (bajo la marca "Naidan"), especializado en escenas de estaciones de servicio desde dos angulos concretos: fotografia a la altura de los ojos y camara de vigilancia (CCTV) en esquina elevada. Se distribuye en dos versiones de pesos independientes, una para el checkpoint Krea 2 y otra para MOSS Image, ambas en formato safetensors de archivo unico (234,7 MB y 148,7 MB respectivamente) y con el mismo disparador textual, `gasstationconcept`.

El modelo resuelve un problema muy especifico de direccion de arte y consistencia de escena: fijar la relacion espacial entre los surtidores, las marquesina iluminada y los vehiculos, ademas de permitir el encuadre de vigilancia con marca de tiempo opcional. Por su naturaleza es un adaptador ligero que se aplica sobre checkpoints base de difusion, no un modelo autonomo.

Es relevante para flujos de trabajo en ComfyUI o con la libreria `diffusion-single-file`, y su uso tipico es la generacion de fondos para guion grafico, previsualizacion de localizaciones y material que imita metraje de CCTV. El repo tiene 19 descargas y 1 like, lo que indica un recurso de nicho y de reciente publicacion (creado el 29 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre checkpoint de difusion; libreria `diffusion-single-file` |
| Parametros totales | no disponible (el unico dato de peso es el tamano de archivo: 234,7 MB para Krea 2 y 148,7 MB para MOSS Image) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de generacion de imagen condicionada por prompt) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en safetensors, sin variantes GGUF ni cuantizadas publicadas |
| Idiomas soportados | zh, en (idiomas de prompt; el contenido visual no depende del idioma) |
| Licencia | mitnc-1.0 (campo `license: other` en la model card, con enlace al archivo LICENSE) |
| Formato de pesos | safetensors (archivo unico) |
| Tamano del repo | 0,4 GB |
| Pipeline | text-to-image |
| Disparador | `gasstationconcept` (con punto final en los ejemplos publicados) |

## Arquitectura y entrenamiento

No se publican detalles sobre la arquitectura del checkpoint base ni sobre el numero de parametros del adaptador. Por el tipo de artefacto y la libreria declarada (`diffusion-single-file`), se trata de un LoRA entrenado para los checkpoints Krea 2 y MOSS Image, que se carga en nodos de LoRA en ComfyUI o en el pipeline correspondiente. La version de MOSS Image se ha probado con el checkpoint `pornmasterMoss_mix_v2` y la de Krea 2 con `darkbeast5C_K2T_bf16`.

La unica informacion de entrenamiento disponible proviene de las notas de publicacion en Civitai: aproximadamente la mitad del conjunto de entrenamiento son fotografias a la altura de los ojos y la otra mitad son tomas de CCTV desde una esquina elevada, con la opcion de incluir marca de tiempo. No se indica numero de imagenes, resolucion de entrenamiento, numero de pasos ni si se aplico refuerzo por retroalimentacion, DPO o tecnicas similares. Las recomendaciones de inferencia registradas en la model card son: 35 pasos, CFG 3, muestreador er_sde con schedule simple y resolucion 896x1152 para la version de MOSS Image; 8 pasos, CFG 1, Euler con schedule simple para Krea 2. Se propone fuerza de LoRA 1,0 y, de forma opcional, un segundo LoRA auxiliar ("Lenovo") en el rango 0,35-0,6.

## Capacidades

- Generacion de imagenes de paisaje de estacion de servicio: marquesina iluminada, surtidores con mangueras negras, bolardos de proteccion y tienda con fachada de cristal.
- Control de encuadre: elicitacion explicita de toma a nivel de ojos ("An eye-level photograph shows ...") o de vista elevada de vigilancia ("A high corner view overlooks ...").
- Condicionamiento temporal: generacion en luz de dia, atardecer y noche; la model card indica que funciona especialmente bien con pavimento mojado por la lluvia que refleja las luces.
- Opcionalmente, sintesis de imagenes de camara de seguridad con marca de tiempo.
- Composicion de elementos: situa los surtidores en relacion con los vehiculos y permite describir una persona repostando junto al lateral trasero del coche con la manguera en la mano.
- Prompts en chino e ingles.
- Compatible con ComfyUI y con la libreria `diffusion-single-file`.
- Composicion con otros LoRA (los ejemplos publicados usan un LoRA adicional a intensidad 0,35-0,6).

## Casos de uso

- Fondos para guion grafico: generar tomas de una escena de repostaje en encuadre a nivel de ojos y en encuadre de vigilancia para que el storyboard mantenga la coherencia espacial entre surtidores y coches.
- Previsualizacion de localizaciones: producir rapidamente variantes de una gasolinera en dia, atardecer y noche para presentarlas a un director de arte o a un cliente antes de rodar.
- Simulacion de metraje CCTV para ficcion: la mitad del entrenamiento son vistas de esquina elevada, lo que permite generar fotogramas de camara de seguridad con marca de tiempo como recurso de ambientacion.
- Prototipado de escenas de juego o de narracion interactiva: fondos de entorno para una zona de gasolinera con iluminacion nocturna y pavimento mojado.
- Generacion de material complementario para prensa o ilustracion editorial: imagenes de estaciones de servicio con composicion controlada en dos formatos de camara distintos.
- Experimentos de control de encuadre: el par de encuadres a nivel de ojos y contrapicado de vigilancia hace que el LoRA sirva como banco de pruebas para comparar como responden Krea 2 y MOSS Image a una misma indicacion de camara.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 234,7 MB (Krea 2) o 148,7 MB (MOSS Image); no incluye el checkpoint base, que se descarga aparte y domina el consumo de memoria.
- VRAM estimada para inferencia: no disponible de forma explicita; los ejemplos se generan a 896x1152, resolucion moderada que suele caber en GPU de consumo con checkpoints cuantizados.
- GPU recomendadas: no se indica ninguna. Las estimaciones dependen enteramente del checkpoint base (Krea 2 o MOSS Image), cuyas necesidades de VRAM no figuran en la informacion disponible.
- Cabida en GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: ComfyUI (los tags incluyen `comfyui`), mediante la libreria `diffusion-single-file`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. Las configuraciones registradas son de 8 pasos con Euler/simple (Krea 2) y de 35 pasos con er_sde/simple (MOSS Image), lo que sugiere costes de inferencia distintos segun el checkpoint base.

## Comparativa con modelos similares

No hay datos de rendimiento ni de parametros de los checkpoints base, por lo que la comparativa se limita a caracteristicas publicadas.

| Aspecto | Naidan-Gas-Station (Krea 2) | Naidan-Gas-Station (MOSS Image) | Naidan-Sleeper Train | Naidan-Elevator Interior |
|---|---|---|---|---|
| Tipo | LoRA de escena | LoRA de escena | LoRA de escena | LoRA de escena |
| Peso del archivo | 234,7 MB | 148,7 MB | no disponible | no disponible |
| Disparador | `gasstationconcept` | `gasstationconcept` | no disponible | no disponible |
| Checkpoint de prueba | `darkbeast5C_K2T_bf16` | `pornmasterMoss_mix_v2` | no disponible | no disponible |
| Licencia | mitnc-1.0 | mitnc-1.0 | no disponible | no disponible |
| Rendimiento | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo es un adaptador LoRA, no un generador autonomo: requiere un checkpoint base compatible (Krea 2 o MOSS Image) y no funciona cargado de forma aislada.
- Alcance muy restringido: el entrenamiento cubre unicamente la escena de estacion de servicio y el encuadre de vigilancia; fuera de ese dominio la calidad no esta documentada.
- Riesgo de alucinacion visual en detalles finos (rotulos, textos de la marquesina, matriculas) no evaluado; no hay datos sobre fidelidad de texto en imagen.
- Los prompts de ejemplo usan un formato muy prescriptivo (disparador seguido de punto, apertura "An eye-level photograph shows ..." o "A high corner view overlooks ..."); apartarse de esa estructura puede degradar el resultado, segun la propia model card.
- Licencia `mitnc-1.0`: no es una licencia estandar ampliamente conocida y el campo de la model card figura como `other`; deben revisarse las condiciones del archivo LICENSE antes de cualquier uso comercial.
- Sesgos: no disponibles. No se documenta composicion demografica del dataset ni evaluacion de sesgos.
- Idioma: los prompts de ejemplo se publican en chino e ingles; el rendimiento con prompts en castellano no esta documentado.
- Muchas de las imagenes de ejemplo se generaron con un LoRA adicional ("Lenovo"), por lo que no representan el efecto aislado del adaptador.
- Repositorio con 19 descargas y 1 like: soporte comunitario y validacion externa minimos.
- No hay resultados de benchmarks publicados que permitan fijar expectativas objetivas de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Gas-Station-Photo-or-CCTV-Angle
- Licencia (archivo LICENSE): https://huggingface.co/Rupert-Griffin12/Naidan-Gas-Station-Photo-or-CCTV-Angle/blob/main/LICENSE
- Checksums SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Gas-Station-Photo-or-CCTV-Angle/blob/main/SHA256SUMS.txt
- Descarga version Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-Gas-Station-Photo-or-CCTV-Angle/resolve/main/gasstationconcept_krea2--v3482071.safetensors?download=true
- Descarga version MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-Gas-Station-Photo-or-CCTV-Angle/resolve/main/gasstationconcept_moss--v3498647.safetensors?download=true
- Portfolio de Naidan: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Serie "Scenes": https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes
- Subserie "Transit & passageways": https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes/scenes-transit
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadisticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3059881
- Version Krea 2 en el portfolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3482071
- Version MOSS Image en el portfolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3498647
- Listado original en Civitai: https://civitai.com/models/3059881
- Version Civitai Krea 2: https://civitai.com/models/3059881?modelVersionId=3482071
- Version Civitai MOSS Image: https://civitai.com/models/3059881?modelVersionId=3498647
- Ejemplos en Civitai: https://civitai.com/images/150896039, https://civitai.com/images/150896048, https://civitai.com/images/150896059, https://civitai.com/images/149714736, https://civitai.com/images/149714733
- Coleccion HF "Naidan 05 Scenes": https://huggingface.co/collections/Rupert-Griffin12/naidan-05-scenes-6b339ce32304652f8bc89099
- Obras relacionadas: https://huggingface.co/Rupert-Griffin12/Naidan-Sleeper-Train, https://huggingface.co/Rupert-Griffin12/Naidan-Elevator-Interior, https://huggingface.co/Rupert-Griffin12/Naidan-Underground-Parking
