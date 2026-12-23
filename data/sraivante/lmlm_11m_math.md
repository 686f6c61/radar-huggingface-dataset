# sraivante/LMLM_11M_math

## Resumen

LMLM_11M_math es un modelo de lenguaje de 11,0 millones de parametros desarrollado por el usuario sraivante, obtenido mediante ajuste fino del modelo base LMLM_11M (variante "S4 stitch F", 8 capas y anchura 256) sobre un conjunto de problemas matematicos sinteticos. Su proposito no es el razonamiento matematico general, sino resolver de forma exacta 23 tipos fijos de pregunta aritmetica y algebraica elemental: sumas, restas, multiplicaciones, divisiones, decimales, porcentajes, redondeos, ecuaciones lineales, fracciones, MCD, geometria basica, unidades, secuencias y potencias.

El modelo destaca por su eficiencia extrema: los pesos finales ocupan unos 44 MB y la inferencia puede ejecutarse en CPU. Segun la model card, alcanza un 91,78% de exact match sobre 2.300 problemas de test (100 por cada una de las 23 tareas), partiendo de un 0,00% en el checkpoint inicial. Es relevante como ejemplo de especializacion agresiva de un modelo diminuto sobre datos sinteticos, aunque su utilidad practica esta muy acotada: solo responde correctamente a las formulaciones vistas en entrenamiento y deja de generar ingles coherente fuera de ese dominio.

La arquitectura es un transformer de 8 capas con anchura 256 y 11.014.400 parametros, la misma que el modelo base, con tokenizador identico. La licencia es Apache 2.0 y el unico idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (8 capas, anchura 256), misma que LMLM_11M |
| Parametros totales | 11.014.400 (11,0 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card solo menciona inferencia en fp32 en CPU) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch); requiere codigo custom (`inference_math.py`) |

## Arquitectura y entrenamiento

El modelo parte de los pesos "S4 stitch F" de LMLM_11M, un transformer de 8 capas y anchura 256 con 11.014.400 parametros, y conserva la misma arquitectura y el mismo tokenizador. El ajuste fino se realizo sobre un dataset sintetico propio, `sraivante/LMLM_11M_math-data`, que incluye una muestra de 200.000 problemas, los 2.300 problemas de test y el generador utilizado. El entrenamiento se ejecuto durante 60.000 pasos; la model card reporta metricas en el paso 0, el paso 28.000 y el paso 60.000 (final).

La innovacion principal no es arquitectonica sino de especializacion: el modelo aprende a producir respuestas exactas (incluidos los pasos intermedios cuando la tarea los requiere) para 23 plantillas de pregunta fijas. El prompt debe seguir el formato `<|user|>question<|assistant|>` y el modelo cierra con `<|end|>`; sin esas etiquetas las respuestas son incorrectas. La model card advierte que el test usa las mismas formas de pregunta que el entrenamiento y solo cambian los numeros, por lo que la metrica mide la capacidad de resolver la matematica del generador, no matematica general. No se ejecuto ningun benchmark estandar y solo se uso una semilla.

## Capacidades

- Aritmetica de numeros enteros: suma, resta, multiplicacion y division con hasta 6 digitos en suma/resta y hasta 4x3 digitos en multiplicacion, incluyendo resultados negativos (97-100% de exact match).
- Decimales (1 o 2 posiciones), porcentajes con 12 tasas fijas y redondeo (100%).
- Ecuaciones lineales sencillas, comparaciones, ordenacion, problemas de palabras, MCD y fracciones.
- Media, suma de tres terminos, geometria basica, division con resto y simplificacion de fracciones (88-99%).
- Tareas con peor rendimiento: unidades (79%), secuencias (77%), modulo (69%) y potencias (28%).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso fuera de los pasos intermedios de las tareas entrenadas.
- Capacidad multilingue: solo ingles.
- No dispone de modo de pensamiento (thinking), vision ni audio.
- Fuera de las 23 plantillas de pregunta, imprime digitos sin significado y no genera ingles coherente.

## Casos de uso

- Evaluacion de tecnicas de especializacion de modelos diminutos: sirve como caso de estudio reproducible para medir cuanto puede comprimirse un modelo si el dominio se restringe a plantillas fijas, con codigo, datos y logs publicados.
- Generacion de ejercicios aritmeticos en herramientas educativas: el modelo puede resolver sumas, restas, multiplicaciones y divisiones de hasta 6 digitos en CPU, aunque solo con las formulaciones aceptadas (`What is A + B?`, `A + B =`, `Add A and B.`, etc.).
- Verificacion rapida de calculos en pipelines internos: para sumas, porcentajes, redondeos y ecuaciones lineales con formatos controlados, el modelo ofrece respuestas exactas con 44 MB de pesos y sin GPU.
- Pruebas de integracion de inferencia en CPU: su tamano permite desplegarlo en entornos sin acelerador para validar pipelines de carga de safetensors, tokenizacion y decodificacion greedy.
- Investigacion sobre datos sinteticos: el generador y la muestra de 200.000 problemas permiten estudiar como escala el exact match con el numero de pasos (0,00% en el paso 0, 89,39% en el paso 28.000 y 91,78% en el paso 60.000).
- Benchmark interno de robustez a reformulaciones: util para medir la degradacion del modelo cuando se cambia la redaccion de la pregunta, ya que la model card documenta que las respuestas dejan de ser correctas.
- Demostracion docente de sobreajuste a plantillas: ilustra la diferencia entre resolver la matematica de un generador concreto y resolver matematica general.

## Benchmarks y rendimiento

La model card reporta exact match sobre 2.300 problemas de test (100 por tarea, 23 tareas), con decodificacion greedy y pesos finales reevaluados en CPU en fp32:

| Metrica | Paso 0 | Paso 28.000 | Final (paso 60.000) |
|---|---|---|---|
| Exact match (%) | 0,00 | 89,39 | 91,78 |
| Answer loss | 5,3595 | 0,1368 | 0,1603 |

Desglose por grupo de tareas (exact match %):

| Grupo | Tareas |
|---|---|
| 100% | add, sub, neg, decimal, percent, order, linear, compare, rounding, word, div, gcd |
| 95-99% | average 99, add3 98, mul 97, geometry 95 |
| 88-91% | fraction 91, divrem 90, simplify 88 |
| Por debajo de 80% | units 79, sequence 77, mod 69, power 28 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card indica explicitamente que no se ejecuto ningun benchmark estandar y que la evaluacion usa las mismas formas de pregunta que el entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; los pesos finales ocupan unos 44 MB y la model card indica que corre en CPU en fp32.
- GPU recomendadas: no aplica; cualquier GPU consumer es sobrada, pero no es necesaria.
- Cabe en cualquier GPU consumer y en CPU.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI. La model card proporciona un script propio, `inference_math.py`, con las funciones `load()` y `ask()`, y requiere `torch`, `tokenizers`, `safetensors` y `huggingface_hub`. El modelo esta etiquetado como `custom-code`, por lo que no es compatible directamente con runners estandar sin adaptacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia interna, el propio modelo base LMLM_11M (mismos 11.014.400 parametros, misma arquitectura y tokenizador) obtiene un 0,00% de exact match en el paso 0 de este ajuste, frente al 91,78% del modelo final. No hay datos de otros modelos de 11M especializados en aritmetica en la informacion disponible.

## Limitaciones y advertencias

- Solo responde correctamente a las 23 formas de pregunta vistas en entrenamiento; si se cambia la redaccion, imprime digitos sin significado y no escribe ingles.
- El prompt debe incluir las etiquetas `<|user|>` y `<|assistant|>`; sin ellas las respuestas son incorrectas.
- El test utiliza las mismas plantillas que el entrenamiento y solo cambian los numeros, por lo que el 91,78% mide la matematica del generador, no matematica general.
- Solo se uso una semilla; no hay validacion de robustez estadistica.
- Rendimiento bajo en potencias (28%), modulo (69%), secuencias (77%) y unidades (79%).
- No se ejecutaron benchmarks estandar, por lo que no es comparable con modelos de proposito general.
- Riesgo de alucinacion alto fuera del dominio: el modelo no tiene capacidad de generar texto coherente fuera de las tareas entrenadas.
- Solo ingles; no hay soporte multilingue.
- Licencia Apache 2.0: permite uso comercial, pero el modelo etiquetado como `custom-code` exige cargar el codigo de inferencia del repositorio.
- El checkpoint `model.safetensors` de la misma carpeta es el paso 28.000 (menor answer loss, 89,39% exact match); la model card recomienda usar `model_final.safetensors`.
- El repositorio ocupa 3,9 GB, muy superior a los 44 MB de los pesos finales, por lo que conviene descargar solo los archivos necesarios con `allow_patterns`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sraivante/LMLM_11M_math
- Pesos finales: https://huggingface.co/sraivante/LMLM_11M_math/blob/main/runs/math_v1/model_final.safetensors
- Dataset de entrenamiento: https://huggingface.co/datasets/sraivante/LMLM_11M_math-data
- Modelo base LMLM_11M: https://huggingface.co/sraivante/LMLM_11M
- Pesos de partida (S4 stitch F): https://huggingface.co/sraivante/LMLM_11M/tree/main/experiments/s4_stitch_20261212/models/F
- Codigo de entrenamiento: https://huggingface.co/sraivante/LMLM_11M_math/tree/main/runs/math_v1/code
- Logs de entrenamiento: https://huggingface.co/sraivante/LMLM_11M_math/blob/main/runs/math_v1/train_log.csv
- Logs de evaluacion: https://huggingface.co/sraivante/LMLM_11M_math/blob/main/runs/math_v1/eval_log.jsonl
- Resumen de la ejecucion: https://huggingface.co/sraivante/LMLM_11M_math/blob/main/runs/math_v1/done.json
