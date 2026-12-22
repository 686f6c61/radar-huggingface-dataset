# prithivMLmods/NVIDIA-Nemotron-3.5-Decision-8B-GGUF

## Resumen

NVIDIA-Nemotron-3.5-Decision-8B es un modelo denso de 8.489.553.920 parámetros (8,49B) desarrollado por NVIDIA Corporation y publicado el 15 de diciembre de 2026 como pesos abiertos. No es un generador de texto libre: es un modelo de decisión y clasificación estructurada que recibe un contexto de evidencia (`state`, en texto o JSON) junto con hasta 512 preguntas estructuradas de tipo `choice`, `noul` (booleana) o `score` (ordenada), y devuelve logits de opción, probabilidades y puntuaciones de confianza en un único forward pass.

Está construido sobre un backbone Transformer Ministral 3 con atención bidireccional (`nvidia/Nemotron-Labs-Diffusion-8B`) y ajustado con supervisión sobre más de 19 millones de ejemplos de decisión en inglés y multilingüe. Su ventana de contexto alcanza 131.072 tokens y soporta dos modos de operación: modo de precisión por pregunta (`state_sees_own_question`) y modo de rendimiento con estado compartido (`state_sees_no_questions`).

La relevancia práctica es que sustituye a un LLM generativo en tareas de enrutamiento de modelos, selección de herramientas, triaje y comprobaciones de políticas, con un coste de inferencia mucho menor y salidas deterministas y estructuradas. Esta ficha cubre la redistribución GGUF de `prithivMLmods`, que añade el endpoint `/v1/systemone` de llama.cpp y cuantizaciones desde BF16 hasta Q3_K_M y NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención bidireccional (backbone Ministral 3, `nvidia/Nemotron-Labs-Diffusion-8B`) |
| Parametros totales | 8.489.553.920 (8,49B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | BF16, NVFP4, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q3_K_L, Q3_K_M |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | OpenMDW License Agreement v1.1 |
| Formato de pesos | GGUF (repo de 66,1 GB); el modelo base se distribuye en BF16 y NVFP4 |

## Arquitectura y entrenamiento

El modelo parte de un backbone Transformer Ministral 3 con atención bidireccional, no de una arquitectura de difusión iterativa ni de un decoder autorregresivo clásico. El ajuste se realizó mediante supervisión fina (SFT) sobre más de 19 millones de ejemplos de decisión en inglés y multilingüe. No se documenta en la información disponible el uso de RLHF, DPO u otras fases de alineación posteriores.

La innovación técnica principal es el formato de interacción: en lugar de generar texto, el modelo procesa un `state` (texto o JSON) y un conjunto de hasta 512 preguntas estructuradas, y emite logits, probabilidades y confianza en un solo forward pass. Esto elimina la decodificación autoregresiva y el riesgo de alucinación en la salida. El modelo admite dos modos: `state_sees_own_question`, donde cada pregunta ve su propio estado para maximizar precisión, y `state_sees_no_questions`, donde el estado se comparte entre preguntas para maximizar throughput. La inferencia se soporta vía Transformers (>=5.23.0 con `trust_remote_code=True`), vLLM, SGLang (`/v1/systemone` y `/v1/decisions`) y llama.cpp con el endpoint `/v1/systemone`.

## Capacidades

- Clasificación estructurada de opciones múltiples (`choice`), preguntas booleanas (`noul`) y puntuaciones ordenadas (`score`).
- Procesamiento de hasta 512 preguntas estructuradas por petición sobre un mismo contexto.
- Salida de logits de opción, probabilidades y puntuaciones de confianza en un único forward pass.
- Modo de precisión por pregunta y modo de throughput con estado compartido.
- Soporte de contexto en texto plano o JSON como evidencia (`state`).
- Capacidades multilingües además del inglés.
- Integración con APIs de decisión: `/v1/systemone` en llama.cpp, SGLang y vLLM.
- No es un modelo generativo: no produce texto libre, código ni razonamiento en cadena.

## Casos de uso

- Enrutamiento de modelos (model routing): dado un prompt de usuario como `state`, el modelo evalúa preguntas `choice` sobre qué modelo o proveedor debe atender la petición, devolviendo probabilidades por opción en un solo paso y con coste muy inferior al de un LLM generativo.
- Selección de herramientas en agentes: con la descripción de las herramientas disponibles y la consulta del usuario como `state`, se formulan preguntas `choice` o `noul` para decidir qué función invocar y si es necesario invocar alguna, evitando la generación de JSON libre.
- Triaje de tickets de soporte: clasificación de mensajes de clientes en categorías y prioridades mediante preguntas `score` ordenadas, aprovechando el contexto de 131.072 tokens para incluir historiales largos de conversación.
- Comprobaciones de políticas y guardarraíles: evaluación booleana (`noul`) de si una entrada cumple una política de contenido o de seguridad, con puntuación de confianza para escalar los casos dudosos a revisión humana.
- Filtrado y moderación a gran escala: procesamiento de hasta 512 preguntas por petición en modo `state_sees_no_questions` para clasificar lotes de contenidos con el mismo estado compartido, maximizando throughput.
- Evaluación de calidad en pipelines de datos: puntuación ordenada (`score`) de respuestas candidatas o de fragmentos de un dataset para seleccionar los mejores ejemplos antes del entrenamiento.
- Decisión en sistemas de recomendación o ranking: comparación de opciones candidatas mediante preguntas `choice` y uso de los logits como señal de ranking.

## Benchmarks y rendimiento

Los resultados publicados corresponden al hermano NVFP4 evaluado en modo throughput (`state_sees_no_questions`):

| Benchmark | Resultado |
|---|---|
| Artificial Analysis Decision Index v2.1 | 66 |
| When2Call (dentro del Decision Index v2.1) | 95% |
| Decision Index 0.4.1 (Full score) | 56,53 |
| Decision Index 0.4.1 (índice público) | 70,61 |

No se han publicado resultados de benchmarks para esta redistribución GGUF concreta en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según el fichero GGUF: BF16 ~17 GB, NVFP4 ~7,1 GB, Q8_0 ~9,03 GB, Q6_K ~6,97 GB, Q5_K_M ~6,06 GB, Q5_K_S ~5,92 GB, Q4_K_M ~5,2 GB, Q3_K_L ~4,57 GB, Q3_K_M ~4,24 GB.
- GPU recomendadas: NVIDIA Ampere o superiores para BF16 y cuantizaciones GGUF estándar; NVIDIA Blackwell (RTX Pro 6000, serie RTX 50, B200, B300) para el formato NVFP4 con el motor de inferencia adecuado.
- Cabe en GPU de consumo: sí, con Q4_K_M (~5,2 GB) o Q5_K_M (~6,06 GB) en tarjetas de 8 GB o más; Q3_K_M (~4,24 GB) en tarjetas de 6 GB.
- Opciones de despliegue: llama.cpp (`llama-server` con endpoint `/v1/systemone`), vLLM, SGLang (`/v1/systemone` y `/v1/decisions`), Transformers >=5.23.0 con `trust_remote_code=True`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables de la misma categoría (modelos de decisión estructurada) en la información proporcionada. Como referencia del mismo autor y familia, el modelo base `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16` comparte arquitectura y parámetros (8,49B) pero se distribuye en BF16 sin cuantizar, mientras que esta redistribución añade GGUF y NVFP4 para inferencia local.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Decision-8B-GGUF (esta ficha) | 8,49B | 131.072 | OpenMDW 1.1 | GGUF (BF16 a Q3_K_M, NVFP4) |
| NVIDIA-Nemotron-3.5-Decision-8B-BF16 (base) | 8,49B | 131.072 | OpenMDW 1.1 | BF16 |
| Alternativas de modelos de decisión | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo no genera texto libre ni código: solo devuelve logits, probabilidades y confianza sobre preguntas estructuradas. No debe usarse como chatbot ni como generador.
- El riesgo de alucinación se reduce al no haber decodificación autoregresiva, pero la calidad depende de la formulación de las preguntas y de la evidencia en `state`.
- El límite de 512 preguntas por petición y el contexto de 131.072 tokens acotan el volumen de decisión por llamada.
- La tarjeta declara inglés y multilingüe, pero no detalla la lista de idiomas ni su cobertura; conviene validar el rendimiento en el idioma objetivo antes de producción.
- La licencia OpenMDW v1.1 debe revisarse para uso comercial; no se detallan en la información disponible las restricciones concretas.
- El formato NVFP4 requiere hardware Blackwell y soporte del motor de inferencia; en GPUs anteriores hay que usar las cuantizaciones GGUF estándar.
- El repo GGUF ocupa 66,1 GB en total por incluir todas las cuantizaciones; descargar solo el fichero necesario.
- La redistribución GGUF es de `prithivMLmods`, no de NVIDIA; para producción conviene contrastar con el modelo base oficial.

## Enlaces

- Hugging Face (esta redistribución GGUF): https://huggingface.co/prithivMLmods/NVIDIA-Nemotron-3.5-Decision-8B-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Backbone: `nvidia/Nemotron-Labs-Diffusion-8B` (referenciado en la model card)
