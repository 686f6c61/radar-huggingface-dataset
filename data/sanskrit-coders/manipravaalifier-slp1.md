# sanskrit-coders/manipravaalifier-slp1

## Resumen

Manipravaalifier SLP1 es un modelo compacto desarrollado por sanskrit-coders para restaurar palabras sánscritas que han sido degradadas al escribirse en escritura tamil (deficiente para representar el sánscrito) y luego transliteradas a devanagari mediante `sanscript::tamil::transliterate_tamil`. El modelo actúa como un etiquetador de ediciones (edit-tagger) y deja intacto el texto tamil nativo, resolviendo un problema clásico de los corpus híbridos manipravāḷa, donde coexisten préstamos sánscritos y palabras tamil.

Se distribuye como grafos ONNX en FP32 (49,9 MB) e INT8 dinámico (13,5 MB), junto con dos diccionarios FST en formato Extended-SLP1: uno sánscrito de 648.251 entradas y otro tamil nativo de 168.555 entradas. La inferencia está pensada para CPU y se integra en una CLI escrita en Rust.

Es relevante ahora porque ofrece una alternativa neuronal ligera (44,1 ms de latencia en CPU) a las herramientas basadas en tablas manuales, con una mejora sustancial en precisión y recall de ediciones de palabra sobre textos reales no vistos (F1 de 84,21 % frente a 32,58 % de la implementación heredada).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Extended-SLP1 Bidirectional Conformer Edit-Tagger (8 capas) con cabeza de identificacion sánscrito/tamil |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 y INT8 dinamico |
| Idiomas soportados | sa (sánscrito), ta (tamil) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 18); diccionarios FST en Extended-SLP1 |

## Arquitectura y entrenamiento

El modelo es un Conformer bidireccional de 8 capas que opera sobre la representacion Extended-SLP1 y genera etiquetas de edicion, acompanadas de una cabeza auxiliar que distingue palabras sánscritas de tamil nativo. Se entrega como un grafo ONNX unico en FP32 (49,9 MB) y una version cuantizada dinamicamente a INT8 (13,5 MB). La decodificacion se apoya en dos diccionarios FST compilados: el sánscrito (648.251 entradas, a partir de Monier-Williams, Apte, Śabdasāgara y datos de `doc_curation`) y el tamil nativo (168.555 entradas, a partir del Madras University Tamil Lexicon, CRE-A y el *Nālāyira Divya Prabandham*).

El entrenamiento se realizo durante 9 epocas sobre 114.409 secuencias enriquecidas con diccionarios, segun el informe de entrenamiento incluido en el repositorio. No se dispone de informacion sobre el numero total de tokens procesados, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO; los artefactos `train_report.json`, `eval_report.json` y `codec_spec.json` recogen los detalles de arquitectura y evaluacion.

## Capacidades

- Restauracion de palabras sánscritas degradadas por transcripcion tamil-devanagari, incluidas raices sánscritas dentro de palabras hibridas con flexión tamil.
- Clasificacion de tokens entre sánscrito y tamil nativo mediante la cabeza de identificacion.
- Transliteracion y normalizacion en el espacio Extended-SLP1.
- Operacion en CPU con latencia baja (44,1 ms en la evaluacion indicada).
- Procesamiento por lotes de secuencias (3.142 secuencias en la validacion de *Rahasyatraya-sāra*).
- Integracion mediante CLI en Rust y exportacion ONNX para otras runtimes.
- Uso de diccionarios FST como capa de postproceso.

## Casos de uso

- Edicion digital de textos manipravāḷa: restauracion automatica de pasajes sánscritos mal transliterados en corpus históricos tamil, dejando intacto el tamil nativo del mismo documento.
- Correccion de corpus académicos: procesamiento en lote de ediciones de textos como el *Rahasyatraya-sāra* para reducir errores de transcripcion antes de la publicacion.
- Normalizacion de datos para entrenamiento de modelos lingüísticos: limpiar corpus mixtos sánscrito-tamil antes de alimentar modelos mayores.
- Herramientas de linea de comandos para filologos: uso de la CLI `manipravaalifier` para reparar ficheros de texto con un comando directo, sin requerir GPU.
- Integracion en pipelines de digitalizacion: conversien de material escaneado y transliterado a sánscrito correcto dentro de flujos automatizados en servidores sin aceleracion grafica.
- Investigacion diacronica: analisis de palabras hibridas con raiz sánscrita y flexión tamil para estudiar procesos de prestamo lexico.
- Aplicaciones educativas: asistencia a estudiantes de sánscrito y tamil en la lectura de textos bilingües con transliteracion incierta.

## Benchmarks y rendimiento

Evaluacion sobre `eval/gold_benchmark.toml` con textos reales no vistos:

| Motor | CER ↓ | WER ↓ | Word Edit Prec ↑ | Word Edit Rec ↑ | Word Edit F1 ↑ | Pure Tamil FP ↓ | Latencia CPU |
|---|---:|---:|---:|---:|---:|---:|---:|
| No-op (transliterate_tamil directo) | 6,39 % | 37,27 % | 100,00 % | 0,00 % | 0,00 % | 0 / 56 | 0,08 ms |
| Legacy sanscript manipravaalify (manual.tsv) | 4,97 % | 29,81 % | 87,80 % | 20,00 % | 32,58 % | 0 / 56 | 0,75 ms |
| Neural ONNX v0.2.0 (1 pasada, sin FST) | 1,15 % | 8,07 % | 87,73 % | 79,44 % | 83,38 % | 0 / 56 | 48,7 ms |
| Neural ONNX v0.2.0 + FST dual | 1,13 % | 7,87 % | 88,89 % | 80,00 % | 84,21 % | 0 / 56 | 44,1 ms |

Validacion held-out sobre *Rahasyatraya-sāra* (3.142 secuencias): F1 de edicion por caracter del 96,25 % (precisión 95,49 %, recall 97,02 %) con una tasa de falsos positivos en caracteres tamil del 0,044 %.

## Requisitos de hardware

- Inferencia en CPU sin GPU dedicada; la latencia medida es de 44,1 ms por secuencia en el benchmark indicado.
- Memoria: el artefacto FP32 ocupa 49,9 MB y el INT8 13,5 MB, por lo que cabe holgadamente en cualquier maquina.
- GPU: no disponible en la informacion proporcionada; el modelo esta disenado explicitamente para CPU.
- Cualquier GPU consumer o profesional puede cargar el grafo ONNX, aunque no es el caso de uso previsto.
- Despliegue previsto: CLI en Rust (`manipravaalifier`) y cualquier runtime ONNX; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Throughput no publicado; a partir de la latencia medida serian aproximadamente 22 secuencias por segundo en un solo hilo, sujeto a la configuracion.

## Comparativa con modelos similares

El unico comparable presente en la informacion es la implementacion heredada de `sanscript::tamil::manipravaalify`:

| Modelo | Planteamiento | Word Edit F1 | CER | Pure Tamil FP | Licencia |
|---|---|---:|---:|---:|---|
| Manipravaalifier SLP1 + FST dual | Conformer ONNX + FST | 84,21 % | 1,13 % | 0 / 56 | MIT |
| Manipravaalifier SLP1 (sin FST) | Conformer ONNX | 83,38 % | 1,15 % | 0 / 56 | MIT |
| sanscript manipravaalify (legacy) | Tabla manual `manual.tsv` | 32,58 % | 4,97 % | 0 / 56 | MIT |
| No-op (transliterate_tamil) | Ninguno | 0,00 % | 6,39 % | 0 / 56 | MIT |

No se dispone de informacion sobre otros modelos publicos del mismo ambito para comparar.

## Limitaciones y advertencias

- El modelo es especifico de un par de lenguas y un espacio de codificacion (Extended-SLP1): no sirve para desambiguar otras escrituras indebidas del sánscrito.
- El rendimiento se ha medido sobre 100 % textos reales no vistos, pero el conjunto de evaluacion y el conjunto de entrenamiento comparten dominios cercanos (textos vaisnavas, corpus lexicograficos); puede degradarse en dominios muy distintos.
- El repositorio tiene un tamano de 0,1 GB; los FST y ONNX llevan las fuentes de conocimiento, por lo que la calidad depende tambien de la cobertura lexica de Monier-Williams, Apte, Śabdasāgara, Madras University Lexicon, CRE-A y el *Nālāyira Divya Prabandham*.
- Riesgo de alucinacion: el etiquetador puede proponer ediciones que no correspondan al original si el contexto es ambiguo; se recomienda revision humana en textos críticos.
- El detector de tamil nativo presenta una tasa de falsos positivos de 0,044 % en validacion; en volumenes muy grandes puede haber alguna cobertura incorrecta.
- Uso comercial permitido por licencia MIT; no se mencionan restricciones adicionales.
- No hay informacion sobre contexto maximo; debe comprobarse `codec_spec.json` del repositorio antes de procesar secuencias largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanskrit-coders/manipravaalifier-slp1
- Repositorio y CLI en Rust: https://github.com/indic-transliteration/manipravaalifier
- Kaggle datos de entrenamiento: `vishvasvasuki/manipravaalifier-slp1-data`
- Kaggle kernel de entrenamiento: `vishvasvasuki/manipravaalifier-slp1-conformer-train`
