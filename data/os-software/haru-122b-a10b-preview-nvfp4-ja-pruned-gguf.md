# OS-Software/Haru-122B-A10B-Preview-NVFP4-JA-Pruned-GGUF

## Resumen

Haru-122B-A10B-Preview-NVFP4-JA-Pruned-GGUF es una compilación GGUF en formato NVFP4 del modelo Haru-122B-A10B-Preview, desarrollado por higurashi-ai y redistribuido por OS-Software. Se trata de un modelo de voz a voz (audio-to-audio) con arquitectura MoE (mixture of experts) orientado a conversación de voz en japonés en modo full-duplex, es decir, con solapamiento de turnos y capacidad de escuchar y hablar simultáneamente.

La variante presentada aplica un podado de expertos (expert pruning) calibrado específicamente para japonés, reduciendo el número de expertos enrutados por capa de 256 a 192 o 160, sin dequantizar ni recuantizar los pesos: los expertos retenidos conservan los pesos NVFP4 originales bit a bit. Según la model card, esto reduce el tamaño del GGUF de 72,3 GiB a 57,1 GiB (versión 192e) o 49,5 GiB (versión 160e), lo que permite cargar más capas de expertos en VRAM y ejecutar el modelo en equipos con 64 GB de RAM.

Es relevante porque demuestra una técnica de compresión agresiva y sin pérdida de precisión sobre modelos MoE grandes de voz, manteniendo compatibilidad directa con el runtime `haru_llama` (basado en llama.cpp con CUDA) y con un presupuesto de latencia de 133,3 ms por frame (7,5 Hz) para conversación en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con 48 capas MoE y top-8 expertos enrutados por token |
| Parametros totales | 78.610.881.024 (~78,6 mil millones, según metadatos del Hub) |
| Parametros activos | ~10B (según el nombre del modelo, A10B; no se detalla el desglose en la información disponible) |
| Longitud de contexto | 32.768 tokens (valor de referencia usado en los benchmarks de VRAM de la model card) |
| Tipos de cuantizacion | NVFP4 (4 bits de coma flotante, QAT) en formato GGML_TYPE_NVFP4; builds 192e y 160e |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (NVFP4), compatible con llama.cpp y `haru_llama` |

## Arquitectura y entrenamiento

El modelo base es Haru-122B-A10B-Preview, un modelo MoE de 122B parámetros totales con aproximadamente 10B activos, diseñado para diálogo de voz full-duplex en japonés. La arquitectura emplea 48 capas MoE con 256 expertos enrutados por capa y selección top-8. Los pesos originales fueron entrenados con QAT (quantization-aware training) en NVFP4, lo que permite cuantizar a 4 bits sin pérdida apreciable de calidad.

Esta variante concreta no reentrena el modelo: aplica un podado de expertos guiado por calibración en japonés sobre 16.214 posiciones repartidas en las 48 capas MoE. La calibración combina generación full-duplex en vivo a 7,5 Hz (5.668 frames de diálogo hablado multi-persona con solapamiento, backchannels y cambios de turno), teacher-forcing emocional y conversacional (4.342 tokens) y prefill de prompts de sistema y voz (6.204 tokens). Los expertos se ordenan por una métrica REAP ponderada y normalizada por capa (0,60 generación en vivo + 0,30 teacher forcing + 0,10 prefill), y se eliminan los de menor contribución mediante slicing binario directo de tensores NVFP4, sin dequantizar ni recuantizar. Los índices de expertos retenidos por capa se publican en `keep_plan.json`.

## Capacidades

- Conversación de voz a voz full-duplex en japonés, con solapamiento de turnos, backchannels (aizuchi) y transiciones de habla.
- Generación de audio condicionada por una tarjeta de personaje (character card) y una referencia de voz de 3 s a 3 min.
- Razonamiento y generación de texto en japonés como parte del pipeline de diálogo.
- Soporte de sesiones multi-turno con contexto de hasta 32.768 tokens.
- Ejecución en tiempo real con presupuesto de 133,3 ms por frame (7,5 Hz).
- Compatibilidad con `haru_llama` (llama.cpp + CUDA) sin modificaciones de código.
- API Python (`haru.DuplexSession`, `haru_llama.load_model`) para integración programática.
- No se documentan capacidades de tool calling, function calling, visión ni agentes multi-paso en la información disponible.

## Casos de uso

- Atención al cliente por voz en japonés: el modelo gestiona conversaciones habladas multi-turno con solapamiento natural gracias a su modo full-duplex y a una ventana de 32.768 tokens, adecuado para soporte telefónico o por VoIP donde la latencia percibida es crítica.
- Personajes virtuales y compañeros conversacionales: la combinación de character card, referencia de voz y diálogo full-duplex permite crear avatares hablados con personalidad y timbre consistentes, con latencia por debajo del presupuesto de 133,3 ms.
- Pruebas de interacción humano-máquina en investigación: el modelo sirve para estudiar turn-taking, backchannels y solapamiento en diálogo hablado japonés, con métricas de replay (coseno de hidden states y latentes de audio) publicadas para validar el podado.
- Doblaje y generación de audio conversacional: a partir de un guion y una referencia de voz, el modelo puede producir diálogo hablado en japonés con transiciones naturales entre turnos.
- Evaluación de técnicas de compresión MoE: los builds 192e y 160e con `keep_plan.json` y métricas de replay permiten comparar métodos de podado de expertos sin recuantización en un caso real de producción.
- Despliegue en equipos de gama alta con RAM limitada: la versión 160e (49,5 GiB) cabe en máquinas de 64 GB de RAM con margen para el sistema operativo, lo que facilita ejecutar un modelo de voz de gran tamaño en estaciones de trabajo locales.
- Integración en pipelines de agentes de voz: mediante la API Python `DuplexSession` se puede conectar el modelo a sistemas de telefonía o asistentes domésticos que requieran respuesta hablada en japonés.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí incluye métricas de fidelidad del podado frente al modelo NVFP4 original de 256 expertos:

| Build | Expertos enrutados | Tamano GGUF | Coseno hidden (replay) | Coseno latente de audio (replay) | Capas GPU en ~28,5 GiB VRAM | Latencia p50 |
|---|---|---|---|---|---|---|
| Upstream NVFP4 (256e) | 256 / capa (top-8) | 72,3 GiB | 1,00000 | 1,00000 | 8 | 53,5 ms/frame |
| 192e | 192 / capa (top-8) | 57,1 GiB | 0,99792 | 0,99921 | 11 | 52,1 ms/frame |
| 160e | 160 / capa (top-8) | 49,5 GiB | 0,99738 | 0,99905 | 13 | 50,3 ms/frame |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~28,5 GiB de pico con contexto de 32.768 tokens y 11 capas de expertos en GPU (192e) o 13 capas (160e).
- GPU recomendadas: RTX 5090 (32 GB) para 11 capas (192e) o 13 capas (160e); RTX 4090 o RTX 3090 (24 GB) para 4-6 capas (192e) o 5-8 capas (160e), ajustando a la baja si hay riesgo de OOM a 32k de contexto.
- RAM del sistema: 64 GB para la versión 160e con margen para el sistema operativo; la versión 192e ahorra ~15,2 GiB de RAM frente al modelo NVFP4 original.
- Cabe en GPU de consumo (RTX 4090/3090) solo parcialmente: los expertos se reparten entre VRAM y RAM del host mediante `--gpu-expert-layers`.
- Opciones de despliegue: `haru_llama` (llama.cpp + CUDA con parche de sesgo de router), servidor HTTP en `http://localhost:8998` y API Python `DuplexSession`. No se documenta soporte para vLLM, TGI ni Ollama.
- Latencia y throughput: p50 de 52,1 ms/frame (192e) y 50,3 ms/frame (160e) con ~28,5 GiB de VRAM y contexto de 32.768 tokens, por debajo del presupuesto de 133,3 ms/frame (7,5 Hz).
- En Windows con 96+ GB de RAM, la opción `--load-mode none` evita page faults durante los primeros turnos de conversación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Haru-122B-A10B-Preview-NVFP4 (upstream) | 122B totales / ~10B activos | 32.768 | Apache 2.0 | GGUF NVFP4 | 256 expertos/capa, 72,3 GiB, 8 capas GPU en ~28,5 GiB VRAM |
| Haru-122B-A10B-Preview-NVFP4-JA-Pruned 192e (este) | ~78,6B según Hub / ~10B activos | 32.768 | Apache 2.0 | GGUF NVFP4 | 192 expertos/capa, 57,1 GiB, 11 capas GPU |
| Haru-122B-A10B-Preview-NVFP4-JA-Pruned 160e (este) | ~78,6B según Hub / ~10B activos | 32.768 | Apache 2.0 | GGUF NVFP4 | 160 expertos/capa, 49,5 GiB, 13 capas GPU |
| Otros modelos de voz full-duplex en japonés | no disponible | no disponible | no disponible | no disponible | No se dispone de información en la búsqueda |

No se dispone de datos sobre modelos comparables de la misma categoría (voz a voz full-duplex en japonés) en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en japonés; no se documenta soporte para otros idiomas.
- El podado de expertos introduce una pérdida pequeña pero no nula: el coseno de hidden states baja a 0,99792 (192e) y 0,99738 (160e) frente al modelo original, y la retención de calibración REAP es del 99,10% y 97,64% respectivamente.
- El rendimiento en tiempo real depende de la configuración de `--gpu-expert-layers`; con demasiadas capas en GPU y contexto de 32k puede producirse OOM.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los pesos derivados deben cumplir también las condiciones del proyecto higurashi-ai/Haru.
- No se documentan evaluaciones de sesgos, alucinación ni seguridad conversacional; en producción conviene añadir filtros y supervisión.
- El modelo requiere una referencia de voz sobre la que el usuario tenga derechos de uso.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validación comunitaria es mínima.
- No se documenta soporte para tool calling, visión ni agentes multi-paso, lo que limita su uso fuera de escenarios de diálogo hablado.

## Enlaces

- Hugging Face: https://huggingface.co/OS-Software/Haru-122B-A10B-Preview-NVFP4-JA-Pruned-GGUF
- Modelo base: https://huggingface.co/higurashi-ai/Haru-122B-A10B-Preview
- Versión NVFP4 del base: https://huggingface.co/higurashi-ai/Haru-122B-A10B-Preview-NVFP4
- GGUF del base: https://huggingface.co/higurashi-ai/Haru-122B-A10B-Preview-GGUF
- Repositorio Haru: https://github.com/higurashi-ai/Haru
- Runtime haru_llama: https://github.com/higurashi-ai/Haru/tree/main/haru_llama
- Planes de expertos retenidos: `192e/keep_plan.json` y `160e/keep_plan.json` dentro del repositorio del modelo
