# yigitbalbasi/offline-image-generator-models

## Resumen

`yigitbalbasi/offline-image-generator-models` es un repositorio publicado por el usuario yigitbalbasi que agrupa conversiones a formato móvil de modelos de difusión latente para generación de imágenes offline en Android e iOS. Incluye pesos de Stable Diffusion 1.5 y de las variantes destiladas BK-SDM-Tiny y BK-SDM-Small, todos en resolución retrato `384×832` con latente `104×48`, convertidos a LiteRT/TFLite (FP16) y a Core ML (SE, 6 bits). Los pesos no se reentrenaron ni se ajustaron finamente: se trata de conversiones y empaquetado de artefactos para inferencia en dispositivo.

El repositorio está orientado a la generación de fondos de pantalla y otros flujos gráficos en dispositivos con recursos limitados, e incluye además un clasificador de seguridad NSFW de 384 px para Android y referencias al SafetyChecker de Core ML para iOS. Su relevancia práctica radica en que ofrece un conjunto coherente de artefactos listos para integrar en aplicaciones móviles sin dependencias de servidor, con una separación explícita por presupuesto de memoria (unet para teléfonos de ~4 GB y ~6 GB de RAM) y con la atribución de licencias ya documentada.

La información pública no incluye parámetros exactos, longitud de contexto ni idiomas soportados, y el repo ocupa 25,3 GB. La licencia aplicable a los pesos de SD 1.5 es CreativeML Open RAIL-M, con restricciones de uso por finalidad.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión latente (Stable Diffusion 1.5 y BK-SDM en variantes Tiny y Small) convertida a LiteRT/TFLite y Core ML |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen; resolución nativa retrato 384×832, latente 104×48) |
| Tipos de cuantizacion | FP16 (Android LiteRT); 6 bits paletizado (iOS Core ML `6bit-se`) |
| Idiomas soportados | No disponible |
| Licencia | CreativeML Open RAIL-M para los pesos de SD 1.5 (etiqueta `other` y `creativeml-openrail-m`); Apache 2.0 para el clasificador NSFW de Marqo |
| Formato de pesos | `.tflite` (text encoder, unet, vae decoder, clasificador NSFW) y `.mlmodelc` (TextEncoder, Unet, VAEDecoder) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos nuevos: convierte y empaqueta tres familiares de modelos de difusión de imágenes en formatos ejecutables en dispositivo. La pipeline de Android (`android/sd15-384x832-litert-fp16`) contiene un codificador de texto, un U-Net y un decodificador VAE en TFLite FP16, junto con `vocab.json`, `merges.txt` y un clasificador NSFW de 384 px (`shared/safety/nsfw-384.tflite`). La variante iOS (`ios/sd15-384x832-coreml-6bit-se`) contiene los tres componentes en Core ML cuantizados a 6 bits en modo `SE`, con los mismos ficheros de tokenizador. BK-SDM-Tiny y BK-SDM-Small aparecen como U-Net alternativos pensados para teléfonos con ~4 GB y ~6 GB de RAM, respectivamente.

No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni la existencia de etapas de RLHF o DPO, porque las conversiones reutilizan pesos ya publicados. Las innovaciones presentes en el repositorio son de despliegue: recorte de resolución a retrato 384×832 para reducir coste computacional, cuantización FP16 en LiteRT y 6 bits paletizados en Core ML, y separación del clasificador de seguridad por plataforma. El `SafetyChecker.mlmodelc` de iOS (entrada 512×512 esperada por `ml-stable-diffusion`) no se rehostea y debe obtenerse de `apple/coreml-stable-diffusion-v1-5-palettized` en el commit `04a6a0bdd66fb8da470c14e56d762343ef579d88`.

## Capacidades

- Generación de imágenes de texto a imagen en resolución retrato 384×832, orientada a fondos de pantalla móviles.
- Ejecución completamente offline en Android (LiteRT/TFLite) e iOS (Core ML), sin dependencias de servidor.
- Tres niveles de coste: SD 1.5 FP16 para dispositivos con más recursos, BK-SDM-Small para teléfonos de ~6 GB de RAM y BK-SDM-Tiny para teléfonos de ~4 GB de RAM.
- Clasificación de seguridad NSFW en Android mediante un modelo de detección de imágenes de Marqo a 384 px.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo pensamiento.
- No se documenta soporte multilingüe específico más allá del tokenizador estándar de SD 1.5 incluido en el repositorio.

## Casos de uso

- Generación de fondos de pantalla en el dispositivo: la aplicación integra los `.tflite` o `.mlmodelc` y genera una imagen 384×832 sin conexión, aprovechando el formato retrato y la cuantización para limitar el consumo de memoria.
- Aplicaciones con presupuesto de RAM ajustado: los U-Net de BK-SDM-Tiny y BK-SDM-Small permiten desplegar generación de imagen en teléfonos de ~4 GB y ~6 GB de RAM, donde SD 1.5 completo no cabría con holgura.
- Editores de imagen o de personalización de interfaz: el modelo puede generar fondos o texturas bajo demanda a partir de un prompt, manteniendo la inferencia local para evitar subir contenido del usuario a servidores.
- Filtrado preventivo en cliente Android: el clasificador `nsfw-384.tflite` puede ejecutarse antes de mostrar o guardar una imagen generada, aplicando moderación sin salida de datos del dispositivo.
- Distribución multiplataforma con un único conjunto de licencias y atribuciones: el repositorio ya incluye `LICENSE`, `LICENSE-APACHE-2.0` y `NOTICE`, lo que simplifica el cumplimiento en aplicaciones que empaquetan los artefactos.
- Prototipado de pipelines de difusión móvil: investigadores pueden comparar la calidad y el coste de SD 1.5 frente a BK-SDM-Tiny y BK-SDM-Small con los mismos ficheros de tokenizador y clasificador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en dispositivo; no requiere GPU de servidor. No se publican cifras de VRAM ni de uso de memoria por componente.
- Presupuesto de memoria declarado por el autor: BK-SDM-Tiny para teléfonos de ~4 GB de RAM y BK-SDM-Small para teléfonos de ~6 GB de RAM; SD 1.5 FP16 se ofrece para dispositivos con más margen.
- Plataformas de despliegue: LiteRT/TFLite en Android y Core ML en iOS; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusión de imagen.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 25,3 GB, a tener en cuenta para el almacenamiento en el dispositivo y en el pipeline de empaquetado.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución | Cuantización / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yigitbalbasi/offline-image-generator-models` | SD 1.5 + BK-SDM Tiny/Small convertidos | 384×832 retrato | FP16 TFLite; 6 bits Core ML | CreativeML Open RAIL-M (pesos SD 1.5) + Apache 2.0 (clasificador NSFW) | Hugging Face, repo de 25,3 GB, 90 descargas |
| `stable-diffusion-v1-5/stable-diffusion-v1-5` | SD 1.5 original | 512×512 (configurable) | safetensors / diffusers | CreativeML Open RAIL-M | Hugging Face, referencia de origen declarada |
| `apple/coreml-stable-diffusion-v1-5-palettized` | SD 1.5 convertido a Core ML paletizado | 512×512 | `.mlmodelc` paletizado | CreativeML Open RAIL-M | Hugging Face, origen del SafetyChecker iOS |
| BK-SDM (Tiny/Small) | SD destilado con U-Net reducido | Configurable | Originalmente PyTorch; aquí como U-Net TFLite | No disponible en la información proporcionada | Variante incluida en este repositorio |

## Limitaciones y advertencias

- Los pesos no se han reentrenado ni ajustado: la calidad está limitada por la de SD 1.5 y por la resolución reducida de 384×832, inferior a los 512×512 nativos.
- La licencia CreativeML Open RAIL-M impone restricciones de uso por finalidad (párrafo 5 y Anexo A) que se aplican tanto a los pesos como a cualquier imagen generada; conviene revisarlas antes de un uso comercial.
- El clasificador de seguridad de iOS no se incluye en el repositorio y debe descargarse por separado desde `apple/coreml-stable-diffusion-v1-5-palettized` en un commit concreto, lo que añade una dependencia externa y un riesgo de reproducibilidad.
- No se documentan idiomas soportados ni comportamiento del tokenizador con prompts en castellano; los ficheros `vocab.json` y `merges.txt` corresponden al tokenizador estándar de SD 1.5.
- No hay benchmarks ni mediciones de latencia, memoria pico o calidad publicadas; el rendimiento en dispositivo debe medirse por el integrador.
- El tamaño del repositorio (25,3 GB) complica la integración en aplicaciones móviles si no se seleccionan únicamente los artefactos de la plataforma y variante necesarias.
- Riesgo de alucinación visual y sesgos heredados de SD 1.5 no están documentados de forma específica en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yigitbalbasi/offline-image-generator-models
- Origen de los pesos de SD 1.5: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5 (commit `451f4fe16113bff5a5d2269ed5ad43b0592e9a14`)
- Origen del clasificador NSFW: https://huggingface.co/Marqo/nsfw-image-detection-384 (commit `0c26ec22111b83f106d72a55f611ec35962bcb65`)
- Origen del SafetyChecker para Core ML: https://huggingface.co/apple/coreml-stable-diffusion-v1-5-palettized (commit `04a6a0bdd66fb8da470c14e56d762343ef579d88`)
- Ficheros del repositorio con términos de licencia y modificaciones: `LICENSE`, `LICENSE-APACHE-2.0`, `NOTICE` y `README.md` en el propio repositorio.
