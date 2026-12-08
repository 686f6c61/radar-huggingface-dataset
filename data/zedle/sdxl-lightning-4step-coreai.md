# zedle/sdxl-lightning-4step-coreai

## Resumen

zedle/sdxl-lightning-4step-coreai es una conversión del modelo de generación de imágenes SDXL-Lightning (variante de 4 pasos) de ByteDance al formato Core AI de Apple (`.aimodel`), orientado a iOS 27 y macOS 27. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue que empaqueta dos componentes del pipeline de Stable Diffusion XL: el UNet de 4 pasos con pesos comprimidos a 6 bits y el decodificador VAE en precisión de 16 bits. El autor es zedle, un contribuidor independiente, y el repositorio tiene un tamaño de 2,0 GB.

El objetivo es permitir la inferencia local de un pipeline de texto a imagen de 768x768 píxeles en cuatro pasos y sin guidance en dispositivos Apple, aprovechando la GPU del dispositivo. Según las mediciones del autor en un iPhone con chip A20 Pro, cada paso del UNet tarda unos 0,6 s y la decodificación del VAE unos 0,8 s, con una preparación inicial de aproximadamente un minuto al cargar el modelo por primera vez.

Es relevante porque demuestra la viabilidad de ejecutar un modelo de difusión de SDXL en hardware móvil de Apple mediante el formato Core AI, aunque con limitaciones importantes: los codificadores de texto no se incluyen y deben tomarse del SDXL original, y el Neural Engine no funcionó para estos ficheros en el dispositivo probado. La licencia es CreativeML Open RAIL++-M, con las restricciones de uso heredadas de SDXL-Lightning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusion (SDXL-Lightning, 4 pasos) + decodificador VAE |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; entrada de texto de 77 tokens en encoder_hidden_states) |
| Tipos de cuantizacion | pesos del UNet comprimidos a 6 bits; VAE en 16 bits (float16) |
| Idiomas soportados | no disponible (el pipeline depende de los codificadores de texto de SDXL) |
| Licencia | CreativeML Open RAIL++-M (UNet); MIT (VAE) |
| Formato de pesos | `.aimodel` (formato Core AI de Apple) |

## Arquitectura y entrenamiento

El artefacto contiene dos modelos independientes en formato Core AI. El primero, `Unet6.aimodel`, es el UNet de SDXL-Lightning de 4 pasos con los pesos comprimidos a 6 bits (1,8 GB). Recibe como entradas `sample` con forma [1, 4, 96, 96], `timestep` [1], `encoder_hidden_states` [1, 2048, 1, 77], `text_embeds` [1, 1280] y `time_ids` [1, 6], y devuelve `noise` [1, 4, 96, 96]. El segundo, `VAEDecoder.aimodel`, es el decodificador de SDXL en 16 bits (94 MB) procedente de madebyollin/sdxl-vae-fp16-fix; recibe el latente `z` [1, 4, 96, 96] dividido por 0,13025 y devuelve una imagen [1, 3, 768, 768] con valores entre -1 y 1.

No se ha entrenado ningún modelo nuevo: el autor ha convertido los pesos originales de ByteDance/SDXL-Lightning (`sdxl_lightning_4step_unet.safetensors`) y del VAE fp16-fix al formato `.aimodel`. Los codificadores de texto no están incluidos y deben obtenerse del SDXL estándar. La conversión no documenta detalles sobre el dataset de entrenamiento original ni sobre el proceso de destilación de SDXL-Lightning; esa información corresponde a las fichas de los modelos base.

## Capacidades

- Generación de imágenes de texto a imagen a 768x768 píxeles en cuatro pasos de difusión, sin guidance.
- Inferencia local en dispositivos Apple compatibles con Core AI (iOS 27 y macOS 27).
- Ejecución en la GPU del dispositivo (el autor indica que el Neural Engine falló al compilar el UNet en el iPhone probado).
- Funciones únicas por fichero: cada `.aimodel` expone una sola función `main`.
- No incluye codificadores de texto; requiere los de Stable Diffusion XL para completar el pipeline.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo de imagen).
- Capacidades multilingües: no disponible; dependen de los codificadores de texto externos.

## Casos de uso

- Generación de imágenes offline en apps iOS: integrar el pipeline en una aplicación nativa que dibuje ilustraciones de 768x768 sin conexión, usando el UNet de 4 pasos para minimizar el coste computacional en el dispositivo.
- Prototipado de funciones de imagen en macOS: validar pipelines de texto a imagen en un Mac con macOS 27 antes de trasladarlos a producción, aprovechando el formato Core AI nativo.
- Aplicaciones de edición creativa en movil: ofrecer generación de bocetos o variaciones visuales rápidas dentro de una app de diseño, con latencias de aproximadamente 0,6 s por paso y 0,8 s de decodificación en un A20 Pro.
- Demos y pruebas de concepto de difusión en dispositivo: evaluar el rendimiento de SDXL-Lightning cuantizado a 6 bits en hardware Apple para decidir si merece la pena empaquetar modelos mayores.
- Generación de contenido para juegos o apps educativas: producir imágenes de 768x768 bajo demanda en el dispositivo, evitando llamadas a servicios en la nube y los costes asociados.
- Investigación sobre cuantización y formatos de despliegue: estudiar el impacto de la compresión a 6 bits y del formato `.aimodel` en la calidad y la latencia frente a los pesos originales en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta mediciones de latencia en un iPhone con chip A20 Pro (iOS 27.2.1): preparación inicial de aproximadamente un minuto, 0,6 s por paso del UNet y 0,8 s de decodificación del VAE en un dispositivo frío. No se aportan métricas de calidad de imagen (FID, CLIP score) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 2,0 GB; el UNet comprimido a 6 bits pesa 1,8 GB y el VAE 94 MB. La memoria en tiempo de ejecución debe sumar además los codificadores de texto de SDXL, no incluidos.
- GPU recomendadas: el autor probó un iPhone con chip A20 Pro. No se documentan pruebas en Mac con chip M-series ni en GPU de escritorio; el formato `.aimodel` está pensado para hardware Apple con Core AI.
- Compatibilidad con GPU de consumo: no aplica directamente, ya que el formato Core AI no está pensado para GPU NVIDIA o AMD; para esas plataformas habría que usar los pesos originales en safetensors o GGUF.
- Opciones de despliegue: Core AI en iOS 27 y macOS 27. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato.
- Latencia y throughput estimados: 0,6 s por paso del UNet y 0,8 s de decodificación en un A20 Pro; el pipeline completo de 4 pasos rondaría los 3,2 s de cómputo más la preparación inicial de aproximadamente un minuto. El Neural Engine no funcionó para estos ficheros en el dispositivo probado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| zedle/sdxl-lightning-4step-coreai | no disponible | 768x768, 4 pasos | CreativeML Open RAIL++-M | `.aimodel` (Core AI) | Hugging Face, 0 descargas |
| ByteDance/SDXL-Lightning | no disponible | 1024x1024, 1-8 pasos | CreativeML Open RAIL++-M | safetensors | Hugging Face, ampliamente usado |
| madebyollin/sdxl-vae-fp16-fix | no disponible | VAE de SDXL | MIT | safetensors | Hugging Face |

La comparativa directa con otros modelos de difusión para dispositivo (por ejemplo, variantes de Stable Diffusion Mobile o Core ML) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Los codificadores de texto no están incluidos; sin ellos el pipeline está incompleto y hay que obtenerlos de Stable Diffusion XL.
- El Neural Engine no funcionó para estos ficheros en el iPhone probado; la inferencia depende de la GPU del dispositivo.
- La preparación inicial del UNet tarda aproximadamente un minuto la primera vez que se carga.
- Los pesos del UNet están comprimidos a 6 bits, lo que puede degradar la calidad de imagen frente a los pesos originales; no se aportan métricas que lo cuantifiquen.
- La licencia CreativeML Open RAIL++-M impone restricciones de uso que se heredan de SDXL-Lightning; es necesario revisarlas antes de un uso comercial.
- El modelo está limitado a generación de imágenes; no soporta texto, código, tool calling ni agentes.
- El repositorio tiene 0 descargas y 1 like, por lo que no hay evidencia de uso en producción ni validación comunitaria.
- Compatibilidad restringida a iOS 27 y macOS 27; no se documentan pruebas en otras versiones ni plataformas.
- No se dispone de información sobre sesgos del modelo base ni sobre el riesgo de alucinación visual en esta conversión concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zedle/sdxl-lightning-4step-coreai
- Modelo base SDXL-Lightning: https://huggingface.co/ByteDance/SDXL-Lightning
- VAE base: https://huggingface.co/madebyollin/sdxl-vae-fp16-fix
- Licencia CreativeML Open RAIL++-M: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0/blob/main/LICENSE.md
