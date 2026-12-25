# RakshithFury/Anuvaad-e2b

## Resumen

Anuvaad E2B es un modelo de traduccion automatica de ingles a lenguas indicas derivado de google/gemma-4-E2B-it. Lo publica el usuario RakshithFury en Hugging Face y se obtiene mediante un ajuste fino con LoRA sobre el backbone de texto del modelo base, usando pares de frases seleccionados del corpus BPCC de AI4Bharat. El resultado es un modelo completo de solo texto (no un adaptador) con pesos en BF16 de aproximadamente 8,62 GiB.

La relevancia del lanzamiento esta en que cubre 22 lenguas indicas y sus alfabetos asociados (bengali, devanagari, gumukhi, ol chiki, arabe) con un unico checkpoint conversacional, sin necesidad de cargar el modelo base original. Durante la conversion se eliminaron las torres de vision y audio del Gemma original, de modo que el modelo acepta unicamente texto.

El registro tiene 0 descargas y 0 likes en el momento de la consulta, y el checkpoint publicado es el resultado de una etapa extendida hasta el paso 43.000. Los datos disponibles describen la evaluacion solo en seis lenguas, y no se ha evaluado la direccion inversa (indico a ingles).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de solo texto (gemma4_text), derivada de google/gemma-4-E2B-it; sin torres de vision ni audio |
| Parametros totales | No disponible (el identificador E2B sugiere escala de 2B, pero la cifra no se confirma en la informacion disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible; la longitud de secuencia de entrenamiento fue de 1.024 tokens y el ejemplo limita la generacion a 1.024 tokens |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en BF16) |
| Idiomas soportados | Ingles y 22 lenguas indicas: asames, bengali, bodo, dogri, gujarati, hindi, kannada, cachemira, konkani, maithili, malayalam, meitei (manipuri), marathi, nepali, odia, punjabi, sanscrito, santali, sindhi, tamil, telugu, urdu |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, aproximadamente 8,62 GiB sin tokenizer ni otros archivos) |

## Arquitectura y entrenamiento

El modelo parte de la revision fijada 4adf15748de9e1a0097b6274cee9c15836c41c37 de google/gemma-4-E2B-it. Se aplico un unico adaptador LoRA en BF16 sobre el backbone de texto, con rango 16, alpha 32 y dropout 0, dirigido a las proyecciones q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. El entrenamiento uso Surogate con AdamW de 8 bits, learning rate inicial 2e-4 con schedule lineal y 15% de warmup, weight decay 0 y clipping de gradiente 1.0. El batch efectivo fue de 8 en una sola GPU, con longitud de 1.024 tokens, sin empaquetado de muestras y una epoca por seleccion configurada, seed 1234.

La primera ejecucion en una Modal H200 se detuvo en el paso 22.500 con checkpoint guardado; una continuacion en una H100 reanudo adaptador y optimizador con un learning rate reescalado para conservar aproximadamente 4,278075e-5 en el paso 22.500 y se detuvo en el paso 43.000. Cada ejecucion partio de una seleccion de 220.000 pares equilibrada entre las 22 lenguas; el primer checkpoint representa unos 180.000 ejemplos y la continuacion anade unos 164.000, aproximadamente 344.000 presentaciones de ejemplo. Posteriormente el adaptador se fusiono en FP32 sobre el modelo fijado, se eliminaron las torres de modalidad y el resultado se convirtio a BF16. El entrenamiento se hizo sin dividir ni truncar de forma intencionada los ejemplos, verificando que los ejemplos renderizados respetasen el limite de 1.024 tokens, y la evaluacion durante el entrenamiento estuvo desactivada.

## Capacidades

- Traduccion automatica de ingles a 22 lenguas indicas, con alfabetos bengali, devanagari, gumukhi, ol chiki y arabe segun la lengua.
- Generacion de texto conversacional en formato de chat, con plantilla de chat y soporte de etiquetas think desactivables (enable_thinking=False en el ejemplo).
- Decodificacion greedy con num_beams=1 en el ejemplo de referencia.
- Procesamiento exclusivamente de texto: no acepta imagenes ni audio tras eliminar las torres de modalidad.
- Integracion con la libreria transformers (probado con transformers 5.27.0, torch 2.11.0 y sacrebleu 2.6.0).
- Etiquetado como endpoints_compatible en Hugging Face.

## Casos de uso

- Localizacion de documentacion tecnica: traducir manuales y guias de ingles a hindi, tamil o telugu dentro de un flujo automatizado de release, aprovechando la licencia Apache 2.0 y la disponibilidad de pesos completos sin dependencia del modelo base.
- Subtitulacion y doblaje de catalogo en plataformas regionales: procesar frases cortas en lotes para generar subtitulos en bengali, marathi o punjabi, verificando que la generacion termina en un token de fin dentro del limite de 1.024 tokens.
- Atencion al cliente en mercados indicos: integrar el modelo como motor de traduccion previa a un sistema de ticket multilingue, con ingles como lengua fuente y el idioma dell cliente como destino.
- Traduccion de noticias y contenidos editoriales: convertir articulos del ingles a urdu, sindhi, cachemira o santali, lenguas con poca cobertura en otros traductores comerciales, con revision humana obligatoria dada la ausencia de evaluacion en esas lenguas.
- Generacion de material educativo regional: traducir contenidos de ingles a odia, asames, bodo, dogri, konkani, maithili, manipuri oder nepali para plataformas de aprendizaje, usando prompts en formato de chat.
- Investigacion sobre traduccion de bajos recursos: usar el checkpoint como punto de partida para estudios comparativos sobre BPCC, con la ventaja de disponer de la receta de entrenamiento completa (LoRA, pasos, learning rate y datos de origen).
- Prototipado en servidores sin GPU de gran tamaño: al distribuirse en BF16 y soportar transformers, puede desplegarse en entornos con cuantizacion posterior para pruebas de calidad cualitativas antes de un entrenamiento propio.

## Benchmarks y rendimiento

La model card menciona resultados en seis lenguas, pero no incluye cifras numericas de BLEU, chrF u otras metricas en la informacion proporcionada. Tampoco se documentan resultados en benchmarks generales.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,62 GiB de pesos (excluyendo tokenizer y otros archivos) mas la memoria de activaciones y cache KV; con cuantizacion a 8 bits o 4 bits (no documentada por el autor) la huella podria reducirse, pero no hay datos publicados.
- GPU recomendadas: no disponible; el autor no indica requisitos de despliegue. El entrenamiento se realizo en Modal H200 y H100, pero el ejemplo de inferencia usa device_map="auto".
- Adecuacion para GPU de consumo: no confirmada en la informacion disponible; con una huella BF16 de 8,62 GiB mas activaciones, una GPU de consumo con 16 GB o 24 GB podria ser suficiente, pero es una inferencia y no un dato del autor.
- Opciones de despliegue: transformers con torch y device_map="auto"; la etiqueta endpoints_compatible indica compatibilidad con endpoints gestionados. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Direccion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Anuvaad E2B (RakshithFury) | No disponible (escala E2B sin confirmar) | No disponible | Ingles a 22 lenguas indicas | Apache 2.0 | Hugging Face, 0 descargas al consultar |
| google/gemma-4-E2B-it (base) | No disponible | No disponible | Multilingue general | No disponible en la ficha | Hugging Face |
| Otros traductores indicos especializados | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion |

La informacion proporcionada no incluye datos suficientes para comparar rendimiento con otros modelos de traduccion a lenguas indicas.

## Limitaciones y advertencias

- Los resultados de evaluacion solo cubren seis de las 22 lenguas; no hay evidencia de calidad para el resto de lenguas ni alfabetos.
- No se evaluo la traduccion en direccion inversa (indico a ingles).
- La longitud de secuencia de entrenamiento es 1.024 tokens; el ejemplo limita la generacion a 1.024 tokens y el propio autor advierte de que eso no garantiza que toda traduccion termine dentro del limite.
- La conversion a BF16 cambia la precision numerica y puede alterar el texto generado respecto al checkpoint original.
- Las comprobaciones de solapamiento con benchmarks y de integridad fueron automaticas y no demuestran disjuncion semantica, adecuacion de la traduccion ni que todas las frases estan completas.
- No hay evaluacion durante el entrenamiento; la evaluacion se hizo por separado.
- Riesgo de alucinacion en la generacion de texto libre habitual en modelos generativos; no hay estudios publicados en la ficha.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero hereda las condiciones del modelo base google/gemma-4-E2B-it, cuyos terminos no se detallan en la ficha.
- El modelo solo acepta texto; cualquier flujo que requiera imagenes o audio no es viable.
- Registro sin descargas ni likes al consultar: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RakshithFury/Anuvaad-e2b
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Dataset BPCC: https://huggingface.co/datasets/ai4bharat/BPCC
