# WaveCut/Tess-4.5-26B-A3B-Prime-heretic-NVFP4-NInfer.all

## Resumen

Tess-4.5-26B-A3B-Prime-heretic-NVFP4-NInfer.all es un artefacto cuantizado en formato propietario `.ninfer` (NInfer v3) publicado por WaveCut, derivado de `WaveCut/Tess-4.5-26B-A3B-Prime-heretic`, una version "decensored" (sin filtros de seguridad) de `Duckets/Tess-4.5-26B-A3B-Prime`, que a su vez es Tess-4.5-26B-A3B con el LoRA Prime de nokeep fusionado. El modelo subyacente es Inkling 2 Mini, un transformer con arquitectura MoE y "looped" (capas reutilizadas en varias visitas), con 26,4B parametros totales y 3,4B activos por token.

El artefacto empaqueta en un unico fichero de 18.995.885.056 bytes (17,7 GiB) el modelo, su torre de vision, el drafter DSpark y el drafter DFlash2 de incoai para decodificacion especulativa. Los expertos enrutados de las capas 0-19 conservan los valores NVFP4 originales del checkpoint; la atencion, la cabeza, la tabla de tokens y los expertos de las capas 20-23 estan en Q8_0; el router, convoluciones, controladores de bucle y normas en FP32.

Su relevancia es acotada pero tecnica: demuestra un pipeline de cuantizacion mixta (NVFP4 + Q8_0 + IQ4_NL + BF16 + FP32) para un MoE con vision y decodificacion especulativa en un solo fichero, con licencia Apache 2.0. La contrapartida es que solo funciona con el fork NInfer-all del autor; las builds estandar de NInfer rechazan el fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas en bucle ("looped-transformer"): 24 capas almacenadas ejecutadas como 48 visitas (las capas nucleo 6-17 se ejecutan tres veces) |
| Parametros totales | 26,4B (26B-A3B segun el nombre) |
| Parametros activos | 3,4B por token |
| Longitud de contexto | Hasta 65.536 tokens (`--max-context 65536` en el ejemplo de ejecucion) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados capas 0-19), Q8_0 (atencion, cabeza, tabla de tokens, expertos capas 20-23), Q8_G32 (proyecciones del drafter DFlash2), IQ4_NL (drafter DSpark), BF16 (tablas Markov, proyeccion de parches, convoluciones y codebooks), FP32 (router, convoluciones, controladores de bucle, normas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (NInfer v3), fichero unico de 17,7 GiB; 1.241 objetos convertidos (856 FP32, 246 Q8_0, 48 BF16, 40 NVFP4, 36 Q8_G32, 15 IQ4_NL) |

## Arquitectura y entrenamiento

El modelo base es Inkling 2 Mini, un transformer con mezcla de expertos (MoE) y una innovacion estructural: las capas 6-17 se ejecutan tres veces dentro de un bucle, de modo que 24 capas almacenadas producen 48 visitas efectivas. El checkpoint del que deriva este artefacto incluye un LoRA "Prime" de nokeep fusionado y una modificacion "heretic" que elimina los mecanismos de rechazo del modelo original.

La cuantizacion es mixta y conserva los valores NVFP4 originales del checkpoint en los expertos enrutados de las capas 0-19, mientras que las capas 20-23 (que en el checkpoint estaban en MXFP8) se convierten a Q8_0. El artefacto incorpora dos drafters para decodificacion especulativa: DSpark (el drafter propio de Tess, en IQ4_NL con cuantizacion ponderada por entrada y tablas Markov en BF16, 373 MB) y DFlash2 de incoai (`Inkling-2-Mini-DFlash2`, entrenado para el modelo base, con proyecciones Q8_G32 y convoluciones y codebooks en BF16). La torre de vision (346 MB) proviene de `mmproj-Inkling-2-Mini-Q8_0.gguf` de ggml-org, con matrices Q8_0, vectores FP32 y proyeccion de parches BF16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento, con soporte de modo de razonamiento (etiquetas think) segun los tags del repositorio.
- Vision: pipeline `image-text-to-text`, con torre de vision empaquetada en el mismo fichero.
- Tool calling / function calling, segun los tags del repositorio.
- Decodificacion especulativa mediante dos drafters integrados (DSpark y DFlash2), lo que acelera la generacion autoregresiva.
- Arquitectura MoE con solo 3,4B parametros activos por token, lo que reduce el coste computacional por token frente a un modelo denso de 26B.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Variante "uncensored/decensored": el modelo no aplica los filtros de rechazo del original, lo que amplia el rango de respuestas posibles pero elimina salvaguardas.

## Casos de uso

- Inferencia local en GPU de consumo con cuantizacion NVFP4: el artefacto ocupa 17,7 GiB, por lo que cabe en GPUs de 24 GB o mas (por ejemplo RTX 4090 o RTX 3090) con margen reducido para el contexto; el MoE de 3,4B activos mantiene el coste por token bajo.
- Asistentes con vision en produccion interna: al empaquetar la torre de vision en el mismo fichero, se puede desplegar un unico servicio `ninfer-serve --vision` que atiende consultas image-text-to-text sin un pipeline separado.
- Generacion de codigo asistida con tool calling: los tags indican soporte de function calling, lo que permite integrar el modelo en agentes que invocan herramientas o APIs en flujos de CI/CD.
- Agentes multi-paso con contexto largo: con hasta 65.536 tokens de contexto, el modelo puede mantener estado de conversacion o de tareas de varios pasos sin truncar el historial.
- Experimentacion con decodificacion especulativa: los dos drafters integrados permiten medir el impacto de DSpark y DFlash2 en throughput sobre un mismo checkpoint sin reentrenar.
- Investigacion sobre modelos sin filtros de seguridad: la variante "heretic" sirve para estudiar el comportamiento de modelos decensored en tareas de red teaming o evaluacion de sesgos, siempre con las advertencias legales y eticas correspondientes.
- Evaluacion de cuantizacion mixta NVFP4/Q8_0 en MoE: el artefacto documenta exactamente que componentes estan en cada precision, lo que lo hace util para comparar calidad frente al checkpoint original en BF16 o MXFP8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 17,7 GiB; con overhead de runtime, cache KV para 65.536 tokens y buffers de los drafters, se necesita una GPU de 24 GB o superior para contexto largo, y de 20-24 GB para contexto moderado.
- GPU recomendadas: NVIDIA con soporte CUDA; el autor menciona explicitamente CUDA 13.4 y CUDA 12.9 para Tesla V100. No se especifican modelos concretos mas alla de la V100.
- GPU de consumo: cabe en RTX 4090 (24 GB) y potencialmente en RTX 3090 (24 GB); no cabe en GPUs de 16 GB o menos con contexto completo.
- Opciones de despliegue: exclusivamente NInfer-all (fork de `iamwavecut/ninfer-all`, rama `master`, release `2026-12-05.6` o posterior), ya sea compilado o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para V100). Las builds estandar de NInfer rechazan el fichero. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor incluye una grafica de velocidad de decodificacion y memoria de GPU para pesos (`assets/speed-memory.png`), pero no se proporcionan cifras numericas en el texto disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tess-4.5-26B-A3B-Prime-heretic-NVFP4-NInfer.all (este) | 26,4B totales / 3,4B activos | 65.536 | Apache 2.0 | Solo NInfer-all | Vision + 2 drafters en un fichero; decensored |
| WaveCut/Tess-4.5-26B-A3B-NVFP4-NInfer-all | 26,4B / 3,4B activos | 65.536 (segun receta del autor) | Apache 2.0 | Solo NInfer-all | Variante sin LoRA Prime; misma receta de cuantizacion |
| WaveCut/Tess-4.5-26B-A3B-Prime-heretic (base) | 26,4B / 3,4B activos | no disponible | Apache 2.0 | Hugging Face | Checkpoint sin cuantizar en `.ninfer` |
| Duckets/Tess-4.5-26B-A3B-Prime | 26,4B / 3,4B activos | no disponible | no disponible | Hugging Face | Modelo original con LoRA Prime fusionado, con filtros |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de un fork: el fichero solo funciona con NInfer-all; las builds estandar de NInfer lo rechazan. Esto limita la portabilidad y el soporte a largo plazo.
- Modelo decensored: la variante "heretic" elimina los mecanismos de rechazo, por lo que puede generar contenido inapropiado o danoso; no es apta para despliegues orientados al publico sin capas de moderacion adicionales.
- Solo ingles: el campo `language` indica exclusivamente `en`; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como en cualquier LLM, el riesgo existe y no hay datos para cuantificarlo.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo decensored ni sobre la calidad tras la cuantizacion NVFP4/Q8_0.
- Cuantizacion agresiva: los expertos enrutados en NVFP4 y la atencion en Q8_0 pueden degradar la calidad frente al checkpoint original; no se documenta la perdida de calidad.
- Contexto de 65.536 tokens: requiere VRAM adicional para la cache KV; en GPUs de 24 GB el contexto efectivo puede verse reducido.
- Sin benchmarks publicados: no hay datos de MMLU, HumanEval, GSM8K ni similares en la informacion disponible.
- Fecha de creacion del repositorio (2026-12-06) y dependencia de una release concreta de NInfer-all (`2026-12-17.4`) indican un ecosistema muy reciente y cambiante.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Tess-4.5-26B-A3B-Prime-heretic-NVFP4-NInfer.all
- Modelo base: https://huggingface.co/WaveCut/Tess-4.5-26B-A3B-Prime-heretic
- Modelo original: https://huggingface.co/Duckets/Tess-4.5-26B-A3B-Prime
- Variante NVFP4 sin LoRA Prime: https://huggingface.co/WaveCut/Tess-4.5-26B-A3B-NVFP4-NInfer-all
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- Release compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Release minima: https://github.com/iamwavecut/ninfer-all/tree/2026-12-05.6
- Contacto del autor: https://selit.ski/#contact
