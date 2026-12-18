# WaveCut/Looped-Qwen3.8-27B-Adapter-NInfer-v3

## Resumen

Looped-Qwen3.8-27B-Adapter-NInfer-v3 es un adaptador de bucle (loop adapter) para el modelo Qwen3.8-27B, publicado por WaveCut como overlay específico para NInfer-all, un fork de NInfer. El adaptador transforma el modelo base en un transformer recurrente en profundidad: las capas centrales 24-39 se ejecutan tres veces por token, reentrando en cada pasada desde el estado dejado por la anterior y aplicando actualizaciones LoRA de bajo rango a sus proyecciones. La extrapolación entre pasadas se realiza mediante LoopCD-Hidden (arXiv:2610.02185), con un factor omega de 0.15 respecto a la pasada anterior.

El artefacto contiene únicamente los pesos del adaptador (689 tensores FP32, 62,85 M de parámetros, 251.566.080 bytes en un único fichero `.ninfer`), sin pesos base ni tokenizador. Se monta en tiempo de arranque con `--loop-adapter` sobre un artefacto Qwen3.8-27B de la misma geometría. Es relevante porque demuestra una vía de aumento de capacidad de razonamiento por profundidad recurrente sin multiplicar el número de parámetros del modelo base, y porque sirve de capa común sobre múltiples cuantizaciones del mismo modelo (groupwise-int Q4/Q5, GGUF IQ3_S, ternario PTQ1_0 y PQ2_0).

La licencia es MIT y el repositorio ocupa 0,3 GB. El adaptador requiere NInfer-all 2026-11-30.2 o superior; el NInfer original y versiones anteriores no lo leen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad recurrente (looped transformer): capas 24-39 ejecutadas 3 veces por token, con mezcladores de entrada y entre pasadas de rango 128 y actualizaciones LoRA de rango 16 (alpha 32) en proyecciones Gated DeltaNet (`qkv`, `a`, `b`, salida), atención (`q`, `k`, `v`, salida) y MLP (`up`, `down`), con compuerta por pasada; capas 40-51 con actualizaciones de rango 16 sin compuerta |
| Parametros totales | 62,85 M (solo el adaptador, 689 tensores FP32); el modelo base Qwen3.8-27B tiene 27B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.8-27B) |
| Tipos de cuantizacion | Adaptador en FP32; bases compatibles: groupwise-int Q4/Q5, GGUF IQ3_S, ternario PTQ1_0 y PQ2_0 (como `t2_g128_fp16`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.ninfer` (fichero único de 251.566.080 bytes, SHA-256 `8a0b891759ada19ae0b186b1e7fceac72c62e9cca91fc01c33cd7ba8c150b81a`); origen en safetensors (`v3.1/ckpt_200.safetensors`) |

## Arquitectura y entrenamiento

El adaptador implementa un esquema de profundidad recurrente sobre el bloque central del transformer Qwen3.8-27B. Las capas 24-39 se ejecutan tres veces por token: cada pasada posterior a la primera reentra en el núcleo desde el estado que dejó la pasada anterior y suma actualizaciones de bajo rango a las proyecciones del núcleo. Los mezcladores de entrada y entre pasadas son de rango 128, y las actualizaciones LoRA son de rango 16 con alpha 32, aplicadas con compuerta por pasada a las proyecciones Gated DeltaNet (`qkv`, `a`, `b` y salida), de atención (`q`, `k`, `v` y salida) y de MLP (`up` y `down`). Las capas 40-51 reciben actualizaciones de rango 16 sin compuerta.

La extrapolación entre pasadas la realiza LoopCD-Hidden (arXiv:2610.02185), con omega 0.15 contra la pasada anterior. El adaptador se convierte desde el checkpoint v3.1/ckpt_200 de Jason Titus (sliderforthewin/Looped-Qwen3.8-27B) con la herramienta `tools.convert` y la receta `loop_adapter`. No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. El artefacto conserva el tower de visión, el tokenizador, la cabeza MTP y los drafters del artefacto base; sin `--loop-adapter` el base se ejecuta como el modelo original.

## Capacidades

- Generación de texto y razonamiento con profundidad efectiva aumentada por la reejecución del núcleo (tres pasadas por token sobre las capas 24-39).
- Razonamiento multi-paso, favorecido por el esquema recurrente y la extrapolación LoopCD-Hidden entre pasadas.
- Capacidades heredadas del base Qwen3.8-27B: generación de código, matemáticas y visión (el tower de visión se mantiene en el artefacto base).
- Decodificación especulativa mediante la cabeza MTP y los drafters del base (Qwen3.8-27B MTP head, DFlash2 de z-lab, proposal head), que se conservan con el bucle.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de pensamiento (etiquetas think): no disponible explícitamente, aunque el tag `reasoning` aparece en el repositorio.

## Casos de uso

- Razonamiento matemático y de varios pasos: el esquema de tres pasadas por token sobre las capas centrales permite al modelo refinar representaciones intermedias antes de emitir el token, lo que resulta adecuado para problemas donde la profundidad de cómputo importa más que el número de parámetros.
- Evaluación de profundidad recurrente en investigación: el adaptador sirve como experimento controlado para medir el efecto de la reejecución del núcleo y la extrapolación LoopCD-Hidden sobre un base fijo de 27B.
- Despliegue sobre cuantizaciones ternarias o de baja precisión: al ser un overlay independiente de los pesos base, puede montarse sobre variantes IQ3_S, PTQ1_0 o PQ2_0 para mantener el bucle en escenarios con restricciones de memoria.
- Generación de código asistida: hereda del base la capacidad de código y se beneficia de la decodificación especulativa con MTP/DFlash2 para reducir latencia en producción.
- Análisis de documentos con visión: el tower de visión del base se conserva, por lo que el adaptador puede usarse en pipelines que combinen imagen y texto con el bucle activado.
- Servicio de inferencia con NInfer-all: el adaptador se carga con `--loop-adapter` al arrancar y se sirve mediante el fork NInfer-all, con builds compatibles desde 2026-11-30.2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el adaptador ocupa 0,23 GiB en disco y el modelo base Qwen3.8-27B domina el consumo de memoria (la VRAM depende de la cuantización del base: groupwise-int Q4/Q5, GGUF IQ3_S o ternario PTQ1_0/PQ2_0).
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no disponible; depende de la cuantización del base de 27B.
- Opciones de despliegue: NInfer-all (fork de iamwavecut), builds compatibles 2026-11-30.2 o superiores; imagen Docker `ghcr.io/iamwavecut/ninfer-all`; build compatible 2026-12-17.4. El NInfer original y versiones anteriores no leen el overlay.
- Latencia y throughput: no disponible; el coste computacional aumenta por las tres pasadas sobre las capas 24-39, parcialmente compensado por la decodificación especulativa con MTP y DFlash2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-Qwen3.8-27B-Adapter-NInfer-v3 | 62,85 M (adaptador) sobre base 27B | no disponible | no disponible | MIT | Hugging Face, requiere NInfer-all |
| Looped-Qwen3.8-27B (sliderforthewin) | adaptador equivalente, checkpoint v3.1/ckpt_200 | no disponible | no disponible | no disponible | Hugging Face |
| Qwen3.8-27B (base) | 27B | no disponible | no disponible | no disponible | Hugging Face (neroued/Qwen3.8-27B-NInfer) |

La comparativa con alternativas de la misma categoría (adaptadores de profundidad recurrente sobre modelos de ~27B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Dependencia estricta de NInfer-all: el artefacto no funciona con el NInfer original ni con versiones anteriores a 2026-11-30.2; requiere el fork `iamwavecut/ninfer-all` o la imagen Docker correspondiente.
- El adaptador no contiene pesos base ni tokenizador: debe montarse sobre un artefacto Qwen3.8-27B de la misma geometría.
- El coste de inferencia aumenta al ejecutar las capas 24-39 tres veces por token, aunque parte del coste se mitiga con la decodificación especulativa del base.
- Sesgos conocidos: no disponible en la información proporcionada (heredados del base Qwen3.8-27B).
- Riesgo de alucinación: no disponible en la información proporcionada; se hereda del base.
- Limitaciones de contexto e idioma: no disponible en la información proporcionada.
- Restricciones de licencia: el adaptador es MIT, pero el uso comercial depende también de la licencia del modelo base Qwen3.8-27B, no especificada en la información disponible.
- Caveat de producción: el autor mantiene el proyecto con financiación propia y solicita patrocinadores para costear las GPU; la continuidad del soporte de NInfer-all no está garantizada.
- El adaptador se distribuye solo como `.ninfer`; no hay conversión a GGUF ni a safetensors estándar en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Looped-Qwen3.8-27B-Adapter-NInfer-v3
- Adaptador original (sliderforthewin): https://huggingface.co/sliderforthewin/Looped-Qwen3.8-27B
- Modelo base Qwen3.8-27B (NInfer): https://huggingface.co/neroued/Qwen3.8-27B-NInfer
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Build compatible 2026-12-17.4: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Documentación del bucle: https://github.com/iamwavecut/ninfer-all/blob/master/docs/looped-qwen.md
- Paper LoopCD-Hidden: https://arxiv.org/abs/2610.02185
- Variante GSQ-RCO IQ3_S: https://huggingface.co/WaveCut/Qwen3.8-27B-GSQ-RCO-IQ3_S-NInfer-all
- Variante Ternary Bonsai 2.5 27B PTQ1_0: https://huggingface.co/WaveCut/Ternary-Bonsai-2.5-27B-PTQ1_0-NInfer-all
- Variante Ternary Bonsai 2.5 27B PQ2_0: https://huggingface.co/WaveCut/Ternary-Bonsai-2.5-27B-PQ2_0-NInfer-all
- Variante Ternary Bonsai 2 27B: https://huggingface.co/WaveCut/Ternary-Bonsai-2-27B-NInfer-all
- Contacto del autor: https://selit.ski/#contact
