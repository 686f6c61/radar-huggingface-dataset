# phelipescript/ddsd-ptbr-bertimbau-sem-correcao

## Resumen

El modelo `phelipescript/ddsd-ptbr-bertimbau-sem-correcao` es un clasificador binario de texto en portugues de Brasil, derivado de `neuralmind/bert-base-portuguese-cased` (BERTimbau) mediante fine-tuning supervisado. Su tarea es la deteccion de habla dirigida a dispositivos (device-directed speech detection, DDSD): distinguir si una frase esta dirigida a un asistente de voz (clase DD) o es cualquier otra forma de habla (clase NDD). El autor es `phelipescript` y el modelo se publica con licencia MIT.

La relevancia de esta ficha no reside en su utilidad practica directa, sino en su caracter de modelo de control. El autor lo entreno deliberadamente sobre la configuracion `sem_correcao` del corpus `phelipescript/ddsd-ptbr-corpus`, en la que la longitud de la frase predice por si sola la etiqueta (AUC de 0,86). El proposito es medir, en el marco de un trabajo de fin de carrera (TCC), cuanto del rendimiento aparente de un clasificador DDSD procede de ese atajo espurio. La model card indica explicitamente que no es para uso y remite al modelo corregido `phelipescript/ddsd-ptbr-bertimbau`.

Arquitectonicamente es un transformer encoder BERT base con 108.924.674 parametros, contexto de 128 tokens efectivos en entrenamiento y una cabeza de clasificacion de dos clases. Su interes tecnico esta en la metodologia: cuantifica el sesgo de longitud y su impacto en transcripciones reales de conversacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (BERTimbau base, cased) con cabeza de clasificacion de secuencia |
| Parametros totales | 108.924.674 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (max_length de entrenamiento y ejemplo de inferencia) |
| Tipos de cuantizacion | no disponible (repo en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | portugues de Brasil (pt) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `neuralmind/bert-base-portuguese-cased`, un BERT base con vocabulario en portugues y casing preservado, y anade una cabeza de clasificacion para dos clases (DD y NDD). El entrenamiento se realizo sobre la configuracion `sem_correcao` del corpus `phelipescript/ddsd-ptbr-corpus`: 93.144 frases de entrenamiento (46.573 DD y 46.571 NDD) y 11.664 de validacion (5.833 DD y 5.831 NDD), con balanceo 1:1 global en lugar de por tramos de longitud. Los hiperparametros fueron learning rate 2e-5, batch 32, hasta 4 epocas, truncacion a 128 tokens, warmup del 10%, dropout 0,1, weight decay 0,01, scheduler lineal y precision mixta bf16. Se uso una unica semilla (42) y se selecciono el checkpoint del paso 11.644 (epoca 4), con parada temprana y paciencia 2, maximizando F1 macro en validacion. El entrenamiento se ejecuto en una Apple M5 con GPU via MPS y 16 GB de memoria unificada, en 57 minutos.

La innovacion metodologica no esta en la arquitectura sino en el diseno experimental: el corpus sin correccion contiene un atajo de longitud (AUC de 0,86 para predecir la clase solo con el numero de palabras), y este modelo se entrena sin corregirlo para servir de referencia frente al modelo corregido. El umbral de decision no es 0,5 sino 0,07, elegido sobre una rejilla de 0,005 a 0,995 con paso 0,005 para maximizar F1 macro en validacion; se expone en `config.decision_threshold`. El preprocesado de texto es parte del contrato del modelo: normalizacion NFKD sin acentos, minusculas y sustitucion de puntuacion y simbolos por espacios.

## Capacidades

- Clasificacion binaria de texto en portugues de Brasil: DD (habla dirigida a un dispositivo) frente a NDD (cualquier otra habla).
- Salida de probabilidad calibrada por softmax sobre dos logits, con umbral de decision configurable (0,07 en este modelo).
- Normalizacion de texto integrada en el flujo de uso (sin acentos, minusculas, puntuacion como separador).
- Inferencia por frase individual con truncacion a 128 tokens.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al portugues; no se documenta rendimiento en otros idiomas.
- No apto para uso en produccion segun la propia model card (modelo de control).

## Casos de uso

- Reproduccion de experimentos academicos: sirve como linea base de control en estudios sobre sesgos de longitud en clasificacion de texto, permitiendo comparar el efecto de la correccion del corpus frente al modelo `phelipescript/ddsd-ptbr-bertimbau`.
- Analisis de falsas activaciones en asistentes de voz: el modelo permite cuantificar cuantas frases de conversacion espontanea se clasificarian erroneamente como comandos, con un 27,2% de falsas activaciones agregadas sobre CORAA, NURC-SP y TAGARELA.
- Docencia en evaluacion de modelos: ilustra de forma medible como un atajo en los datos (longitud de frase) infla la accuracy aparente de 92,21% a 98,87% en el test no corregido.
- Auditoria de datasets de habla: al comparar el rendimiento por tramos de longitud (87,5% de falsas activaciones en frases de 2 palabras frente a 3,5% en frases de 11 a 13 palabras) se puede diagnosticar el sesgo de un corpus antes de entrenar.
- Validacion de pipelines de preprocesado: su dependencia estricta de la normalizacion (NFKD, minusculas, sustitucion de puntuacion) lo hace util para verificar que un pipeline de inferencia replica fielmente el preprocesado de entrenamiento.
- Investigacion sobre umbrales de decision: el umbral de 0,07 frente al argmax por defecto (0,5) permite estudiar el impacto del calibrado en tareas de deteccion con clases desbalanceadas en la practica.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card.

Test `com_correcao` (11.616 frases, sin el atajo de longitud; ninguna presente en el entrenamiento de este modelo):

| Metrica | Este modelo | BERTimbau con correccion |
|---|---|---|
| Accuracy | 92,21% | 98,32% |
| F1 macro | 0,9218 | 0,9832 |
| ROC-AUC | 0,9714 | 0,9979 |
| EER | 8,32% | 1,72% |

Test del propio corpus sin correccion (11.630 frases, con atajo de longitud): accuracy de 98,87%.

Falsas activaciones sobre transcripciones reales (todas las frases son NDD, por lo que toda activacion es falsa):

| Corpus | Frases | Este modelo | BERTimbau con correccion |
|---|---|---|---|
| CORAA | 1.000 | 34,9% | 4,7% |
| NURC-SP | 1.000 | 20,5% | 6,6% |
| TAGARELA | 912 | 26,1% | 7,8% |
| Total | 2.912 | 27,2% | 6,3% |

Falsas activaciones por longitud de frase (total 2.912 frases):

| Palabras | Frases | Este modelo | BERTimbau con correccion |
|---|---|---|---|
| 2 | 144 | 87,5% | 6,9% |
| 3 | 210 | 79,0% | 8,6% |
| 4 | 266 | 58,3% | 5,3% |
| 5 | 226 | 44,7% | 5,3% |
| 6 | 239 | 36,8% | 5,4% |
| 7-8 | 407 | 24,6% | 5,7% |
| 9-10 | 321 | 9,0% | 5,6% |
| 11-13 | 344 | 3,5% | no disponible en el extracto |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,44 GB de pesos (108,9 M de parametros), con overhead de activaciones minimo para secuencias de 128 tokens; en la practica cabe en cualquier GPU consumer con 2 GB o mas.
- En bf16 o fp16 los pesos ocupan aproximadamente 0,22 GB.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con latencia de milisegundos por frase. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es sobredimensionada para esta carga.
- Cabe en GPU consumer: si, en todas las generaciones recientes; tambien en Apple Silicon via MPS.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification), text-embeddings-inference (tag declarado), y exportacion a ONNX no documentada. vLLM, llama.cpp, Ollama y TGI no estan soportados de forma nativa para este tipo de clasificador BERT.
- Latencia y throughput: no disponibles de forma oficial. El autor reporta 57 minutos de entrenamiento en Apple M5; no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy (test corregido) | Falsas activaciones (total) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `phelipescript/ddsd-ptbr-bertimbau-sem-correcao` (este) | 108,9 M | 128 | 92,21% | 27,2% | MIT | Hugging Face |
| `phelipescript/ddsd-ptbr-bertimbau` | 108,9 M | 128 | 98,32% | 6,3% | MIT | Hugging Face |
| `neuralmind/bert-base-portuguese-cased` (base, sin fine-tuning DDSD) | 108,9 M | 512 (BERT estandar) | no disponible para esta tarea | no disponible | MIT | Hugging Face |

La comparacion directa solo es posible con el modelo corregido del mismo autor, que comparte receta, corpus base y arquitectura, y difiere unicamente en la correccion del sesgo de longitud. Frente al BERTimbau original no hay resultados DDSD publicados en la informacion disponible.

## Limitaciones y advertencias

- Modelo de control, no destinado a uso: la model card lo declara explicitamente y remite al modelo corregido para cualquier aplicacion real.
- Sesgo de longitud severo: la longitud de la frase predice la clase (AUC de 0,86) y el modelo aprende ese atajo, con falsas activaciones del 87,5% en frases de 2 palabras y del 3,5% en frases de 11 a 13 palabras.
- Elevada tasa de falsas activaciones en habla espontanea: 27,2% agregado sobre CORAA, NURC-SP y TAGARELA, frente al 6,3% del modelo corregido.
- Umbral de decision no estandar: usar argmax (equivalente a 0,5) degrada el comportamiento; es obligatorio aplicar `config.decision_threshold` (0,07).
- Dependencia estricta del preprocesado: sin la normalizacion NFKD con minusculas y sustitucion de puntuacion, los resultados no son validos.
- Cobertura limitada al portugues de Brasil; no hay evaluacion en portugues europeo ni en otros idiomas.
- Riesgo de alucinacion no aplica en sentido generativo (es un clasificador), pero si hay riesgo de clasificaciones espurias por el atajo de longitud.
- Contexto efectivo de 128 tokens: frases mas largas se truncan y pueden perder informacion relevante.
- Licencia MIT permite uso comercial, pero la propia model card desaconseja el uso en produccion por su naturaleza de control.
- Entrenado con una unica semilla (42), sin estimacion de varianza entre ejecuciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/phelipescript/ddsd-ptbr-bertimbau-sem-correcao
- Modelo corregido recomendado: https://huggingface.co/phelipescript/ddsd-ptbr-bertimbau
- Dataset del corpus: https://huggingface.co/datasets/phelipescript/ddsd-ptbr-corpus
- Modelo base BERTimbau: https://huggingface.co/neuralmind/bert-base-portuguese-cased
- Registro de entrenamiento: `treinamento.json` en el repositorio del modelo
