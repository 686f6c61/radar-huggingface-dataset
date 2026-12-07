# reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B

## Resumen

Qwen3-1.7B-Distilled-30B-A3B es un modelo de lenguaje causal de aproximadamente 2.031 millones de parametros desarrollado por reaperdoesntknow (Convergent Intelligence LLC: Research Division). Se trata de un proceso de destilacion de conocimiento aplicado sobre Qwen/Qwen3-1.7B, tomando como profesor a Qwen/Qwen3-30B-A3B-Instruct-2507. El objetivo es transferir capacidad de razonamiento estructurado en dominios STEM (matematicas, fisica, ingenieria, biologia) a un modelo pequeno apto para despliegue en el borde.

La innovacion principal no reside en el tamano sino en la metodologia de entrenamiento: destilacion informada por discrepancia (DISC v3), que pondera dinamicamente los tokens de la secuencia segun la divergencia KL profesor-alumno, detecta puntos de pivote del razonamiento mediante un operador de discrepancia discreta y estabiliza las singularidades de alta entropia del alumno antes de calcular la perdida KD. El modelo se entrena sobre 6.122 muestras de chain-of-thought STEM con contexto de 1.024 tokens y precision bf16.

Es relevante porque demuestra que tecnicas de ponderacion estructural del razonamiento pueden mejorar la calidad de las derivaciones en modelos de menos de 2.000 millones de parametros, un regimen donde la destilacion clasica tiende a colapsar la estructura del razonamiento en favor de la fluidez superficial. La licencia Apache 2.0 facilita su uso comercial y su integracion en pipelines de inferencia en dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 causal language model (transformer decoder-only) |
| Parametros totales | 2.031.739.904 (~2.031M) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens (longitud de contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3 con 2.031 millones de parametros, inicializado desde Qwen/Qwen3-1.7B y destilado desde Qwen/Qwen3-30B-A3B-Instruct-2507. El entrenamiento se realizo en una sola epoca sobre 6.122 muestras (5.815 de entrenamiento y 307 de evaluacion) con contexto de 1.024 tokens, precision bf16, optimizador AdamW, learning rate de 1.5e-5 con decaimiento coseno y 30 pasos de warmup, batch efectivo de 8 mediante acumulacion de gradientes y temperatura de destilacion de 2.0.

La innovacion tecnica es la destilacion informada por discrepancia (DISC v3), que combina tres operadores. Primero, una KD ponderada por discrepancia: la divergencia KL por token entre profesor y alumno se trata como una secuencia y se le aplica un operador de discrepancia discreta para identificar saltos locales que corresponden a pivotes del razonamiento (cambios de tecnica, introduccion de lemas, transformaciones no obvias); esos tokens reciben un amplificador de 3.0x cuando superan el umbral media + 2 sigma. Segundo, un suavizado DG-Limit que reemplaza los logits del alumno por una media de vecindad de 3 tokens cuando la entropia supera media + 1 sigma, estabilizando el flujo de gradiente en singularidades. Tercero, una regularizacion por energia de discrepancia (lambda = 0.02) que penaliza la degradacion estructural aunque la perdida media disminuya. La perdida total combina CE ponderada por prueba (peso 0.55, con enfasis que decae de 2.5x a 1.5x) y KD ponderada por discrepancia (peso 0.45).

Los datos de entrenamiento provienen de 10 datasets de chain-of-thought especificos por dominio: fisica (2.254 muestras), algebra lineal (667), electromagnetismo (580), ecuaciones diferenciales (636), ingenieria (574), mecanica clasica (343), mecanica teorica (307), fisica general (2.254), biologia molecular (71) y fisiologia (114), ademas de un dataset de matematicas. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de texto autoregresiva en ingles con enfasis en derivaciones paso a paso.
- Razonamiento matematico estructurado: algebra lineal, ecuaciones diferenciales y matematicas generales.
- Razonamiento fisico: mecanica clasica, mecanica teorica, electromagnetismo y fisica general.
- Razonamiento en ingenieria y biologia (molecular y fisiologia) a partir de los dominios del dataset.
- Produccion de cadenas de razonamiento con estructura de prueba, delimitada por las marcas `Proof:` y `Final Answer:`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente; el entrenamiento enfatiza estructura de derivacion, no orquestacion de herramientas.
- Capacidades multilingues: limitadas al ingles (idioma declarado: en).
- Modo thinking explicito: no disponible; el razonamiento se expresa como texto de prueba, no mediante etiquetas think.
- Vision y audio: no disponibles.

## Casos de uso

- Tutoria STEM automatizada: el modelo puede generar derivaciones paso a paso en fisica y matematicas, con estructura de prueba explicita, adecuado para asistentes educativos que necesitan mostrar el razonamiento y no solo la respuesta final.
- Generacion de soluciones razonadas en algebra lineal: util en plataformas de ejercicios donde se requiere explicar transformaciones matriciales y justificar cada paso con un contexto de 1.024 tokens suficiente para problemas de extension media.
- Preprocesado de problemas de fisica en pipelines de evaluacion: puede integrarse como primer generador de borradores de solucion que luego se validan con un modelo mayor o con un verificador simbolico.
- Asistencia en ingenieria con contexto acotado: para consultas tecnicas de electromagnetismo o mecanica clasica donde la ventana de 1.024 tokens cubre el enunciado y la derivacion, desplegado en entornos de borde por su tamano reducido.
- Generacion de datos sinteticos de chain-of-thought: al estar entrenado con estructura de prueba, puede producir muestras CoT en dominios STEM para aumentar datasets de entrenamiento de otros modelos, con la salvedad de validar la correccion.
- Despliegue en dispositivos con recursos limitados: con ~2.031M de parametros en bf16 (aproximadamente 4 GB de pesos), es viable en GPUs de consumo y en entornos edge para inferencia de baja latencia en tareas de razonamiento acotado.
- Clasificacion y explicacion de errores en resoluciones de estudiantes: el modelo puede generar la derivacion correcta y contrastarla con una resolucion dada, aunque la ventana de contexto limita la longitud de los textos comparados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 4 GB solo para pesos (2.031M parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, alrededor de 5-6 GB para contexto completo de 1.024 tokens.
- En cuantizacion de 8 bits: aproximadamente 2 GB de pesos; en 4 bits: aproximadamente 1 GB, aunque los tipos de cuantizacion no estan documentados en la informacion disponible.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090, A10, L4). Para cuantizacion 4/8 bits, GPUs de 4-6 GB como RTX 3050 o integradas con suficiente memoria compartida.
- Cabe en GPU de consumo: si, en la mayoria de GPUs consumer modernas con 8 GB o mas en bf16, y en GPUs de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag text-generation-inference y endpoints_compatible), y potencialmente llama.cpp/Ollama si se generan pesos GGUF (no confirmado en la informacion).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-1.7B-Distilled-30B-A3B (este) | ~2.031M | 1.024 tokens (entrenamiento) | Apache 2.0 | Hugging Face, transformers, TGI | Destilado STEM con DISC v3 |
| Qwen/Qwen3-1.7B (base) | ~1.700M | contexto nativo de Qwen3 (no disponible en esta ficha) | Apache 2.0 | Hugging Face | Modelo base sin destilacion STEM |
| Qwen/Qwen3-30B-A3B-Instruct-2507 (profesor) | ~30B totales, ~3B activos (MoE) | contexto nativo de Qwen3 (no disponible en esta ficha) | Apache 2.0 | Hugging Face | Modelo profesor, mucho mayor coste de inferencia |
| Destilados STEM de ~1-2B (generico) | ~1-2B | variable | variable | variable | No se dispone de comparativa concreta en la informacion proporcionada |

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; el rendimiento en castellano u otros idiomas no esta validado y probablemente sea deficiente.
- Ventana de contexto de entrenamiento de solo 1.024 tokens: las derivaciones o problemas largos pueden truncarse o degradar la coherencia.
- Entrenado en una sola epoca sobre 6.122 muestras, un volumen reducido que aumenta el riesgo de sobreajuste a los dominios concretos del dataset y de baja generalizacion fuera de ellos.
- Riesgo de alucinacion en pasos intermedios de derivaciones: la ponderacion estructural mejora la forma del razonamiento, pero no garantiza correccion matematica o fisica; se recomienda verificacion externa en produccion.
- Sesgos conocidos: no documentados en la informacion proporcionada; al derivar de Qwen3-1.7B, hereda los sesgos del modelo base, no evaluados aqui.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo se distribuye tal cual.
- El nombre del repositorio incluye "30B-A3B" en referencia al profesor, no al tamano del modelo, lo que puede inducir a confusion sobre los parametros reales (~2.031M).
- No se documentan tipos de cuantizacion ni pesos GGUF oficiales; el despliegue en llama.cpp/Ollama requeriria conversion propia.
- El modelo no declara soporte de tool calling ni de agentes; no debe asumirse para pipelines que dependan de function calling.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Dataset de mecanica teorica: https://huggingface.co/datasets/0xZee/dataset-CoT-Theoretical-Mechanics-307
- Dataset de algebra lineal: https://huggingface.co/datasets/0xZee/dataset-CoT-Linear-Algebra-667
- Dataset de electromagnetismo: https://huggingface.co/datasets/0xZee/dataset-CoT-Electromagnetism-580
- Dataset de biologia molecular: https://huggingface.co/datasets/0xZee/dataset-CoT-Molecular-Biology-71
- Dataset de fisiologia: https://huggingface.co/datasets/0xZee/dataset-CoT-Physiology-114
- Dataset de mecanica clasica: https://huggingface.co/datasets/0xZee/dataset-CoT-Classical-Mechanics-343
- Dataset de ecuaciones diferenciales: https://huggingface.co/datasets/0xZee/dataset-CoT-Differential-Equations-636
- Dataset de fisica: https://huggingface.co/datasets/0xZee/dataset-CoT-Physics-2254
- Dataset de ingenieria: https://huggingface.co/datasets/0xZee/dataset-CoT-Engineering-574
- Dataset de matematicas: https://huggingface.co/datasets/0xZee/dataset-CoT-mathematics
- Papers, blogs o demos adicionales: no disponibles en la informacion proporcionada.
