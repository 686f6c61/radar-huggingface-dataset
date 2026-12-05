# WepeNerd/LTX-Ripple

## Resumen

LTX Ripple es un adaptador LoRA de tipo IC-LoRA (in-context LoRA) desarrollado por el usuario WepeNerd para el modelo de generacion de video Lightricks/LTX-2.5. Su funcion es la edicion de video guiada por el primer fotograma: el usuario edita una sola imagen (el primer frame del clip) y el adaptador propaga ese cambio de forma coherente a lo largo de toda la secuencia, respetando el movimiento, la iluminacion, el ritmo y la composicion del video original. La tecnica se denomina en la model card "First Frame All Frames" (FFAF).

El modelo resuelve un problema concreto del flujo de posproduccion: aplicar cambios visuales globales (efectos, retexturizado, cambio de vestuario, iluminacion, estilo) sin rehacer el video desde cero ni rotoscopiar fotograma a fotograma. Al ser un adaptador sobre LTX-2.5, hereda la arquitectura y las capacidades del modelo base y se distribuye como un fichero de pesos pequeno (repositorio de 0,9 GB) que se carga junto al checkpoint principal.

Es relevante porque el pipeline declarado es video-to-video y el adaptador funciona incluso sin prompt de texto, lo que lo hace util en flujos de ComfyUI orientados a VFX, archviz y edicion de personajes. La licencia es la LTX-2.x Community License Agreement, derivada de la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (IC-LoRA) sobre el modelo de difusion de video Lightricks/LTX-2.5; arquitectura del base no detallada en la informacion disponible |
| Parametros totales | no disponible (adaptador LoRA; el repositorio ocupa 0,9 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende de la ventana de frames de LTX-2.5) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el prompt es opcional y en ingles en el flujo por defecto) |
| Licencia | ltx-2-community-license-agreement (LTX-2.x Community License Agreement) |
| Formato de pesos | no disponible de forma explicita; libreria declarada comfyui (compatible con safetensors en el ecosistema ComfyUI) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de bajo rango que se aplica sobre el modelo base LTX-2.5 de Lightricks. La variante IC-LoRA (in-context LoRA) condiciona la generacion mediante un contexto visual de referencia: en este caso, el primer fotograma editado actua como senal de control y el adaptador aprende a propagar esa edicion al resto de la secuencia, manteniendo la coherencia temporal con el video de entrada. El pipeline declarado es video-to-video y el adaptador se integra en el ecosistema ComfyUI-LTXVideo.

No se dispone de informacion sobre el numero de tokens o clips de entrenamiento, la composicion del dataset, ni sobre si se emplearon tecnicas de RLHF o DPO (no aplicables habitualmente a modelos de difusion de video). La model card unicamente documenta el uso: fuerza recomendada de 1,35, un prompt por defecto orientado a preservar movimiento y composicion del video de referencia, y la posibilidad de anadir una descripcion breve del cambio realizado en el primer frame para ediciones dificiles.

## Capacidades

- Propagacion de ediciones del primer fotograma al resto del video (First Frame All Frames), manteniendo movimiento, timing y movimiento de camara del clip original.
- Edicion de video sin prompt: el adaptador puede operar solo con el primer frame editado como senal de control.
- Adicion de efectos especiales y VFX coherentes a lo largo de la secuencia, incluso con cortes de camara.
- Cambio de iluminacion, hora del dia y fuentes de luz, con reaccion de la escena a las nuevas fuentes.
- Retexturizado y aplicacion de materiales sobre modelos 3D sin textura (flujos de archviz y clay renders).
- Cambio de estilo global o selectivo sobre un unico actor.
- Cambio de vestuario, atributos de personaje, fondo y clima.
- Sustitucion de caras y de objetos, adicion y eliminacion de elementos.
- Reemplazo de titulos y logotipos.
- Nitidez y desenfoque: si el primer frame editado es mas nitido, el video completo tiende a agudizarse.
- Integracion en ComfyUI mediante la libreria comfyui y los nodos de ComfyUI-LTXVideo.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).

## Casos de uso

- Posproduccion de VFX: se edita el primer fotograma para anadir fuego, humo o particulas y el adaptador propaga el efecto de forma consistente a traves de cortes de camara, evitando rotoscopia manual.
- Archviz y visualizacion arquitectonica: a partir de un render 3D sin textura y un primer frame texturizado, el adaptador aplica materiales y texturas al resto del recorrido de camara.
- Cambio de iluminacion y hora del dia: se modifica la luz en el primer frame y la escena completa reacciona, incluyendo la coherencia de las nuevas fuentes de luz cuando la camara gira.
- Vestuario y estilismo digital: sustitucion de ropa en un clip manteniendo la reaccion de las prendas al movimiento e interaccion del actor.
- Face swap y sustitucion de actores: se reemplaza el rostro o el interprete en el primer frame y el nuevo rostro sigue el movimiento original del video.
- Previsualizacion de VFX con actor sobre croma: un actor rodado en verde puede conducir el movimiento de un modelo CGI que se sustituye mediante la edicion del primer frame.
- Rebranding de contenido: sustitucion de titulos y logotipos en piezas ya rodadas sin regrabar el material.
- Cambio de estilo de una sola figura: aplicar un tratamiento estetico a un unico actor sin alterar el resto de la escena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; depende del checkpoint LTX-2.5, la resolucion y el numero de frames, no solo del adaptador (0,9 GB).
- GPU recomendadas: no especificadas. Al tratarse de un adaptador sobre un modelo de difusion de video, se requiere una GPU capaz de ejecutar LTX-2.5 a la resolucion y longitud de clip deseadas.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; condicionada por los requisitos del modelo base y de ComfyUI.
- Opciones de despliegue: ComfyUI con la libreria comfyui y los nodos ComfyUI-LTXVideo. Otros runners (vLLM, llama.cpp, Ollama, TGI) no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La model card indica que los resultados dependen del checkpoint LTX-2.5, la resolucion, el numero de frames, los ajustes del sampler y el hardware disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LTX Ripple (WepeNerd) | IC-LoRA | LTX-2.5 | Edicion de video por propagacion del primer frame | LTX-2.x Community License | Hugging Face, 152 descargas, 88 likes |
| LTX-2.5 (Lightricks) | Modelo base de difusion de video | - | Generacion y edicion de video | LTX-2.x Community License | Hugging Face |
| Otros IC-LoRA sobre LTX-2.5 | IC-LoRA | LTX-2.5 | Distintas tareas de edicion condicionada | Segun autor | Ecosistema ComfyUI |

No se dispone de datos de rendimiento comparativo ni de especificaciones de alternativas equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- El primer frame es la senal de control clave: si la edicion de esa imagen es ambigua o incoherente, la propagacion falla.
- Ediciones muy agresivas requieren mayor fuerza de LoRA (por encima de 1,35) y un prompt mas explicito; fuerzas excesivas alteran contenido que deberia permanecer intacto.
- Cambios muy grandes, oclusiones severas, movimiento rapido o contenido ausente en el video original reducen la consistencia temporal.
- Los resultados dependen del checkpoint LTX-2.5, la resolucion, el numero de frames, los ajustes del sampler y el hardware, por lo que no son reproducibles de forma universal.
- Riesgo de artefactos y de deriva temporal en secuencias largas o con multiples cortes; no se documentan sesgos especificos del adaptador.
- Uso comercial sujeto a la LTX-2.x Community License Agreement y a la LTX Acceptable Use Policy del modelo base; es imprescindible revisar ambas antes de desplegar en produccion.
- Uso de face swap y sustitucion de personas: requiere consentimiento y cumple la politica de uso aceptable del modelo base.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento textual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WepeNerd/LTX-Ripple
- Modelo base LTX-2.5: https://huggingface.co/Lightricks/LTX-2.5
- Licencia LTX-2.x: https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2_x
- Politica de uso aceptable de LTX: https://static.lightricks.com/legal/ltx-acceptable-use-policy.pdf
- ComfyUI-LTXVideo: https://github.com/Lightricks/ComfyUI-LTXVideo
- Perfil del autor: https://huggingface.co/WepeNerd
