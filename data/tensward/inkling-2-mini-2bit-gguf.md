# Tensward/Inkling-2-Mini-2bit-GGUF

## Resumen

Inkling-2-Mini 2-bit GGUF es una cuantización agresiva del modelo base Inkling-2-Mini de Thinking Machines, publicada por el usuario Tensward. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 26.070.385.152 parámetros totales, y esta versión comprime los expertos enrutados a 2 bits para que el modelo completo quepa en una GPU de 16 GB o funcione en CPU. Se distribuyen dos variantes con recetas de cuantización distintas: R2C (12,09 GB) y R2D (10,75 GB).

La relevancia de esta ficha radica en que permite ejecutar un MoE de 26B en hardware de consumo, algo imposible con el archivo Q8_0 de referencia (27,82 GB). El autor documenta mediciones propias de calidad (tareas de Python y tool calling) y velocidad (T4, CPU Xeon), lo que facilita la evaluación práctica. La licencia es Apache-2.0, heredada del modelo base.

Ambas variantes son archivos GGUF estándar compatibles con llama.cpp (builds desde b12849) y conservan únicamente el modelo de texto; el proyector de visión no fue probado con estas cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; detalles de capas y atención no disponibles |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | 32k mencionado en las pruebas (16k en el ejemplo de GPU); máximo oficial no disponible |
| Tipos de cuantizacion | GGUF 2-bit: R2C (Q2_K en gate/up de expertos, Q4_0 en down de 24 capas, atención Q8_0, embeddings BF16, salida Q6_K, router F32) y R2D (Q2_K en gate/up, Q4_0 en capas 7-11 y 13-17, Q2_0 en las otras 14, atención Q8_0, embeddings BF16, salida Q6_K, router F32) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un Mixture of Experts con 26.070 millones de parámetros totales. La información proporcionada no detalla el número de parámetros activos, el número de capas, la dimensión de los expertos ni la composición del dataset de entrenamiento. La model card de esta cuantización menciona que los expertos enrutados tienen proyecciones "down" de anchura 1.152, dato que condiciona la receta de cuantización (no es múltiplo de 256 y por tanto no puede usar Q2_K en esas proyecciones).

El proceso de cuantización parte del GGUF en BF16 de ggml-org y aplica `llama-quantize` (commit `103b19e9f` de llama.cpp) con la matriz de importancia de Unsloth. La variante R2D utiliza además un parche opcional de búsqueda de escala ponderada en tiempo de cuantización para los tensores Q2_0 (no publicado), manteniendo el formato Q2_0 estándar. El autor reporta una observación sobre calibración: con la misma receta R2C, la matriz de importancia propia de llama.cpp resolvió 48 de 90 ejecuciones de Python frente a 58 con la de Unsloth, con idéntica divergencia KL (0,044), lo que sugiere evaluar las cuantizaciones por tareas y no solo por KL.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el repo).
- Razonamiento con modo de esfuerzo configurable: los ejemplos usan `--reasoning-effort low` y `--reasoning-budget 1536`; el autor advierte de que `--reasoning-budget 0` provoca bucles en un pensamiento vacío.
- Generación de código: evaluado con 30 tareas de Python difícil con tests unitarios ocultos.
- Tool calling / function calling: evaluado con 24 tareas de llamadas múltiples, esquema estricto y abstención.
- Compatible con endpoints (`endpoints_compatible` en las etiquetas del repo).
- Decodificación especulativa mediante el draft DFlash2 (Q4_K_M o Q8_0) en llama.cpp, con `--spec-type draft-dflash2`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión: el modelo base parece incluir proyector de visión, pero el autor indica que no fue probado con estas cuantizaciones; no debe asumirse su funcionamiento.

## Casos de uso

- Asistentes de código en estaciones de trabajo con GPU de 16 GB: la variante R2C (12,09 GB) deja margen para contexto y se ejecuta íntegramente en una T4 o GPU consumer equivalente, permitiendo autocompletado y generación de funciones sin depender de la nube.
- Agentes con tool calling en producción ligera: las 24 tareas de llamadas múltiples con esquema estricto y abstención obtuvieron 62 y 60 aciertos sobre 72 ejecuciones, lo que respalda su uso en pipelines de agentes que invocan APIs con validación de esquema.
- Despliegue en CPU para entornos sin GPU: la variante R2D responde a 14,5 tok/s en un Xeon Sapphire Rapids de 11 núcleos y lee prompts a unos 55 tok/s, suficiente para asistentes internos, resúmenes o clasificación por lotes.
- Servidor local multiusuario con contexto compartido: el autor midió 6 slots paralelos compartiendo 32k de contexto en una A100 40 GB, un patrón válido para equipos pequeños que necesitan un endpoint compatible con la API de llama.cpp.
- Prototipado y evaluación de modelos MoE: al caber en 16 GB, permite comparar recetas de cuantización (R2C frente a R2D frente a IQ4_NL) sobre las mismas tareas antes de comprometerse con hardware mayor.
- Razonamiento con presupuesto controlado: el modo `--reasoning-effort low` con presupuesto de 1.536 tokens encaja en tareas de análisis y matemáticas donde se quiere acotar coste y latencia, con la decodificación especulativa DFlash2 elevando la velocidad de respuesta de 30,5 a 35,9 tok/s en T4.
- Generación de código en CI/CD: con 58 de 90 ejecuciones correctas en Python difícil, puede usarse como generador de parches candidatos o tests que luego se validan automáticamente, no como sustituto de revisión humana.

## Benchmarks y rendimiento

Calidad medida por el autor: 30 tareas de Python difícil (tests ocultos) y 24 de tool calling difícil, 3 semillas cada una (90 y 72 ejecuciones), temperatura 0,6, top_p 0,95, `--reasoning-effort low --reasoning-budget 1536`, una A100 40 GB con 6 slots paralelos y 32k de contexto compartido.

| Archivo | Tamano | Python dificil (90) | Tool calls (72) | KLD vs Q8_0 (codigo / prosa) |
|---|---|---|---|---|
| Q8_0 (referencia) | 27,82 GB | 60 | 62 | 0 / 0 |
| R2C (este repo) | 12,09 GB | 58 | 62 | 0,044 / 0,057 |
| R2D (este repo) | 10,75 GB | 58 | 60 | 0,069 / 0,100 |
| IQ4_NL (4-bit, escala) | 17,63 GB | 65 | 64 | 0,009 / 0,008 |
| Unsloth UD-Q2_K_XL | 9,14 GB | 52 | 59 | 0,046 / 0,074 |
| ISTA GSQ-RCO Q2_K_XL | 9,79 GB | 58 | 61 | 0,060 / 0,080 |

El autor señala que las diferencias de pocas ejecuciones están dentro del ruido y que la KLD se mide contra Q8_0, no contra BF16. La KLD de los archivos subidos se re-midió: R2C 0,0438 / 0,0574 y R2D 0,0687 / 0,0995 (código / prosa).

Velocidad en una NVIDIA T4 de 16 GB, completamente en la tarjeta:

| Archivo | Prompt 4.096 tokens | Respuesta (llama-bench) | Servidor sin draft → con draft DFlash2 Q4 (4 adelante) |
|---|---|---|---|
| R2C | 528 tok/s | 33,2 tok/s | 30,5 → 35,9 tok/s |
| R2D | 454 tok/s | 30,9 tok/s | 30,7 → 35,4 tok/s |

En CPU (Xeon Sapphire Rapids, 11 núcleos): R2D responde a 14,5 tok/s y lee prompts a unos 55 tok/s; con el draft DFlash2 Q8_0 (8 adelante) las respuestas suben a 14,9-18,9 tok/s frente a unos 14,1 sin él, con mayor ganancia en matemáticas y JSON que en prosa. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: R2C 12,09 GB y R2D 10,75 GB de pesos; con contexto de 16k cabe en 16 GB. Para 32k se sugiere `-ctk q8_0 -ctv q8_0`, medido por el autor solo con otro archivo de tamaño similar.
- GPU recomendadas: NVIDIA T4 16 GB (medida), A100 40 GB (usada para evaluación), cualquier GPU consumer de 16 GB o más (RTX 4080, RTX 4090, RTX 5080/5090). El archivo Q8_0 de referencia (27,82 GB) no cabe en 16 GB.
- CPU: funciona íntegramente en CPU; usar `-t` con los núcleos físicos y `-tb` con todos los hilos. Mantener la build OpenMP por defecto de llama.cpp si se usa modelo draft en CPU (sin ella, el draft se ralentizó a la mitad).
- Opciones de despliegue: llama.cpp (builds desde b12849; `llama-server` y `llama-bench`), con decodificación especulativa DFlash2. No se mencionan vLLM, TGI, Ollama ni otros backends.
- Throughput medido: 528 tok/s de prompt y 33,2 tok/s de respuesta en T4 para R2C; 454 y 30,9 para R2D; 14,5 tok/s en CPU de 11 núcleos. Todas las cifras con una petición a la vez y `--reasoning-effort none`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Python dificil (90) | Tool calls (72) | Tamano | Licencia |
|---|---|---|---|---|---|---|
| Inkling-2-Mini R2C (este repo) | 26,07B (MoE) | 32k en pruebas | 58 | 62 | 12,09 GB | Apache-2.0 |
| Inkling-2-Mini R2D (este repo) | 26,07B (MoE) | 32k en pruebas | 58 | 60 | 10,75 GB | Apache-2.0 |
| Inkling-2-Mini Q8_0 (ggml-org) | 26,07B (MoE) | 32k en pruebas | 60 | 62 | 27,82 GB | Apache-2.0 |
| Inkling-2-Mini IQ4_NL (ggml-org) | 26,07B (MoE) | 32k en pruebas | 65 | 64 | 17,63 GB | Apache-2.0 |
| Unsloth UD-Q2_K_XL | 26,07B (MoE) | no disponible | 52 | 59 | 9,14 GB | Apache-2.0 |
| ISTA GSQ-RCO Q2_K_XL | 26,07B (MoE) | no disponible | 58 | 61 | 9,79 GB | Apache-2.0 |

La comparación se limita a cuantizaciones del mismo modelo base, que es lo documentado. No se dispone de datos para comparar con modelos de otros desarrolladores de tamaño o tarea similares.

## Limitaciones y advertencias

- Solo contiene el modelo de texto: el proyector de visión del modelo base no fue probado y no debe asumirse que funcione.
- La cuantización a 2 bits degrada la calidad frente a 8 bits en KLD (0,044-0,069 en código y 0,057-0,100 en prosa), aunque en las tareas medidas las diferencias quedan dentro del ruido.
- El autor advierte de que `--reasoning-budget 0` provoca bucles en un pensamiento vacío; usar `--reasoning-effort` en su lugar.
- Los benchmarks son propios del autor, con 30 y 24 tareas y 3 semillas; muestras pequeñas y no comparables con suites estándar. No hay datos de MMLU, HumanEval ni GSM8K.
- La matriz de importancia y el parche de escala ponderada de R2D no están publicados; la reproducibilidad exacta de los archivos no está garantizada.
- Idiomas soportados no documentados; el comportamiento multilingüe es desconocido.
- Riesgo de alucinación y sesgos del modelo base no documentados en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero debe conservarse la atribución a Thinking Machines y verificarse las condiciones del modelo base.
- Requiere llama.cpp reciente (desde b12849) y, para decodificación especulativa, el draft DFlash2; no se documenta compatibilidad con otros motores de inferencia.

## Enlaces

- Repositorio de esta cuantización: https://huggingface.co/Tensward/Inkling-2-Mini-2bit-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF BF16 de referencia: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- GGUF con matriz de importancia de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Cuantización ISTA GSQ-RCO: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
