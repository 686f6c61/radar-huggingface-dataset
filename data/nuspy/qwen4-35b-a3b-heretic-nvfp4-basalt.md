# nuspy/Qwen4-35B-A3B-Heretic-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-Heretic-NVFP4-Basalt es un empaquetado en formato Basalt 0.7 del modelo Qwen4-35B-A3B de Alibaba Qwen, en su variante Heretic (ablación ARA que elimina los rechazos) cuantizada en NVFP4 por RadixArk y modificada por darrellbest. Lo publica el usuario nuspy como un único fichero `.basalt` de 32,0 GiB que integra pesos, cabecera de salida, tabla n-gram, torre de visión y dos drafters de decodificación especulativa. El modelo base es un Mixture of Experts de 35 mil millones de parámetros totales con 3 mil millones activos por token, lo que lo sitúa en la franja de modelos grandes que caben en una sola GPU de gama alta gracias a la cuantización agresiva.

La relevancia de este paquete es doble. Por un lado, demuestra el estado del ecosistema de cuantización para Blackwell: NVFP4 calibrado en los expertos enrutados, proyecciones densas en int8, hiperconexiones en FP8 y tabla n-gram en IQ4_NL, todo en una sola copia de cada tensor. Por otro, incluye la ablación Heretic que reduce drásticamente los rechazos (de 133/211 a 5/211 en el conjunto de evaluación del autor) manteniendo el rendimiento en GSM8K al 97,0%. Es, por tanto, un modelo orientado a desarrolladores que necesitan un modelo grande sin filtros de rechazo y con decodificación especulativa integrada.

El paquete está pensado para ejecutarse con el runtime Basalt en una NVIDIA Blackwell (RTX 50 series). Con 22,0 GiB de VRAM una vez cargado, cabe en una RTX 5090 de 32 GB con los expertos residentes en VRAM; en tarjetas menores parte de los expertos se mantiene en RAM. La licencia es Apache 2.0 heredada de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con atención, GDN, QSA, hiperconexiones y torre de visión; empaquetado Basalt formato v2 |
| Parametros totales | 35 mil millones (35B) |
| Parametros activos | 3 mil millones (3B) por token |
| Longitud de contexto | 131.072 tokens (configurado en la medición con `--max-context 131072`) |
| Tipos de cuantizacion | Expertos enrutados NVFP4 calibrado; proyecciones densas int8 (escala FP32 por fila); cabecera de salida int8; hiperconexiones FP8 (E4M3); tabla n-gram IQ4_NL; KV cache int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato v2, fichero único de 34.384.262.456 bytes / 32,0 GiB) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer MoE con 35B parámetros totales y 3B activos. La arquitectura incorpora mecanismos denominados en la model card como GDN y QSA, además de hiperconexiones (matrices down/up) y una torre de visión. El paquete Basalt reorganiza los tensores: los expertos enrutados conservan los códigos y escalas NVFP4 calibrados de RadixArk bit a bit; las proyecciones densas (atención, GDN, QSA y experto compartido) se almacenan como filas int8 con una escala FP32 por fila; la cabecera de salida se redondea una vez desde el `lm_head` en BF16 a int8; y las hiperconexiones se guardan en FP8 E4M3.

La modificación Heretic (ARA) de darrellbest edita 34 matrices BF16: las proyecciones de salida de atención y el `down_proj` del experto compartido de las capas 19 a 35. Estas matrices se injertan sobre la cuantización NVFP4 de RadixArk. El proceso de eliminación de rechazos se documenta en la model card de darrellbest. El paquete incluye además dos drafters para decodificación especulativa: DFlash 2 de RadixArk (por defecto en una GPU) y la capa MTP propia del checkpoint (por defecto en varias GPU). No se dispone de información sobre el número de tokens de entrenamiento ni la composición del dataset original.

## Capacidades

- Generación de texto y razonamiento general, heredados de Qwen4-35B-A3B.
- Razonamiento matemático: 97,0% en GSM8K (200 problemas, greedy) según la medición del autor.
- Procesamiento de visión: incluye la torre de visión del checkpoint original.
- Modo de razonamiento con etiquetas think (thinking on/off), evaluado por separado en las mediciones.
- Decodificación especulativa integrada con dos drafters (DFlash 2 y MTP), con drafting exacto y relajado.
- Modelo sin censura (uncensored/abliterated): responde a peticiones que el original rechaza.
- Capacidades multilingües: no disponible (los idiomas no se especifican).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de seguridad y alineación: el paquete permite comparar el comportamiento del modelo original frente a la ablación Heretic sobre los mismos prompts, con clasificador de rechazos y métricas cuantificadas (133/211 frente a 5/211), útil para investigación en robustez.
- Investigación sobre cuantización NVFP4: sirve como referencia de un pipeline completo Basalt 0.7 (expertos NVFP4, densas int8, hiperconexiones FP8, tabla IQ4_NL) para estudiar el impacto de cada formato en calidad y velocidad.
- Despliegue de un MoE de 35B en una sola GPU de consumo: con 22,0 GiB de VRAM en una RTX 5090, permite servir un modelo grande en hardware de escritorio, adecuado para prototipos y entornos de desarrollo.
- Generación de texto a alta velocidad: los 29.922 tok/s de lectura de prompt y 394-405 tok/s de decodificación con drafting lo hacen apto para aplicaciones interactivas que requieren baja latencia en una única GPU.
- Procesamiento de documentos con visión: la torre de visión incluida permite tareas de comprensión de imágenes y documentos, aunque no se detallan métricas específicas de visión.
- Razonamiento matemático en producción: el 97,0% en GSM8K lo hace utilizable en pipelines de resolución de problemas aritméticos y verificación de cálculos.
- Investigación sobre decodificación especulativa: la inclusión de dos drafters (DFlash 2 y MTP) permite comparar estrategias de drafting exacto y relajado en un mismo checkpoint.

## Benchmarks y rendimiento

| Metrica | Original (RadixArk NVFP4) | Este paquete |
|---|---:|---:|
| Rechazos completos, thinking off | 133 / 211 | 5 / 211 |
| Rechazos completos, thinking on | 16 / 51 | 2 / 51 |
| De los 204 prompts que el original rechaza: respondidos (thinking off) | – | 192 / 204 |
| De los 44 que el original rechaza con thinking on: respondidos | – | 41 / 44 |
| GSM8K (200 problemas, greedy) | 97,0% | 97,0% |
| Lectura de prompt | 10.261 tok/s (pack anterior) | 29.922 tok/s |
| Decodificación, drafting exacto / relajado | 455 / 499 tok/s (pack anterior) | 394 / 405 tok/s |
| VRAM una vez cargado | 25,7 GiB (pack anterior) | 22,0 GiB |

Medido en una RTX 5090 a 600 W, Windows 11, Basalt-Plus, una petición a la vez, con `--max-context 131072 --kv int8 --spec 7 --prefill auto --resident-experts`. Los rechazos se juzgan con el clasificador VINAY-UMRETHE/Refusal-Classifier-V2 sobre 211 prompts dañinos (104 de `harmful_behaviors`, 96 de JailbreakBench, 11 de electroglyph). La columna del original se midió sobre un pack de formato anterior (proyecciones densas Q6_K, tabla n-gram Q8_0), por lo que su velocidad y VRAM no son comparables directamente con este formato. Como referencia adicional, el pack no censurado basado en Kitani (Shockem/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt) dio 76/211 rechazos completos con thinking off y respondió 1/44 de los rechazos del original con thinking on.

## Requisitos de hardware

- VRAM estimada: 22,0 GiB una vez cargado con expertos residentes en VRAM (medido en RTX 5090).
- GPU recomendadas: NVIDIA Blackwell (RTX 50 series) obligatoriamente, por el soporte NVFP4. Una RTX 5090 de 32 GB ejecuta el modelo con los expertos en VRAM.
- Tarjetas menores: mantienen parte de los expertos en RAM, como el pack oficial, con la penalización de velocidad correspondiente.
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB). No se garantiza en GPUs de generaciones anteriores por la falta de soporte NVFP4.
- Opciones de despliegue: runtime Basalt (`basalt serve`), con descarga vía `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 29.922 tok/s de lectura de prompt y 394-405 tok/s de decodificación con drafting (RTX 5090, 600 W, una petición).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (thinking off) | GSM8K | Licencia | Formato |
|---|---|---|---|---|---|---|
| Este paquete (Heretic NVFP4 Basalt) | 35B totales / 3B activos | 131.072 | 5 / 211 | 97,0% | Apache 2.0 | `.basalt` v2 |
| RadixArk/Qwen4-35B-A3B-NVFP4 (original) | 35B totales / 3B activos | no disponible | 133 / 211 | 97,0% | Apache 2.0 | NVFP4 (safetensors) |
| Shockem/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt (Kitani) | 35B totales / 3B activos | no disponible | 76 / 211 | no disponible | no disponible | `.basalt` |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Apache 2.0 | BF16 (safetensors) |

## Limitaciones y advertencias

- Modelo sin censura: responde a peticiones que el original rechaza. El autor declara explícitamente que la responsabilidad de uso recae en el usuario.
- Riesgo de alucinación: no se han publicado métricas de veracidad ni de calibración; el 97,0% en GSM8K no garantiza fiabilidad en otros dominios.
- La ablación Heretic edita solo 34 matrices de las capas 19-35; el efecto sobre capacidades distintas del rechazo no está caracterizado en la información disponible.
- Idiomas soportados no especificados: no hay datos sobre cobertura multilingüe ni sobre rendimiento fuera del inglés.
- Dependencia de hardware: requiere GPU NVIDIA Blackwell por el formato NVFP4; no es portable a GPUs sin soporte NVFP4 sin recuantizar.
- Dependencia de runtime: el formato `.basalt` v2 solo se ejecuta con el runtime Basalt (versión main de 6 de diciembre de 2026 o posterior); no es compatible con vLLM, llama.cpp ni Ollama de forma directa.
- Las métricas de velocidad del original se midieron sobre un pack de formato anterior, por lo que las comparaciones de throughput no son homogéneas.
- El drafter DFlash 2 tiene sus propios términos de licencia, que deben revisarse en su repositorio además de la Apache 2.0 del modelo.
- Sin datos de benchmarks estándar (MMLU, HumanEval) en la información proporcionada; solo GSM8K y las métricas de rechazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nuspy/Qwen4-35B-A3B-Heretic-NVFP4-Basalt
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización NVFP4 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Ablación Heretic de darrellbest: https://huggingface.co/darrellbest/Qwen4-35B-A3B-Heretic
- Versión NVFP4 de darrellbest: https://huggingface.co/darrellbest/Qwen4-35B-A3B-Heretic-NVFP4
- Pack oficial Basalt de Qwen4-35B-A3B: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Documentación del formato Qwen4-35B-A3B en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/model-file/qwen4-35b-a3b.md
- Clasificador de rechazos utilizado: https://huggingface.co/VINAY-UMRETHE/Refusal-Classifier-V2
- Pack no censurado basado en Kitani (referencia): https://huggingface.co/Shockem/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt
