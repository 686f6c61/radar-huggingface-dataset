# Xylolabs/SingVL_S1_27B-GGUF

## Resumen

SingVL S1 27B GGUF es la versión cuantizada del modelo multimodal SingVL S1 27B desarrollado por inclusionAI, un modelo de decisión (decision model) construido sobre la arquitectura Qwen3.5-27B. A diferencia de un modelo generativo convencional, SingVL está diseñado para responder preguntas con nombre sobre texto o JSON y hasta cuatro imágenes, puntuando etiquetas candidatas en la última posición de entrada mediante atención bidireccional completa y Gated DeltaNet causal. Esta ficha cubre específicamente la cuantización GGUF publicada por Xylolabs, que permite ejecutar el modelo en llama.cpp.

El modelo resuelve tres tipos de tareas: selección entre opciones (Choice, devolviendo probabilidad por candidato), verificación de proposiciones sí/no (Noul) y puntuación en escalas de 2 a 10 niveles (Score). Con 26.895.998.464 parámetros totales (aproximadamente 27B) y licencia Apache 2.0, es relevante para desarrolladores que necesitan clasificación y evaluación multimodal determinista con despliegue local en hardware de consumo.

La cuantización de Xylolabs incluye el decodificador cuantizado más un proyector de visión en F16, con matrices de importancia (imatrix) y métricas de divergencia KL frente al decodificador BF16 original. Está pensada para integrarse en pipelines con llama.cpp b7990 o superior, con soporte de entrada de texto e imagen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en Qwen3.5-27B (atención bidireccional completa + Gated DeltaNet causal) |
| Parámetros totales | 26.895.998.464 (≈27B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 32K (según tabla de hardware de Xylolabs); 16K recomendado en GPU de 24 GB |
| Tipos de cuantización | Q4_K_M, Q6_K, Q8_0 (decodificador); proyector de visión en F16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Tamaños de archivo: Q4_K_M 16.817 GB, Q6_K 22.083 GB, Q8_0 28.596 GB, proyector F16 0.928 GB, imatrix 27.341 MB. Tamaño total del repositorio: 69.1 GB.

## Arquitectura y entrenamiento

SingVL S1 27B se construye sobre Qwen3.5-27B y añade un proyector de visión que procesa hasta cuatro imágenes junto con texto o JSON. El mecanismo de decisión codifica cada pregunta como un prompt completo y puntúa las etiquetas candidatas en la última posición de entrada, combinando atención bidireccional completa con Gated DeltaNet (GDN) causal. El modelo soporta tres modos de decisión: Choice (selección con probabilidad por candidato), Noul (probabilidad de que una proposición sí/no sea verdadera) y Score (probabilidad por nivel en escalas de 2 a 10 niveles y nivel esperado base cero).

La cuantización de Xylolabs omite el componente MTP (multi-token prediction) y el Decision Index requiere el checkpoint original y su código de inferencia. Los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. La model card menciona evaluaciones mediante el adaptador Scheme1 v2 en BF16, pero no detalla el proceso de entrenamiento.

## Capacidades

- Decisión multimodal sobre texto, JSON e imágenes (hasta cuatro imágenes por prompt).
- Modo Choice: selección de una opción entre candidatas con probabilidad asociada.
- Modo Noul: verificación de proposiciones sí/no con probabilidad de verdad.
- Modo Score: puntuación en escalas ordenadas de 2 a 10 niveles con nivel esperado.
- Procesamiento de imagen a texto (pipeline image-text-to-text).
- Soporte de entrada de texto e imagen mediante llama.cpp b7990 o superior (llama-mtmd-cli).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades conversacionales (tag conversational).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Clasificación multimodal de documentos: usar el modo Choice para asignar categorías a imágenes de formularios o capturas, aprovechando el procesamiento de hasta cuatro imágenes por prompt y la salida de probabilidad por candidato para umbralizar decisiones.
- Moderación de contenido visual: emplear el modo Noul para verificar proposiciones sí/no sobre imágenes (por ejemplo, "¿contiene la imagen texto ofensivo?") con una probabilidad calibrada que permita fijar umbrales de revisión humana.
- Evaluación de calidad en pipelines de datos: usar el modo Score para puntuar pares imagen-texto en escalas de 2 a 10 niveles, obteniendo el nivel esperado como métrica continua para filtrar datasets multimodales.
- Verificación de respuestas en sistemas RAG: aplicar Noul para comprobar si un fragmento recuperado respalda una afirmación, con la ventaja de que el modelo puntúa en la última posición de entrada y no genera texto libre.
- Enrutamiento de tickets de soporte con capturas: combinar Choice sobre texto y una imagen adjunta para dirigir incidencias a la cola adecuada, ejecutando la cuantización Q4_K_M en una RTX 4090 con 16K de contexto.
- Control de calidad en inspección visual industrial: puntuar imágenes de producto contra niveles de defecto definidos (Score) en hardware de 24 GB, integrando el GGUF en un servicio llama.cpp local sin dependencia de API externa.
- Anotación asistida de datasets de visión: preetiquetar imágenes con Choice y Score y reservar la revisión humana para los casos de baja probabilidad, reduciendo el coste de anotación.

## Benchmarks y rendimiento

La model card de Xylolabs publica métricas de fidelidad de la cuantización frente al decodificador BF16 original (divergencia KL y acuerdo top-1), no benchmarks de tareas estándar como MMLU o HumanEval:

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Q4_K_M | 16.817 GB | 0.036781 | 94.407% | 0.020147 | 93.618% | 0.018942 | 95.343% | 2/2 |
| Q6_K | 22.083 GB | 0.011689 | 97.436% | 0.003349 | 97.775% | 0.002990 | 98.137% | 2/2 |
| Q8_0 | 28.596 GB | 0.007702 | 98.490% | 0.001606 | 98.716% | 0.001278 | 98.843% | 2/2 |

El modelo base reporta un Public Decision Index 0.3 con panel de texto de 74.50 (140.178 peticiones completadas, 0 errores de inferencia) y panel de visión de 84.496 (12.210 peticiones completadas, 0 errores de inferencia), evaluado con el adaptador Scheme1 v2 en BF16.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ≈17,7 GB con proyector F16; Q6_K ≈23,0 GB; Q8_0 ≈29,5 GB.
- RTX 4090 / RTX 3090 (24 GB): Q4_K_M + proyector F16, contexto 16K.
- RTX 5090 (32 GB): Q6_K + proyector F16, contexto 32K.
- RTX 6000 Ada o 2 × 24 GB (48 GB): Q8_0 + proyector F16, contexto 32K.
- H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), DGX Spark (128 GB unificada), Mac Studio M5 Max (128 GB), GPU única de 141 GB, B200 (192 GB), Mac Studio M5 Ultra (256/512 GB), B300 (288 GB): Q8_0 + proyector F16, contexto 32K.
- Cabe en GPU de consumo: sí, con Q4_K_M en 24 GB (RTX 4090/3090) y Q6_K en 32 GB (RTX 5090).
- Despliegue: llama.cpp b7990 o superior (llama-cli para texto, llama-mtmd-cli para imagen); el tag endpoints_compatible sugiere compatibilidad con endpoints, aunque no se detalla el stack.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SingVL S1 27B (GGUF, Xylolabs) | ≈27B | 32K | Modelo de decisión multimodal | Apache 2.0 | GGUF en HF |
| inclusionAI/SingVL_S1_27B (original) | ≈27B | no disponible | Modelo de decisión multimodal | Apache 2.0 | Checkpoint original en HF |
| Qwen3.5-27B (base) | ≈27B | no disponible | LLM generativo | no disponible | no disponible |

La comparativa con alternativas de la misma categoría (modelos de decisión multimodal) no está disponible en la información proporcionada. El modelo original de inclusionAI es la referencia directa en BF16, y el Qwen3.5-27B es su base arquitectónica, pero no se dispone de datos de rendimiento comparables entre ellos.

## Limitaciones y advertencias

- El modelo está diseñado para tareas de decisión (Choice, Noul, Score), no como generador de texto libre; su uso como chatbot convencional no está soportado por la model card.
- El componente MTP está omitido en la cuantización, y el Decision Index requiere el checkpoint original y su código de inferencia, por lo que las métricas del índice público no son reproducibles solo con los GGUF.
- El proyector de visión se distribuye en F16 (0.928 GB) además del decodificador; hay que cargar ambos archivos con llama-mtmd-cli para entrada de imagen.
- Requiere llama.cpp b7990 o superior; versiones anteriores pueden no soportar la entrada de imagen.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgo de alucinación específico del modelo.
- Licencia Apache 2.0 permite uso comercial con atribución; las modificaciones y atribuciones están en el archivo NOTICE del repositorio.
- El contexto máximo práctico es 32K según la tabla de hardware; en GPU de 24 GB se recomienda 16K.
- La cuantización Q4_K_M presenta una divergencia KL de 0.036781 en WikiText-2 y un acuerdo top-1 del 94.407% frente a BF16; para tareas sensibles a la calibración de probabilidades conviene evaluar Q6_K o Q8_0.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/SingVL_S1_27B-GGUF
- Modelo base original: https://huggingface.co/inclusionAI/SingVL_S1_27B
- Model card del modelo base (pinned): https://huggingface.co/inclusionAI/SingVL_S1_27B/blob/d8282123fdb9a345767477a676bd1e53faded594/README.md
- Código de inferencia del modelo original: https://huggingface.co/inclusionAI/SingVL_S1_27B/tree/d8282123fdb9a345767477a676bd1e53faded594/inference
- llama.cpp b7990: https://github.com/ggml-org/llama.cpp/releases/tag/b7990
- Repositorio de herramientas de cuantización Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
