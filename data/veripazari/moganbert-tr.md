# veripazari/MoganBERT-TR

## Resumen

MoganBERT-TR es un encoder de tipo ModernBERT desarrollado por moganai (y archivado en el Hub por VeriPazarí) orientado exclusivamente al turco. Cuenta con 149,4 millones de parametros, una ventana de contexto de 8.192 tokens y fue entrenado desde cero sobre 237,3 mil millones de tokens. Su tokenizer SentencePiece Unigram de 50.048 entradas esta disenado especificamente para el turco, un idioma con morfologia aglutinante que penaliza los tokenizers genericos.

Su rasgo diferencial frente a otros encoders turcos (como los basados en BERTurk) es el curriculum de preentrenamiento en dos fases: modelado de lenguaje causal (CLM) durante el primer 16,6 % del entrenamiento y modelado de lenguaje enmascarado (MLM) en el resto, con la transicion situada dentro de la fase estable de un schedule WSD. La fase de annealing extiende el contexto de 1.024 a 8.192 tokens, escala el theta de RoPE global a 160k y reduce la tasa de enmascaramiento al 10 %. El checkpoint publicado decae la porcion final a 1.024 tokens de contexto.

Es relevante porque ofrece una alternativa de codigo abierto (Apache 2.0) para tareas de comprension del lenguaje en turco con contexto largo, algo poco comun en encoders de este idioma, y forma parte de una familia que incluye variantes para embeddings y recuperacion multi-vector.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con atencion local/global alternada) |
| Parametros totales | 149.409.152 (149,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (checkpoint final decae a 1.024) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Turco (tr); corpus de entrenamiento ~73 % turco, ~17 % ingles, ~10 % codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas | 22 |
| Dimension oculta | 768 |
| Cabezas de atencion | 12 |
| Tokenizer | SentencePiece Unigram, 50.048 tokens |
| Tamano del repositorio | 0,6 GB |
| Pipeline | fill-mask |

## Arquitectura y entrenamiento

MoganBERT-TR sigue la arquitectura ModernBERT: 22 capas, dimension oculta de 768, 12 cabezas de atencion y un patron de atencion que alterna capas locales y globales. No emplea NSP (next sentence prediction), por lo que el token `[CLS]` no esta preentrenado y el autor recomienda usar `classifier_pooling="mean"` al hacer fine-tuning. El tokenizer es un SentencePiece Unigram de 50.048 entradas entrenado especificamente para turco.

El preentrenamiento se realizo sobre 4 GPU H100 y 237,3 mil millones de tokens. La primera fase (16,6 % del run) usa objective causal (CLM); la segunda usa MLM, con la transicion dentro de la fase estable de un schedule WSD (warmup-stable-decay). El annealing extiende el contexto de 1.024 a 8.192 tokens, aumenta el theta de RoPE global a 160k y baja la tasa de mascara al 10 %. El corpus se construyo a partir de FineWeb2, registros WARC de Common Crawl sin procesar y fuentes impresas e institucionales, filtrado con un clasificador de calidad fastText destilado de un BERT turco afinado.

## Capacidades

- Relleno de mascaras (fill-mask) y modelado de lenguaje enmascarado en turco.
- Representaciones contextuales de tokens y frases aptas para fine-tuning en tareas de clasificacion, NER, analisis de sentimiento y similares.
- Contexto largo de hasta 8.192 tokens, adecuado para documentos extensos y parrafos densos.
- Capacidad de modelado causal durante el preentrenamiento, aunque el checkpoint publicado esta orientado a MLM y fine-tuning.
- No dispone de tool calling, capacidades de agente, vision, audio ni modo de razonamiento.
- Multilingue limitado: entrenado mayoritariamente en turco, con presencia minoritaria de ingles y codigo.

## Casos de uso

- Clasificacion de texto turco en produccion: fine-tuning sobre el encoder para deteccion de spam, moderacion de comentarios o categorizacion de tickets de soporte, aprovechando su contexto de 8.192 tokens para documentos largos.
- Reconocimiento de entidades nombradas (NER) en turco: el tokenizer especifico para turco maneja mejor la morfologia aglutinante, lo que mejora la segmentacion de nombres propios y sufijos.
- Analisis de sentimiento y mineria de opiniones: fine-tuning sobre resenas de productos o redes sociales en turco, con pooling medio sobre la salida del encoder.
- Busqueda semantica y recuperacion: aunque el encoder en bruto es anisotropico y no sirve para similitud coseno directa, se recomienda usar las variantes MoganBERT-Embed o Mogan-ColBERT-TR de la misma familia para indexacion y reranking.
- Procesamiento de documentos legales o institucionales turcos: la ventana de 8.192 tokens permite procesar contratos o articulos largos sin truncamiento agresivo.
- Sistemas de pregunta-respuesta extractiva: fine-tuning sobre pares pregunta-respuesta en turco para extraccion de respuestas en contextos largos.
- Preprocesamiento en pipelines de IA generativa: uso como encoder de contexto para tareas de reranking o filtrado previo en arquitecturas RAG orientadas a turco.

## Benchmarks y rendimiento

El autor reporta evaluaciones en TrGLUE (8 tareas, 5 semillas oficiales, script oficial `run_trglue.py`) y TabiBench (28 conjuntos de datos, 8 categorias). Los resultados numericos se presentan unicamente como imagenes en la model card y no estan disponibles en texto en la informacion proporcionada. El autor advierte que TabiBench es de una sola semilla y que las diferencias inferiores a un punto no deben interpretarse como ordenamiento. Los numeros por tarea completos estan en el paper arXiv:2608.25768.

No se han publicado resultados de benchmarks numericos en texto en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB de pesos, mas activaciones; en fp16/bf16 alrededor de 0,3 GB.
- Cabe holgadamente en cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4090, etc.) y en GPUs de datacenter (A100, H100) para fine-tuning a mayor escala.
- El entrenamiento se realizo en 4x H100, pero la inferencia y el fine-tuning estandar no requieren ese hardware.
- Opciones de despliegue: transformers (pipeline `fill-mask`), vLLM no aplica para encoders, TEI (Text Embeddings Inference) para servir representaciones, ONNX Runtime para despliegue optimizado en CPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| MoganBERT-TR | 149,4 M | 8.192 | Turco | Apache 2.0 | ModernBERT, CLM→MLM |
| BERTurk (dbmdz) | ~110 M | 512 | Turco | MIT/Apache 2.0 (segun variante) | BERT clasico, contexto corto |
| MoganBERT-Embed | 149 M | 8.192 | Turco | Apache 2.0 | Variante para embeddings de un vector |
| Mogan-ColBERT-TR | 148,9 M | 8.192 | Turco | Apache 2.0 | Recuperacion multi-vector |

La ventaja principal de MoganBERT-TR frente a BERTurk es la ventana de contexto (8.192 frente a 512 tokens) y el tokenizer especifico para turco. Frente a sus propias variantes Embed y ColBERT, la diferencia es el proposito: el encoder base esta pensado para fine-tuning en tareas supervisadas, no para similitud coseno directa.

## Limitaciones y advertencias

- El encoder en bruto es anisotropico y no es adecuado para similitud coseno directa; para embeddings y recuperacion deben usarse MoganBERT-Embed o Mogan-ColBERT-TR.
- No usa NSP en el preentrenamiento, por lo que `[CLS]` no esta entrenado; hay que usar pooling medio en fine-tuning.
- El checkpoint publicado decae la porcion final del entrenamiento a 1.024 tokens de contexto, lo que puede afectar el rendimiento real en secuencias muy largas.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el corpus proviene en parte de Common Crawl, con los sesgos habituales de ese origen.
- Riesgo de alucinacion: no aplica directamente al ser un encoder, pero las representaciones pueden reflejar sesgos del corpus.
- Cobertura multilingue limitada: aunque el corpus incluye un 17 % de ingles, el modelo esta orientado al turco.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia.
- Los resultados de TabiBench son de una sola semilla; no deben usarse para ordenamientos finos.
- El modelo esta archivado por VeriPazarí desde el repositorio original de moganai; conviene verificar que la version archivada coincide con la original.

## Enlaces

- Repositorio en Hugging Face (archivado): https://huggingface.co/veripazari/MoganBERT-TR
- Repositorio original: https://huggingface.co/moganai/MoganBERT-TR
- Paper arXiv: https://huggingface.co/papers/2608.25768
- Blog de MoganAI: https://moganai.github.io/
- Coleccion de modelos MoganBERT: https://huggingface.co/collections/moganai/moganbert
- MoganBERT-Embed: https://huggingface.co/moganai/MoganBERT-Embed
- Mogan-ColBERT-TR: https://huggingface.co/moganai/Mogan-ColBERT-TR
- Plataforma VeriPazari: https://veripazari.com.tr
