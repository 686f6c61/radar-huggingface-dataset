# simota1987/Idol-Turbo-GGUF

## Resumen

Idol-Turbo-GGUF es una conversión no oficial a 8 bits del modelo Idol Turbo, desarrollado originalmente por Sperid Labs. El modelo realiza la tarea de image-to-3D: a partir de una única imagen de entrada genera una representación 3D en forma de Gaussian splat. La conversión, publicada por el usuario simota1987 en Hugging Face, tiene como objetivo que el modelo pueda ejecutarse en la NPU de un teléfono móvil mediante el backend Hexagon de ggml.

El paquete incluye cinco ficheros GGUF que cubren todo el pipeline: un encoder de imágenes DINOv3 ViT-H+/16, un VAE de FLUX.2 (solo encoder, en F16), dos versiones del denoiser de Idol con los LoRA de Turbo ya fusionados (uno para los pasos de alto ruido y otro para el último paso) y un decodificador de Gaussian splats. El total ronda los 281 millones de parámetros según los metadatos del Hub y ocupa 2,1 GB en el repositorio.

Es relevante para desarrolladores interesados en generación 3D eficiente en dispositivos de consumo, porque demuestra una ruta práctica de despliegue de modelos de splatting gaussiano en hardware móvil. Conviene advertir, sin embargo, que los tensores han sido renombrados, divididos y reordenados para una implementación concreta de ggml, por lo que estos pesos no son intercambiables con ComfyUI ni con el código original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusión (denoiser con LoRA Turbo fusionado) + encoder DINOv3 ViT-H+/16 + VAE FLUX.2 + decodificador de Gaussian splat |
| Parametros totales | 281.231.872 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo image-to-3D, no basado en texto) |
| Tipos de cuantizacion | Q8_0 en matrices grandes del denoiser, decoder y encoder; tensores pequeños en F16/F32; VAE en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 + DINOv3 License (MIT para la base TripoSplat) |
| Formato de pesos | GGUF (`vae.gguf`, `dino.gguf`, `flow.gguf`, `flow_last.gguf`, `decoder.gguf`) |

## Arquitectura y entrenamiento

Idol Turbo es un modelo de image-to-3D que produce Gaussian splats a partir de una sola imagen. El pipeline tiene cuatro componentes: un encoder de imagen DINOv3 ViT-H+/16 que extrae características visuales, un VAE de FLUX.2 (encoder) para el espacio latente, un denoiser de difusión derivado de FLUX.2 con dos LoRA Turbo fusionados y un decodificador de Gaussian splats. La base de Idol es un fine-tuning de TripoSplat.

Esta conversión GGUF no ha realizado entrenamiento adicional. Los únicos cambios respecto a los pesos originales son: la fusión de ambos LoRA Turbo en el denoiser a fuerza 1.0 (generando `flow.gguf` para los pasos de alto ruido y `flow_last.gguf` para el último paso), la cuantización a Q8_0 de las matrices del denoiser, decoder y encoder, el mantenimiento de tensores pequeños en F16/F32 y el renombrado, división y reordenado de tensores para el backend Hexagon de ggml. La configuración de inferencia recomendada es de 5 pasos, sin guidance y con shift 3, usando `flow.gguf` en los cuatro primeros pasos y `flow_last.gguf` en el último.

## Capacidades

- Generación de Gaussian splats 3D a partir de una única imagen (image-to-3D).
- Despliegue en NPU de teléfonos móviles mediante el backend Hexagon de ggml.
- Pipeline de difusión en 5 pasos con LoRA Turbo fusionados, sin necesidad de guidance.
- Cuantización Q8_0 con tensores pequeños en F16/F32 para reducir huella de memoria.
- Integración con runtimes basados en ggml (no compatible con ComfyUI ni con el código original de Speridlabs).
- No soporta generación de texto, razonamiento, código ni tool calling: es un modelo puramente visual-3D.

## Casos de uso

- **Captura 3D desde móvil**: a partir de una foto tomada con el teléfono, generar un Gaussian splat 3D ejecutando la inferencia en la NPU Hexagon del dispositivo, sin enviar la imagen a la nube. Es adecuado porque el paquete GGUF está dimensionado específicamente para ese hardware.
- **Escaneo de producto en comercio electrónico**: convertir fotos de producto en representaciones 3D interactivas para visores web, usando los ficheros GGUF como backend en un servidor con soporte ggml. La salida en formato Gaussian splat se renderiza de forma eficiente en navegador.
- **Prototipado rápido de assets 3D para videojuegos**: generar borradores de mallas o splats a partir de concept art en 5 pasos de difusión, para iterar sobre ideas antes del modelado definitivo. El bajo número de pasos y la ausencia de guidance aceleran la generación.
- **Realidad aumentada**: incrustar objetos 3D generados en escenas AR móviles, aprovechando que el modelo corre en el propio dispositivo y evita latencia de red y problemas de privacidad.
- **Catalogación patrimonial o científica**: digitalizar objetos pequeños a partir de fotografías para obtener representaciones 3D consultables, usando el denoiser fusionado con Turbo para reducir el coste de inferencia frente al modelo original.
- **Generación de avatares o personajes estilizados**: el nombre del modelo (Idol) sugiere orientación a figuras o personajes; a partir de una ilustración o foto se obtiene un splat 3D que puede integrarse en visores o escenas virtuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM/RAM estimada**: el repositorio completo ocupa 2,1 GB. Los ficheros individuales pesan 68,9 MB (`vae.gguf`), 895,9 MB (`dino.gguf`), 434,4 MB (`flow.gguf`), 432,5 MB (`flow_last.gguf`) y 301,8 MB (`decoder.gguf`). La carga simultánea de todos los componentes ronda los 2,1 GB.
- **GPU recomendadas**: no se especifican GPU de escritorio. El objetivo declarado es la NPU Hexagon de teléfonos móviles con backend ggml.
- **Consumer GPU**: no hay datos de compatibilidad con RTX 4090, 3090 u otras GPU de consumo; el formato GGUF con backend Hexagon no es el camino natural para GPU de escritorio.
- **Opciones de despliegue**: runtime ggml con backend Hexagon (obligatorio para estos ficheros). No compatible con ComfyUI ni con el código original. Para esos entornos, usar `speridlabs/idol-turbo` o `Comfy-Org/Idol`.
- **Latencia y throughput**: no disponibles. La configuración de 5 pasos sin guidance sugiere inferencia rápida, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Idol-Turbo-GGUF (este) | ~281 M | no disponible | image-to-3D (Gaussian splat) | Apache 2.0 + DINOv3 License | Hugging Face (GGUF, no oficial) |
| speridlabs/idol-turbo | no disponible | no disponible | image-to-3D (Gaussian splat) | Apache 2.0 + DINOv3 License | Hugging Face (original, safetensors) |
| Comfy-Org/Idol | no disponible | no disponible | image-to-3D (Gaussian splat) | Apache 2.0 + DINOv3 License | Hugging Face (formato ComfyUI) |
| TripoSplat (base) | no disponible | no disponible | image-to-3D | MIT | Referenciado como base de Idol |

## Limitaciones y advertencias

- **Pesos no intercambiables**: los tensores están renombrados, divididos y reordenados para una implementación específica de ggml. ComfyUI y el código original de Speridlabs no pueden leerlos.
- **Conversión no oficial**: no es un producto oficial de Sperid Labs, VAST, Black Forest Labs ni Meta, y ninguna de estas entidades lo respalda.
- **Licencia compuesta**: Apache 2.0 para Idol, Idol Turbo y el VAE de FLUX.2; MIT para TripoSplat; y DINOv3 License para `dino.gguf`, que impone restricciones de uso (incluidas limitaciones militares, armas y otros usos prohibidos).
- **Sesgos y alucinación**: no se documentan sesgos específicos, pero como modelo generativo de 3D puede producir geometrías o texturas inconsistentes con la imagen de entrada; no se aportan evaluaciones cuantitativas.
- **Idiomas**: no aplica, es un modelo image-to-3D sin componente textual.
- **Compatibilidad de hardware**: diseñado para NPU Hexagon; no hay evidencia publicada de funcionamiento en GPU de escritorio con estos ficheros.
- **Madurez**: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- **Producción**: cualquier uso en producción debería validarse primero contra el modelo original `speridlabs/idol-turbo`, dado que esta conversión no ha sido entrenada ni evaluada de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/simota1987/Idol-Turbo-GGUF
- Modelo base: https://huggingface.co/speridlabs/idol-turbo
- Versión para ComfyUI: https://huggingface.co/Comfy-Org/Idol
- FLUX.2 klein 4B (origen del VAE): https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
