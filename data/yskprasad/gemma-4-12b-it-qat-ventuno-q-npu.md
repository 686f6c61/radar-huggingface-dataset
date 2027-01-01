# yskprasad/gemma-4-12B-it-qat-ventuno-q-npu

## Resumen

`yskprasad/gemma-4-12B-it-qat-ventuno-q-npu` es una conversión del modelo Gemma 4 12B Instruct de Google (pesos QAT de 4 bits) junto con su modelo borrador MTP, compilados para ejecutarse íntegramente en la NPU Hexagon v75 del Arduino Ventuno Q (Qualcomm QCS8275, 16 GB de RAM). La ficha la publica el usuario yskprasad como una conversión independiente, no avalada por Google, Qualcomm ni Arduino.

El objetivo es llevar un modelo de 12.000 millones de parámetros a un dispositivo edge con aceleración NPU, algo que normalmente requiere enlaces cuantizados y un runtime específico del fabricante. El repositorio ocupa 8,8 GB en disco y el modelo consume unos 7,5 GB de RAM en ejecución, con una ventana de contexto de 4.096 tokens y decodificación especulativa mediante el modelo borrador.

Es relevante porque demuestra un flujo completo de extremo a extremo (cuantización QAT, compilación con QAIRT 2.53.0.261127 para Hexagon v75, atención dividida por cabezas y shapes fijos) para ejecutar Gemma 4 en NPU, y porque reporta métricas de fidelidad de la cuantización y velocidades de inferencia reales en placa. No es un modelo utilizable fuera de ese hardware y ese loader.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de Gemma 4 (48 capas decoder); atención con convolución por cabeza y shapes fijos para NPU |
| Parámetros totales | 12B (denominación del modelo; no se detalla el recuento exacto) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantización | Pesos en enteros de 4 bits en bloques de 32 (LPBQ), tabla de embeddings en 16 bits; activaciones en 16 bits; KV cache en 8 bits |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios propios del loader QNN/QAIRT (`gemma4_12b_p01.bin` a `p16.bin`, `gemma4_12b_p17.bin`, `gemma4_12b_draft.bin`, `embedding_uint16_lut.bin`, `final_norm.f32`, `loader.cfg`) más `tokenizer.json` y `chat_template.jinja` |

## Arquitectura y entrenamiento

La arquitectura base es Gemma 4 12B Instruct de Google DeepMind, en su variante QAT entrenada para cuantización a 4 bits en bloques de 32 (LPBQ, el tamaño de bloque para el que Google entrenó el modelo). La conversión no reentrena los pesos: los redistribuye en ficheros binarios por capas (tres capas decoder por fichero en `p01`–`p16`, `p17` para la capa de salida) y los compila con Qualcomm AI Runtime (QAIRT) 2.53.0.261127 para el SoC 82 (Hexagon v75).

Cada fichero `p01`–`p17` contiene tres grafos que comparten un mismo conjunto de pesos, con formas fijas: uno de 128 tokens para procesar prompts, otro de 8 tokens para verificar borradores y otro de 1 token para la generación. La atención se divide en una convolución por cabeza, decisión motivada por los requisitos del NPU. La decodificación especulativa usa un modelo borrador MTP (`gemma4_12b_draft.bin`) derivado de `google/gemma-4-12B-it-qat-q4_0-unquantized-assistant`. La tabla de embeddings se almacena en 16 bits y se resuelve en CPU; `final_norm.f32` se incluye para transferir el estado del modelo al borrador. El texto de chat y el tokenizador se copian sin cambios del modelo original. No se documenta el proceso de entrenamiento, RLHF o DPO en esta información.

## Capacidades

- Generación de texto conversacional e instrucciones en inglés, con plantilla de chat.
- Razonamiento y respuesta a preguntas de conocimiento, con comprensión de contexto de hasta 4.096 tokens.
- Uso de contexto largo moderado: en placa localizó hechos introducidos en prompts de hasta aproximadamente 3.300 tokens en 15 intentos de 15.
- Ejecución local en dispositivo (edge) sin GPU externa, sobre NPU Hexagon.
- Decodificación especulativa opcional mediante el modelo borrador MTP incluido.
- No incluye visión ni audio: las partes multimodal del Gemma 4 original no están en estos ficheros.
- No hay soporte documentado de tool calling/function calling ni de agentes multi-paso en esta conversión.
- Multilingüe: solo inglés declarado.

## Casos de uso

- Asistente conversacional embebido en el Arduino Ventuno Q: el modelo atiende diálogos multi-turno en inglés con su plantilla de chat, sin salida a la nube, aprovechando los 4.096 tokens de contexto y el loader `gemma_chat.py` incluido en el repositorio de GitHub.
- Prototipado de IA en dispositivos edge con límite de memoria: los ~7,5 GB de RAM en uso caben en los 16 GB del QCS8275, permitiendo probar un modelo de 12B en NPU en lugar de modelos mucho menores.
- Respuesta a preguntas sobre documentación local: la prueba de 15/15 hechos en prompts de hasta ~3.300 tokens respalda el uso para consultas sobre textos cortos cargados en el prompt (manuales, fichas de producto, guiones).
- Aplicaciones de robótica o electrónica embebida en Arduino: generación de texto para interfaces de voz/texto en el dispositivo, aunque conviene validar calidad y latencia en placa antes de producción.
- Evaluación de técnicas de inferencia en NPU: comparar decodificación especulativa (≈10 tokens/s) frente a generación sin borrador (≈4,2 tokens/s) en la misma máquina para decidir configuraciones de despliegue.
- Base para conversiones a otros SoC Hexagon: los binarios y el `loader.cfg` sirven como referencia para recompilar Gemma 4 con QAIRT sobre otros chips con NPU Hexagon, ajustando versión de runtime y modelo de SoC.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Perplejidad, pesos originales (PyTorch, 2 textos de ~1.150 tokens) | 33,2 |
| Perplejidad, pesos 4 bits (PyTorch, 8-bit KV cache) | 33,6 |
| Mismo token más probable frente al original | 91,8 % |
| Velocidad de respuesta en placa (con drafting) | ~10 tokens/s |
| Velocidad de respuesta en placa (sin drafting) | ~4,2 tokens/s |
| Lectura de prompt en placa | ~208 tokens/s |
| Tiempo de carga | 45–60 s |
| Recuperación de hechos en prompts de hasta ~3.300 tokens | 15/15 |

Las cifras de perplejidad se midieron en PyTorch con los mismos pesos de 4 bits y KV cache de 8 bits, sin redondear activaciones; es una comprobación pequeña, no un benchmark estándar. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: Arduino Ventuno Q con SoC Qualcomm QCS8275 (Hexagon v75, 16 GB de RAM). Los ficheros no funcionan con Transformers, llama.cpp ni vLLM.
- Almacenamiento: 8,8 GB en disco para el repositorio.
- Memoria: ~7,5 GB de RAM en uso durante la inferencia.
- Runtime: Qualcomm AI Runtime (QAIRT) 2.53.0.261127; otras versiones pueden rechazar los binarios. Las librerías de Qualcomm se descargan aparte por el instalador bajo la licencia de Qualcomm.
- Sistema operativo soportado en la placa: Ubuntu 24.04.
- Despliegue: instalador `./install.sh --chat-only` y loader `venv/bin/python loader/gemma_chat.py -p "..."` del repositorio github.com/yskprasad/gemma4-ventuno-q.
- Latencia y throughput en placa: ~10 tokens/s con decodificación especulativa, ~4,2 tokens/s sin ella, ~208 tokens/s de prefilling y carga de 45–60 s.
- No cabe en GPUs de consumo: requiere la NPU Hexagon objetivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yskprasad/gemma-4-12B-it-qat-ventuno-q-npu | 12B (conversión) | 4.096 | Arduino Ventuno Q (Hexagon v75) | Apache 2.0 | Repo HF, 0 descargas, 0 likes; solo con loader propio |
| google/gemma-4-12B-it-qat-q4_0-unquantized | 12B | no disponible | GPU/CPU genérica | Apache 2.0 (con enlace a licencia Gemma 4) | Modelo base oficial de Google |
| google/gemma-4-12B-it-qat-q4_0-unquantized-assistant | Borrador MTP (tamaño no disponible) | no disponible | GPU/CPU genérica | Apache 2.0 (con enlace a licencia Gemma 4) | Modelo borrador oficial de Google |

No hay en la información proporcionada comparativas de rendimiento frente a otros modelos de 12B (por ejemplo, de la familia Llama o Mistral); no se dispone de datos para hacerla.

## Limitaciones y advertencias

- Dependencia total de hardware: solo funciona en la NPU Hexagon v75 del Arduino Ventuno Q con QAIRT 2.53.0.261127; no es portable a otros equipos ni a Hugging Face Inference Endpoints.
- El loader de GitHub y las librerías de Qualcomm son obligatorios y se distribuyen con sus propias licencias; el instalador las descarga, no se incluyen en el repositorio.
- Idiomas: solo inglés; no hay soporte multilingüe declarado.
- Multimodalidad: visión y audio de Gemma 4 no están incluidos.
- Contexto limitado a 4.096 tokens, notablemente menor que los 128.000 tokens que suele ofrecer la familia Gemma; no sirve para documentos largos.
- Riesgo de alucinación: el autor advierte que el modelo puede afirmar hechos incorrectos con confianza, en particular sobre productos y eventos posteriores a sus datos de entrenamiento.
- Los límites y usos previstos del modelo original de Google aplican; esta conversión es independiente y no está avalada por Google, Qualcomm ni Arduino.
- La fidelidad de la cuantización solo se ha validado con un test pequeño (dos textos, ~1.150 tokens) y una prueba de recuperación de hechos; no hay benchmarks estándar que respalden la calidad en producción.
- Sin histórico de uso (0 descargas, 0 likes) y creado el mismo día de la consulta: no hay evidencia comunitaria de estabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/yskprasad/gemma-4-12B-it-qat-ventuno-q-npu
- Modelo base: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-unquantized
- Modelo borrador MTP: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-unquantized-assistant
- Repositorio del loader: https://github.com/yskprasad/gemma4-ventuno-q
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
