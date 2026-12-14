# Thox-ai/thox-micro-125m-instruct

## Resumen

thox-micro-125m-instruct es un modelo de lenguaje decoder-only de 123,6 millones de parámetros desarrollado por THOX.ai LLC, obtenido mediante fine-tuning supervisado (SFT) sobre su modelo base propio thox-micro-125m, entrenado desde cero. Se distribuye con licencia Apache-2.0 y está diseñado específicamente como "respondedor de rol de dispositivo" para el ecosistema de hardware de la compañía (ThoxAir, ThoxMini, ThoxClip, ThoxKey), no como un asistente generalista. Su entrenamiento introduce una estructura de turnos ChatML y un token de parada real, de modo que el modelo responde y se detiene en lugar de continuar generando texto indefinidamente.

La relevancia del modelo reside en su orientación a despliegue en el borde: los cuantizados GGUF ocupan entre 81 MB (q4_0) y 85 MB (Q4_K_M), con un consumo de memoria pico medido de 497 MB en el dispositivo ThoxAir (4 GB de RAM) y 1.505 MB en ThoxMini y ThoxClip (12 GB), ejecutándose mediante Ollama. El contexto declarado alcanza 8.192 tokens en ThoxAir y 32.768 en el resto de dispositivos.

Conviene subrayar que se trata de un modelo de investigación con capacidades de razonamiento muy limitadas: en la evaluación estándar de THOX obtiene un 0,7% en GSM8K, un 0,7% en MATH niveles 1-4 y un 3,3% en ARC-Challenge, y no soporta tool calling nativo. Su utilidad práctica está acotada a respuestas conversacionales breves y a tareas de rol de dispositivo en hardware restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (entrenado desde cero) |
| Parametros totales | 123.587.328 (123,6M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (ThoxAir); 32.768 tokens (ThoxMini, ThoxClip, ThoxKey) |
| Tipos de cuantizacion | Q4_K_M (85 MB), q4_0 (81 MB), F16 (249 MB); pesos completos safetensors (494 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF (F16, Q4_K_M, q4_0) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 123,6M de parámetros entrenado desde cero por THOX.ai LLC sobre su propio corpus, también bajo licencia Apache-2.0. Sobre esa base se aplicó un fine-tuning supervisado (SFT) que introduce la plantilla de conversación ChatML y un token de parada real, lo que cambia el comportamiento del modelo respecto a la base: en lugar de continuar el texto, produce una respuesta acotada y termina el turno. No se documentan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

La innovación principal no es arquitectónica sino de empaquetado y despliegue: el modelo se publica con builds GGUF optimizados para los dispositivos THOX y se distribuye a través de Ollama, con una etiqueta `:latest` que apunta al cuantizado Q4_K_M. La model card indica que la evaluación estándar de THOX se ejecutó sin modo de razonamiento (thinking) y con un system prompt plano, sustituyendo el prompt de persona propio del modelo, para medir los pesos, la plantilla y los ajustes de inferencia.

## Capacidades

- Generación de texto conversacional breve en inglés, con estructura de turnos ChatML y parada controlada mediante token de fin.
- Respuesta orientada a rol de dispositivo dentro del ecosistema THOX (ThoxAir, ThoxMini, ThoxClip, ThoxKey).
- Reducción drástica de la longitud de respuesta frente a la base: mediana de 108 tokens en GSM8K frente a 470 de la base, 119 frente a 267 en MATH y 98 frente a 330 en ARC-Challenge.
- Sin soporte de tool calling ni function calling: la model card indica explícitamente "tool calls not supported" y el modelo de Ollama no declara la capacidad `tools`.
- Sin modo de razonamiento (thinking mode) ni capacidades de visión o audio.
- Multilingüismo limitado al inglés; no se declaran otros idiomas.
- Razonamiento matemático y lógico muy limitado, con precisión cercana a cero en los benchmarks publicados.

## Casos de uso

- Respuestas de rol de dispositivo en hardware THOX: el modelo está entrenado para actuar como respondedor de rol en ThoxAir, ThoxMini, ThoxClip y ThoxKey, con cuantizados Q4_K_M de 85 MB y consumo pico medido de 497 MB en el dispositivo de 4 GB.
- Asistente conversacional local de baja latencia en dispositivos de borde: al caber en 81-85 MB en cuantización de 4 bits, puede ejecutarse en placas con pocos recursos (por ejemplo, Allwinner A733) mediante Ollama, ofreciendo respuestas breves sin conexión a la nube.
- Sustitución de la base en pipelines existentes de THOX: al compartir arquitectura y tokenizador con thox-micro-125m, permite cambiar la base por la versión instruct para obtener turnos acotados y terminación limpia en integraciones ya desplegadas.
- Prototipado de interfaces de chat embebidas: la plantilla ChatML y el token de parada real facilitan integrar el modelo en aplicaciones de conversación simples donde se requiere que el modelo responda y se detenga, sin generar texto de relleno.
- Evaluación comparativa de modelos pequeños: sirve como referencia de línea base en experimentos de investigación sobre modelos de menos de 200M de parámetros, con métricas publicadas (GSM8K, MATH L1-4, ARC-C) y seeds por ítem reproducibles.
- Demostraciones de despliegue local-first con Ollama: el comando `ollama run Thox-ai/thox-micro-125m-instruct` permite probar el modelo en un PC anfitrión (caso ThoxKey, 8 GB asumidos) con contexto de 32.768 tokens y 1.505 MB de RAM pico.

## Benchmarks y rendimiento

Evaluación estándar de THOX ejecutada el 2026-12-03 sobre el modelo publicado en Ollama, 150 ítems por conjunto, ollama 0.40.17, sin modo de razonamiento, seed por ítem y system prompt plano. Márgenes indicados por el autor: ±4 puntos a 150 ítems y ±7 a 50 ítems.

| Test | Base (thox-micro-125m) | thox-micro-125m-instruct |
|---|---|---|
| GSM8K accuracy | 0,7% | 0,7% |
| MATH L1-4 accuracy | 1,3% | 0,7% |
| ARC-Challenge accuracy | 5,3% | 3,3% |
| GSM8K mediana de tokens de respuesta | 470 | 108 |
| MATH mediana de tokens de respuesta | 267 | 119 |
| ARC mediana de tokens de respuesta | 330 | 98 |

Resultados por cuantización (Q4_K_M, 85 MB): GSM8K 0,7%, MATH L1-4 0,7%, ARC-C 3,3%, tool calls no soportado. No se publican resultados para q4_0 ni F16.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 497 MB pico en ThoxAir (4 GB de RAM) con Q4_K_M y contexto de 8.192; 1.505 MB pico en ThoxMini, ThoxClip y ThoxKey (12 GB o 8 GB asumidos) con contexto de 32.768.
- Tamaño en disco: 85 MB (Q4_K_M), 81 MB (q4_0), 249 MB (F16), 494 MB (safetensors completos).
- GPU recomendadas: no se especifican GPU de datacenter; el modelo está pensado para CPU y SoC de borde (Allwinner A733, XIAO ESP32-S3 Sense como coprocesador en ThoxAir y ThoxClip, RV1103 de 64 MB en ThoxKey).
- Cabe holgadamente en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.), aunque no es su objetivo de despliegue.
- Opciones de despliegue: Ollama (probado en la versión 0.40.17), llama.cpp, transformers, text-generation-inference (etiqueta `text-generation-inference` en el Hub).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, contexto, licencia y disponibilidad frente a su propia base.

| Modelo | Parámetros | Contexto | GSM8K | MATH L1-4 | ARC-C | Licencia |
|---|---|---|---|---|---|---|
| thox-micro-125m-instruct | 123,6M | 8.192 / 32.768 | 0,7% | 0,7% | 3,3% | Apache-2.0 |
| thox-micro-125m (base) | 123,6M | no disponible | 0,7% | 1,3% | 5,3% | Apache-2.0 |
| Otros modelos de ~125M | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de investigación: la propia model card lo etiqueta como "RESEARCH MODEL" y lo describe como respondedor de rol de dispositivo, no como asistente general.
- Razonamiento muy limitado: 0,7% en GSM8K, 0,7% en MATH L1-4 y 3,3% en ARC-Challenge; no es apto para tareas matemáticas, lógicas o de conocimiento factual.
- Sin soporte de tool calling ni function calling, lo que impide su uso en pipelines de agentes o automatización con herramientas.
- Solo inglés: no se declaran capacidades multilingües y el rendimiento en otros idiomas no está evaluado.
- Riesgo elevado de alucinación y de respuestas incorrectas en dominios factuales, dado el tamaño del modelo y sus resultados en benchmarks.
- Sesgos conocidos: no documentados en la información disponible; el corpus de entrenamiento es Apache-2.0 según la model card, pero no se detalla su composición.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor no ofrece garantías y la model card advierte de que algunas afirmaciones de la sección "About this model" provienen de una card anterior y no fueron re-medidas.
- Métricas con alta incertidumbre: ±4 puntos a 150 ítems y ±7 a 50 ítems, medidas en un solo PC; los números cercanos deben tratarse como empates.
- El modelo de Ollama no declara la capacidad `tools`, por lo que el soporte de herramientas no se probó en la evaluación publicada.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/thox-micro-125m-instruct
- Modelo base: https://huggingface.co/Thox-ai/thox-micro-125m
- Builds GGUF: https://huggingface.co/Thox-ai/thox-micro-125m-instruct-GGUF
- Ejecución con Ollama: `ollama run Thox-ai/thox-micro-125m-instruct`
- Descarga con CLI: `hf download Thox-ai/thox-micro-125m-instruct --local-dir ./thox-micro-125m-instruct`
