# Xylolabs/Qwen3-4B-EXL3-8.0bpw

## Resumen
Qwen3-4B-EXL3-8.0bpw es una cuantización en formato EXL3 a 8,0 bits por peso del modelo Qwen/Qwen3-4B, publicada por Xylolabs. El modelo base pertenece a la familia Qwen3 de Alibaba, orientada a generación de texto, conversación y razonamiento, y este checkpoint mantiene la arquitectura del original mientras reduce el peso en disco a 4,805 GB para facilitar el despliegue en GPU con el runtime ExLlamaV3.

El uso principal de esta ficha es práctico: permite descargar el checkpoint y servirlo en motores compatibles con EXL3 (por ejemplo, TabbyAPI) sin necesidad de reconvertir pesos desde BF16. La cuantización a 8,0 bpw está pensada para un equilibrio entre precisión y tamaño, con métricas de divergencia KL frente a BF16 publicadas por el autor.

La relevancia actual reside en que EXL3 es un formato de cuantización específico de ExLlamaV3, distinto de GGUF o GPTQ, y este paquete ofrece pesos ya preparados con artículo y documentación de precisión. Los parámetros de pesos completos registrados en el Hub son 2.402.507.136.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3-4B); no se detallan capas ni configuración interna en la información disponible |
| Parámetros totales | 2.402.507.136 (metadatos del Hub) |
| Parámetros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | EXL3, 8,0 bpw (8-bit según tags) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3 / exllamav3) |

## Arquitectura y entrenamiento
No se ha publicado en la información disponible la arquitectura detallada del modelo base ni los datos de entrenamiento (tokens, composición del dataset, RLHF/DPO). El checkpoint es una cuantización del modelo base Qwen/Qwen3-4B (revisión `1cfa9a72`), por lo que hereda la arquitectura y el entrenamiento de ese modelo; esta ficha no puede confirmar detalles adicionales.

La innovación destacable de este checkpoint es la cuantización EXL3 a 8,0 bpw, medida por el autor con ExLlamaV3 1.7.5 sobre NVIDIA H200 frente a BF16. Según la model card, el método se evalúa con ventanas de WikiText-2, held-out y chat, obteniendo una divergencia KL media de 0,000330539 y un Mean top-1 del 99,4303 %. El archivo `model.safetensors` ocupa 4,805142 GB.

## Capacidades
- Generación de texto y conversación en formato multi-turno, según el pipeline `text-generation` y el tag `conversational`.
- Capacidades de razonamiento y soporte de etiquetas think: la información disponible menciona el modelo base Qwen3-4B, pero la model card del checkpoint no documenta explícitamente el modo de razonamiento.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Capacidades especiales de visión, audio o multimodalidad: no disponibles; el modelo es de texto según el pipeline.
- Ejecución mediante ExLlamaV3 y TabbyAPI, con pesos EXL3 ya cuantizados.

## Casos de uso
- Servicio de chat autoalojado con TabbyAPI: descargar el checkpoint en el directorio `models` y lanzar el servidor con `./start.sh --model-name Qwen3-4B-EXL3-8.0bpw` para exponer una API compatible con OpenAI.
- Despliegue en una sola GPU con VRAM limitada: el checkpoint de 4,805 GB permite cargar el modelo en tarjetas de menos de 16 GB junto con caché KV, siempre que el motor ExLlamaV3 esté disponible.
- Prototipado y pruebas de precisión: usar las métricas KL y top-1 publicadas para comparar la calidad de la cuantización EXL3 8,0 bpw frente al modelo base BF16 en tareas de generación y chat.
- Evaluación de inferencia cuantizada en investigación: reproducir los benchmarks de WikiText-2 y held-out con ExLlamaV3 para estudiar la degradación de precisión a 8,0 bpw.
- Generación de texto en lote para tareas de resumen o clasificación: servido con ExLlamaV3 en una GPU, aprovechando el tamaño reducido para ejecutar varias instancias o procesos en paralelo.
- Integración en pipelines internos de desarrollo: usar la API de TabbyAPI para sustituir un endpoint de chat en pruebas locales sin depender de servicios en la nube, dado que la licencia Apache-2.0 permite uso comercial.

## Benchmarks y rendimiento
Datos publicados en la model card (ExLlamaV3 1.7.5 sobre NVIDIA H200, frente a BF16):

| Cuantización | Archivo | Tamaño | WikiText-2 KL | Held-out KL | Chat KL | Mean KL | Mean top-1 |
|---|---|---:|---:|---:|---:|---:|---:|
| Xylolabs EXL3 8.0 bpw | `model.safetensors` | 4.805142 GB | 0.000231187 | 0.000429421 | 0.000331008 | 0.000330539 | 99.4303 % |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K para este checkpoint ni para el modelo base.

## Requisitos de hardware
- VRAM estimada para inferencia: el archivo de pesos ocupa 4,805 GB; con caché KV y overhead del runtime, se estima un uso de VRAM en torno a 6-8 GB según longitud de contexto y lote, aunque no hay cifras publicadas.
- GPU recomendadas: el autor reporta la medición en NVIDIA H200; para el despliegue real se requiere una GPU compatible con ExLlamaV3, sin lista oficial en la información disponible.
- ¿Cabe en GPU de consumo? Por tamaño de pesos (4,805 GB) es compatible con tarjetas consumer de 8 GB o más, siempre que ExLlamaV3 funcione en la arquitectura de la tarjeta.
- Opciones de despliegue: TabbyAPI (recomendada en la model card) sobre ExLlamaV3. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, ya que el formato EXL3 es específico de ExLlamaV3.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-EXL3-8.0bpw | 2.402.507.136 | No disponible | EXL3 8,0 bpw | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B (base) | No especificado en la información | No disponible | BF16 | No especificada en la información | Hugging Face |
| Otros checkpoints cuantizados de Qwen3-4B | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay datos suficientes en la información proporcionada para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: el modelo base Qwen3-4B y esta cuantización no documentan tasas de alucinación; debe validarse en producción.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles en la ficha del Hub.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución, con obligación de conservar avisos de licencia y NOTICE; el copyright indicado es de Jiyong Youn (hletrd) y Xylolabs Inc. (2026).
- Dependencia de runtime: el formato EXL3 solo es utilizable con ExLlamaV3 y motores que lo soporten (TabbyAPI); no es directamente compatible con llama.cpp, Ollama ni vLLM según la información disponible.
- Advertencia de cuantización: aunque la divergencia KL es baja, toda cuantización a 8,0 bpw introduce degradación; conviene validar en la tarea objetivo antes de producción.
- Metadatos: el número de descargas y likes es 0, por lo que no hay evidencia pública de uso o validación comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-EXL3-8.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B/tree/1cfa9a7208912126459214e8b04321603b3df60c
- TabbyAPI: https://github.com/theroyallab/tabbyAPI/tree/263a74089a418e02405573278d215287511dbe5d
- Repositorio de activos Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- Detalles de benchmark (referenciados en la model card): BENCHMARKS.md y accuracy-by-size.csv en el repositorio del modelo.
