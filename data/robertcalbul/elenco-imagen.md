# RobertCalbul/elenco-imagen

## Resumen

`RobertCalbul/elenco-imagen` es un repositorio agregador publicado en Hugging Face que reúne en una única estructura de carpetas ocho archivos de pesos ya existentes, organizados según la convención de nombres de ComfyUI. No es un modelo entrenado desde cero: es una copia sin cambios (con revisión y SHA-256 documentados) de pesos de Qwen-Image 2512, Qwen-Image-Edit 2511, Qwen2.5-VL-7B-Instruct como codificador de texto, el VAE de Qwen-Image y cuatro LoRA de terceros.

El objetivo es práctico: permitir cargar todo el ecosistema necesario para generación y edición de imágenes con Qwen-Image desde un solo repositorio, evitando descargar archivos dispersos de varias organizaciones. El repositorio ocupa 53,7 GB y se publica bajo licencia Apache 2.0, heredada de todos los componentes originales.

Es relevante para desarrolladores que montan pipelines de difusión en local con ComfyUI, porque centraliza la descarga y fija versiones concretas de cada archivo, lo que facilita la reproducibilidad. Al tratarse de una agregación, el rendimiento, la arquitectura y las capacidades son los de los modelos base de Qwen, no los de un desarrollo propio del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio agregador de pesos de difusion Qwen-Image; no se detalla arquitectura interna) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp8_e4m3fn, fp8mixed, fp8_scaled, fp32 y bf16, segun el archivo |
| Idiomas soportados | No disponible (prompts de texto con codificador Qwen2.5-VL-7B-Instruct) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Desglose de archivos incluidos en el repositorio:

| Archivo | Tipo | Cuantizacion |
|---|---|---|
| `diffusion_models/qwen_image_2512_fp8_e4m3fn.safetensors` | Modelo de difusion | fp8 (e4m3fn) |
| `diffusion_models/qwen_image_edit_2511_fp8mixed.safetensors` | Modelo de difusion (edicion) | fp8 mixto |
| `text_encoders/qwen_2.5_vl_7b_fp8_scaled.safetensors` | Codificador de texto | fp8 escalado |
| `vae/qwen_image_vae.safetensors` | VAE | no disponible |
| `loras/Qwen-Image-2512-Lightning-4steps-V1.0-fp32.safetensors` | LoRA | fp32 |
| `loras/Qwen-Image-Edit-2511-Lightning-4steps-V1.0-bf16.safetensors` | LoRA | bf16 |
| `loras/samsung_qwen2512.safetensors` | LoRA | no disponible |
| `loras/raena_qwen_image_lora_v0.1.safetensors` | LoRA | no disponible |

## Arquitectura y entrenamiento

El repositorio no contiene entrenamiento propio ni documentación arquitectónica. Los pesos de difusión corresponden a Qwen-Image 2512 (generación texto-a-imagen) y Qwen-Image-Edit 2511 (edición de imágenes), ambos de la familia Qwen, y se sirven en variantes cuantizadas a fp8 para reducir la huella de memoria en inferencia. El codificador de texto es Qwen2.5-VL-7B-Instruct, también en fp8 escalado, y se acompaña del VAE oficial de Qwen-Image.

Los cuatro LoRA incluidos son de dos categorías: dos adaptadores "Lightning" de 4 pasos de lightx2v, orientados a acelerar la inferencia reduciendo el número de pasos del sampler (uno para el modelo de generación en fp32 y otro para el de edición en bf16), y dos LoRA de terceros de estilo o concepto (`samsung_qwen2512` y `raena_qwen_image_lora_v0.1`). El autor no aporta detalles sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de ajuste, ya que su trabajo se limita a la agregación y la verificación de integridad mediante SHA-256 y revisión exacta del commit de origen.

## Capacidades

- Generación de imágenes a partir de texto con el modelo Qwen-Image 2512, mediante prompts en lenguaje natural procesados por Qwen2.5-VL-7B-Instruct.
- Edición de imágenes existentes con Qwen-Image-Edit 2511, que admite instrucciones textuales sobre la imagen de entrada.
- Aceleración de inferencia a 4 pasos con los LoRA Lightning incluidos, reduciendo el coste computacional frente a un sampler de más pasos.
- Aplicación de estilos o conceptos específicos mediante los LoRA de terceros (`samsung_qwen2512`, `raena_qwen_image_lora_v0.1`).
- Carga directa en ComfyUI gracias a la organización de carpetas (`diffusion_models/`, `text_encoders/`, `vae/`, `loras/`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multimodalidad de entrada/salida más allá del texto y la imagen propias del pipeline texto-a-imagen.

## Casos de uso

- Generación de ilustraciones y material gráfico en local con ComfyUI: se descarga el repositorio completo, se apuntan los nodos a las carpetas `diffusion_models/`, `text_encoders/` y `vae/`, y se obtienen imágenes a partir de prompts con fp8 para ajustar el consumo de VRAM.
- Edición iterativa de imágenes en producción editorial: con el modelo `qwen_image_edit_2511_fp8mixed.safetensors` y su LoRA Lightning bf16, se aplican instrucciones de retoque sobre imágenes existentes en un flujo de postproducción.
- Prototipado rápido de pipelines de difusión: los LoRA de 4 pasos permiten iterar sobre prompts y parámetros con menor tiempo por imagen antes de ejecutar una generación final de mayor calidad.
- Aplicación de estilos consistentes en una serie de imágenes: los LoRA de terceros (`samsung_qwen2512`, `raena_qwen_image_lora_v0.1`) permiten fijar un estilo o concepto común sin reentrenar.
- Reproducibilidad en equipos de investigación: cada archivo va acompañado de revisión de commit y SHA-256, lo que permite verificar que los pesos cargados son exactamente los mismos en distintas máquinas.
- Despliegue aislado sin acceso a varios repositorios: al concentrar todos los componentes en un solo repositorio de 53,7 GB, se facilita la descarga en entornos con conectividad limitada o con políticas de registro de dependencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Huella de almacenamiento: 53,7 GB para el repositorio completo, repartidos entre dos modelos de difusión, el codificador de texto de 7B en fp8, el VAE y cuatro LoRA.
- VRAM estimada para inferencia: no disponible de forma explícita, pero las variantes fp8 de los modelos de difusión y del codificador de texto están pensadas para reducir el consumo respecto a bf16/fp32.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del codificador de 7B en fp8 y los modelos de difusión en fp8, se requiere una GPU de gama alta con memoria suficiente para cargar ambos componentes simultáneamente.
- ¿Cabe en consumer GPU?: no disponible; no se documenta en el repositorio.
- Opciones de despliegue: ComfyUI es el entorno objetivo declarado (estructura de carpetas y nombres de archivo). No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) para este repositorio.
- Latencia y throughput: no disponibles; los LoRA Lightning de 4 pasos están orientados a reducir el número de pasos del sampler, pero no se publican medidas concretas.

## Comparativa con modelos similares

| Aspecto | RobertCalbul/elenco-imagen | Qwen/Qwen-Image-2512 | Qwen/Qwen-Image-Edit-2511 | Comfy-Org/Qwen-Image_ComfyUI |
|---|---|---|---|---|
| Tipo | Agregador de pesos para ComfyUI | Modelo de generacion texto-a-imagen | Modelo de edicion de imagen | Repositorio de pesos empaquetados para ComfyUI |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Incluye multiples modelos | Si (generacion + edicion + LoRA + VAE + text encoder) | No | No | Parcialmente (pesos de Qwen-Image sin LoRA de terceros) |
| Versionado por SHA-256 | Si | No disponible | No disponible | No disponible |
| Tamaño del repo | 53,7 GB | No disponible | No disponible | No disponible |

El repositorio se diferencia de los modelos originales de Qwen en que no aporta pesos nuevos, sino que empaqueta los existentes junto con LoRA de terceros; frente a `Comfy-Org/Qwen-Image_ComfyUI`, añade los adaptadores Lightning y dos LoRA comunitarios en un mismo espacio de nombres.

## Limitaciones y advertencias

- No es un modelo original: el rendimiento depende enteramente de los pesos de Qwen y de los LoRA de terceros; el autor no ha entrenado ni evaluado nada.
- Ausencia total de benchmarks o evaluaciones publicadas en el repositorio.
- Los LoRA de terceros (`samsung_qwen2512`, `raena_qwen_image_lora_v0.1`) son aportaciones de la comunidad y su calidad o comportamiento no está verificado por el autor.
- Licencia Apache 2.0 heredada de los componentes originales; conviene revisar la licencia de cada archivo de origen, aunque el repositorio declara Apache 2.0 para todos.
- El repositorio no documenta idiomas soportados, longitudes de contexto del codificador de texto ni requisitos mínimos de hardware.
- Los modelos de difusión y de edición pueden heredar sesgos y riesgos de alucinación visual de los modelos base de Qwen, no documentados aquí.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso o validación comunitaria.
- El tamaño de 53,7 GB implica un coste de almacenamiento y descarga considerable; se recomienda descargar solo las carpetas necesarias (por ejemplo, no incluir todos los LoRA si no se usan).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RobertCalbul/elenco-imagen
- Qwen/Qwen-Image-2512: https://huggingface.co/Qwen/Qwen-Image-2512
- Qwen/Qwen-Image-Edit-2511: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- Qwen/Qwen2.5-VL-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Comfy-Org/Qwen-Image_ComfyUI: https://huggingface.co/Comfy-Org/Qwen-Image_ComfyUI
- Comfy-Org/Qwen-Image-Edit_ComfyUI: https://huggingface.co/Comfy-Org/Qwen-Image-Edit_ComfyUI
- lightx2v/Qwen-Image-2512-Lightning: https://huggingface.co/lightx2v/Qwen-Image-2512-Lightning
- lightx2v/Qwen-Image-Edit-2511-Lightning: https://huggingface.co/lightx2v/Qwen-Image-Edit-2511-Lightning
- danrisi/samsung_qwen2512: https://huggingface.co/danrisi/samsung_qwen2512
- Raelina/Raena-Qwen-Image: https://huggingface.co/Raelina/Raena-Qwen-Image
- Texto de la licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
