# Thox-ai/ThoxNano-135M

## Resumen

ThoxNano-135M es un ajuste fino (fine-tune) del modelo base HuggingFaceTB/SmolLM-135M, desarrollado por Thox-ai para su plataforma de dispositivos THOX, concretamente para el nivel ThoxKey. Se trata de un LoRA de rango 32 entrenado sobre un corpus propio de 982 ejemplos de chat, uso de herramientas y factualidad, fusionado posteriormente en los pesos base. El resultado es un modelo de 134,5 millones de parametros orientado a inferencia en el dispositivo (on-device) y a despliegues locales de muy bajo consumo de recursos.

El modelo se distribuye en dos formatos: pesos safetensors (269 MB) y una cuantizacion GGUF Q4_K_M de solo 105 MB, ademas de un Modelfile para Ollama. Esta pensado para el paradigma local-first que promueve el autor: el modelo corre en hardware modesto y, en el nivel ThoxKey, la computacion la realiza un equipo anfitrion conectado a una malla (mesh) que ademas suministra los hechos mediante la capa de servicio. Por tanto, los pesos por si solos no son una fuente fiable de datos factuales.

Su relevancia es acotada pero clara: es un ejemplo de modelo ultracompacto para entornos con restricciones severas de memoria y latencia, y sirve como referencia de hasta donde llega un transformer de 135M ajustado con un corpus muy pequeno. Los resultados publicados por el autor (GSM8K 1,3%, MATH 2,0%, ARC-Challenge 24,0%) sitúan sus capacidades de razonamiento en niveles muy bajos, y el propio autor indica que no soporta tool calling nativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM-135M) |
| Parametros totales | 134.515.008 (135M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (105 MB), q4 (105 MB); pesos safetensors en precision original (269 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF, Modelfile de Ollama |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base SmolLM-135M: un transformer decoder-only de 135 millones de parametros. Sobre el se aplico un ajuste fino mediante LoRA de rango 32, entrenado con un corpus elaborado por THOX de 982 ejemplos que combinan conversacion, uso de herramientas y factualidad. Los adaptadores LoRA se fusionaron en los pesos base, de modo que el repositorio contiene los pesos completos resultantes, no los adaptadores por separado. El repositorio incluye tambien la plantilla de chat (`chat_template.jinja`) y los ficheros de configuracion y generacion.

No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. El autor menciona una evaluacion de factualidad propia (GATE49, 23/49 en el conjunto de desarrollo, media 3,0/5 y 10 fallos graves) que mide la capacidad de abstenerse cuando no se conoce la respuesta. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, con un estilo de respuesta breve.
- Razonamiento aritmetico y matematico muy limitado: GSM8K 1,3% y MATH niveles 1-4 2,0%.
- Razonamiento de sentido comun y conocimiento general basico: ARC-Challenge 24,0%.
- No soporta tool calling ni function calling nativo (el modelo de Ollama no declara la capacidad de herramientas).
- No dispone de modo de pensamiento (thinking mode) ni de etiquetas think.
- Sin capacidades de vision, audio ni multimodalidad.
- Multilingue: no, solo ingles.
- Orientado a abstenerse cuando no conoce un hecho, segun el diseno del corpus de entrenamiento (factualidad), aunque con resultados limitados.

## Casos de uso

- Asistente conversacional embebido en dispositivos de muy baja memoria: con 105 MB en Q4_K_M cabe en microcontroladores de gama alta, routers o dispositivos IoT que necesiten respuestas de texto simples sin conexion.
- Clasificacion y etiquetado de texto ligero: el modelo puede usarse para tareas de categorizacion de frases cortas en pipelines locales donde la latencia y el consumo importan mas que la precision.
- Generacion de respuestas plantilla en interfaces de voz o chat de dispositivos: respuestas cortas (mediana de 102-110 tokens en GSM8K y ARC) adecuadas para turnos breves.
- Filtrado y preprocesado en el borde (edge): deteccion de intenciones o normalizacion de entradas antes de enviar la peticion a un modelo mayor en la nube.
- Prototipado y docencia: modelo de juguete para experimentar con fine-tuning LoRA, cuantizacion GGUF y despliegue en Ollama sin coste de GPU.
- Despliegue en malla con host anfitrion (nivel ThoxKey): el dispositivo cliente ejecuta el modelo y un equipo conectado aporta computacion y hechos mediante la capa de servicio, util para asistentes locales con datos inyectados.
- Pruebas de regresion de infraestructura: sirve como modelo de referencia minimo para validar pipelines de inferencia (Ollama, llama.cpp) antes de desplegar modelos mayores.

## Benchmarks y rendimiento

Resultados publicados por el autor en la evaluacion estandar THOX (una ejecucion el 2026-12-13, 150 items por conjunto, Ollama 0.40.22, sin modo de pensamiento, semilla por item, prompt de sistema plano):

| Test | Base (SmolLM-135M) | ThoxNano-135M |
|---|---|---|
| GSM8K accuracy | no medido | 1,3% |
| MATH L1-4 accuracy | no medido | 2,0% |
| ARC-Challenge accuracy | no medido | 24,0% |
| GSM8K mediana de tokens de respuesta | no medido | 102 |
| MATH mediana de tokens de respuesta | no medido | 4.096 |
| ARC mediana de tokens de respuesta | no medido | 110 |

El autor advierte que los conjuntos son pequenos (±4 puntos a 150 items, ±7 a 50) y medidos en un solo PC, por lo que diferencias cercanas deben tratarse como empates. No se han publicado resultados de benchmarks estandar adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en Q4_K_M (105 MB de pesos mas overhead de contexto y runtime); en torno a 300-600 MB con pesos safetensors en FP16/FP32.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo es viable incluso en CPU. Una RTX 4090 o A100 esta sobredimensionada para este modelo.
- Cabe en GPU consumer: si, en practicamente todas, incluidas GPUs integradas y dispositivos de placa unica.
- Opciones de despliegue: Ollama (probado con la version 0.40.22), llama.cpp, y cualquier runtime compatible con GGUF; los pesos safetensors permiten transformers.
- Latencia y throughput: no disponibles de forma medida; por el tamano, se espera latencia de milisegundos por token en CPU y muy alta concurrencia en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxNano-135M | 135M | no disponible | GSM8K 1,3%; ARC-C 24,0% | Apache-2.0 | Hugging Face, Ollama |
| SmolLM-135M (base) | 135M | no disponible en esta ficha | no medido por el autor | Apache-2.0 | Hugging Face |
| SmolLM2-135M | 135M | no disponible en esta ficha | no disponible en esta ficha | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B | 500M | no disponible en esta ficha | no disponible en esta ficha | Apache-2.0 | Hugging Face |

La comparacion se limita a la familia SmolLM por ser el origen directo del modelo; no se dispone de resultados del base en la misma evaluacion, por lo que no es posible cuantificar la mejora del ajuste fino. Los modelos de 500M como Qwen2.5-0.5B ofrecen mas capacidad a costa de un tamano aproximadamente cuatro veces mayor.

## Limitaciones y advertencias

- Razonamiento muy debil: GSM8K 1,3% y MATH 2,0% lo inhabilitan para tareas aritmeticas o matematicas reales.
- Riesgo alto de alucinacion: el propio autor indica que los pesos por si solos no son una fuente fiable de hechos de THOX y que se requiere grounding desde la capa de servicio.
- Sin soporte de tool calling ni function calling nativo, lo que limita su uso en agentes.
- Solo ingles; sin capacidades multilingues.
- Contexto no documentado; no debe asumirse una ventana larga.
- Entrenado con un corpus muy pequeno (982 ejemplos), lo que reduce la generalizacion y aumenta el riesgo de sobreajuste al estilo del corpus.
- Evaluacion de factualidad (GATE49 23/49, 10 fallos graves) insuficiente para usos donde la exactitud sea critica.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion; verificar terminos del texto de licencia del repositorio.
- Benchmarks medidos en un unico PC y con conjuntos pequenos; tratar las cifras como orientativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxNano-135M
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM-135M
- Ejecucion en Ollama: `ollama run Thox-ai/thoxnano-135m`
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
