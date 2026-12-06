# Urdatorn/Makron

## Resumen

Makron (publicado como Makron-seed2) es un modelo transformer de nivel de caracter de tamano muy reducido, 866.563 parametros, desarrollado por el usuario Urdatorn (Albin Thörn Cleland, en colaboracion con Eric Cullhed) para una tarea filologica muy concreta: marcar la cantidad vocalica de las vocales griegas antiguas dichronas α, ι y υ. El modelo inserta un acento circunflejo (`^`) tras una vocal breve y un guion bajo (`_`) tras una vocal larga, de modo que `ἀνὴρ` se convierte en `ἀ^νὴρ`. No es un modelo generativo de proposito general, sino un etiquetador de tokens (token-classification) especializado en griego antiguo (codigo `grc`).

Makron es la revision de Ericu950/oga-macronizer-char, con la misma arquitectura pero con datos de entrenamiento descontaminados y hiperparametros ajustados mediante busqueda Optuna (24 ensayos) sobre la validacion del benchmark Norma. Se publica en tres semillas (seed1, seed2, seed3) identicas salvo por la semilla; esta ficha corresponde a la seed 2, que obtiene 92,9 % de exactitud mixta en el conjunto de test de Norma. El modelo es relevante para el procesamiento del griego antiguo porque automatiza una anotacion prosodica que tradicionalmente exige revision manual y que condiciona la metrica, la edicion critica y la ensenanza de la lengua.

Con casi un millon de parametros, Makron esta disenado para ejecutarse en CPU sin dificultad y para integrarse en pipelines de anotacion filologica. Su licencia GPL-3.0 y su naturaleza de codigo abierto lo hacen util para proyectos de humanidades digitales, aunque su alcance queda estrictamente limitado a la normalizacion de cantidades vocalicas en dialecto atico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de nivel de caracter (4 capas, hidden size 128, 4 cabezas, intermediate size 512) |
| Parametros totales | 866.563 (0,87 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision original; el modelo es lo bastante pequeno para no requerir cuantizacion) |
| Idiomas soportados | griego antiguo (`grc`) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors (repositorio autocontenido con `model.py`, `tokenizer.py` y `predict.py`) |

## Arquitectura y entrenamiento

Makron es un transformer encoder de nivel de caracter con 4 capas, dimension oculta 128, 4 cabezas de atencion y tamano intermedio 512, lo que arroja 866.563 parametros. La tarea se formula como etiquetado de tokens a nivel de caracter: para cada caracter de entrada el modelo decide si tras una vocal dichrona debe insertarse `^` (breve) o `_` (larga). El repositorio incluye el codigo de modelo, tokenizador y prediccion, de modo que no depende de una implementacion externa.

El entrenamiento usa etiquetas plateadas (silver labels) generadas por el sistema basado en reglas grc-macronizer (revision `a949b76`, con correcciones de errores) sobre el corpus Opera Graeca Adnotata, y se publica como dataset `Urdatorn/oga-macronized-no-norma` (revision `5d737f8`). Se eliminaron todas las frases solapadas con el benchmark Norma y todas las lineas sin texto griego para evitar contaminacion. Los hiperparametros se ajustaron con Optuna (24 ensayos) sobre la validacion de Norma: optimizador AdamW, learning rate 2,23e-3, weight decay 0,17, dropout 0,0, batch size 2048, schedule one-cycle con 5 % de warmup y 30 epocas. El checkpoint final corresponde al mejor paso segun exactitud de validacion en Norma (paso 16.169). Una segunda busqueda solo de learning rate (12 ensayos) sobre los datos plateados regenerados mantuvo el mismo valor. No se menciona RLHF ni DPO; el aprendizaje es supervisado sobre etiquetas derivadas de reglas.

## Capacidades

- Marcado de cantidad vocalica de α, ι y υ en textos griegos antiguos, insertando `^` tras vocal breve y `_` tras vocal larga.
- Procesamiento por lineas con prediccion por lotes (`macronize_lines`), pensado para anotar corpus completos.
- Normalizacion a cantidades vocalicas del dialecto atico.
- Funcionamiento a nivel de caracter, robusto ante variacion de tokenizacion y formas poco frecuentes.
- Ejecucion ligera en CPU, sin necesidad de GPU.
- No dispone de generacion de texto, razonamiento general, codigo, matematicas, vision, audio, tool calling ni capacidades de agente.

## Casos de uso

- Edicion critica de textos griegos: anotar automaticamente la cantidad vocalica de un texto antes de la revision del editor, que solo tiene que corregir los casos dudosos (la cobertura es del 99,7 % en el benchmark Norma).
- Analisis metrico de poesia griega: obtener la cantidad de las dichronas para escandir versos y detectar posibles corrupciones del texto alli donde la metrica no cuadra.
- Creacion de corpus anotados para entrenar otros modelos: usar Makron como etiquetador previo y revisar manualmente las vocales largas, su punto debil (71 % de recall).
- Ensenanza de griego antiguo: generar materiales con cantidades marcadas para que los estudiantes aprendan prosodia sin depender de diccionarios.
- Investigacion en linguistica historica: comparar las cantidades predichas con las documentadas para estudiar fenomenos de alargamiento o abreviacion.
- Preprocesamiento en pipelines de humanidades digitales: integrar el modelo como paso de normalizacion antes de tareas de lematizacion o analisis morfologico, aprovechando su bajo coste computacional.

## Benchmarks y rendimiento

Resultados sobre el test de Norma Syllabarum Graecarum (1.916 dichronas de oro en silabas abiertas). Una posicion sin marcar cuenta como error; P, R y F1 mixtos son micro-promediados.

| Etiqueta | Exactitud | Precision | Recall | F1 | Cobertura |
|---|---|---|---|---|---|
| Larga | 70,6 | 85,4 | 70,6 | 77,3 | 98,8 |
| Breve | 97,4 | 94,5 | 97,4 | 95,9 | 99,9 |
| Mixta | 92,9 | 93,2 | 92,9 | 93,0 | 99,7 |

Datos adicionales: validacion en Norma (2.498 posiciones) con 94,36 % de exactitud mixta; variacion entre las tres semillas de 93,1 ± 0,5 de exactitud mixta en test. La version anterior del repositorio (datos plateados sin correcciones) alcanzaba, para la seed 2, 91,3 de exactitud mixta y 60,4 de exactitud en vocal larga, frente a los 92,9 y 70,6 actuales.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU; cualquier RTX o incluso una CPU moderna es suficiente para el rendimiento esperado.
- Cabe en GPU consumer: si, en todas (GTX 1050, RTX 3060, RTX 4090, etc.), aunque no es necesario.
- Opciones de despliegue: el repositorio incluye `predict.py` con la clase `MacronPredictor`, que se usa directamente con PyTorch y `transformers>=4.49,<5`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo (0,87 M de parametros) se espera un procesamiento por lotes rapido en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Exactitud mixta (Norma test) | Licencia |
|---|---|---|---|---|---|
| Makron-seed2 | 0,87 M | Marcado de cantidad vocalica | no disponible | 92,9 | GPL-3.0 |
| Ericu950/oga-macronizer-char | no disponible | Marcado de cantidad vocalica | no disponible | no disponible (modelo predecesor) | no disponible |
| grc-macronizer (basado en reglas) | no aplica | Marcado de cantidad vocalica | no aplica | no disponible (genera las etiquetas plateadas) | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada; la unica comparacion cuantitativa disponible es la de la version anterior de Makron recogida en la seccion de benchmarks.

## Limitaciones y advertencias

- Normaliza siempre a cantidades vocalicas del dialecto atico, por lo que es sistematicamente incorrecto para formas homericas, dorias y de otros dialectos no aticos.
- Aprende de etiquetas plateadas generadas por reglas, de modo que hereda los errores del sistema grc-macronizer.
- Las vocales largas son su punto debil: 70,6 % de exactitud y 71 % de recall en el test de Norma.
- Una posicion sin marcar se cuenta como error, lo que penaliza los casos en que el modelo no emite etiqueta.
- Alcance muy restringido: solo griego antiguo y solo las dichronas α, ι y υ; no sirve para otras lenguas ni para tareas generativas.
- Licencia GPL-3.0: el uso comercial exige cumplir las obligaciones de copyleft de la GPL, lo que puede condicionar su integracion en productos propietarios.
- Riesgo de alucinacion en el sentido de marcar cantidades incorrectas en formas poco representadas en los datos de entrenamiento; se recomienda revision humana en contextos criticos.
- No se documentan limitaciones de longitud de contexto; el modelo procesa lineas y no se especifica un maximo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Urdatorn/Makron
- Modelo predecesor: https://huggingface.co/Ericu950/oga-macronizer-char
- Dataset de entrenamiento: https://huggingface.co/datasets/Urdatorn/oga-macronized-no-norma
- Benchmark Norma: https://huggingface.co/datasets/Urdatorn/norma
- Codigo, busquedas y las tres semillas: https://huggingface.co/Urdatorn/Makron-code
- Semilla 1: https://huggingface.co/Urdatorn/Makron-seed1
- Semilla 3: https://huggingface.co/Urdatorn/Makron-seed3
- DOI: https://doi.org/10.57967/hf/11857
- Cita: Thorn Cleland, Albin y Eric Cullhed (en prensa). Automatic Annotation of Ancient Greek Vowel Length.
