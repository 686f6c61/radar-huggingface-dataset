# RaghavPrasanna9207/the-tell-student-modernbert

## Resumen

The Tell es un clasificador multietiqueta de técnicas de manipulación construido sobre ModernBERT-base (150 millones de parámetros) y afinado por RaghavPrasanna9207. Su función no es decidir si un mensaje es o no una estafa, sino etiquetarlo con las técnicas de manipulación presentes (urgencia fabricada, falsa autoridad, teatro de verificación, cambio de canal, etc.), hasta un total de 11 etiquetas. El modelo se obtuvo por destilación desde un profesor Qwen2.5-7B y está pensado como filtro de alta exhaustividad previo a ese profesor: decide si merece la pena invocar al modelo grande y, según la model card, aproximadamente el 71 % de los mensajes se resuelven sin él.

Su relevancia radica en la relación coste/latencia: 574 MB de pesos y 150 millones de parámetros frente a los ~4,5 GB y la latencia del profesor. Es un modelo de clasificación de texto con cabecera multietiqueta, licencia MIT y pesos en safetensors, compatible con el pipeline de `transformers` y con Text Embeddings Inference. No obstante, la propia model card advierte de fallos medidos (una etiqueta con F1 0,00 y otra con 0,12) y de que la evaluación se hizo sobre una distribución muy concreta (spam SMS británico de los años 2000), no sobre tráfico real de estafas indias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder), cabeza de clasificación multietiqueta |
| Parametros totales | 149.613.323 (~150 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, compatibles con las cuantizaciones estándar de transformers/GGUF si se convierten) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (tamaño de repo: 0,6 GB; pesos: 574 MB) |

## Arquitectura y entrenamiento

El modelo parte de ModernBERT-base y le añade una cabeza de clasificación multietiqueta sobre 11 técnicas de manipulación: `manufactured_urgency`, `false_authority`, `isolation`, `fear_of_consequence`, `verification_theater`, `channel_switch`, `payment_irreversibility`, `trust_transfer`, `reciprocity_hook`, `fake_scarcity` y `sunk_cost_pressure`. Se trata de un encoder bidireccional de 150 M de parámetros, destilado desde un profesor Qwen2.5-7B que generó las etiquetas (datos silver).

Los datos de entrenamiento combinan mensajes etiquetados por el profesor procedentes de un corpus público de spam SMS y 78 mensajes escritos a mano específicos del contexto indio para cubrir técnicas ausentes del corpus. El conjunto de evaluación gold (250 mensajes) se excluyó del entrenamiento por identificador: la model card indica que una ejecución anterior filtró 190 de esos 250 mensajes al entrenamiento y hubo que reentrenar al detectarlo. La calibración de umbrales por técnica se hizo con validación cruzada de 5 pliegues. No se mencionan RLHF, DPO ni decodificación especulativa.

## Capacidades

- Clasificación multietiqueta de texto en 11 categorías de técnicas de manipulación.
- Detección de urgencia fabricada, falsa autoridad, aislamiento, miedo a las consecuencias, teatro de verificación, cambio de canal, irreversibilidad de pagos, transferencia de confianza, gancho de reciprocidad, escasez falsa y presión por coste hundido.
- Actuación como filtro de alta exhaustividad (gate) que decide si se invoca a un modelo profesor mayor.
- Salida numérica por etiqueta, apta para umbrales calibrados por clase.
- Compatible con el pipeline `text-classification` de `transformers` y con Text Embeddings Inference.
- No dispone de nociones de tramos verbatim ni genera explicaciones fundamentadas: eso solo puede producirlo el profesor.

## Casos de uso

- Filtro previo a un LLM en herramientas antiestafa: el modelo puntúa cada mensaje entrante y solo los que superan los umbrales por técnica se envían al profesor Qwen2.5-7B, lo que según la model card resuelve en torno al 71 % de los mensajes sin coste de inferencia del modelo grande.
- Análisis de SMS y mensajes de texto en producción: al ser un encoder de 150 M con licencia MIT, puede desplegarse en CPU o GPU pequeña para tamizar grandes volúmenes de mensajes antes de cualquier revisión humana o de modelo superior.
- Etiquetado de campañas de ingeniería social para equipos de fraude: las 11 técnicas permiten construir perfiles de tácticas usadas por remitente y priorizar los guiones que combinan urgencia, falsa autoridad y presión de pago.
- Señalización en un complemento de correo o banca móvil: la salida multietiqueta permite mostrar advertencias específicas ("este mensaje usa urgencia fabricada") en lugar de un simple veredicto binario.
- Investigación sobre taxonomías de manipulación: el modelo sirve como línea base rápida para comparar taxonomías y calibrar umbrales por clase con validación cruzada.
- Clasificación por lotes de corpus históricos: por su tamaño reducido, puede ejecutarse sobre conjuntos de miles de mensajes en un solo equipo para estudios descriptivos de prevalencia de técnicas.

## Benchmarks y rendimiento

Evaluación sobre 250 mensajes gold con umbrales calibrados por validación cruzada de 5 pliegues (cada mensaje puntuado con un umbral que nunca vio su etiqueta):

| Sistema | Macro-F1 | Latencia | Tamaño |
|---|---|---|---|
| Línea base TF-IDF + LR | 0,41 | despreciable | despreciable |
| Profesor (Qwen2.5-7B) | consultar el repositorio | lenta | ~4,5 GB |
| Este modelo | ~0,48 | no reportada | 574 MB / 150 M parámetros |

Resultados por técnica (parcialmente reportados en la model card): `payment_irreversibility` cae a F1 0,00 en held-out; `channel_switch` alcanza F1 0,12. En las cuatro técnicas con mayor soporte el estudiante supera al profesor; la ventaja del profesor se concentra en técnicas con soporte de entrenamiento de un solo dígito. Los números in-sample son más altos y no se publican.

## Requisitos de hardware

- VRAM para inferencia en fp32: en torno a 0,6 GB de pesos; en fp16/bf16, unos 0,3 GB, más el overhead de activaciones (pequeño, dado que es un encoder de 150 M).
- GPU recomendadas: cualquier GPU con ≥ 1 GB de VRAM libre; funciona bien en CPU para lotes moderados.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y en GPUs integradas modestas con 2-4 GB.
- Opciones de despliegue: `transformers`, Text Embeddings Inference (etiqueta `text-embeddings-inference` y `endpoints_compatible`), inferencia en CPU con PyTorch, y conversión a GGUF si se requiere con llama.cpp/Ollama.
- Latencia y throughput estimados: no reportados. La model card solo señala que la latencia del modelo es "no reportada" frente a la del profesor, y que ~71 % de los mensajes se resuelven sin invocar al profesor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| The Tell (este) | 150 M | no disponible | Macro-F1 ~0,48 en held-out | MIT | Hugging Face |
| TF-IDF + LR (línea base) | no disponible | no disponible | Macro-F1 0,41 | no disponible | no disponible |
| Profesor Qwen2.5-7B | ~7 000 M | no disponible | superior en técnicas de bajo soporte | no disponible en esta ficha | no disponible |
| Otros clasificadores de estafa | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- `payment_irreversibility` obtiene F1 0,00 en held-out: el modelo aprendió la superficie "importe en rupias + verbo de pago" y produce falsos positivos en avisos legítimos de OTP, recordatorios de facturas de luz y avisos del propio banco sobre no compartir el PIN.
- `channel_switch` está apenas aprendida (F1 0,12) por contar solo con 13 ejemplos positivos de entrenamiento.
- Las técnicas con bajo soporte son inestables entre ejecuciones: un solo error en una clase con 3 ejemplos mueve su F1 en 0,33 y arrastra la media macro. Hay que leer las filas por técnica, no la línea macro.
- No tiene noción de tramos verbatim: nunca puede producir una explicación fundamentada, solo el profesor.
- La ausencia de detección no equivale a "seguro": en el conjunto held-out el filtro silencia 9 de 69 mensajes de estafa.
- La evaluación (250 mensajes, 190 de ellos spam SMS británico de los años 2000, con 45 de 69 positivos escritos por el mismo autor de la taxonomía; kappa de Cohen 0,68 en una submuestra de 80) describe el rendimiento frente a esa distribución, no frente a tráfico real de estafas indias.
- No se reportan idiomas soportados; el entrenamiento es en inglés y con mensajes indios escritos a mano, por lo que el rendimiento en castellano no está validado.
- Licencia MIT: permite uso comercial, pero las advertencias de fallos medidos y la falta de validación fuera de la distribución de evaluación siguen aplicando en producción.

## Enlaces

- Hugging Face: https://huggingface.co/RaghavPrasanna9207/the-tell-student-modernbert
- Repositorio del proyecto (pipeline, evaluaciones, análisis de errores y estudio humano): https://github.com/RaghavPrasanna9207/the-tell
