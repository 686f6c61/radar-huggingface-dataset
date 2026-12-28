# turkishai/gemma-4-E2B-it

## Resumen
`turkishai/gemma-4-E2B-it` es una copia redistribuida por Turkish AI de los pesos de `google/gemma-4-E2B-it`, el modelo multimodal pequeno de la familia Gemma 4 de Google DeepMind. Se trata de un modelo any-to-any que acepta texto, imagen, video y audio (el audio es nativo en las variantes E2B, E4B y 12B) y genera texto, pensado para ejecucion local en portatiles y dispositivos moviles.

El modelo base pertenece a la familia Gemma 4, que combina arquitecturas densas y Mixture-of-Experts en cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B). La variante E2B es la mas pequena y esta optimizada para on-device; incluye modos de razonamiento configurables, soporte nativo de function calling y del rol `system`, y una ventana de contexto de 128K tokens en los modelos pequenos.

Su relevancia ahora radica en que combina capacidades multimodales completas (incluido audio) con un tamano lo suficientemente reducido para inferencia local, bajo licencia Apache 2.0. Esta copia concreta de Turkish AI mantiene los pesos originales y anade material divulgativo en turco con ejemplos de transcripcion y comprension de audio.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion local de ventana deslizante intercalada con atencion global completa (ultima capa siempre global); multimodal any-to-any |
| Parametros totales | 5.123.178.051 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K tokens (modelos pequenos de la familia Gemma 4) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en la ficha; la familia Gemma 4 declara soporte en mas de 140 idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo emplea un mecanismo de atencion hibrido que intercala atencion local de ventana deslizante con atencion global completa, garantizando que la ultima capa sea siempre global. Esta diseno busca mantener la velocidad de procesamiento con contextos largos. La familia Gemma 4 incluye variantes densas y MoE; la variante E2B es un modelo pequeno orientado a ejecucion en dispositivo.

La model card indica que Gemma 4 se distribuye en versiones preentrenadas e instruction-tuned, con modos de razonamiento configurables. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La copia de Turkish AI conserva los pesos de `google/gemma-4-E2B-it` sin modificaciones y acredita la version original.

## Capacidades
- Generacion de texto con razonamiento configurable (modos think).
- Procesamiento multimodal: texto, imagen con soporte de relacion de aspecto y resolucion variables, video y audio (audio nativo en E2B, E4B y 12B).
- Generacion de codigo y tareas de programacion.
- Soporte nativo de function calling / tool calling.
- Capacidades agenticas y razonamiento multi-paso.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Soporte multilingue (la familia declara mas de 140 idiomas).
- Comprension de audio: transcripcion y analisis de grabaciones de voz, incluyendo preguntas sobre el contenido de la grabacion.

## Casos de uso
- Asistentes de voz locales: el modelo acepta audio directamente y puede transcribir y responder sobre grabaciones sin depender de un ASR externo, gracias al soporte nativo de audio de la variante E2B.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno con hasta 128K tokens de contexto y soporta el rol `system` para definir instrucciones de comportamiento.
- Agentes autonomos en local: el soporte nativo de function calling permite integrar herramientas y flujos multi-paso en entornos de escritorio o moviles.
- Analisis de imagenes y video en dispositivo: la capacidad any-to-any permite describir, clasificar o extraer informacion de contenido visual sin enviar datos a la nube.
- Asistente de programacion en el IDE: la mejora declarada en benchmarks de codigo y el tool calling lo hacen adecuado para autocompletado y resolucion de tareas de codigo en local.
- Accesibilidad: transcripcion y resumen de audio y video para generar subtitulos o resumenes de reuniones en dispositivos con recursos limitados.
- Procesamiento de documentos con imagenes: extraccion de texto y estructuracion de informacion a partir de capturas o escaneos, combinando vision y texto.
- Prototipado educativo e investigacion: su tamano y licencia Apache 2.0 facilitan experimentos reproducibles en portatiles.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: con 5.123.178.051 parametros, la inferencia en FP16 requiere aproximadamente 10-11 GB solo para pesos; en cuantizaciones de 8 bits rondaria 5-6 GB y en 4 bits unos 3-4 GB (estimaciones derivadas del tamano, no publicadas por el autor).
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, el modelo encaja en GPUs de consumo como RTX 4090 o RTX 3090 en FP16, y en GPUs con 8 GB o menos mediante cuantizacion.
- Cabe en GPU de consumo: si, en tarjetas de 12-16 GB o superiores en FP16; con cuantizacion, en tarjetas de 8 GB e incluso inferiores.
- Opciones de despliegue: al estar en formato transformers/safetensors, es directamente compatible con la libreria transformers; no se detallan en la informacion disponible soporte especifico de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E2B it | ~5.123 M | 128K | Texto, imagen, video, audio | Apache 2.0 | Hugging Face (este repo y original de Google) |
| Gemma 4 E4B it | no disponible en la informacion | 128K | Texto, imagen, video, audio | Apache 2.0 | Hugging Face |
| Gemma 4 12B it | no disponible en la informacion | 256K | Texto, imagen, video, audio | Apache 2.0 | Hugging Face |

La informacion disponible no incluye modelos comparables de otros fabricantes en la misma categoria; los unicos datos de comparacion son las variantes de la propia familia Gemma 4.

## Limitaciones y advertencias
- Riesgo de alucinacion: no se detallan tasas en la informacion disponible; como modelo generativo de ~5B parametros, puede producir contenido incorrecto, especialmente en tareas de razonamiento complejo.
- Sesgos conocidos: no se documentan sesgos especificos en la model card disponible.
- Idiomas: la ficha no declara idiomas concretos; la familia indica soporte en mas de 140 idiomas, pero el rendimiento por idioma no esta cuantificado.
- Restricciones de licencia: el modelo se publica bajo Apache 2.0, pero la model card enlaza tambien a la licencia de Gemma 4 en `ai.google.dev/gemma/docs/gemma_4_license`; conviene revisar ambas antes de uso comercial.
- Esta copia de Turkish AI conserva los pesos originales y anade material divulgativo; para citas y trazabilidad debe usarse la version original de Google.
- Al tratarse de un modelo pequeno, su capacidad de razonamiento profundo y de tareas de codigo complejas sera inferior a la de las variantes 12B, 26B A4B y 31B de la misma familia.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/turkishai/gemma-4-E2B-it
- Modelo original: https://huggingface.co/google/gemma-4-E2B-it
- Version fuente referenciada: https://huggingface.co/google/gemma-4-E2B-it/tree/4adf15748de9e1a0097b6274cee9c15836c41c37
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Articulo tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Pagina de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Tarjeta divulgativa de Turkish AI: https://turkishai-blog.static.hf.space/kartlar/gemma-4-e2b-it.html
- Articulo sobre datos de voz en turco: https://turkishai-blog.static.hf.space/posts/turkce-ses-verisi.html
- Catalogo de modelos de Turkish AI: https://turkishai-blog.static.hf.space/modeller.html
- Dataset de ejemplo (FLEURS): https://huggingface.co/datasets/google/fleurs
