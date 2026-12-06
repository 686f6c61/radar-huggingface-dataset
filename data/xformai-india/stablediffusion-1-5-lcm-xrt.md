# XformAI-india/StableDiffusion-1.5-LCM-xrt

## Resumen

Stable Diffusion 1.5, 4-step (XRT) es un paquete de pesos empaquetados en formato `.xrt` para el runtime propietario XRT, derivado de tres modelos de código abierto: el denoiser y el lector de prompts de Stable Diffusion 1.5, el adaptador de pocos pasos LCM-LoRA para SD 1.5 y el codificador/decodificador ligero TAESD. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión y cuantización de pesos existentes a un contenedor específico de un runtime móvil, con el objetivo de ejecutar generación de imágenes de 512x512 en cuatro pasos sobre hardware de telefonía (GPU Mali-G77 y CPU ARM).

El repositorio está publicado por XformAI-india y etiquetado explícitamente como material interno y privado ("Internal test files", "Private: not for release"), a la espera de revisar las licencias de todos los modelos fuente. La licencia declarada es "other", heredando las condiciones de cada modelo original, y no se especifican idiomas, pipeline ni métricas de calidad más allá de una comparación de fidelidad (PSNR) entre anchos de bits.

Es relevante ahora únicamente como referencia técnica para quienes trabajen con el runtime XRT o estudien estrategias de cuantización agresiva (de 16 a 3 bits) en modelos de difusión para dispositivos móviles. No es un modelo apto para producción general ni para uso comercial sin revisión legal previa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión latente (denoiser UNet de SD 1.5) con adaptador LCM-LoRA integrado y VAE ligero TAESD |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; resolución de 512x512, 4 pasos de muestreo) |
| Tipos de cuantización | 16, 8, 6, 5, 4 y 3 bits (denoiser, prompt reader, decoder y encoder por separado) |
| Idiomas soportados | no disponible (los prompts se procesan vía el lector de prompts de SD 1.5, orientado a inglés) |
| Licencia | other (cada modelo fuente conserva la licencia de su editor) |
| Formato de pesos | `.xrt` (packs propietarios del runtime XRT), no safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Stable Diffusion 1.5: un denoiser UNet que opera en espacio latente, un lector de prompts (text encoder) y un VAE. Sobre el denoiser se ha fusionado (antes del redondeo) el adaptador LCM-LoRA de latent-consistency, que permite generar imágenes en muy pocos pasos (4 en este caso) en lugar de los 20-50 habituales. El codificador y decodificador latentes se sustituyen por los de TAESD, mucho más pequeños (2.5 MB en 16 bits), lo que reduce drásticamente el peso del VAE a costa de cierta fidelidad de reconstrucción.

No hay entrenamiento nuevo ni datos de entrenamiento propios: el proceso consiste en empaquetar los checkpoints originales en archivos `.xrt` y aplicar cuantización post-entrenamiento. Los packs de 16 y 8 bits provienen directamente de los checkpoints (el denoiser de 8 bits se rehízo desde el checkpoint de precisión completa), mientras que los de 6, 5, 4 y 3 bits se redondearon a partir de los valores de 16 bits. Un pack de menos de 8 bits se expande a bytes al abrirse, por lo que solo ahorra tamaño de descarga y almacenamiento, no memoria ni tiempo de ejecución. El denoiser de 16 bits solo funciona en CPU, ya que los kernels GPU del runtime operan sobre bytes.

## Capacidades

- Generación de imágenes texto-a-imagen a 512x512 en 4 pasos de muestreo.
- Ejecución en dispositivos móviles mediante el runtime XRT (CPU y GPU Mali-G77).
- Selección de ancho de bits por componente (denoiser, prompt reader, decoder, encoder) y mezcla de anchos, por ejemplo denoiser de 8 bits con el resto en 16 bits.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente generativo de imágenes.
- Capacidades multilingües: no documentadas; hereda el comportamiento del text encoder de SD 1.5.
- Sin modo thinking, visión, audio ni otras capacidades especiales.

## Casos de uso

- Pruebas de integración del runtime XRT: el paquete sirve para validar que el motor carga correctamente los cuatro componentes (prompt, denoiser, decoder, encoder) y el archivo `sampler.txt` en un dispositivo móvil.
- Evaluación de cuantización en difusión: comparar la fidelidad (PSNR) y el tiempo de inferencia entre los packs de 16, 8, 6, 5, 4 y 3 bits sobre el mismo hardware para decidir qué ancho usar en un producto.
- Prototipado de generación de imágenes en Android: con el denoiser de 8 bits y GPU activa se generan dos imágenes en unos 20 s en un Dimensity 1200, suficiente para demos internas.
- Investigación sobre adaptadores de pocos pasos: estudiar cómo se comporta LCM-LoRA fusionado en los pesos del denoiser tras redondeo a distintos anchos.
- Benchmarking de decodificadores ligeros: medir el impacto de TAESD frente a un VAE completo en calidad y memoria en entornos con 2-3 GB de RAM.
- Validación de licencias y cadena de custodia: usar el paquete como caso de estudio para revisar la compatibilidad de licencias de SD 1.5, LCM-LoRA y TAESD antes de publicar derivados.

## Benchmarks y rendimiento

Los únicos datos publicados son de fidelidad y velocidad en hardware concreto (portátil sin especificar y teléfono Dimensity 1200 con Mali-G77), a 512x512, 4 pasos y dos prompts. La "cercanía" es PSNR frente a la imagen de 16 bits en la misma máquina.

| Bits | Cercanía portátil | Cercanía teléfono | CPU teléfono | GPU teléfono | Memoria pico (CPU / GPU) | Valoración visual |
|---|---|---|---|---|---|---|
| 16 | - | - | 50 s | no usada | 2.1 GB | referencia |
| 8 | 27 dB | 25-27 dB | 25 s | 17 s | 1.4 / 2.3 GB | misma escena y calidad |
| 6 | 22-24 dB | 23-26 dB | 40 s | 21 s | 2.2 GB | misma escena, pequeñas diferencias |
| 5 | 20 dB | 20-22 dB | 42 s | 21 s | 2.0 GB | misma escena, composición algo distinta |
| 4 | 15-16 dB | 17-18 dB | 40 s | 21 s | 1.9 GB | imagen limpia pero distinta |
| 3 | 11-13 dB | 13-15 dB | 41 s | 21 s | 1.8 GB | lavada y grisácea |

En la app con GPU activa, el denoiser de 8 bits generó dos imágenes en 20.1 s y 18.6 s con 3.1 GB de memoria pico. No hay resultados de benchmarks estándar de calidad de imagen (FID, CLIP score) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: entre 1.4 y 3.1 GB de memoria pico según ancho y si se usa CPU o GPU; el pack de 16 bits necesita unos 2.1 GB solo en CPU.
- GPU recomendadas: no hay recomendaciones oficiales; los datos publicados corresponden a una Mali-G77 integrada en un Dimensity 1200. No se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no confirmado; el runtime XRT está orientado a móvil y no se mencionan backends de escritorio con CUDA.
- Opciones de despliegue: exclusivamente el runtime XRT (versión de 2026-12-06 o posterior para los packs de 6, 5, 4 y 3 bits en GPU). No compatible con vLLM, llama.cpp, Ollama ni TGI, que no soportan el formato `.xrt`.
- Latencia y throughput: 17-21 s por imagen en GPU móvil y 25-50 s en CPU móvil, según el ancho; dos imágenes en ~20 s en la app con el pack de 8 bits.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stable Diffusion 1.5, 4-step (XRT) | Difusión latente + LCM-LoRA + TAESD | 4 | `.xrt` | other (heredada) | Repo privado, no para publicación |
| stable-diffusion-v1-5/stable-diffusion-v1-5 | Difusión latente | 20-50 | safetensors/diffusers | CreativeML OpenRAIL-M | Público en Hugging Face |
| latent-consistency/lcm-lora-sdv1-5 | Adaptador LoRA de pocos pasos | 4-8 | safetensors (LoRA) | OpenRAIL-M (heredada) | Público en Hugging Face |
| madebyollin/taesd | VAE ligero | no aplica | safetensors | MIT (según repo) | Público en Hugging Face |

La comparación directa con otros modelos de difusión de tamaño similar no está disponible en la información proporcionada, ya que no se publican parámetros totales ni métricas de calidad estándar.

## Limitaciones y advertencias

- Repositorio marcado como interno y privado: el autor indica explícitamente que no debe publicarse hasta revisar las licencias de todos los modelos fuente.
- Licencia "other" con condiciones heredadas de SD 1.5, LCM-LoRA y TAESD; el uso comercial requiere revisión legal caso por caso.
- El pack de 3 bits produce imágenes "lavadas y grisáceas"; el de 4 bits genera una imagen limpia pero distinta de la referencia, no fiel a la composición original.
- Un pack de menos de 8 bits se expande a bytes al abrirse: no reduce memoria ni tiempo, solo tamaño en disco y descarga.
- El denoiser de 16 bits solo funciona en CPU; los kernels GPU operan únicamente sobre bytes.
- Dependencia total del runtime XRT: sin él, los archivos `.xrt` no son utilizables con herramientas estándar.
- Riesgo de sesgos y alucinaciones visuales heredado de SD 1.5, incluidos sesgos demográficos y culturales del dataset original.
- Sin datos de idiomas soportados ni de calidad en prompts no ingleses.
- No hay métricas de calidad estándar (FID, CLIP score) ni evaluación humana sistemática.
- El rendimiento medido corresponde a un único dispositivo (Dimensity 1200) con el teléfono calentándose durante la prueba, por lo que los tiempos de CPU de las últimas filas son peores que en frío.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/XformAI-india/StableDiffusion-1.5-LCM-xrt
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Adaptador LCM-LoRA: https://huggingface.co/latent-consistency/lcm-lora-sdv1-5
- VAE ligero TAESD: https://huggingface.co/madebyollin/taesd
- Paper de LCM-LoRA: no disponible en la información proporcionada
- Blog o demo del runtime XRT: no disponible en la información proporcionada
