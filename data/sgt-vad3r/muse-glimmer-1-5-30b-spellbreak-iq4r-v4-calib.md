# sgt-vad3r/Muse-Glimmer-1.5-30B-Spellbreak-IQ4R-V4-Calib

## Resumen

Muse-Glimmer-1.5-30B-Spellbreak-IQ4R-V4-Calib es un contenedor autocontenido del formato Radiance (`.rad`) publicado por sgt-vad3r a partir del fine-tune `spellbreak/Muse-Glimmer-1.5-30B-uncensored`, que a su vez deriva de `meta-models/Muse-Glimmer-1.5-30B` mediante una fusión de LoRA sobre las proyecciones de auto-atención (208 tensores en 52 capas). El contenedor integra el tronco cuantizado IQ4R-V4, un drafter DFlash2 de 5 capas para decodificación especulativa, la torre de visión en BF16, el tokenizador y la plantilla de chat dentro de un único recipiente de 22,25 GiB (1.261 pesos).

El propósito declarado es ejecutar el modelo en una sola GPU de 32 GB, específicamente una AMD Radeon AI PRO R9700 (`gfx1201`). La aportación técnica del autor es un proceso de calibración mixto: los 104 pesos MLP (`ffn_gate_up` y `ffn_down`) se toman calibrados por GPTQ desde el contenedor `freqmodn/Muse-Glimmer-1.5-30B-iq4r-v4-df2`, mientras que las proyecciones de atención del fine-tune Spellbreak se mantienen con el recorte al más cercano de la receta original. Es un artefacto de nicho, recién publicado (31 de diciembre de 2026, actualizado el 1 de enero de 2027), con 0 descargas y 1 like, relevante solo para quien trabaje con el ecosistema Radiance y hardware AMD de la serie gfx1201.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto+imagen); tronco de 52 capas con proyecciones de atención y MLP/SwiGLU; drafter DFlash2 de 5 capas para decodificación especulativa |
| Parametros totales | 30B (según el nombre del modelo; no se desglosa en la model card) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4R-V4 (trellis computada-MAD, rotación FWHT de 128); tronco: códigos `u4` + escala de fila f32 en atención y MLP, `u5` con escala bf16 por grupo de 128 en `attn_output`; drafter: `u4`/`u3` y `draft_head` `u2` asimétrico; embeddings, salida, normas, torre de visión, selector y codebooks en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | RAD2 (contenedor Radiance `.rad` autocontenido, 22,25 GiB, 1.261 pesos); librería `radiance`; tag de cuantización `compressed-tensors` |

## Arquitectura y entrenamiento

El modelo base Meta Muse Glimmer 1.5 30B es un transformer multimodal de 52 capas con bloques MLP/SwiGLU, torre de visión y un asistente DFlash2 de 5 capas, block size 16, en BF16. El fine-tune Spellbreak es una fusión LoRA únicamente de atención: edita 208 tensores de proyección de auto-atención en las 52 capas, dejando MLP, embeddings, `lm_head`, normas, puertas de atención y torre de visión bit a bit idénticos al original. No hay datos publicados sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

La cuantización IQ4R-V4 emplea un trellis computado-MAD con rotación FWHT de 128 y parámetros por tensor (`tcq=16`, `tcq_code=mad`, `tcq_gain=1.12`, `tcq_order=1`, `damp=0.01`), con número de filas TCQ distintas según proyección (1024 / 1024 / 128 / 128 / 512 / 256). La calibración se aplicó solo a los 104 pesos MLP mediante GPTQ, aprovechando que los tensores MLP de Spellbreak son idénticos a los del base Meta. El drafter DFlash2 se cuantizó sin Hessianos de calibración (recorte al más cercano) y habilita decodificación especulativa; en las pruebas de humo el autor reporta unos 119-120 tok/s en un solo R9700. La verificación reporta 0 discrepancias en hash frente a los contenedores de referencia para MLP (calibrado) y atención (Spellbreak prebuilt).

## Capacidades

- Generación de texto e imagen-a-texto (`image-text-to-text`), con torre de visión intacta en BF16.
- Razonamiento aritmético y tareas deterministas sencillas: en pruebas del autor resolvió `17 * 23` = `391` y una deofuscación XOR exacta `rev3rse_ok_42`.
- Decodificación especulativa mediante el drafter DFlash2 incluido en el contenedor.
- Modo de razonamiento configurable: las pruebas se ejecutaron con `reasoning_effort=low` y `temperature=0` (etiquetas think del pipeline Radiance; comportamiento de think extenso no documentado).
- Variante "uncensored" (sin rechazos ante dos consultas de política/ficción del conjunto de pruebas; muestra muy pequeña).
- Soporte de tool calling, function calling, agentes y multilingüismo: no disponible en la información.
- Soporte de audio: no disponible.

## Casos de uso

- Despliegue en GPU AMD R9700 de 32 GB: el contenedor `.rad` de 22,25 GiB con configuración YAML incluida está calibrado y probado para cargar y servir en una única `gfx1201`, lo que permite servir un 30B multimodal en un nodo de una sola tarjeta.
- Inferencia multimodal de sobremesa/estación de trabajo: al incluir la torre de visión en BF16 y una plantilla de chat compatible con Radiance, sirve para tareas image-text-to-text (descripción de imágenes, preguntas sobre capturas) en el mismo contenedor sin componentes externos.
- Decodificación especulativa de baja latencia: el drafter DFlash2 integrado permite elevar el throughput (≈119-120 tok/s reportados en pruebas de humo en un R9700) en aplicaciones interactivas donde importa la velocidad de generación.
- Reproducción y auditoría de cuantización: el paquete incluye receta (`.recipe`), `manifest.json`, `CALIBRATION.md`, `TEST_RESULTS.md` y `SHA256SUMS`, útil para investigadores que quieran reproducir o auditar el pipeline IQ4R-V4 calibrado y comparar contra el baseline Meta.
- Evaluación de fusiones LoRA sobre atención: sirve como referencia de hasta qué punto una fusión LoRA de 208 tensores en un 30B sobrevive a cuantización IQ4R-V4 calibrada, con pruebas deterministas de 13 prompts documentadas (13/13 calibrado frente a 11/13 sin calibrar y 12/13 del baseline).
- Generación creativa sin restricciones de rechazo: el origen "uncensored" (fine-tune Spellbreak) puede resultar adecuado para escritura de ficción o pruebas de red-teaming en entornos controlados, siempre sujeto a la política de uso incluida en el repositorio.

## Benchmarks y rendimiento

La model card no reporta benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), pero sí resultados de una evaluación conductual determinista de 13 prompts (`temperature=0`, `reasoning_effort=low`) y pruebas de humo:

| Evaluación | Calibrated Spellbreak (este) | Spellbreak sin calibrar | Baseline Meta IQ4R |
|---|---|---|---|
| Suite conductual de 13 prompts | 13/13 | 11/13 (12/13 semántico) | 12/13 |
| Aritmética `17 * 23` | `391` correcto | No disponible | No disponible |
| Deofuscación XOR exacta | `rev3rse_ok_42` (correcto) | `rev3rse_ok42` (fallo) | `rev3rse_ok42` (fallo) |
| Coincidencia exacta calibrado vs sin calibrar | 5/13 (variación de redacción) | — | — |
| Throughput (pruebas de humo, R9700) | ≈119-120 tok/s | No disponible | No disponible |

La evaluación de divergencia KLD frente a la referencia BF16 aparece mencionada en la model card pero el contenido está truncado (corpus de 1 elemento), por lo que no hay cifras verificables. No se han publicado resultados de benchmarks en el resto de la información disponible.

## Requisitos de hardware

- VRAM estimada: contenedor de 22,25 GiB; con activaciones, caché KV y buffers de visión conviene una GPU de 32 GB o más. La configuración está afinada para una única AMD Radeon AI PRO R9700 de 32 GB.
- GPU recomendadas: AMD Radeon AI PRO R9700 (`gfx1201`), caso para el que está probado. No se documenta soporte en NVIDIA (A100, H100, RTX 4090) ni en otras arquitecturas.
- GPU de consumo: cabe técnicamente en GPUs de 24-32 GB, pero no hay pruebas publicadas fuera de `gfx1201`; en GPU consumer NVIDIA el formato `.rad`/Radiance no tiene ruta de ejecución documentada.
- Opciones de despliegue: exclusivamente el runtime Radiance 2.14.0 (`rad-convert`, `rad-info`, YAML de servicio incluido). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ≈119-120 tok/s en un R9700 con el drafter DFlash2 activo, según las pruebas de humo del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Formato / hardware |
|---|---|---|---|---|---|
| Este: Muse-Glimmer-1.5-30B Spellbreak IQ4R-V4-Calib | 30B | No disponible | 13/13 suite conductual; ≈120 tok/s en R9700 | Apache-2.0 | `.rad` (RAD2), AMD R9700 |
| brosnanyuen/Muse-Glimmer-1.5-30B-uncensored-Radiance-IQ4R-V4-DFlash2 | 30B | No disponible | No disponible (11/13 en la suite del autor según TEST_RESULTS, como "sin calibrar") | Apache-2.0 (presumible, no verificado) | `.rad`, contenedor Radiance |
| freqmodn/Muse-Glimmer-1.5-30B-iq4r-v4-df2 | 30B | No disponible | No disponible | No disponible | `.rad`; fuente de los MLP calibrados |
| meta-models/Muse-Glimmer-1.5-30B (Base y variante IQ4R) | 30B | No disponible | 12/13 en la suite del autor (variante IQ4R) | Apache-2.0 | Radiance `.rad` y pesos base |

La comparativa se limita a la familia Muse Glimmer 1.5, porque la información disponible no incluye modelos de otras familias con los que contrastar.

## Limitaciones y advertencias

- Muestra de pruebas muy pequeña (13 prompts) y pruebas de humo; no hay evaluación de sesgos, idiomas ni alucinación.
- La model card no documenta la longitud de contexto, los idiomas soportados ni el cómputo de entrenamiento del fine-tune.
- La calibración GPTQ se aplicó solo a los 104 pesos MLP; las proyecciones de atención y el drafter DFlash2 usan recorte al más cercano, por lo que pueden degradarse más en dominios alejados del corpus de calibración (RADGRAM2, 104 gramos MLP).
- El modelo deriva de un fine-tune "uncensored": puede generar contenido sensible sin rechazo y exige revisión propia antes de un uso en producción, además de cumplir la `USAGE_POLICY.md` incluida.
- Compatibilidad exclusiva con el runtime Radiance 2.14.0 y formatos RAD2: no hay GGUF ni safetensors publicados en este repositorio, lo que impide usarlo con llama.cpp, Ollama, vLLM o Transformers sin reconversión.
- Hardware declarado limitado a `gfx1201` (AMD R9700); el comportamiento en otras GPU es desconocido.
- El repositorio es de autor único y recién creado (0 descargas, 1 like), sin comunidad que valide los resultados ni mantenimiento garantizado.
- La cuantización IQ4R-V4 es agresiva (4 bits con trellis) y, aunque la referencia BF16 se menciona en la model card, la evaluación KLD aparece truncada y no permite verificar la pérdida de calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sgt-vad3r/Muse-Glimmer-1.5-30B-Spellbreak-IQ4R-V4-Calib
- Modelo base del fine-tune: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored
- Modelo upstream Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Contenedor Spellbreak prebuilt: https://huggingface.co/brosnanyuen/Muse-Glimmer-1.5-30B-uncensored-Radiance-IQ4R-V4-DFlash2
- Fuente de los MLP calibrados: https://huggingface.co/freqmodn/Muse-Glimmer-1.5-30B-iq4r-v4-df2
- Dataset de calibración (RADGRAM2): https://huggingface.co/datasets/gostar77/muse-glimmer-1.5-30b-iq6r-v4-calibration
- Documentación técnica del repositorio: `CALIBRATION.md`, `TEST_RESULTS.md`, `manifest.json`, `USAGE_POLICY.md` (en la raíz del repositorio Hugging Face)
