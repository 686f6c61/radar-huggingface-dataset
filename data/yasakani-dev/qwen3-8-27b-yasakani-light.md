# yasakani-dev/Qwen3.8-27B-YASAKANI-light

## Resumen

Qwen3.8-27B-YASAKANI-light es una cuantización del modelo Qwen3.8-27B (27 000 millones de parámetros, familia Qwen3.5) publicada por yasakani-dev, el autor del motor de inferencia local YASAKANI para Windows. El modelo comprime los pesos originales a 8,42 GB mediante un esquema mixto de 2, 3 y 4 bits (2,38 bits por peso de media) con códigos trellis, con el objetivo de que una GPU de 12 GB de VRAM pueda ejecutar un modelo de 27B en local.

La particularidad principal es que los pesos están en un formato propietario de YASAKANI (`.yskn`), de modo que no se pueden cargar con transformers, llama.cpp, vLLM ni SGLang: la única vía de uso es el motor YASAKANI 0.4.1 o superior. El repositorio incluye además un modelo draft (`bdraft2_k8.yskn`) derivado de DFlash 2 para decodificación especulativa, los ficheros de configuración del tokenizer y plantilla de chat originales de Qwen, y un manifiesto de checksums SHA-256.

Es relevante porque demuestra que una compresión agresiva a ~2,4 bpw puede superar en fidelidad a cuantizaciones GGUF del mismo tamaño (KL de 0,0741 frente a 0,0833 de Unsloth UD-IQ2_S), y porque publica métricas de velocidad muy altas en una RTX 5090 gracias a la decodificación especulativa integrada. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.8-27B, familia qwen3_5); cuantización trellis con códigos de 2/3/4 bits |
| Parametros totales | 27 000 millones (modelo base) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 32 768 tokens en la configuración de benchmark (`--max-ctx 32768`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Mixta: 223 matrices a 2 bits, 156 a 3 bits, 21 a 4 bits en el cuerpo (2,38 bpw); embedding de entrada a 3 bits; matriz de salida a 4 bits; caché KV INT8 con escalado por fila (KV5 empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.yskn` propietario de YASAKANI (no compatible con safetensors, GGUF, vLLM, llama.cpp ni transformers); ficheros auxiliares `.shead`, `.bin`, `.json` |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint Qwen3.8-27B de Qwen, no un entrenamiento propio. La conversión aplica cuantización post-entrenamiento con códigos trellis de distintos rangos (K=4 para 2 bits, K=6 para 3 bits, K=8 para 4 bits) y una asignación de bits por tensor registrada en `bits_light.json` para las 402 matrices del modelo. El cuerpo principal usa 2,38 bits por peso de media, mientras que el embedding de entrada y la matriz de salida reciben más precisión (3 y 4 bits respectivamente) por su impacto en la calidad.

El repositorio incorpora un modelo draft pequeño (`bdraft2_k8.yskn`, derivado de z-lab/Qwen3.8-27B-DFlash2) para decodificación especulativa, que acelera la generación al proponer tokens que el modelo grande verifica en paralelo. En GPUs de 12 GB, el fichero `bdraft2_k8.shead` se omite automáticamente para ahorrar 1,3 GiB de VRAM. La caché KV se comprime a INT8 con escalado por fila en formato KV5 empaquetado. No se dispone de información sobre datos de entrenamiento, composición del dataset ni fases de RLHF/DPO, ya que corresponden al modelo base y no se detallan en la información proporcionada.

## Capacidades

- Generación de texto conversacional y modo thinking (razonamiento extendido), heredados del modelo base Qwen3.8-27B.
- Generación y edición de código, con benchmarks internos de edición de código y de ficheros JSONL.
- Edición estructurada de datos: el autor reporta tareas específicas de edición de JSONL y JSONL largo con velocidades superiores a 1 800 tok/s.
- Decodificación especulativa integrada mediante el draft model DFlash 2 incluido en el repositorio.
- Plantilla de chat original de Qwen incluida (`chat_template.jinja`), por lo que conserva el formato de conversación del modelo base.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible; el pipeline declarado es text-generation.
- Capacidades multilingües: no disponibles; no se especifican idiomas soportados.
- Verificación de integridad mediante `yasakani verify` (checksums SHA-256) y `yasakani selfcheck` (salida de referencia generada en RTX 5090).

## Casos de uso

- Ejecución local de un modelo de 27B en GPU de 12 GB: el caso de uso central del repositorio. Un usuario con una RTX 3060 de 12 GB, 4070 de 12 GB o similar puede cargar el modelo con el perfil automático de 12 GB de YASAKANI 0.4.1 y mantener conversaciones multi-turno con hasta 16 384 tokens de contexto en ese perfil.
- Asistente de código en estación de trabajo Windows: el modelo base Qwen3.8-27B está orientado a generación de código; las métricas de edición de código (1 881 tok/s en RTX 5090) lo hacen utilizable para reescritura de ficheros y parches en un IDE, siempre que la integración se haga a través de la CLI o API de YASAKANI.
- Edición masiva de ficheros JSONL: el autor mide 2 115 tok/s en edición de JSONL, lo que permite procesar lotes de registros estructurados (por ejemplo, anotaciones, logs o datasets) en local sin enviar datos a la nube.
- Procesamiento por lotes en local con requisitos de privacidad: al ejecutarse íntegramente en una única GPU y sin dependencia de servicios externos, encaja en flujos donde los datos no pueden salir de la máquina (documentación interna, borradores, extracción de información).
- Prototipado y evaluación de cuantizaciones: investigadores que quieran comparar la fidelidad de un esquema trellis de 2,38 bpw frente a GGUF IQ2 pueden reproducir las métricas de KL y perplejidad publicadas usando `tools/quality/` del repositorio del motor.
- Razonamiento con modo thinking en hardware de gama media: el modelo conserva el modo thinking del base; en el perfil de 12 GB se puede activar, aunque el autor reporta mayor velocidad con thinking desactivado (521,4 tok/s frente a 387,9 tok/s en la RTX 5090).
- Despliegue en un solo equipo Windows sin contenedores: la instalación se reduce a Python 3.10+, el motor YASAKANI y la descarga de los ficheros con `hf download`, lo que simplifica entornos de escritorio frente a stacks tipo vLLM.

## Benchmarks y rendimiento

Calidad frente al modelo original BF16 (20 textos de thinking no usados en la conversión, 20 460 posiciones, RTX 5090, 28 de noviembre de 2026):

| Modelo / motor | Pesos | Cache KV | KL (menor es mejor) | Top-1 | Perplejidad |
|---|---|---|---|---|---|
| YASAKANI max-quality | 15,72 GB | INT8 row-scaled | 0,0040 | 97,31 % | 2,0663 |
| YASAKANI quality | 12,37 GB | INT8 row-scaled | 0,0125 | 95,26 % | 2,0685 |
| YASAKANI fastest | 10,31 GB | INT8 row-scaled | 0,0307 | 93,06 % | 2,0759 |
| YASAKANI lightweight (este modelo) | 8,42 GB | INT8 row-scaled (KV5) | 0,0741 | 89,88 % | 2,1369 |
| llama.cpp, Unsloth UD-IQ2_S | 8,42 GB | FP16 (Q8_0) | 0,0833 | 89,12 % | 2,1862 |
| llama.cpp, GSQ-RCO IQ2_XS | 8,42 GB | FP16 (Q8_0) | 0,1207 | 87,39 % | 2,2288 |

Velocidad en una RTX 5090 (`--max-ctx 32768`, modo ω por defecto, greedy, mediana de 3 ejecuciones):

| Tarea | Lightweight | Fastest | Quality | Max-quality | llama.cpp + DFlash Q4_0 |
|---|---:|---:|---:|---:|---:|
| `yasakani bench`, 4 tareas, sin thinking (tok/s) | 521,4 | 494,3 | 431,7 | 398,8 | 199,0 / 208,6 |
| `yasakani bench`, 4 tareas, con thinking (tok/s) | 387,9 | 426,3 | 353,6 | 315,2 | 179,4 / 170,5 |
| Edición de código (tok/s) | 1 881,5 | 1 969,8 | 1 926,2 | 1 899,1 | 215,1 / 219,5 |
| Edición de JSONL (tok/s) | 2 115,8 | 2 095,9 | 2 074,3 | 2 036,1 | 323,0 / 328,7 |
| Edición de JSONL largo (tok/s) | 1 874,7 | 1 943,4 | 1 928,4 | 1 898,2 | 319,9 / 325,2 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores miden fidelidad respecto al original y velocidad, no precisión en tareas.

## Requisitos de hardware

- VRAM estimada: 12 GB para el perfil automático (verificado bajo simulación de 12 282 MiB, con delta de pico de 11 577 MiB = 11,31 GiB, contexto de 16 384, KV5 empaquetado y `bdraft2_k8.shead` omitido). En GPUs de 16 GB o más se puede cargar también con YASAKANI 0.4.0.
- GPU probada: únicamente RTX 5090. El perfil de 12 GB se validó en la RTX 5090 simulando 12 GB, no en una tarjeta física de 12 GB.
- GPU recomendadas: RTX 5090 (única verificada); el autor orienta el modelo a tarjetas de 12 GB y recomienda el modelo "quality" para GPUs de 24 GB o más y el "fastest" para 16 GB.
- Cabe en GPU de consumo: sí, es el objetivo del repositorio (tarjetas de 12 GB), aunque sin validación en hardware real de 12 GB.
- Opciones de despliegue: exclusivamente el motor YASAKANI 0.4.1 o superior sobre Windows 11 con Python 3.10+. No es compatible con vLLM, llama.cpp, Ollama, TGI, SGLang ni transformers.
- Latencia y throughput: en RTX 5090, 521,4 tok/s de media sin thinking y 387,9 tok/s con thinking en el benchmark de 4 tareas; más de 1 800 tok/s en tareas de edición de código y JSONL. No hay datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pesos | Calidad (KL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YASAKANI-light (este) | 27B | 32 768 (config. de bench) | 8,42 GB, formato `.yskn` | 0,0741 | Apache 2.0 | Solo motor YASAKANI en Windows |
| YASAKANI fastest | 27B | 32 768 (config. de bench) | 10,31 GB, `.yskn` | 0,0307 | Apache 2.0 | Solo motor YASAKANI en Windows |
| YASAKANI quality | 27B | 32 768 (config. de bench) | 12,37 GB, `.yskn` | 0,0125 | Apache 2.0 | Solo motor YASAKANI en Windows |
| llama.cpp Unsloth UD-IQ2_S | 27B | no disponible | 8,42 GB, GGUF | 0,0833 | Apache 2.0 (del base) | llama.cpp y derivados, multiplataforma |
| llama.cpp GSQ-RCO IQ2_XS | 27B | no disponible | 8,42 GB, GGUF | 0,1207 | Apache 2.0 (del base) | llama.cpp y derivados, multiplataforma |

## Limitaciones y advertencias

- Formato propietario: los pesos solo los carga YASAKANI. No se pueden usar con transformers, llama.cpp, vLLM, SGLang ni Ollama, lo que limita la portabilidad y crea dependencia de un único motor.
- Validación de hardware muy estrecha: solo se ha probado en una RTX 5090; el perfil de 12 GB se verificó simulando la VRAM, no en una tarjeta física de 12 GB.
- Plataforma: Windows 11 y Python 3.10+ exclusivamente; no se menciona soporte de Linux ni macOS.
- Pérdida de calidad medible: KL de 0,0741 y 89,88 % de acuerdo top-1 frente al BF16 original. El propio autor indica que el modelo "no es idéntico" al Qwen3.8-27B original y recomienda las variantes de mayor tamaño para uso diario en GPUs de 24 GB o más.
- Las métricas publicadas miden acuerdo con el original en texto de thinking, no precisión en tareas; no hay datos de MMLU, HumanEval ni GSM8K.
- Idiomas soportados no documentados; el comportamiento multilingüe depende del modelo base y no está verificado en esta cuantización.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; son heredados del modelo base Qwen3.8-27B y no se han evaluado específicamente tras la cuantización.
- Licencia Apache 2.0 permite uso comercial, pero el fichero NOTICE del repositorio atribuye autorías (Qwen, z-lab, yasakani-dev) que conviene revisar antes de redistribuir.
- El repositorio ocupa unos 11,0 GB en total y todos los ficheros deben mantenerse juntos en una misma carpeta; la ausencia de cualquiera de ellos (incluido `yasakani.json` o `selfcheck.json`) rompe la verificación.
- Requiere YASAKANI 0.4.1 o superior para el perfil automático de 12 GB; la versión 0.4.0 solo abre los pesos en GPUs de 16 GB o más.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yasakani-dev/Qwen3.8-27B-YASAKANI-light
- Repositorio del motor YASAKANI: https://github.com/yasakani-dev/yasakani
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo draft de origen: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
