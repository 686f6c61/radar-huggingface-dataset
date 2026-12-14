# Winnougan/la-famiglia-all-my-w3a8-w5a8-convrot-quants-for-Comfy

## Resumen

La Famiglia es una coleccion de text encoders cuantizados en formato unico para ComfyUI, publicada por el usuario Winnougan en Hugging Face. Los archivos derivan de modelos base de gran tamano (Qwen3.8-27B abliterated y Gemma 4 12B) y se han comprimido a 3 y 5 bits por peso (w3a8 y w5a8) mediante el layout ConvRot de comfy-kitchen, con activaciones de 8 bits. El objetivo es reducir el espacio en disco y el consumo de RAM de sistema para flujos de generacion de imagen en ComfyUI, a costa de una perdida de calidad que el autor califica de experimental.

El repositorio ocupa 380 GB e incluye checkpoints en safetensors que se cargan como CLIP/text encoder en ComfyUI. No es un modelo entrenado desde cero ni un lanzamiento de laboratorio: es un empaquetado de cuantizacion derivado, con instrucciones de parcheo manual para registrar los formatos w3a8_int8 y w5a8_int8 en el nucleo de ComfyUI. Su relevancia es practica para usuarios de ComfyUI que necesitan encajar encoders de 12B y 27B en equipos con VRAM y RAM limitadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelos base Qwen3.8-27B y Gemma 4 12B; cuantizacion ConvRot) |
| Parametros totales | 27B (Qwen3.8) y 12B (Gemma 4) segun archivo base |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | w3a8 (3 bits pesos, 8 bits activaciones), w5a8 (5 bits pesos, 8 bits activaciones); grupo 16, ConvRot grupo 256; escala por grupo en FP8 y escala por canal en FP32 |
| Idiomas soportados | en (segun model card) |
| Licencia | apache-2.0 en metadatos; la model card indica "other / see-base-models" y que cada archivo sigue la licencia de su modelo base |
| Formato de pesos | safetensors (single-file, layout AsymW4A8Int8Layout de comfy-kitchen) |

## Arquitectura y entrenamiento

Los archivos no son modelos entrenados por el autor, sino derivados cuantizados de checkpoints existentes. El archivo principal de Qwen parte de huihui-ai/Huihui-Qwen3.8-27B-abliterated (un modelo abliterated, es decir, con las direcciones de rechazo eliminadas del espacio de activaciones). El archivo de Gemma 4 12B parte de un checkpoint Gemma 4 cuyo enlace exacto la model card deja pendiente de anadir.

La cuantizacion usa el layout AsymW4A8Int8Layout de comfy-kitchen a anchos de 3 y 5 bits. El ancho se infiere del tamano de fila empaquetado (3K/8 o 5K/8 bytes), por lo que el checkpoint no necesita metadatos adicionales. w3a8 emplea un codebook Lloyd-Max de 8 entradas; w5a8 usa niveles uniformes sin codebook. El grupo es de 16, el grupo ConvRot de 256, con escala por grupo en FP8 y escala por canal en FP32, y activaciones de 8 bits. No hay datos de entrenamiento, RLHF ni DPO asociados a estos archivos: son conversiones post-hoc.

## Capacidades

- Generacion de texto y descripciones (captioning) de imagenes dentro de flujos de ComfyUI, segun las pruebas informales del autor.
- Funciona como text encoder / CLIP en ComfyUI mediante el nodo CLIPLoader.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (la model card declara solo en).
- Capacidad especial: cuantizacion de pesos a 3 y 5 bits con activaciones de 8 bits para reducir disco y RAM de sistema.

## Casos de uso

- Captioning de imagenes en ComfyUI: el autor probo el archivo Qwen3.8 27B w3a8 en una tarea de captioning nocturno y obtuvo salidas coherentes y conscientes de la imagen, con errores en detalles finos (logos, gestos, color de coche).
- Upsampling de prompts: el archivo Qwen3.5 9B w3a8 (fine-tune de prompt-upsampler) genero descripciones que coincidian con la imagen y se detuvo por si solo.
- Flujos de generacion de imagen con RAM limitada: el archivo de 27B se carga en aproximadamente 16 GB en ComfyUI, lo que permite usarlo en equipos con 32 GB o mas de RAM de sistema.
- Reduccion de huella en disco en pipelines de ComfyUI: los w3a8 y w5a8 son mas pequenos que los w4a8 y w6a8 publicados, utiles cuando el almacenamiento es la restriccion.
- Pruebas de calidad de cuantizacion: el autor pide resultados de perplejidad a quien los ejecute, por lo que el repositorio sirve como banco de pruebas para evaluar el impacto de 3 y 5 bits.
- Integracion en workflows existentes de ComfyUI: basta con colocar el archivo en `ComfyUI/models/text_encoders/` y cargarlo con CLIPLoader tras aplicar el parche de registro de formatos.
- Evaluacion comparativa de encoders en produccion de imagen: permite comparar Qwen3.8 27B y Gemma 4 12B en el mismo pipeline con distintos niveles de compresion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que no hay numeros de perplejidad y que las pruebas realizadas son informales (comparacion visual de captions en una foto nocturna).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el autor advierte que en GPUs pre-Blackwell ComfyUI puede desquantizar a BF16 en tiempo de ejecucion, por lo que la VRAM no se reduce necesariamente.
- El archivo Qwen3.8-27B ocupa aproximadamente 16 GB al cargarse en ComfyUI.
- RAM de sistema: se recomienda 32 GB o mas para el archivo de 27B, que consume mucha RAM al transmitir pesos.
- GPU recomendadas: no disponible; las rutas fusionadas nativas dependen de la GPU y de la build de comfy-kitchen.
- Cabe en GPU consumer: no disponible; depende de la desquantizacion a BF16.
- Opciones de despliegue: ComfyUI con nodo CLIPLoader y comfy-kitchen con soporte de argumento `bits` en `AsymW4A8Int8Layout.quantize`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| La Famiglia w3a8/w5a8 (este repo) | 27B / 12B base | no disponible | w3a8, w5a8 ConvRot | apache-2.0 en metadatos; base manda | Hugging Face, 380 GB repo |
| w4a8 / w6a8 de comfy-kitchen | mismos bases | no disponible | w4a8, w6a8 | segun base | mencionados como alternativa mas segura |
| int8_convrot | mismos bases | no disponible | int8 | segun base | mencionado como opcion recomendada si hay espacio |
| Huihui-Qwen3.8-27B-abliterated | 27B | no disponible | BF16 original | Apache-2.0 segun model card | Hugging Face |

## Limitaciones y advertencias

- Calidad experimental: el autor no ha ejecutado evaluacion formal de perplejidad para los w3a8; recomienda w4a8 o int8_convrot si hay espacio.
- Errores en detalles finos observados en Qwen3.8 27B w3a8: logos de valla mal leidos, gesto de paz confundido con senalar, color de coche incorrecto; no se ha determinado si es perdida por 3 bits o alucinacion ordinaria.
- Requiere parche manual de ComfyUI (`comfy/ops.py` y `comfy/quant_ops.py`) para registrar w3a8_int8 y w5a8_int8; sin el, la carga falla con `KeyError: 'w3a8_int8'`. Un `git pull` puede entrar en conflicto con las ediciones locales.
- En GPUs pre-Blackwell puede desquantizar a BF16 en runtime: ahorra disco y RAM de sistema, no necesariamente velocidad ni VRAM.
- El archivo de 27B consume mucha RAM de sistema al transmitir pesos; se recomienda 32 GB o mas.
- Licencias derivadas: cada archivo sigue la licencia de su modelo base; el enlace exacto del checkpoint Gemma 4 12B esta pendiente en la model card, por lo que conviene revisar los terminos de Gemma antes de reutilizar o redistribuir.
- El modelo base Qwen es abliterated, lo que puede afectar a comportamientos de rechazo y seguridad.
- Idiomas: la model card declara solo ingles.
- Contexto: no disponible en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Winnougan/la-famiglia-all-my-w3a8-w5a8-convrot-quants-for-Comfy
- Modelo base Qwen: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- comfy-kitchen: https://github.com/Comfy-Org/comfy-kitchen
- Starnodes en GitHub: https://github.com/Starnodes2024
- Aksu en Civitai: https://civitai.red/user/Addictedd/models
