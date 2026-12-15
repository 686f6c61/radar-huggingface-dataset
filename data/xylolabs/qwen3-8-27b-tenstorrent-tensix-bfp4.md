# Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3.8-27B-Tenstorrent-Tensix-BFP4 es una cuantización en bloque de punto flotante (block floating point, BFP4) de Qwen/Qwen3.8-27B, realizada por Xylolabs y empaquetada específicamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El modelo base es un transformer denso de 27.000 millones de parámetros, nativo vision-lenguaje, desarrollado por Qwen (Alibaba), con control flexible de razonamiento y capacidad para tareas agénticas de largo horizonte. Esta variante reduce el peso empaquetado a 19,414 GB mediante cuantización bfloat4_b en atención, DeltaNet y MLP, manteniendo la LM head en bfloat8_b y el resto en bf16.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 27B en hardware de Tenstorrent con un formato de pesos optimizado para los tiles Tensix, algo que no cubren las herramientas estándar de cuantización (GGUF, AWQ, GPTQ) orientadas a GPU. El paquete incluye tiles empaquetados (tensix_pack.json, quant4.json) y se carga mediante tensix-runner o se desempaqueta a BF16 con tensix-bfp-gptq. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención, DeltaNet y MLP; nativo vision-lenguaje |
| Parámetros totales | 27B (según el nombre del modelo base; recuento sin verificar) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | BFP4 (bfloat4_b en atención, DeltaNet y MLP; bfloat8_b en LM head; resto bf16) y BFP8 (bfloat8_b en atención, DeltaNet y MLP; resto bf16) |
| Idiomas soportados | No disponibles (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (tensix_pack.json, quant4.json); desempaquetable a BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso construido sobre la base arquitectónica de Qwen3.5, con módulos de atención, DeltaNet y MLP. Es un modelo nativo vision-lenguaje que comprende imágenes y vídeos, con control flexible de pensamiento: el modo thinking está activado por defecto, puede desactivarse por petición, la profundidad de razonamiento se ajusta con `reasoning_effort` y el contexto de razonamiento histórico se conserva mediante `preserve_thinking`. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

La cuantización de Xylolabs aplica block floating point a los tiles Tensix: en BFP4, atención, DeltaNet y MLP usan bfloat4_b, la LM head usa bfloat8_b y el resto queda en bf16, con un tamaño empaquetado de 19,414 GB y una KL media frente a BF16 de 0,02894 (medida sobre 16.240 posiciones de cuatro textos en inglés y coreano, con límite de 1,5 veces la referencia Q4_K_M). La variante BFP8 usa bfloat8_b en atención, DeltaNet y MLP, con 32,770 GB empaquetados y una KL media de 0,00074 sobre 4.094 posiciones de WikiText-2 y Wikipedia en coreano. El empaquetado requiere tensix-runner `e4361257` o superior.

## Capacidades

- Generación de texto, razonamiento, código, matemáticas y trabajo profesional y de investigación.
- Comprensión nativa de imagen y vídeo (pipeline image-text-to-text).
- Control flexible de pensamiento: modo thinking activable o desactivable por petición, ajuste de profundidad con `reasoning_effort` y retención de razonamiento histórico con `preserve_thinking`.
- Ejecución agéntica: planificación autónoma y manejo de retroalimentación del entorno para completar tareas de extremo a extremo.
- Compatibilidad con harnesses y herramientas de desarrollo populares.
- Capacidades multilingües: la evaluación de cuantización cubre inglés y coreano; el conjunto completo de idiomas no está disponible.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información proporcionada.

## Casos de uso

- Razonamiento agéntico de largo horizonte en NPU Tenstorrent: el modelo puede planificar y ejecutar tareas multi-paso con retroalimentación del entorno, aprovechando el control de `reasoning_effort` para equilibrar profundidad y latencia en despliegues sobre Wormhole o Blackhole.
- Comprensión de documentos con imágenes y vídeo: al ser un modelo nativo vision-lenguaje, puede analizar capturas, diagramas o fotogramas de vídeo en flujos de extracción de información y resumen.
- Asistencia de programación en entornos con hardware Tenstorrent: generación y revisión de código con modo thinking activable para tareas complejas y desactivable para autocompletado rápido.
- Investigación y trabajo profesional asistido: redacción técnica, análisis de datos y síntesis de documentación con contexto de razonamiento persistente entre turnos.
- Evaluación de cuantización y despliegue en NPU: el paquete BFP4 permite medir el impacto de la cuantización (KL media 0,02894 frente a BF16) en cargas reales antes de pasar a producción.
- Prototipado de agentes con herramientas de desarrollo existentes: la compatibilidad con harnesses populares facilita integrar el modelo en stacks ya establecidos sin reescribir la orquestación.
- Despliegue con presupuesto de memoria reducido: el formato empaquetado de 19,414 GB frente a los 32,770 GB de BFP8 permite ejecutar el modelo en configuraciones de NPU con menos memoria disponible.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), p300c, batch 1, decodificación trazada simple (MTP desactivado), tensix-runner sobre TT-NN 0.83.0:

| Carpeta | Prefill pp512 (tok/s) | Primer token, prompt de 512 tokens (ms) | Decode tg128 (tok/s) | Decode a profundidad 4096 (tok/s) | Potencia de decode (W) |
|---|---:|---:|---:|---:|---:|
| BFP8 (`bfp8-packed/`) | 1.303 | 393,0 | 10,9 | 10,8 | 107,4 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de calidad son las KL medias frente a BF16: 0,02894 para BFP4 y 0,00074 para BFP8.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent (Wormhole y Blackhole). No está pensado para GPU convencional.
- Tamaño empaquetado: 19,414 GB (BFP4) y 32,770 GB (BFP8); el repositorio completo ocupa 47,9 GB.
- VRAM estimada para inferencia en GPU: no disponible (el formato de pesos es específico de Tensix y no se carga directamente en GPU).
- GPU recomendadas: no aplica; el despliegue es sobre Tenstorrent Blackhole (p300c, TT-QuietBox 2) o Wormhole.
- Opciones de despliegue: tensix-runner (`e4361257`+) para ejecución directa; tensix-bfp-gptq para desempaquetar a BF16. El modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed, pero esta cuantización BFP4 no.
- Latencia y throughput conocidos: en Blackhole p300c con BFP8, prefill pp512 de 1.303 tok/s, primer token en 393,0 ms con prompt de 512 tokens, decode tg128 de 10,9 tok/s y 10,8 tok/s a profundidad 4096, con 107,4 W de potencia en decode. No hay datos de rendimiento para BFP4 en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3.8-27B Tensix BFP4 (este) | 27B | No disponible | Tiles Tensix empaquetados | Apache 2.0 | Hugging Face (136 descargas) |
| Xylolabs Qwen3.8-27B Tensix BFP8 | 27B | No disponible | Tiles Tensix empaquetados | Apache 2.0 | Hugging Face (misma familia) |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible | Safetensors (Transformers) | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento de benchmarks de calidad para comparar frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una KL media de 0,02894 frente a BF16, superior a la de BFP8 (0,00074); puede degradar la calidad en tareas sensibles.
- El formato de pesos es específico de Tenstorrent Tensix y no se carga en GPU ni en los runners estándar (vLLM, llama.cpp, Ollama); requiere tensix-runner `e4361257`+ o desempaquetado previo a BF16.
- Los datos de evaluación de la cuantización solo cubren inglés y coreano, por lo que el impacto en otros idiomas no está verificado.
- No hay datos publicados de benchmarks de calidad (MMLU, HumanEval, GSM8K) para esta variante.
- El recuento de parámetros de 27B proviene del nombre del modelo base y está marcado como no verificado.
- Riesgo de alucinación y sesgos: no hay información específica en la documentación proporcionada; son riesgos inherentes al modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente no afiliada a Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El contexto máximo no está documentado en la información disponible; la versión alojada en Qwen Cloud anuncia 1M de contexto por defecto, pero no se confirma para estos pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Model card upstream: https://huggingface.co/Qwen/Qwen3.8-27B/blob/37561816e66b5b9153b1b64c10968c18c1e6f4a0/README.md
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: https://huggingface.co/Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Qwen Cloud (servicio alojado): https://www.qwencloud.com/models/qwen3.8-27b
