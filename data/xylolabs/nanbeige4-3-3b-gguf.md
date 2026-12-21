# Xylolabs/Nanbeige4.3-3B-GGUF

## Resumen

Nanbeige4.3-3B-GGUF es la colección de cuantizaciones GGUF, publicada por Xylolabs, del modelo Nanbeige4.3-3B de Nanbeige. El modelo base es un transformer compacto de tipo "Looped Transformer" con 22 capas que se recorren en dos pasadas, y un total de aproximadamente 4.170 millones de parámetros según los metadatos del Hub (el autor declara 3B de parámetros no-embedding). Está orientado a tareas agénticas: programación, uso de herramientas, trabajo de oficina profesional, investigación profunda y razonamiento.

La relevancia de esta publicación es práctica: ofrece pesos listos para llama.cpp en un rango de cuantizaciones que va de `Q8_0` (unos 4,43 GB) hasta `IQ3_M` (unos 2,08 GB), con métricas de divergencia KL frente a BF16 medidas en una NVIDIA H200 sobre WikiText-2, datos de chat y texto reservado. El modelo base se distribuye bajo licencia Apache-2.0, lo que facilita su uso comercial, y el autor de la cuantización indica que ambas pasadas del bucle de 22 capas se ejecutan de forma nativa en llama.cpp.

Se trata, por tanto, de una opción de despliegue local para equipos con recursos limitados que necesitan un modelo pequeño con capacidades de agente y modo "no thinking" para flujos rápidos, a cambio de renunciar a la fidelidad de los pesos originales en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con arquitectura Looped Transformer (22 capas recorridas en dos pasadas) |
| Parametros totales | 4.169.800.704 (metadatos del Hub); el autor declara 3B de parámetros no-embedding |
| Parametros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_M |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería llama.cpp) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Looped Transformer: 22 capas de transformer que se aplican en dos pasadas sobre la secuencia, lo que permite reutilizar parámetros y mantener el tamaño total en torno a 3B de parámetros no-embedding. La cuantización de Xylolabs conserva ese comportamiento de bucle y, según la model card, ambas pasadas se ejecutan de forma nativa en llama.cpp a partir del commit `1579b025`.

El entrenamiento del modelo base, según la información proporcionada, parte de Nanbeige4.2-3B e incorpora On-Policy Distillation (OPD) desde Nanbeige4.3-33B, aplicada entre la fase de SFT y la de RL. La OPD combina alineamiento denso a nivel de token con ponderación de recompensa a nivel de respuesta, y centra la curación de datos en turnos críticos, difíciles y propensos a error donde el profesor (33B) rinde bien y el estudiante (3B) todavía falla. El autor indica que este proceso reduce la brecha de capacidad entre escalas antes del refinamiento con RL. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el detalle del esquema de RL.

## Capacidades

- Generación de texto conversacional en formato chat.
- Razonamiento y resolución de problemas, con un modo "Non-Thinking" rápido para flujos locales de baja latencia.
- Programación y tareas de código, según los benchmarks declarados por el autor.
- Uso de herramientas (tool use) y comportamiento agéntico dentro de distintos "agent harnesses".
- Trabajo de oficina profesional y tareas de investigación profunda.
- Capacidades multilingües: no disponible (el Hub no declara idiomas).
- Visión, audio y otras modalidades: no disponible.
- Soporte de etiquetas think: la model card menciona un modo "Non-Thinking", lo que implica la existencia de un modo de razonamiento explícito, aunque no se detalla su formato.

## Casos de uso

- Asistente de programación local: el modelo puede integrarse en un servidor llama.cpp (`llama-server`) para autocompletar y revisar código en el puesto de trabajo, con un consumo de entre 2,1 GB y 4,4 GB de memoria según la cuantización elegida.
- Agente de automatización de oficina: con capacidades declaradas de tool use y trabajo profesional, puede encadenar llamadas a herramientas para generar informes, resumir documentos o rellenar plantillas en un flujo multi-paso.
- Chat de atención al cliente en local: el modo "Non-Thinking" permite respuestas rápidas en conversaciones multi-turno sin depender de servicios en la nube, útil en entornos con requisitos de privacidad.
- Investigación profunda asistida: el modelo está entrenado para tareas de deep research, por lo que puede usarse como motor de búsqueda y síntesis iterativa dentro de un pipeline agéntico.
- Despliegue en equipos con poca VRAM: las variantes `IQ3_M` (2,08 GB) e `IQ4_XS` (2,38 GB) permiten ejecutar el modelo en GPUs de gama de entrada o incluso en CPU con llama.cpp.
- Prototipado de agentes en CI: al ser un GGUF compatible con llama.cpp y con endpoints compatibles, puede levantarse en contenedores para pruebas de integración de agentes sin coste de API.
- Evaluación comparativa de cuantizaciones: las métricas KL publicadas permiten elegir el compromiso entre tamaño y fidelidad para un caso concreto (por ejemplo, `Q4_K_M` con KL medio 0,089 frente a `Q8_0` con 0,0066).

## Benchmarks y rendimiento

La model card de la cuantización publica métricas de divergencia KL frente a BF16, medidas en NVIDIA H200 con llama.cpp (`-ngl 99`):

| Cuantizacion | Bytes | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---|
| Q8_0 | 4.434.786.880 | 0,008232 | 0,003208 | 0,008309 | 0,006583 | 26/33 + 6/7 |
| Q6_K | 3.424.529.600 | 0,022754 | 0,010169 | 0,029544 | 0,020822 | 23/33 + 6/7 |
| Q5_K_M | 2.986.579.136 | 0,043774 | 0,021923 | 0,051387 | 0,039028 | 27/33 + 5/7 |
| Q4_K_M | 2.574.390.464 | 0,086346 | 0,054876 | 0,126961 | 0,089394 | 25/33 + 6/7 |
| IQ4_NL | 2.490.193.088 | 0,095328 | 0,063469 | 0,126649 | 0,095149 | 26/33 + 5/7 |
| IQ4_XS | 2.378.003.648 | 0,099032 | 0,070198 | 0,161883 | 0,110371 | 27/33 + 5/7 |
| Q3_K_M | 2.165.046.464 | 0,192053 | 0,149633 | 0,276922 | 0,206203 | 22/33 + 5/7 |
| IQ3_M | 2.081.819.840 | 0,247320 | 0,185166 | 0,384907 | 0,272464 | 24/33 + 5/7 |

Las cuantizaciones por debajo de 4,5 bpw (`Q3_K_M` e `IQ3_M`) están marcadas por el autor como destinadas a entornos con memoria limitada. El autor afirma que el modelo base supera a todos los baselines de ≤4B en 41 benchmarks y lidera frente a modelos de 9B–15B, pero no se incluyen en la información proporcionada los resultados individuales de esos benchmarks (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: entre aproximadamente 2,1 GB (`IQ3_M`) y 4,4 GB (`Q8_0`) solo para los pesos; hay que añadir el espacio de la caché KV, cuyo tamaño depende de la longitud de contexto (no disponible).
- GPU recomendadas: la medición de referencia se hizo en NVIDIA H200 con `-ngl 99`, pero el tamaño reducido permite usar GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090 con todas las capas descargadas en GPU.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs con 6 GB o más de VRAM usando `Q4_K_M` o inferior; con `Q8_0` se recomienda al menos 8 GB.
- Opciones de despliegue: llama.cpp (`llama-server` con `-ngl 99`), y cualquier runtime compatible con GGUF (Ollama, LM Studio, entre otros). Requiere llama.cpp commit `1579b025` o posterior.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-GGUF (Xylolabs) | 4,17B totales (3B no-embedding) | no disponible | Apache-2.0 | GGUF en Hugging Face | Cuantizaciones Q8_0 a IQ3_M con métricas KL publicadas |
| Nanbeige4.3-3B (base) | 4,17B totales | no disponible | Apache-2.0 | Pesos originales en Hugging Face | Referencia BF16 de la que derivan las cuantizaciones |
| Nanbeige4.2-3B | no disponible | no disponible | no disponible | Hugging Face | Modelo predecesor sobre el que se construye el 4.3 |
| Nanbeige4.3-33B | no disponible | no disponible | no disponible | Hugging Face | Modelo profesor usado en la destilación OPD |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas de otros fabricantes en la misma categoría (por ejemplo, modelos de 3B–4B de otras familias).

## Limitaciones y advertencias

- Las cuantizaciones de 3 bits (`Q3_K_M`, `IQ3_M`) presentan una divergencia KL notablemente mayor (0,206 y 0,272 de media) y el propio autor las restringe a entornos con memoria limitada; no son adecuadas para tareas sensibles a la precisión.
- La información no declara los idiomas soportados, por lo que el rendimiento multilingüe es desconocido y debe validarse antes de usarlo en producción fuera del inglés o el chino.
- No se dispone de la longitud de contexto máxima, dato crítico para planificar conversaciones multi-turno o documentos largos.
- Riesgo de alucinación: no cuantificado en la información disponible; al ser un modelo de 3B destilado, conviene aplicar validación en tareas factuales.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben conservarse los avisos de licencia y NOTICE del modelo base.
- Requiere una versión concreta de llama.cpp (`1579b025` o posterior) para ejecutar correctamente las dos pasadas del bucle de 22 capas; versiones anteriores pueden producir resultados incorrectos.
- El repositorio ocupa 22,5 GB en total porque incluye todas las cuantizaciones; para descargar una sola variante conviene seleccionar el archivo concreto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Modelo profesor: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Modelo predecesor: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Guía de ejecución de Xylolabs: https://modelzoo.xylolabs.com/m/nanbeige4.3-3b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Organización Nanbeige en Hugging Face: https://huggingface.co/Nanbeige
- Organización Nanbeige en ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub de Nanbeige: https://github.com/Nanbeige/
- Twitter de Nanbeige: https://x.com/nanbeige
- Discord de Nanbeige: https://discord.gg/H6pNjbt8Ad
