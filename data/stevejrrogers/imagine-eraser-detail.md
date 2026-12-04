# SteveJRRogers/imagine-eraser-detail

## Resumen

Imagine eraser detail es una conversión a Core ML del modelo Stable Diffusion 1.5 inpainting, empaquetada para su ejecución en dispositivo dentro de la aplicación Imagine Camera. El modelo no genera imágenes desde cero: su función es redibujar con detalle las zonas grandes que el usuario ha borrado en una fotografía, de modo que el proceso de edición ocurre íntegramente en el teléfono sin enviar la imagen a ningún servidor. Lo publica el usuario SteveJRRogers en Hugging Face y deriva del checkpoint stable-diffusion-v1-5/stable-diffusion-inpainting de Runway y Stability AI.

El artefacto distribuido no es un conjunto de pesos en safetensors ni un modelo de difusión completo, sino un archivo `.aar` (Apple Archive comprimido con LZFSE) que contiene el UNet dividido en dos trozos (`RefinerUNet1.mlmodelc` y `RefinerUNet2.mlmodelc`), el codificador y decodificador VAE (`RefinerEncoder.mlmodelc`, `RefinerDecoder.mlmodelc`) y embeddings de texto precalculados en float16 con forma 2×77×768. El text encoder no se incluye, por lo que el modelo solo funciona con los prompts de escena fijos precomputados por el autor.

La relevancia de esta ficha es acotada: se trata de un artefacto de producción interno de una app iOS, con 0 descargas y 0 likes en el momento de la consulta, sin model card técnica detallada ni benchmarks. Resulta útil como referencia de cómo se despliega un inpainting de difusión en el Neural Engine mediante cuantización por paletas y atención split-einsum, pero no como modelo generalista para integrar en pipelines de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusión (Stable Diffusion 1.5 inpainting) convertido a Core ML, con VAE separado en encoder y decoder |
| Parametros totales | no disponible (el UNet se distribuye dividido en dos `.mlmodelc` con pesos paletizados a 4 bits; el VAE a 6 bits) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | 77 tokens de texto (dimensión de embedding 768, dos secuencias de 77×768 precalculadas) |
| Tipos de cuantizacion | Paletización a 4 bits en el UNet y a 6 bits en el VAE; embeddings de texto en float16 |
| Idiomas soportados | no disponible (los prompts están precalculados y fijados por el autor) |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | Core ML (`.mlmodelc`) empaquetados en un Apple Archive `.aar` con compresión LZFSE; no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Stable Diffusion 1.5 en su variante de inpainting, es decir, un UNet condicionado por texto y por una máscara que indica las regiones a regenerar, acoplado a un VAE que codifica y decodifica entre espacio latente y píxeles. La conversión a Core ML se realizó con la herramienta de Apple `ml-stable-diffusion`, que aplica atención split-einsum para que el grafo sea compatible con el Neural Engine. El UNet se partió en dos submodelos para ajustarse a las restricciones de memoria del dispositivo, y los pesos se paletizaron a 4 bits (UNet) y 6 bits (VAE) para reducir el tamaño del paquete a aproximadamente 0,5 GB.

No hay información sobre el dataset de entrenamiento, el número de tokens vistos, ni sobre si se aplicó RLHF, DPO o ajuste adicional más allá del fine-tune original de inpainting de Stability AI. La resolución de trabajo es fija: 512×768 píxeles. El text encoder no forma parte del paquete; en su lugar se incluyen embeddings precalculados en float16 para un conjunto cerrado de prompts de escena, lo que implica que el modelo no acepta texto libre en tiempo de inferencia.

## Capacidades

- Inpainting de regiones borradas: redibuja áreas enmascaradas de una fotografía con contenido coherente y detalle, a resolución fija de 512×768.
- Ejecución completamente en dispositivo: no requiere red ni envío de datos a servidores, lo que preserva la privacidad de la foto original.
- Aceleración por Neural Engine: los grafos están preparados para ejecutarse en la NPU de los chips Apple mediante Core ML.
- Condicionamiento por prompts de escena fijos: usa embeddings precalculados, no texto libre.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingües en el sentido habitual: no hay text encoder ni vocabulario expuesto.
- No dispone de modo thinking, visión general, audio ni otras modalidades más allá de la edición de imagen.

## Casos de uso

- Borrado de objetos en la app Imagine Camera: el modelo recibe la máscara de la zona borrada y la imagen circundante, y redibuja el hueco con detalle; es su caso de uso original y el único documentado por el autor.
- Edición de fotos offline en iOS: al ejecutarse en Core ML, permite editar imágenes en modo avión o en entornos sin conectividad, algo crítico para apps de cámara.
- Procesamiento con garantías de privacidad: fotografías personales, documentos o imágenes médicas pueden retocarse sin salir del dispositivo, cumpliendo requisitos estrictos de tratamiento de datos.
- Prototipado de pipelines de inpainting on-device: sirve como referencia técnica para equipos que quieran convertir un modelo de difusión a Core ML con paletización y split del UNet.
- Eliminación de marcas de agua o elementos no deseados en capturas y fotos de producto dentro de flujos de edición rápida en móvil.
- Integración en apps de retoque fotográfico para iOS que necesiten una función de "borrador con relleno" sin coste de inferencia en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido de GPU dedicada; el modelo está pensado para la memoria unificada de chips Apple. El paquete ocupa unos 0,5 GB en disco, y en ejecución el UNet paletizado a 4 bits y el VAE a 6 bits reducen la huella frente a los pesos en float16, aunque el autor no publica cifras de memoria en runtime.
- GPU recomendadas: Neural Engine de chips Apple (serie A y serie M). No está pensado para A100, H100 ni RTX 4090, ya que el formato Core ML no es portable a CUDA sin reconversión.
- ¿Cabe en GPU de consumo? No en el sentido convencional: no hay pesos en safetensors ni GGUF para cargar en una RTX. En Mac con chip M1 o superior podría ejecutarse vía Core ML, pero el artefacto está empaquetado para iOS.
- Opciones de despliegue: Core ML en iOS o macOS mediante el runtime de Apple; no hay soporte para vLLM, llama.cpp, Ollama ni TGI, que no ejecutan `.mlmodelc`.
- Latencia y throughput: no disponibles. El autor no publica tiempos de inferencia por paso ni número de pasos de muestreo configurados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Imagine eraser detail | no disponible (UNet 4 bits, VAE 6 bits) | 77 tokens de texto, 512×768 fijo | CreativeML Open RAIL-M | Core ML en `.aar`, 0 descargas |
| stable-diffusion-v1-5/stable-diffusion-inpainting | ~860 M en UNet, ~83 M en VAE (aprox.) | 77 tokens, 512×512 nativo | CreativeML Open RAIL-M | safetensors en Hugging Face, ampliamente usado |
| stable-diffusion-2-inpainting | ~865 M en UNet | 77 tokens, 512×512 nativo | CreativeML Open RAIL++-M | safetensors en Hugging Face |
| Kandinsky 2.2 inpaint | no disponible | 77 tokens, 768×768 | Apache 2.0 (según versión) | safetensors en Hugging Face |

La comparación es aproximada: el modelo de esta ficha no es un checkpoint entrenable sino un artefacto de despliegue derivado del primero de la tabla, por lo que sus capacidades de generación son las del SD 1.5 inpainting original, limitadas por la resolución fija y por la ausencia de text encoder.

## Limitaciones y advertencias

- Solo acepta los prompts de escena precalculados por el autor; no admite texto libre ni nuevos condicionamientos sin reexportar los embeddings.
- Resolución fija de 512×768: no escala a otras proporciones sin reconversión del grafo.
- El text encoder no está incluido, de modo que no puede usarse como modelo de difusión texto-a-imagen estándar.
- Riesgo de alucinación visual: el inpainting puede inventar texturas o estructuras plausibles pero falsas en zonas grandes borradas, especialmente en caras, texto y patrones repetitivos.
- Sesgos heredados del checkpoint original de Stable Diffusion 1.5, incluidos sesgos demográficos y culturales en la generación de contenido.
- Licencia CreativeML Open RAIL-M: permite uso comercial pero impone restricciones de uso (prohibición de usos dañinos, engañosos o ilegales) que se heredan a este derivado y a sus usuarios.
- Formato propietario Core ML: no es portable a entornos Linux, CUDA ni a la mayoría de frameworks de servidor.
- Sin mantenimiento ni documentación técnica más allá de la model card mínima; 0 descargas y 0 likes en el momento de la consulta.
- No apto para producción fuera del ecosistema Apple ni para pipelines que requieran control fino de pasos de muestreo, scheduler o guidance scale, ya que no se documentan.

## Enlaces

- Hugging Face: https://huggingface.co/SteveJRRogers/imagine-eraser-detail
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-inpainting
- Herramienta de conversión de Apple: https://github.com/apple/ml-stable-diffusion
