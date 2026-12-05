# shoresh-labs/seter-pii-he-ar

## Resumen

Seter PII Large es un modelo de clasificación de tokens (token classification) especializado en la detección y redacción de datos personales identificables (PII) en hebreo, árabe e inglés, incluyendo texto con mezcla de idiomas. Lo desarrolla Shoresh Labs y se distribuye con licencia MIT. El modelo parte de FacebookAI/xlm-roberta-large y cuenta con 558.852.107 parámetros totales, un tamaño de repositorio de 6,7 GB y está pensado para ejecutarse de forma local y offline, sin depender de servicios en la nube.

El problema que aborda es una carencia conocida en las herramientas gratuitas de detección de PII: funcionan razonablemente bien en inglés, pero fallan en la detección de nombres en hebreo y árabe, especialmente nombres de pila aislados, nombres con prefijos adjuntos (ל/ו/ש), títulos (עו"ד, د.) y kunyas árabes (أبو …). Seter cubre cinco etiquetas: `private_person`, `private_address`, `private_phone`, `private_email` y `account_number`.

La versión v1.2 es la opción de mayor precisión de la pareja de modelos Seter, orientada a trabajos por lotes (batch) y ejecución offline. Para CPU de portátil y tráfico en vivo, el autor recomienda el modelo compañero `seter-pii-he-ar-fast` v1.1.2, en ONNX int8, con 369 MB en disco y 18 ms en una frase corta. Es relevante ahora por la presión regulatoria en materia de privacidad (RGPD, enmienda 13 israelí) y por la posibilidad de procesar datos sensibles sin enviarlos a terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large), fine-tuning para token classification |
| Parametros totales | 558.852.107 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para este modelo large; el modelo compañero fast se distribuye en ONNX int8 |
| Idiomas soportados | he (hebreo), ar (árabe), en (inglés), incluido texto mezclado |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |
| Modelo base | FacebookAI/xlm-roberta-large |
| Pipeline | token-classification |
| Etiquetas | private_person, private_address, private_phone, private_email, account_number |
| Tamaño del repositorio | 6,7 GB |
| Descargas | 309 |
| Likes | 3 |
| Creado | 2026-10-25 |
| Actualizado | 2026-12-01 |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de XLM-RoBERTa large, un transformer encoder multilingüe, adaptado a la tarea de etiquetado de secuencias (token classification) con cinco clases de PII. No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; al tratarse de una tarea de etiquetado, lo habitual sería entrenamiento supervisado sobre corpus anotados, pero este dato no se confirma en la model card.

La model card menciona que la versión v1.2 se ha evaluado con tres semillas de entrenamiento distintas y que se publica un decoder específico, `seter_entities.py`, que incluye una limpieza de números de cuenta (account-number clean-up) y un preset opcional `strict-ids` que enmascara solo identidades y números financieros. El conjunto de evaluación held-out de 150 documentos (50 en hebreo, 50 en árabe, 50 en inglés, 2.480 spans etiquetados, entre 672 y 1.819 caracteres por documento) se generó con un modelo de IA a partir de una política escrita y fue revisado por un segundo revisor de IA, con 3 correcciones de etiquetas sobre 2.480 spans. El autor advierte que la política de etiquetado fue escrita por el mismo autor que las clases de entrenamiento de v1.2, lo que puede favorecer a dichas clases.

## Capacidades

- Detección de entidades PII en hebreo, árabe e inglés, incluyendo texto con mezcla de idiomas.
- Etiquetado de cinco categorías: persona, dirección, teléfono, correo electrónico y número de cuenta.
- Manejo de nombres con prefijos adjuntos en hebreo (ל/ו/ש), títulos (עו"ד, د.) y kunyas árabes (أبو …).
- Ejecución local y offline, sin envío de datos a servicios externos.
- Decoder publicado con limpieza de números de cuenta y preset `strict-ids` para enmascarar solo identidades y números financieros.
- Orientado a trabajos por lotes (batch) con mayor precisión medida.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento; es un modelo exclusivamente de etiquetado de tokens.

## Casos de uso

- Redacción de PII en documentos legales: el modelo detecta nombres, direcciones y números de cuenta en contratos y escritos en hebreo y árabe antes de compartirlos con terceros, con F1 de caracteres de 0,972 sobre el conjunto held-out publicado.
- Anonimización de tickets de soporte: se puede procesar por lotes un histórico de tickets multilingües (hebreo, árabe, inglés) para eliminar datos personales antes de enviarlos a un sistema de analítica o a un proveedor externo.
- Cumplimiento del RGPD y de la enmienda 13 israelí: el modelo permite ejecutar la detección en la propia infraestructura, sin transferencia de datos a la nube, lo que facilita demostrar que los datos sensibles no salen de la organización.
- Limpieza de logs de aplicaciones: detección de correos, teléfonos y números de cuenta embebidos en logs antes de su almacenamiento a largo plazo o de su envío a un SIEM.
- Preparación de datasets para entrenamiento: eliminación de PII de corpus en hebreo y árabe antes de usarlos para fine-tuning de otros modelos, reduciendo el riesgo de memorización de datos personales.
- Redacción de notas médicas y de RR. HH.: el conjunto de evaluación incluye notas médicas y de recursos humanos, por lo que el modelo es adecuado para enmascarar identificadores en documentación interna sensible.
- Procesamiento por lotes nocturno: al ser la variante de mayor precisión y ejecutarse offline, encaja en pipelines batch programados que priorizan exactitud sobre latencia.

## Benchmarks y rendimiento

Resultados publicados en la model card. Las cifras de F1 son a nivel de carácter, micro, sobre el split oficial de evaluación, con el decoder por defecto salvo donde se indique.

Conjunto held-out de 150 documentos (50 hebreo, 50 árabe, 50 inglés; 2.480 spans):

| Métrica | v1.1 | v1.2 (pesos publicados) | v1.2, media de 3 semillas | v1.2 con decoder publicado |
|---|---|---|---|---|
| F1 de caracteres | 0,945 | 0,968 | 0,962 | 0,972 |
| Precisión de caracteres | 0,932 | 0,962 | 0,948 | 0,968 |
| Recall de caracteres | 0,960 | 0,975 | 0,977 | 0,975 |
| Entidades cubiertas por completo | 0,917 | 0,961 | 0,961 | 0,961 |
| Spans predichos sin entidad etiquetada | 221 | 117 | 165 | 100 |
| F1 hebreo / árabe / inglés | 0,937 / 0,954 / 0,944 | 0,969 / 0,973 / 0,963 | 0,966 / 0,962 / 0,960 | 0,971 / 0,974 / 0,969 |

Comparación con openai/privacy-filter en conjuntos escritos a mano:

| Conjunto | Sistema | Entidades capturadas | Caracteres de persona capturados | Spans falsos positivos |
|---|---|---|---|---|
| hard1 (43 mensajes) | openai/privacy-filter | 43% | 28% | 3 |
| hard1 (43 mensajes) | seter-pii-he-ar v1.2 | 100% | 98% | 2 |
| hard2 (40 mensajes) | openai/privacy-filter | 47% | 27% | 1 |
| hard2 (40 mensajes) | seter-pii-he-ar v1.2 | 100% | 98% | 0 |

Otras cifras publicadas: F1 de caracteres de 0,921 en el subconjunto árabe de REDACT; recall@50% de nombres de pila aislados de 0,879 en hebreo, 0,933 en árabe y 0,986 en inglés; F1 de caracteres de 0,998 en un conjunto de 50 frases con criterio indulgente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 558,85 M de parámetros, en fp32 los pesos ocupan aproximadamente 2,2 GB, y en fp16 alrededor de 1,1 GB, a lo que hay que sumar memoria para activaciones y overhead del runtime.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, el modelo cabe en GPUs de consumo como RTX 4090, RTX 3090 o superiores; también en A100 y H100.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM en fp16, aunque el dato no está confirmado por el autor.
- Opciones de despliegue: transformers (librería indicada); el modelo compañero fast se distribuye en ONNX int8. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles para este modelo large. Como referencia, el modelo fast v1.1.2 en ONNX int8 con 4 hilos tarda 18 ms en una frase corta y 275 ms en un registro de 1.500 caracteres, con 603 MB de RAM y 369 MB en disco.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | F1 (held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| seter-pii-he-ar (large v1.2) | 558,85 M | he, ar, en | no disponible | 0,972 (carácter, decoder publicado) | MIT | Hugging Face |
| seter-pii-he-ar-fast (v1.1.2) | no disponible | he, ar, en | no disponible | no disponible | MIT (según model card del par) | Hugging Face, ONNX int8 |
| openai/privacy-filter | no disponible | no disponible | no disponible | 43-47% entidades capturadas en hard1/hard2 | no disponible | no disponible |

No se dispone de datos suficientes para comparar con otros detectores de PII multilingües de la misma categoría; la información proporcionada solo incluye la comparación con openai/privacy-filter y con el modelo compañero fast.

## Limitaciones y advertencias

- El conjunto de evaluación held-out es pequeño (150 documentos) y fue escrito y etiquetado por un modelo de IA a partir de una política, con revisión de un segundo revisor de IA, no por personas.
- La política de etiquetado fue escrita por el mismo autor que las clases de entrenamiento de v1.2, lo que puede favorecer a dichas clases y sesgar al alza las métricas.
- La ganancia en precisión no aparece en las tres semillas (una semilla no muestra ninguna), y la ganancia en árabe es pequeña de media (+0,008).
- Riesgo de alucinación y de falsos positivos: se documentan 117 spans predichos que no tocan ninguna entidad etiquetada en el conjunto held-out (100 con el decoder publicado).
- Limitaciones de idioma: cubre hebreo, árabe e inglés; no se documenta soporte para otras lenguas.
- No se especifica la longitud máxima de contexto, lo que limita la planificación para documentos largos.
- Es un modelo de etiquetado de tokens, no generativo: no soporta tool calling, agentes ni razonamiento multi-paso.
- Licencia MIT, lo que permite uso comercial, pero conviene verificar las condiciones del modelo base XLM-RoBERTa large.
- Para producción en vivo, el propio autor recomienda el modelo fast por latencia; el large está pensado para batch y ejecución offline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shoresh-labs/seter-pii-he-ar
- Modelo compañero fast: https://huggingface.co/shoresh-labs/seter-pii-he-ar-fast
- Demo en el navegador: https://huggingface.co/spaces/yinonov/seter-demo
- Organización Shoresh Labs: https://huggingface.co/shoresh-labs
- Paper REDACT: https://arxiv.org/abs/2606.19881
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
