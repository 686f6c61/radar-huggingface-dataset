# Transducens/opus-mt-es-va

## Resumen

Opus-mt-es-va es un modelo de traduccion automatica neuronal especializado en la traduccion de espanol a valenciano, desarrollado por el grupo Transducens de la Universitat d'Alacant. Se trata de un fine-tuning completo del modelo Marian Helsinki-NLP/opus-mt-es-ca, que originalmente produce catalan central, adaptado para generar formas propias del estandar de la Academia Valenciana de la Llengua (AVL): "este", "seua", "tindre", "servix", "que vinga" o "angles", frente a las formas centrales "aquest", "seva", "tenir", "serveix", "que vingui" o "angles".

El modelo resuelve un problema concreto y bien delimitado: la mayoria de sistemas de traduccion espanol-catalan no distinguen la variante valenciana, lo que obliga a posprocesar la salida con herramientas de conversion. Aqui la variante se incorpora directamente en los pesos mediante un fine-tuning sobre 14,4 millones de pares de frases con el lado valenciano generado automaticamente por AVLizador 2.0.1 y el lado espanol sintetizado por Qwen3-32B.

Con 70,8 millones de parametros, arquitectura Marian encoder-decoder y licencia Apache 2.0, es una opcion ligera y rapida para traduccion de una sola frase. Su relevancia practica esta en entornos donde se necesita salida valenciana consistente sin depender de un posprocesador externo, aunque las mejoras sobre el modelo base con AVLizador son moderadas en espanol independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | 70.799.106 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrenado con una frase por muestra) |
| Tipos de cuantizacion | int8 (exportacion CTranslate2 en carpeta `ct2/`); safetensors en fp32 |
| Idiomas soportados | es (espanol), ca (catalan, variante valenciana) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, CTranslate2 (int8) |

## Arquitectura y entrenamiento

El modelo es un Marian de tipo transformer encoder-decoder con aproximadamente 71 millones de parametros, la arquitectura clasica de la familia OPUS-MT. Se partio del checkpoint Helsinki-NLP/opus-mt-es-ca y se realizo un fine-tuning completo de todos los pesos excepto los embeddings de tokens y posicionales, lo que supone actualizar 44 de los 71 millones de parametros. El entrenamiento uso pesos en fp32 con productos matriciales en TF32, lotes de 512 pares de frases, 10 epocas (282.620 pasos) y una tasa de aprendizaje de 3e-4 con 1.000 pasos de warmup, fase constante y decaimiento lineal en las dos ultimas epocas. Se conservo el checkpoint con mejor chrF++ sobre 1.000 frases de validacion, evaluado cada 2.000 pasos (paso 280.000).

Los datos de entrenamiento son 14.469.922 pares espanol-valenciano construidos a partir del corpus paralelo AINA CA-EN (unos 15 millones de pares ingles-catalan), excluyendo los pares de validacion y test. El lado valenciano es automatico: el catalan de AINA se convirtio con AVLizador 2.0.1, que combina reglas y un modelo de lenguaje KenLM (avlizador-kenlm-va) para resolver homografos. El lado espanol es sintetico: Qwen3-32B en FP8 tradujo cada par desde su ingles y su catalan, siguiendo el catalan cuando ambos discrepan. Se eliminaron el 1,4 % de los pares marcados como malos por comprobaciones automaticas y aquellos en los que el catalan perdia cifras presentes en el ingles. La decodificacion configurada es busqueda por haces con 5 haces y hasta 256 tokens nuevos.

## Capacidades

- Traduccion de texto de espanol a valenciano, con salida ajustada al estandar de la AVL.
- Generacion de formas valencianas consistentes: "este", "seua", "tindre", "servix", "que vinga", "angles".
- Traduccion frase a frase, tal como se entreno; los textos largos deben segmentarse previamente.
- Inferencia rapida en CPU mediante la exportacion CTranslate2 int8 incluida en `ct2/`.
- Uso directo con `transformers` sin dependencias adicionales (no requiere `peft` ni librerias similares).
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento; es un modelo puramente de traduccion.

## Casos de uso

- Traduccion de documentacion administrativa: el modelo genera de forma consistente las formas valencianas exigidas en la Administracion valenciana, lo que evita el posprocesado manual con conversores de variante.
- Localizacion de webs institucionales: para ayuntamientos y organismos que publican en valenciano, se puede integrar en un pipeline que traduzca cada frase del espanol y mantenga la variante en todo el sitio.
- Atencion al ciudadano: traduccion en tiempo real de mensajes y formularios en espanol a valenciano en chats o buzones de soporte, con latencia baja gracias al tamano reducido del modelo.
- Generacion de subtitulos y transcripciones: al trabajar frase a frase encaja bien en flujos donde cada segmento se traduce de forma independiente, por ejemplo subtitulos SRT.
- Traduccion de contenidos editoriales y educativos: conversion de materiales didacticos o notas de prensa del espanol al valenciano con una salida estable en la variante AVL.
- Despliegue en CPU o entornos con recursos limitados: la exportacion CTranslate2 int8 permite servir traducciones en servidores sin GPU, util para herramientas internas o prototipos.
- Preprocesado para corpus: generacion de pares espanol-valenciano a escala para construir o ampliar datasets de entrenamiento y evaluacion.

## Benchmarks y rendimiento

Resultados publicados en la model card. GD es la proporcion de formas valencianas entre las formas que difieren entre valenciano y catalan (1 = siempre la valenciana). COMET-Kiwi no usa referencia.

FLORES+ devtest (1.012 frases, dominio general):

| Sistema | chrF++ | BLEU | COMET-22 | COMET-Kiwi | GD |
|---|---|---|---|---|---|
| OPUS-MT es-ca (base) | 50,40 | 21,80 | 0,8456 | 0,8274 | 0,100 |
| base + AVLizador | 50,33 | 21,89 | 0,8424 | 0,8203 | 0,997 |
| este modelo | 50,94 | 22,55 | 0,8503 | 0,8288 | 1,000 |

AINA devtest y ACAData test:

| Sistema | AINA chrF++ | AINA COMET-22 | AINA GD | ACAData chrF++ | ACAData COMET-22 | ACAData GD |
|---|---|---|---|---|---|---|
| OPUS-MT es-ca (base) | 81,82 | 0,8818 | 0,119 | 87,44 | 0,9163 | 0,079 |
| base + AVLizador | 86,21 | 0,8921 | 0,993 | 90,91 | 0,9200 | 0,996 |
| este modelo | 91,90 | 0,9188 | 0,990 | 91,05 | 0,9251 | 0,999 |

La propia model card advierte que el chrF++ elevado en AINA y ACAData se debe en parte a las fuentes (el espanol sintetico de AINA sigue el catalan y el catalan de ACAData es muy proximo a su espanol), no solo a la calidad del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (unos 0,3 GB de pesos) y alrededor de 0,1 GB en int8; cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3060, RTX 4090); tambien funciona en CPU.
- Cabe en GPU consumer sin problema, incluso en modelos de gama baja y en placas integradas.
- Opciones de despliegue: `transformers` (PyTorch), CTranslate2 mediante la carpeta `ct2/`, ONNX Runtime, y servidores compatibles con la API de Hugging Face endpoints. No se documentan integraciones especificas con vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no se publican cifras concretas; el autor indica que la exportacion int8 esta pensada para inferencia rapida en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Variante de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Transducens/opus-mt-es-va | 70,8 M | no disponible (frase a frase) | Valenciano AVL | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-es-ca | ~71 M | no disponible (frase a frase) | Catalan central | Apache 2.0 | Hugging Face |
| Base + AVLizador 2.0.1 | ~71 M + posprocesador | no disponible | Valenciano AVL | Apache 2.0 (modelo) + licencia de AVLizador | Hugging Face + GitHub |
| Modelos NLLB de mayor tamano (es-ca) | cientos de millones a miles de millones | hasta 512 tokens | Catalan, sin variante | CC-BY-NC (segun version) | Hugging Face |

Frente al modelo base con AVLizador, este modelo mejora +0,6 chrF++ y +0,008 COMET-22 en FLORES+ y +0,1 chrF++ y +0,005 COMET-22 en ACAData, segun la propia model card. No se dispone de comparaciones publicadas con modelos NLLB o con sistemas comerciales en la informacion proporcionada.

## Limitaciones y advertencias

- En espanol independiente mejora poco al modelo base con AVLizador: +0,6 chrF++ y +0,008 COMET-22 en FLORES+, y +0,1 chrF++ y +0,005 COMET-22 en ACAData.
- La referencia humana de FLORES+ tiene un GD de solo 0,576 porque sigue los criterios de las universidades valencianas ("aquest", "tenir"), tambien aceptados por la AVL; el modelo fuerza sistematicamente las formas AVL y puede discrepar de textos que usan esos criterios alternativos.
- Traduce una sola frase por muestra; los textos largos deben segmentarse antes, lo que puede perder cohesion entre frases.
- El lado valenciano del entrenamiento es automatico (AVLizador) y el espanol es sintetico (Qwen3-32B), por lo que los errores de esas herramientas pueden haberse propagado a los pesos.
- Riesgo de alucinacion y de omision de cifras o entidades, especialmente en frases largas o con contenido numerico, herencia de la arquitectura Marian y del filtrado aplicado en entrenamiento.
- Solo cubre la direccion espanol a valenciano; no traduce valenciano a espanol ni otros pares.
- Cualquier test construido a partir del corpus AINA CA-EN probablemente solapa con los datos de entrenamiento, lo que invalida evaluaciones no independientes.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Helsinki-NLP/opus-mt-es-ca conviene revisar las condiciones del modelo base y de los datos AINA.
- No se documentan sesgos especificos; al ser un modelo de traduccion, puede reflejar sesgos presentes en el corpus AINA y en las traducciones sinteticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Transducens/opus-mt-es-va
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-es-ca
- Dataset AINA CA-EN Parallel Corpus: https://huggingface.co/datasets/projecte-aina/CA-EN_Parallel_Corpus
- AVLizador (repositorio): https://github.com/transducens/AVLizador
- Modelo de lenguaje AVLizador KenLM: https://huggingface.co/Transducens/avlizador-kenlm-va
- Dataset ACAData: https://huggingface.co/datasets/BSC-LT/ACAData
