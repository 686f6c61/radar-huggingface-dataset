# Ouinche/diffusionbear-moebius-erase-fp16

## Resumen

Ouinche/diffusionbear-moebius-erase-fp16 es un checkpoint de Moebius (desarrollado por HUSTVL y vivo AI Lab) convertido a FP16 en formato safetensors para su uso en DiffusionBear, el estudio de generación de imágenes local y offline para Apple Silicon basado en MLX. El modelo no es un entrenamiento nuevo: se trata de una conversión del checkpoint general `pretrained/diffusion_pytorch_model.bin` (revisión `084ddbf609ca74d06ed3e2552341c52825415a5b`) cargado con el loader weights-only de PyTorch, convertido a float16 y exportado como safetensors.

Su función principal en DiffusionBear v0.5.6 es la herramienta Remove Object (Erase): el usuario pinta una máscara sobre el objeto que quiere eliminar y Moebius regenera únicamente la región pintada, que se recompone sobre la imagen original de forma que los píxeles fuera de la máscara permanecen idénticos bit a bit. Es relevante para desarrolladores y artistas que trabajan en edición de imagen sobre Mac sin depender de la nube ni de Python.

El repositorio ocupa 0,9 GB y no incluye los pesos del VAE, que DiffusionBear obtiene por separado de `madebyollin/sdxl-vae-fp16-fix` (licencia MIT). El modelo se publica bajo la licencia HUSTVL License 1.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de difusión; checkpoint de Moebius, pipeline image-to-image) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (modelo de imagen) |
| Tipos de cuantización | FP16 (safetensors float16); sin cuantizaciones adicionales publicadas |
| Idiomas soportados | No disponible (modelo de imagen, sin idioma textual asociado) |
| Licencia | HUSTVL License 1.0 (`hustvl-license-1.0`) |
| Formato de pesos | safetensors (float16) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de Moebius (tipo de red, número de bloques, mecanismo de atención ni tamaño). Se sabe que es un modelo de difusión orientado a image-to-image, base de la herramienta Erase de DiffusionBear, y que en el proceso de conversión se eliminaron los contadores de entrenamiento de batch normalization. El modelo no fue reentrenado durante la conversión.

La conversión partió del checkpoint general `pretrained/diffusion_pytorch_model.bin` de la revisión `084ddbf609ca74d06ed3e2552341c52825415a5b` de `hustvl/Moebius`, cargado con el loader weights-only de PyTorch, convertido a float16 y exportado a safetensors. No se dispone de información sobre el dataset de entrenamiento, el número de tokens o pasos, ni sobre el uso de RLHF/DPO (no aplicable o no disponible). Los pesos del VAE se distribuyen por separado desde `madebyollin/sdxl-vae-fp16-fix`.

## Capacidades

- Generación de imagen por difusión en modo image-to-image sobre regiones enmascaradas (inpainting/erase).
- Eliminación de objetos (Remove Object / Erase): regenera el área pintada y recompone la imagen manteniendo intactos los píxeles fuera de la máscara.
- Ejecución local y offline en Apple Silicon mediante MLX, sin PyTorch ni Python en el flujo de usuario final.
- Inferencia en FP16 con 20 pasos DDIM y guidance 2.5 (configuración de los ejemplos publicados).
- No se documentan capacidades de texto, razonamiento, código, matemáticas, visión descriptiva, tool calling, agentes ni multilingüismo; es un modelo específicamente de edición de imagen.

## Casos de uso

- Limpieza de fotografías de paisaje: eliminar objetos pequeños como barcos lejanos, pájaros o postes con máscaras de cobertura baja (1-3 % del encuadre), donde los ejemplos publicados reportan resultados limpios en torno a 5-7 segundos en un Apple M4 Pro.
- Retoque de producto y automoción: quitar elementos accesorios (por ejemplo, una pata de caballete bajo una Vespa) manteniendo el resto de la imagen bit-idéntico, adecuado para catálogos donde no se puede alterar el sujeto principal.
- Edición de cielo nocturno: eliminar trazos no deseados (estelas de meteoros, aviones) en imágenes astronómicas aficionadas, con máscaras ajustadas de alrededor del 1 %.
- Flujos de trabajo creativos en Mac: integración en el estudio DiffusionBear sin instalación manual ni Python, para ilustradores y fotógrafos que necesitan edición privada y offline.
- Prototipado de herramientas de inpainting: desarrolladores que quieran evaluar un pipeline MLX de erase sobre Apple Silicon antes de adaptarlo a producción.
- Limpieza por pasadas sucesivas de regiones medianas: dividir una eliminación grande en varias máscaras pequeñas (el límite de la app es el 50 % del encuadre) para evitar resultados inconsistentes y controlar el resultado con reintentos de semilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Sí se documentan tiempos de ejemplo en un Apple M4 Pro de 16 GB (máquina virtual), con configuración MLX fp16, 20 pasos DDIM, guidance 2.5 y seed 0, a resolución de render 512x512:

| Ejemplo | Cobertura de máscara | Tiempo (M4 Pro 16 GB VM, seed 0) |
|---|---|---|
| Barcos lejanos | 2,9 % | 6,3 s |
| Estela de meteoro | 1,0 % | 6,6 s |
| Poste de carretera | 1,0 % | 6,2 s |
| Gaviota | 1,2 % | 5,8 s |
| Pata de caballete de Vespa | 1,5 % | 5,1 s |

## Requisitos de hardware

- Consumo de memoria no especificado de forma explícita; el repositorio pesa 0,9 GB en FP16 y el ejemplo publicado se ejecuta en un Apple M4 Pro de 16 GB (máquina virtual).
- Pensado para Apple Silicon con MLX; no se documentan requisitos en GPU CUDA (A100, H100, RTX 4090) porque la librería es MLX.
- Cabe en equipos de consumo con 16 GB de memoria unificada según el propio ejemplo del autor.
- Opciones de despliegue: la app DiffusionBear (MLX, sin PyTorch) es el camino soportado; no se indican soportes con vLLM, TGI, llama.cpp ni Ollama (no aplicables a este tipo de modelo en esta distribución).
- Latencia observada: entre 5,1 y 6,6 segundos por edición completa a 512x512 en las imágenes de ejemplo.
- El VAE se obtiene aparte desde `madebyollin/sdxl-vae-fp16-fix`.

## Comparativa con modelos similares

No se ha proporcionado información sobre modelos comparables con la que construir una tabla rigurosa.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ouinche/diffusionbear-moebius-erase-fp16 | No disponible | No disponible | Sin benchmarks; 5,1-6,6 s/edición en M4 Pro 16 GB | HUSTVL License 1.0 | Hugging Face (0,9 GB) |
| hustle/Moebius (original) | No disponible | No disponible | No disponible | Hustvl License 1.0 | Hugging Face |
| Otros modelos de inpainting/erase | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es una herramienta de eliminación de objetos, no de generative fill: cuanto más grande es la máscara, más debe inventar el modelo y el resultado se vuelve dependiente de la semilla.
- La app DiffusionBear rechaza máscaras que cubran más del 50 % del encuadre; se recomienda dividir en pasadas pequeñas y reintentar con otra semilla si aparece un objeto no deseado.
- La composición suaviza el borde de la máscara: si parte del objeto (o su sombra/reflejo) queda fuera del núcleo sólido de la máscara, esa porción sobrevive en el resultado.
- Licencia HUSTVL License 1.0: revisar los términos antes de uso comercial; no es una licencia permisiva tipo MIT/Apache.
- Los pesos del VAE no están incluidos y debe cumplirse también la licencia (MIT) de `madebyollin/sdxl-vae-fp16-fix`.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin benchmarks públicos del modelo base en la información disponible.
- Conversión no reentrenada y con contadores de batch normalization eliminados; no se documenta equivalencia numérica exacta frente al checkpoint original en PyTorch.
- No se dispone de información sobre sesgos, riesgo de alucinación visual ni idiomas (no aplicables o no documentados).
- Restricción de plataforma: el checkpoint está orientado a MLX/Apple Silicon en DiffusionBear; no se documenta compatibilidad con stacks CUDA estándar.

## Enlaces

- Hugging Face: https://huggingface.co/Ouinche/diffusionbear-moebius-erase-fp16
- Modelo base: https://huggingface.co/hustvl/Moebius
- DiffusionBear: https://www.DiffusionBear.com/
- VAE: https://huggingface.co/madebyollin/sdxl-vae-fp16-fix
- Ejemplos de imágenes fuente (Unsplash): https://unsplash.com/ (fotos `photo-1501785888041-af3ef285b470`, `photo-1519681393784-d120267933ba`, `photo-1469854523086-cc02fe5d8800`)
- Ejemplos de imágenes fuente (Wikimedia Commons): https://commons.wikimedia.org/wiki/File:Burano_Venice_17.jpg y https://commons.wikimedia.org/wiki/File:Vespa_a_Todi.JPG
- Licencia de Unsplash: https://unsplash.com/license
- Licencia Creative Commons BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
