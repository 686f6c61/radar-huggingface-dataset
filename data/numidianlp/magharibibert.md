# NumidiaNLP/MagharibiBERT

## Resumen

MagharibiBERT es un modelo de lenguaje basado en arquitectura BERT desarrollado por NumidiaNLP, un grupo de investigacion vinculado a la Universidad Ferhat Abbas Setif 1 (Argelia). Se trata de un ajuste continuado (continued pretraining) del modelo MARBERT de UBC-NLP, especializado en arabe magrebi, es decir, las variedades dialectales y la comunicacion digital de Argelia, Marruecos, Tuneza y Libia, incluyendo texto en escritura arabe, arabizi (arabe transliterado con caracteres latinos) y code-switching arabe-frances/ingles.

El modelo resuelve el problema de la baja representacion del arabe magrebi en los modelos de lenguaje genericos, que suelen estar dominados por el arabe estandar moderno (MSA) y el arabe del Golfo. Con 162.942.880 parametros, 12 capas, tamano oculto de 768 y un vocabulario de 100.000 tokens, MagharibiBERT se entrena con objetivo de masked language modeling (MLM) sobre un corpus de 17 fuentes que suman 27,3 millones de segmentos. Su ventana de contexto maxima es de 512 tokens.

Es relevante ahora porque cubre una laguna importante en el procesamiento del lenguaje natural para el Magreb, una region con alta heterogeneidad ortografica y presencia masiva de code-switching en redes sociales. El modelo esta publicado en una revista indexada en Scopus (IJCA, 2026) y se distribuye junto con su corpus de preentrenamiento, lo que facilita la reproducibilidad y la investigacion en variedades linguisticas poco representadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) |
| Parametros totales | 162.942.880 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (maximo de position embeddings) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | arabe (ar), con foco en arabe magrebi, arabizi y code-switching arabe-frances/ingles |
| Licencia | no disponible |
| Formato de pesos | safetensors (compatible con transformers/PyTorch) |

Otros datos: 12 capas transformer, hidden size 768, 12 cabezas de atencion, vocabulario de 100.000 tokens, tamano del repositorio 0,7 GB, modelo base UBC-NLP/MARBERT, pipeline fill-mask.

## Arquitectura y entrenamiento

MagharibiBERT es un transformer encoder de tipo BERT con 12 capas, 768 dimensiones ocultas y 12 cabezas de atencion, inicializado desde los pesos de UBC-NLP/MARBERT y sometido a un preentrenamiento continuado regional con objetivo de masked language modeling. El entrenamiento se realizo sobre una mezcla curada de 17 corpus que cubren Argelia, Tuneza, Marruecos, Libia y fuentes magrebies transversales, con cobertura explicita de escritura arabe, arabizi y texto con code-switching.

La configuracion de entrenamiento documentada es la siguiente: longitud de secuencia MLM de 128 tokens, 120.000 pasos de optimizador, batch efectivo de 48, learning rate de 2e-5, 6.000 pasos de warmup, weight decay de 0,01, precision BF16 y semilla aleatoria 42. No se documenta el uso de RLHF ni DPO, algo coherente con un modelo encoder-only de tipo MLM. La innovacion principal no es arquitectonica, sino de datos: la adaptacion regional a un dominio linguistico con alta variacion ortografica y mezcla de lenguas, junto con la publicacion del corpus de preentrenamiento asociado.

## Capacidades

- Modelado de lenguaje enmascarado (fill-mask): predice tokens ocultos en una secuencia, util para completar frases y como base para tareas de comprension.
- Representaciones contextuales para clasificacion de texto: al ser un encoder, produce embeddings utiles para sentimiento, deteccion de odio y clasificacion de redes sociales.
- Procesamiento de arabe magrebi en escritura arabe, incluyendo variantes ortograficas dialectales.
- Procesamiento de arabizi (arabe escrito con caracteres latinos y digitos como 3, 7, 9).
- Procesamiento de texto con code-switching arabe-frances e arabe-ingles.
- Identificacion de dialecto y variedad regional dentro del Magreb.
- No dispone de generacion de texto autoregresiva, tool calling, function calling, capacidades de agente ni vision. Es un modelo encoder-only orientado a comprension y representacion.
- Capacidades multilingues limitadas al arabe y a la mezcla de lenguas presente en el corpus; no se documenta soporte funcional de otros idiomas.

## Casos de uso

- Deteccion de discurso de odio y lenguaje ofensivo en redes sociales del Magreb: el modelo puede usarse como encoder para clasificacion de comentarios en darija, arabizi y texto mixto arabe-frances, un escenario donde los modelos entrenados solo con MSA rinden peor por la variacion ortografica.
- Analisis de sentimiento en resenas y publicaciones de plataformas norteafricanas: se afina con una cabeza de clasificacion sobre las representaciones del encoder para etiquetar opinion en texto dialectal y code-switched.
- Identificacion de dialecto y variedad regional: util para enrutar contenido hacia modulos especializados o para estudios sociolinguisticos que distingan entre variedades argelina, marroqui, tunecina y libia.
- Normalizacion y preprocesamiento de arabizi: el modelo puede emplearse para tareas auxiliares de transliteracion o para construir representaciones robustas antes de pipelines de analisis posteriores.
- Moderacion de contenido en foros y plataformas de paises del Magreb: clasificacion de toxicidad y spam sobre texto informal con ventana de 512 tokens, suficiente para publicaciones y comentarios tipicos de redes sociales.
- Investigacion linguistica y construccion de recursos: generacion de representaciones para clustering de variedades, analisis de variacion ortografica y anotacion asistida de corpus magrebies.
- Base para fine-tuning en tareas downstream de NLP arabe: al partir de MARBERT y adaptarse regionalmente, sirve como punto de partida para clasificacion de temas, NER o deteccion de emociones en dominios magrebies.

## Benchmarks y rendimiento

Evaluacion intrinseca sobre el conjunto de test MLM fijo usado durante el desarrollo:

| Metrica | MagharibiBERT |
|---|---|
| Perdida MLM | 2,8099 |
| Perplejidad | 16,6080 |
| Precision en tokens enmascarados | 52,42% |

La model card indica que la evaluacion downstream frente a MARBERT y otros modelos de lengua arabe se esta realizando por separado y no se han publicado resultados comparativos en la informacion disponible. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, aproximadamente 0,65 GB para los pesos (162,9 M de parametros); en FP16/BF16, alrededor de 0,33 GB. Con overhead de activaciones y tokenizer, un entorno de 1-2 GB de VRAM es suficiente para inferencia en batches pequenos.
- GPU recomendadas: cualquier GPU moderna es valida; una RTX 3060, RTX 4060 o superior cubre el modelo con holgura. Para entrenamiento o fine-tuning con batches mayores, se recomienda RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU de consumo con al menos 2 GB de VRAM; incluso puede ejecutarse en CPU para inferencia puntual.
- Opciones de despliegue: transformers (pipeline fill-mask o AutoModelForMaskedLM), y en general cualquier runtime compatible con safetensors y PyTorch. No se documentan variantes GGUF para llama.cpp/Ollama ni soporte verificado en vLLM o TGI, aunque al ser un encoder BERT estandar es probable que funcione en servidores de inferencia compatibles con transformers.
- Latencia y throughput estimados: no disponible. Por el tamano del modelo, se espera latencia de milisegundos por secuencia en GPU moderna, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| MagharibiBERT | 162,9 M | 512 | Arabe magrebi, arabizi, code-switching | no disponible | Ajuste regional de MARBERT sobre 27,3 M de segmentos |
| UBC-NLP/MARBERT | 162,9 M (aproximado, misma familia BERT) | 512 | Arabe (MSA y dialectal) | no disponible en la informacion proporcionada | Modelo base; cobertura dialectal general, sin adaptacion regional especifica |
| CAMeLBERT | ~110-160 M segun variante | 512 | Arabe (MSA, dialectal, mixto) | no disponible en la informacion proporcionada | Familia de BERT arabes con variantes por dominio |
| AraBERT | ~110-136 M segun version | 512 | Arabe (MSA principalmente) | no disponible en la informacion proporcionada | Enfocado en arabe estandar moderno, menor cobertura dialectal |

La comparacion cuantitativa de rendimiento downstream entre estos modelos no esta disponible en la informacion proporcionada. Los datos de parametros y contexto de los modelos alternativos son aproximados y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Heterogeneidad linguistica: el arabe magrebi varia enormemente entre paises, regiones, plataformas y comunidades; el rendimiento puede degradarse en variedades o dominios poco representados en el corpus.
- El modelo no representa por igual a todos los hablantes ni a todas las lenguas del norte de Africa; no debe interpretarse como un modelo de cobertura regional completa.
- Riesgo de alucinacion: aunque es un encoder y no genera texto libre, las predicciones fill-mask pueden ser plausibles pero incorrectas, especialmente en contextos ambiguos o con ortografia no vista.
- Sesgos: al entrenarse con texto de redes sociales, puede absorber sesgos de genero, regionales, politicos y de otro tipo presentes en el corpus; no se documentan analisis de sesgo.
- Limitacion de contexto: 512 tokens maximos, insuficiente para documentos largos sin truncado o segmentacion.
- Licencia no disponible: no se especifican terminos de uso comercial; es imprescindible contactar con los autores antes de un despliegue en produccion.
- No es un modelo generativo: no soporta chat, tool calling ni razonamiento multi-paso; su uso esta acotado a comprension, clasificacion y representacion.
- Evaluacion downstream pendiente: los resultados comparativos frente a MARBERT y otros modelos arabes no estaban publicados en la informacion disponible, lo que limita la validacion objetiva de su ventaja regional.
- Fecha de publicacion futura: la model card referencia una publicacion de diciembre de 2026; conviene verificar la vigencia y el estado de revision del articulo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NumidiaNLP/MagharibiBERT
- Corpus de preentrenamiento: https://huggingface.co/datasets/NumidiaNLP/Magharibi-Pretraining-Corpus
- Modelo base MARBERT: https://huggingface.co/UBC-NLP/MARBERT
- Articulo publicado (PDF): https://isca-hq.org/Documents/Journal/Archive/2026/2026volume3304/Paper5.pdf
- Pagina del numero de la revista: https://isca-hq.org/isca.php?p=2026volume3304
- Organizacion NumidiaNLP: https://huggingface.co/NumidiaNLP
