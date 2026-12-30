# yigitbalbasi/offline-image-generator-models

## Resumen

Repositorio de pesos convertidos para generacion de imagenes en local (on-device) a partir de Stable Diffusion 1.5 y de las variantes podadas BK-SDM Tiny y Small de Nota AI, empaquetados en formato LiteRT/TFLite para Android y CoreML (cuantizacion palettized de 6 bits, split-einsum) para iOS. El objetivo es ejecutar difusion texto-a-imagen completamente sin conexion en dispositivos moviles, concretamente en resolucion retrato de 384×832 (latente 104×48), pensada para fondos de pantalla.

El autor, yigitbalbasi, no reentrena ni ajusta los pesos: realiza unicamente la conversion y el empaquetado de los modelos originales, incluyendo el tokenizador (vocab.json y merges.txt) y un clasificador de seguridad NSFW de Marqo para Android. El repositorio ocupa 26,0 GB e incluye variantes de UNet con distintos compromisos de memoria pico (SD 1.5, BK-SDM-Small y dos builds de BK-SDM-Tiny), lo que permite elegir el modelo segun las restricciones de RAM/VRAM del dispositivo.

Su relevancia radica en que cubre un nicho poco atendido: pipelines de difusion listos para inferencia offline en Android (LiteRT) e iOS (CoreML), con licencia CreativeML Open RAIL-M heredada de los modelos base y un clasificador de seguridad bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusion latente (Stable Diffusion 1.5 / BK-SDM) con text encoder y VAE decoder |
| Parametros totales | No disponible (los pesos estan en formato TFLite/CoreML, no como safetensors con conteo declarado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen; entrada de texto limitada por el tokenizador CLIP de SD 1.5) |
| Tipos de cuantizacion | FP16 en LiteRT (sufijo `fp16`); palettized de 6 bits en CoreML (`coreml-6bit-se`) |
| Idiomas soportados | No disponibles (prompts en ingles segun el tokenizador CLIP heredado; no se declara soporte multilingue) |
| Licencia | CreativeML Open RAIL-M (SD 1.5 y BK-SDM); Apache 2.0 para el clasificador NSFW de Marqo |
| Formato de pesos | TFLite (LiteRT) y CoreML `.mlmodelc` |

## Arquitectura y entrenamiento

Los modelos son arquitecturas de difusion latente estandar: un text encoder (CLIP) que convierte el prompt en embeddings, un UNet que ejecuta el proceso de denoising en el espacio latente y un VAE decoder que reconstruye la imagen final. BK-SDM Tiny y Small son versiones podadas por Nota AI del SD 1.5, con bloques del UNet eliminados para reducir parametros y memoria a cambio de algo de calidad. La resolucion de trabajo es 384×832 con latente de 104×48, adaptada a pantallas de movil en vertical.

No hay entrenamiento ni fine-tuning por parte del autor: la model card indica explicitamente que los pesos "no se reentrenan ni se ajustan". El trabajo consiste en conversion y empaquetado a LiteRT (Android, UNet en FP16) y CoreML (iOS, palettized 6 bits con split-einsum). Los commits de origen estan fijados (SD 1.5 en `451f4fe1...`, BK-SDM Tiny/Small en `0364108e...`/`572238db...`, detector NSFW de Marqo en `0c26ec22...`), lo que garantiza reproducibilidad.

## Capacidades

- Generacion texto-a-imagen en local sin conexion, en resolucion retrato 384×832.
- Paquetes especificos por plataforma: LiteRT/TFLite para Android y CoreML 6 bits para iOS.
- Tres variantes de UNet con distintos niveles de memoria pico (SD 1.5, BK-SDM-Small y BK-SDM-Tiny en dos builds).
- Clasificador de seguridad NSFW (`nsfw-384.tflite`) incluido para Android; para iOS se indica un `SafetyChecker.mlmodelc` externo de 512×512 procedente de `apple/coreml-stable-diffusion-v1-5-palettized`.
- Tokenizador CLIP incluido (vocab.json y merges.txt).
- No se declara soporte de tool calling, agentes, razonamiento extendido, vision, audio ni multilingue.

## Casos de uso

- Fondos de pantalla generativos sin conexion en apps Android: usando los TFLite FP16 de LiteRT y el UNet BK-SDM-Tiny (build r2, de menor memoria pico) se puede generar un fondo 384×832 en el propio dispositivo sin enviar prompts a servidores.
- Generacion de fondos en iOS con CoreML 6 bits: las variantes `coreml-6bit-se` permiten ejecutar el pipeline con el respaldo de Apple Silicon/Neural Engine, manteniendo la generacion completamente local.
- Aplicaciones de privacidad por diseno: al no salir el prompt del dispositivo, encaja en escenarios regulados (datos sensibles o entornos sin conectividad) donde subir texto a un servicio en la nube no es aceptable.
- Filtrado de contenido en el propio dispositivo: el `nsfw-384.tflite` (Marqo, Apache 2.0) permite descartar imagenes generadas antes de mostrarlas al usuario, sin depender de un clasificador remoto.
- Prototipado rapido de difusion en movil: sirve para validar latencias y consumo de memoria reales (UNet podado BK-SDM frente a SD 1.5) antes de integrar un motor propio.
- Personalizacion de fondos en apps de ocio o productividad: combinando prompts variados y el tokenizador CLIP, se pueden ofrecer galerias generativas locales con moderacion integrada.
- Inferencia offline en dispositivos sin GPU: al estar los modelos en FP16 TFLite y con variantes podadas, se puede evaluar el punto de equilibrio calidad/memoria en terminales de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no cuantificada en la model card; el repositorio pesa 26,0 GB y la variante BK-SDM-Tiny-r2 se indica como la de menor memoria pico, mientras que SD 1.5 y BK-SDM-Small consumen mas.
- GPU recomendadas: no especificadas por el autor. Para Android se asume el backend GPU LiteRT; para iOS, CoreML con Neural Engine/GPU.
- Dispositivos de consumo: no se listan modelos concretos de movil; la eleccion entre Tiny, Small y SD 1.5 depende de la memoria disponible.
- Opciones de despliegue: LiteRT/TFLite (Android) y CoreML `.mlmodelc` (iOS). No se indica soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a difusion en movil).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato / plataforma | Variantes | Licencia | Notas |
|---|---|---|---|---|
| Este repositorio (yigitbalbasi) | TFLite + CoreML | SD 1.5, BK-SDM Tiny, BK-SDM Small | CreativeML Open RAIL-M (+ Apache 2.0 NSFW) | Conversion sin reentrenamiento, 384×832, 26,0 GB |
| apple/coreml-stable-diffusion-v1-5-palettized | CoreML | SD 1.5 palettized | CreativeML Open RAIL-M | Fuente del SafetyChecker iOS; solo iOS/CoreML |
| nota-ai/bk-sdm-tiny y bk-sdm-small | Pesos originales (PyTorch) | Tiny y Small | CreativeML Open RAIL-M | Base de las variantes podadas; no empaquetadas para movil |
| stable-diffusion-v1-5/stable-diffusion-v1-5 | Safetensors | SD 1.5 | CreativeML Open RAIL-M | Modelo base original, sin conversion on-device |

## Limitaciones y advertencias

- Hereda los sesgos y riesgos de contenido de SD 1.5 y BK-SDM; el clasificador NSFW solo detecta una categoria concreta de contenido no deseado.
- Riesgo de alucinacion visual y de resultados incoherentes en prompts complejos, propio de los modelos de difusion; especialmente en las variantes podadas BK-SDM.
- Resolucion fija 384×832: no hay soporte para otras proporciones o resoluciones mayores.
- Idioma: no se declara soporte multilingue; el tokenizador CLIP de SD 1.5 esta pensado para ingles.
- Licencia CreativeML Open RAIL-M: restricciones de uso del parrafo 5 y del Anexo A aplican tambien a las imagenes generadas; el uso comercial esta permitido con esas restricciones.
- El `SafetyChecker.mlmodelc` de iOS no se redistribuye aqui: el cliente debe descargarlo de `apple/coreml-stable-diffusion-v1-5-palettized` en el commit indicado, lo que introduce una dependencia externa.
- Los pesos no han sido reentrenados ni verificados por el autor mas alla de la conversion; la calidad fidelity depende de los modelos base.
- No aplica a entornos de servidor con inferencia de alto throughput: el foco es generacion on-device, no despliegue escalable en GPU.

## Enlaces

- Hugging Face: https://huggingface.co/yigitbalbasi/offline-image-generator-models
- Modelo base SD 1.5: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- BK-SDM Tiny: https://huggingface.co/nota-ai/bk-sdm-tiny
- BK-SDM Small: https://huggingface.co/nota-ai/bk-sdm-small
- Detector NSFW Marqo: https://huggingface.co/Marqo/nsfw-image-detection-384
- CoreML SD 1.5 palettized (SafetyChecker iOS): https://huggingface.co/apple/coreml-stable-diffusion-v1-5-palettized
