# vllm-sr/mobius-1-FP8

## Resumen

MOBIUS-1 es un modelo fundacional de decisión (decision model) desarrollado por vllm-sr, orientado a responder múltiples preguntas sobre una misma entrada sin generar texto: devuelve la respuesta junto con su probabilidad. La variante documentada aquí, `vllm-sr/mobius-1-FP8`, es la cuantización en FP8 de MOBIUS-1 (30B), el primer modelo de la familia MOBIUS 1.0.

A diferencia de los LLM generativos, MOBIUS-1 sustituye la cabeza de lenguaje por un readout de 1,7 millones de parámetros y responde hasta 4.096 preguntas en una sola lectura de la entrada, con tipos de pregunta como Choice, Yes/No, Score y extensiones como Extract, Span, Verify, Relation, Box y Track. Acepta texto, JSON, imágenes, vídeo (hasta 10 minutos) y PDF (hasta 50 páginas), con 65.536 posiciones de contexto para la entrada y la pregunta más larga.

Su relevancia actual radica en que cubre tareas de clasificación zero-shot, extracción de información, detección de PII, detección de alucinaciones y safety en un único modelo multimodal con licencia Apache-2.0, ofreciendo alternativas a pipelines de modelos especializados. La versión FP8 reduce el peso del modelo de lenguaje a 27,9 GB, con un pico de memoria de 36,2 GiB en peticiones típicas y 46,1 GiB en las más largas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo multimodal con torre de visión, adaptador y readout en lugar de LM head; tipo base no especificado) |
| Parametros totales | ~28,4B con la torre de visión (lenguaje: 26,51B; readout: 1,7M; cada extensión añade ~0,1B, Relation ~0,3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 posiciones (entrada y pregunta más larga) |
| Tipos de cuantizacion | FP8 W8A8 (pesos E4M3 con una escala por canal de salida, activaciones FP8 por token); también disponibles BF16 e INT4 en repos separados |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (custom_code, compressed-tensors) |

## Arquitectura y entrenamiento

MOBIUS-1 se presenta como un modelo fundacional de decisión multimodal. La arquitectura combina un modelo de lenguaje de 26,51B parámetros con una torre de visión y un adaptador, y sustituye la cabeza de lenguaje por un readout de 1,7M parámetros que produce distribuciones de probabilidad sobre las opciones o niveles de cada pregunta. El modelo está diseñado para ser extensible: las nuevas capacidades se añaden como extensiones con su propio adaptador y cabezas, sin alterar las respuestas del núcleo congelado. Se incluyen seis extensiones: Extract, Span, Verify, Relation, Box y Track.

En la cuantización FP8 W8A8 se cuantizan las 416 proyecciones del decodificador; los embeddings de tokens, todas las normalizaciones, el readout en FP32 y los módulos de visión permanecen sin cuantizar. No se dispone de información sobre la composición del dataset de entrenamiento, el número de tokens, ni si se emplearon técnicas como RLHF o DPO. Tampoco se detalla la innovación algorítmica concreta más allá del mecanismo de decisión sin generación.

## Capacidades

- Decisión sin generación: responde Choice (hasta 255 opciones), Yes/No y Score (hasta 10 niveles) con probabilidades por opción en una sola lectura.
- Extracción de campos: Extract devuelve el valor normalizado (texto, número o fecha), su posición y probabilidad.
- Etiquetado de spans: Span localiza todas las menciones de las etiquetas indicadas con posición y probabilidad.
- Verificación de respuestas: Verify indica si una respuesta está respaldada por la fuente y señala las palabras no soportadas.
- Relaciones entre entidades: Relation clasifica entre 96 tipos de relación, incluyendo "ninguna".
- Visión y vídeo: Box localiza objetos descritos en imágenes y Track los sigue en vídeo (hasta 10 minutos); imágenes de hasta 1,6 megapíxeles, hasta 64 por petición.
- Documentos PDF: lee hasta 50 páginas, combinando la capa de texto con las páginas rasterizadas.
- Entradas de texto y JSON.
- Hasta 4.096 preguntas por petición con el runtime vLLM-SR; hasta 128 por llamada a `model.decide()`.
- Sin soporte documentado de tool calling ni de agentes multi-paso; el modelo no genera texto.
- Capacidades de safety: detección de PII, detección de alucinaciones y content-safety según los tags del repositorio.

## Casos de uso

- Enrutamiento de modelos: clasificar una consulta entrante en un conjunto de categorías (Choice) para dirigirla al modelo o pipeline adecuado, con la probabilidad de cada categoría en una sola lectura.
- Guardrails y content-safety: evaluar si una entrada o salida es insegura (Yes/No) o asignarle un nivel de riesgo (Score) en tiempo de inferencia, con umbrales ajustables por probabilidad.
- Grounding para RAG: usar Verify para comprobar si la respuesta generada está respaldada por el fragmento recuperado y obtener las palabras no soportadas, filtrando alucinaciones antes de devolver la respuesta al usuario.
- Document intelligence: extraer campos de PDFs (facturas, contratos) con Extract, normalizando fechas y números, y localizar menciones con Span, aprovechando la lectura conjunta de texto y páginas como imagen.
- Cumplimiento y privacidad: detectar PII y entidades sensibles con Span y clasificar el tipo de dato mediante Choice sobre documentos, sin salida generativa que pueda filtrar contenido.
- Visión y vídeo: localizar productos u objetos en imágenes con Box y seguirlos a lo largo de un vídeo (hasta 10 minutos) con Track, por ejemplo en análisis de estanterías o vigilancia.
- Grafos de conocimiento: extraer relaciones tipificadas (96 clases) entre pares de entidades identificadas en texto o PDF con Relation.
- Evaluación automática y señales de recompensa: puntuar respuestas generadas con Score o Verify para construir datos de preferencia o entrenar modelos de recompensa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento proporcionado es que el modelo responde 1.024 preguntas en 2,7 segundos en una AMD Instinct MI325X, con memoria en pico de 36,2 GiB en peticiones típicas y 46,1 GiB en la petición más larga documentada (62.812 tokens).

## Requisitos de hardware

- VRAM estimada para inferencia: 36,2 GiB en peticiones típicas y 46,1 GiB en la petición más larga (62.812 tokens), con pesos del modelo de lenguaje de 27,9 GB en FP8 y 31,7 GB de descarga incluyendo módulos de visión.
- GPU recomendadas: AMD Instinct MI325X está explícitamente documentada; no se especifican GPU de NVIDIA recomendadas.
- Cabe en GPU de consumo: no consta; con 36-46 GiB de memoria en pico no cabe en GPUs de 24 GB como la RTX 4090 en FP8.
- Opciones de despliegue: runtime vLLM-SR (hasta 4.096 preguntas por petición), `transformers` con `model.decide()` (hasta 128 preguntas por llamada) y API alojada en app.vllm-sr.ai.
- Latencia y throughput: 1.024 respuestas en 2,7 segundos sobre MI325X, un request cada vez.
- Existen builds alternativos BF16 e INT4 para escenarios de menor memoria (INT4 no cuantificado en detalle en la información disponible).

## Comparativa con modelos similares

No disponible.

## Limitaciones y advertencias

- Su naturaleza de modelo de decisión implica que no genera texto libre: las tareas que requieran generación abierta no son su dominio.
- El alcance del recuento de parámetros del repositorio no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Los pesos FP8 requieren el runtime y el código personalizado (`custom_code`, `compressed-tensors`); no es un checkpoint estándar de transformers sin soporte de cuantización.
- Las preguntas deben formularse respetando los tipos existentes (Choice, Yes/No, Score y extensiones); no se documenta comportamiento fuera de ellos.
- Los idiomas soportados no están disponibles, lo que impide garantizar cobertura multilingüe.
- No hay datos de benchmarks públicos en la información disponible para validar rendimiento frente a alternativas.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del código personalizado y de las dependencias del runtime.
- Los modelos de decisión como este pueden eludir salvaguardas cuando se usan para clasificación, y su comportamiento depende críticamente de los umbrales de probabilidad elegidos.
- No se informa de sesgos ni de riesgos de alucinación específicos; al emitir probabilidades, el riesgo se traslada a una calibración no verificada públicamente.

## Enlaces

- Hugging Face (FP8): https://huggingface.co/vllm-sr/mobius-1-FP8
- Modelo base BF16: https://huggingface.co/vllm-sr/mobius-1
- Versión INT4: https://huggingface.co/vllm-sr/mobius-1-INT4
- Colección MOBIUS 1.0: https://huggingface.co/collections/vllm-sr/mobius-10-6b29e646abb22c91a84a0556
- Demo en Spaces: https://huggingface.co/spaces/vllm-sr/mobius-1
- API gratuita: https://app.vllm-sr.ai
