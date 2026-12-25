# WaveCut/Looped-Qwen3.8-Flash-Next-Adapter-NInfer.all

## Resumen

Looped Qwen3.8-Flash-Next Adapter NInfer.all es un adaptador de bucle (loop adapter) publicado por WaveCut que se superpone sobre el modelo base Qwen/Qwen3.8-Flash-Next, un modelo Mixture-of-Experts (MoE) de la familia Qwen3.8. El adaptador convierte el modelo base en un transformer recurrente en profundidad (looped transformer): las capas núcleo 16-31 se ejecutan dos veces por token, de modo que la segunda pasada reentra en el núcleo con el estado que dejó la primera. Está derivado del adaptador Looped Qwen3.8-Flash-Next de Jason Titus, fusionado en su checkpoint `ckpt_final` de 70,2 M de parámetros en FP32.

Su relevancia es de nicho pero técnica: permite obtener capacidad de razonamiento adicional sin aumentar el número de capas almacenadas, a costa de duplicar el cálculo en las capas 16-31. El artefacto no es un modelo autónomo: es un overlay de 0,26 GiB (277.118.976 bytes) pensado exclusivamente para NInfer-all, el fork de NInfer mantenido por iamwavecut. Requiere NInfer-all 2026-12-02.2 o superior y se activa con la opción `--loop-adapter` al arrancar junto a un artefacto de Qwen3.8-Flash-Next. No contiene pesos base ni tokenizador.

El repositorio acumula 208 descargas y 3 likes desde su creación el 2 de diciembre de 2026, con licencia MIT. Su utilidad práctica está condicionada por el ecosistema: NInfer (y por tanto NInfer-all) es un motor de inferencia alternativo, no compatible con vLLM, llama.cpp ni Ollama.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con adaptador de bucle recurrente en profundidad (looped transformer); capas núcleo 16-31 ejecutadas dos veces por token |
| Parámetros totales | No disponible para el modelo base; el adaptador contiene 70,2 M de parámetros (854 tensores FP32 en 860 objetos) |
| Parámetros activos | No disponible (el modelo base es MoE; el adaptador añade actualizaciones de bajo rango al router y al experto compartido) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No es un modelo cuantizado en sí; se superpone a artefactos base cuantizados: GSQ-RCO Q2_0, UD-IQ2_XS, GSQ-RCO IQ3_S y UD-IQ3_XXS |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | `.ninfer` (un único archivo de 277.118.976 bytes, 0,26 GiB), específico de NInfer-all |

## Arquitectura y entrenamiento

El adaptador añade un bucle sobre las capas 16-31 del modelo base. La segunda pasada reentra en el núcleo desde el estado que dejó la primera, mediante un mezclador de entrada (mixer de entrada de rango 128 sobre la pila de hyper-connection de cuatro flujos) y un mezclador entre pasadas (cross-pass mixer, también de rango 128) situado antes de cada una de las 16 capas núcleo. Además, inserta actualizaciones de bajo rango (rango 16, alpha 32) en las proyecciones `qkv`, `z`, `a`, `b` y de salida de Gated DeltaNet, en las proyecciones query, key, value y de salida de la atención dispersa, en los logits del router y en `gate`, `up` y `down` del experto compartido. Estas actualizaciones están condicionadas por la pasada dentro del núcleo y sin condición en las capas 32-39. Por defecto se ejecutan dos pasadas y no se aplica LoopCD.

El checkpoint del adaptador contiene 854 tensores FP32 empaquetados como 860 objetos, con todos los valores tal y como se publicaron. Se omiten los nueve tensores `dflash_bridges` del checkpoint original de Jason Titus, correspondientes a una pérdida de entrenamiento. La conversión solo lee el `config.json` del checkpoint base. No hay información disponible sobre los datos de entrenamiento, el número de tokens, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento mejorado mediante la doble pasada sobre las capas núcleo 16-31.
- Compatibilidad con modelos base MoE de la familia Qwen3.8-Flash-Next, incluidos artefactos con expertos dispersos.
- Integración con decodificación especulativa: los borradores (drafters) del modelo base se mantienen junto al bucle; la documentación menciona MTP con Q8_0 compartido y DFlash2 de incoai.
- Uso con tablas n-gram para decodificación asistida: tabla FP8 de 48,38 GiB (recomendada) o tabla IQ4_NL de 26,92 GiB (solo si falta espacio en disco).
- Soporte de tool calling, agentes y razonamiento multi-paso: no se documenta explícitamente para el adaptador; depende del modelo base.
- Capacidades multilingües: no disponibles.
- No incorpora visión, audio ni etiquetas think documentadas para este adaptador.

## Casos de uso

- Investigación sobre transformers recurrentes en profundidad: permite experimentar con un bucle de dos pasadas sobre 16 capas sin reentrenar el modelo base, comparando calidad frente a la pasada única.
- Evaluación de motores de inferencia alternativos: sirve para probar NInfer-all en un escenario que ejerce el camino `--loop-adapter` y la integración con decodificación especulativa.
- Razonamiento con presupuesto computacional ajustable: en tareas que se benefician de más cómputo por token, la doble pasada ofrece un punto intermedio entre una pasada simple y un modelo más grande.
- Despliegue en entornos con VRAM limitada: al añadir solo 0,26 GiB, puede sumarse a un artefacto base cuantizado (Q2_0 o IQ2_XS) en GPU de consumo, siempre que se disponga de la tabla n-gram necesaria.
- Reproducción de mediciones del autor: la documentación del autor publica mediciones realizadas con UD-IQ2_XS, útiles para validar la instalación de NInfer-all en CUDA 13.4 (o CUDA 12.9 en Pascal y Volta).
- Integración en pipelines de evaluación con modelos Qwen3.8: para equipos que ya sirven Qwen3.8-Flash-Next en NInfer-all, el adaptador permite probar la variante en bucle sin cambiar el tokenizador ni el formato del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM adicional del adaptador: 0,26 GiB en disco; en memoria, 70,2 M de parámetros FP32, aproximadamente 0,28 GB.
- Requisito de disco adicional: una tabla n-gram de decodificación especulativa, preferentemente la FP8 de 48,38 GiB; la IQ4_NL de 26,92 GiB no se recomienda salvo falta de espacio.
- GPU recomendadas: no disponibles. La imagen Docker de NInfer-all se ofrece en `cuda13.4` y `cuda12.9` (esta última para Pascal y Volta).
- GPU de consumo: el adaptador por sí solo no determina los requisitos; depende del artefacto base cuantizado elegido (Q2_0, IQ2_XS, IQ3_S o IQ3_XXS).
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de iamwavecut/ninfer-all) 2026-12-02.2 o posterior; el NInfer original y versiones anteriores no leen el overlay. No hay soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped Qwen3.8-Flash-Next Adapter NInfer.all (este) | Adaptador de 70,2 M sobre MoE base | No disponible | Sin benchmarks publicados | MIT | Solo NInfer-all |
| Looped Qwen3.8-Flash-Next (Jason Titus) | Checkpoint `ckpt_final` de 70,2 M FP32 | No disponible | Sin benchmarks publicados | No disponible | No disponible |
| Qwen3.8-Flash-Next (modelo base) | MoE (total y activos no disponibles) | No disponible | Sin benchmarks publicados | No disponible | Hugging Face |
| Artefactos base de WaveCut en NInfer-all (Q2_0, IQ2_XS, IQ3_S, IQ3_XXS) | Mismo modelo base cuantizado | No disponible | Sin benchmarks publicados | MIT (según los repositorios listados) | NInfer-all |

## Limitaciones y advertencias

- El adaptador solo funciona en NInfer-all 2026-12-02.2 o posterior; el NInfer original y versiones anteriores no lo leen.
- No es un modelo autónomo: no contiene pesos base ni tokenizador y no puede usarse sin un artefacto Qwen3.8-Flash-Next compatible.
- El build Coder IQ1_M con expertos podados rechaza el adaptador: su router puntúa 256 expertos por capa, mientras que las actualizaciones del adaptador operan sobre 512.
- La tabla n-gram IQ4_NL (26,92 GiB) no se recomienda; la FP8 (48,38 GiB) exige un disco mucho mayor del habitual.
- Sin `--loop-adapter`, el modelo base se comporta como el modelo base; no hay ganancia de razonamiento.
- Licencia MIT, por lo que el uso comercial está permitido para el adaptador, pero los términos del modelo base y de los artefactos cuantizados (ISTA-DASLab, Unsloth) deben verificarse por separado.
- Al ser un artefacto derivado de un fork comunitario y con pocas descargas (208), no hay garantía de mantenimiento ni evidencia pública de calidad en benchmarks.
- Propensión a la alucinación y sesgos: no disponibles para este adaptador; hereda los del modelo base, no documentados aquí.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WaveCut/Looped-Qwen3.8-Flash-Next-Adapter-NInfer.all
- Adaptador original de Jason Titus: https://huggingface.co/sliderforthewin/Looped-Qwen3.8-Flash-Next
- NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Documentación de Looped Qwen3.8-Flash-Next en NInfer-all: https://iamwavecut.github.io/ninfer-all/docs/looped-flash.html#looped-qwen38-flash-next
- Artefacto base GSQ-RCO Q2_0: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-all
- Artefacto base UD-IQ2_XS: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-UD-IQ2_XS-NInfer-all
- Artefacto base GSQ-RCO IQ3_S: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-NInfer-all
- Artefacto base UD-IQ3_XXS: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-UD-IQ3_XXS-NInfer-all
- Tabla n-gram FP8: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-all
- Tabla n-gram IQ4_NL: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- Modelo base Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Contacto del autor para patrocinio: https://selit.ski/#contact
