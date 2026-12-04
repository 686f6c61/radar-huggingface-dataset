# veripazari/bert-offensive-lang-detection-tr

## Resumen

El modelo `veripazari/bert-offensive-lang-detection-tr` es un clasificador de texto en turco disenado para detectar lenguaje ofensivo o insultante. Se trata de un fine-tuning del modelo base `dbmdz/bert-base-turkish-128k-uncased` sobre el conjunto de datos OffensEval 2020 en turco (`offenseval2020_tr`), compuesto por 31.756 tuits etiquetados. El autor original es TURKCELL y esta version ha sido archivada y documentada en turco por la plataforma VeriPazari.

La arquitectura es un transformer BERT encoder-only con una cabeza de clasificacion de secuencias de dos clases (no ofensivo / ofensivo). Con 184.346.882 parametros totales, es un modelo compacto que puede ejecutarse en CPU o GPU de gama baja, lo que lo hace adecuado para moderacion de contenido en tiempo real.

Es relevante porque cubre una tarea concreta y de alto valor practico (moderacion de comentarios en turco) donde los modelos multilingues genericos suelen rendir peor que un fine-tuning especifico. Su licencia MIT permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder-only) con cabeza de clasificacion de secuencias |
| Parametros totales | 184.346.882 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (estandar BERT); en el ejemplo de uso se trunca a 256 |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; cuantizacion a int8/fp16 posible via herramientas externas) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `dbmdz/bert-base-turkish-128k-uncased`, un BERT base con vocabulario turco de 128.000 tokens, y se somete a fine-tuning supervisado para clasificacion binaria sobre el dataset `offenseval2020_tr`. El conjunto de entrenamiento contiene 25.625 ejemplos no ofensivos y 6.131 ofensivos (desbalance aproximado 4:1), mientras que el conjunto de test contiene 2.812 no ofensivos y 716 ofensivos.

El preprocesamiento es un componente critico del pipeline y esta documentado en la model card: conversion de caracteres acentuados, minusculas con reglas turcas (I -> ı, İ -> i), eliminacion de menciones `@user`, hashtags, URLs, puntuacion y emojis, y deasciification (conversion de ASCII a caracteres turcos). Segun el autor, eliminar numeros o conservar hashtags no tuvo impacto en el rendimiento. No se menciona uso de RLHF ni DPO; es un fine-tuning supervisado clasico con funcion de perdida de entropia cruzada.

## Capacidades

- Clasificacion binaria de texto turco en dos categorias: ofensivo (1) y no ofensivo (0).
- Deteccion de insultos y lenguaje ofensivo en publicaciones cortas tipo tuit o comentario.
- Procesamiento de texto con pipeline de normalizacion especifico para turco (deasciification, minusculas turcas, limpieza de ruido).
- Inferencia rapida en CPU y GPU gracias a su tamano reducido (184 M de parametros).
- Integracion directa con la libreria `transformers` mediante `AutoModelForSequenceClassification`.
- No soporta tool calling, agentes, generacion de texto, vision ni audio; es exclusivamente un clasificador.

## Casos de uso

- Moderacion de comentarios en plataformas turcas: el modelo clasifica cada comentario como ofensivo o no ofensivo antes de publicarse, con una ventana de 512 tokens suficiente para comentarios y tuits. Su baja latencia permite filtrar en tiempo real.
- Filtrado de resenas en e-commerce: integrado en el backend, se aplica a resenas de producto en turco para ocultar automaticamente las que contienen insultos, reduciendo la carga de moderacion manual.
- Monitorizacion de redes sociales: procesamiento por lotes de tuits capturados mediante APIs para detectar campanas de acoso o discurso ofensivo, aprovechando el preprocesamiento especifico para texto de Twitter (menciones, hashtags, URLs, emojis).
- Pre-moderacion en foros y comunidades: clasificacion previa a la publicacion que envia a revision humana solo los casos positivos, optimizando el trabajo de los moderadores.
- Investigacion en NLP social: uso como baseline o componente en estudios sobre incivilidad en turco, con la ventaja de que el pipeline de limpieza esta documentado y es reproducible.
- Enrutamiento de quejas en atencion al cliente: clasificar mensajes entrantes para derivar los que contienen lenguaje ofensivo a un flujo de gestion distinto, protegiendo a los agentes.
- Sistemas de alerta temprana en comunidades online: combinado con un clasificador de toxicidad mas amplio, actua como primera capa de deteccion en entornos donde el turco es el idioma principal.

## Benchmarks y rendimiento

La model card menciona que se calcularon accuracy, F1, precision y recall sobre el conjunto de test, pero la tabla de resultados aparece truncada en la informacion disponible. No se han podido extraer los valores numericos.

No se han publicado resultados de benchmarks completos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en fp32 (184 M de parametros x 4 bytes); unos 0,35 GB en fp16 y menos de 0,2 GB en int8.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4090 o incluso una GTX 1650 pueden ejecutar el modelo con holgura. Tambien funciona en CPU.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU; el cuello de botella es la CPU, no la memoria.
- Opciones de despliegue: `transformers` (PyTorch), ONNX Runtime, TorchScript, y potencialmente llama.cpp no aplica (no es un modelo generativo). Para serving se puede usar FastAPI, TorchServe o un contenedor ligero.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos en GPU y decenas de milisegundos en CPU para lotes pequenos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Tarea |
|---|---|---|---|---|---|
| veripazari/bert-offensive-lang-detection-tr | 184 M | 512 | Turco | MIT | Deteccion de lenguaje ofensivo |
| TURKCELL/bert-offensive-lang-detection-tr (original) | 184 M | 512 | Turco | MIT | Deteccion de lenguaje ofensivo |
| dbmdz/bert-base-turkish-128k-uncased (base) | ~110 M | 512 | Turco | MIT | Modelo base, sin fine-tuning para esta tarea |
| Modelos multilingues de toxicidad (p. ej. variantes de XLM-R) | 270 M - 560 M | 512 | Multilingue | variable | Deteccion de toxicidad generica |

La alternativa mas directa es el modelo original de TURKCELL, del que esta version es una copia archivada con documentacion en turco. Frente a un modelo multilingue generico, este fine-tuning especifico para turco deberia rendir mejor en texto turco coloquial de redes sociales, aunque no se dispone de numeros comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con tuits turcos de OffensEval 2020; puede no generalizar bien a otros registros (texto formal, literatura, mensajes muy largos) ni a jerga reciente posterior a 2020.
- Desbalance de clases en entrenamiento (aproximadamente 4:1 hacia no ofensivo), lo que puede favorecer la clase mayoritaria y reducir el recall sobre casos ofensivos sutiles.
- El pipeline de preprocesamiento es obligatorio: usar el modelo sin la limpieza documentada (deasciification, minusculas turcas, eliminacion de URLs y emojis) degradara las predicciones.
- Riesgo de falsos positivos en contextos donde palabras ofensivas se usan de forma no dirigida (citas, ironia, recuperacion de discurso ajeno).
- Riesgo de falsos negativos ante insultos implicitos, sarcasmo o codigos linguisticos que no aparecian en el dataset de entrenamiento.
- Solo soporta turco; no debe usarse con texto en otros idiomas.
- El modelo clasifica ofensividad binaria; no distingue entre tipos de ofensa (insulto dirigido, amenaza, discurso de odio) ni identifica el objetivo.
- Licencia MIT: permite uso comercial, modificacion y redistribucion, pero se recomienda citar al autor original (TURKCELL) y revisar que el dataset de origen (OffensEval 2020) no imponga restricciones adicionales.
- La model card original esta en turco y parte de la tabla de evaluacion aparece truncada; conviene validar el rendimiento en el dominio concreto de despliegue antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veripazari/bert-offensive-lang-detection-tr
- Modelo original de TURKCELL: https://huggingface.co/TURKCELL/bert-offensive-lang-detection-tr
- Modelo base: https://huggingface.co/dbmdz/bert-base-turkish-128k-uncased
- Dataset OffensEval 2020 turco: https://huggingface.co/datasets/offenseval2020_tr
- Plataforma VeriPazari: https://veripazari.com.tr
- Libreria de deasciification turca: https://github.com/emres/turkish-deasciifier
