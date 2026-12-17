# Transducens/aina-en-va

## Resumen

Aina en-va es un modelo de traduccion automatica ingles-valenciano desarrollado por el grupo Transducens de la Universitat d'Alacant. Se trata de un fine-tuning por autodestilacion del traductor ingles-catalan del Projecte Aina (`projecte-aina/aina-translator-en-ca`), un Transformer-XLarge de arquitectura M2M100 con aproximadamente 470 millones de parametros, adaptado para escribir directamente en valenciano segun el estandar de la Academia Valenciana de la Llengua (AVL).

El objetivo no es mejorar la calidad de la traduccion, sino la variedad linguistica: el modelo original escribe catalan central (`aquest`, `seva`, `tenir`) y este modelo escribe valenciano (`este`, `seua`, `tindre`) de forma nativa, sin necesidad de postprocesar la salida con herramientas externas como AVLizador. La relevancia practica radica en que permite obtener traducciones en valenciano normativo en un unico paso de inferencia, con una calidad estadisticamente equivalente a la del modelo original combinado con AVLizador.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en safetensors, exportaciones a CTranslate2 y ONNX, y un total de 468.719.616 parametros. Es una obra derivada no oficial del Projecte Aina ni del Barcelona Supercomputing Center.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq M2M100 (`M2M100ForConditionalGeneration`), pre-norm, posiciones sinusoidales, activacion ReLU, embeddings compartidos |
| Parametros totales | 468.719.616 (~470 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenado oracion a oracion; `generation_config.json` limita a 256 tokens nuevos) |
| Tipos de cuantizacion | int8 en la exportacion CTranslate2 (`ct2/`); fp32 en los pesos originales |
| Idiomas soportados | Ingles (en) y catalan/valenciano (ca) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), CTranslate2 (`model.bin`), ONNX (`onnx/`) |

## Arquitectura y entrenamiento

El modelo es un `M2M100ForConditionalGeneration` con tokenizador Marian y un unico modelo SentencePiece guardado como `source.spm` y `target.spm`, sin tokens de idioma. Los pesos fp32 del modelo original (publicado solo como `model.bin` de CTranslate2) se copiaron sin cambios a la arquitectura M2M100 equivalente de Hugging Face; el modelo convertido reproduce las log-probabilidades del original con una diferencia maxima de 6e-5.

El fine-tuning se realizo por autodistilacion: para cada oracion en ingles, el objetivo de entrenamiento es la propia traduccion del modelo original convertida a valenciano con AVLizador 2.0.1 (reglas mas un modelo de lenguaje KenLM, `avlizador-kenlm-va`, para resolver homografos). Se entrenaron todos los pesos excepto los embeddings del tokenizador (403 M de 469 M parametros), en fp32 con productos matriciales TF32, lotes de 512 oraciones, 2 epocas (13.254 pasos), learning rate 1e-4 con 500 pasos de warmup, constante y decaimiento lineal en el ultimo 20 %. Los datos fueron 3.392.751 oraciones en ingles del corpus paralelo AINA CA-EN; aproximadamente la mitad contienen al menos una forma que difiere entre valenciano y catalan. La proporcion de formas valencianas en validacion ya era de 0,99 en el paso 2.000.

## Capacidades

- Traduccion automatica de texto de ingles a valenciano normativo AVL.
- Generacion de texto seq2seq con decodificacion beam search (5 haces, hasta 256 tokens nuevos por defecto).
- Traduccion oracion a oracion; no esta disenado para documentos completos sin segmentacion previa.
- Inferencia rapida en CPU mediante la exportacion CTranslate2 con pesos int8.
- Ejecucion en navegador o entornos JavaScript via la exportacion ONNX para transformers.js.
- No dispone de tool calling, modo de razonamiento, vision, audio ni capacidades de agente.

## Casos de uso

- Traduccion de documentacion administrativa al valenciano: el modelo genera directamente formas AVL (`este`, `seua`, `tindre`) sin postprocesado, lo que simplifica pipelines de publicacion de contenidos institucionales en la Comunidad Valenciana.
- Localizacion de interfaces y sitios web: al traducir oracion a oracion, se puede integrar en un pipeline que segmente cadenas de texto y traduzca cada una, manteniendo la variedad valenciana de forma consistente.
- Generacion de subtitulos y transcripciones: la ventana de 256 tokens nuevos y el procesamiento por oraciones encajan con la traduccion de lineas de subtitulo individuales.
- Traduccion de contenidos educativos y editoriales: util para editoriales o centros educativos que necesitan material en valenciano normativo a partir de fuentes en ingles.
- Inferencia en CPU en entornos sin GPU: la exportacion CTranslate2 int8 permite desplegar el traductor en servidores modestos o incluso en equipos de escritorio con latencia aceptable.
- Traduccion en el navegador: la exportacion ONNX con transformers.js habilita traduccion local en aplicaciones web sin enviar texto a servidores externos.
- Procesamiento por lotes de corpus: con 470 M de parametros y beam search de 5 haces, se pueden traducir grandes volumenes de oraciones en GPU de gama media.

## Benchmarks y rendimiento

Evaluacion comparativa sobre FLORES+ devtest (1.012 oraciones, dominio general, referencia humana en valenciano `cat_Latn_vale1252`). GD es la proporcion de formas valencianas entre las formas que difieren entre valenciano y catalan (1 = siempre la forma valenciana). COMET-Kiwi no requiere referencia.

| Sistema | chrF++ | BLEU | COMET-22 | COMET-Kiwi | GD |
|---|---|---|---|---|---|
| Aina en-ca (original) | 65,28 | 42,68 | 0,8747 | 0,8530 | 0,108 |
| Original + AVLizador | 64,98 | 42,56 | 0,8709 | 0,8489 | 0,994 |
| Este modelo | 64,89 | 42,66 | 0,8722 | 0,8500 | 0,997 |

Segun la model card, las diferencias frente a original + AVLizador no son estadisticamente significativas en FLORES+ ni en el test de Transducens. En ACAData el modelo es 0,2 chrF++ inferior y en el devtest de AINA 1,6 inferior. La referencia humana tiene un GD de solo 0,576 porque sigue criterios universitarios (`aquest`, `tenir`) que la AVL tambien acepta.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,9 GB en fp32 (468 M parametros x 4 bytes) mas memoria de activaciones y cache de beam search; alrededor de 0,5 GB con pesos int8 en CTranslate2.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp32; RTX 3060, RTX 4090, A100 o H100 ofrecen margen sobrado y mayor throughput en lotes grandes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1660, RTX 3050 en adelante) e incluso en CPU mediante CTranslate2 int8.
- Opciones de despliegue: transformers (`AutoModelForSeq2SeqLM`), CTranslate2 (`ct2/`), ONNX Runtime / transformers.js (`onnx/`), y servidores compatibles con la API de transformers.
- Latencia y throughput: no se han publicado cifras concretas de latencia o throughput en la informacion disponible; la decodificacion por defecto es beam search con 5 haces.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Transducens/aina-en-va | ~470 M | No disponible (oracion a oracion) | Traduccion en-va con variedad AVL nativa | Apache 2.0 | Hugging Face (safetensors, CTranslate2, ONNX) |
| projecte-aina/aina-translator-en-ca | ~470 M | No disponible (oracion a oracion) | Traduccion en-ca en catalan central | No disponible en la informacion | Hugging Face (solo CTranslate2 `model.bin`) |
| Aina en-ca + AVLizador 2.0.1 | ~470 M + KenLM | No disponible | Traduccion en-ca con postprocesado a valenciano | Apache 2.0 (modelo) | Pipeline de dos componentes |

La ventaja diferencial de `aina-en-va` frente a la combinacion original + AVLizador es que elimina la dependencia del postprocesado y obtiene un GD de 0,997 frente a 0,994, con metricas de calidad equivalentes.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un fine-tuning del traductor del Projecte Aina, hereda los sesgos de los datos del corpus AINA CA-EN.
- Riesgo de alucinacion: como todo modelo seq2seq de traduccion, puede producir traducciones fluidas pero incorrectas en oraciones ambiguas o fuera de dominio; no se han publicado tasas de error especificas.
- Limitaciones de contexto e idioma: traduce solo de ingles a valenciano, oracion a oracion; los textos largos deben segmentarse previamente. El limite de 256 tokens nuevos por defecto puede truncar oraciones muy largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; sin embargo, es una obra derivada no oficial del Projecte Aina ni del BSC, lo que conviene tener en cuenta en contextos institucionales.
- Caveat para produccion: la referencia humana de FLORES+ tiene un GD de 0,576 porque sigue criterios universitarios que la AVL tambien acepta; si el destino editorial exige esas formas (`aquest`, `tenir`), este modelo no las producira.
- El modelo se publico como checkpoint del ultimo paso de entrenamiento; la proporcion de formas valencianas ya saturaba en el paso 2.000, por lo que el resto del entrenamiento no cambio las metricas de forma medible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Transducens/aina-en-va
- Modelo base: https://huggingface.co/projecte-aina/aina-translator-en-ca
- Dataset de entrenamiento: https://huggingface.co/datasets/projecte-aina/CA-EN_Parallel_Corpus
- AVLizador (repositorio): https://github.com/transducens/AVLizador
- Modelo KenLM de AVLizador: https://huggingface.co/Transducens/avlizador-kenlm-va
