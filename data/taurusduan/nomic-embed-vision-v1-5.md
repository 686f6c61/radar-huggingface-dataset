# taurusduan/nomic-embed-vision-v1.5

## Resumen

nomic-embed-vision-v1.5 es un modelo de embeddings visuales desarrollado por Nomic AI, disenado para proyectar imagenes en el mismo espacio latente que el modelo de embeddings de texto nomic-embed-text-v1.5. Esto permite realizar recuperacion multimodal (texto a imagen, imagen a texto e imagen a imagen) sin necesidad de entrenar un modelo conjunto desde cero, lo que simplifica enormemente la construccion de sistemas RAG multimodales.

El modelo parte de una arquitectura NomicBERT (variante de transformer encoder con atencion rotatoria y activaciones SwiGLU) adaptada a vision, con 92,9 millones de parametros totales. Se entrena alineando el codificador visual contra un codificador de texto congelado mediante una tecnica similar a LiT (Locked-image Tuning), de modo que las representaciones de ambos dominios quedan directamente comparables.

Es relevante porque ofrece una alternativa abierta (licencia Apache 2.0) a CLIP de OpenAI y a Jina CLIP, con mejores resultados en tareas de clasificacion zero-shot y en el benchmark DataComp, y porque su integracion con el ecosistema de texto de Nomic facilita pipelines multimodales sin coste de licencia. Este repositorio concreto (taurusduan/nomic-embed-vision-v1.5) es una copia espejo del modelo oficial, sin descargas ni likes registrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NomicBERT adaptada a vision (transformer encoder, custom_code) |
| Parametros totales | 92.946.688 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (modelo de embeddings de imagen, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un codificador visual basado en la arquitectura NomicBERT, un transformer encoder con atencion rotatoria (RoPE), activaciones SwiGLU y normalizacion pre-LN. El repositorio incluye pesos en safetensors y exportaciones ONNX, y requiere `trust_remote_code=True` para cargarse con Transformers debido a su codigo personalizado.

El entrenamiento sigue la estela de LiT (Locked-image Tuning): se congela el codificador de texto nomic-embed-text-v1.5 y se entrena unicamente el codificador visual para alinear sus embeddings con los del texto mediante una perdida contrastiva. El codigo de entrenamiento esta publicado en el repositorio `contrastors` de Nomic. No se especifica en la informacion disponible el numero exacto de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en un modelo de embeddings). El informe tecnico completo (arXiv:2406.18587) contiene los detalles adicionales.

## Capacidades

- Extraccion de caracteristicas visuales: genera embeddings normalizados de imagenes listos para busqueda por similitud coseno.
- Recuperacion multimodal texto-imagen: al compartir espacio latente con nomic-embed-text-v1.5, permite buscar imagenes mediante consultas de texto y viceversa.
- Recuperacion imagen-imagen: comparacion directa de embeddings visuales.
- Clasificacion zero-shot de imagenes: resultados de 71,0 en ImageNet 0-shot.
- Integracion con pipelines RAG multimodales: combinacion con el modelo de texto para construir indices vectoriales mixtos.
- Soporte de prefijos de consulta (`search_query: `) en el modelo de texto asociado para mejorar la recuperacion.
- No soporta tool calling, agentes ni generacion de texto: es exclusivamente un modelo de embeddings.

## Casos de uso

- Busqueda visual en catalogos de producto: indexar las imagenes de un e-commerce con este modelo y permitir consultas en lenguaje natural mediante el modelo de texto asociado, aprovechando el espacio latente compartido.
- Moderacion de contenido visual: comparar embeddings de imagenes nuevas contra un banco de imagenes etiquetadas para detectar contenido similar o duplicado.
- Sistemas RAG multimodales: construir un indice vectorial que combine documentos de texto e imagenes, de modo que una consulta textual recupere tanto fragmentos de texto como figuras relevantes.
- Deduplicacion y clustering de imagenes: agrupar imagenes visualmente similares en grandes repositorios (por ejemplo, datasets de investigacion o archivos fotograficos) mediante similitud coseno.
- Clasificacion zero-shot de imagenes: usar los embeddings como caracteristicas para clasificadores ligeros o para prototipos de clasificacion sin entrenamiento especifico, con un rendimiento de 71,0 en ImageNet 0-shot.
- Analisis exploratorio de datasets visuales: proyectar embeddings en herramientas como Nomic Atlas para visualizar la estructura del dataset (el modelo se ha validado con 100.000 muestras de CC3M).
- Recomendacion visual: sugerir imagenes o productos similares a partir de una imagen de referencia del usuario.

## Benchmarks y rendimiento

| Modelo | ImageNet 0-shot | DataComp (media de 38) | MTEB |
|---|---|---|---|
| nomic-embed-vision-v1.5 | 71,0 | 56,8 | 62,28 |
| nomic-embed-vision-v1 | 70,7 | 56,7 | 62,39 |
| OpenAI CLIP ViT B/16 | 68,3 | 56,3 | 43,82 |
| Jina CLIP v1 | 59,1 | 52,2 | 60,1 |

Los datos proceden de la model card del autor. La columna MTEB corresponde al modelo de texto asociado (nomic-embed-text-v1.5), no al codificador visual.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 (92,9 M de parametros, unos 372 MB de pesos); en FP16 aproximadamente 186 MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); tambien funciona en CPU para cargas moderadas.
- Cabe holgadamente en cualquier GPU consumer e incluso en entornos integrados.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, ONNX Runtime (el repo incluye exportaciones ONNX), o la API alojada de Nomic (`nomic` Python client).
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un modelo pequeno, el throughput en GPU es alto y el cuello de botella suele ser el preprocesado de imagenes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ImageNet 0-shot | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nomic-embed-vision-v1.5 | 92,9 M | no aplica | 71,0 | Apache 2.0 | Hugging Face, API Nomic, ONNX |
| OpenAI CLIP ViT B/16 | ~150 M | no aplica | 68,3 | MIT (pesos abiertos) | Hugging Face, OpenAI |
| Jina CLIP v1 | no disponible | no aplica | 59,1 | no disponible | Hugging Face |
| nomic-embed-vision-v1 | 92,9 M (estimado) | no aplica | 70,7 | Apache 2.0 | Hugging Face |

La ventaja principal de nomic-embed-vision-v1.5 frente a CLIP es su espacio latente compartido con un modelo de texto abierto especifico (nomic-embed-text-v1.5), lo que elimina la necesidad de emparejar codificadores de distintos autores en pipelines multimodales.

## Limitaciones y advertencias

- Modelo exclusivamente de embeddings: no genera texto ni responde preguntas; su uso esta limitado a representaciones vectoriales.
- Solo soporta ingles en la parte textual asociada; el rendimiento en otros idiomas no esta documentado.
- Riesgo de sesgos heredados de los datos de entrenamiento visual (CC3M y similares): posibles sesgos de genero, raza o cultura en las representaciones.
- La alineacion texto-imagen depende de usar el prefijo correcto (`search_query: `) en el modelo de texto; omitirlo degrada la recuperacion.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio; conviene auditar el codigo antes de usarlo en produccion.
- Este repositorio concreto es una copia espejo sin descargas ni validacion de la comunidad; se recomienda usar el repositorio oficial `nomic-ai/nomic-embed-vision-v1.5`.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos de los datos de entrenamiento subyacentes para usos sensibles.

## Enlaces

- Repositorio Hugging Face (este espejo): https://huggingface.co/taurusduan/nomic-embed-vision-v1.5
- Repositorio oficial: https://huggingface.co/nomic-ai/nomic-embed-vision-v1.5
- Modelo de texto asociado: https://huggingface.co/nomic-ai/nomic-embed-text-v1.5
- Blog de Nomic: https://www.nomic.ai/blog/posts/nomic-embed-vision
- Informe tecnico (arXiv): https://arxiv.org/abs/2406.18587
- Paper LiT (arXiv): https://arxiv.org/abs/2111.07991
- Repositorio de entrenamiento: https://github.com/nomic-ai/contrastors
- API de Nomic: https://docs.nomic.ai/reference/endpoints/nomic-embed-vision
- Plataforma Atlas: https://atlas.nomic.ai
- AWS SageMaker: https://aws.amazon.com/marketplace/seller-profile?id=seller-tpqidcj54zawi
- Web de Nomic: https://nomic.ai
- Discord: https://discord.gg/myY5YDR8z8
- Twitter: https://twitter.com/nomic_ai
