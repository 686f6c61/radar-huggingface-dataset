# prabanta-dev/Qwen3-4B-JNS

## Resumen

Qwen3-4B-JNS es una conversión al formato JNS del modelo Qwen3-4B de Alibaba Cloud (Qwen), realizada por el proyecto Janas (prabanta-dev). No es un modelo nuevo ni reentrenado: son los pesos de Qwen3-4B en cuantización Q4_K_M (procedentes de los GGUF de Qwen y de bartowski) reescritos en el formato binario propio del motor de inferencia Janas-LLM, escrito en C y orientado a equipos convencionales, con o sin GPU. El repositorio incluye además una cabeza EAGLE-3 (de Tencent/AngelSlim) para decodificación especulativa.

El interés de esta ficha es doble: por un lado documenta un modelo denso de 4.000 millones de parámetros con licencia Apache 2.0 y contexto largo, útil para inferencia local; por otro, ilustra un formato de pesos propietario (JNS) que solo puede leer Janas-LLM, lo que limita su portabilidad frente a GGUF. Los archivos ocupan 5,1 GB en total y están pensados para ejecutarse en CPU x86-64 con instrucciones AVX2/AVX-VNNI o mediante Vulkan.

La relevancia actual reside en la optimización para hardware de consumo: el autor publica mediciones en un portátil con Intel Core Ultra 9 185H y 32 GB de RAM donde Janas-LLM alcanza 193 tok/s de lectura de prompt y 27 tok/s de generación, frente a 164 y 18 tok/s de llama.cpp en la misma máquina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B); el repositorio añade una cabeza EAGLE-3 de una capa para decodificación especulativa |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen3-4B) |
| Tipos de cuantizacion | Q4_K_M (archivos `qwen3-4b-q4km.jns` y `qwen3-4b-bq4km.jns`); cabeza EAGLE-3 en Q4_K; matrices down de expertos reordenadas en tres planos de 2 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (modelo base y conversión); la cabeza EAGLE-3 es Apache 2.0 de Tencent; el motor Janas-LLM es GPL-3.0-or-later |
| Formato de pesos | JNS (formato propio de Janas-LLM); solo legible por Janas-LLM |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B, un transformer denso de 4.000 millones de parámetros desarrollado por el equipo Qwen de Alibaba Cloud. Esta ficha no reentrena ni poda nada: cada archivo JNS se obtiene reescribiendo un GGUF ya cuantizado (Qwen3-4B-Q4_K_M de Qwen o Qwen_Qwen3-4B-Q4_K_M de bartowski) mediante la herramienta `gguf2jns`, que reordena los pesos según el orden de lectura de Janas-LLM y conserva los metadatos. La cabeza EAGLE-3 se convierte con `hf2jns_eagle3`, cuantizando a Q4_K la matriz de fusión, la capa y la cabeza de salida, y manteniendo las normas sin cambios.

La innovación técnica destacable no está en el entrenamiento sino en el formato y el motor: las matrices down de los expertos se dividen con `jns_planes` en tres planos de 2 bits, un reordenamiento reversible que reconstruye los pesos cuantizados bit a bit al combinar los tres planos. El repositorio ofrece además dos variantes de cuantización Q4_K_M (la de Qwen y la imatrix de bartowski) y una cabeza EAGLE-3 para decodificación especulativa, que según el autor eleva la generación en chat de 26,8 a 39,9 tok/s en el portátil de referencia. No se dispone de datos sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en modo chat y completado, con el pipeline `text-generation`.
- Razonamiento y matemáticas heredados de Qwen3-4B (no se detallan capacidades específicas en la información disponible).
- Generación de código y soporte de tool calling: no disponible en la información proporcionada para esta conversión.
- Decodificación especulativa mediante cabeza EAGLE-3 (`qwen3-4b-q4km-eagle3.jns`) o mediante un modelo borrador Qwen3-0.6B con la opción `--draft` de Janas-LLM.
- Inferencia local en CPU x86-64 con AVX2, FMA, F16C y AVX-VNNI, y aceleración opcional por GPU integrada Intel Arc vía Vulkan (Mesa 26.1.6).
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente de chat local en portátil: con `janas-chat qwen3-4b` el modelo responde conversaciones multi-turno en CPU a 27 tok/s (39,9 tok/s con la cabeza EAGLE-3), suficiente para uso interactivo sin GPU dedicada.
- Inferencia en equipos sin GPU: el motor Janas-LLM está escrito en C y funciona en CPU x86-64 con instrucciones AVX-VNNI, lo que permite desplegar Qwen3-4B en estaciones de trabajo o portátiles con 32 GB de RAM.
- Procesamiento por lotes de prompts largos: la lectura de 1.024 tokens a 193 tok/s hace viable el análisis de documentos o resúmenes en entornos con recursos limitados.
- Prototipado de aplicaciones de texto en Linux: la instalación mediante `janas-get` y los binarios precompilados para Ubuntu 22.04 y Debian 12+ simplifican la puesta en marcha de un endpoint de generación de texto.
- Evaluación comparativa de motores de inferencia: el repositorio publica cifras frente a llama.cpp en la misma máquina, útil para decidir entre motores en función de la latencia de lectura y escritura.
- Decodificación especulativa en producción local: la cabeza EAGLE-3 incluida permite acelerar la generación en chat sin cambiar de modelo base, con un incremento medido de 26,8 a 39,9 tok/s.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento (no benchmarks de calidad como MMLU o HumanEval) en un portátil con Debian 13, Intel Core Ultra 9 185H, GPU Intel Arc integrada, 32 GB DDR5-5600 y SSD NVMe de 1 TB:

| Prueba (misma máquina) | Janas-LLM | llama.cpp |
|---|---:|---:|
| Lectura de prompt de 1.024 tokens | 193 tok/s | 164 tok/s |
| Escritura (16 tokens) | 27 tok/s | 18 tok/s |
| Escritura en chat con borrador Qwen3-0.6B (`--draft`) | 26,3 tok/s (23,0 sin borrador) | no medido |
| Escritura en chat con cabeza EAGLE-3 | 39,9 tok/s (26,8 sin cabeza) | no medido |
| `qwen3-4b-bq4km.jns`: lectura / escritura | 191 / 26 tok/s | 160 / 18 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está pensado para CPU y GPU integrada. Los archivos Q4_K_M ocupan 2,50 GB cada uno y la cabeza EAGLE-3 0,13 GB.
- GPU recomendadas: no se especifican GPU dedicadas; el autor mide con la GPU integrada Intel Arc del Core Ultra 9 185H mediante Vulkan. No hay datos para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: no disponible como dato medido; por tamaño (2,50 GB en Q4_K_M) es compatible con GPUs de consumo, pero no se han publicado cifras.
- Opciones de despliegue: exclusivamente Janas-LLM (Linux x86-64, binarios para Ubuntu 22.04 y Debian 12+), con `janas-get`, `janas-chat` y `janas-bench`. No es compatible con vLLM, llama.cpp, Ollama ni TGI porque el formato JNS solo lo lee Janas-LLM.
- Latencia y throughput estimados: 193 tok/s de lectura y 27 tok/s de escritura en el portátil de referencia; 39,9 tok/s con la cabeza EAGLE-3 en chat.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-JNS (este) | 4.000 M | no disponible | 193 / 27 tok/s en portátil de referencia (lectura/escritura) | Apache 2.0 | Solo Janas-LLM (formato JNS) |
| Qwen/Qwen3-4B-GGUF | 4.000 M | no disponible | 164 / 18 tok/s en la misma máquina con llama.cpp | Apache 2.0 | GGUF, compatible con llama.cpp, Ollama y otros |
| bartowski/Qwen_Qwen3-4B-GGUF | 4.000 M | no disponible | 160 / 18 tok/s en la misma máquina con llama.cpp | Apache 2.0 | GGUF, compatible con llama.cpp, Ollama y otros |
| AngelSlim/Qwen3-4B_eagle3 | cabeza EAGLE-3 (0,13 GB) | no aplica | Acelera la generación de 26,8 a 39,9 tok/s en Janas-LLM | Apache 2.0 (Tencent) | safetensors, usada por Janas-LLM |

## Limitaciones y advertencias

- Portabilidad nula: los archivos JNS solo los lee Janas-LLM; no funcionan con llama.cpp, vLLM, Ollama ni TGI, lo que obliga a usar el motor del proyecto Janas.
- Licencia del motor: Janas-LLM se distribuye bajo GPL-3.0-or-later; aunque la licencia del motor no se aplica a los archivos de pesos, el uso del software de inferencia sí está sujeto a GPL.
- Sin datos de calidad: no hay benchmarks de precisión (MMLU, HumanEval, GSM8K) en la información disponible; solo mediciones de velocidad.
- Sesgos y alucinaciones: no se documentan sesgos conocidos ni tasas de alucinación en la información proporcionada; son los heredados de Qwen3-4B.
- Idiomas: no se especifican los idiomas soportados.
- Contexto: la longitud de contexto no se indica en el repositorio; debe consultarse en la model card de Qwen3-4B.
- Las cifras de rendimiento proceden de una única máquina (Core Ultra 9 185H, 32 GB) y el propio autor advierte de que en otros equipos variarán.
- La cabeza EAGLE-3 tiene licencia y aviso propios de Tencent (Apache 2.0), distintos del resto del repositorio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario muy limitados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prabanta-dev/Qwen3-4B-JNS
- Motor Janas-LLM (GitHub): https://github.com/prabanta-dev/janas
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- GGUF de Qwen: https://huggingface.co/Qwen/Qwen3-4B-GGUF
- GGUF de bartowski: https://huggingface.co/bartowski/Qwen_Qwen3-4B-GGUF
- Cabeza EAGLE-3: https://huggingface.co/AngelSlim/Qwen3-4B_eagle3
