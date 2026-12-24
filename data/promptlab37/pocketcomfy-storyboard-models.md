# Promptlab37/PocketComfy-storyboard-models

## Resumen

PocketComfy-storyboard-models es un repositorio publicado por Promptlab37 que agrupa dos GGUF derivados de Huihui-Qwen3-VL-8B-Instruct-abliterated, un modelo multimodal de 8.190.735.360 parametros, mas un LoRA para MiniMax H3 Image. Los dos GGUF son fine-tunes con LoRA fusionados y cuantizados a Q6_K, pensados para la app Android PocketComfy y su tarjeta "Film from storyboard": uno lee hojas de storyboard (paneles, duracion, dialogo) y el otro redacta los prompts por plano para MiniMax H3.

El repositorio esta orientado a un flujo concreto de ComfyUI: los GGUF se cargan mediante el node pack MiniMax-H3-Prompt-Rewriter-ComfyUI y el LoRA se aplica sobre MiniMax H3 Image para dibujar hojas de storyboard de 2x2 a 3x3 paneles. La licencia es Apache-2.0 para los GGUF y los derivados heredados del modelo base, mientras que el LoRA de H3 Image queda sujeto a la MiniMax-H3-Image Community License Agreement.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; derivado de Qwen3-VL-8B-Instruct (transformer multimodal con vision) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q6_K para los GGUF; safetensors para el LoRA |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (GGUF); MiniMax-H3-Image Community License Agreement (LoRA `PromptLab_H3Image_Storyboard_v1.safetensors`) |
| Formato de pesos | GGUF y safetensors |

## Arquitectura y entrenamiento

Los dos GGUF (`SbReader-v1-Q6_K.gguf` y `SbWriter-v6-Q6_K.gguf`) parten de Huihui-Qwen3-VL-8B-Instruct-abliterated, un modelo Qwen3-VL de 8B con capacidad de vision y lenguaje, en su version abliterated publicada por huihui-ai. Sobre esa base se entrenaron adaptadores LoRA especificos para tareas de storyboard: lectura de hojas de paneles, duracion y dialogo (SbReader) y redaccion de prompts por plano para MiniMax H3 (SbWriter). Los adaptadores se fusionaron con el modelo base y se cuantizaron a Q6_K. SbReader incluye ademas un fichero de proyeccion multimodal (`mmproj-SbReader-v1.gguf`) necesario para entrada de imagen.

El LoRA `PromptLab_H3Image_Storyboard_v1.safetensors` no deriva de Qwen3-VL, sino de MiniMax-H3-Image, y modifica ese modelo de difusion para generar hojas de storyboard completas a partir de un plan escrito. Los detalles sobre datos de entrenamiento, numero de tokens, composicion del dataset y uso de RLHF o DPO no estan disponibles en la informacion proporcionada.

## Capacidades

- Lectura de hojas de storyboard: identificacion de paneles, orden, duracion y dialogo (SbReader, con soporte de imagen via mmproj).
- Redaccion de prompts por plano para MiniMax H3 a partir del storyboard leido (SbWriter).
- Generacion de imagenes de storyboard de 2x2 a 3x3 paneles sobre MiniMax H3 Image mediante el LoRA (experimental; algunos paneles pueden requerir redibujado).
- Flujo conversacional: el repositorio esta etiquetado como `conversational`.
- Multimodalidad (vision-lenguaje) heredada del modelo base Qwen3-VL-8B-Instruct-abliterated.
- Integracion con ComfyUI mediante el node pack MiniMax-H3-Prompt-Rewriter-ComfyUI y consumo desde la app Android PocketComfy.
- Soporte de tool calling, agentes o multi-step reasoning: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de storyboard a prompts: a partir de una hoja escaneada o dibujada, SbReader extrae paneles, duraciones y dialogo, y SbWriter genera prompts listos para MiniMax H3, lo que permite encadenar la preproduccion audiovisual sin intervencion manual.
- Preproduccion de video generativo en ComfyUI: el par de modelos se integra en el node pack de reescritura de prompts, de modo que el flujo de trabajo recibe la hoja y devuelve los prompts por plano en la misma sesion de ComfyUI.
- Generacion de storyboards completos localmente: con el LoRA de H3 Image sobre `minimax_h3_image_pruned_int8_convrot` (strength 1.0, 6 pasos, CFG 1, euler/simple) se dibuja una hoja de 2x2 a 3x3 paneles a partir de un plan escrito, util para prototipar escenas antes de producir.
- Correccion parcial de paneles: la app PocketComfy permite redibujar un solo panel cuando el resultado del LoRA es defectuoso, lo que hace viable un ciclo iterativo de storyboard.
- Aplicacion movil de creacion audiovisual: los GGUF Q6_K estan pensados para cargarse en la app Android PocketComfy (carpetas `models/LLM/sbreader/` y `models/LLM/sbwriter/`), lo que permite trabajar con lectura y escritura de storyboard desde un dispositivo.
- Prototipado de guiones ilustrados: el modelo base Qwen3-VL permite extraer informacion textual y visual de hojas de storyboard en idiomas que soporte el modelo base, aunque los idiomas concretos no estan documentados aqui.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Los dos modelos GGUF pesan en total alrededor de 14,9 GB en el repositorio, junto con el LoRA en safetensors; el peso de inferencia de cada GGUF Q6_K de 8B se situa empiricamente en el rango de 6-7 GB por fichero, aunque el dato exacto no esta disponible.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible en la informacion proporcionada; el uso previsto es la app Android PocketComfy.
- Opciones de despliegue: ComfyUI con el node pack MiniMax-H3-Prompt-Rewriter-ComfyUI, y la app PocketComfy en Android. Otros motores (vLLM, llama.cpp, Ollama, TGI) no estan documentados en la ficha.
- Latencia y throughput: no disponible.
- Para el LoRA de H3 Image: se indica una configuracion de 6 pasos, CFG 1, euler/simple y strength 1.0 sobre `minimax_h3_image_pruned_int8_convrot`; no se dan cifras de tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PocketComfy-storyboard-models (SbReader/SbWriter) | 8,19B | No disponible | Storyboard a prompts MiniMax H3, GGUF Q6_K | Apache-2.0 | Hugging Face, uso en PocketComfy y ComfyUI |
| Huihui-Qwen3-VL-8B-Instruct-abliterated (base) | 8B | No disponible | Vision-lenguaje generica, abliterated | No disponible | Hugging Face |
| MiniMax H3 Image (+ LoRA PromptLab H3Image Storyboard) | No disponible | No disponible | Generacion de imagenes de storyboard | MiniMax-H3-Image Community License | ComfyUI, PocketComfy |
| No disponible | - | - | - | - | - |

## Limitaciones y advertencias

- El LoRA de H3 Image es experimental: el propio autor advierte de que algunos paneles pueden necesitar correccion y recomienda redibujar paneles individuales.
- El LoRA de H3 Image no hereda Apache-2.0, sino la MiniMax-H3-Image Community License Agreement, que limita el territorio de uso e incluye una politica de uso aceptable; hay que leerla antes de usarlo.
- Los GGUF derivan de un modelo abliterated, lo que puede relajar filtros de seguridad del modelo original y aumentar el riesgo de salidas no deseadas.
- El autor declara que el usuario es responsable del uso de las salidas.
- Riesgo de alucinacion en la lectura de storyboards y en la redaccion de prompts: no se documentan mecanismos de verificacion ni metricas de precision.
- No se documentan idiomas soportados ni longitud de contexto, lo que limita el uso multilingue sin pruebas previas.
- Los nombres de fichero y carpetas deben respetarse exactamente (`models/LLM/sbreader/`, `models/LLM/sbwriter/`, `models/loras/h3image/`), porque la app localiza los modelos por nombre.
- El repositorio tiene 0 likes y 1009 descargas en el momento de la consulta; la validacion comunitaria es escasa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Promptlab37/PocketComfy-storyboard-models
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3-VL-8B-Instruct-abliterated
- App PocketComfy: https://github.com/Promptlab37/PocketComfy
- Node pack de ComfyUI: https://github.com/pytraveler/MiniMax-H3-Prompt-Rewriter-ComfyUI
- Licencia del LoRA: h3image_storyboard/LICENSE-MiniMax-H3-Image.txt (incluida en el repositorio)
- Aviso del LoRA: h3image_storyboard/NOTICE (incluido en el repositorio)
