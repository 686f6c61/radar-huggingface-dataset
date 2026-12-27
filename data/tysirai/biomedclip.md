# tysirai/BiomedCLIP

## Resumen

tysirai/BiomedCLIP es un modelo de embeddings de imagen de dominio biomédico publicado por TysirAI, una reconstrucción ("rebuild") del codificador visual de BiomedCLIP. El repositorio expone únicamente el codificador de imágenes: dada una imagen, devuelve un vector de características de 512 dimensiones, normalizado L2, listo para tareas de recuperación, búsqueda o clasificación mediante una sonda lineal. No incluye la torre de texto ni la cabeza de prompts.

La relevancia del modelo radica en su procedencia: deriva del BiomedCLIP original de Microsoft, preentrenado sobre PMC-15M (pares imagen-texto de artículos de PubMed Central), por lo que sus representaciones están adaptadas a radiografías, histopatología, figuras de artículos y otras imágenes biomédicas. La ficha se publica como réplica reproducible: la versión v2 no copia los pesos, sino que descarga el fichero original de Hugging Face en la primera carga y produce el mismo `model.safetensors` con el mismo SHA-256.

El repo ocupa 0,3 GB, acumula 45 descargas y 0 likes, se publicó el 24 de diciembre de 2026 y se actualizó el 26 de diciembre de 2026. Por su naturaleza de encoder congelado y su licencia permisiva (MIT en pesos, Apache-2.0 en código), es útil como bloque de características para pipelines clínicos de investigación, no como modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-Base (ViT-B/16, 224x224) como codificador de imagen; BiomedCLIP (contrastivo imagen-texto, estilo OpenCLIP) |
| Parametros totales | no disponible (el recuento del repo no esta verificado y solo cubre el codificador) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no procesa texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos); Apache-2.0 (codigo); datos de entrenamiento: desconocida |
| Formato de pesos | `model.safetensors` (descargado en la primera carga); en el repo v2 no se incluye copia de los pesos |

Otras especificaciones: dimensión de salida `features` = 512, normalizado L2; preprocesado de entrada 224x224 con interpolación bicúbica y normalización con media y desviación típica de `open_clip`; librería de carga `tysirai`; versión del modelo v2; requisito de runtime: una release de TysirAI posterior a v0.1.6 (las anteriores cargan v1).

## Arquitectura y entrenamiento

El modelo es un codificador de visión ViT-Base con parches de 16x16 sobre imágenes de 224x224, integrado en el marco contrastivo de CLIP. El entrenamiento original de BiomedCLIP (Zhang et al., arXiv:2303.00915) se realizó sobre PMC-15M, un conjunto de aproximadamente 15 millones de pares imagen-texto extraídos de figuras y pies de figura de artículos de PubMed Central. En esta ficha no se detalla la composición exacta del dataset, el número de tokens de texto procesado, la duración del entrenamiento ni si hubo etapas de ajuste fino o RLHF.

La innovación de esta publicación concreta no está en la arquitectura sino en la cadena de fidelidad: `tysirai/BiomedCLIP@v2` es un envoltorio que reproduce exactamente las características del codificador de `tysirai/BiomedCLIP-ZeroShot-CXR@v2` sin su cabeza de prompts. La fidelidad se verificó sobre un conjunto de 8 imágenes sintéticas, con tolerancia atol = 0,0001 y rtol = 0, y el conjunto de fidelidad de la variante ZeroShot-CXR se validó previamente contra `open_clip`. La interfaz es mínima: entrada `images` y salida `features` de forma `Tensor(B, D)`.

## Capacidades

- Extracción de características de imágenes biomédicas: devuelve embeddings de 512 dimensiones normalizados L2, aptos para similitud coseno.
- Clasificación mediante sonda lineal: la model card indica que una sonda lineal (receta `probe/1`) añade el clasificador al encoder.
- Recuperación y búsqueda de imágenes: representaciones comparables con las de BiomedCLIP original, incluido el espacio de embedding de texto del modelo de referencia (aunque esta variante no expone la torre de texto).
- Procesamiento por lotes: la forma `Tensor(B, D)` implica soporte de batch de `B` imágenes.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni modo de pensamiento; no se han documentado capacidades multilingües.
- Restricción explícita de uso: solo investigación, no apto para diagnóstico.

## Casos de uso

- Búsqueda de imágenes en un archivo radiológico: indexar una base de radiografías o figuras médicas con sus embeddings de 512 dimensiones y responder consultas por vecino más cercano en espacio coseno, sin necesidad de la torre de texto.
- Clasificación supervisada con sonda lineal: entrenar un clasificador ligero (regresión logística o MLP) sobre los `features` para tareas como detección de infecciones, modalidad radiológica o tejido histológico, reduciendo el coste frente a ajustar un modelo completo.
- Deduplicación y agrupamiento de figuras de artículos científicos: agrupar imágenes casi idénticas provenientes de PMC o de corpus internos de literatura, útil en curaduría de datasets.
- Control de calidad y filtrado de datasets biomédicos: detectar imágenes fuera de dominio o duplicadas antes de entrenar modelos propios, comparando cada imagen contra un conjunto de referencia.
- Sistemas de soporte a la revisión de literatura: vincular figuras de artículos con figuras similares de otros estudios para acelerar revisiones sistemáticas.
- Pipeline de búsqueda en bases de datos clínicas de investigación: usar el encoder como capa de representación en un sistema de recuperación por contenido, con la salvedad de que el uso debe ser de investigación y no de diagnóstico.
- Distilación de características: emplear los embeddings como espacio objetivo para entrenar modelos más pequeños o tokenizadores visuales de propósitos biomédicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la verificación de fidelidad numérica (atol 0,0001, rtol 0 sobre 8 imágenes sintéticas) y el SHA-256 coincidente del `model.safetensors` generado en la primera carga; no incluye métricas como MMLU, HumanEval, GSM8K ni métricas de recuperación (por ejemplo Recall@K) para este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repo es de 0,3 GB, pero la model card advierte que el recuento de parámetros no está verificado y que no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible en la documentación del modelo; por la arquitectura ViT-Base subyacente, el codificador de BiomedCLIP original es pequeño y apto para GPU de consumo, pero esta afirmación no está respaldada por datos del repositorio.
- Cabida en GPU de consumo: no disponible de forma oficial.
- Opciones de despliegue: librería propietaria `tysirai` (requiere release posterior a v0.1.6). No se mencionan vLLM, llama.cpp, Ollama ni TGI; al tratarse de un encoder de visión y no de un modelo de lenguaje, las herramientas de serving de LLM no son el canal documentado.
- Latencia y throughput estimados: no disponible. El preprocesado requiere redimensionar a 224x224 (bicúbica) y normalizar con las estadísticas de `open_clip`.

## Comparativa con modelos similares

| Modelo | Tipo | Salida | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/BiomedCLIP v2 | Encoder de imagen (rebuild de BiomedCLIP) | Vector 512, L2 | Imagen 224x224 | MIT (pesos), Apache-2.0 (codigo) | Hugging Face, 45 descargas |
| microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224 | Modelo contrastivo imagen-texto completo | Embeddings de imagen y texto | Imagen 224x224, texto 256 tokens | no disponible en la informacion | Hugging Face (origen de los pesos) |
| tysirai/BiomedCLIP-ZeroShot-CXR v2 | Encoder + cabeza de prompts (zero-shot CXR) | Características y clasificación zero-shot | Imagen 224x224 | no disponible en la informacion | Hugging Face (misma autoria) |
| Otros modelos CLIP biomedicos de la familia PMC-15M | Encoders contrastivos | Embeddings de imagen/texto | Variable | no disponible en la informacion | no disponible |

Comparativa cualitativa: el modelo de Microsoft es la referencia y esta ficha es una reproducción parcial que se queda solo con el codificador, por lo que pierde la torre de texto y la capacidad de clasificación zero-shot directa (que recupera la variante ZeroShot-CXR). Efecto práctico: menor versatilidad funcional frente a Microsoft, pero interfaz simplificada y licencia MIT declarada en pesos.

## Limitaciones y advertencias

- Uso exclusivamente de investigación; la model card indica explícitamente que no es apto para diagnóstico.
- Llicencias declaradas de forma heterogénea: code Apache-2.0, weights MIT y training_data desconocida; la procedencia de los datos de entrenamiento es "unknown", lo que constituye un caveat para uso comercial en entornos regulados.
- La repetición del preentrenamiento sobre PMC-15M no garantiza ausencia de fuga de datos: la propia ficha señala que no se sabe si imágenes del conjunto de test de TysirAI están entre las de entrenamiento.
- Riesgo de alucinación y sesgos: no aplica generación de texto, pero sí sesgos de dominio de PMC (sobrerrepresentación de cierto tipo de figuras de artículos revisados por pares) y posible sensibilidad a marcas de agua o texto impreso en las figuras.
- Limitación de interfaz: al ser solo codificador, no permite consultas en lenguaje natural contra la imagen; para eso se requeriría la torre de texto de BiomedCLIP o una cabeza de prompts como la de ZeroShot-CXR.
- Dependencia operativa: la primera carga descarga los pesos originales desde Hugging Face, por lo que el despliegue offline requiere pre-cachear el fichero; las versiones de la librería `tysirai` anteriores a v0.1.6 cargan la v1, que sí contiene los pesos.
- No hay información sobre cuantización; las estrategias de reducción de precisión no están documentadas ni verificadas para este formato.
- Repositorio sin tracción comunitaria (0 likes, 45 descargas, sin datos de benchmark propios) y con documentación generada automáticamente, por lo que las afirmaciones sobre fidelidad se restringen al conjunto de 8 imágenes sintéticas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tysirai/BiomedCLIP
- Paper de BiomedCLIP: https://arxiv.org/abs/2303.00915
- Código original: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224
- Pesos originales: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224/resolve/9f341de24bfb00180f1b847274256e9b65a3a32e/open_clip_pytorch_model.bin
- Variante relacionada: tysirai/BiomedCLIP-ZeroShot-CXR (referenciada en la model card; la URL completa no figura en la información disponible)
