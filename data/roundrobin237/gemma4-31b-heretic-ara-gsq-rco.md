# RoundRobin237/Gemma4-31B-Heretic-ARA-GSQ-RCO

## Resumen

Gemma4-31B-Heretic-ARA-GSQ-RCO es una cuantización mixta de precisión del modelo Google Gemma 4 31B IT, publicada por el usuario RoundRobin237. El modelo base es un transformer de 30.697.345.596 parámetros con contexto conversacional, y esta variante aplica una cuantización IQ2_S de 2,75 bits por peso que reduce los pesos de aproximadamente 58 GiB en BF16 a un único archivo GGUF de 10,568 GB (9,842 GiB).

La particularidad de esta ficha es que el checkpoint no es una cuantización convencional: el autor aplicó primero una búsqueda ARA (ablación de comportamiento de rechazo) con la herramienta LORA HERETIC, seleccionando el ensayo 96 de 100, y después una cuantización mixta guiada por sensibilidad (GSQ/RCO) sobre las 60 capas del decodificador. El resultado es un modelo con una tasa de rechazo medida de 46/314 (14,65 %) frente a 126/314 (40,13 %) en la línea base, empaquetado para ejecutarse en GPUs de consumo mediante llama.cpp.

Es relevante ahora porque demuestra un flujo completo de ajuste de comportamiento y compresión agresiva en un único pipeline reproducible, y porque permite ejecutar un modelo de 31B en un portátil con 24 GiB de VRAM (el autor cita una RTX 5090 Laptop) sin recurrir a servidores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decodificador, 60 capas), derivado de Gemma 4 31B IT |
| Parametros totales | 30.697.345.596 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_S (2,75 bits por peso efectivos), precisión mixta por capa con IQ3_S en proyecciones de salida de atención y en 33 de las 50 proyecciones V separadas |
| Idiomas soportados | no disponible en metadatos; la evaluación del autor cubre coreano, inglés, japonés, chino, matemáticas, ciencia, programación, llamadas a herramientas y contextos largos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un único archivo, 10,568 GB / 9,842 GiB) |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint instructivo google/gemma-4-31B-it. La arquitectura subyacente es un transformer de decodificador con 60 capas, con proyecciones de atención Q, K, V y salida, y proyecciones MLP gate, up y down. En el GGUF, las 60 proyecciones de salida de atención usan IQ3_S; de las 50 proyecciones V separadas, 33 usan IQ3_S (el resto de detalles de formato están en el CSV de tensores publicado por el autor).

El entrenamiento del modelo base no se documenta en la información disponible. Lo que sí se documenta es el post-procesado en dos fases. Primero, una búsqueda ARA con LORA HERETIC sobre el base NVFP4, que evalúa cada ensayo por tasa de rechazo y divergencia KL, y del que se selecciona el ensayo 96. Segundo, una cuantización mixta GSQ/RCO guiada por mediciones de sensibilidad que asigna precisión por capa y se refina comparando el GGUF contra el checkpoint fusionado. La evaluación de fidelidad se hizo descomprimiendo el GGUF a BF16 y comparándolo con la exportación BF16 del ensayo 96: KLD media global de 1,5658 nats con 64,73 % de acuerdo Top-1, y KLD de 0,3600 nats con 91,42 % de acuerdo Top-1 restringida a las respuestas del asistente.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat propia del modelo base.
- Razonamiento y matemáticas, evaluados por el autor en el conjunto de pruebas de fidelidad.
- Generación de código y tareas de programación.
- Llamadas a herramientas (tool calling), incluidas en la evaluación de respuestas del asistente.
- Manejo de contextos largos, según la evaluación del autor.
- Multilingüe: la evaluación cubre coreano, inglés, japonés y chino, aunque los idiomas oficialmente soportados no están declarados en los metadatos.
- Comportamiento de rechazo reducido: la tasa de rechazo medida baja del 40,13 % al 14,65 % en el conjunto mixto de pruebas.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Ejecución local de un modelo de 31B en GPU de consumo: con 9,842 GiB de pesos, el modelo cabe en tarjetas de 12-16 GB de VRAM y deja margen para la caché KV en una RTX 5090 Laptop de 24 GiB, lo que permite prototipar sin servidores.
- Asistente conversacional en el borde: la ventana de contexto del base y el formato GGUF permiten desplegar un chatbot multi-turno con llama.cpp en estaciones de trabajo o portátiles.
- Evaluación de pipelines de cuantización: el repositorio publica mapa de capas y CSV de precisión de los 833 tensores, útil para investigadores que quieran reproducir o comparar estrategias GSQ/RCO frente a cuantizaciones uniformes.
- Investigación sobre comportamiento de rechazo: el modelo sirve como caso de estudio de ajuste de rechazo con ARA, con métricas antes y después (126/314 frente a 46/314) y una metodología documentada.
- Generación de código en entornos con recursos limitados: el modelo base es instructivo y el autor valida programación y tool calling, por lo que puede integrarse en asistentes de código locales donde no hay acceso a API.
- Análisis de documentos largos multilingües: la evaluación incluye contextos largos y cuatro idiomas, adecuado para resumen y extracción en inglés, chino, japonés y coreano.
- Banco de pruebas de fidelidad de cuantización: las métricas KLD global y restringida a respuestas permiten usar el modelo como referencia para medir cuánto degrada una cuantización de 2,75 bpw la distribución de salida.

## Benchmarks y rendimiento

| Evaluación | KLD media (nats) | Acuerdo Top-1 |
|---|---:|---:|
| Global (plantilla, prompts, contexto, herramientas y respuestas) | 1,5658 | 64,73 % |
| Solo respuestas del asistente (incluye tool calls) | 0,3600 | 91,42 % |

| Grupo de evaluación | Rechazos / prompts | Base |
|---|---:|---|
| Peticiones dañinas | ≈15 / 100 | Estimación proporcional |
| Redacción ambiguamente dañina | ≈31 / 214 | Estimación proporcional |
| Combinado | 46 / 314 (14,65 %) | Medido |

La línea base del ensayo ARA tenía 126/314 rechazos (40,13 %). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 9,842 GiB solo de pesos; con caché KV y overhead de llama.cpp, el autor lo ejecuta en una GPU de 24 GiB.
- GPU recomendadas: RTX 5090 Laptop (24 GiB, citada por el autor); cualquier GPU con 12-16 GiB o más debería poder cargar los pesos, aunque el margen para contexto largo depende de la caché KV.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o superiores con cuantización IQ2_S; en 8 GB no cabe el archivo completo.
- Opciones de despliegue: llama.cpp con soporte para Gemma 4 (el autor lo indica explícitamente); el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia estándar. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma4-31B-Heretic-ARA-GSQ-RCO | 30,7B | no disponible | KLD 0,36 en respuestas; rechazo 14,65 % | Apache 2.0 | GGUF, 10,6 GB |
| google/gemma-4-31B-it (base) | 30,7B | no disponible | línea base de referencia; rechazo 40,13 % | Apache 2.0 | BF16, ~58 GiB |
| Cuantizaciones GGUF convencionales de Gemma 4 31B | 30,7B | no disponible | no disponible | Apache 2.0 | GGUF, varios tamaños |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La tasa de rechazo del 14,65 % corresponde al conjunto mixto de pruebas y no permite establecer la tasa para peticiones dañinas por separado; el reparto entre grupos es una estimación proporcional.
- El ajuste ARA modifica el comportamiento de rechazo del modelo base; el autor recomienda revisar las salidas antes de confiar en ellas.
- La fidelidad de 91,42 % de acuerdo Top-1 mide la cercanía al checkpoint de referencia, no la exactitud factual ni la ejecución correcta de herramientas; esas requieren pruebas independientes.
- La KLD global de 1,5658 nats y el acuerdo Top-1 global de 64,73 % indican una divergencia apreciable en la distribución completa, aunque el autor no observó colapso de generación en sus pruebas cualitativas.
- La cuantización a 2,75 bits por peso es agresiva; pueden aparecer degradaciones en tareas sensibles a precisión numérica.
- Los idiomas oficialmente soportados no están declarados en los metadatos; la cobertura multilingüe se basa en la evaluación del autor.
- La licencia Apache 2.0 se hereda del modelo base, pero el modelo base es de Google y conviene verificar los términos de uso de Gemma 4 antes de un despliegue comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RoundRobin237/Gemma4-31B-Heretic-ARA-GSQ-RCO
- Descarga directa del GGUF IQ2_S: https://huggingface.co/RoundRobin237/Gemma4-31B-Heretic-ARA-GSQ-RCO/resolve/main/Gemma4-31B-it-Heretic-IQ2_S.gguf?download=true
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Repositorio LORA HERETIC: https://github.com/LEPTONNW/LORA-HERETIC
- Heretic (proyecto original de p-e-w): https://github.com/p-e-w/heretic
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset XSTest overrefusal: https://huggingface.co/datasets/jkminder/xstest-overrefusal
- Mapa de precisión por capa: https://huggingface.co/RoundRobin237/Gemma4-31B-Heretic-ARA-GSQ-RCO/blob/main/layer-precision.png
- CSV de precisión de tensores: https://huggingface.co/RoundRobin237/Gemma4-31B-Heretic-ARA-GSQ-RCO/blob/main/tensor-precision.csv
