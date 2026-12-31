# NeuralNotwerk/Qwen4-35B-A3B-Uncensored-Heretic-v2-Radiance-U3experts-BF16ngram-DFlash2-1M-R9700

## Resumen

Qwen4-35B-A3B-Uncensored-Heretic-v2-Radiance-U3experts-BF16ngram-DFlash2-1M-R9700 es una cuantización optimizada del modelo Qwen4-35B-A3B, derivada de las variantes OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2 y RadixArk/Qwen4-35B-A3B-Dflash2, publicada por el usuario NeuralNotwerk. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos, adaptado para funcionar con el motor de inferencia Radiance 2.5.0 o superior sobre una única GPU AMD Radeon AI PRO R9700 de 32 GB.

La característica diferencial de esta compilación es la cuantización a 3 bits de todos los expertos enrutados (40 capas) mediante GPTQ con formato trellis, lo que reduce el peso de los expertos a 11,44 GiB en VRAM. Esto permite cargar la ventana de contexto completa de 1.048.576 tokens junto con el drafter DFlash2 para decodificación especulativa y la torre de visión, todo en una sola tarjeta. El resto de componentes (troncal int8, atención 8-bit, tabla n-gram en BF16, torre de visión BF16) se mantiene idéntico a la versión de 4 bits.

El modelo resulta relevante por habilitar despliegues de contexto de un millón de tokens en hardware de consumo profesional AMD (RDNA4/gfx1201) mediante el stack ROCm, un escenario poco cubierto por las herramientas habituales orientadas a NVIDIA. La ficha incluye datos detallados de rendimiento (prefill de hasta 9.400 tok/s en prompts cortos, decodificación de 99 a 368 tok/s según longitud de prompt y decodificación especulativa) y comparativas directas frente a la variante de 4 bits.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts) con capas DeltaNet, atención estándar, expertos enrutados y torre de visión; drafter DFlash2 para decodificación especulativa |
| Parámetros totales | 35.000 millones (35B) |
| Parámetros activos | 3.000 millones (3B) |
| Longitud de contexto | 1.048.576 tokens (1M) en una tarjeta R9700 con 4 secuencias |
| Tipos de cuantización | Expertos enrutados en 3-bit GPTQ trellis; troncal int8; atención 8-bit; tabla n-gram BF16; torre de visión BF16; KV cache int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Radiance (`.rad`), fichero principal de 55,5 GiB |

## Arquitectura y entrenamiento

La arquitectura combina capas de atención estándar con capas DeltaNet (estado recurrente lineal), una estructura propia de las variantes recientes de la familia Qwen. Los expertos enrutados se distribuyen en 40 capas, y el modelo incluye una tabla n-gram (denominada engram), un drafter DFlash2 embebido para decodificación especulativa y una torre de visión. La cuantización agresiva a 3-bit se aplica exclusivamente a los expertos enrutados, que representan la mayor parte de los parámetros totales pero solo una fracción pequeña de los activos en cada token.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni la existencia de fases de RLHF o DPO en la información proporcionada. El proceso de cuantización sí está documentado: los expertos se comprimen con GPTQ trellis a 3 bits y se valida frente al modelo BF16 original sobre 138.688 posiciones, obteniendo un KL medio de 0,0579 y una tasa de coincidencia top-1 del 89,9 %.

## Capacidades

- Generación de texto y razonamiento, con modo de thinking desactivable (los benchmarks MMLU se reportan con thinking desactivado).
- Generación de código y resolución de problemas matemáticos (datos de HumanEval y GSM8K).
- Capacidades de visión: la torre de visión BF16 se carga y se ha verificado en una petición multimodal real sobre una imagen de prueba roja y azul.
- Procesamiento de contexto largo de hasta 1.048.576 tokens, con recuperación de información verificada: se insertó un código aleatorio al 40 % del prompt de 1,04 millones de tokens y el modelo lo devolvió exactamente como primera línea de su respuesta.
- Decodificación especulativa mediante el drafter DFlash2, con ventana adaptativa de profundidad 7.
- Comportamiento "uncensored": el modelo base sobre el que se construye ha sido ajustado para reducir los rechazos de contenido.
- Servicio en paralelo: hasta 4 secuencias simultáneas en una tarjeta a contexto completo, o 16 secuencias a 524.288 tokens.

## Casos de uso

- Análisis de documentos muy extensos en una sola tarjeta: la ventana de 1M tokens permite procesar libros completos, expedientes legales o repositorios de código en una única petición sin fragmentación, algo viable gracias a que los expertos en 3-bit dejan espacio en VRAM para el KV cache (12,02 GiB a 1M con 4 secuencias).
- Inferencia de contexto largo en hardware AMD: entornos que ya posean Radeon AI PRO R9700 y no puedan justificar GPUs NVIDIA pueden desplegar un MoE de 35B con 1M de contexto usando ROCm y Radiance, una combinación poco común en el ecosistema.
- Agentes de código con memoria de proyecto: los 35B con 3B activos y la decodificación especulativa (300-368 tok/s en prompts cortos) permiten iteraciones rápidas en tareas de generación y edición de código con el contexto completo del repositorio cargado.
- Chat multi-turno de sesiones largas con 4 usuarios concurrentes: los 4 slots comparten el pool de ~1,13M tokens, de modo que un usuario puede mantener una sesión de 1M y tres más sesiones cortas simultáneamente, con soporte de prefix caching.
- Procesamiento de texto repetitivo a alta velocidad: con texto predecible la decodificación especulativa alcanza 492 tok/s en un prompt de 448.000 tokens, útil para tareas de extracción o transformación estructurada sobre documentos largos.
- Investigación sobre cuantización extrema en MoE: la ficha ofrece métricas completas (KL medio, coincidencia top-1, MMLU, GSM8K, HumanEval frente a BF16 y frente a la variante de 4 bits) que sirven como referencia para estudiar el impacto de 3 bits en expertos enrutados.
- Inferencia multimodal en tarjeta única: la torre de visión cabe junto a los expertos y el drafter, permitiendo descripción y análisis de imágenes sin añadir otra GPU.

## Benchmarks y rendimiento

Métricas de calidad de esta build (3-bit) frente a la variante de 4 bits y a BF16:

| Métrica | Esta build (3-bit) | Build 4-bit (IQ4R-V4) | BF16 (referencia) |
|---|---|---|---|
| KL medio vs BF16 (138.688 posiciones) | 0,0579 | 0,0318 | 0 |
| Coincidencia top-1 con BF16 | 89,9 % | 92,6 % | 100 % |
| MMLU (14.042 preguntas, thinking off) | 74,08 % (75,3 % de respondidas) | 75,90 % (76,2 %) | no disponible |
| GSM8K 5-shot, 250 | 86,4 / 88,0 | 85,6 / 87,6 | no disponible |
| HumanEval | 153/164 | 151-154/164 | no disponible |

Rendimiento de inferencia en una R9700, contexto 1M, 4 secuencias, 1.024 tokens de salida:

| Tokens de prompt | Prefill (tok/s) | Decode con DFlash2 (tok/s) | Decode sin especulación (tok/s) |
|---:|---:|---:|---:|
| 868 | 9.100-9.300 | 354-368 | 136,3 |
| 5.306 | 9.400 | 305-317 | 133,0 |
| 10.405 | 9.040-9.060 | 297-322 | 131,8 |
| 51.525 | 8.890-8.910 | 267-311 | 130,6 |
| 100.000 | 8.830 | 304-329 | 128,4 |
| 230.870 | 8.530 | 302 | no disponible |
| 448.228 | 7.860 | 492 (texto repetitivo) | no disponible |
| 1.040.155 | 6.309 (165 s hasta primer token) | 99 | no disponible |

Con 4 flujos paralelos (10k entrada, 2.048 salida): 422-448 tok/s agregados con DFlash2 (163-186 por flujo) y 282-286 tok/s sin especulación. Con 2 tarjetas en TP2 y 16 flujos a 1M: ~4.890 tokens (la ficha del autor se corta en este dato).

## Requisitos de hardware

- VRAM necesaria en una tarjeta: pesos estáticos 3,71 GiB + expertos enrutados 11,44 GiB + arena de activaciones 2,77 GiB + KV cache de 12,02 GiB para 1M con 4 secuencias, sobre ~27,1 GiB reclamables tras driver, colas y 768 MiB de margen.
- GPU objetivo: AMD Radeon AI PRO R9700 (32 GB, gfx1201, RDNA4) con ROCm. No se documenta compatibilidad con GPUs NVIDIA ni con modelos AMD de menor VRAM.
- Con 16 secuencias a 1M el arranque falla por 0,79 GiB; a 524.288 tokens el perfil de 16 slots cabe.
- Motor de despliegue: Radiance 2.5.0 o superior (`stilldeadcode/radiance`). No se indican vLLM, llama.cpp, Ollama ni TGI; el formato `.rad` es específico de Radiance.
- KV cache a 10,70 KiB por token (int8), más ~125 MiB de estado recurrente fijo por slot para las capas DeltaNet.
- Alternativa en dos tarjetas: usar la build de 4 bits en TP2, que también alcanza 1M de contexto con 16 secuencias, mayor precisión y velocidad equivalente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Rendimiento | Licencia |
|---|---|---|---|---|---|
| Esta build (3-bit experts) | 35B totales / 3B activos | 1.048.576 en 1 tarjeta | 3-bit expertos + int8 troncal | MMLU 74,08 %; KL 0,0579 | Apache 2.0 |
| Build 4-bit (IQ4R-V4, mismo autor) | 35B / 3B | ~786.000 en 1 tarjeta; 1M en TP2 | 4-bit trellis | MMLU 75,90 %; KL 0,0318 | Apache 2.0 |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2 | 35B / 3B | no disponible | BF16 (modelo base) | no disponible | no disponible |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B / 3B | no disponible | no disponible (fuente del drafter) | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantización a 3 bits introduce mayor degradación: KL de 0,0579 frente a 0,0318 de la build de 4 bits, y coincidencia top-1 del 89,9 % frente al 92,6 %.
- El ajuste "uncensored" puede reducir los mecanismos de seguridad del modelo base; conviene evaluar el comportamiento en producción antes de exponerlo a usuarios finales.
- El modelo solo está empaquetado para Radiance 2.5.0+ en GPUs AMD RDNA4 con ROCm; no hay soporte documentado para motores estándar del ecosistema (vLLM, llama.cpp, Ollama) ni para hardware NVIDIA.
- A 1M de contexto solo caben 4 secuencias simultáneas en una tarjeta; 16 secuencias exigen bajar a 524.288 tokens o pasar a dos GPUs.
- La latencia al primer token a 1.040.155 tokens es de 165 segundos (prefill 6.309 tok/s), poco adecuada para aplicaciones interactivas a esa longitud.
- La decodificación especulativa DFlash2 varía según la predictibilidad del texto, por lo que los datos de tok/s no son estables entre ejecuciones.
- El repositorio upstream de Radiance en Codeberg no está accesible en diciembre de 2026; los enlaces apuntan a una copia no oficial en GitHub.
- Los idiomas soportados no están especificados en la información disponible.
- Los datos de benchmark del autor no incluyen la metodología completa del MMLU ni el hardware exacto de referencia para el modelo BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeuralNotwerk/Qwen4-35B-A3B-Uncensored-Heretic-v2-Radiance-U3experts-BF16ngram-DFlash2-1M-R9700
- Modelo base (uncensored): https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Build de 4 bits del mismo autor: https://huggingface.co/NeuralNotwerk/Qwen4-35B-A3B-Uncensored-Heretic-v2-Radiance-IQ4R-V4-BF16ngram-DFlash2-R9700
- Copia no oficial del repositorio de Radiance: https://github.com/NeuralNotwerk/StillDeadcode-Radiance
- Repositorio upstream de Radiance (no accesible a diciembre de 2026): codeberg.org/StillDeadcode/radiance
- Artículos referenciados en los tags: arxiv:2604.18556 y arxiv:2605.00649 (títulos no disponibles en la información proporcionada)
