# scifi10/clip-vit-base-patch32-onnx

## Resumen

`scifi10/clip-vit-base-patch32-onnx` es una réplica exacta (mirror byte a byte) del modelo `Xenova/clip-vit-base-patch32` en formato ONNX con cuantización q8, publicada por el usuario scifi10. Se trata de CLIP ViT-B/32, el modelo de alineación imagen-texto desarrollado originalmente por OpenAI, convertido a ONNX para su uso con Transformers.js y otros runtimes de inferencia en JavaScript o entornos ligeros. El mirror preserva sin cambios la configuración, los pesos, la cuantización, el tokenizador y los ficheros de preprocesamiento del repositorio original.

El modelo resuelve tareas de clasificación de imágenes zero-shot y búsqueda semántica multimodal: dado un conjunto de etiquetas textuales arbitrarias, asigna la más probable a una imagen sin necesidad de reentrenamiento. Es relevante en el contexto de aplicaciones web que necesitan inferencia multimodal en el navegador o en Node.js sin depender de servidores GPU, gracias al formato ONNX q8 que reduce el tamaño y el coste computacional.

El repositorio ocupa 0,2 GB y está pensado como fuente autoritativa de aprovisionamiento para la caché de embeddings locales de la aplicación Nevail. No incluye datos de benchmarks propios ni información sobre idiomas soportados más allá de lo que hereda del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer dual-encoder (ViT-B/32 para visión + text encoder tipo GPT-2 pequeño) |
| Parametros totales | no disponible en la informacion proporcionada (CLIP ViT-B/32 tiene ~151M en el original; el mirror no lo declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el encoder de texto de CLIP usa 77 tokens en el original) |
| Tipos de cuantizacion | q8 (ONNX cuantizado a 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (q8) |

## Arquitectura y entrenamiento

El modelo subyacente es CLIP ViT-B/32, una arquitectura de dos torres: un Vision Transformer con parches de 32x32 para codificar imágenes y un transformer de texto para codificar las etiquetas. Ambos encoders proyectan sus salidas a un espacio latente compartido, de modo que la similitud coseno entre el embedding de imagen y el de texto permite clasificar zero-shot. El mirror no aporta información sobre el dataset de entrenamiento original, el número de tokens vistos ni si hubo ajuste por RLHF; esos detalles pertenecen a la publicación original de OpenAI y no se reproducen en la model card de este repositorio.

La innovación técnica de este repositorio concreto es la conversión a ONNX con cuantización q8, que reduce el tamaño del fichero y permite ejecutar la inferencia en runtimes de JavaScript (Transformers.js) y en CPU sin necesidad de GPU. El mirror garantiza que la configuración, los pesos, el tokenizador y el preprocesamiento son idénticos al upstream en la revisión `6b7c523703ae26e39be4b03774966f8571c7f523`, lo que lo hace reproducible y verificable.

## Capacidades

- Clasificación de imágenes zero-shot: asigna etiquetas textuales arbitrarias a una imagen sin entrenamiento adicional.
- Generación de embeddings de imagen y de texto en un espacio compartido, útil para búsqueda semántica multimodal.
- Similitud imagen-texto para filtrado, ranking y recuperación.
- Ejecución en navegador y en Node.js mediante Transformers.js y ONNX Runtime Web.
- Inferencia en CPU sin GPU dedicada gracias a la cuantización q8.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión generativa, audio ni modo thinking.

## Casos de uso

- Clasificación automática de imágenes en aplicaciones web: el modelo recibe una imagen y una lista de etiquetas candidatas y devuelve la más probable, todo ejecutado en el cliente con Transformers.js.
- Búsqueda semántica de imágenes en un catálogo: se generan embeddings de las imágenes y de las consultas de texto, y se ordenan por similitud coseno sin necesidad de un servidor de inferencia.
- Moderación de contenido ligera: clasificación zero-shot de imágenes en categorías configurables para filtrar contenido antes de subirlo.
- Organización de bibliotecas multimedia personales: etiquetado automático de fotos por categorías definidas por el usuario, ejecutado localmente en el navegador.
- Prototipado rápido de aplicaciones multimodales: al ser un mirror verificable y ligero (0,2 GB), sirve como dependencia estable para demos y pruebas de concepto.
- Caché de embeddings local en aplicaciones de escritorio o web: el repositorio se mantiene como fuente autoritativa para la caché de embeddings de la aplicación Nevail, lo que garantiza consistencia entre despliegues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en la mayoría de despliegues, ya que la cuantización q8 y el runtime ONNX permiten inferencia en CPU; en GPU, el modelo cabe holgadamente en cualquier tarjeta con 2 GB o más.
- GPU recomendadas: no es necesario GPU dedicada; funciona en CPU. Si se usa GPU, cualquier RTX 3060 o superior es más que suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna e incluso en iGPU.
- Opciones de despliegue: Transformers.js (navegador y Node.js), ONNX Runtime Web, ONNX Runtime nativo, y cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scifi10/clip-vit-base-patch32-onnx | no disponible (~151M en el original) | no disponible (77 tokens en el original) | ONNX q8 | MIT | Hugging Face |
| Xenova/clip-vit-base-patch32 | ~151M (original) | 77 tokens (original) | ONNX / safetensors | MIT | Hugging Face |
| openai/clip-vit-base-patch32 | ~151M | 77 tokens | PyTorch | MIT | Hugging Face |

La diferencia principal frente a los otros dos es que este repositorio es un mirror byte a byte del de Xenova, con la misma cuantización q8 y licencia MIT, pero sin descargas ni likes registrados. Para uso en producción conviene valorar el repositorio upstream, que tiene mayor visibilidad y mantenimiento.

## Limitaciones y advertencias

- Al ser un mirror sin descargas ni validación comunitaria, no hay evidencia de uso en producción ni de informes de errores.
- El modelo hereda los sesgos del CLIP original de OpenAI, que no se documentan en esta model card.
- Riesgo de alucinación en la clasificación: CLIP puede asignar etiquetas con alta confianza a imágenes ambiguas o fuera de distribución.
- El encoder de texto del CLIP original está limitado a 77 tokens, lo que restringe la longitud de las etiquetas o descripciones.
- No se documentan los idiomas soportados; el rendimiento multilingüe del CLIP original es desigual y no está garantizado.
- La licencia MIT permite uso comercial, pero el mirror no ofrece garantías ni soporte.
- La fecha de creación indicada (2026-12-12) es futura respecto a la información habitual de Hugging Face; conviene verificar la integridad del repositorio antes de usarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/scifi10/clip-vit-base-patch32-onnx
- Repositorio upstream: https://huggingface.co/Xenova/clip-vit-base-patch32
- Modelo original de OpenAI: https://huggingface.co/openai/clip-vit-base-patch32
- Repositorio de Transformers.js: https://github.com/huggingface/transformers.js
- ONNX Runtime: https://onnxruntime.ai/
