# strangelab/siglip2-base-patch16-naflex-vision-fp16

## Resumen

Este checkpoint contiene únicamente el codificador de visión del modelo SigLIP 2 NaFlex Base de Google, redistribuido por Strange Lab con los pesos cuantizados de FP32 a FP16 para reducir el peso de descarga a 185,9 MB frente a los 1.501,0 MB del checkpoint conjunto original. El modelo produce un vector agrupado (pooled) de 768 dimensiones por imagen, procesada con el procesador de imágenes original que preserva la relación de aspecto y admite hasta 256 parches por defecto. Está pensado para indexar imágenes, buscar fotos similares y comparar imágenes nuevas contra embeddings de texto ya generados por el codificador de texto original de Google.

Su relevancia radica en que la mitad textual del modelo no es necesaria para tareas de indexación y búsqueda por similitud: al eliminar el codificador de texto se obtiene una reducción del 87,6 % en la descarga manteniendo las mismas puntuaciones de recuperación top-1 en Flickr8k cuando la inferencia se ejecuta en FP32. El precio a pagar es que las consultas nuevas por texto requieren embeddings compatibles del modelo original, bien generados en remoto o bien usando el checkpoint conjunto gemelo de Strange Lab.

La ficha se apoya en la información publicada en la model card y en los metadatos del Hub; los datos no presentes se marcan explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 NaFlex, codificador de visión transformer (vision-only) |
| Parametros totales | 92.930.304 (metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el procesador usa hasta 256 parches por defecto, preservando relación de aspecto) |
| Tipos de cuantizacion | FP16 en almacenamiento (pesos redondeados desde FP32); el autor recomienda ejecutar en FP32 para maximizar la fidelidad |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Se trata de la parte visual de SigLIP 2 en su variante NaFlex (Native Resolution, Flexible), que procesa las imágenes con resolución nativa y un número variable de parches en lugar de redimensionarlas a una resolución fija. La composición del paquete es exactamente la del checkpoint `google/siglip2-base-patch16-naflex` (revisión `b53b807d3a2d5e2b3911292f2d69e5341cdc064c`) menos el codificador de texto, con los pesos de visión convertidos de FP32 a FP16. El procesador de imágenes incluido conserva la relación de aspecto y aplica un límite por defecto de 256 parches.

No se ha publicado información sobre el proceso de entrenamiento en esta tarjeta; el entrenamiento corresponde al modelo original de Google descrito en el paper arXiv:2502.14786. La única transformación documentada por el autor es el borrado del codificador de texto y el redondeo de pesos, sin reentrenamiento ni ajuste fino. La evaluación indica que el modelo reproduce exactamente los resultados del checkpoint original con aritmética FP32, y pierde 0,3 puntos de recall@1 imagen-a-texto cuando se ejecuta en FP16 (87,1 % frente a 87,4 %), sin cambios en la dirección texto-a-imagen.

## Capacidades

- Extracción de características de imagen: genera un vector agrupado normalizado de 768 dimensiones por imagen mediante `Siglip2VisionModel` y `AutoImageProcessor`.
- Recuperación multimodal imagen-a-texto y texto-a-imagen cuando se dispone de embeddings de texto compatibles del codificador original.
- Búsqueda por similitud y comparación de imágenes mediante similitud coseno sobre los vectores producidos.
- Procesamiento en resolución nativa y flexible (NaFlex): soporta imágenes de distintas dimensiones sin redimensionado forzado, con límite configurable de parches.
- Indexación de colecciones de imágenes y detección de duplicados o imágenes relacionadas.
- No incluye codificador de texto, por lo que no genera texto ni realiza tareas generativas.
- No hay soporte documentado de tool calling, agentes ni razonamiento multi-paso; es un codificador de características.
- Capacidades multilingües: no disponibles (dependen del codificador de texto ausente).

## Casos de uso

- Indexación y búsqueda visual en un catálogo de producto: se precomputa un vector de 768 dimensiones por imagen con este modelo y se almacena en una base vectorial; las consultas por imagen se resuelven con similitud coseno y las consultas por texto se resuelven con vectores generados por el codificador de texto original de Google. La reducción de descarga a 185,9 MB facilita desplegar el indexador en entornos con poco ancho de banda.
- Detección de imágenes duplicadas o casi duplicadas: comparar los embeddings normalizados de un corpus y agrupar por umbral de similitud coseno. El ejemplo oficial muestra 0,819 para dos fotos de perros y 0,431 para una foto de cerámica.
- Sistemas de recomendación visual: calcular vecinos más cercanos sobre el índice de embeddings para sugerir imágenes relacionadas con la que está viendo el usuario.
- Moderación y clasificación interna por similitud: usar el modelo para comparar imágenes entrantes contra un conjunto de referencia etiquetado previamente, sin necesidad de un codificador de texto si las consultas son ejemplos visuales.
- Búsqueda multimodal en una colección interna ya vectorizada: si la organización dispone de embeddings de texto del SigLIP 2 NaFlex Base original, este checkpoint permite actualizar el lado visual con la mitad de descarga y resultados idénticos en FP32.
- Integración en pipelines de visión por computador: extraer características congeladas para alimentar clasificadores lineales, clústering o análisis exploratorio de datasets, aprovechando el formato safetensors y la compatibilidad con Transformers (probado con 5.23.0 y 4.57.6).
- Evaluación y prototipado de recuperación: reproducir el protocolo de Flickr8k (1.000 imágenes contra 5.000 captions) para validar pipelines de búsqueda antes de llevarlos a producción.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (evaluación con aritmética FP32, 1.000 imágenes del split de test de Flickr8k con 234 dimensiones distintas, y 5.000 captions codificados con el codificador de texto original de Google):

| Metrica | Valor | Verificado |
|---|---|---|
| Image to text recall at 1 (%) | 87,4 | no |
| Image to text recall at 5 (%) | 98,3 | no |
| Image to text recall at 10 (%) | 99,7 | no |
| Text to image recall at 1 (%) | 74,56 | no |
| Text to image recall at 5 (%) | 93,68 | no |
| Text to image recall at 10 (%) | 97,2 | no |

Comparación con el checkpoint conjunto original de Google declarada en la model card:

| Pesos y aritmética | I2T R@1 | I2T R@5 | T2I R@1 | T2I R@5 |
|---|---:|---:|---:|---:|
| Google FP32, aritmética FP32 | 87,4 % | 98,3 % | 74,56 % | 93,68 % |
| Este modelo, aritmética FP32 | 87,4 % | 98,3 % | 74,56 % | 93,68 % |
| Este modelo, aritmética FP16 | 87,1 % | 98,3 % | 74,56 % | 93,68 % |

Peso de descarga: 1.501,0 MB (checkpoint conjunto de Google) frente a 185,9 MB (este modelo), una reducción del 87,6 %. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 92,9 millones de parámetros equivalen a unos 186 MB de pesos en FP16; si se carga en FP32 (recomendado por el autor) el peso en memoria ronda los 372 MB. Sumando activaciones y el mayor consumo de las imágenes NaFlex (hasta 256 parches), cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: ninguna específica indicada por el autor. Por tamaño, funciona en GPUs de gama baja y media (RTX 3050, 3060, 4060, etc.) y también en CPU; las pruebas del ejemplo se realizaron con una instalación limpia en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier tarjeta moderna, y en CPU con latencias razonables para uso por lotes.
- Opciones de despliegue: Transformers (`AutoImageProcessor` y `Siglip2VisionModel`), versión probada 5.23.0 y compatibilidad indicada con 4.57.6; descarga mediante `hf download`. El autor advierte que el plugin de FiftyOne para SigLIP 2 solo acepta nombres de modelo registrados en el zoo, por lo que recomienda la ruta de Transformers.
- Latencia y throughput estimados: no disponibles. El autor solo indica el rendimiento de una ejecución de ejemplo en CPU.

## Comparativa con modelos similares

| Modelo | Parametros (codificador visual) | Contexto / parches | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (strangelab, vision-only FP16) | 92,9 M (FP16) | NaFlex hasta 256 parches por defecto | I2T R@1 87,4 %; T2I R@1 74,56 % en Flickr8k (FP32) | Apache 2.0 | Hub, 0,2 GB de repo |
| google/siglip2-base-patch16-naflex (conjunto) | no disponible en la información | NaFlex, misma configuración | Idénticos resultados que este modelo | Apache 2.0 | Hub, 1.501,0 MB |
| strangelab/siglip2-base-patch16-naflex-fp16-storage (conjunto FP16) | no disponible en la información | NaFlex, misma configuración | no disponible en la información | Apache 2.0 | Hub, 750,52 MB |

No hay otros modelos comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- No incluye codificador de texto: para lanzar consultas nuevas por texto hace falta generar embeddings con el codificador original de Google (en remoto o con el checkpoint conjunto gemelo) y verificar la compatibilidad; de lo contrario solo se pueden hacer búsquedas imagen-a-imagen.
- Si la inferencia se ejecuta en FP16, el recall@1 imagen-a-texto baja de 87,4 % a 87,1 %; el autor recomienda cargar en FP32 (`dtype=torch.float32`) para obtener los vectores más próximos a los del modelo original.
- Los resultados de Flickr8k están declarados por el autor y marcados como no verificados por el Hub; el dataset de evaluación es una muestra del split de test (1.000 imágenes, 234 dimensiones distintas).
- El modelo está entrenado exclusivamente para extracción de características visuales; no genera texto, no responde preguntas y no debe usarse como modelo de conversación.
- Sesgos conocidos: no disponibles en la información proporcionada; al heredarse del modelo base de Google, cabría esperar los sesgos del conjunto de entrenamiento original, pero no se documentan.
- Riesgo de alucinación: no aplica en sentido generativo, aunque la recuperación puede devolver resultados incorrectos con imágenes o textos fuera de dominio; la evaluación solo cubre Flickr8k.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, con las obligaciones habituales de atribución y conservación del aviso de licencia.
- Dependencias específicas: el ejemplo asume `transformers==5.23.0`, `torch`, `torchvision` y `pillow`; el plugin de FiftyOne no acepta este modelo por su nombre y requiere el flujo de Transformers.
- Idiomas soportados: no disponibles; cualquier capacidad multilingüe depende del codificador de texto ausente.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/siglip2-base-patch16-naflex-vision-fp16
- Resultados de recuperación (sección de la model card): https://huggingface.co/strangelab/siglip2-base-patch16-naflex-vision-fp16#retrieval-results
- Checkpoint conjunto FP16 con ambos codificadores: https://huggingface.co/strangelab/siglip2-base-patch16-naflex-fp16-storage
- Checkpoint original de Google: https://huggingface.co/google/siglip2-base-patch16-naflex/tree/b53b807d3a2d5e2b3911292f2d69e5341cdc064c
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Documentación de Transformers para SigLIP 2: https://huggingface.co/docs/transformers/model_doc/siglip2
- Dataset de evaluación Flickr8k (revisión fijada): https://huggingface.co/datasets/jxie/flickr8k/tree/56f58c967835f7c508d684f36bd7897cca9d7634
- Plugin de FiftyOne probado por el autor: https://github.com/harpreetsahota204/siglip2/tree/c24799aaca40d16a77466dae4e7e12e21b7f0704
- Imágenes de ejemplo: https://github.com/pytorch/vision/tree/4174d08e42fb04453a373a1208bb086913347adf/gallery/assets
