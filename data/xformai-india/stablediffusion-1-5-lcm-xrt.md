# XformAI-india/StableDiffusion-1.5-LCM-xrt

## Resumen

Stable Diffusion 1.5 LCM empaquetado para el runtime XRT (extensión `.xrt`) es una conversión de tres modelos existentes — el denoiser de Stable Diffusion 1.5, el adaptador few-step LCM-LoRA para SD 1.5 y el autoencoder ligero TAESD — en un único archivo autocontenido por nivel de cuantización. Lo publica el usuario XformAI-india y su propósito es ejecutar generación texto-a-imagen en 4 pasos de muestreo sobre hardware modesto, incluidos teléfonos móviles con GPU Mali, sin necesidad de cargar por separado el pipeline completo.

El repositorio ofrece seis anchos de bits (16, 8, 6, 5, 4 y 3) que van de 1,97 GB a 589 MB, cada uno con el lector de prompt, el denoiser, el decoder, el encoder y la configuración del sampler unidos en un solo archivo. El pack de 8 bits (1,12 GB) es el que descarga la aplicación asociada. La relevancia actual es la reducción de huella para inferencia local en dispositivos de gama media, con métricas publicadas de PSNR frente al pack de 16 bits y tiempos medidos en un Dimensity 1200.

No se trata de un modelo entrenado desde cero: hereda pesos de SD 1.5 y de LCM-LoRA, y la licencia de cada modelo fuente sigue aplicando, según indica el propio autor, que además advierte de que no ha revisado dichas licencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión latente (U-Net denoiser de Stable Diffusion 1.5) con adaptador LCM-LoRA integrado en los pesos y autoencoder TAESD |
| Parametros totales | No disponible (no se indica el número de parámetros; el denoiser de 3 bits ocupa 467.887.232 bytes) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo texto-a-imagen; el lector de prompt es el tokenizador/encoder de SD 1.5) |
| Tipos de cuantizacion | 16, 8, 6, 5, 4 y 3 bits (en 3 bits los bloques de atención se mantienen a 4 bits) |
| Idiomas soportados | No disponible (prompts en inglés en los ejemplos publicados) |
| Licencia | other (la licencia de cada modelo fuente sigue aplicando; el autor indica que no las ha revisado) |
| Formato de pesos | `.xrt` (packs del runtime XRT; partes internas `prompt`, `denoiser`, `decoder`, `encoder`, `sampler`) |

Tamaños de los packs publicados:

| Archivo | Tamano | Denoiser | Lector de prompt, decoder y encoder |
|---|---|---|---|
| `StableDiffusion-1.5-LCM-q16.xrt` | 1,97 GB | 16 bits | 16 bits |
| `StableDiffusion-1.5-LCM-q8.xrt` | 1,12 GB | 8 bits | 16 bits |
| `StableDiffusion-1.5-LCM-q6.xrt` | 910 MB | 6 bits | 6 bits |
| `StableDiffusion-1.5-LCM-q5.xrt` | 792 MB | 5 bits | 5 bits |
| `StableDiffusion-1.5-LCM-q4.xrt` | 674 MB | 4 bits | 4 bits |
| `StableDiffusion-1.5-LCM-q3.xrt` | 589 MB | 3 bits (atención a 4 bits) | 3 bits |

## Arquitectura y entrenamiento

El modelo es una conversión, no un entrenamiento nuevo. El denoiser y el lector de prompt provienen de `stable-diffusion-v1-5/stable-diffusion-v1-5`; el adaptador few-step es `latent-consistency/lcm-lora-sdv1-5`, cuyos pesos se suman al denoiser de precisión completa antes del redondeo en los packs de 16 y 8 bits; y el decoder y el encoder de imagen son los de `madebyollin/taesd`, un autoencoder reducido. Con LCM-LoRA integrado, la generación se realiza en 4 pasos de muestreo en lugar de los 20-50 habituales de SD 1.5.

Los packs de 6, 5, 4 y 3 bits se obtienen redondeando los valores de 16 bits. En el pack de 3 bits, los bloques de atención se mantienen a 4 bits porque, según el autor, no soportan 3 bits; esa corrección se aplicó el 2026-12-07 con `requantize_pack.py --wider attentions=4` y añade 33 MB al archivo. El runtime abre cada parte con una sintaxis del tipo `StableDiffusion-1.5-LCM-q8.xrt#denoiser`. Un detalle técnico relevante: un pack de menos de 8 bits se ensancha a bytes al abrirse, por lo que ahorra tamaño de descarga y almacenamiento, pero no memoria ni tiempo de ejecución.

## Capacidades

- Generación texto-a-imagen en 512x512 con 4 pasos de muestreo (configuración LCM).
- Inferencia en CPU y en GPU; el denoiser de 16 bits solo funciona en CPU porque los kernels de GPU operan sobre bytes.
- Ejecución en dispositivos móviles: el autor reporta pruebas en un Dimensity 1200 con GPU Mali-G77.
- Empaquetado autocontenido: un solo archivo incluye lector de prompt, denoiser, decoder, encoder y ajustes del sampler.
- Selección de ancho de bits para equilibrar tamaño de descarga y fidelidad de la imagen.
- No se documentan tool calling, soporte de agentes, modo de razonamiento, visión ni audio.

## Casos de uso

- Generación de imágenes en aplicaciones móviles: el pack de 8 bits (1,12 GB) está pensado para la app asociada; en el Dimensity 1200 con GPU activada generó dos imágenes en 20,1 s y 18,6 s con un pico de memoria de 3,1 GB, lo que lo hace viable en teléfonos de gama media.
- Prototipado rápido en portátil sin GPU dedicada: el pack de 8 bits mantiene la escena y la calidad del de 16 bits (27 dB de PSNR en portátil) con la mitad de tamaño, adecuado para iterar prompts en local.
- Distribución con ancho de banda limitado: el pack de 6 bits (910 MB) conserva la escena con diferencias pequeñas de detalle (22-24 dB en portátil), útil cuando el tamaño de descarga es la restricción principal.
- Aplicaciones de bajo consumo de almacenamiento: el pack de 4 bits (674 MB) produce una imagen limpia pero distinta de la referencia (15-16 dB), aceptable en escenarios donde prima el tamaño y no la fidelidad exacta.
- Inferencia en CPU en entornos sin GPU: el pack de 16 bits solo corre en CPU; en el Dimensity 1200 tardó 50 s por imagen con 2,1 GB de pico de memoria, útil para pruebas de referencia o validación.
- Integración en pipelines de generación por lotes con 4 pasos: al usar LCM-LoRA, cada imagen requiere solo 4 pasos de denoising, lo que reduce el coste por imagen frente a SD 1.5 estándar en cualquier hardware compatible con el runtime XRT.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad (PSNR frente a la imagen de 16 bits) y tiempos medidos en un Dimensity 1200 (Mali-G77), 512x512, 4 pasos, con dos prompts ("a red apple on a wooden table", "a lighthouse on a cliff at sunset"):

| Bits | Portatil, fidelidad | Telefono, fidelidad | CPU telefono | GPU telefono | Memoria pico telefono (CPU / GPU) | Valoracion visual |
|---|---|---|---|---|---|---|
| 16 | - | - | 50 s | no usada | 2,1 GB | referencia |
| 8 | 27 dB | 25-27 dB | 25 s | 17 s | 1,4 / 2,3 GB | misma escena, misma calidad |
| 6 | 22-24 dB | 23-26 dB | 40 s | 21 s | 2,2 GB | misma escena, diferencias pequenas de detalle |
| 5 | 20 dB | 20-22 dB | 42 s | 21 s | 2,0 GB | misma escena, la composicion cambia un poco |
| 4 | 15-16 dB | 17-18 dB | 40 s | 21 s | 1,9 GB | imagen limpia pero distinta |
| 3 | 11-13 dB | 13-15 dB | 41 s | 21 s | 1,8 GB | lavada y gris |

Notas del autor sobre estas mediciones: los tiempos de CPU de las filas posteriores son más lentos que en un teléfono en reposo porque el dispositivo se calentó durante la prueba (35-41 C); los tiempos de GPU para 6, 5, 4 y 3 bits requieren el runtime del 2026-12-06 o posterior; y los packs de 3 bits se incluyen por completitud, con imágenes pobres. No se publican benchmarks estándar (FID, CLIP score, MMLU, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el pack de 16 bits usa 2,1 GB de pico en CPU en el Dimensity 1200; el de 8 bits, 1,4 GB en CPU y 2,3 GB en GPU; el de 6 bits, 2,2 GB; el de 5 bits, 2,0 GB; el de 4 bits, 1,9 GB; el de 3 bits, 1,8 GB. En la app con el pack de 8 bits, el pico fue de 3,1 GB.
- GPU recomendadas: no se especifican modelos de escritorio; el autor solo documenta ejecución en GPU Mali-G77 (Dimensity 1200). El denoiser de 16 bits no usa GPU.
- GPU de consumo: no hay datos publicados sobre RTX 4090, RTX 3090 u otras; el foco está en móvil y portátil.
- Despliegue: runtime XRT (los `.xrt` se abren con él); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: en el Dimensity 1200, 17-21 s por imagen en GPU (8 bits: 17 s; 6-3 bits: 21 s) y 25-50 s en CPU; en la app con 8 bits, 20,1 s y 18,6 s para dos imágenes. No hay datos de throughput en GPU de escritorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stable Diffusion 1.5 LCM (XRT, este) | No disponible; packs de 589 MB a 1,97 GB | 512x512, 4 pasos | PSNR 11-27 dB segun bits; 17-50 s en Dimensity 1200 | other (licencias de fuentes sin revisar) | Hugging Face, formato `.xrt` |
| Stable Diffusion 1.5 original | ~860 M en U-Net (no confirmado en la info) | 512x512, 20-50 pasos | No disponible en esta ficha | CreativeML OpenRAIL-M (segun el modelo fuente) | Hugging Face, safetensors |
| LCM-LoRA SD 1.5 | Adaptador LoRA sobre SD 1.5 | 512x512, 4 pasos | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| TAESD | Autoencoder reducido | Decodificacion de latentes | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |

La comparativa se limita a los modelos fuente citados por el autor; no hay datos de benchmarks que permitan comparar rendimiento frente a alternativas como SDXL-Turbo o SD 1.5 con otros adaptadores few-step.

## Limitaciones y advertencias

- Licencias sin revisar: el autor advierte explícitamente de que no ha revisado la licencia de cada modelo fuente; cada una sigue aplicando a estos archivos, lo que supone un riesgo para uso comercial.
- El pack de 3 bits produce imágenes lavadas y grises; el propio autor recomienda usar 4 bits o más cuando haya espacio.
- Los packs de menos de 8 bits se ensanchan a bytes al abrirse: ahorran descarga y almacenamiento, no memoria ni tiempo.
- El denoiser de 16 bits solo corre en CPU; los kernels de GPU trabajan sobre bytes.
- Los tiempos de GPU para 6, 5, 4 y 3 bits exigen el runtime del 2026-12-06 o posterior; antes, esos packs corrían en CPU.
- El pack de 3 bits corregido (atención a 4 bits) solo se ha probado en portátil, no en teléfono ni en la app.
- La app lista el modelo como un conjunto fijo de archivos; los demás anchos no se probaron en ella.
- Riesgo de alucinación visual y sesgos: no hay información publicada sobre sesgos ni sobre fidelidad semántica de los prompts; las métricas son PSNR frente a la referencia de 16 bits, no evaluaciones de calidad percibida.
- Resolución limitada a 512x512 en las pruebas; no se documenta soporte de otras resoluciones.
- Idioma: los prompts de prueba están en inglés; no se documenta comportamiento multilingüe.
- Repositorio con 0 descargas y 1 like en el momento de la consulta; ecosistema y soporte comunitario muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/XformAI-india/StableDiffusion-1.5-LCM-xrt
- Modelo fuente (denoiser y lector de prompt): https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Adaptador few-step: https://huggingface.co/latent-consistency/lcm-lora-sdv1-5
- Autoencoder ligero: https://huggingface.co/madebyollin/taesd
