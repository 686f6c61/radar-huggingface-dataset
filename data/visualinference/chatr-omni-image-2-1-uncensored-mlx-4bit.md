# VisualInference/ChatR-Omni-Image-2.1-Uncensored-MLX-4bit

## Resumen

ChatR-Omni-Image-2.1-Uncensored-MLX-4bit es una compilación en MLX de 4 bits del modelo de difusión Qwen-Image-2.1 con el adaptador Omni sin censura de ChatR Labs fusionado a fuerza 1.0. Lo publica el usuario VisualInference, no está afiliado a ChatR Labs ni al equipo de Qwen, y está empaquetado como un pipeline completo de mflux para su ejecución en Macs con Apple Silicon. El modelo realiza generación de imágenes a partir de texto y edición de imágenes.

El modelo resuelve el problema de ejecutar un modelo de difusión de gran tamaño en hardware de consumo Apple, a costa de una pérdida de fidelidad frente a la versión de 8 bits. La arquitectura combina un transformer de difusión de 7.1B parámetros, un codificador de texto Qwen3-VL-8B y un VAE, todos gestionados por la librería mflux sobre MLX. El repositorio ocupa 10.6 GB en disco y el pico de memoria medido es de 20.6 GB a 1024×1024.

Es relevante ahora porque demuestra que un modelo de imagen de la familia Qwen puede ejecutarse localmente en un Mac con 32 GB de RAM unificada, sin GPU dedicada, y porque el adaptador Omni sin censura elimina las restricciones de contenido del modelo original. La licencia es Qwen Research, de uso exclusivamente no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (Qwen-Image-2.1) con codificador de texto Qwen3-VL-8B y VAE |
| Parametros totales | 7.1B (transformer de difusion, 297 tensores); codificador de texto Qwen3-VL-8B adicional |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion; la longitud efectiva depende del prompt de texto) |
| Tipos de cuantizacion | MLX affine 4-bit con grupo 64 (transformer y codificador de texto); VAE sin cuantizar. Existen variantes de 6 y 8 bits |
| Idiomas soportados | en, zh |
| Licencia | qwen-research (uso no comercial, solo investigacion y evaluacion) |
| Formato de pesos | safetensors (MLX), libreria mflux |

## Arquitectura y entrenamiento

El modelo es un pipeline de difusion basado en Qwen-Image-2.1. El transformer de difusion tiene 7.1B parametros con un layout de 297 tensores identico en claves y configuracion al modelo base. El codificador de texto es Qwen3-VL-8B, y se incluyen VAE, procesador y scheduler. La cuantizacion se aplica con `mflux-save -q 4` en formato affine 4-bit con grupo 64, dejando el VAE sin cuantizar.

El adaptador Omni de ChatR Labs se fusiono a fuerza 1.0 sobre el transformer BF16 del paso 90000, lo que elimina la censura del modelo original. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset en la informacion proporcionada. La validacion del empaquetado comprobo que el transformer desquantizado esta mucho mas cerca de los pesos fusionados de ChatR Labs que de los pesos originales de Qwen-Image-2.1 (por ejemplo, en el bloque 5 `to_q`: 0.75% de error frente a Omni, 29% frente a los pesos originales en 8 bits). Existe un LoRA Turbo de 8 pasos de ChatR Labs que permite muestrear en 8 pasos sin CFG, con un schedule propio (sin estiramiento terminal de sigma).

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con resoluciones configurables, incluida 1024×1024.
- Edicion de imagenes (image-editing) mediante `mflux-generate-qwen-2.1-edit` con `--image-paths`.
- Generacion de texto renderizado dentro de la imagen: la validacion reporta que el texto de los carteles se escribe correctamente en las tres cuantizaciones.
- Contenido sin censura, incluido contenido adulto, gracias al adaptador Omni.
- Soporte de prompts negativos y true CFG con los ajustes recomendados (35 pasos, CFG 5.0, prompt negativo de un espacio).
- Compatibilidad con el LoRA Turbo de 8 pasos para acelerar la inferencia.
- Idiomas de prompt: ingles y chino.

## Casos de uso

- Prototipado de imagenes de producto en Mac: con 35 pasos y CFG 5.0 se obtienen renders coherentes de objetos (el ejemplo de la taza de ceramica) utiles para maquetas y presentaciones, ejecutandose en local sin servicios en la nube.
- Edicion de imagenes existentes: el pipeline de edicion permite modificar una imagen de entrada pasando rutas con `--image-paths`, adecuado para retoques iterativos en un flujo de trabajo de escritorio.
- Generacion de material grafico con texto integrado: dado que el modelo renderiza correctamente el texto de los carteles en las pruebas, sirve para crear carteles, rotulos y letreros con tipografia legible.
- Investigacion sobre cuantizacion de modelos de difusion: las tres variantes (4, 6 y 8 bits) permiten estudiar el compromiso entre memoria, fidelidad (PSNR de 16.4 dB en 4 bits frente a 8 bits) y calidad.
- Creacion de contenido artistico sin restricciones de tematica: el adaptador sin censura permite explorar estilos y tematicas que el modelo original rechazaria, siempre dentro del uso no comercial y la legalidad aplicable.
- Evaluacion de pipelines MLX en Apple Silicon: util para equipos que quieran medir el rendimiento de mflux en chips M-series antes de adoptarlo en produccion interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible sobre el modelo original. Los datos de rendimiento medidos por el autor del empaquetado son los siguientes:

| Metrica | Valor |
|---|---|
| Tiempo por imagen, Turbo LoRA 8 pasos, guidance 1.0 (M4 Pro 48 GB) | ~85 s |
| Tiempo por imagen, 35 pasos, CFG 5.0 (M4 Pro 48 GB) | ~700 s |
| Paso del transformer a 1024² (M4 Pro) | ~10 s |
| Pico de memoria MLX a 1024² (4 bits) | 20.6 GB |
| Pico de memoria MLX a 1024² (6 bits) | 22.3 GB |
| Pico de memoria MLX a 1024² (8 bits) | 23.3 GB |

| Nivel | Tamano | Error relativo de pesos vs BF16 (3 capas) | PSNR medio vs render 8 bits |
|---|---:|---:|---:|
| 8 bits | 17 GB | 0.75% | referencia |
| 6 bits | 14 GB | 2.3% | 22.1 dB |
| 4 bits | 9.9 GB | 9.4% | 16.4 dB |

El autor indica que no se ejecuto un render de referencia BF16 completo (requiere unos 46 GB de memoria) y que los numeros provienen de seis imagenes por nivel, sin constituir un benchmark de calidad de imagen.

## Requisitos de hardware

- VRAM/RAM unificada: pico de 20.6 GB a 1024² con la CLI; 10.1 GB de pico medido a 512².
- Macs recomendados: 32 GB o mas para 1024²; 16 GB o mas para 512².
- Chip de referencia del autor: M4 Pro con 48 GB (85 s por imagen con Turbo LoRA, 700 s con 35 pasos).
- No cabe en GPUs de consumo tipo RTX 4090 de forma nativa: el formato es MLX y esta pensado para Apple Silicon; no se documenta soporte CUDA.
- Despliegue: libreria mflux (version >= 0.24.0) sobre MLX 0.32.5; CLI `mflux-generate-qwen-2.1` y `mflux-generate-qwen-2.1-edit`; tambien uso via API Python con `QwenImage21`.
- Latencia: aproximadamente 10 s por paso del transformer a 1024² en M4 Pro; chips mas nuevos y grandes son mas rapidos segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChatR-Omni-Image-2.1-Uncensored-MLX-4bit | 7.1B transformer + Qwen3-VL-8B | no disponible | MLX 4-bit | qwen-research (no comercial) | Hugging Face |
| ChatR-Omni-Image-2.1-Uncensored-MLX-6bit | 7.1B + Qwen3-VL-8B | no disponible | MLX 6-bit | qwen-research (no comercial) | Hugging Face |
| ChatR-Omni-Image-2.1-Uncensored-MLX-8bit | 7.1B + Qwen3-VL-8B | no disponible | MLX 8-bit | qwen-research (no comercial) | Hugging Face |
| Qwen-Image-2.1 (original) | 7.1B + Qwen3-VL-8B | no disponible | safetensors | qwen-research | Hugging Face |

Las tres variantes comparten arquitectura y solo difieren en cuantizacion: la de 4 bits es la mas pequena (9.9 GB) pero la menos fiel (PSNR 16.4 dB frente a 8 bits), mientras que la de 8 bits (17 GB) es la referencia de fidelidad. El modelo original de Qwen no incluye el adaptador sin censura.

## Limitaciones y advertencias

- Perdida de fidelidad en 4 bits: PSNR medio de 16.4 dB frente al render de 8 bits, con cambios frecuentes de color y estilo aunque se conserva la composicion. El error relativo de pesos es del 9.4%.
- Licencia Qwen Research: uso exclusivamente no comercial (investigacion y evaluacion). No apta para produccion comercial.
- Contenido sin censura: el modelo puede generar contenido adulto; el usuario es responsable del uso y del cumplimiento legal en su jurisdiccion.
- Idiomas limitados a ingles y chino; no se documenta soporte de castellano en los prompts.
- Solo Apple Silicon: el formato MLX no es portable a CUDA ni a otros aceleradores sin conversion.
- Riesgo de alucinacion visual y de incoherencias en imagenes complejas, especialmente en la variante de 4 bits.
- Modelo no oficial: no esta afiliado a ChatR Labs ni al equipo de Qwen, sin garantias de soporte.
- El LoRA Turbo requiere desactivar el estiramiento terminal de sigma (`sigma_shift_terminal = None`), ajuste que la CLI no expone y exige usar Python.
- Los datos de rendimiento provienen de una unica maquina (M4 Pro 48 GB) y no constituyen un benchmark exhaustivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VisualInference/ChatR-Omni-Image-2.1-Uncensored-MLX-4bit
- Variante 8 bits: https://huggingface.co/VisualInference/ChatR-Omni-Image-2.1-Uncensored-MLX-8bit
- Variante 6 bits: https://huggingface.co/VisualInference/ChatR-Omni-Image-2.1-Uncensored-MLX-6bit
- Modelo base cuantizado: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Benchmark del modelo fuente: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized/blob/main/BENCHMARK.md
- LoRA Turbo de 8 pasos: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/blob/main/chatrlabs-omni-turbo-8step-fp32.safetensors
- Modelo original Qwen-Image-2.1: https://huggingface.co/Qwen/Qwen-Image-2.1
- Repositorio mflux: https://github.com/mflux-community/mflux
