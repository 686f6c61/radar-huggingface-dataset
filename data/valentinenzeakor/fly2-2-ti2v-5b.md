# valentinenzeakor/fly2.2-TI2V-5B

## Resumen

fly2.2-TI2V-5B es un modelo de generacion de video a partir de texto (text-to-video) y de imagen a video (image-to-video, segun el tag `ti2v`), publicado en Hugging Face por el usuario valentinenzeakor bajo la familia de modelos Wan 2.2. Se distribuye con la libreria `diffusers` y pesos en formato `safetensors`, con un tamano de repositorio de 34,2 GB, lo que es coherente con un modelo de difusion de aproximadamente 5.000 millones de parametros en precision alta. El modelo esta etiquetado con los idiomas ingles y chino y referencia el paper arXiv:2503.20314, asociado a la familia Wan.

El modelo resuelve la tarea de sintetizar secuencias de video coherentes a partir de una descripcion textual, una capacidad relevante para prototipado de contenido audiovisual, generacion de clips para publicidad, previsualizacion de storyboards y pipelines de creacion asistida. Su relevancia actual radica en que la generacion de video con modelos de difusion abiertos ha alcanzado calidad utilizable en produccion creativa, y este checkpoint ofrece una variante de 5B parametros que, en principio, es mas ligera que los modelos de video de mayor tamano de la misma familia.

La ficha se basa unicamente en los metadatos disponibles del repositorio. No se ha publicado informacion detallada sobre la arquitectura interna, el dataset de entrenamiento ni resultados de benchmarks en la informacion proporcionada, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion para generacion de video (familia Wan 2.2); detalles internos no disponibles |
| Parametros totales | Aproximadamente 5B (segun el nombre del modelo); cifra exacta no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; depende de la longitud de prompt y del numero de frames) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan variantes GGUF/FP8) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | diffusers (tag `wan2.2`) |
| Tamano del repositorio | 34,2 GB |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |
| Pipeline | text-to-video (con soporte indicado de image-to-video por el tag `ti2v`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. Por la familia a la que pertenece (Wan 2.2) y por el pipeline declarado, se trata de un modelo de difusion orientado a la generacion de video, presumiblemente con un autoencoder de video, un codificador de texto y un backbone de difusion con atencion espacio-temporal. El tag `ti2v` sugiere que el mismo checkpoint admite tanto entrada de texto como de imagen de referencia para condicionar la generacion.

No se dispone de datos sobre el numero de tokens o clips de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (por ejemplo, atencion lineal o decodificacion especulativa) en la informacion proporcionada. El paper referenciado (arXiv:2503.20314) es la fuente que deberia consultarse para esos detalles, pero su contenido no se incluye aqui.

## Capacidades

- Generacion de video a partir de texto (text-to-video): sintetiza clips a partir de una descripcion en lenguaje natural.
- Generacion de video condicionada por imagen (image-to-video), segun el tag `ti2v`.
- Soporte bilingue de prompts: ingles y chino.
- Integracion con el ecosistema `diffusers`, lo que facilita su uso en pipelines de Python.
- No se ha documentado soporte de tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje, sino de difusion para video).
- No se ha documentado soporte de audio, vision de entrada mas alla de la imagen de condicionamiento, ni modo de razonamiento explicito.

## Casos de uso

- Prototipado de anuncios: generar clips cortos a partir de un brief textual para validar conceptos creativos antes de producir con medios tradicionales. La ventana de 5B parametros permite iterar en hardware de gama alta sin depender de servicios cerrados.
- Previsualizacion de storyboards: convertir descripciones de escenas en video animado para equipos de direccion de arte, usando el modo image-to-video para mantener consistencia con bocetos previos.
- Generacion de contenido para redes sociales: producir clips de corta duracion con prompts en ingles o chino, aprovechando la licencia Apache 2.0 para uso comercial.
- Enriquecimiento de catalogos de e-commerce: animar imagenes de producto (image-to-video) para fichas de producto con video sin rodaje.
- Investigacion en generacion de video: servir como checkpoint de referencia de 5B parametros para experimentos de ablation, fine-tuning o comparacion con modelos mayores de la misma familia.
- Educacion y divulgacion: crear animaciones explicativas a partir de guiones textuales, con control de coste al ejecutarse en infraestructura propia.
- Integracion en pipelines creativos automatizados: encadenar el modelo con herramientas de edicion y montaje mediante la API de `diffusers` para generar variaciones de una misma escena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un modelo de difusion de ~5B parametros en FP16 requiere del orden de 10-12 GB solo para los pesos, mas el autoencoder de video y los buffers de activacion, lo que en la practica suele situar el requisito total por encima de 16-24 GB segun resolucion y numero de frames.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabria esperar GPUs de 24 GB o mas (RTX 4090, A100 40/80 GB, H100) para inferencia comoda; en GPUs consumer de 8-16 GB probablemente sea necesario cuantizar u offloading.
- Cabe en GPU consumer: no confirmado; probablemente en RTX 4090 (24 GB) con optimizaciones, y en GPUs de 16 GB solo con cuantizacion u offloading.
- Opciones de despliegue: `diffusers` (libreria declarada). No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de video.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este checkpoint ni de especificaciones detalladas de alternativas en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible. Como referencia cualitativa de categoria:

| Modelo | Parametros | Contexto/duracion | Licencia | Disponibilidad |
|---|---|---|---|---|
| fly2.2-TI2V-5B | ~5B (segun nombre) | no disponible | Apache 2.0 | Hugging Face (gated) |
| Otros modelos de la familia Wan 2.2 | no disponible | no disponible | no disponible | no disponible |
| Alternativas abiertas de text-to-video | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que anade un paso burocratico a cualquier pipeline automatizado.
- Idiomas limitados a ingles y chino: los prompts en castellano pueden degradar la calidad o requerir traduccion previa.
- Riesgo de alucinacion visual: como todo modelo generativo de video, puede producir artefactos, incoherencias temporales o contenido no solicitado.
- Sesgos: no se ha documentado la composicion del dataset ni las medidas de mitigacion de sesgos; es esperable que herede sesgos de los datos de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones adicionales del acceso gated y las posibles restricciones del paper de origen.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas, lo que dificulta la seleccion para produccion.
- Requisitos de hardware no documentados: la estimacion de VRAM es orientativa y debe validarse en el entorno real.
- Modelo de difusion, no de lenguaje: no soporta tool calling, agentes ni razonamiento multi-paso; no debe evaluarse con criterios de LLM.

## Enlaces

- Hugging Face: https://huggingface.co/valentinenzeakor/fly2.2-TI2V-5B
- Paper de referencia: https://arxiv.org/abs/2503.20314
- Libreria diffusers: https://github.com/huggingface/diffusers
