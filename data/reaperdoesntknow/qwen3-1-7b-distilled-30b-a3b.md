# reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B

## Resumen

Qwen3-1.7B-Distilled-30B-A3B es un modelo de lenguaje causal de 1.700 millones de parametros desarrollado por reaperdoesntknow (Convergent Intelligence LLC: Research Division) y publicado en Hugging Face. Se trata de un ajuste fino por destilacion de conocimiento del modelo base Qwen/Qwen3-1.7B, que actua como estudiante, tomando como profesor a Qwen/Qwen3-30B-A3B-Instruct-2507. El objetivo es trasladar capacidades de razonamiento STEM (matematicas, fisica, ingenieria, biologia) a un modelo pequeno apto para entornos con recursos limitados.

La propuesta tecnica se denomina "discrepancy-informed knowledge distillation" (DISC v3) y se aplica sobre 6.122 muestras de chain-of-thought de diez datasets de dominio especifico. En lugar de ponderar todos los tokens por igual, el entrenamiento detecta los "pivotes de razonamiento" mediante la divergencia KL por token entre profesor y estudiante, amplifica la senal de destilacion en esos puntos y suaviza los tokens de alta entropia del estudiante. El resultado es un modelo de 2.031 millones de parametros, con contexto de entrenamiento de 1.024 tokens, precision bf16 y licencia Apache 2.0, orientado a despliegue en edge y a tareas de generacion de texto con enfasis en derivaciones matematicas y cientificas.

Su relevancia actual radica en que demuestra una via practica para comprimir el comportamiento de razonamiento de un MoE de 30.000 millones de parametros en un modelo denso de 1.700 millones, manteniendo la estructura de las demostraciones y no solo la respuesta final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 causal language model (transformer decoder-only) |
| Parametros totales | 2.031.739.904 (~2.031M segun metadatos del Hub; ~1.7B nominales) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens en entrenamiento; longitud maxima de inferencia no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en bf16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer causal decoder-only de la familia Qwen3, y se ajusta mediante destilacion de conocimiento supervisada por Qwen/Qwen3-30B-A3B-Instruct-2507. El conjunto de entrenamiento consta de 6.122 muestras de chain-of-thought STEM, divididas en 5.815 de entrenamiento y 307 de evaluacion, agregadas de diez datasets de dominio: fisica (2.254 muestras), algebra lineal (667), ecuaciones diferenciales (636), electromagnetismo (580), ingenieria (574), mecanica clasica (343), mecanica teorica (307), fisica general (225), fisiologia (114), biologia molecular (71) y matematicas.

La innovacion tecnica principal es el objetivo de destilacion discrepancy-informed, que combina tres componentes. Primero, una entropia cruzada ponderada por prueba: los tokens dentro del tramo de derivacion (delimitado entre `Proof:` y `Final Answer:`) reciben un peso que decae linealmente de 2,5x a 1,5x durante el entrenamiento. Segundo, una destilacion KL ponderada por discrepancia: se calcula la divergencia KL por token entre profesor y estudiante, se aplica un operador de discrepancia discreta para identificar cambios bruscos locales (pivotes de razonamiento) y se amplifica el peso KD de esos tokens con un factor de 3,0x cuando superan el umbral media + 2 sigma. Tercero, una regularizacion de energia de discrepancia: se calcula la energia de discrepancia sobre los tokens validos y se incorpora al loss con un coeficiente lambda de 0,02, ademas de registrarse como senal de monitorizacion.

El objetivo combinado es L = 0,55 * CE_weighted + 0,45 * KD_disc + 0,02 * E_disc. Se entrena una sola epoca con AdamW, learning rate de 1,5e-5 con decaimiento coseno y 30 pasos de warmup, batch efectivo de 8 via acumulacion de gradientes, clipping de gradiente de 1,0, temperatura de destilacion de 2,0 y autocast en bf16. Para los tokens del estudiante con entropia superior a media + 1 sigma se aplica un suavizado DG-Limit con ventana de 3 tokens, sustituyendo los logits del estudiante por la media de su vecindad antes de calcular la KL.

## Capacidades

- Generacion de texto autoregresiva en ingles con enfasis en razonamiento STEM.
- Razonamiento paso a paso (chain-of-thought) con estructura de demostracion explicita: el modelo fue entrenado para producir tramos de derivacion delimitados por `Proof:` y `Final Answer:`.
- Resolucion de problemas de matematicas, fisica, electromagnetismo, mecanica clasica y teorica, algebra lineal, ecuaciones diferenciales, ingenieria, fisiologia y biologia molecular.
- Capacidad conversacional basica, segun los tags del modelo.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni multi-step reasoning fuera del propio chain-of-thought.
- No se documenta modo thinking explicito con etiquetas think, ni capacidades de vision o audio.
- Capacidades multilingues: solo ingles declarado; no se documenta soporte de otros idiomas.

## Casos de uso

- Tutoria academica de matematicas y fisica: el modelo puede generar derivaciones paso a paso con estructura de prueba, util para explicar ejercicios de algebra lineal, ecuaciones diferenciales o mecanica clasica a estudiantes, ya que fue entrenado especificamente en ese formato de respuesta.
- Generacion de soluciones razonadas en entornos educativos con recursos limitados: al tratarse de un modelo de ~2.000 millones de parametros, puede desplegarse en una unica GPU consumer o incluso en CPU con cuantizacion, lo que permite servir asistencia STEM en aulas o laboratorios sin infraestructura de datacenter.
- Preprocesado y verificacion de problemas cientificos en pipelines de datos: el modelo puede generar cadenas de razonamiento para problemas de fisica o ingenieria que luego se filtran o se usan como datos sinteticos de entrenamiento para modelos mayores.
- Asistencia en calculo de ingenieria y mecanica: para consultas sobre electromagnetismo, mecanica teorica o ecuaciones diferenciales, el modelo produce derivaciones intermedias que un ingeniero puede revisar, aprovechando el enfasis en estructura de prueba del entrenamiento.
- Prototipado de asistentes conversacionales de nicho cientifico en edge: con contexto de 1.024 tokens y tamano reducido, es adecuado para asistentes locales en dispositivos con recursos moderados que respondan preguntas de un dominio STEM concreto.
- Generacion de datasets de chain-of-thought para destilacion posterior: el modelo puede actuar como generador de derivaciones etiquetadas en dominios como biologia molecular o fisiologia, donde los datasets de entrenamiento originales eran pequenos (71 y 114 muestras respectivamente).
- Evaluacion comparativa de tecnicas de destilacion: como artefacto de investigacion, sirve para reproducir y comparar el metodo DISC v3 frente a destilacion estandar en tareas de razonamiento con modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 4,1 GB solo para pesos (2.031 millones de parametros a 2 bytes), mas overhead de activaciones y KV cache; en la practica, entre 5 y 6 GB para contexto de 1.024 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2,5 GB; en 4 bits, alrededor de 1,5 GB (estimaciones derivadas del numero de parametros; no se documentan cuantizaciones oficiales publicadas).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 (RTX 3060 8 GB, RTX 4060 Ti, RTX 4070, RTX 4090, A10, L4, A100, H100). En cuantizacion 4 bits puede caber en GPUs de 4 GB o en CPU.
- Cabe en GPU consumer: si, en RTX 3060 8 GB o superiores en bf16; en RTX 3050 6 GB o inferiores requeriria cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible` en el Hub). No se documenta soporte explicito de vLLM, llama.cpp u Ollama en la informacion disponible, aunque al ser un Qwen3 estandar en safetensors deberia ser convertible a GGUF con herramientas habituales.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-1.7B-Distilled-30B-A3B (este modelo) | ~2.031M | 1.024 tokens (entrenamiento) | Apache 2.0 | Hugging Face, 2.651 descargas, 2 likes | Destilado de Qwen3-30B-A3B-Instruct-2507 con DISC v3 sobre 6.122 muestras STEM |
| Qwen/Qwen3-1.7B (modelo base) | ~1.7B | no disponible en esta ficha | Apache 2.0 | Hugging Face (oficial Qwen) | Modelo base sin el ajuste de destilacion STEM; capacidades generales |
| Qwen/Qwen3-30B-A3B-Instruct-2507 (profesor) | 30B totales, 3B activos (MoE) | no disponible en esta ficha | Apache 2.0 | Hugging Face (oficial Qwen) | Modelo profesor; mucho mayor coste de inferencia, no apto para edge |

La comparativa se limita a los modelos referenciados en la informacion proporcionada (base y profesor). No se dispone de datos de benchmarks que permitan comparar el rendimiento numerico frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar entrenado solo con datasets STEM en ingles, es previsible un sesgo hacia contenido tecnico y academico.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; el enfasis en estructura de prueba reduce pero no elimina la posibilidad de derivaciones plausibles pero incorrectas, especialmente fuera de los dominios de entrenamiento.
- Limitaciones de contexto: el entrenamiento se realizo con contexto de 1.024 tokens, por lo que el rendimiento en secuencias mas largas no esta garantizado aunque la arquitectura base Qwen3 lo permita.
- Limitaciones de idioma: solo ingles declarado; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea degradado.
- Restricciones de licencia: Apache 2.0, permite uso comercial y modificacion con atribucion; no obstante, al derivar de Qwen3-1.7B, conviene revisar las condiciones del modelo base.
- Caveat de produccion: el modelo tiene solo 2 likes y 2.651 descargas en el Hub, con fecha de creacion en 2026 y actualizacion posterior; es un artefacto de investigacion de un autor individual, sin evaluacion independiente publicada ni benchmarks verificables.
- El nombre del modelo ("Distilled-30B-A3B") puede inducir a confusion: el modelo resultante tiene ~2.031M de parametros, no 30B; el "30B-A3B" hace referencia al profesor MoE.
- No se documentan cuantizaciones oficiales ni resultados de evaluacion en el model card mas alla del conjunto de evaluacion interno de 307 muestras, cuyos resultados no se publican.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Datasets de entrenamiento (prefijo 0xZee en Hugging Face): 0xZee/dataset-CoT-Theoretical-Mechanics-307, 0xZee/dataset-CoT-Linear-Algebra-667, 0xZee/dataset-CoT-Electromagnetism-580, 0xZee/dataset-CoT-Molecular-Biology-71, 0xZee/dataset-CoT-Physiology-114, 0xZee/dataset-CoT-Classical-Mechanics-343, 0xZee/dataset-CoT-Differential-Equations-636, 0xZee/dataset-CoT-Physics-2254, 0xZee/dataset-CoT-Engineering-574, 0xZee/dataset-CoT-mathematics
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios de codigo ni demos adicionales.
