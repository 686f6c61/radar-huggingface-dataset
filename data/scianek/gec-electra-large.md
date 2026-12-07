# scianek/gec-electra-large

## Resumen

gec-electra-large es un modelo de correccion gramatical automatica (GEC, por sus siglas en ingles) desarrollado por scianek en el marco de una tesis de ingenieria en la Universidad AGH de Cracovia. Se trata de un tagger de secuencias encoder-only construido sobre google/electra-large-discriminator y afinado en una sola etapa sobre el corpus destilado cLANG-8. En lugar de generar texto libre, el modelo predice transformaciones de edicion sobre la frase de entrada, siguiendo el paradigma GECToR.

El modelo resuelve el problema de detectar y corregir errores gramaticales en ingles mediante un vocabulario de 5.000 transformaciones de edicion (mantener, borrar, anadir, reemplazar y transformar). Con 339 millones de parametros y una ventana de entrenamiento de 80 tokens, esta disenado para frases cortas y correccion a nivel de oracion, no para documentos largos.

Su relevancia actual es limitada pero concreta: ofrece una alternativa ligera, con licencia MIT y desplegable en una sola GPU consumer, frente a los grandes modelos generativos usados para GEC. Los resultados publicados son modestos (F0.5 de 65,52 en CoNLL-2014 y 55,81 en BEA-2019 dev), lo que lo situa como una herramienta de investigacion o de preprocesado mas que como un corrector de produccion de alta calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (ELECTRA large discriminator) con cabeza de etiquetado de secuencias |
| Parametros totales | 339.222.412 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 80 tokens (max_length de entrenamiento); no se documenta contexto mayor |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/electra-large-discriminator, un transformer encoder-only entrenado con el objetivo ELECTRA de deteccion de tokens reemplazados. Sobre esa base se anade una cabeza de clasificacion token a token que predice una de 5.000 transformaciones de edicion del vocabulario GECToR: `$KEEP`, `$DELETE`, `$APPEND_*`, `$REPLACE_*` y `$TRANSFORM_*`. La correccion se aplica iterando las etiquetas predichas sobre la frase original, sin generacion autoregresiva.

El entrenamiento se realizo en una sola etapa sobre el corpus cLANG-8, con aproximadamente 2,4 millones de pares y un `keep_ratio` de 0,1. El esquema combina una epoca en frio con learning rate 1e-3 y encoder congelado, seguida de un afinado con learning rate 1,0e-5, batch efectivo de 256, precision bf16 y longitud maxima de 80 tokens. Se aplico early stopping con paciencia 4 sobre la metrica F0.5 del split de desarrollo de BEA-2019. No se documenta uso de RLHF ni DPO, algo coherente con un modelo discriminativo.

## Capacidades

- Correccion de errores gramaticales en ingles a nivel de oracion mediante etiquetado de ediciones.
- Deteccion implicita de errores de preposicion, articulos, tiempos verbales, concordancia y ortografia, segun el vocabulario de transformaciones.
- Salida estructurada con la frase corregida (`result.corrected`), apta para integrarse en pipelines.
- Procesamiento por lotes orientado a throughput (3.629 tokens por segundo segun el autor).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo de razonamiento explicito (thinking mode).
- No tiene capacidades de vision ni de audio.
- Multilingue: no; solo ingles.

## Casos de uso

- Preprocesado de corpus para entrenamiento de modelos: normalizar errores gramaticales en textos de estudiantes o en datos web ruidosos antes de usarlos en un pipeline de entrenamiento, gracias a su bajo coste computacional.
- Herramienta de aprendizaje de ingles: integrar la correccion en una aplicacion educativa que resalte ediciones sobre frases cortas, aprovechando que la salida es una lista de transformaciones y no solo el texto final.
- Investigacion en diagnosticos de transferencia L1: el modelo se desarrollo precisamente para ese fin en una tesis, por lo que sirve como baseline reproducible en estudios de errores de hablantes no nativos.
- Filtrado de calidad en plataformas de contenido generado por usuarios: detectar y corregir frases con errores antes de indexarlas o mostrarlas, en escenarios donde el volumen es alto y el presupuesto de GPU es limitado.
- Generacion de pares sinteticos error-correccion: usar las transformaciones predichas para construir datasets de aumentacion o de evaluacion de correctores.
- Baseline ligero en evaluacion de sistemas GEC: comparar nuevos modelos contra un tagger ELECTRA-large con metricas publicadas en CoNLL-2014 y BEA-2019.
- Despliegue en entornos con una sola GPU consumer: al tener 339 millones de parametros y pesos safetensors de 1,4 GB, puede ejecutarse en tarjetas de gama media para tareas de correccion por lotes.

## Benchmarks y rendimiento

| Benchmark | Precision | Recall | F0.5 | Throughput |
|---|---|---|---|---|
| CoNLL-2014 (test, M2) | 74,59 | 44,07 | 65,52 | 3.629 tok/s |
| BEA-2019 (dev, ERRANT) | 65,07 | 35,55 | 55,81 | 3.629 tok/s |

Los datos proceden de la model card del autor. No se han publicado comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: en torno a 0,7 GB solo para pesos, mas overhead de activaciones y del tokenizador; en la practica cabe holgadamente en GPUs con 4-8 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; el modelo no requiere A100 ni H100.
- Cabe en GPU consumer: si, por ejemplo RTX 3060, RTX 4060, RTX 4090, e incluso en GPUs de portatil con 6 GB.
- Opciones de despliegue: el paquete oficial `gec-tagger` (instalable desde GitHub) es la via documentada. No se publican integraciones con vLLM, llama.cpp, Ollama ni TGI, y al ser un tagger y no un modelo generativo, esos motores no son directamente aplicables.
- Latencia y throughput: 3.629 tokens por segundo segun el autor; la latencia por frase no se documenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scianek/gec-electra-large | 339 M | 80 tokens | Tagger de ediciones GECToR | MIT | Hugging Face |
| Modelos GECToR originales (BERT/RoBERTa) | 110-355 M | 50-80 tokens | Tagger de ediciones | MIT/Apache segun base | Repos de investigacion |
| Modelos generativos GEC (p. ej. T5 fine-tuned) | 60 M - 11 B | 512+ tokens | Seq2seq generativo | Variable | Hugging Face |

No se dispone de datos de rendimiento comparables publicados en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Rendimiento modesto: F0.5 de 65,52 en CoNLL-2014 y 55,81 en BEA-2019 dev, con recall bajo (44,07 y 35,55), lo que implica que deja pasar muchos errores.
- Ventana de contexto de solo 80 tokens: no apta para parrafos largos ni documentos completos sin segmentacion previa.
- Solo ingles: no cubre otros idiomas.
- Riesgo de sobrecorreccion o de correcciones espurias en frases ya correctas, inherente al enfoque de etiquetado de ediciones.
- No es un modelo generativo: no puede explicar correcciones ni mantener conversacion.
- Sin datos publicados sobre sesgos; al entrenarse sobre cLANG-8 (textos de aprendices), puede reflejar los sesgos de ese corpus.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base google/electra-large-discriminator, que se distribuye bajo Apache 2.0.
- Cero descargas y cero likes en el momento de la consulta: no hay validacion comunitaria ni soporte mas alla de la model card.
- El paquete de inferencia se instala directamente desde GitHub, no desde PyPI, lo que anade riesgo de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scianek/gec-electra-large
- Repositorio del paquete de inferencia: https://github.com/scianek/gec-tagger
- Modelo base: https://huggingface.co/google/electra-large-discriminator
