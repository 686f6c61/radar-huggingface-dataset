# RTorney/Nanbeige4.3-3B-Tarkh-v2

## Resumen

Nanbeige4.3-3B-Tarkh-v2 es una cuantización de precisión mixta del modelo Nanbeige/Nanbeige4.3-3B, publicada por el usuario RTorney bajo el formato propietario `.tarkh` (TARKH001) y el motor de inferencia Tarkh v2.0. No es un modelo nuevo entrenado desde cero, sino una recompresión agresiva del checkpoint base: reduce los 7,77 GiB del BF16 original a 1,65 GiB (3,40 bits por peso) mediante cuantización vectorial en trellis (TVQ) combinada con PV-Tuning. El objetivo declarado es llevar un transformer denso de aproximadamente 4,17B parámetros a dispositivos sin GPU dedicada: móviles Android e iOS de 4-6 GB de RAM, Raspberry Pi 5 y equipos de escritorio modestos.

El modelo base es un transformer denso con arquitectura "looped" (22 capas físicas ejecutadas en dos pasadas, lo que equivale a 44 capas lógicas) y una ventana de contexto de 128K tokens. La ficha del autor destaca que la cuantización preserva el 100% de las capacidades de tool calling multilingüe en su batería de 16 tareas, con una degradación de perplejidad de solo +0,79% frente a BF16. Es relevante ahora porque demuestra que la compresión sub-3,5 bits con calibración por rol de tensor puede mantener competencias críticas para agentes (function calling, JSON válido) en hardware extremadamente limitado, aunque a costa de una pérdida notable en benchmarks de conocimiento y aritmética.

Conviene subrayar que se trata de un artefacto de cuantización, no de un modelo con entrenamiento propio: hereda íntegramente las capacidades y limitaciones del Nanbeige4.3-3B original, y añade un borrador especulativo (dflash2) empaquetado aparte para acelerar la decodificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con capas "looped" (22 capas físicas x 2 pasadas = 44 lógicas) |
| Parametros totales | ~4,17B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | Formato propietario `.tarkh` (TARKH001) con precision mixta: TVQ2 (MLP), TVQ3 (atención y MLP protegidas), TVQ4 (lm_head), INT8 (embeddings), BF16/FP32 (RMSNorm); 3,40 bpw |
| Idiomas soportados | No disponible (el borrador especulativo incluye una lista corta multilingüe de 16K, pero no se detalla el conjunto completo) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tarkh` (TARKH001), más un paquete `.pack` para decodificación especulativa |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de tipo "looped": 22 capas físicas que se ejecutan en dos pasadas, dando lugar a 44 capas lógicas, con un total de aproximadamente 4,17B parámetros. La model card no aporta detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base; esa información corresponde a la ficha original de Nanbeige y no se reproduce aquí.

La contribución técnica de esta publicación es el pipeline de cuantización: cada rol de tensor recibe una precisión distinta calibrada de extremo a extremo. Las proyecciones MLP usan TVQ2 (trellis vectorial de 2 bits con PV-Tuning), atención y MLP protegidas usan TVQ3, la cabeza de salida usa TVQ4 para preservar logits de vocabulario completo, los embeddings se guardan en INT8 con escala afín por fila y las RMSNorm se mantienen en BF16/FP32 exacto. Además, se incluye un borrador especulativo de 3 capas (DF2P v2, 264 MiB) con verificación sin pérdida, pensado para acelerar la decodificación en el motor C++20 `quanta_core`.

## Capacidades

- Generación de texto y razonamiento general, heredados del Nanbeige4.3-3B base.
- Tool calling y function calling multilingüe: la evaluación del autor reporta 16/16 tareas superadas con JSON válido, nombres de herramienta y argumentos exactos al 100%.
- Capacidad de abstención correcta cuando no procede invocar una herramienta (100% en la batería de evaluación).
- Razonamiento multi-paso y uso como agente, con contexto de hasta 128K tokens.
- Generación de código: mantiene el 96,2% del rendimiento BF16 en HumanEval según los datos del autor.
- Decodificación especulativa integrada mediante el paquete dflash2, con verificación sin pérdida.
- Capacidades multilingües parciales (el borrador incluye una lista corta multilingüe de 16K, pero no se detalla el conjunto de idiomas del modelo).
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Asistentes de voz o chat en móviles Android e iOS de 4-6 GB de RAM: el peso de 1,65 GiB deja margen para el contexto y el runtime, permitiendo inferencia local sin conexión.
- Agentes de tool calling en el borde: con 16/16 en la batería de evaluación y JSON válido al 100%, es adecuado para orquestar APIs ligeras en dispositivos sin GPU.
- Automatización doméstica sobre Raspberry Pi 5 (8-16 GB): despliegue de un asistente con contexto largo para consultas y control de dispositivos.
- Enrutamiento y clasificación de intenciones en pipelines locales: la capacidad de abstención y el formato JSON estructurado lo hacen útil como primer eslabón de un sistema de agentes.
- Prototipado y demos offline en portátiles sin GPU dedicada, gracias al motor `quanta_core` y al bajo consumo de memoria.
- Generación de código asistida en entornos con recursos limitados, aceptando la pérdida de calidad frente a BF16 (96,2% de retención en HumanEval).
- Evaluación de técnicas de cuantización extrema: sirve como referencia reproducible para investigadores que comparan TVQ frente a GGUF K-quants.

## Benchmarks y rendimiento

Datos publicados por el autor (protocolo congelado, seed=42):

| Variante | Tamano | MMLU | ARC-C | HellaSwag | WinoGrande | Media 4 bench | GSM8K | HumanEval | PPL WT2 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 oficial | 7,77 GiB | 59,74% | 47,70% | 61,60% | 58,25% | 56,82% | 67,00% | 15,85% | 34,987 |
| Q4_K_M oficial | 2,60 GiB | 58,16% | 47,95% | 60,80% | 58,64% | 56,39% | 62,50% | 14,02% | 30,806 |
| Q3_K_M comunidad | 2,02 GiB | 52,02% | 40,53% | 58,60% | 58,25% | 52,35% | 51,00% | 15,85% | 33,649 |
| Tarkh v2.0 | 1,65 GiB | 42,72% | 41,38% | 53,60% | 57,85% | 48,89% | 35,00% | 15,24% | 37,931 |

| Metrica de fidelidad | Tarkh v2.0 |
|---|---:|
| Delta de perplejidad vs BF16 | +0,79% |
| Divergencia KL forward vs BF16 | 0,4373 |
| Acuerdo Top-1 / Top-5 | 76,07% / 94,61% |
| Tool calling multilingüe (16 tareas) | 16/16 (100%) |

## Requisitos de hardware

- VRAM/RAM estimada: 1,65 GiB para los pesos; con contexto de 128K y overhead del runtime, se recomienda al menos 3-4 GB libres.
- Cabe en móviles de 4-6 GB de RAM (Android e iOS) y en Raspberry Pi 5 de 8-16 GB.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU ARM64 y x86-64. En escritorio puede ejecutarse en cualquier GPU con más de 4 GB de VRAM.
- Opciones de despliegue: exclusivamente el motor Tarkh v2.0 (`quanta_core`, C++20) con el paquete dflash2 para decodificación especulativa. No es compatible con llama.cpp, vLLM, Ollama ni TGI, al usar un formato propietario.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Formato |
|---|---|---:|---:|---|---|
| Nanbeige4.3-3B-Tarkh-v2 | ~4,17B | 128K | 1,65 GiB | Apache 2.0 | `.tarkh` |
| Nanbeige4.3-3B BF16 | ~4,17B | 128K | 7,77 GiB | Apache 2.0 | safetensors |
| Nanbeige4.3-3B Q4_K_M | ~4,17B | 128K | 2,60 GiB | Apache 2.0 | GGUF |
| Nanbeige4.3-3B Q3_K_M | ~4,17B | 128K | 2,02 GiB | Apache 2.0 | GGUF |

En calidad media de 4 benchmarks, Tarkh v2.0 (48,89%) queda por debajo de Q3_K_M (52,35%) y de Q4_K_M (56,39%), pero es un 18% más pequeño que Q3_K_M y mantiene mejor el tool calling (16/16 frente a 14/16). La comparación con modelos de otros fabricantes no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Degradación notable en conocimiento (MMLU 42,72% frente a 59,74% en BF16) y en aritmética multi-paso (GSM8K 35,00% frente a 67,00%): no es adecuado para tareas que dependan de razonamiento matemático fiable.
- Pérdida de fidelidad medible: acuerdo Top-1 del 76,07% con BF16, lo que implica divergencias en generación libre.
- Formato y motor propietarios: no hay soporte en llama.cpp, vLLM, Ollama ni TGI, lo que limita la portabilidad y crea dependencia del proyecto Tarkh.
- Idiomas soportados no documentados; el rendimiento multilingüe fuera de la lista corta del borrador especulativo es incierto.
- Riesgo de alucinación inherente al modelo base, agravado por la compresión a 2-3 bits en las proyecciones MLP.
- Sesgos del modelo original no evaluados en esta ficha; se desconoce si la cuantización los amplifica.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Nanbeige4.3-3B antes de desplegar en producción.
- El autor recomienda explícitamente subir a modelos mayores (MiniCPM5-15B o Qwen4-35B) en dispositivos de 8-12 GB si la calidad es prioritaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RTorney/Nanbeige4.3-3B-Tarkh-v2
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Repositorio del motor Tarkh: https://github.com/RubenTorney/tarkh
- Documento de calidad v2: https://github.com/RubenTorney/tarkh/blob/main/docs/QUALITY-PAPER-v2.md
- Protocolo de evaluación: https://github.com/RubenTorney/tarkh/blob/main/benchmarks/QUALITY-PROTOCOL.md
