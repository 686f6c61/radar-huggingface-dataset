# prabanta-dev/Qwen3.5-4B-JNS

## Resumen

Qwen3.5-4B-JNS es una conversión al formato JNS del modelo Qwen3.5-4B de Alibaba Cloud (equipo Qwen), realizada por el proyecto Janas (prabanta-dev) para su motor de inferencia Janas-LLM, escrito en C y orientado a ordenadores convencionales con o sin GPU. El archivo es una reescritura del GGUF Q4_K_M producido por unsloth, sin reentrenamiento ni poda: se conservan metadatos y tipos de tensor, y el motor ofrece logits idénticos a los del GGUF original.

El modelo base es un transformer denso de 4.2B parámetros con arquitectura `qwen35`, cuantizado en Q4_K_M y empaquetado en un único archivo de 2.74 GB que se carga completo en memoria (2.8 GB). La ficha se centra en el uso local en CPU o en GPU integrada: el autor reporta 328 tok/s de lectura de prompt y 21.4 tok/s de generación en un portátil con Intel Core Ultra 9 185H, Arc integrada y NPU, frente a 182 y 16.4 tok/s con llama.cpp en la misma máquina.

Su relevancia es de nicho: no es un modelo nuevo ni una variante afinada, sino un artefacto de despliegue para Janas-LLM. Solo ese motor lee el archivo; no es intercambiable con llama.cpp, Ollama ni vLLM. En esta conversión el modelo es solo texto: el codificador de imagen (`mmproj`) no se ha convertido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, arquitectura `qwen35` |
| Parametros totales | 4.2B |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (heredada del GGUF de unsloth) |
| Idiomas soportados | no disponible (la model card no los enumera) |
| Licencia | Apache 2.0 |
| Formato de pesos | JNS (formato propio de Janas-LLM); origen GGUF Q4_K_M |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B es un transformer denso de 4.2B parámetros identificado en la model card con la arquitectura `qwen35`. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF, DPO u otras fases de alineamiento.

La intervención de este repositorio es exclusivamente de formato: `gguf2jns` reescribe el GGUF `Qwen3.5-4B-Q4_K_M.gguf` (revisión `e87f176479d0` de unsloth) en el orden de lectura de Janas-LLM, conservando metadatos y el tipo de cada tensor. La verificación reportada es que Janas-LLM produce los mismos logits desde el JNS y desde el GGUF abierto directamente (200 de 200 posiciones, diferencia 0), y que el token más probable coincide con los logits de llama.cpp en 196 de 200 posiciones de un programa en C y 194 de 200 de prosa en italiano, con diferencia media de 0.10 y 0.08 respectivamente.

## Capacidades

- Generación de texto en modo chat mediante `janas-chat qwen3.5-4b`.
- Inferencia local en CPU, GPU integrada (Vulkan) y NPU; el motor reparte el prompt y la respuesta entre distintos números de hilos de forma automática.
- Ejecución completa en memoria: 2.8 GB para los pesos Q4_K_M.
- Capacidades del modelo base Qwen3.5-4B (razonamiento, código, matemáticas, tool calling, multilingüismo): no disponibles en la información proporcionada para esta conversión.
- Capacidad de visión: no disponible en este artefacto; el codificador de imagen (`mmproj`) no se ha convertido.
- Etiquetas think: no se mencionan en la model card de esta conversión.

## Casos de uso

- Inferencia de texto en portátiles sin GPU dedicada: el modelo cabe en 2.8 GB de RAM y Janas-LLM lo ejecuta en CPU con AVX2/FMA/F16C/AVX-VNNI; en el equipo de referencia se midieron 21.4 tok/s de generación, suficiente para asistentes locales interactivos.
- Despliegue en equipos con GPU integrada Intel Arc: el motor usa Vulkan (Mesa 26.1.6 en el equipo de referencia) para el prompt y la generación, con 328 tok/s de lectura de 1.024 tokens, lo que reduce la latencia inicial en prompts largos.
- Aprovechamiento de NPU Intel AI Boost: la configuración automática del motor coloca el prompt en 6 hilos con NPU y la respuesta en 12 hilos, sin ajuste manual.
- Procesamiento por lotes de prompts de ~1.000 tokens en local: el throughput de lectura de 328 tok/s permite clasificar o resumir documentos cortos en máquinas de 32 GB de RAM sin servidor.
- Evaluación y comparación de motores: el repositorio sirve como referencia reproducible para contrastar Janas-LLM con llama.cpp sobre el mismo GGUF, con métricas de lectura, escritura y divergencia de logits.
- Aplicaciones de escritorio empaquetadas con Brebus: la app integra Janas y descarga el modelo con `janas-get qwen3.5-4b`, verificando el SHA-256 del archivo.
- Flujos con requisito de licencia permisiva: Apache 2.0 permite uso comercial del modelo, siempre que se respete la atribución a Qwen y unsloth.

## Benchmarks y rendimiento

Datos medidos por el autor el 28 de diciembre de 2026 en un portátil Debian 13 (kernel 6.12.122), Intel Core Ultra 9 185H (6 núcleos P, 8 E, 2 LP), Arc integrada vía Vulkan de Mesa 26.1.6, NPU Intel AI Boost y 32 GB DDR5-5600. Comando `janas-bench --prompt 1024 --gen 16`, media de tres rondas, configuración automática del motor; `llama-bench -p 1024 -n 16` en su mejor configuración, con todas las capas en GPU. llama.cpp build `017c3a785`.

| Prueba | Janas-LLM | llama.cpp |
|---|---:|---:|
| Lectura de prompt de 1.024 tokens | 328 tok/s | 182 tok/s |
| Escritura (16 tokens) | 21.4 tok/s | 16.4 tok/s |

| Comparación de logits (200 tokens, CPU) | Posiciones con el mismo token más probable | Diferencia media |
|---|---:|---:|
| Programa en C | 196 / 200 | 0.10 |
| Prosa en italiano | 194 / 200 | 0.08 |
| JNS frente a GGUF directo en Janas-LLM | 200 / 200 | 0 |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: 2.8 GB para cargar los pesos Q4_K_M completos en memoria; el archivo ocupa 2.74 GB en disco.
- GPU recomendadas: no hay lista oficial; el autor valida GPU integrada Intel Arc por Vulkan y NPU Intel AI Boost. No se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: cabe en cualquier GPU con al menos ~3 GB de memoria libre, aunque no se han publicado mediciones en tarjetas dedicadas.
- Despliegue: exclusivamente Janas-LLM (Linux, Windows, macOS) o la app Brebus; el archivo JNS solo lo lee Janas-LLM. No es compatible con vLLM, llama.cpp, Ollama ni TGI. Para esos motores habría que usar el GGUF original de unsloth.
- Latencia y throughput: 328 tok/s de lectura de prompt y 21.4 tok/s de generación en el equipo de referencia; en otras máquinas los valores variarán.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-JNS (este) | 4.2B denso | no disponible | JNS (Q4_K_M) | Apache 2.0 | Solo Janas-LLM |
| Qwen/Qwen3.5-4B | 4.2B denso | no disponible | safetensors (original) | Apache 2.0 | Cualquier runtime compatible |
| unsloth/Qwen3.5-4B-GGUF | 4.2B denso | no disponible | GGUF (incluye Q4_K_M) | Apache 2.0 | llama.cpp, Ollama y otros |

La diferencia entre las tres entradas es el formato y el motor de ejecución, no los pesos: el JNS es una reescritura del GGUF Q4_K_M de unsloth con logits equivalentes. No se dispone de datos para comparar con modelos de otro fabricante de tamaño similar.

## Limitaciones y advertencias

- Formato propietario: el archivo JNS solo lo lee Janas-LLM; no se puede cargar en llama.cpp, Ollama, vLLM ni TGI.
- Sin visión: el codificador de imagen (`mmproj`) no se ha convertido, por lo que este artefacto es solo texto.
- Sin datos de contexto ni de idiomas en la model card; no se puede confirmar la ventana máxima ni la cobertura lingüística de esta conversión.
- Las cifras de rendimiento provienen de una única máquina y de una build concreta de llama.cpp; no son extrapolables a otros equipos.
- No es un modelo afinado ni podado: no hay mejoras de calidad respecto al Qwen3.5-4B original.
- Licencia Apache 2.0: uso comercial permitido, pero este repositorio no está respaldado por Alibaba Cloud ni por unsloth y requiere atribución a ambos.
- El motor Janas-LLM tiene licencia GPL-3.0-or-later, que no se aplica al archivo de pesos, pero sí al software que lo ejecuta.
- Riesgo de alucinación y sesgos del modelo base: no disponibles en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prabanta-dev/Qwen3.5-4B-JNS
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- GGUF de origen: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Motor Janas-LLM: https://github.com/prabanta-dev/janas
- README de Janas: https://github.com/prabanta-dev/janas#readme
- Releases de Janas: https://github.com/prabanta-dev/janas/releases/latest
- App Brebus: https://github.com/prabanta-dev/brebus/releases/latest
