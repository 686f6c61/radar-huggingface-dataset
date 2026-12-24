# yigitbalbasi/offline-image-generator-models

## Resumen

Repositorio de modelos de generacion de imagenes offline para movil basados en Stable Diffusion 1.5, convertidos para ejecucion on-device en Android (formato LiteRT/TFLite en FP16) e iOS (CoreML cuantizado a 6 bits para Apple Silicon). Lo publica el usuario yigitbalbasi y su proposito es ofrecer una tuberia completa (text encoder, UNet y VAE decoder) para generar fondos de pantalla verticales de 384×832 pixeles (latente 104×48) sin conexion a red.

Los pesos proceden directamente de Stable Diffusion 1.5 sin reentrenamiento ni fine-tuning; unicamente se han convertido y empaquetado. El repositorio incluye tambien un clasificador de seguridad NSFW de 384×384 en LiteRT para Android y remite a `apple/coreml-stable-diffusion-v1-5-palettized` para el clasificador de seguridad en iOS.

Es relevante porque reduce la barrera de entrada para generar imagenes en dispositivos sin GPU dedicada, con un tamano total de repositorio de 3,0 GB y soporte simultaneo de dos stacks moviles (LiteRT y CoreML). Su licencia CreativeML Open RAIL-M impone restricciones de uso basadas en casos concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion 1.5 (texto a imagen latente: text encoder + UNet + VAE decoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es modelo de lenguaje; resolucion de imagen 384×832, latente 104×48) |
| Tipos de cuantizacion | FP16 (Android LiteRT) y 6 bits (iOS CoreML palettized) |
| Idiomas soportados | no disponibles (prompts en texto; no se especifican idiomas) |
| Licencia | CreativeML Open RAIL-M (pesos SD 1.5) + Apache 2.0 (clasificador NSFW de Marqo) |
| Formato de pesos | TFLite/LiteRT (`.tflite`) y CoreML (`.mlmodelc`) |

## Arquitectura y entrenamiento

El modelo es una conversión de Stable Diffusion 1.5, un modelo de difusion latente compuesto por un text encoder (CLIP), una red UNet con bloques de atencion y un VAE decoder. La version generada usa resolucion vertical 384×832, lo que corresponde a un latente de 104×48. No hay reentrenamiento ni fine-tuning: los pesos son los publicados en `stable-diffusion-v1-5/stable-diffusion-v1-5` en el commit `451f4fe16113bff5a5d2269ed5ad43b0592e9a14`.

Las conversiones se han realizado por separado para Android e iOS: en Android se usan ficheros `.tflite` en FP16 denominados `text_encoder.tflite`, `unet.tflite` y `vae_decoder.tflite`; en iOS se usan ficheros `.mlmodelc` cuantizados a 6 bits (`TextEncoder.mlmodelc`, `Unet.mlmodelc`, `VAEDecoder.mlmodelc`). El tokenizador se distribuye en ambos casos como `vocab.json` y `merges.txt`. Como filtro de seguridad en Android se incluye `nsfw-384.tflite`, de Marqo NSFW Image Detection 384, bajo Apache 2.0; en iOS el `SafetyChecker.mlmodelc` no se aloja y el cliente debe descargarlo desde `apple/coreml-stable-diffusion-v1-5-palettized` en el commit `04a6a0bdd66fb8da470c14e56d762343ef579d88`. Los detalles completos de modificacion estan en el fichero `NOTICE`.

## Capacidades

- Generacion de imagenes a partir de texto (texto a imagen) con Stable Diffusion 1.5 en resolucion vertical 384×832.
- Inferencia completamente offline en dispositivos Android (LiteRT/TFLite) e iOS (CoreML).
- Generacion orientada a fondos de pantalla y contenido vertical de formato movil.
- Ejecucion on-device mediante `litert` en Android y `coreml` en iOS.
- Clasificacion NSFW localizada: `nsfw-384.tflite` en Android; SafetyChecker externo en iOS.
- Sin capacidades de vision, audio, tool calling ni agentes; no es un modelo multimodal de entrada.
- Idiomas y control de prompts: no disponible en la documentacion proporcionada.

## Casos de uso

- Generacion de fondos de pantalla personalizados en apps Android: la app invoca los `.tflite` FP16 locales para producir fondos 384×832 sin red, reduciendo latencia y evitando costes de API.
- Fondos de pantalla personalizados en iOS: la app usa los `.mlmodelc` cuantizados a 6 bits para ejecutar SD 1.5 en el dispositivo, con menor huella de memoria que FP16.
- Funcionalidad de generacion de imagenes sin conexion: util en escenarios sin cobertura o con requisitos de privacidad fuertes, donde los prompts no deben abandonar el dispositivo.
- Aplicaciones de escritorio movil o utilidades de personalizacion: previsualizacion ligera de fondos para widgets, tarjetas o pantallas de bloqueo a 384×832.
- Prototipado de investigacion sobre difusion en el borde: permite comparar la calidad y latencia de SD 1.5 en LiteRT frente a CoreML bajo el mismo checkpoint base.
- Cumplimiento de moderacion local: uso del clasificador `nsfw-384.tflite` para filtrar salidas antes de mostrarlas al usuario, sin depender de servicios externos de moderacion.
- Cualquier motor de inferencia movil compatible con LiteRT o CoreML: integracion de los ficheros en pipelines de generacion con prompts en texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio completo pesa 3,0 GB; el despliegue en Android usa FP16 y en iOS 6 bits, lo que reduce la huella en iOS. No se proporcionan cifras concretas de memoria pico.
- GPU recomendadas: ejecucion on-device; se requiere GPU movil compatible con LiteRT (Android) o Neural Engine / GPU de Apple Silicon (iOS) para el rendimiento previsto.
- Cabe en moviles modernos con LiteRT (Android) y CoreML (iOS); no se indican modelos concretos de dispositivo.
- Opciones de despliegue: LiteRT/TFLite en Android y CoreML en iOS; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este formato).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/resolucion | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| yigitbalbasi/offline-image-generator-models | no disponible | 384×832 (latente 104×48) | CreativeML Open RAIL-M | Hugging Face, LiteRT + CoreML | Conversion movil de SD 1.5 |
| stable-diffusion-v1-5/stable-diffusion-v1-5 | no disponible en esta fuente | 512×512 nativo | CreativeML Open RAIL-M | Hugging Face | Checkpoint original no movil |
| apple/coreml-stable-diffusion-v1-5-palettized | no disponible | no disponible | CreativeML Open RAIL-M (SD 1.5) | Hugging Face | Conversion CoreML de Apple; usado como origen del SafetyChecker |

## Limitaciones y advertencias

- Sesgos: hereda los sesgos conocidos de Stable Diffusion 1.5 en generacion de personas y estereotipos; no hay evaluacion propia en la documentacion.
- Alucinacion visual: como todo modelo de difusion de 512 px original traducido a 384×832, puede producir artefactos anatomicos y de composicion.
- La resolucion vertical 384×832 no coincide con la distribucion de entrenamiento nativa de SD 1.5; los resultados pueden degradar la calidad si no se ajustan prompts y pasos.
- Restricciones legales: CreativeML Open RAIL-M incluye restricciones de uso del parrafo 5 y del Anexo A (uso basado en casos), aplicables tanto a los pesos como a las salidas generadas; revisar antes de uso comercial.
- El SafetyChecker de iOS no se aloja en este repositorio; el cliente debe descargarlo de forma externa desde la referencia indicada, con riesgo de versiones desalineadas.
- Licencias mezcladas: pesos SD 1.5 bajo RAIL-M y clasificador NSFW de Marqo bajo Apache 2.0; verificar cumplimiento de ambos.
- Sin informacion sobre idiomas de prompts, rendimiento ni accuracy de la generacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha; no hay evidencia publica de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/yigitbalbasi/offline-image-generator-models
- Stable Diffusion 1.5 (origen): https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5 (commit `451f4fe16113bff5a5d2269ed5ad43b0592e9a14`)
- Clasificador NSFW de Marqo: https://huggingface.co/Marqo/nsfw-image-detection-384 (commit `0c26ec22111b83f106d72a55f611ec35962bcb65`)
- SafetyChecker CoreML de Apple: https://huggingface.co/apple/coreml-stable-diffusion-v1-5-palettized (commit `04a6a0bdd66fb8da470c14e56d762343ef579d88`)
- Licencia CreativeML Open RAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
