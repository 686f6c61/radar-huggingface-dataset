# tysirai/BiomedCLIP

## Resumen

`tysirai/BiomedCLIP` es un modelo alojado («hosted») de la plataforma TysirAI que expone el codificador de imágenes de BiomedCLIP como extractor de embeddings. Recibe una imagen y devuelve un vector de 512 valores L2-normalizado, derivado del modelo original de Microsoft descrito en el paper arXiv:2303.00915 y preentrenado con PMC-15M, un conjunto de quince millones de pares imagen-texto extraídos de artículos de PubMed Central.

No se trata de una reimplementación completa ni de un modelo generativo: es la parte visual de un pipeline multimodal biomédico, sin cabecera de prompt. Según la model card, los pesos se obtuvieron a partir de `tysirai/BiomedCLIP-ZeroShot-CXR@v2` eliminando su cabecera de clasificación, y la fidelidad respecto a ese modelo se verificó con un conjunto sintético de ocho imágenes usando `open_clip` como referencia.

Es relevante como componente reutilizable para tareas de recuperación y clasificación en el dominio médico: el embedding de 512 dimensiones permite construir índices vectoriales de imágenes, entrenar sondas lineales (receta `probe/1`) o alimentar clasificadores aguas abajo. El repositorio ocupa 0,3 GB y declara 86.191.872 parámetros en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de imágenes tipo ViT (ViT-B/16, 224 x 224), componente visual de BiomedCLIP; emparejado en el modelo original con un codificador de texto PubMedBERT de 256 tokens |
| Parametros totales | 86.191.872 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de embeddings de imagen; la entrada es una única imagen de 224 x 224) |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors sin variantes cuantizadas documentadas) |
| Idiomas soportados | No disponibles (el modelo procesa imágenes; el modelo original enlaza texto en inglés biomédico) |
| Licencia | MIT (pesos). Código: Apache-2.0. Datos de entrenamiento: desconocida |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es el codificador visual de BiomedCLIP, un ViT-B/16 que procesa la imagen redimensionada a 224 x 224 con interpolación bicúbica y normalizada con la media y desviación típica de `open_clip`. La salida es un embedding de 512 valores L2-normalizado (`features`), sin la cabecera de prompt que sí conserva `tysirai/BiomedCLIP-ZeroShot-CXR@v2`. La interfaz expuesta por la plataforma TysirAI es de una sola entrada (`images`, tipo `image`) y una salida (`features`, tensor `Tensor(B, D)`).

El preentrenamiento original procede de PMC-15M, pares de figura y pie de figura de artículos de PubMed Central, según el paper de Zhang et al. (arXiv:2303.00915). La model card advierte de que no se conoce si imágenes del conjunto de evaluación de TysirAI estaban incluidas en ese corpus. Esta versión no documenta el detalle del proceso de obtención de pesos más allá de la derivación desde el modelo zero-shot CXR y la verificación de fidelidad (`atol` 0.0001, `rtol` 0 sobre el conjunto `fidelity` de ocho imágenes sintéticas). No se documenta RLHF, DPO ni aprendizaje por preferencias, algo esperable en un modelo de embeddings.

## Capacidades

- Extracción de embeddings de imagen: devuelve un vector de 512 dimensiones L2-normalizado a partir de una imagen de entrada.
- Procesamiento de imágenes biomédicas: orientado por su procedencia (PMC-15M) a figuras de artículos médicos y, según la model card, a radiografías de tórax en el modelo del que deriva.
- Recuperación multimodal: el embedding sirve para búsqueda por similitud coseno frente a vectores de texto o imagen del espacio compartido de BiomedCLIP.
- Clasificación con sonda lineal: la model card indica que la receta `probe/1` añade un clasificador sobre `features`.
- Integración programática: carga mediante `tysirai.load("hf://tysirai/BiomedCLIP@v1")` en Python.
- No soporta generación de texto, tool calling, razonamiento multi-paso, agentes ni capacidades de audio o vídeo.

## Casos de uso

- Indexación y búsqueda de figuras médicas: generar embeddings de 512 dimensiones para cada imagen de un archivo de publicaciones y construir un índice vectorial que permita recuperación por similitud coseno.
- Clasificación de radiografías mediante sonda lineal: extraer `features` de un lote de radiografías de tórax y entrenar un clasificador lineal (receta `probe/1`) para tareas de cribado en investigación.
- Detección de duplicados yNear-duplicates en bases de datos de imágenes clínicas: comparar embeddings L2-normalizados para detectar figuras repetidas o casi idénticas entre conjuntos.
- Búsqueda de casos similares para formación médica: dado un vector de consulta, recuperar las figuras más próximas del archivo para construir galerías de casos análogos.
- Filtrado y curación de datasets biomédicos: usar la similitud entre embeddings para descartar imágenes fuera de dominio o mal etiquetadas antes de entrenar otros modelos.
- Integración en pipelines de investigación con la librería `tysirai`: el ejemplo de la model card (`model(images=images)` y `outputs["features"]`) sirve como bloque de extracción de características dentro de un flujo mayor, por ejemplo para alimentar un clasificador o un sistema de recuperación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una verificación de fidelidad frente a `tysirai/BiomedCLIP-ZeroShot-CXR@v2` sobre ocho imágenes sintéticas, con tolerancias de `atol` 0.0001 y `rtol` 0 para la salida `features`; no se ofrecen métricas de precisión clínica, recuperación ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: 86,19 M de parámetros; en fp32 el peso ronda 0,34 GB y en fp16/bf16 unos 0,17 GB. Con buffers de activación y procesamiento por lotes, el consumo típico se sitúa por debajo de 1 GB para lotes moderados.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; en la práctica funciona en GTX 1650, RTX 3060, RTX 4090, A100 o H100 sin diferencias de viabilidad.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con 2 GB o más; también es viable en CPU para cargas por lotes pequeños.
- Opciones de despliegue: el modelo se sirve a través de la librería `tysirai` (`tysirai.load("hf://tysirai/BiomedCLIP@v1")`). Al distribuirse en safetensors, puede cargarse con frameworks de PyTorch o con `open_clip` si se reconstruye la arquitectura ViT-B/16 completa. No hay variantes GGUF ni integración documentada con llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponibles en la documentación proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Dimensionalidad del embedding | Licencia (pesos) | Disponibilidad |
|---|---|---|---|---|---|
| `tysirai/BiomedCLIP` | 86.191.872 (metadatos Hub) | Imagen 224 x 224 | 512, L2-normalizado | MIT | Hugging Face vía `tysirai.load` |
| `microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224` (original) | No disponible en la información proporcionada | Imagen + texto (PubMedBERT 256 tokens) | No disponible | Declarada en el modelo original según la model card | Hugging Face |
| `tysirai/BiomedCLIP-ZeroShot-CXR@v2` | No disponible en la información proporcionada | Imagen | Incluye `vis:embeddings` y cabecera de prompt | No disponible en la información proporcionada | Hugging Face (plataforma TysirAI) |

El modelo original de Microsoft añade codificador de texto y cabecera de prompt para clasificación zero-shot; esta versión de TysirAI recorta esa parte y expone únicamente el vector de imagen. `BiomedCLIP-ZeroShot-CXR@v2` es el modelo padre directo, del que se obtuvieron los pesos tras eliminar la cabecera.

## Limitaciones y advertencias

- La model card indica explícitamente «Research use only; not for diagnosis»: el modelo no está destinado a diagnóstico clínico ni a decisiones médicas.
- Riesgo de sesgo: el preentrenamiento con PMC-15M puede heredar sesgos de la literatura biomédica publicada (sobrerrepresentación de determinadas modalidades, poblaciones y patologías) y no se documenta ninguna mitigación.
- Alucinación: no aplica en el sentido generativo, pero el embedding no es interpretable por sí mismo y una sonda lineal debe validarse antes de extraer conclusiones clínicas.
- La model card reconoce que no se sabe si imágenes del conjunto de evaluación de TysirAI estaban incluidas en PMC-15M, lo que impide descartar contaminación en las pruebas de fidelidad.
- Limitación de idioma: no se documentan idiomas soportados; el modelo solo recibe imágenes y su emparejamiento con texto procede del modelo original en inglés biomédico.
- Licencia: los pesos son MIT y el código Apache-2.0, pero la licencia de los datos de entrenamiento figura como «unknown», lo que conviene verificar para usos derivados.
- El repositorio no tiene descargas ni likes registrados y cuenta con cero métricas de evaluación independientes; se recomienda validar el comportamiento en los datos propios antes de integrarlo.
- La fidelidad documentada se limita a ocho imágenes sintéticas, con tolerancias de `atol` 0.0001 y `rtol` 0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/BiomedCLIP
- Paper: https://arxiv.org/abs/2303.00915
- Modelo original de Microsoft: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224
- Pesos originales (open_clip): https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224/resolve/9f341de24bfb00180f1b847274256e9b65a3a32e/open_clip_pytorch_model.bin
- Dataset PMC-15M (referenciado en los tags y la model card): https://huggingface.co/datasets/PMC-15M
- Modelo padre en la plataforma TysirAI: `tysirai/BiomedCLIP-ZeroShot-CXR@v2` (sin URL directa proporcionada)
