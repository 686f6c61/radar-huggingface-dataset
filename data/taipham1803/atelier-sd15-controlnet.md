# taipham1803/atelier-sd15-controlnet

## Resumen

Atelier sketch variations es un paquete de modelos Core ML para generación de imágenes en dispositivo (on-device) que combina Stable Diffusion v1.5 con ControlNet v1.1 line art. Lo publica el usuario taipham1803 en Hugging Face y constituye el paquete de modelo que descarga la función Variations de Atelier, una aplicación de dibujo para iPad. El modelo no se ejecuta en servidores: se descarga una vez y se infiere íntegramente en el iPad, aprovechando la Apple Neural Engine (ANE).

La relevancia de este artefacto es fundamentalmente práctica: demuestra un pipeline completo de difusión condicionada por boceto (line art) compilado para Core ML con cuantización de 6 bits por paletas y SPLIT_EINSUM_V2, lo que reduce el peso del paquete a 1,71 GB y permite inferencia local sin subir dibujos ni imágenes a la nube. Está pensado para iOS 17 o superior y requiere un chip Apple M1 o posterior.

No se trata de un modelo de lenguaje ni de un transformer de texto: es una adaptación de un modelo de difusión de imágenes (Stable Diffusion 1.5, ~860M parámetros en el UNet) con un adaptador ControlNet v1.1 line art. La información disponible no incluye datos de entrenamiento, benchmarks ni métricas de calidad de generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion v1.5 (UNet + VAE + text encoder CLIP) con adaptador ControlNet v1.1 line art; compilado a Core ML |
| Parametros totales | no disponible (el UNet de SD 1.5 ronda los 860M; el paquete completo no declara el total) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusión de imágenes; no aplica contexto de texto en tokens de LLM) |
| Tipos de cuantizacion | 6 bits palettized (SPLIT_EINSUM_V2) en UNet y ControlNet; text encoder, VAE decoder y safety checker proceden del paquete palettized de Apple |
| Idiomas soportados | no disponible (el prompt de texto se procesa con el text encoder CLIP de SD 1.5, predominantemente inglés) |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | Apple Archive (.aar) que contiene .mlmodelc compilados (Core ML); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El paquete es una conversión, no un entrenamiento desde cero. Reutiliza Stable Diffusion v1.5 (commit 451f4fe) como modelo base, el ControlNet v1.1 line art de lllyasviel (commit 8a158f5) como adaptador de condicionamiento y los componentes de text encoder, VAE decoder y safety checker del paquete apple/coreml-stable-diffusion-v1-5-palettized (commit 04a6a0b). La conversión a Core ML se realizó con el runtime apple/ml-stable-diffusion (commit ea2805d), usando la configuración SPLIT_EINSUM_V2 y cuantización de 6 bits por paletas.

El pipeline es image-to-image condicionado por line art: el ControlNet recibe un mapa de líneas (boceto) y guía al UNet para generar variaciones que respetan la estructura del dibujo. El paquete incluye además un SafetyChecker.mlmodelc, lo que implica un filtro de contenido en la inferencia. No hay información sobre el dataset de entrenamiento original de SD 1.5 ni de ControlNet v1.1 más allá de lo que declaran sus repositorios de origen, ni sobre procesos de RLHF/DPO (no aplicables a este tipo de modelo).

## Capacidades

- Generación de imágenes a partir de un boceto de line art y un prompt de texto (image-to-image condicionado).
- Variaciones creativas sobre un dibujo existente manteniendo la estructura de líneas.
- Inferencia totalmente local en dispositivo con Apple Neural Engine, sin envío de datos a la nube.
- Filtro de seguridad integrado (SafetyChecker) para bloquear contenido no permitido.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No es un modelo multimodal de comprensión: no describe imágenes ni responde preguntas sobre ellas.
- Capacidades multilingües no documentadas; el text encoder CLIP de SD 1.5 está orientado a inglés.

## Casos de uso

- Bocetado y variaciones en apps de dibujo para iPad: la función Variations de Atelier usa el paquete para generar alternativas de un sketch sin conexión, aprovechando la ANE y la privacidad del procesamiento local.
- Prototipado de ilustración: un artista parte de un line art rápido y obtiene varias versiones coloreadas o estilizadas para elegir una dirección antes de trabajar en detalle.
- Diseño de personajes y concept art: iterar sobre siluetas y contornos manteniendo la pose gracias al condicionamiento line art.
- Storyboarding y previsualización: generar viñetas a partir de bocetos de encuadre para presentaciones internas.
- Educación y talleres de dibujo: mostrar cómo un mismo boceto puede dar lugar a resultados distintos según el prompt, todo en local y sin subir material del alumno.
- Aplicaciones de privacidad estricta: cualquier flujo creativo en el que no se pueda enviar el dibujo del usuario a un servidor, dado que la inferencia ocurre íntegramente en el dispositivo.
- Distribución como paquete empaquetado en apps iOS/iPadOS: integración vía apple/ml-stable-diffusion para añadir generación de imágenes sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Requiere un chip Apple M1 o posterior (Apple Silicon); no funciona en GPUs NVIDIA ni en CPU x86 convencional.
- Espacio en disco: paquete de 1,71 GB comprimido (.aar) y 1,77 GB descomprimido.
- Memoria: no disponible de forma explícita; la cuantización a 6 bits palettized está pensada para reducir el uso de memoria en dispositivos Apple.
- Despliegue: runtime apple/ml-stable-diffusion (MIT) con Core ML; no compatible con vLLM, llama.cpp, Ollama ni TGI, que son para modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.
- Sistema operativo: iOS 17 o superior según los metadatos de los .mlmodelc.

## Comparativa con modelos similares

| Modelo | Base | Condicionamiento | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atelier sketch variations (este) | SD 1.5 | ControlNet v1.1 line art | Core ML (.mlmodelc en .aar) | CreativeML OpenRAIL-M | Hugging Face, paquete para iOS |
| apple/coreml-stable-diffusion-v1-5-palettized | SD 1.5 | Sin ControlNet | Core ML | CreativeML OpenRAIL-M | Hugging Face |
| lllyasviel/control_v11p_sd15_lineart | SD 1.5 | ControlNet v1.1 line art | Diffusers / safetensors | CreativeML OpenRAIL-M | Hugging Face |
| stable-diffusion-v1-5/stable-diffusion-v1-5 | SD 1.5 | Ninguno | safetensors | CreativeML OpenRAIL-M | Hugging Face |

La diferencia principal frente a los modelos de origen es el empaquetado: este repositorio integra UNet + ControlNet + text encoder + VAE + safety checker ya compilados para Core ML, mientras que los originales requieren conversión y ensamblaje manual.

## Limitaciones y advertencias

- Sesgos: hereda los sesgos de Stable Diffusion 1.5 y de su dataset de entrenamiento; no se documentan mitigaciones específicas.
- Alucinación visual: puede generar detalles incoherentes con el boceto o el prompt, especialmente en line art ambiguo.
- El safety checker "puede pasar por alto o bloquear erróneamente contenido", según advierte el autor.
- Restricciones de licencia CreativeML OpenRAIL-M: prohibido usar el modelo o su salida para infringir la ley, explotar o dañar a menores, difundir información falsa verificable con ánimo de dañar, difamar o acosar, tomar decisiones totalmente automatizadas que perjudiquen derechos legales, discriminar, explotar a grupos vulnerables, dar consejo médico, o para fines de justicia, aplicación de la ley, inmigración o asilo. Quien redistribuya el paquete debe transmitir estas restricciones.
- Uso comercial permitido bajo OpenRAIL-M, pero sujeto a las restricciones del Anexo A y a la obligación de propagar la licencia.
- Dependencia de hardware: solo Apple Silicon (M1 o posterior) e iOS 17+; no hay versión para otras plataformas.
- No apta para tareas de lenguaje, razonamiento, código ni agentes; su alcance es exclusivamente generación de imágenes condicionada por line art.
- El autor no ofrece garantías ("as is") sobre la conversión.
- Idiomas: no hay soporte multilingüe documentado; los prompts en castellano pueden rendir peor que en inglés.

## Enlaces

- Repositorio del modelo: https://huggingface.co/taipham1803/atelier-sd15-controlnet
- Modelo base Stable Diffusion v1.5: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Componentes Core ML de Apple: https://huggingface.co/apple/coreml-stable-diffusion-v1-5-palettized
- ControlNet v1.1 line art: https://huggingface.co/lllyasviel/control_v11p_sd15_lineart
- Runtime de conversión e inferencia: https://github.com/apple/ml-stable-diffusion
