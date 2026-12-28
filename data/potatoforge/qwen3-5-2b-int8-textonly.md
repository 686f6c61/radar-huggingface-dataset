# PotatoForge/qwen3.5-2b-int8-textonly

## Resumen

`PotatoForge/qwen3.5-2b-int8-textonly` es una cuantizacion en INT8 del modelo Qwen3.5-2B, derivada a su vez del fichero INT8 de Winnougan, pensada exclusivamente como text encoder para el pipeline de generacion de imagenes MOSS-Image en ComfyUI. El autor ha eliminado la torre de vision y la cabeza MTP (no necesarias para codificar un prompt) y ha almacenado la tabla de tokens en INT8 ConvRot en lugar de BF16, reduciendo el peso del fichero de 2.75 GiB a 1.81 GiB (2.95 GB a 1.95 GB) sin modificar los 751 tensores restantes del modelo de lenguaje.

El modelo no funciona de forma autonoma con MOSS-Image: requiere el adaptador 2B del proyecto MOSS-Image Smaller Encoder (`moss_qwen35_2b_to_9b_1600_train.safetensors`), que proyecta las representaciones del encoder de 2B hacia el espacio del encoder 9B original. Con ese adaptador y el nodo de ComfyUI correspondiente, permite sustituir un text encoder de mayor tamano en flujos de generacion de imagen con requisitos de VRAM reducidos, algo relevante en GPU de consumo como una GTX 1660 Super de 6 GB.

Es una publicacion reciente (28 de diciembre de 2026) con 0 descargas y 0 likes en el momento de la consulta, orientada a un nicho concreto: usuarios de ComfyUI que quieren ejecutar MOSS-Image con encoders ligeros cuantizados a INT8 y mantener calidad cercana al encoder original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Qwen3.5-2B, recortado (sin torre de vision ni cabeza MTP), cuantizado en INT8 con esquema ConvRot |
| Parametros totales | No disponible de forma explicita; el repo ocupa 1.9 GB y el fichero de pesos 1.81 GiB en INT8 |
| Parametros activos | No procede (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (ConvRot) para la tabla de tokens; el resto de tensores del LM son identicos byte a byte a los del fichero INT8 de Winnougan |
| Idiomas soportados | No disponibles (la model card solo menciona seis prompts en ingles en las pruebas de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`qwen3.5_2b_int8_convrot_textonly.safetensors`) |
| Modelo base | Qwen/Qwen3.5-2B |
| Tamano del fichero | 1.81 GiB (1.95 GB) |
| Uso previsto | Text encoder para MOSS-Image via adaptador 2B en ComfyUI |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B (equipo Qwen, Apache 2.0) y hereda la cuantizacion INT8 ConvRot publicada por Winnougan en `Qwen-3.5-INT8-Convrot-Comfy`. Sobre esa base, PotatoForge aplica dos cambios: elimina la torre de vision y la cabeza MTP (Multi-Token Prediction), ninguna de las cuales se usa para codificar prompts de texto, y reempaqueta la tabla de embeddings de tokens en INT8 ConvRot en lugar de BF16. Los 751 tensores restantes del modelo de lenguaje se conservan sin cambios respecto al fichero de Winnougan.

No hay entrenamiento nuevo ni ajuste fino: se trata de una transformacion de empaquetado y recorte de pesos. Segun el autor, en una bateria de 60 prompts adicionales la salida del adaptador cambio un 0.25 % y el error frente al encoder 9B se mantuvo en 0.495, medido con un adaptador 2B mas reciente y aun no publicado. No hay datos sobre numero de tokens de entrenamiento ni composicion del dataset, ya que no se entrena ningun componente nuevo en este fichero.

## Capacidades

- Codificacion de texto (text encoding) para prompts de generacion de imagen en MOSS-Image mediante el adaptador 2B.
- No admite entradas de imagen: la torre de vision ha sido eliminada y ComfyUI mostrara avisos de pesos ausentes para `visual...`, que son esperados.
- Uso en ComfyUI: se carga con el nodo Load CLIP con type `moss_image` y se conecta al nodo MOSS Smaller Encoder Adapter.
- Compatibilidad con el pipeline MOSS-Image SFT Mixed INT8 W4 (`moss_image_sft_mixed_w4a8gptq_int8_v3`) y LoRAs de 8 pasos, segun la configuracion de prueba del autor.
- Capacidades conversacionales, de razonamiento, de codigo o de tool calling: no disponibles ni documentadas; el fichero esta orientado exclusivamente a la funcion de text encoder.
- Capacidad de lettering (renderizado de texto en imagen): limitada; el autor senala que tanto el fichero original como este fallan por igual en el signo "FRESH SOUP TODAY", atribuido al uso de un encoder 2B en lugar de 9B.

## Casos de uso

- Generacion de imagen en ComfyUI con VRAM limitada: sustituir un text encoder de mayor tamano por este fichero INT8 de 1.81 GiB junto al adaptador 2B, manteniendo la calidad visual cercana al encoder 9B en escenas cotidianas (testado en una GTX 1660 Super de 6 GB).
- Flujos de MOSS-Image con LoRAs de pocos pasos: el autor lo ha probado con el LoRA de 8 pasos en rango 4 de kefallrain a 1.0, CFG 1 y euler/simple, por lo que encaja en pipelines de inferencia rapida.
- Prototipado de prompts en equipos modestos: elaborar y ajustar prompts de texto sin cargar el encoder 9B completo, gracias a que el fichero pesa aproximadamente un tercio menos que la variante INT8 original de Winnougan (1.81 GiB frente a 2.75 GiB).
- Despliegue de nodos ComfyUI en entornos de servidor con varios flujos: el ahorro de ~0.94 GiB por fichero libera memoria gobernada en el nodo Load CLIP, util cuando se encadenan pipelines de imagen y video.
- Comparacion A/B de calidad de encoder: el autor lo emplea para medir la diferencia frente al encoder 9B (error 0.495 estable) y frente al fichero INT8 original (cambio del 0.25 % en 60 prompts), util como referencia interna de regresiones.
- Investigacion sobre recorte de pesos en encoders multimodales: el fichero documenta la eliminacion de torre de vision y cabeza MTP sin impacto medible en la codificacion de prompts, una linea de experimentacion reutilizable para otros encoders de pipelines de difusion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de texto (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las unicas metricas son de comparacion de imagen y pesos:

| Metric | Valor |
|---|---|
| Tamano (Winnougan INT8) | 2.75 GiB (2.95 GB) |
| Tamano (este fichero) | 1.81 GiB (1.95 GB) |
| Cambio en salida del adaptador (60 prompts) | 0.25 % |
| Error frente al encoder 9B (60 prompts) | 0.495 (sin cambios) |
| Pruebas de imagen | 6 prompts en ingles, 1 seed por prompt |

## Requisitos de hardware

- Fichero de pesos: 1.81 GiB (1.95 GB) en disco; el repo ocupa 1.9 GB.
- VRAM para inferencia: memoria pico no medida por el autor; hay que sumar el fichero de pesos y el adaptador 2B mas el modelo de imagen y el adaptador W4 del pipeline MOSS-Image.
- GPU probada: GTX 1660 Super de 6 GB, ejecutando MOSS-Image completo con este fichero y el LoRA de 8 pasos.
- Cabe en GPU de consumo: confirmado en GTX 1660 Super 6 GB; no hay datos sobre GTX 1060, RTX 3060 u otras capacidades menores.
- Opciones de despliegue: ComfyUI con el nodo Load CLIP (type `moss_image`) mas el nodo comunitario MOSS Smaller Encoder Adapter (`ComfyUI/models/text_encoders/` y `ComfyUI/models/moss_encoder_adapters/`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el fichero es un text encoder recortado sin cabeza de lenguaje completa.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Tamano fichero | Vision | Licencia | Uso |
|---|---|---|---|---|
| `PotatoForge/qwen3.5-2b-int8-textonly` | 1.81 GiB (1.95 GB) | No | Apache 2.0 | Text encoder MOSS-Image con adaptador 2B |
| `Winnougan/qwen3.5_2b_int8_convrot` | 2.75 GiB (2.95 GB) | Si | Apache 2.0 | Encoder INT8 completo para ComfyUI |
| `PotatoForge/qwen3.5-0.8b-int8-convrot` | 0.72 GiB | No disponible | No disponible | Alternativa mas ligera, peor en lettering |
| `Qwen/Qwen3.5-2B` (base) | No disponible | Si (modelo completo) | Apache 2.0 | Modelo base 2B sin cuantizar |

El fichero de este repo reduce un 34 % el tamano respecto a la variante INT8 de Winnougan y un 60 % respecto a la alternativa de 0.8B que el propio autor desaconseja para tareas de rotulacion, segun su model card. Frente al base Qwen3.5-2B, la diferencia practica es el recorte de vision y MTP y la cuantizacion INT8; el autor no reporta degradacion medible del encoder con el adaptador.

## Limitaciones y advertencias

- No funciona solo con MOSS-Image: necesita obligatoriamente el adaptador 2B (`moss_qwen35_2b_to_9b_1600_train.safetensors`) y el nodo MOSS Smaller Encoder Adapter.
- No admite entradas de imagen; la torre de vision fue eliminada. ComfyUI emitira avisos de pesos ausentes (`visual...`) que son esperados.
- El adaptador 2B es experimental y el autor advierte de diferencias frente al encoder 9B original, especialmente en lettering.
- Las verificaciones visuales cubren solo seis prompts en ingles con una semilla cada una; no hay evaluacion sistematica ni multilingue.
- La memoria pico no ha sido medida y las pruebas se limitaron a MOSS-Image.
- Funciona peor en lettering que el encoder 9B: tanto el fichero original de Winnougan como este fallan en el rotulo "FRESH SOUP TODAY".
- Publicacion con 0 descargas y 0 likes; no hay evidencia externa de uso en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el pipeline completo exige respetar ademas las licencias del adaptador, del modelo de imagen y de los LoRAs empleados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PotatoForge/qwen3.5-2b-int8-textonly
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Cuantizacion INT8 original: https://huggingface.co/Winnougan/Qwen-3.5-INT8-Convrot-Comfy
- Adaptador MOSS-Image Smaller Encoder (repo): https://github.com/bakapotatolord/moss-image-smaller-encoder
- Descarga del adaptador 2B: https://github.com/bakapotatolord/moss-image-smaller-encoder/releases/download/adapter-1600-train/moss_qwen35_2b_to_9b_1600_train.safetensors
- Variante 0.8B: https://huggingface.co/PotatoForge/qwen3.5-0.8b-int8-convrot
- Modelo de imagen empleado en las pruebas: https://huggingface.co/PotatoForge/Moss-Image-SFT-Mixed-INT8-W4-Quants
- LoRA de 8 pasos: https://civitai.com/models/3077665/moss-image-sft-mini-turbo-loras-348-steps?modelVersionId=3528353
