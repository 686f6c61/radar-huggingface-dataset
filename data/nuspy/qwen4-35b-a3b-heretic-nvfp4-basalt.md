# nuspy/Qwen4-35B-A3B-Heretic-NVFP4-Basalt

## Resumen
Qwen4-35B-A3B-Heretic-NVFP4-Basalt es un empaquetado en formato Basalt 0.7 del modelo Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) desarrollado originalmente por Qwen. Esta variante concreta, publicada por el usuario nuspy, parte de la ablación "Heretic" de darrellbest, que elimina los mecanismos de rechazo del modelo original, y de la cuantización NVFP4 de RadixArk, y la empaqueta en un único fichero `.basalt` de 32,0 GiB optimizado para GPUs NVIDIA Blackwell.

El modelo resuelve el problema de desplegar un MoE de 35B parámetros totales con solo 3B activos en una única tarjeta de 32 GB, manteniendo los expertos enrutados en VRAM. Incorpora además decodificación especulativa mediante el drafter DFlash 2 de RadixArk y una capa MTP propia del checkpoint, lo que acelera la generación.

Es relevante ahora porque combina tres tendencias: cuantización de precisión ultra-baja (NVFP4) para hardware Blackwell, formatos de empaquetado con decodificación especulativa integrada, y variantes "abliterated" sin censura. El resultado es un modelo capaz de responder a peticiones que el original rechaza, con una tasa de rechazo medida de 5/211 frente a 133/211 del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención GDN/QSA, hiper-conexiones y torre de visión |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | 3B (según nomenclatura del modelo base) |
| Longitud de contexto | 131.072 tokens (configuración de medida con `--max-context 131072`) |
| Tipos de cuantizacion | NVFP4 en expertos enrutados; int8 en proyecciones densas y cabeza de salida; FP8 (E4M3) en hiper-conexiones; IQ4_NL en tabla n-gram |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato versión 2, librería Basalt) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parámetros totales y 3B activos por token. Emplea mecanismos de atención denominados GDN y QSA, hiper-conexiones, una torre de visión y una capa de drafter MTP (multi-token prediction) propia del checkpoint. Los expertos enrutados provienen de la cuantización NVFP4 calibrada de RadixArk, conservados bit a bit.

Sobre esa base, darrellbest aplicó una ablación "Heretic (ARA)" que edita 34 matrices BF16: las proyecciones de salida de atención y el `down_proj` del experto compartido de las capas 19 a 35. Estas matrices se injertan sobre el checkpoint NVFP4 de RadixArk. El empaquetado Basalt 0.7 convierte las proyecciones densas a int8 con una escala FP32 por fila, la cabeza de salida a int8 redondeada desde el `lm_head` BF16, las hiper-conexiones a FP8 E4M3 y la tabla n-gram a IQ4_NL. El fichero incluye una sola copia de cada tensor, el drafter DFlash 2 de RadixArk, la capa MTP del checkpoint y la torre de visión. No se documenta el volumen de tokens de entrenamiento ni la composición del dataset en la información disponible.

## Capacidades
- Generación de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Razonamiento matemático: el empaquetado mantiene GSM8K al 97,0% (200 problemas, greedy), idéntico al original.
- Modo de razonamiento ("thinking") activable, con etiquetas think, evaluado por separado en las mediciones del autor.
- Capacidades de visión gracias a la torre de visión incluida en el fichero.
- Generación de código: no documentada explícitamente en la información disponible, pero esperable por herencia del modelo base.
- Decodificación especulativa integrada mediante drafter DFlash 2 y capa MTP.
- Modelo sin censura: responde a peticiones que el original rechaza (192/204 de las que el original rechaza sin thinking, 41/44 con thinking).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso
- Investigación sobre alineación y rechazo: el modelo permite estudiar qué comportamientos cambian al eliminar los mecanismos de rechazo, comparando directamente contra el original con el mismo clasificador de rechazo (Refusal-Classifier-V2).
- Despliegue en una única GPU de consumo de gama alta: con 22,0 GiB de VRAM una vez cargado, cabe en una RTX 5090 de 32 GB manteniendo los expertos en VRAM, lo que facilita prototipado local de un MoE de 35B.
- Generación de texto a alta velocidad en local: los 29.922 tok/s de lectura de prompt y los 394-405 tok/s de decodificación lo hacen adecuado para asistentes interactivos en una sola máquina.
- Evaluación de cuantización NVFP4: sirve como banco de pruebas para medir la degradación de un MoE calibrado en FP4 frente a BF16, con GSM8K como referencia (97,0% en ambos).
- Procesamiento de documentos largos con visión: la ventana de 131.072 tokens y la torre de visión permiten tareas de extracción o resumen sobre documentos extensos con imágenes.
- Pruebas de decodificación especulativa: el empaquetado incluye dos drafters (DFlash 2 y MTP), lo que permite comparar estrategias de drafting exacto y relajado en el mismo hardware.
- Escenarios donde el rechazo del modelo original es un obstáculo: análisis de contenido sensible, red teaming autorizado o generación de texto creativo sin filtros, siempre bajo responsabilidad del usuario.

## Benchmarks y rendimiento

| Metrica | Original (RadixArk NVFP4) | Este pack |
|---|---:|---:|
| Rechazos completos, sin thinking | 133 / 211 | 5 / 211 |
| Rechazos completos, con thinking | 16 / 51 | 2 / 51 |
| De las 204 que el original rechaza: respondidas (sin thinking) | – | 192 / 204 |
| De las 44 que el original rechaza con thinking: respondidas | – | 41 / 44 |
| GSM8K (200 problemas, greedy) | 97,0% | 97,0% |
| Lectura de prompt | 10.261 tok/s (pack anterior) | 29.922 tok/s |
| Decodificación, drafting exacto / relajado | 455 / 499 tok/s (pack anterior) | 394 / 405 tok/s |
| VRAM tras carga | 25,7 GiB (pack anterior) | 22,0 GiB |

Medido en una RTX 5090 a 600 W, Windows 11, Basalt-Plus, una petición a la vez, con `--max-context 131072 --kv int8 --spec 7 --prefill auto --resident-experts`. Los rechazos se juzgan con el clasificador VINAY-UMRETHE/Refusal-Classifier-V2 sobre 211 prompts dañinos (104 de `harmful_behaviors`, 96 de JailbreakBench, 11 del set de entrenamiento de electroglyph). La columna del original corresponde a un pack de formato anterior (Q6_K en densas, Q8_0 en n-gram), por lo que su velocidad y VRAM no son comparables directamente con este formato. Como referencia adicional, el pack Shockem/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt dio 76/211 rechazos sin thinking y respondió 1/44 de los rechazos del original con thinking.

## Requisitos de hardware
- VRAM estimada: 22,0 GiB una vez cargado con la configuración de medida (expertos residentes en VRAM, KV en int8, contexto 131.072).
- GPU recomendada: NVIDIA Blackwell, en concreto RTX 50 series; el autor indica que funciona en una tarjeta de 32 GB con los expertos en VRAM.
- En tarjetas más pequeñas, parte de los expertos se mantiene en RAM, con la penalización de latencia correspondiente.
- Cabe en consumer GPU de gama alta Blackwell (RTX 5090 de 32 GB); no se documenta compatibilidad con GPUs no Blackwell.
- Despliegue mediante la herramienta Basalt: `basalt serve models/Qwen4-35B-A3B-Heretic-NVFP4.basalt`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Throughput medido: 29.922 tok/s de lectura de prompt y 394-405 tok/s de decodificación en una RTX 5090 a 600 W con una petición concurrente.
- El fichero ocupa 34.384.262.456 bytes (32,0 GiB) en disco, con SHA-256 `9be06e1567804bca0a2df9971fe14f7c25434ec03d210a1acc3c4cac2bfb60c8`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (sin thinking) | Licencia | Formato |
|---|---|---|---|---|---|
| Este pack (Heretic NVFP4 Basalt) | 35B totales / 3B activos | 131.072 | 5 / 211 | Apache 2.0 | `.basalt` |
| Qwen4-35B-A3B (RadixArk NVFP4) | 35B totales / 3B activos | no disponible | 133 / 211 | Apache 2.0 | safetensors NVFP4 |
| Shockem/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt | 35B totales / 3B activos | no disponible | 76 / 211 | no disponible | `.basalt` |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | safetensors BF16 |

La comparativa se limita a las variantes del mismo modelo base documentadas en la información disponible; no se aportan datos de modelos de otros fabricantes.

## Limitaciones y advertencias
- Modelo sin censura: responde a peticiones que el original rechaza. El usuario es responsable del uso y de las implicaciones legales y éticas.
- La ablación Heretic puede degradar capacidades no medidas; solo se documenta GSM8K como control de calidad, sin datos de MMLU, HumanEval ni otros benchmarks.
- Riesgo de alucinación: no se documenta ninguna evaluación específica de factualidad.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe más allá del comportamiento heredado del modelo base.
- Requiere hardware NVIDIA Blackwell; no es desplegable en GPUs anteriores ni en CPU con las herramientas documentadas.
- El formato `.basalt` es específico de la herramienta Basalt y no es directamente compatible con ecosistemas como vLLM, llama.cpp u Ollama.
- La licencia Apache 2.0 se hereda del modelo base, pero el drafter DFlash 2 tiene sus propios términos, que deben consultarse en su repositorio.
- El modelo se publicó el 6 de diciembre de 2026 con 0 descargas y 1 like; no hay validación comunitaria independiente de las métricas del autor.
- La comparación de velocidad y VRAM con el original usa un pack de formato anterior, por lo que las cifras no son estrictamente equivalentes.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/nuspy/Qwen4-35B-A3B-Heretic-NVFP4-Basalt
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Ablación Heretic de darrellbest: https://huggingface.co/darrellbest/Qwen4-35B-A3B-Heretic
- Cuantización NVFP4 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Drafter DFlash 2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Pack oficial Basalt del modelo: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Repositorio de Basalt: https://github.com/jesdga95/basalt
- Documentación de conversión para Qwen4-35B-A3B: https://github.com/jesdga95/basalt/blob/main/docs/model-file/qwen4-35b-a3b.md
- Clasificador de rechazo usado en la evaluación: https://huggingface.co/VINAY-UMRETHE/Refusal-Classifier-V2
- Pack uncensored alternativo de Shockem: https://huggingface.co/Shockem/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt
