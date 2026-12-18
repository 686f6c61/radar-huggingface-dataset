# staccs/DeepSeek-V4.1-Flash-1017-abliterated-mrfakename-lecore-vq11cal-GGUF

## Resumen
Este repositorio contiene una cuantización GGUF de `mrfakename/DeepSeek-V4.1-Flash-1017-abliterated`, un modelo base de tipo Mixture-of-Experts con aproximadamente 106.804 millones de parámetros totales. La cuantización, denominada `lecore-vq11cal`, ha sido producida por el usuario `staccs` mediante vector quantization calibrada y ocupa un único archivo de pesos de 103,43 GB (96,3 GiB). El modelo base ha sido sometido a un proceso de "abliteration" para eliminar los mecanismos de rechazo del modelo original.

La relevancia de esta ficha radica en su carácter de artefacto técnico especializado: no se distribuye un modelo estándar listo para usar con llama.cpp, sino una build experimental que requiere un runtime propio (`ds4-server` de `staccs/ds4-winhip`) y shards adicionales de tipo "Engram" de unos 203 GB. La model card documenta métricas de fidelidad frente al modelo fuente (perplejidad, KL, acuerdo top-1) sobre WikiText-2, así como recomendaciones de muestreo y una configuración de despliegue orientada a hardware AMD Strix Halo con memoria unificada de 128 GB.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts), transformer; detalles de capas no disponibles |
| Parámetros totales | 106.804.403.562 (~106,8 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (las métricas de evaluación se reportan a 2k y 16k) |
| Tipos de cuantización | lecore-vq11cal (vector quantization calibrada) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | GGUF (archivo único de 103,43 GB) |

## Arquitectura y entrenamiento
El modelo base es una arquitectura Mixture-of-Experts de DeepSeek, según los tags del repositorio (`deepseek`, `moe`). No se dispone de información detallada sobre el número de capas, dimensión oculta, número de expertos, tokens de entrenamiento, composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo base ha sido "abliterated" por `mrfakename`, proceso que típicamente elimina direcciones de activación asociadas al rechazo, pero no se documentan los detalles del procedimiento.

La innovación principal de este repositorio es la cuantización `lecore-vq11cal`, una vector quantization calibrada frente al modelo fuente sin cuantizar. La model card reporta métricas de fidelidad frente al teacher (modelo fuente) sobre WikiText-2: perplejidad de 2,799 a 2k de contexto y 2,917 a 16k; KL medio de 0,600 y 0,597; acuerdo top-1 del 80,3 % y 78,5 %; y masa de tokens "basura" sobre los 1.233 ids reservados del tokenizador en el orden de 1,77e-07 a 2,51e-07 de media. Se compara con una build anterior sin calibrar (`lecore-vq10sh12`), que obtenía PPL 3,615 y KL medio 0,797, lo que indica una mejora sustancial de la fidelidad tras la calibración.

## Capacidades
- Generación de texto en inglés, con modo de razonamiento configurable (se recomienda desactivarlo para uso con agentes).
- Soporte de tool calling y function calling, según la configuración de servidor documentada (endpoints compatibles con OpenAI).
- Capacidades de agente y razonamiento multi-paso, con advertencia explícita sobre bucles deterministas en modo greedy con turnos largos de herramientas.
- Capacidades multilingües limitadas al inglés según el campo `language`.
- Modo "uncensored" derivado del proceso de abliteration, que elimina los rechazos del modelo original.
- No se documentan capacidades de visión, audio u otras modalidades.

## Casos de uso
- Investigación sobre alineación y seguridad: el modelo abliterated permite estudiar el comportamiento de modelos sin mecanismos de rechazo, útil para analizar sesgos y robustez frente a prompts adversarios.
- Evaluación de técnicas de cuantización: las métricas de fidelidad frente al teacher (PPL, KL, acuerdo top-1) permiten comparar metodologías de vector quantization en modelos MoE de gran tamaño.
- Experimentación con agentes en local: el soporte de endpoints OpenAI-compatible y tool calling permite integrar el modelo en frameworks de agentes (Hermes Agent, entre otros) sobre hardware con memoria unificada de 128 GB.
- Benchmarking de hardware AMD: la model card documenta throughput medido en Radeon 8060S (prefill 135-190 tok/s, decode 14-17 tok/s), útil para evaluar el rendimiento de GPUs integradas en cargas de inferencia de gran modelo.
- Reproducción de pipelines de cuantización: el repositorio sirve como referencia para validar flujos de calibración de vector quantization sobre modelos DeepSeek.
- Desarrollo de servidores de inferencia especializados: el runtime `ds4-server` y la configuración de variables de entorno (temperatura, top_p, min_p, límites de tokens) sirven de plantilla para despliegues personalizados.
- Estudio de degradación de contexto largo: las métricas a 2k y 16k permiten analizar cómo se degrada la fidelidad de la cuantización al aumentar la longitud de contexto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo reporta métricas de fidelidad de la cuantización frente al modelo fuente sobre WikiText-2:

| Métrica | 2k contexto | 16k contexto |
|---|---:|---:|
| Perplejidad | 2,799 | 2,917 |
| KL medio vs fuente | 0,600 | 0,597 |
| KL mediana vs fuente | 0,044 | 0,091 |
| Acuerdo top-1 con fuente | 80,3 % | 78,5 % |
| Masa basura en ids reservados (media) | 1,77e-07 | 2,51e-07 |
| Masa basura en ids reservados (máx) | 7,12e-05 | 9,56e-05 |
| Masa de escape fuera del top-50 fuente | 0,0345 | 0,0323 |
| Jaccard top-p 0,95 vs fuente | 0,682 | 0,622 |

Como referencia, la build anterior sin calibrar (`lecore-vq10sh12`) reportaba PPL 3,615, KL medio 0,797 y acuerdo top-1 del 74,5 % a 2k de contexto.

## Requisitos de hardware
- VRAM estimada para inferencia: el archivo GGUF ocupa 96,95 GiB en total (96,32 GiB de pesos), por lo que no cabe en GPUs de 24 GB ni 36 GB; requiere al menos 128 GB de memoria unificada en el caso documentado (Strix Halo).
- GPU recomendadas: Radeon 8060S (gfx1151) con 128 GB de memoria unificada y HIP SDK 7.2 es el único hardware con el que se ha medido. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no en GPUs de consumo convencionales; sí en configuraciones con memoria unificada de 128 GB como Strix Halo.
- Opciones de despliegue: exclusivamente `ds4-server` de `staccs/ds4-winhip`; no funciona con llama.cpp estándar. Los loaders para ROCm, MLX y MPS (TensorFold) están en PRs abiertos y sin tokens generados todavía.
- Requiere además unos 203 GB adicionales de shards "Engram".
- Latencia y throughput medidos (en la build vq10sh12, misma arquitectura): prefill 135-190 tok/s, decode 14-17 tok/s. El arranque tarda unos 6 minutos hasta la primera respuesta, con ~110 s de warm-up en la primera petición. Se sirve una petición a la vez.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|
| staccs/DeepSeek-V4.1-Flash-1017-abliterated-mrfakename-lecore-vq11cal-GGUF | ~106,8 B | no disponible | MIT | GGUF, runtime propio ds4-server |
| mrfakename/DeepSeek-V4.1-Flash-1017-abliterated | ~106,8 B (fuente) | no disponible | no disponible | Modelo base sin cuantizar |
| staccs/DeepSeek-V4.1-Flash-1017-lecore-vq10sh12-GGUF | ~106,8 B | no disponible | no disponible | GGUF, build anterior sin calibrar |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE de ~100 B abliterated en GGUF) en la búsqueda web proporcionada.

## Limitaciones y advertencias
- La cuantización solo funciona con `ds4-server` (staccs/ds4-winhip); no es compatible con llama.cpp estándar ni con los runtimes habituales de GGUF.
- Requiere shards adicionales "Engram" de ~203 GB, lo que eleva sustancialmente los requisitos de almacenamiento y memoria.
- El modelo está limitado al inglés (`en`); no se documenta soporte multilingüe.
- El proceso de abliteration elimina los rechazos del modelo original, lo que puede aumentar el riesgo de generar contenido inapropiado o dañino; debe considerarse en cualquier despliegue en producción.
- La model card advierte de que con temperatura 1,0 sin truncamiento se produce "word salad" en prompts de 14k o más; se recomienda temperatura 0,6-0,7 con top_p 0,95 y min_p 0,05, o greedy.
- En modo greedy con turnos largos de herramientas se observan bucles deterministas; se recomienda desactivar el razonamiento para uso con agentes.
- Sin límite de tokens de salida configurado, un bucle de repetición puede alcanzar el final del contexto (se observó un caso de 19,5k tokens y 22 minutos).
- El estado de la build es "open bake": el circuito no está probado en los pesos de este commit, y el manifiesto `qwencoin-circuits.json` no está presente; el repositorio incluye un archivo `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra.
- Los loaders para ROCm, MLX y MPS están en PRs abiertos y no han generado ningún token todavía.
- No se han publicado benchmarks estándar de rendimiento del modelo (MMLU, HumanEval, GSM8K); solo métricas de fidelidad de la cuantización.
- El repositorio tiene 14.783 descargas pero solo 1 like, lo que sugiere una adopción limitada y poca validación comunitaria.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/staccs/DeepSeek-V4.1-Flash-1017-abliterated-mrfakename-lecore-vq11cal-GGUF
- Modelo base: https://huggingface.co/mrfakename/DeepSeek-V4.1-Flash-1017-abliterated
- Build anterior sin calibrar: https://huggingface.co/staccs/DeepSeek-V4.1-Flash-1017-lecore-vq10sh12-GGUF
- Runtime ds4-server: https://huggingface.co/staccs/ds4-winhip
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- Radio del autor (enlace promocional en la model card): https://fullstacc.fun
- Los resultados de búsqueda web proporcionados no contienen enlaces técnicos relevantes sobre el modelo; los resultados encontrados corresponden a un juego de cartas homónimo y no guardan relación.
