# VixoStudio/WinFoto-Mini-1.0

## Resumen

WinFoto Mini 1.0 es una cuantización GGUF del modelo de generación de imágenes DreamShaper 8 fusionado con LCM LoRA (Lykon/dreamshaper-8-lcm), empaquetada por VixoStudio para su uso en la aplicación Android WinAi. Está pensada para inferencia completamente local y sin conexión mediante stable-diffusion.cpp (backend ggml), funcionando tanto en CPU (ARM NEON / x86) como en GPU mediante Vulkan u OpenCL, sin necesidad de servidor ni peticiones de red durante la generación.

El modelo se publica como un único archivo Q4_0 de 1,51 GiB (1 625 373 856 bytes) que es una copia byte a byte del archivo `DreamShaper8_LCM_q4_0.gguf` de haven-ai-companion, renombrado por VixoStudio. La arquitectura subyacente es SD 1.5, con aproximadamente 0,86 mil millones de parámetros de UNet, un codificador de texto CLIP ViT-L de 123 millones y un VAE de 84 millones; los metadatos del Hub reflejan 1 066 825 132 parámetros de peso.

Su relevancia práctica radica en que permite generar imágenes en 512×512 con 4-6 pasos y CFG de 1,5-2,0 usando LCM, con un requisito de memoria de entorno a 1,6-2,5 GB de RAM libre, lo que lo sitúa en el rango de dispositivos móviles y equipos de sobremesa modestos. La licencia es CreativeML OpenRAIL-M, con las restricciones de uso que esta impone.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SD 1.5 con LCM LoRA fusionado (UNet + CLIP ViT-L + VAE) |
| Parámetros totales | 1 066 825 132 (según metadatos del Hub); ~0,86 B UNet + 123 M CLIP ViT-L + 84 M VAE |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (el condicionamiento es el prompt de texto; CLIP ViT-L admite hasta 77 tokens) |
| Tipos de cuantización | Q4_0 (GGUF); no se publican otras variantes en la model card |
| Idiomas soportados | Inglés (prompts) |
| Licencia | creativeml-openrail-m (CreativeML OpenRAIL-M) |
| Formato de pesos | GGUF (1 archivo: `WinFoto-Mini-1.0-Q4_0.gguf`, 1 625 373 856 bytes) |
| Resolución nativa | 512×512 (múltiplos de 64; 384×384 en dispositivos limitados) |
| Pasos recomendados | 4-6 |
| CFG scale | 1,5-2,0 |
| Muestreador | LCM |
| CLIP skip | 1 (valor por defecto) |

## Arquitectura y entrenamiento

WinFoto Mini 1.0 no entrena un modelo nuevo: distribuye una cuantización Q4_0 del modelo base Lykon/dreamshaper-8-lcm, que a su vez es DreamShaper 8 fusionado con un LCM LoRA (latent consistency). La arquitectura corresponde a SD 1.5: un UNet de difusión latente de aproximadamente 0,86 mil millones de parámetros, un codificador de texto CLIP ViT-L de 123 millones y un VAE de 84 millones. El archivo GGUF proviene del repositorio haven-ai-companion/dreamshaper8-lcm-gguf (`DreamShaper8_LCM_q4_0.gguf`) y VixoStudio lo publica como copia byte a byte con nombre nuevo; el SHA-256 documentado es `a59b01541f145b1f799390922d99eb1182274e05f9e3037b7f627c5577b78866`.

La model card no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF/DPO), por lo que esos datos no están disponibles. La innovación técnica relevante es el uso de LCM (latent consistency models), que permite reducir el número de pasos de muestreo a 4-6 con un CFG bajo (1,5-2,0), requisito indispensable para conseguir latencias asumibles en CPU móvil dentro de un flujo ggml. El entrenamiento del modelo base se realizó a resolución 512×512.

## Capacidades

- Generación de imágenes texto-a-imagen a partir de prompts descriptivos en inglés.
- Generación rápida en pocos pasos (4-6) mediante muestreo LCM, con CFG bajo (1,5-2,0).
- Soporte de prompt negativo para reducir artefactos (el autor recomienda `blurry, low quality, watermark`).
- Ejecución completamente offline en el dispositivo, sin red en el momento de la generación.
- Inferencia en CPU (ARM NEON y x86) y en GPU mediante backend ggml (Vulkan u OpenCL).
- Control de resolución con lados múltiplos de 64 (512×512 nativo; 384×384 en equipos con poca memoria).
- Integración mediante la CLI `sd-cli` de stable-diffusion.cpp y mediante la API Kotlin del paquete `com.winai.app.imagegen` de la aplicación WinAi (Android).
- No se documentan capacidades de visión, audio, tool calling, agentes ni razonamiento multietapa; el modelo no es un LLM.

## Casos de uso

- Generación de imágenes y fondos en aplicaciones móviles Android sin conexión: la API Kotlin de WinAi recibe un `ImageRequest` con prompt, resolución, pasos, CFG y muestreador, y el modelo produce una imagen 512×512 en el propio dispositivo, lo que evita depender de servicios en la nube y protege datos de usuario.
- Prototipado de personajes y escenas para videojuegos o cómics: con prompts descriptivos en inglés y muestreo LCM a 4 pasos, se pueden iterar variantes con baja latencia relativa en un portátil, usando Vulkan para acelerar la inferencia.
- Ilustración ilustrativa para documentación o aplicaciones de escritorio: el archivo GGUF se añade a un flujo `sd-cli` que acepta `-p`, `--negative-prompt`, `-W`, `-H` y `--sampling-method lcm`, utilizable dentro de scripts de empaquetado.
- Creación de avatares y miniaturas 512×512 en herramientas de mensajería: la resolución nativa y el tamaño del archivo (1,51 GiB) encajan en dispositivos con 2-3 GB de RAM libre y permiten generar miniaturas sin llamadas remotas.
- Sistemas con privacidad reforzada o en entornos aislados (air-gapped): al no requerir red durante la inferencia, el modelo se puede usar en equipos sin acceso a internet siempre que se disponga del archivo GGUF y de un binario compatible con stable-diffusion.cpp.
- Laboratorios educativos y pruebas de cuantización GGUF: el modelo sirve como caso de estudio de cómo cuantizar un modelo SD 1.5 fusionado con LCM y comparar calidad frente a otras precisiones o backends (CPU frente a Vulkan).
- Fines creativos en dispositivos de recursos limitados: con la opción 384×384 y reducción de hilos, el modelo se ejecuta en CPU móvil dentro de presupuestos de memoria acotados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas objetivas (FID, CLIP score, etc.) ni tablas de latencia medibles más allá de la descripción cualitativa de que 512×512 a 4 pasos puede tardar desde decenas hasta cientos de segundos en CPU de teléfono.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 1,6-2,5 GB de RAM libre en CPU, según la model card; el archivo de pesos ocupa 1,51 GiB y hay que añadir los búferes de trabajo de ggml.
- GPU recomendadas: no se especifican modelos concretos; la model card indica soporte de backend ggml con Vulkan 1.2+ u OpenCL y suficiente memoria de vídeo o memoria compartida.
- Cabe en GPU de consumo: no se confirma con modelos concretos; el requisito funcional es una GPU con backend Vulkan 1.2+ y memoria libre compatible con el peso y los búferes (en torno a 2-3 GB según el backend).
- Despliegue: stable-diffusion.cpp (`sd-cli` o librería), la aplicación WinAi en Android (paquete `com.winai.app.imagegen`) y, por compatibilidad GGUF, cualquier runtime basado en ggml que soporte este tipo de archivo.
- Límites prácticos: enlaces CPU recomendados con `-t 4` en el ejemplo del autor; en móvil pueden necesitarse resoluciones de 384×384 y menos hilos si escasea la memoria.
- Latencia y throughput: no disponibles como cifras objetivas; el autor indica un rango orientativo de decenas a cientos de segundos para 512×512 a 4 pasos en CPU de teléfono, con posibles mejoras vía Vulkan.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WinFoto Mini 1.0 | 1 066 825 132 (según Hub) | No aplica; 512×512 nativo | Sin benchmarks publicados | CreativeML OpenRAIL-M | GGUF Q4_0 de 1,51 GiB en el Hub |
| Lykon/dreamshaper-8-lcm | SD 1.5 (~0,86 B UNet + 123 M CLIP + 84 M VAE) | No aplica; 512×512 | Sin datos en esta ficha | CreativeML OpenRAIL-M | Modelo base original en el Hub |
| haven-ai-companion/dreamshaper8-lcm-gguf | Igual que el anterior | No aplica; 512×512 | Sin datos en esta ficha | CreativeML OpenRAIL-M | GGUF original del que WinFoto es copia byte a byte |

Los tres modelos comparten arquitectura, pesos y licencia; WinFoto Mini 1.0 se distingue únicamente por el reempaquetado y el nombre orientado a la aplicación WinAi. No se dispone de datos comparativos de rendimiento con otros modelos de la categoría en la información proporcionada.

## Limitaciones y advertencias

- Resolución limitada: el tamaño nativo es 512×512; las resoluciones superiores requieren más memoria y tiempo y pueden producir detalles repetidos, mientras que 384×384 reduce la nitidez.
- Calidad en detalles finos: el modelo es compacto y los textos pequeños, las manos y las caras pequeñas en planos generales pueden generarse con imprecisiones.
- Idioma: los prompts deben escribirse en inglés; no hay soporte multilingüe documentado.
- Riesgo de alucinación visual y sesgos: la model card no documenta sesgos concretos, pero al ser un modelo de difusión entrenado sobre datos extensos puede reproducir estereotipos y contenidos no deseados; el uso queda sujeto a las restricciones de CreativeML OpenRAIL-M.
- Licencia: CreativeML OpenRAIL-M impone restricciones de uso y requiere conservar la atribución y la licencia al redistribuir; es necesario revisar `LICENSE.md` antes de un uso comercial.
- Rendimiento variable: la latencia en CPU móvil puede llegar a cientos de segundos a 512×512 y 4 pasos; el backend Vulkan exige Vulkan 1.2+ y memoria suficiente.
- Repo sin tracción: el modelo registra 0 descargas y 0 likes en el momento de la consulta y no hay benchmarks publicados, por lo que la evaluación de calidad depende de pruebas propias.
- Trazabilidad: al ser una copia byte a byte de otro archivo GGUF, cualquier actualización o cambio del original no se refleja automáticamente en esta versión.
- Aplicación asociada: la API en Kotlin documentada corresponde a WinAi; el uso fuera de esa aplicación debe hacerse a través de stable-diffusion.cpp o de otro runtime ggml compatible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VixoStudio/WinFoto-Mini-1.0
- Modelo base: https://huggingface.co/Lykon/dreamshaper-8-lcm
- Cuantización GGUF original: https://huggingface.co/haven-ai-companion/dreamshaper8-lcm-gguf
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
