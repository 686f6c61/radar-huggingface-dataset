# rootonchair/pi-H3-nunchaku-lite-int4

## Resumen

pi-H3 Nunchaku Lite INT4 es una cuantización en INT4 del transformer pi-H3 1.5, un modelo de difusión de tipo transformer 3D de 20.000 millones de parámetros que genera vídeo y audio a partir de texto en tan solo 2 o 4 pasos. Lo desarrolla el usuario rootonchair sobre el modelo base Lakonik/pi-H3 (a su vez derivado de MiniMaxAI/MiniMax-H3), e incluye un adaptador pi-H3 ya fusionado en los pesos.

El problema que resuelve es el consumo de memoria: el transformer en bf16 ocupa en torno a 10-12 GiB de pesos y necesita cerca de 48 GiB de VRAM en pico, mientras que esta versión cuantizada reduce el transformer a 10,4-11,5 GiB y el pico a unos 21 GiB. La cuantización se ha realizado sin datos de calibración, mediante SVDQuant con suavizado de rango de pesos, una rama de bajo rango (rango 32) e INT4 con grupos de 64, y se incluye además un text encoder en NF4.

Es relevante ahora porque permite ejecutar un modelo de texto-a-vídeo de gran tamaño en GPU de gama profesional con 24-32 GB (o incluso configuraciones cercanas a consumo) a costa de una penalización de velocidad y de calidad perceptible, documentada por el autor. La licencia es la MiniMax H3 Community License Agreement, con restricciones geográficas importantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión 3D (texto-a-vídeo con audio), cuantizado con SVDQuant |
| Parametros totales | 20.000 millones (modelo base pi-H3 1.5); pesos cuantizados: transformer de 10,4-11,5 GiB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 con grupos de 64 (SVDQuant, rama de bajo rango rango 32, sin calibración); text encoder en NF4; variantes con rotación Hadamard |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (licencia "other") |
| Formato de pesos | safetensors (librería diffusers) |
| Repo | 16,7 GB |
| Pasos de inferencia | 2 o 4 pasos (variantes 2step/4step, con y sin cabecera de píxel "dwd") |

## Arquitectura y entrenamiento

El modelo es un transformer de difusión para generación de vídeo (y audio) que opera en espacios latentes y soporta generación en muy pocos pasos (2step y 4step) gracias al destilado del modelo pi-H3. Existen dos cabeceras de salida: las variantes `dwd`, que llevan una cabecera de píxel dentro del propio transformer, y las variantes `4step`/`2step` que utilizan el VAE de vídeo original (un descarga adicional de 9,7 GiB desde MiniMaxAI/MiniMax-H3). Los pesos provienen del modelo base Lakonik/pi-H3, derivado de MiniMax-H3, y el adaptador pi-H3 ya está fusionado.

La cuantización se hizo con la herramienta diffuse-compressor (script `quantize_pi_h3.py` y `quantize_pi_h3_text_encoder.py`), aplicando SVDQuant sin datos de calibración: suavizado de rango de pesos (weight-span smoothing), una rama de bajo rango de rango 32 e INT4 con grupos de 64. La variante `-hadamard` añade una rotación Hadamard por bloques; según la model card, esas carpetas solo cargan correctamente con nunchaku-lite, ya que Diffusers no aplica la rotación y produciría ruido. No se especifican los datos de entrenamiento originales del modelo base ni detalles de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de vídeo y audio a partir de prompts de texto (pipeline text-to-video).
- Generación en 2 o 4 pasos, con variantes con cabecera de píxel (dwd) y con VAE de vídeo original.
- Text encoder incluido en NF4 dentro del subdirectorio `text_encoder/`.
- Variante con rotación Hadamard para carga con nunchaku-lite.
- Integración con Diffusers (versión 0.40.0) y con LakonLab (clase de modelo pi-H3).
- Soporte de cuantización durante la inferencia mediante nunchaku-lite (0.6.1) y kernels personalizados, activando `DIFFUSERS_TRUST_REMOTE_KERNELS`.
- No se documentan capacidades de tool calling, agentes o multilingüismo en la información disponible.
- Según la model card, solo se probó texto-a-vídeo; no se evaluó el condicionamiento por primer o último fotograma.

## Casos de uso

- Generación de vídeo publicitario o de redes sociales a partir de prompts: permite crear clips de 768x1344 y 124 fotogramas con un transformer que cabe en unos 21 GiB de VRAM, adecuado para estudios con GPU de 24-32 GB.
- Prototipado rápido de vídeo generativo en equipos con GPU profesional: la reducción de memoria respecto a bf16 (de ~48 GiB a ~21 GiB de pico) permite iterar en hardware más modesto sin cambiar de pipeline.
- Generación con control de coste en 2 pasos: la variante `2step-dwd` reduce el tiempo por clip a unos 59 s en RTX PRO 6000 Blackwell con INT4, apropiada para cargas por lotes donde el tiempo es el factor limitante.
- Investigación en cuantización de modelos de difusión: la variante con rotación Hadamard y el código de diffuse-compressor permiten estudiar SVDQuant sin datos de calibración en modelos de vídeo a gran escala.
- Integración en aplicaciones de edición y previsualización: la cabecera dwd del transformer (variantes dwd) integra la salida de píxel, simplificando el pipeline al evitar el VAE de vídeo de 9,7 GiB.
- Evaluación comparativa de calidad de cuantización: los valores de PSNR frente a bf16 (12,4-15,0 dB) sirven de referencia para medir el impacto de INT4 y Hadamard en la fidelidad de fotogramas.

## Benchmarks y rendimiento

Resultados del autor en RTX PRO 6000 Blackwell (768x1344, 124 fotogramas, seis prompts con una semilla; tiempo medio por clip sin codificación de texto; PSNR frente a bf16 del mismo modelo):

| Modelo | Transformer | Segundos/clip | VRAM pico | PSNR |
|---|---|---|---|---|
| 4step-dwd | bf16 | 64,6 | 48,6 GiB | - |
| 4step-dwd | INT4 (11,5 GiB) | 114,9 | 21,5 GiB | 12,7 dB |
| 4step-dwd | INT4 + Hadamard | 116,2 | 21,5 GiB | 12,8 dB |
| 2step-dwd | bf16 | 33,6 | 47,9 GiB | - |
| 2step-dwd | INT4 (11,5 GiB) | 58,7 | 20,8 GiB | 13,9 dB |
| 2step-dwd | INT4 + Hadamard | 59,5 | 20,8 GiB | 15,0 dB |
| 4step | bf16 | 78,5 | 47,7 GiB | - |
| 4step | INT4 (10,4 GiB) | 129,4 | 21,3 GiB | 12,4 dB |
| 4step | INT4 + Hadamard | 131,1 | 21,3 GiB | 12,7 dB |
| 2step | bf16 | 47,0 | 47,7 GiB | - |
| 2step | INT4 (10,4 GiB) | 72,5 | 21,3 GiB | 13,9 dB |
| 2step | INT4 + Hadamard | 73,2 | 21,3 GiB | 13,6 dB |

Notas del autor: los tiempos de `4step` y `2step` incluyen unos 14 s de decodificación VAE; el tiempo de 2step Hadamard excluye un clip que tardó 143 s; los clips cuantizados difieren del bf16 en detalles de fondo y vestimenta; los kernels INT4 no son deterministas; la calidad de movimiento y sonido no se evaluó.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- El autor indica que solo se ha probado en Blackwell, donde INT4 es más lento que bf16; la velocidad en GPUs anteriores no está medida.
- VRAM pico de generación: 20,8-21,5 GiB con INT4, frente a 47,7-48,6 GiB en bf16, medido en RTX PRO 6000 Blackwell.
- Pesos del transformer: 10,4-11,5 GiB; text encoder en NF4 incluido; VAE de vídeo original: 9,7 GiB adicionales (solo para variantes `4step`/`2step` sin `dwd`).
- No se documentan configuraciones con GPUs de consumo (RTX 4090 y similares); el pico de ~21 GiB queda por encima de los 24 GB de una RTX 4090 solo con margen escaso, por lo que no se confirma su viabilidad.
- Despliegue: Diffusers 0.40.0 con LakonLab, nunchaku-lite 0.6.1, kernels y bitsandbytes. Para variantes Hadamard es obligatorio nunchaku-lite.
- Latencia medida (RTX PRO 6000 Blackwell, INT4): 58,7-73,2 s por clip en configuración 2step y 114,9-131,1 s en 4step, a 768x1344 y 124 fotogramas.
- No se han publicado estimaciones de latencia o throughput en otras GPUs.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Contexto o pasos | Licencia | Disponibilidad |
|---|---|---|---|---|
| pi-H3 Nunchaku Lite INT4 (este) | 20B, transformer cuantizado 10,4-11,5 GiB | 2 o 4 pasos | MiniMax H3 Community (excluye UE, RU, Corea y EE. UU.) | Hugging Face (subida en curso) |
| pi-H3 1.5 (bf16, Lakonik/pi-H3) | 20B, ~48 GiB de pico en inferencia | 2 o 4 pasos | MiniMax H3 Community | Hugging Face |
| MiniMax-H3 (MiniMaxAI/MiniMax-H3) | Modelo base de vídeo y audio | no disponible | MiniMax H3 Community | Hugging Face |
| pi-H3 Nunchaku Lite NVFP4 (rootonchair) | Mismo modelo, formato NVFP4 para Blackwell | 2 o 4 pasos | MiniMax H3 Community | Hugging Face |

No se dispone de datos de benchmarks frente a modelos de vídeo similares de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Licencia MiniMax H3 Community License Agreement: no concede derechos en la Unión Europea, Reino Unido, República de Corea ni Estados Unidos; incluye una política de uso aceptable y exige etiquetar las salidas como generadas por máquina.
- Los pesos han sido modificados: podados, fusionados con el adaptador pi-H3 y cuantizados; se trata de "Model Derivatives" de MiniMax H3.
- Restricción de uso geográfico que impide su aplicación en España (UE) sin revisión legal previa.
- Cualidad de la cuantización: PSNR frente a bf16 de 12,4-15,0 dB; los clips difieren del bf16 en detalles tales como fondo y vestimenta.
- Los kernels INT4 no son deterministas: dos ejecuciones con la misma semilla pueden diferir.
- La calidad de movimiento y audio no fue evaluada por el autor; solo se revisaron por ojo fotogramas estáticos.
- Rendimiento: en Blackwell el INT4 es más lento que bf16 (por ejemplo, 114,9 s frente a 64,6 s en 4step-dwd); no hay mediciones en GPUs anteriores.
- Las carpetas con rotación Hadamard solo cargan con nunchaku-lite; en Diffusers producirían ruido.
- Corrupción en la caché de pesos: lakonlab pasa algunas capas como vistas con stride que nunchaku-lite 0.6.1 y Diffusers 0.40.0 interpretan mal sin lanzar error; la model card propone registrar un hook de pre-forward para contiguo.
- Subida incompleta: en la fecha de la ficha solo está disponible `text_encoder/`; el resto de carpetas (raíz 4step-dwd y variantes) estaba en curso de subida.
- No se documentan datos de idiomas soportados ni sesgos conocidos.
- Solo se probó texto-a-vídeo; no se ha validado el condicionamiento por primer o último fotograma.
- Se requiere activar `DIFFUSERS_TRUST_REMOTE_KERNELS` para cargar el transformer correctamente con Diffusers.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rootonchair/pi-H3-nunchaku-lite-int4
- Modelo base pi-H3: https://huggingface.co/Lakonik/pi-H3
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Variante NVFP4: https://huggingface.co/rootonchair/pi-H3-nunchaku-lite-nvfp4
- Licencia MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Guía de prompts de vídeo: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md
- Herramienta diffuse-compressor: https://github.com/rootonchair/diffuse-compressor
- LakonLab: https://github.com/Lakonik/LakonLab#installation
