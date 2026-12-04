# wasi-master/sdxs-512-dreamshaper-mnn

## Resumen

SDXS-512-DreamShaper en formato MNN es una conversión del modelo de difusión SDXS-512-DreamShaper de IDKiro, un modelo de texto a imagen destilado de DreamShaper 8 que genera una imagen de 512 x 512 píxeles en un único paso de inferencia. Esta versión concreta ha sido exportada a ONNX y convertida a MNN con pesos en float16 por el usuario wasi-master, con el objetivo específico de integrarla en WM Keyboard, un teclado para Android que permite generar stickers directamente desde el teclado.

La relevancia de esta ficha no reside en el modelo base (bien conocido en la comunidad de difusión rápida), sino en el formato de distribución: pesos MNN optimizados para despliegue en dispositivos móviles, sin dependencia de PyTorch ni de diffusers en tiempo de ejecución. El repositorio ocupa 0,9 GB y se compone de cuatro ficheros MNN (text encoder, UNet, VAE decoder y merges de BPE) más un JSON de configuración.

Es un artefacto muy especializado: no es un modelo entrenado desde cero, sino una conversión de inferencia con requisitos de ejecución muy concretos (float32, sin fusión de transformadores de MNN, un solo paso en t = 999 sin guidance). Cualquier uso fuera de ese contexto debe validarse empíricamente, ya que el autor documenta una PSNR de 30,9 dB frente a diffusers sobre el mismo ruido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión latente (UNet) destilada a un paso, con text encoder CLIP y decoder TAESD |
| Parametros totales | no disponible (el UNet en float16 ocupa 632.280.940 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (prompt de texto; sin límite documentado) |
| Tipos de cuantizacion | float16 en los pesos MNN; la inferencia debe ejecutarse en float32 |
| Idiomas soportados | no disponible (el prompt se procesa con tokenizador BPE de CLIP, orientado a inglés) |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | MNN (`.mnn`), exportado previamente a ONNX |

## Arquitectura y entrenamiento

El modelo base SDXS-512-DreamShaper, obra de Yuda Song, Zehao Sun y Xuanwu Yin, es una destilación de DreamShaper 8 (Lykon) que colapsa el proceso de difusión en un único paso de muestreo. La arquitectura es una UNet de difusión latente estándar acompañada de un text encoder CLIP y un decoder TAESD (de Ollin Boer Bohan), que sustituye al VAE completo para reducir coste de decodificación. El resultado es un pipeline texto a imagen de 512 x 512 píxeles con una sola evaluación de la red.

Esta conversión concreta no aporta entrenamiento nuevo: parte de la revisión `76f720262bb051da75666b22c902a78c8e16c763` del modelo original, exporta a ONNX y convierte a MNN con pesos en float16. El autor advierte de dos condiciones de ejecución que alteran la salida si no se respetan: ejecutar en float32 y desactivar la fusión de transformadores de MNN. La configuración de referencia está en `sdxs-ds-wmimage.json` y el script de conversión es `convert_sd.py` del repositorio WM Keyboard. La fidelidad frente a diffusers se cifra en 30,9 dB de PSNR sobre el mismo ruido a 512 x 512.

## Capacidades

- Generación de imágenes a partir de prompts de texto en un solo paso de inferencia, a 384 o 512 píxeles.
- Generación sin classifier-free guidance (el paso se ejecuta en t = 999 sin guidance), lo que elimina la duplicación de cómputo típica de la inferencia con guidance.
- Decodificación rápida mediante TAESD, pensada para entornos con recursos limitados.
- Integración nativa con WM Keyboard para crear stickers desde el teclado en Android.
- Sin soporte documentado de tool calling, agentes, razonamiento multi-paso, visión de entrada, audio ni modo thinking.
- Capacidades multilingües no documentadas; el tokenizador es el BPE de CLIP, con cobertura práctica limitada fuera del inglés.
- Sin filtro de seguridad incorporado en el repositorio: el filtrado se delega en un modelo externo de detección de NSFW.

## Casos de uso

- Generación de stickers en el teclado Android: WM Keyboard invoca el modelo MNN para producir una imagen de 512 x 512 a partir del texto del usuario y la inserta en la conversación; el tamaño reducido del repo (0,9 GB) y la inferencia en un paso lo hacen viable en un dispositivo móvil.
- Prototipado de interfaces de texto a imagen en móvil: sirve para validar pipelines MNN completos (text encoder, UNet, decoder) sin arrastrar PyTorch ni diffusers al binario de la aplicación.
- Aplicaciones de mensajería con generación local: al no requerir servidor, permite crear imágenes personalizadas sin enviar el prompt a un tercero, con la salvedad de que el filtrado NSFW debe añadirse aparte.
- Pruebas de fidelidad de conversión: útil como caso de referencia para medir la degradación de un pipeline de difusión al pasar de diffusers a MNN, usando la PSNR de 30,9 dB como línea base.
- Despliegue en hardware de bajas prestaciones: la combinación de un solo paso más TAESD reduce el coste computacional frente a un modelo de difusión de 20-50 pasos, lo que encaja en GPUs integradas o SoCs móviles.
- Generación de avatares e iconos de baja resolución: para imágenes de 512 px con estilo ilustrado (herencia de DreamShaper), el modelo es adecuado en flujos donde la latencia importa más que el detalle fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato cuantitativo aportado por el autor es la fidelidad de la conversión: PSNR de 30,9 dB frente a diffusers sobre el mismo ruido a 512 x 512.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el conjunto de pesos en float16 suma aproximadamente 0,88 GB (UNet 632 MB, text encoder 247 MB, decoder 2,5 MB), por lo que la inferencia en float32 requiere al menos el doble para los pesos, más activaciones.
- GPU recomendadas: no documentadas por el autor; el destino declarado es Android mediante MNN, no GPU de servidor.
- GPU de consumo: por tamaño de pesos, cabe en GPUs de consumo con 4 GB o más de VRAM, aunque no hay validación publicada en ese entorno.
- Opciones de despliegue: runtime MNN exclusivamente; no se distribuyen pesos en safetensors, GGUF ni formatos para vLLM, llama.cpp, Ollama o TGI.
- Condiciones obligatorias: ejecución en float32, sin fusión de transformadores de MNN, un paso en t = 999 sin guidance, resolución de 384 o 512 píxeles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pasos de inferencia | Licencia | Formato |
|---|---|---|---|---|---|
| sdxs-512-dreamshaper-mnn (esta ficha) | no disponible (UNet 632 MB en fp16) | no aplica | 1 | OpenRAIL++-M | MNN |
| IDKiro/sdxs-512-dreamshaper | mismo modelo base | no aplica | 1 | OpenRAIL++-M | diffusers / safetensors |
| Lykon/dreamshaper-8 | no disponible | no aplica | 20-50 típicos | OpenRAIL-M | diffusers / safetensors |
| SDXL-Turbo (referencia de difusión rápida) | no disponible en la información disponible | no aplica | 1-4 | OpenRAIL++-M | diffusers / safetensors |

La comparación relevante es contra el modelo original de IDKiro: esta versión intercambia fidelidad exacta (30,9 dB de PSNR) por portabilidad a MNN y ejecución móvil. Frente a DreamShaper 8, gana en latencia (un paso frente a decenas) a costa de control fino y variedad.

## Limitaciones y advertencias

- No es un modelo entrenado: es una conversión de inferencia; no debe esperarse calidad superior al SDXS-512-DreamShaper original.
- La salida cambia si se ejecuta en float16 o si se activa la fusión de transformadores de MNN; ambas condiciones están prohibidas por el autor.
- Solo funciona correctamente con un paso en t = 999 y sin guidance; otros ajustes de muestreo no están validados.
- Resolución limitada a 384 o 512 píxeles; no hay soporte documentado de resoluciones superiores.
- Sin filtro de seguridad en el repositorio: el uso en producción exige añadir un clasificador NSFW externo, como el que emplea WM Keyboard.
- La licencia CreativeML Open RAIL++-M impone restricciones de uso del Anexo A que se transmiten a cualquier modelo derivado; su redistribución obliga a incluir la licencia e indicar los cambios realizados.
- Riesgo de alucinación visual y de sesgos heredados de DreamShaper 8 y de los datos de entrenamiento de CLIP; no hay evaluación de sesgos publicada.
- Idiomas no documentados; los prompts en castellano pueden degradar la calidad frente al inglés.
- Cero descargas y cero likes en el momento de la consulta: sin validación comunitaria ni informes de fallos.
- Fecha de creación del repositorio posterior a la fecha actual de referencia; conviene verificar la vigencia del artefacto antes de integrarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wasi-master/sdxs-512-dreamshaper-mnn
- Modelo base: https://huggingface.co/IDKiro/sdxs-512-dreamshaper
- DreamShaper 8: https://huggingface.co/Lykon/dreamshaper-8
- Decoder TAESD: https://huggingface.co/madebyollin/taesd
- Proyecto WM Keyboard: https://github.com/wasi-master/wmkeyboard
- Script de conversión: https://github.com/wasi-master/wmkeyboard/blob/main/tools/imagegen/convert_sd.py
- Detector NSFW usado por WM Keyboard: https://huggingface.co/wasi-master/nsfw-image-detection-mnn
