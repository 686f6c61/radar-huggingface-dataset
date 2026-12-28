# turkishai/modernbert-tr-pii-ner

## Resumen

ModernBERT-TR PII NER es un modelo de clasificación de tokens en turco, desarrollado por turkishai como réplica del checkpoint original de ytu-ce-cosmos, que identifica información personal (PII) en documentos turcos. Distingue 25 tipos de entidades orientadas al cumplimiento de la normativa turca KVKK (protección de datos personales), incluyendo nombres de persona, direcciones de correo electrónico y otros datos sensibles. El modelo resuelve un problema práctica recurrente en producción: la anonimización y enmascarado de datos personales en documentos antes de su tratamiento o publicación.

El modelo se basa en ModernBERT-TR (arquitectura encoder de 149 millones de parámetros) afinado para token classification con 51 etiquetas BIO. Destaca por su equilibrio entre tamaño contenida (150M de parámetros) y precisión: alcanza un micro-F2 de solapamiento del 81,01% sobre un conjunto de 300 documentos, aunque la cuantización a int8 reduce esta métrica hasta el 71,90%. Su licencia Apache 2.0 y su disponibilidad en formatos safetensors y ONNX facilitan su integración en pipelines de anonimización automatizada y su despliegue tanto en entornos cloud como en inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, token classification) |
| Parametros totales | 149.367.603 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (versión cuantizada disponible, 71,90% micro-F2) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte del checkpoint base `ytu-ce-cosmos/modernbert-tr-base` y se afina como clasificador de secuencias con etiquetado BIO (51 etiquetas, 25 tipos de entidad). El entrenamiento se realizó sobre una mezcla de 8.014 documentos (7.763 retenidos tras el procesamiento del loader), compuesta por PDFs web turcos, decisiones judiciales anonimizadas, documentos sintéticos con etiquetado desde origen y documentos sintéticos degradados por OCR. Las etiquetas de los documentos reales se elaboraron mediante un panel de hasta tres modelos, lo que indica un proceso de anotación asistida más que manual puro.

Los hiperparámetros de entrenamiento son: tasa de aprendizaje 2e-5, batch size 16, tres épocas, decaimiento coseno, 10% de warmup, weight decay 0,01 y ponderación inversa de frecuencias normalizada elevada a 0,3. Se entrenaron tres semillas. La métrica reportada es micro-F2 de solapamiento (media de 80,85 ± 0,19% sobre 300 documentos en evaluación; 81,01% para el checkpoint publicado). No se menciona en la información disponible ninguna técnica de decodificación especulativa, atención lineal ni post-entrenamiento con RLHF/DPO.

## Capacidades

- Detección y etiquetado de 25 tipos de entidades relacionadas con PII en documentos turcos, con 51 etiquetas BIO.
- Clasificación de tokens mediante el pipeline `token-classification` de Transformers.
- Soporte de fragmentación en palabras (`is_split_into_words=True`) para lblar la primera pieza de cada palabra.
- Capaz de trabajar con documentos degradados por OCR, según la composición del entrenamiento.
- Exportación a ONNX y a binarios independientes mediante el formato encoderfile.
- No se reporta soporte de tool calling, agentes, visión, audio ni modo de pensamiento.

## Casos de uso

- Anonimización de documentos antes de compartirlos con terceros: el modelo identifica nombres, correos y otros datos personales para sustituirlos por etiquetas antes de la difusión.
- Cumplimiento de KVKK en pipelines de datos turcos: permite censar y marcar PII en grandes volúmenes antes de alimentar sistemas de analítica.
- Preprocesamiento de expedientes judiciales: el modelo se entrenó con decisiones judiciales anonimizadas, por lo que puede aplicarse a un proceso similar sobre nuevos lotes.
- Procesamiento de PDFs con OCR degradado: dado el entrenamiento con documentos degradados por OCR, el modelo puede actuar sobre texto no perfectamente limpio.
- Protección de datos en formularios y correos corporativos: detección de correos electrónicos y nombres en comunicaciones internas.
- Despliegue en local mediante encoderfile/ONNX: útil en entornos con restricciones de exfiltración de datos, donde la inferencia debe ejecutarse sin salir del sistema.
- Enmascarado selectivo previo a entrenamiento de modelos: eliminar PII de corpus antes de usarlos para entrenar modelos aguas abajo.

## Benchmarks y rendimiento

Los datos disponibles provienen del modelo original; no se elaboran comparaciones, ya que no se proporcionan resultados de modelos alternativos.

| Metrica | Valor |
|---|---|
| Overlap micro-F2 (media de 3 semillas, 300 documentos) | 80,85 ± 0,19% |
| Overlap micro-F2 (checkpoint publicado) | 81,01% |
| Overlap micro-F2 (versión int8 cuantizada) | 71,90% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible. El benchmark asociado disponible es el conjunto `cagrigungor/turkish-pii-masking-benchmark` (sirve para contar falsos negativos y positivos del enmascarado en textos sintéticos).

## Requisitos de hardware

- Inferencia en FP32/FP16: ~0,6 GB de pesos (149M de parámetros), más overhead de activaciones; VRAM estimada entorno a 1-2 GB.
- Cuantizado int8: ~150 MB de pesos, con una degradación de rendimiento reportada (de 81,01% a 71,90%).
- GPU recomendadas: modelo de encoder, cabe en cualquier consumer GPU de los últimos años; útil en CPU con encoderfile o llama.cpp (si existe soporte). No se especifican GPU concretas ni latencias en la información disponible.
- Despliegue: compatible con transformers (`pipeline("token-classification")`), exportado a ONNX y a encoderfile. No se mencionan vLLM, TGI ni Ollama para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible.

## Limitaciones y advertencias

- El modelo está entrenado únicamente en turco; no se debe asumir calidad en otros idiomas.
- La versión cuantizada int8 pierde aproximadamente 9 puntos de micro-F2 respecto a la versión completa (de 81,01% a 71,90%), lo que afecta notablemente a tareas sensibles a la precisión.
- El rendimiento se evalúa con micro-F2 de solapamiento; no se reportan otras métricas (precisión, recall, por entidad) que permitan valorar falsos positivos y negativos por separado.
- Las etiquetas de los documentos reales provienen de anotación asistida por hasta tres modelos; puede haber ruido en las etiquetas.
- El modelo se entrenó sobre documentos sintéticos y de dominios concretos (PDFs web, decisiones judiciales, OCR); el rendimiento puede degradarse en otras variedades de texto turco.
- Riesgo de alucinación: al ser un clasificador, no genera texto; el riesgo se traduce en etiquetado incorrecto de tokens y falsos positivos o negativos.
- Licencia Apache-2.0, sin restricciones adicionales de uso comercial conocidas. El autor indica que los pesos preservan los del modelo original `ytu-ce-cosmos/modernbert-tr-pii-ner` y que la atribución debe referirse a dicho trabajo original.
- Este repositorio de `turkishai/modernbert-tr-pii-ner` es una réplica con ejemplos y recursos propios; las métricas reportadas corresponden al modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turkishai/modernbert-tr-pii-ner
- Modelo original: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-pii-ner
- Checkpoint original (versión referenciada): https://huggingface.co/ytu-ce-cosmos/modernbert-tr-pii-ner/tree/69b2563bf18126fc3285ac2c66371b483bb6d7ec
- Modelo base: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-base
- Binarios encoderfile: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-pii-ner-encoderfile
- Conjunto de benchmark: https://huggingface.co/datasets/cagrigungor/turkish-pii-masking-benchmark
- Tarjeta de demostración: https://turkishai-blog.static.hf.space/kartlar/modernbert-tr-pii-ner.html
- Blog relacionado: https://turkishai-blog.static.hf.space/posts/veri-seti-yeniden-paylasim.html
- Página de modelos: https://turkishai-blog.static.hf.space/modeller.html
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
