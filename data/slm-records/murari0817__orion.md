# SLM-Records/Murari0817__Orion

## Resumen
Orion es un modelo de lenguaje base de tipo decoder-only con 113,3 millones de parámetros, desarrollado por SLM-Records (identificador de pesos en el Hub: `SLM-Records/Murari0817__Orion`) y entrenado desde inicialización aleatoria con un pipeline propio, sin reutilizar pesos preentrenados de otros modelos. Resuelve el problema de disponer de un modelo pequeño, totalmente reproducible y de licencia permisiva para experimentación en investigación sobre entrenamiento de modelos de lenguaje a escala reducida y para despliegue en entornos con recursos muy limitados.

El checkpoint publicado ha acumulado aproximadamente 5.599.761.408 exposiciones de tokens en dos fases (2.000 millones iniciales y 3.599.761.408 de preentrenamiento continuado). La arquitectura es compatible con la clase `Qwen3ForCausalLM` de Transformers, con 14 capas, dimensión oculta de 768, 12 cabezas de consulta y 4 cabezas KV (GQA), vocabulario de 32.768 tokens y una ventana de contexto de 4.096 tokens. Es relevante ahora como referencia abierta de entrenamiento from-scratch con optimizador Muon, y por publicar junto al modelo el código de entrenamiento y los checkpoints intermedios.

Se trata de un modelo base, no ajustado por instrucciones: su función es la continuación de texto, no el diálogo ni el seguimiento de instrucciones. Los resultados de evaluación publicados sitúan muchas tareas de razonamiento en torno al azar, lo que lo hace útil como objeto de estudio y como punto de partida para ajuste fino, no como asistente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, pre-norm con RMSNorm, GQA, QK-Norm, RoPE (theta 500.000), SwiGLU, sin sesgos; embeddings atados |
| Parametros totales | 113.270.272 (~113,3 M) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (checkpoint publicado en FP32 Safetensors; no se documentan versiones cuantizadas) |
| Idiomas soportados | no disponible oficialmente; el entrenamiento se centra en ingles (FineWeb-Edu, FineMath) con presencia adicional de hindi, bengali, tamil y odia segun los conjuntos de evaluacion |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (FP32) y ONNX; repositorio de 1,2 GB; compatible con `transformers` y `text-generation-inference` |

Detalles estructurales adicionales declarados en la model card: 14 capas, dimensión oculta 768, 12 cabezas de consulta, 4 cabezas KV, vocabulario de 32.768 tokens, pipeline `text-generation`, librería `transformers`.

## Arquitectura y entrenamiento
Orion es un transformer denso de solo decodificador con normalización previa mediante RMSNorm, atención con consultas agrupadas (GQA) y QK-Norm, codificación posicional rotatoria (RoPE) con theta de 500.000, activación SwiGLU y ausencia de términos de sesgo en las capas lineales. Los embeddings de entrada y de salida están atados, lo que reduce el recuento efectivo de parámetros a 113.270.272. La configuración es compatible con `Qwen3ForCausalLM`, de modo que puede cargarse con las utilidades estándar de Transformers.

El entrenamiento se realizó en dos fases desde inicialización aleatoria. La fase inicial consumió 2.000.000.000 exposiciones de tokens con el optimizador Muon para matrices y AdamW para el resto de parámetros, con planificación de tasa de aprendizaje WSD; se entrenó con contexto de 1.024 tokens y el último 15 % de los tokens con contexto de 4.096. La fase de preentrenamiento continuado, de 3.599.761.408 exposiciones y 13.732 pasos de optimizador completados, partió del propio checkpoint inicial del modelo y combinó la mezcla de datos original con fragmentos adicionales de FineWeb-Edu (inglés) y FineMath. Los recuentos son exposiciones acumuladas, no tokens únicos, por lo que el flujo de datos puede revisitar muestras. No se aplicaron RLHF ni DPO, y no se documenta decodificación especulativa ni mecanismos de atención lineal. El código original (`model.py`, `train.py`, `run_cfg.json`) y el checkpoint sin procesar se incluyen en el directorio `training/`.

## Capacidades
- Generación de texto por continuación de secuencia mediante decodificación autoregresiva con vocabulario de 32.768 tokens.
- Razonamiento lingüístico elemental: tareas de coherencia gramatical (BLiMP, 77,86 % de precisión frente al 50 % de azar) y de completitud de frases.
- Aritmética básica y de varios pasos: evaluado con ArithMark 3.0 (suma, resta, multiplicación, división, fracciones, geometría, tiempo, dinero), con 34,40 % de precisión bruta.
- Competencia parcial en hindi, bengali, tamil y odia, medida en tareas de comprensión y de sentido común por encima del azar en la mayoría de conjuntos.
- Capacidad de modelado de lenguaje multilingüe evaluada mediante bits per byte en nueve datos distintos.
- No dispone de soporte de tool calling ni de function calling declarado.
- No dispone de modo de razonamiento ni de etiquetas think.
- No dispone de capacidades de visión, audio ni multimodalidad.
- No es un modelo ajustado por instrucciones: no sigue directrices ni mantiene un rol de asistente.
- No se han publicado evaluaciones de generación de código (HumanEval, MBPP).

## Casos de uso
- Investigación sobre entrenamiento from-scratch: el repositorio incluye `model.py`, `train.py`, `run_cfg.json` y el checkpoint sin procesar, lo que permite reproducir, cambiar hiperparámetros (por ejemplo, el uso de Muon frente a AdamW) y comparar curvas de pérdida con otros experimentos de la misma escala.
- Punto de partida para ajuste fino supervisado: al ser un modelo base con licencia Apache 2.0, sirve como inicialización para SFT o DPO sobre dominios acotados en una o dos GPU de gama alta; su ventana de 4.096 tokens permite instrucciones y respuestas de longitud media.
- Texturizado y continuación de texto en aplicaciones con recursos mínimos: en un entorno de una sola GPU consumer, el modelo en FP32 ocupa unos 0,45 GB de pesos; puede cuantizarse para continuar titulares, descripciones o párrafos breves.
- Experimentación con embeddings y modelos internos: por su tamaño, es adecuado para extraer matrices de atención y estados ocultos en estudios de interpretabilidad mecánica, sin el coste de modelos de 7B.
- Evaluación y validación de pipelines de medida: el modelo publica bits per byte en DCLM, FineWeb-Edu, Cosmopedia, Code, Math y cuatro idiomas índicos, y puede usarse como referencia "suelo" en comparaciones de herramientas de evaluación (lm-evaluation-harness 0.4.13, 0-shot, FP32) antes de escalar a modelos mayores.
- Prototipado de búsqueda y filtrado de datos textuales: la perplejidad del modelo sobre un corpus concreto puede usarse como heurística de calidad o de dominio, comparando la BPB observada con los valores publicados para Code (0,4234), FineWeb-Edu (1,0142) o DCLM (1,2147).
- Enseñanza y formación en ingeniería de LLM: permite mostrar de extremo a extremo el ciclo completo de un modelo (tokenización, preentrenamiento con contexto incremental de 1.024 a 4.096, evaluación con harness) en un coste computacional asumible.

## Benchmarks y rendimiento
Evaluación realizada con `lm-evaluation-harness` 0.4.13, 0-shot, FP32 y contexto de 4.096 tokens. La columna "Azar" indica la precisión esperada por azar aproximada según la model card.

| Benchmark | Precisión | Precisión normalizada | Azar |
|---|---|---|---|
| PIQA | 63,06 % | 61,43 % | 50 % |
| HellaSwag | 29,33 % | 32,07 % | 25 % |
| ARC-Easy | 47,85 % | 43,18 % | ~25 % |
| ARC-Challenge | 21,50 % | 25,85 % | ~25 % |
| WinoGrande | 49,96 % | – | 50 % |
| COPA | 65,00 % | – | 50 % |
| WSC273 | 54,21 % | – | 50 % |
| OpenBookQA | 18,00 % | 30,40 % | 25 % |
| SciQ | 74,80 % | 64,70 % | 25 % |
| BoolQ | 45,78 % | – | 50 % |
| CommonsenseQA | 19,66 % | – | 20 % |
| Social IQa | 37,10 % | – | 33 % |

Modelado de lenguaje y gramática:

| Benchmark | Precisión | Perplejidad |
|---|---|---|
| LAMBADA (OpenAI) | 29,92 % | 51,55 |
| LAMBADA (Standard) | 20,49 % | 217,17 |
| BLiMP (azar 50 %) | 77,86 % | – |

Conocimiento y comprensión lectora:

| Benchmark | Precisión |
|---|---|
| MMLU (continuación) | 25,87 % |
| TruthfulQA MC2 | 43,12 % |
| RACE | 29,28 % |

Idiomas índicos:

| Benchmark | Idioma | Precisión | Azar |
|---|---|---|---|
| XStoryCloze | Hindi | 52,95 % | 50 % |
| XNLI | Hindi | 35,90 % | 33 % |
| XCOPA | Tamil | 55,20 % | 50 % |
| Belebele | Hindi | 27,78 % | 25 % |
| Belebele | Bengali | 26,56 % | 25 % |
| Belebele | Tamil | 27,56 % | 25 % |
| Belebele | Odia | 26,00 % | 25 % |

Matemáticas (ArithMark 3.0, 1.000 ejemplos):

| Métrica | Resultado |
|---|---|
| Precisión bruta | 34,40 % |
| Precisión normalizada por longitud | 34,50 % |

Bits per byte (menor es mejor):

| Conjunto | BPB |
|---|---|
| DCLM | 1,2147 |
| FineWeb-Edu | 1,0142 |
| Cosmopedia | 0,6577 |
| Code | 0,4234 |
| Math | 0,9504 |
| Hindi | 0,5548 |
| Bengali | 0,6263 |
| Tamil | 0,5505 |
| Odia | 0,7817 |

Según la model card, la BPB mejoró en los nueve conjuntos respecto al checkpoint evaluado anteriormente. No se han publicado resultados de HumanEval ni MBPP.

## Requisitos de hardware
- VRAM estimada para inferencia en FP32: unos 0,45 GB solo para pesos (113,27 M de parámetros), más caché KV y activaciones; en FP16/BF16 (si se convierte) serían unos 0,23 GB.
- Memoria de disco del repositorio: 1,2 GB, incluyendo el checkpoint de entrenamiento en `training/` y los artefactos ONNX.
- GPU recomendadas: cualquier GPU consumer con al menos 2–4 GB de VRAM es suficiente, incluidas GTX 1650/1660, RTX 3050/3060/4090; también funciona en CPU con `llama.cpp` tras conversión o con PyTorch en modo FP32.
- Despliegue: carga directa con `transformers` (`AutoModelForCausalLM`), servidor `text-generation-inference` (el tag `text-generation-inference` está presente en el Hub), ONNX Runtime para inferencia en CPU y, dada la compatibilidad con `Qwen3ForCausalLM`, conversión a GGUF para llama.cpp u Ollama no está documentada por el autor.
- Latencia y throughput: no disponibles en la información proporcionada. Con 113 M de parámetros densos y contexto máximo de 4.096 tokens, la caché KV con 4 cabezas KV y 14 capas es pequeña, pero no hay cifras publicadas.
- Para evaluación con `lm-evaluation-harness` en FP32 y contexto de 4.096 tokens, una GPU de 8–16 GB es holgada; en CPU la evaluación completa puede ser lenta por el gran número de ejemplos por tarea.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Datos clave |
|---|---|---|---|---|
| Orion (SLM-Records) | 113,3 M | 4.096 | Apache 2.0 | Base from-scratch, 5,6 B exposiciones de tokens, BLiMP 77,86 %, MMLU 25,87 % |
| Qwen3-0.6B | ~600 M | no disponible en esta ficha | Apache 2.0 (según familia Qwen3) | Arquitectura compatible con `Qwen3ForCausalLM`; modelo post-entrenado para instrucciones, según documentación pública no incluida en la información proporcionada |
| SmolLM2-135M | ~135 M | no disponible en esta ficha | Apache 2.0 | Modelo pequeño de referencia de la familia SmolLM; cifras no verificadas con la información disponible |
| Pythia-160M | ~160 M | 2.048 (según documentación pública del modelo) | Apache 2.0 | Referencia clásica de modelos pequeños reproducibles |

Comparativa de rendimiento con cifras: no disponible. La model card advierte expresamente de que los resultados solo deben compararse con modelos evaluados con las mismas versiones de tarea y los mismos ajustes, y no aporta resultados de modelos competidores.

## Limitaciones y advertencias
- WinoGrande (49,96 %), BoolQ (45,78 %), CommonsenseQA (19,66 %), ARC-Challenge (21,50 %) y MMLU (25,87 %) están en el nivel del azar o muy cerca; no debe esperarse razonamiento de sentido común ni conocimiento factual fiable.
- Las tareas en idiomas índicos se sitúan solo ligeramente por encima del azar, especialmente la comprensión lectora (Belebele entre 26,00 % y 27,78 %). No hay lista oficial de idiomas soportados en el Hub ni en la model card.
- El conocimiento factual y la aritmética multi-paso son débiles según el propio autor; no deben usarse las salidas como fuente de datos verificados.
- La generación de código no está evaluada (HumanEval, MBPP pendientes); la BPB en Code (0,4234) no equivale a capacidad de programación.
- Es un modelo base sin ajuste por instrucciones ni RLHF/DPO: no sigue directrices, no respeta formatos de respuesta y no debe emplearse como asistente conversacional sin ajuste previo.
- Riesgo de alucinación alto en preguntas factuales dado el nivel de MMLU y la ausencia de alineación; sin medidas de seguridad específicas.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con las obligaciones estándar de atribución y aviso de cambios; no se declaran restricciones adicionales de uso.
- Los recuentos de tokens del entrenamiento son exposiciones acumuladas y no tokens únicos, por lo que el tamaño efectivo del conjunto de datos es menor de lo que sugiere la cifra de 5,6 B.
- El repo y el modelo tienen 0 descargas y 0 "likes" en el Hub en la fecha de consulta, sin validación de la comunidad; el ID de pesos presentado en el Hub (`SLM-Records/Murari0817__Orion`) difiere del nombre del modelo en los ejemplos de la model card (`Murari0817/Orion`), conviene verificar la ruta de carga antes de integrarlo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SLM-Records/Murari0817__Orion
- Ficha de autoría en el Hub: https://huggingface.co/Murari0817
- Organización en el Hub: https://huggingface.co/SLM-Records
- Código de entrenamiento: en el propio repositorio, directorio `training/` (`model.py`, `train.py`, `run_cfg.json`)
- Documentación de la arquitectura de referencia (Qwen3 en Transformers): https://huggingface.co/docs/transformers/model_doc/qwen3
- Harness de evaluación citado por el autor: https://github.com/EleutherAI/lm-evaluation-harness
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
