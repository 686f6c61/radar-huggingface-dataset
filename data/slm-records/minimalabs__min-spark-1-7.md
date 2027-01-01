# SLM-Records/MinimaLabs__min-spark-1.7

## Resumen

min-spark 1.7 es un modelo de lenguaje base de 9,98 millones de parametros desarrollado por MinimaLabs y distribuido en el Hub bajo el identificador SLM-Records/MinimaLabs__min-spark-1.7. Su rasgo distintivo es una arquitectura "looped": un unico bloque transformer compartido que se ejecuta entre dos y cinco veces en serie, de modo que el numero de pasos por el bloque actua como un control nativo de esfuerzo computacional ("effort levels"). El modelo esta especializado en generacion de texto en ingles y se enmarca en la categoria de modelos por debajo de 10 millones de parametros.

La version 1.7 se destila a partir de KLM 1.5, el modelo base de 99 millones de parametros del mismo laboratorio, compartiendo tokenizador y entrenandose sobre 34.000 millones de tokens de prediccion del siguiente token. La innovacion principal no es tanto el tamano como el mecanismo de esfuerzo: en lugar de ajustar un presupuesto de tokens de razonamiento, el modelo modifica su propia profundidad computacional reutilizando los adaptadores de pasadas previas.

Su relevancia practica radica en que alcanza un Intelligence Index de 13,18 en el Open SLM Leaderboard, el valor mas alto reportado para modelos de menos de 10 millones de parametros, segun los datos del propio autor. Es un modelo de investigacion sobre eficiencia y destilacion, no un asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "looped" con bloques compartidos (5 bloques compartidos, 2 a 5 pasadas) |
| Parametros totales | 9.975.188 (aproximadamente 9,98 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento usa secuencias de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, requires custom_code) |

## Arquitectura y entrenamiento

El modelo apila un conjunto de cinco bloques transformer compartidos y los recorre entre dos y cinco veces segun el nivel de esfuerzo elegido: `low` (2 pasadas), `medium` (3 pasadas, valor por defecto y maximo visto en entrenamiento), `high` (4 pasadas) y `max` (5 pasadas). Las pasadas adicionales reutilizan los adaptadores de la tercera pasada. El entrenamiento se realizo desde cero durante 96.600 pasos con 768 secuencias de 512 tokens por paso, repartidos en cuatro fases: un calentamiento de "superposicion" de 9.000 pasos basado en Token-Superposition Training, donde cada posicion de entrada es la media de 7 tokens consecutivos y la prediccion es el siguiente grupo de 7 tokens sin ordenar (cubre 24,8 B tokens de ClimbMix con el coste computacional de 3,5 B); una fase estable de 16 B tokens a tasa de aprendizaje constante; una fase de decaimiento de 16 B tokens; y un decaimiento final de 2,4 B tokens.

La perdida de cada paso combina 0,1 veces la perdida sobre el texto y 0,9 veces la divergencia KL frente a las predicciones de KLM 1.5 a temperatura 1, con un termino auxiliar que mantiene el estado de 2 pasadas cerca del de 3 pasadas. Las matrices de peso se optimizan con Muon (learning rate 0,01) y el resto de parametros con NAdamW, en bf16, con empaquetado de documentos y mascara de atencion en los bordes de cada documento. La mezcla de datos en la fase estable combina texto web (48%, ClimbMix y TxT360-v2), preguntas y respuestas (16%), libros de texto Cosmopedia v2 (15%), sentido comun de DCLM-baseline y fuentes derivadas (10%) y matematicas (7%, OpenMathInstruct-2 y Dolmino TinyMATH); en la fase de decaimiento el 99% es texto web y el 1% matematicas.

## Capacidades

- Generacion de texto en ingles mediante prediccion del siguiente token.
- Razonamiento ligero y respuesta a preguntas de conocimiento con niveles de esfuerzo ajustables (`low`, `medium`, `high`, `max`).
- Aritmetica basica y resolucion de problemas matematicos sencillos evaluados con ArithMark-3.
- Sentido comun y comprension fisica elemental (HellaSwag, PIQA).
- Eleccion adaptativa de profundidad computacional como sustituto de un modo de razonamiento explicito.
- Sin soporte documentado de tool calling, function calling, agentes o razonamiento multi-paso.
- Sin capacidades multimodales (vision, audio) ni modo de etiquetas think.
- Multilinguismo limitado al ingles.

## Casos de uso

- Investigacion sobre arquitecturas looped y eficiencia parametrica: sirve como banco de pruebas para medir el efecto de reutilizar bloques y variar el numero de pasadas sin cambiar el numero de parametros.
- Destilacion de modelos pequenos: su entrenamiento con divergencia KL desde un profesor de 99 M es un ejemplo reproducible para estudiar pipelines de destilacion con tokenizador compartido.
- Educacion y demostraciones de LLM en hardware minimo: un modelo de 9,98 M de parametros se ejecuta en CPU y en GPUs integradas, lo que permite explicar generacion de texto sin infraestructura.
- Evaluacion comparativa de SLM sub-10M: permite reproducir puntuaciones de ARC, HellaSwag, PIQA y ArithMark-3 con lm-eval 0.4.12 en experimentos academicos.
- Experimentos de coste computacional adaptativo: comparar latencia y precision entre `low` y `max` en escenarios concretos ayuda a estudiar politicas de presupuesto de computo.
- Completado de texto y clasificacion ligera en prototipos: util como baseline en tareas de evaluacion de perplejidad o en pruebas unitarias de pipelines de transformers con `custom_code`.

## Benchmarks y rendimiento

Todos los datos son zero-shot con precision normalizada por longitud, segun el autor. ARC, HellaSwag y PIQA se puntuan con lm-eval 0.4.12, y ArithMark-3 con el script oficial de ArithMark-3.0. Cada modelo se puntua en su mejor nivel de esfuerzo y las referencias provienen del Open SLM Leaderboard a fecha de 26 de octubre de 2026.

| Modelo | Parametros | ARC-Easy | ARC-Challenge | HellaSwag | PIQA | ArithMark-3 |
|---|---:|---:|---:|---:|---:|---:|
| **min-spark 1.7** | 9,98 M | **40,82%** | **24,15%** | **29,97%** | **60,55%** | 37,00% |
| min-spark 1.6 | 9,96 M | 38,30% | 22,44% | 28,52% | 59,14% | 36,90% |
| ForgePlex-M2.2-10M | 9,99 M | 39,77% | 22,70% | 29,19% | 59,79% | 37,40% |
| heron1i-flash-lite-v2 | 9,92 M | 38,89% | 23,38% | 28,86% | 58,54% | 36,70% |
| LS3-Micro-Base | 9,97 M | 34,76% | 23,29% | 27,31% | 57,34% | 38,90% |
| GPT-S3-3M | 2,97 M | 34,76% | 23,12% | 27,68% | 57,02% | **39,10%** |

El autor indica que el Intelligence Index de min-spark 1.7 en la formula del Open SLM Leaderboard es 13,18, el mas alto de cualquier modelo de menos de 10 millones de parametros. Los margenes sobre la linea base aleatoria (25% en la mayoria de pruebas y 50% en PIQA) son estrechos: el modelo acierta 15,8 puntos porcentuales por encima del azar en ARC-Easy y 10,6 puntos en PIQA, mientras que en ARC-Challenge se queda en 24,15%, practicamente a nivel de azar.

Rendimiento por nivel de esfuerzo reportado por el autor: `high` es el mejor para ARC-Challenge y `max` para HellaSwag y ArithMark-3; no se publican las cifras desagregadas por nivel en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el peso en bf16 ocupa aproximadamente 20 MB (9,975 M x 2 bytes); el repo del Hub se lista con un tamano de 0,0 GB, coherente con un modelo de este tamano.
- GPU recomendadas: no se requieren GPU dedicadas; cualquier GPU consumer o iGPU con soporte bf16 o fp32 es suficiente, y la inferencia en CPU es viable.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, portatiles) e incluso en dispositivos de borde.
- Opciones de despliegue: transformers con `trust_remote_code=True` dado el `custom_code`; llama.cpp, Ollama y vLLM no estan documentados como soportados, y no se indica conversion a GGUF.
- Latencia y throughput: no disponible. El coste relativo por pasada crece de forma aproximadamente lineal con el nivel de esfuerzo (2, 3, 4 o 5 pasadas por los bloques compartidos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento destacado |
|---|---:|---|---|---|
| **min-spark 1.7** | 9,98 M | No disponible | Apache-2.0 | Mejor ARC-Easy, ARC-Challenge, HellaSwag y PIQA del grupo |
| ForgePlex-M2.2-10M | 9,99 M | No disponible | No disponible | Muy cerca en todas las pruebas; 37,40% en ArithMark-3 |
| heron1i-flash-lite-v2 | 9,92 M | No disponible | No disponible | 23,38% en ARC-Challenge, segundo en esa prueba |
| LS3-Micro-Base | 9,97 M | No disponible | No disponible | 38,90% en ArithMark-3, mejor que min-spark 1.7 en esa prueba |
| GPT-S3-3M | 2,97 M | No disponible | No disponible | Mejor ArithMark-3 del grupo (39,10%) con un tercio de parametros |

La comparativa se limita a los modelos recogidos en la tabla de benchmarks del autor; no hay datos de contexto, licencia ni despliegue para la mayoria de alternativas.

## Limitaciones y advertencias

- Es un modelo base de ~10 M de parametros: la calidad del texto generado sera baja y no debe usarse como asistente de produccion.
- Riesgo alto de alucinacion y de incoherencia factual; las puntuaciones en comprension (ARC-Challenge 24,15%, HellaSwag 29,97%) estan cerca del azar.
- Ventana de contexto no documentada; el entrenamiento usa secuencias de 512 tokens, por lo que no se debe esperar buen comportamiento con contextos largos.
- Solo soporta ingles; cualquier uso en castellano carece de garantias.
- Los niveles `high` y `max` ejecutan mas pasadas de las vistas en entrenamiento; el propio autor indica que reutilizan adaptadores de la tercera pasada, lo que puede introducir comportamiento fuera de distribucion.
- El modelo requiere `trust_remote_code=True` por su implementacion `custom_code`, lo que implica ejecutar codigo del repositorio del autor.
- Licencia Apache-2.0: permite uso comercial, pero no sustituye a la evaluacion de calidad nesesaria en produccion.
- Las cifras de benchmarks proceden del autor y no se han verificado de forma independiente en la informacion disponible.
- Repositorio recien creado (31 de diciembre de 2026) con 0 descargas y 0 likes; la ficha no documenta cuantizaciones publicadas ni formato GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/MinimaLabs__min-spark-1.7
- Modelo professor KLM 1.5: https://huggingface.co/MinimaLabs/KLM-1.5
- Version anterior min-spark 1.6: https://huggingface.co/MinimaLabs/min-spark-1.6
- Paper de Token-Superposition Training: https://arxiv.org/abs/2605.06546
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Dataset ArithMark-3.0: https://huggingface.co/datasets/AxiomicLabs/ArithMark-3.0
- Dataset nvidia/Nemotron-ClimbMix: https://huggingface.co/datasets/nvidia/Nemotron-ClimbMix
- Dataset IFM/TxT360-v2: https://huggingface.co/datasets/IFM/TxT360-v2
- Dataset HuggingFaceTB/smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset mlfoundations/dclm-baseline-1.0: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- Dataset nvidia/OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Dataset allenai/dolma3_dolmino_mix-100B-1025: https://huggingface.co/datasets/allenai/dolma3_dolmino_mix-100B-1025
- ForgePlex-M2.2-10M: https://huggingface.co/ForgeWorks/ForgePlex-M2.2-10M
- heron1i-flash-lite-v2: https://huggingface.co/Heronetic/heron1i-flash-lite-v2
- LS3-Micro-Base: https://huggingface.co/Dsg2/LS3-Micro-Base
- GPT-S3-3M: https://huggingface.co/AxiomicLabs/GPT-S3-3M
