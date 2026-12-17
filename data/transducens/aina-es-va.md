# Transducens/aina-es-va

## Resumen

Aina es-va es un modelo de traduccion automatica neuronal espanol → valenciano desarrollado por el grupo Transducens de la Universitat d'Alacant. Se trata de un ajuste fino por autodestilacion del traductor `projecte-aina/aina-translator-es-ca` (arquitectura Transformer-XLarge, ~478 millones de parametros, familia M2M100) de Projecte Aina, reentrenado para producir directamente valenciano conforme al estandar de la Academia Valenciana de la Llengua (AVL), en lugar de catalan central.

El objetivo no es mejorar la calidad de la traduccion, sino la variedad linguistica: donde el modelo original escribe formas de catalan central (`aquest`, `seva`, `tenir`), este modelo escribe las formas valencianas equivalentes (`este`, `seua`, `tindre`). Segun la evaluacion del autor, obtiene puntuaciones equivalentes o ligeramente superiores a las del modelo original combinado con la herramienta AVLizador.

Es relevante porque ofrece una alternativa de un solo paso para traduccion espanol → valenciano en entornos donde se necesita la norma AVL, sin depender de un postprocesado basado en reglas y un modelo de lenguaje KenLM. El modelo se distribuye bajo licencia Apache 2.0 y cuenta con exportaciones a CTranslate2 (int8) y ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq (M2M100ForConditionalGeneration, Transformer-XLarge) |
| Parametros totales | 476.928.000 (~478 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con una frase por ejemplo; hasta 256 tokens nuevos en generacion) |
| Tipos de cuantizacion | fp32 (pesos originales), int8 (exportacion CTranslate2 en `ct2/`) |
| Idiomas soportados | espanol (es), valenciano/catalan (ca) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (`onnx/`), CTranslate2 (`ct2/`) |

## Arquitectura y entrenamiento

El modelo es un `M2M100ForConditionalGeneration` con `MarianTokenizer`: un unico modelo SentencePiece guardado como `source.spm` y `target.spm`, sin tokens de idioma. La arquitectura conserva las capas pre-norm, posiciones sinusoidales, activacion ReLU, embeddings compartidos y `</s>` como token de inicio del decodificador del modelo original. Los pesos fp32 del `model.bin` de CTranslate2 se copiaron sin cambios a esta arquitectura de Hugging Face; la conversion reproduce las log-probabilidades del original con una diferencia maxima de 4e-5 y la misma traduccion beam en 196 de 200 frases.

El ajuste fino se realizo por autodestilacion: para cada frase en espanol, el objetivo de entrenamiento es la traduccion del propio modelo original convertida a valenciano con AVLizador 2.0.1 (reglas mas un KenLM, `avlizador-kenlm-va`, para resolver homografos). El conjunto de datos consta de 3.340.442 frases en espanol, generadas por Qwen3-32B a partir de pares ingles-catalan del corpus paralelo CA-EN de Projecte Aina; aproximadamente la mitad contienen al menos una forma diferencial valenciano/catalan. Se hizo ajuste fino completo de todos los pesos excepto los embeddings de tokens (403 M de 477 M parametros), en fp32 con productos matriciales TF32, lotes de 512 frases, 2 epocas (13.050 pasos), tasa de aprendizaje 1e-4 con 500 pasos de warmup, constante y luego decaimiento lineal en el ultimo 20 %. La decodificacion configurada en `generation_config.json` es busqueda beam con 5 haces y hasta 256 tokens nuevos.

## Capacidades

- Traduccion de texto espanol → valenciano conforme a la norma AVL.
- Generacion seq2seq de una frase por ejemplo; requiere segmentar previamente textos largos.
- Produccion directa de formas valencianas (`este`, `seua`, `tindre`, `servix`, `que vinga`, `angles`) sin postprocesado.
- Inferencia en CPU rapida mediante la exportacion CTranslate2 con pesos int8.
- Ejecucion en navegador o entornos JavaScript mediante la exportacion ONNX para transformers.js.
- No dispone de soporte de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Traduccion de documentacion administrativa: el modelo traduce comunicados, formularios y normativa del espanol al valenciano con la norma AVL, adecuado para organismos publicos de la Comunitat Valenciana que exigen esa variedad.
- Localizacion de interfaces y sitios web: integrado en un pipeline de segmentacion por frases, permite generar cadenas en valenciano para aplicaciones y portales institucionales sin depender de un postprocesado AVLizador.
- Traduccion de contenido editorial y prensa: para medios que publican en valenciano, el modelo produce directamente la variedad correcta en articulos y notas de prensa, manteniendo la calidad del traductor original.
- Atencion al ciudadano multilingue: en sistemas de chat o correo que reciben consultas en espanol y deben responder en valenciano, el modelo sirve como componente de traduccion en un flujo de respuesta automatica.
- Generacion de subtitulos y transcripciones: traduccion de subtitulos en espanol a valenciano por frases, con la exportacion CTranslate2 int8 para procesamiento por lotes en CPU.
- Traduccion en el navegador: la exportacion ONNX permite ejecutar la traduccion en cliente con transformers.js, util para aplicaciones web que no pueden enviar texto a servidores externos.
- Creacion de corpus paralelos espanol-valenciano: el modelo puede generar datos sinteticos de entrenamiento o evaluacion para otros sistemas de traduccion o modelos de lenguaje en valenciano.

## Benchmarks y rendimiento

Evaluacion en FLORES+ devtest (1.012 frases, dominio general), con referencia humana en valenciano (`cat_Latn_vale1252`). GD es la proporcion de formas valencianas entre las formas que difieren entre valenciano y catalan (1 = siempre la valenciana).

| Sistema | chrF++ | BLEU | COMET-22 | COMET-Kiwi | GD |
|---|---|---|---|---|---|
| Aina es-ca (original) | 51,03 | 22,61 | 0,8594 | 0,8440 | 0,090 |
| original + AVLizador | 50,95 | 22,70 | 0,8557 | 0,8366 | 1,000 |
| este modelo | 50,95 | 22,69 | 0,8571 | 0,8373 | 0,999 |

La diferencia de chrF++ frente a original + AVLizador es 0,00 con intervalo de confianza del 95 % de [−0,11, +0,12] (bootstrap emparejado, 1.000 remuestreos). La referencia humana tiene un GD de 0,576 porque sigue los criterios de las universidades valencianas (`aquest`, `tenir`), tambien aceptados por la AVL.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,9 GB solo para pesos, mas memoria de activaciones y beam search; en la practica entorno a 3-4 GB.
- VRAM estimada con CTranslate2 int8: aproximadamente 0,5 GB de pesos, apto para CPU y GPUs modestas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp32; A100, H100 o RTX 4090 para alto throughput por lotes. Cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Despliegue: transformers (`AutoModelForSeq2SeqLM`), CTranslate2 (`ct2/`), ONNX Runtime y transformers.js (`onnx/`). No se documenta soporte de vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; la exportacion int8 de CTranslate2 esta pensada para inferencia rapida en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Transducens/aina-es-va | ~478 M | no disponible (una frase) | es → valenciano (norma AVL) | Apache 2.0 | Hugging Face, CTranslate2, ONNX |
| projecte-aina/aina-translator-es-ca | ~478 M | no disponible (una frase) | es → catalan central | no disponible en la informacion | Hugging Face (CTranslate2 fp32) |
| original + AVLizador 2.0.1 | ~478 M + KenLM | no disponible | es → catalan + postprocesado a valenciano | Apache 2.0 (modelo); AVLizador en GitHub | Requiere pipeline de dos componentes |

La comparativa se limita a estos sistemas porque la informacion proporcionada no incluye otros traductores espanol-valenciano. El modelo ofrece la misma calidad que original + AVLizador (diferencia de chrF++ de 0,00) con un unico componente y sin postprocesado.

## Limitaciones y advertencias

- Traduce una frase por ejemplo: los textos largos deben segmentarse previamente en frases; no se garantiza coherencia entre frases.
- Solo cubre la direccion espanol → valenciano; no traduce valenciano → espanol ni otros pares.
- El espanol de entrada es traduccion automatica de Qwen3-32B, no espanol humano, lo que puede introducir artefactos en dominios alejados del corpus CA-EN.
- Riesgo de alucinacion y errores de traduccion heredado del modelo base; no se han publicado evaluaciones de seguridad ni de sesgos.
- La referencia humana de FLORES+ tiene un GD de 0,576 porque sigue criterios universitarios (`aquest`, `tenir`); el modelo produce practicamente siempre la forma AVL, lo que puede no coincidir con el uso de algunos hablantes.
- Es un trabajo derivado de Transducens (Universitat d'Alacant), no una publicacion oficial de Projecte Aina ni del Barcelona Supercomputing Center.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del corpus CA-EN utilizados.
- No dispone de soporte de tool calling, agentes ni capacidades multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Transducens/aina-es-va
- Modelo base: https://huggingface.co/projecte-aina/aina-translator-es-ca
- AVLizador (GitHub): https://github.com/transducens/AVLizador
- Modelo KenLM de AVLizador: https://huggingface.co/Transducens/avlizador-kenlm-va
- Corpus paralelo CA-EN: https://huggingface.co/datasets/projecte-aina/CA-EN_Parallel_Corpus
- Qwen3-32B: https://huggingface.co/Qwen/Qwen3-32B-FP8
