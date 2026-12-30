# skyline624/Seren-SM8550

## Resumen

Seren SM8550 es un conjunto de cuatro variantes experimentales derivadas del modelo vision-lenguaje LFM3-VL-2B de Liquid AI, redistribuidas en formato LiteRT-LM y compiladas para ejecutarse en la NPU Hexagon v73 del SoC Qualcomm SM8550 (Snapdragon 8 Gen 2). El autor, skyline624, parte de la conversión oficial de `litert-community/LFM3-VL-2B-LiteRT` (revisión `f100a8b9ad22625ed5d15c8ca3c521802827e231`) y sustituye el encodeador de visión y, en tres de las variantes, también el decodificador de texto por grafos compilados con QAIRT 2.53.0.261127.

El objetivo es llevar un modelo multimodal de 2.000 millones de parámetros a la NPU de un teléfono, manteniendo una ventana de contexto de 4.096 tokens y cuantización INT4. Cada variante explora una estrategia distinta de cuantización y de compilación: INT4 por bloques con visión en SM8550, INT4 por canal con texto y visión compilados, una versión compacta con menos grafos y una variante que reorganiza las actualizaciones de las cachés K y V mediante `SELECT_V2`.

La relevancia de este repositorio es acotada y debe entenderse como trabajo de ingeniería de despliegue: las variantes son experimentales, no garantizan compatibilidad con LiteRT-LM ni con el dispositivo, y la única prueba en hardware real documentada en la model card (un Galaxy Z Flip5 SM-F731B) falló al crear el contexto QNN con un error de asignación de memoria. Es un punto de partida para quien depure la ejecución de un VLM de 2B en NPU, no un artefacto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador de texto transformer (LFM3-VL-2B) más encodeador de visión, compilados como grafos QNN/HTP para Hexagon v73 (SM8550); no se detalla la arquitectura interna del modelo base en la información disponible |
| Parametros totales | 2B (según la denominación LFM3-VL-2B del modelo base) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | INT4 por bloques (variante `vision-SM8550`); INT4 por canal (variantes `text-vision-SM8550`, `compact-SM8550` y `kvaxis-SM8550`) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (etiqueta `other` en el repo) |
| Formato de pesos | LiteRT-LM (`.litertlm`) con grafos QNN/HTP para SM8550 |

Tabla de artefactos:

| Fichero | Tamano (bytes) | SHA-256 |
|---|---:|---|
| `LFM3-VL-2B_INT4_ctx4096_vision-SM8550.litertlm` | 1.766.457.344 | `045f3135134cc5e2dde61ca33fbad2ab54bbf5233cabeff26c89164c0b00f705` |
| `LFM3-VL-2B_INT4-channel_ctx4096_text-vision-SM8550.litertlm` | 1.953.988.608 | `c12cbdadb89f3dd53261a4a127c7ec5348c1445f839fc6e40d03faa3e9d4ae9e` |
| `LFM3-VL-2B_INT4-channel_ctx4096_compact-SM8550.litertlm` | 1.778.565.120 | `403b5d4b8ca14005bd223021ef683061fc4cc265e59abb903c0270b2876d12fc` |
| `LFM3-VL-2B_INT4-channel_ctx4096_kvaxis-SM8550.litertlm` | 1.778.925.568 | `dcfdf53683acc2d28dd91038c8604b24f292c5b4b729c8dd2f2db715e94f5630` |

Tamano total del repositorio: 7,3 GB.

## Arquitectura y entrenamiento

No se ha publicado información sobre el proceso de entrenamiento del modelo base en el material disponible: ni número de tokens, ni composición del dataset, ni uso de RLHF o DPO. Lo que sí documenta la model card es la cadena de conversión y compilación, que es el objeto real de estas variantes.

En `vision-SM8550`, el decodificador de texto se mantiene cuantizado en INT4 por bloques y el encodeador de visión se reemplaza por una versión compilada para Qualcomm SM8550 con QAIRT 2.53.0.261127, con un resultado de compilación de 694 operaciones delegadas sobre 694; el adaptador de visión permanece en CPU. En `text-vision-SM8550`, el texto se recuantiza de INT4 por bloques a INT4 por canal y tanto el decodificador como el encodeador se precompilan para SM8550 v73. Se confirman 67 grafos: `decode` y `prefill_1` contienen un `DISPATCH_OP` cada uno, y las firmas de prefill de 4 a 1.024 contienen 13 `DISPATCH_OP` y 22 `DYNAMIC_UPDATE_SLICE` fuera de partición.

La variante `compact-SM8550` reduce las firmas de texto a `prefill_16`, `prefill_1` y `decode`, con un componente de texto QNN de 1.112.596.480 bytes frente a 1.287.856.128 bytes en la versión anterior, y 15 grafos Hexagon v73 verificados frente a 67. En `kvaxis-SM8550` se conservan esas tres firmas y la visión, pero las actualizaciones KV de un solo token en `prefill_1` y `decode` se expresan con `SELECT_V2` y máscaras alineadas con los ejes distintos de las cachés K y V, mientras que `prefill_16` permanece mixto. Ninguna de las innovaciones (decodificación especulativa, atención lineal, etc.) se documenta para el modelo base.

## Capacidades

- Generación de texto conversacional a partir del modelo base LFM3-VL-2B.
- Procesamiento de entradas de visión y texto (pipeline multimodal), con el adaptador de visión ejecutándose en CPU.
- Ventana de contexto de 4.096 tokens, gestionada mediante firmas de `prefill` y `decode` compiladas.
- Ejecución orientada a NPU Hexagon v73 (SM8550) y, según la variante, texto en NPU con visión en NPU o CPU.
- Necesidad de un entorno LiteRT-LM con las bibliotecas de Qualcomm compatibles con el dispositivo, no incluidas en el repositorio.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso como agente, ni capacidades de audio.

## Casos de uso

- Validación de despliegue en NPU de telefonía: usar las cuatro variantes como banco de pruebas para comprobar qué combinación de cuantización y firmas de grafo llega a instanciar el contexto QNN en un SM8550 antes de integrar un VLM en una aplicación móvil.
- Aplicaciones de visión en el dispositivo: descripción de imágenes o lectura de documentos procesados localmente con un encodeador de visión compilado para Hexagon v73, sin salida a red.
- Asistente conversacional corto embebido: diálogos de hasta 4.096 tokens ejecutados íntegramente en el terminal, adecuados para tareas de resumen o extracción de campos en vez de conversaciones largas.
- Depuración de cuantización INT4: comparar la variante por bloques (`vision-SM8550`) con las de INT4 por canal para medir el impacto de la recuantización en la precisión de las respuestas sobre el mismo modelo base.
- Reducción de huella en memoria: emplear `compact-SM8550`, que rebaja el componente de texto QNN en torno a un 13,6 % (de 1.287.856.128 a 1.112.596.480 bytes) y pasa de 67 a 15 grafos, como candidata en dispositivos con menos memoria disponible, siempre que se asuma que no ha sido probada en teléfono.
- Estudio de cachés KV en entornos QNN: la variante `kvaxis-SM8550` sirve para evaluar el impacto de expresar las actualizaciones KV unitarias con `SELECT_V2` y máscaras por eje frente a la ejecución mixta de `prefill_16`.
- Reproducibilidad de artefactos: los tamaños y hashes SHA-256 publicados permiten verificar la integridad de cada `.litertlm` en una cadena de compilación o en un pipeline interno de distribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente aporta recuentos de compilación (694 de 694 operaciones delegadas en el encodeador de visión; 67 grafos en `text-vision-SM8550`; 15 grafos en `compact-SM8550`) y la observación de que el probe NPU autónomo produjo las 16 valores esperados en un Galaxy Z Flip5 SM-F731B. No se reportan métricas de calidad (MMLU, HumanEval, GSM8K ni equivalentes) ni de latencia o throughput.

## Requisitos de hardware

- SoC objetivo: Qualcomm SM8550 (Snapdragon 8 Gen 2), NPU Hexagon v73. Las variantes están compiladas específicamente para esa arquitectura y no son portables sin recompilación.
- Huella en almacenamiento: los artefactos ocupan entre 1,77 GB y 1,95 GB cada uno; el repositorio completo suma 7,3 GB.
- Memoria: se requiere un entorno LiteRT-LM con las bibliotecas de Qualcomm compatibles con el dispositivo, no incluidas en el repositorio. En las pruebas documentadas sobre Galaxy Z Flip5 SM-F731B, la creación del contexto QNN falló con código 1002 y señal QnnDsp `0x3ea` (`QNN_COMMON_ERROR_MEM_ALLOC`); la model card aclara que esto no demuestra saturación de la RAM física.
- GPU de escritorio: no disponible. No se documenta ejecución en A100, H100 ni tarjetas RTX; el formato `.litertlm` con grafos QNN no está pensado para ese tipo de hardware.
- Opciones de despliegue: LiteRT-LM con el stack QNN/HTP de Qualcomm. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Destino | Licencia |
|---|---|---|---|---|---|
| skyline624/Seren-SM8550 | 2B | 4.096 | LiteRT-LM + grafos QNN | NPU SM8550 (Hexagon v73) | LFM Open License v1.0 |
| litert-community/LFM3-VL-2B-LiteRT | 2B | no disponible | LiteRT-LM | LiteRT-LM genérico | no disponible |
| LiquidAI/LFM3-VL-2B | 2B | no disponible | no disponible | Inferencia general | LFM Open License v1.0 |

Los tres modelos comparten el mismo backbone de 2B: Seren SM8550 es un derivado de la conversión de litert-community, que a su vez deriva de LFM3-VL-2B de Liquid AI. La diferencia frente a los dos modelos de referencia es el destino de ejecución: aquí los grafos están compilados para SM8550 y las variantes están troceadas por estrategia de cuantización y por conjuntos de firmas. No se dispone de datos de rendimiento comparativos para establecer diferencias de precisión o velocidad entre ellos.

## Limitaciones y advertencias

- Carácter experimental declarado por el autor: los ficheros no garantizan compatibilidad con LiteRT-LM ni con el dispositivo, y la compilación correcta y el recuento de grafos no demuestran ejecución efectiva en NPU ni calidad numérica de las respuestas.
- Validación en dispositivo incompleta: en el Galaxy Z Flip5 SM-F731B las pruebas de texto solo y de texto con visión fallaron durante la creación del contexto QNN (código 1002, señal `QNN_COMMON_ERROR_MEM_ALLOC`).
- La variante `compact-SM8550` no ha sido probada en teléfono, y la variante `kvaxis-SM8550` tiene ejecución y precisión pendientes de verificar en dispositivo.
- Dependencia de bibliotecas propietarias: se exige LiteRT-LM y las bibliotecas de Qualcomm compatibles con el dispositivo, que no se distribuyen en el repositorio.
- Licencia restrictiva: LFM Open License v1.0; deben revisarse sus condiciones antes de uso o redistribución.
- Sin datos de idiomas soportados, sesgos, alucinación ni calidad medida: no se han publicado benchmarks ni caracterizaciones de seguridad en la información disponible.
- Atribución: el modelo original y su licencia corresponden a Liquid AI, y la conversión base a los autores de `litert-community`.
- Ventana de contexto limitada a 4.096 tokens, lo que descarta casos de uso con contexto largo.
- No se documenta soporte de tool calling ni de agentes, por lo que no cabe asumir integración con pipelines que dependan de function calling.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/skyline624/Seren-SM8550
- Modelo base original: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Conversión LiteRT de referencia: https://huggingface.co/litert-community/LFM3-VL-2B-LiteRT
- Revisión concreta de la conversión: https://huggingface.co/litert-community/LFM3-VL-2B-LiteRT/tree/f100a8b9ad22625ed5d15c8ca3c521802827e231
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/LICENSE
