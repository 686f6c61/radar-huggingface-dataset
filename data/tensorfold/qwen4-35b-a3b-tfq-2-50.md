# TensorFold/Qwen4-35B-A3B-TFQ-2.50

## Resumen

Qwen4-35B-A3B-TFQ-2.50 es un checkpoint cuantizado del modelo Qwen/Qwen4-35B-A3B, publicado por TensorFold bajo la técnica propia TFQ (TensorFold Quantization) en su variante Compact a 2,50 bits por peso (bpw). Se trata de una cuantización mixta que aplica el formato TFP6 (zero-LUT, aritmética entera nativa sobre int8 con signo) exclusivamente a las matrices de los expertos enrutados del MoE, manteniendo intactos en BF16/F32 los 1.266 tensores no-MoE (atención, embeddings, lm_head, torre de visión y cabeza MTP). El objetivo es reducir un modelo de 105,85 GiB en BF16 hasta 55,18 GiB en disco y 17,03 GiB de VRAM, permitiendo su ejecución en una única GPU de 24 GB.

El modelo base es un MoE de Qwen con 40 capas, 256 expertos enrutados más un experto compartido, 4 Hyper-Connections, atención híbrida GatedDeltaNet + Indexed Attention, una torre ViT de 27 capas para visión y una tabla PLE (Per-Layer Embedding) de n-gramas hasheada de 128 shards que ocupa 38,15 GiB y reside en RAM de host o mmap sobre NVMe. El pipeline declarado es image-text-to-text, por lo que conserva capacidades multimodales.

La relevancia de esta ficha radica en que demuestra una ruta práctica para servir un MoE multimodal de gran tamaño en hardware de consumo: la cuantización a 2,50 bpw preserva un 92,38 % de coincidencia top-1 respecto al BF16 y un incremento de perplejidad de solo +0,432 %, con un KL retenido de 0,073225 sobre calibración A8. Es, por tanto, un punto intermedio entre las variantes Micro (2,00 bpw) y Balanced (3,00 bpw) de la misma familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer híbrido (GatedDeltaNet + Indexed Attention), 40 capas, 256 expertos enrutados + 1 compartido, 4 Hyper-Connections, torre ViT de 27 capas, cabeza MTP de 1 capa MoE, tabla PLE de n-gramas hasheada de 128 shards |
| Parametros totales | 24.485.178.003 (según safetensors del repo cuantizado); el modelo base se denomina comercialmente 35B-A3B |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ TFP6 (zero-LUT, int8 con signo nativo, A8); 2,50 bpw promedio en expertos enrutados con suelo duro de 2,0 bpw, capas L00 y L39 a 3,0 bpw, expertos compartidos a 5,0 bpw; tensores no-MoE en BF16/F32 sin tocar |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (TFQ/TFP6), 40 shards verificados con XXH64 |

## Arquitectura y entrenamiento

El checkpoint no entrena: cuantiza directamente desde los pesos BF16 nativos del modelo base Qwen4-35B-A3B. La arquitectura del base combina atención híbrida GatedDeltaNet con Indexed Attention en 40 capas, un bloque MoE con 256 expertos enrutados más un experto compartido, cuatro Hyper-Connections y una tabla PLE (Per-Layer Embedding) de n-gramas hasheada distribuida en 128 shards que se consulta por gather de token-ID sin matmuls. Incorpora además una torre ViT de 27 capas para entrada de imagen y una cabeza MTP (Multi-Token Prediction) de una capa MoE.

El proceso de cuantización aplica calibración secuencial en dos etapas con Hessian-LDLQ-H ponderada por w² por experto, y una asignación de tasa MCKP con jacobiano SwiGLU temperado. Las 30.720 matrices de expertos enrutados se cuantizan a TFP6, mientras que los 1.266 tensores no-MoE se preservan íntegros en BF16/F32. La calibración reporta un KL retenido de 0,073225 sobre el conjunto A8, una coincidencia top-1 del 92,38 % y un incremento de perplejidad de +0,432 % respecto al BF16. Los 40 shards están verificados con hash XXH64.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno, heredado del modelo base Qwen4.
- Codificación de software (el repo incluye el tag `coding`).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con torre ViT de 27 capas conservada en BF16.
- Predicción multi-token mediante la cabeza MTP de una capa MoE.
- Capacidades de agente y razonamiento multi-paso, presumiblemente vía el modelo base (no detalladas en la información disponible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un MoE multimodal en una única RTX 4090 o 3090: con 17,03 GiB de VRAM en modo multimodal completo y ~7,0 GiB de margen para KV, se puede servir el modelo con visión y MTP activos en hardware de consumo, algo inviable con el BF16 de 105,85 GiB.
- Asistente de código en estación de trabajo local: el tag `coding` y la ventana de contexto del base (no especificada) permiten usar el modelo para autocompletado, revisión y generación de parches dentro de un IDE, manteniendo los pesos en una sola GPU de 24 GB.
- Procesamiento de documentos con imagen y texto: la torre ViT conservada en BF16 permite tareas de image-text-to-text (OCR, VQA, extracción de tablas) sin sacrificar la rama visual a la cuantización.
- Servicio de chat multi-turno con contexto largo: el margen de KV de ~7,0 GiB en 24 GB permite sostener conversaciones largas con caché de atención amplia, apoyándose en la tabla PLE en RAM de host para no consumir VRAM.
- Inferencia en Apple Silicon de 64/96 GB: el checkpoint completo (55,18 GiB) cabe residente en memoria unificada, habilitando prototipado y evaluación local en Mac sin GPU dedicada.
- Evaluación e investigación de técnicas de cuantización: los cinco puntos de la familia TFQ (2,00 a 4,50 bpw) con métricas KL, top-1 y ΔPPL publicadas permiten estudiar la curva calidad-tamaño de un MoE multimodal de forma reproducible.
- Despliegue en GPU de 16 GB en modo solo texto: con 14,60 GiB de VRAM y ~1,4 GiB de margen KV, es viable en RTX 5080, 4080 o 4060 Ti de 16 GB para tareas conversacionales sin visión.

## Benchmarks y rendimiento

Los datos publicados en la model card son métricas de fidelidad de cuantización respecto al BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). Se presentan a continuación junto con las variantes de la familia:

| Checkpoint | bpw | VRAM GPU (full / texto) | Disco total (con PLE en CPU) | KL retenido (A8) | Top-1 | ΔPPL |
|---|---:|---:|---:|---:|---:|---:|
| TFQ-Micro-2.00bpw | 2,00 | 15,15 / 12,72 GiB | 53,30 GiB | 0,117569 | 90,40 % | +2,132 % |
| TFQ-Compact-2.50bpw (este) | 2,50 | 17,03 / 14,60 GiB | 55,18 GiB | 0,073225 | 92,38 % | +0,432 % |
| TFQ-Balanced-3.00bpw | 3,00 | 18,91 / 16,48 GiB | 57,06 GiB | 0,049225 | 93,55 % | +0,251 % |
| TFQ-Pro-4.00bpw | 4,00 | 22,66 / 20,23 GiB | 60,81 GiB | 0,028033 | 95,14 % | +0,128 % |
| TFQ-Ultra-4.50bpw | 4,50 | 24,54 / 22,11 GiB | 62,69 GiB | 0,023324 | 95,59 % | +0,166 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 17,03 GiB en modo multimodal completo con MTP; 14,60 GiB en modo solo texto (ViT y MTP offloaded).
- GPU de 24 GB: RTX 4090 o RTX 3090 ejecutan el modelo completo con ~7,0 GiB de margen KV (multimodal) o ~9,4 GiB (solo texto). El PLE de 38,15 GiB permanece en RAM de host o mmap sobre NVMe.
- GPU de 16 GB: RTX 5080, RTX 4080 o RTX 4060 Ti de 16 GB ejecutan el modo solo texto con ~1,4 GiB de margen KV.
- Apple Silicon: Macs de 64 GB o 96 GB alojan los 55,18 GiB completos en memoria unificada; Macs de 24–36 GB requieren mmap del PLE sobre SSD.
- Requisito de RAM de host: al menos ~38–40 GiB libres para el PLE si no se hace mmap desde NVMe.
- Opciones de despliegue: el repo declara `inference: false` y el formato TFQ/TFP6 es propietario; no se indica soporte en vLLM, llama.cpp, Ollama o TGI en la información disponible. El ecosistema de referencia es el repositorio TensorFold/TFQ (github.com/ashhart/TensorFold y github.com/ashhart/TFQ).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 35B-A3B (24,49B en safetensors) | no disponible | Apache-2.0 | Hugging Face, 105,85 GiB | Referencia de calidad; requiere >100 GiB de VRAM o memoria unificada |
| TFQ-Compact-2.50bpw (este) | 24,49B en safetensors | no disponible | Apache-2.0 | Hugging Face, 55,18 GiB | 17,03 GiB VRAM, top-1 92,38 %, ΔPPL +0,432 % |
| TFQ-Balanced-3.00bpw | 24,49B en safetensors | no disponible | Apache-2.0 | Hugging Face, 57,06 GiB | 18,91 GiB VRAM, top-1 93,55 %, ΔPPL +0,251 % |
| TFQ-Micro-2.00bpw | 24,49B en safetensors | no disponible | Apache-2.0 | Hugging Face, 53,30 GiB | 15,15 GiB VRAM, top-1 90,40 %, ΔPPL +2,132 % |

No se dispone de información sobre modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2,50 bpw introduce una degradación medible: 7,62 % de pérdida de coincidencia top-1 y +0,432 % de perplejidad respecto al BF16. Para tareas sensibles a la precisión numérica (matemáticas, código crítico) conviene evaluar las variantes Balanced o Pro.
- El formato TFQ/TFP6 es propietario y el repo declara `inference: false`; no hay garantía de soporte en los runtimes estándar (vLLM, llama.cpp, TGI), lo que limita su integración en producción sin adaptar el stack de TensorFold.
- El PLE de 38,15 GiB debe residir en RAM de host o en NVMe vía mmap; un sistema con menos de ~40 GiB de RAM libre o sin SSD rápido puede sufrir latencias severas en el arranque y en la generación.
- El modelo base no publica en esta ficha información sobre sesgos, idiomas soportados ni evaluación de alucinación; se heredan los riesgos del Qwen4-35B-A3B original, no documentados aquí.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse que el modelo base Qwen4-35B-A3B mantenga la misma licencia y condiciones en su repositorio original.
- El checkpoint tiene 27 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado el 2026-12-04) sin validación comunitaria independiente.
- No se especifican la longitud de contexto, los idiomas ni el soporte de tool calling; cualquier despliegue en producción debe validar estas capacidades empíricamente antes de asumirlas.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-2.50
- Modelo base BF16: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante TFQ Micro 2.00bpw: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Micro-2.00bpw
- Variante TFQ Balanced 3.00bpw: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Balanced-3.00bpw
- Variante TFQ Pro 4.00bpw: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Pro-4.00bpw
- Variante TFQ Ultra 4.50bpw: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Ultra-4.50bpw
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Sitio de Qwen: https://qwenlm.github.io/
- Licencia Apache-2.0: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-2.50/blob/main/LICENSE
