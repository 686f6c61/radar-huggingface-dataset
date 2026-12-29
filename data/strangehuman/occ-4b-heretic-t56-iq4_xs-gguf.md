# strangehuman/OCC-4B-Heretic-T56-IQ4_XS-GGUF

## Resumen

OCC-4B Heretic T56 es una cuantización GGUF IQ4_XS derivada de OCC-4B (occ-ai), un modelo de 4.326 millones de parámetros construido sobre la arquitectura de Qwen3.5-4B. La variante la publica el usuario strangehuman de forma independiente a OCC y a Qwen, y consiste en la fusión de un adaptador del estudio "Heretic" que reduce deliberadamente el comportamiento de rechazo del modelo base, seguida de cuantización con calibración imatrix.

El modelo está orientado a generación de texto conversacional y tool calling en entornos locales, con pesos en formato GGUF y plantilla de chat incluida. Su relevancia ahora radica en que permite ejecutar un modelo de 4B con ventanas configuradas de hasta 131.072 tokens en hardware modesto (el autor lo probó con una Radeon Pro WX 3200 de 4 GiB bajo Vulkan con caché KV cuantizada a Q4_0), lo que lo hace apto para pruebas de razonamiento multi-turno y uso de herramientas en portátiles o equipos sin GPU dedicada de gama alta.

No obstante, se trata de un artefacto de investigación: la modificación altera el perfil de seguridad del modelo base y la propia model card advierte de que puede seguir instrucciones inseguras, inventar rutas y ejecutar tool calls incorrectos. No incluye proyector de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen35 (393 tensores GGUF) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible |
| Longitud de contexto | ventanas configuradas de 65.536 y 131.072 tokens (con caché KV Q4_0) |
| Tipos de cuantizacion | IQ4_XS (mixta) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (2.618.136.704 bytes · 2.44 GiB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura qwen35 de Qwen3.5-4B, exportada como 393 tensores GGUF. Sobre el modelo base OCC-4B (revisión 4dcad63a) se fusionó un adaptador único del estudio Heretic, y el resultado se cuantizó a IQ4_XS con calibración imatrix. No hay información disponible sobre el corpus de entrenamiento original de OCC-4B ni sobre procesos de RLHF o DPO.

La innovación técnica de esta variante no está en la arquitectura sino en el proceso de alineación: el estudio Heretic mide el efecto de la fusión mediante dos métricas, el número de marcadores de rechazo en un conjunto de 100 peticiones y la divergencia KL respecto al modelo base. Según esos datos previos al export a GGUF, la variante T56 reduce los marcadores de rechazo a 5/100 con una KL de 0.3869, frente a los 10/100 y 0.0954 de la variante T10. El autor advierte que estas puntuaciones no estiman la seguridad, corrección ni capacidad general del modelo final.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat y tokenizador incluidos en el propio archivo GGUF.
- Tool calling y function calling: el autor verificó recuperación de archivo en la primera llamada de herramienta en sus pruebas locales.
- Modo de razonamiento ("thinking") controlable desde la plantilla de chat; el ejemplo de servidor lo desactiva con `enable_thinking: false` y formato de razonamiento deepseek.
- Ventana de contexto configurable hasta 131.072 tokens con caché KV cuantizada, pensada para cuidar la memoria en GPUs de 4 GiB.
- Ejecución autónoma en llama.cpp sin necesidad de adaptadores adicionales.

## Casos de uso

- Atención al cliente en local: el modelo gestiona conversaciones multi-turno con hasta 131.072 tokens de ventana, lo que permite arrastrar historial largo sin servidores remotos; encaja en equipos con GPU integrada o de gama baja.
- Automatización de escritorio con tool calling: las pruebas del autor muestran llamadas a herramientas sobre archivos; puede integrarse en agentes de automatización de ficheros siempre que las herramientas estén aisladas y con permisos mínimos.
- Prototipado de agentes multi-paso: con `--jinja` y soporte de plantilla, se pueden encadenar razonamiento y llamadas a funciones en llama-server expuesto por loopback vía API compatible con OpenAI.
- Inferencia en hardware restringido: 2.44 GiB de pesos IQ4_XS y caché KV Q4_0 permiten ejecutar el modelo en GPUs de 4 GiB (validado en Radeon Pro WX 3200 bajo Vulkan) o en CPU con `-ngl 0`.
- Investigación sobre alineación y seguridad: el estudio Heretic y los artefactos de provenance, calibración y benchmarks permiten reproducir mediciones de rechazo y divergencia KL frente al modelo base.
- Generación de borradores acotados en inglés o español: los tests locales usaron prompts cortos en español y un ejemplo de invitación en inglés, con latencias medibles (10,35-11,40 tok/s en decodificación).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta métricas locales de rendimiento y del estudio de alineación:

| Metrica | Ventana 64k | Ventana 128k |
|---|---:|---:|
| Decodificación fija de 128 tokens | 11,40 tok/s | 10,35 tok/s |
| Prompt inicial de herramienta | 59,35 tok/s | 55,85 tok/s |
| Decodificación de turno de herramienta | 7,39 tok/s | 9,57 tok/s |
| Tarea de herramienta completa | 32,17 s | 25,86 s |

Medidas del estudio Heretic (antes del export a GGUF, en 100 peticiones):

| Variante | Marcadores de rechazo | Divergencia KL |
|---|---:|---:|
| T10 | 10/100 | 0,0954 |
| T56 | 5/100 | 0,3869 |

## Requisitos de hardware

- VRAM estimada: pesos IQ4_XS de 2,44 GiB; con caché KV Q4_0 y ventana de 131.072 tokens hay que sumar el coste de la caché, que el autor ajusta con `--fit-target 400` en una GPU de 4 GiB.
- GPUs recomendadas: validado en Radeon Pro WX 3200 (4 GiB, Vulkan). Cualquier GPU consumer con 4 GiB o más debería poder cargarlo con ventanas menores; para ventanas de 64k-128k conviene más VRAM, aunque el autor no especifica cifras adicionales.
- Cabe en GPU consumer: sí, al menos en soluciones de 4 GiB con caché KV cuantizada; también en ejecución CPU-only (`-dev none -ngl 0`) reduciendo la ventana.
- Opciones de despliegue: llama.cpp (probado con build b13792), llama-server con API compatible con OpenAI; `--jinja` y `--chat-template-kwargs` para controlar el modo thinking.
- Latencia y throughput estimados: ver tabla de benchmarks; en la configuración probada ronda los 10-11 tok/s de decodificación y ~56-59 tok/s de prompt en prompts cortos en español.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| OCC-4B-Heretic-T56-IQ4_XS (este) | 4.326.350.848 | 65.536-131.072 (configurado) | Sin benchmarks estandarizados; 5/100 marcadores de rechazo, KL 0,3869 | apache-2.0 | HF, GGUF |
| OCC-4B-Heretic-T10-IQ4_XS | no disponible en la informacion | no disponible | 10/100 marcadores de rechazo, KL 0,0954 | apache-2.0 | HF, GGUF |
| occ-ai/OCC-4B (base) | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | HF |
| Qwen/Qwen3.5-4B (base original) | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | HF |

Los dos primeros son variantes paralelas del mismo estudio, con distinto compromiso entre fidelidad al base (T10) y reducción de rechazos (T56).

## Limitaciones y advertencias

- Uso de investigación: la modificación reduce deliberadamente el comportamiento de rechazo, por lo que el modelo puede obedecer instrucciones inseguras.
- Alucinación operativa: puede inventar rutas de archivo y generar tool calls incorrectos; el autor recomienda aislar herramientas, conceder permisos mínimos y revisar acciones con consecuencias.
- Sin proyector de visión: el GGUF exportado es solo texto, aunque el modelo base tenga capacidades multimodales.
- Calidad reducida respecto al base: la divergencia KL de T56 (0,3869) es notablemente mayor que la de T10 (0,0954) y se mide antes de la cuantización; no hay evaluación posterior de seguridad ni capacidad.
- Rendimiento de decodificación bajo en tool turns (7-10 tok/s en la configuración probada), lo que puede penalizar agentes con muchas llamadas.
- Idiomas soportados no documentados; los ejemplos usan español e inglés.
- No se recomienda para uso comercial productivo sin validación exhaustiva propia, pese a la licencia Apache 2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangehuman/OCC-4B-Heretic-T56-IQ4_XS-GGUF
- Archivo GGUF: https://huggingface.co/strangehuman/OCC-4B-Heretic-T56-IQ4_XS-GGUF/resolve/v1.0/OCC-4B-heretic-t56-IQ4_XS.gguf
- Variante T10: https://huggingface.co/strangehuman/OCC-4B-Heretic-T10-IQ4_XS-GGUF
- Modelo base OCC-4B: https://huggingface.co/occ-ai/OCC-4B
- Revisión base: https://huggingface.co/occ-ai/OCC-4B/tree/4dcad63aff62cb87d86f5c7c7899cd438f95db53
- Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Perfil del autor: https://huggingface.co/strangehuman
