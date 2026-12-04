# zephel01/Hy4-flash-32G96G-GGUF

## Resumen

Hy4-flash-32G96G-GGUF es una cuantización GGUF del modelo tencent/Hy4-flash, publicada por el usuario zephel01 bajo el nombre de su motor de inferencia Abyss. Se trata de la parte textual del modelo original (sin el codificador de visión ni el drafter DFly2), con 218.938.353.741 parámetros totales según los pesos safetensors del modelo base, empaquetada en 92,9 GB repartidos en dos ficheros GGUF. El objetivo declarado es ejecutar el modelo en una máquina con una GPU de 32 GB y 96 GB de RAM, manteniendo todos los expertos del MoE y priorizando la calidad en japonés.

La particularidad técnica es una cuantización mixta guiada por una importance matrix propia: 18 capas MoE seleccionadas por su relevancia para texto japonés conservan los expertos en Q3_K, mientras el resto de capas enrutadas usan IQ2_XXS; la tabla Engram (`per_layer_token_embd`, 63,4B parámetros) va en IQ4_NL y las partes densas (atención, expertos compartidos, capa densa, salida) en Q8_0. La arquitectura del modelo base es un transformer MoE con un componente Engram, según los tags de la model card.

Es relevante ahora porque demuestra que un modelo de más de 200B parámetros puede servirse en hardware de consumo alto (RTX 5090 + 96 GB de RAM) con velocidades de decodificación de 45-60 tok/s y una divergencia KL medida frente a los pesos BF16. La model card se marca explícitamente como BETA y está orientada a respuestas largas en japonés, con métricas de calidad y de velocidad proporcionadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con componente Engram (según tags: moe, engram) |
| Parametros totales | 218.938.353.741 (modelo base); tabla Engram de 63,4B incluida |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en la prueba con llama.cpp (`-c 32768`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Mixta: Q3_K (imatrix) en expertos de 18 capas, IQ2_XXS (imatrix) en el resto de expertos, IQ4_NL en tabla Engram, Q8_0 en atención/shared experts/capa densa/salida, F32 en normas |
| Idiomas soportados | Japonés (foco principal), inglés, chino, código y matemáticas (según composición del imatrix); lista oficial de idiomas no disponible |
| Licencia | tencent-hy-license (license: other) |
| Formato de pesos | GGUF (2 ficheros: `-00001-of-00002.gguf` y `-00002-of-00002.gguf`), más `Hy4-flash-own.imatrix.gguf` |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4-flash es un transformer de mezcla de expertos (MoE) con un módulo Engram, según los tags de la model card (`moe`, `engram`). La cuantización conserva todos los expertos: las capas 21, 22, 24 y 27-41 (18 capas) llevan expertos enrutados en Q3_K con imatrix, y el resto de capas enrutadas en IQ2_XXS con imatrix. Los expertos ocupan 49,5 GB del total. La selección de esas 18 capas se hizo contando, desde el router, las capas cuya elección de expertos difiere más entre texto japonés, inglés y código, evaluadas sobre tres textos japoneses distintos (el orden apenas varió entre ellos). La tabla Engram (`per_layer_token_embd`, 63,4B parámetros) se cuantizó a IQ4_NL.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en el modelo base. La innovación destacable de esta publicación es el proceso de cuantización: se generó una importance matrix a partir de 189 prompts respondidos por el propio modelo (114 japonés, 25 inglés, 30 código, 8 chino, 12 matemáticas) más un texto mixto de inglés/chino/japonés/código/matemáticas/tool-calls, totalizando 434K tokens, sin incluir las preguntas de evaluación. La conversión a BF16 GGUF se hizo con llama.cpp `ac8e1694d` y el parche de conversión Hy4 de trench-gguf, y la re-cuantización final con trench-gguf v0.5.0 (`tools/requant_experts.py`), con tensores byte-idénticos a los que produce `llama-quantize` con la misma imatrix.

## Capacidades

- Generación de texto conversacional y respuestas largas explicativas, con foco declarado en japonés (historia, geografía, literatura, ciencia).
- Razonamiento y respuesta a preguntas de conocimiento; la model card reporta 44/60 y 49/60 respuestas con todos los hechos correctos en sus pruebas japonesas.
- Generación de código (incluido en la composición del imatrix y evaluado en la divergencia KL).
- Matemáticas (12 prompts de matemáticas en el imatrix).
- Capacidades multilingües: japonés, inglés, chino y código según la composición del imatrix; lista oficial no disponible.
- Tool calling / function calling: incluido en el texto mixto del imatrix, lo que sugiere soporte en el modelo base; no confirmado explícitamente en la model card.
- Modo thinking: las pruebas de calidad se hicieron "no thinking"; el modelo base parece soportar etiquetas think, pero no se detalla.
- Visión: no incluida en esta cuantización (el codificador de visión del modelo base no está en el GGUF).
- Decodificación especulativa: el drafter DFly2 no está incluido en este fichero.

## Casos de uso

- Generación de contenido largo en japonés: artículos, explicaciones divulgativas y material didáctico de 3-6 hechos por respuesta, aprovechando el ajuste específico de las 18 capas MoE para texto japonés y la ventana de 32K tokens.
- Asistente conversacional multi-turno en japonés: el modelo mantiene contexto largo (32.768 tokens en las pruebas) y ofrece 45-60 tok/s en hardware de consumo alto, adecuado para chat con historial extenso.
- Atención al cliente en japonés con base de conocimiento: respuestas explicativas con contexto largo, aunque requiere verificación de nombres, años y cifras por el riesgo de error documentado.
- Generación de código asistida en pipelines de desarrollo: el modelo conserva calidad en código (divergencia KL de 0,207 en 1K tokens de código, la más baja de las medidas) y puede integrarse vía llama.cpp o Abyss en flujos de autocompletado o revisión.
- Procesamiento de documentación técnica mixta inglés/japonés/chino: la imatrix incluyó estos idiomas y código, lo que favorece tareas de resumen y extracción sobre corpus multilingües.
- Investigación y evaluación de cuantizaciones: el repositorio publica la imatrix y los comandos exactos de cuantización, lo que permite reproducir el proceso y comparar técnicas de cuantización mixta en modelos MoE grandes.
- Despliegue en estación de trabajo con una sola GPU de 32 GB: prototipado y pruebas de un modelo de 218B parámetros sin infraestructura de centro de datos, con 79-83% de expertos en VRAM en el caso medido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card proporciona métricas propias de calidad y velocidad:

| Metrica | Resultado |
|---|---|
| Respuestas japonesas largas con todos los hechos correctos (20 preguntas, 3-6 hechos) | 44/60 |
| Respuestas japonesas correctas (20 preguntas no usadas en la selección) | 49/60 |
| Divergencia KL vs BF16, texto mixto 457 tokens | 0,567 |
| Divergencia KL vs BF16, 1K tokens japonés | 0,508 |
| Divergencia KL vs BF16, 1K tokens inglés | 0,744 |
| Divergencia KL vs BF16, 1K tokens código | 0,207 |
| Divergencia KL de referencia Q8_0 (mixto / japonés / inglés / código) | 0,121 / 0,108 / 0,040 / 0,030 |

| Rendimiento (RTX 5090 32 GB, PCIe Gen4 x4, 60 GB RAM tier, CPU Ryzen AI Max+ 395 16 hilos) | Abyss v1.3.199 | Abyss v1.3.211 | llama.cpp `07ba74bab` |
|---|---:|---:|---:|
| Decode, prompt corto | 52,2 tok/s (mediana de 3) | 60,8 tok/s | 43,0 tok/s |
| Decode tras prompt de 4K | no disponible | 45,7 tok/s | 39,3 tok/s |
| Procesamiento de prompt de 4K | no disponible | 1.519 tok/s | 752 tok/s |
| Expertos encontrados en VRAM | 79-83% | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: 32 GB de GPU más 96 GB de RAM como mínimo según el diseño del autor; el fichero completo ocupa 92,9 GB y los expertos 49,5 GB.
- GPU recomendadas: RTX 5090 (32 GB) es la probada; cualquier GPU con 32 GB o más (A100 40/80 GB, H100, RTX 6000 Ada) permite mantener más expertos en VRAM y reducir el tráfico a CPU.
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GB con 96 GB de RAM del sistema; en GPUs de 24 GB el porcentaje de expertos en VRAM bajaría y el rendimiento se resentiría.
- Opciones de despliegue: Abyss v1.3.199 o superior (recomendado por el autor; versiones anteriores calculan la puerta Engram con un epsilon mayor y divergen del modelo) y llama.cpp (`llama-server`). Compatible con endpoints según el tag `endpoints_compatible`.
- Latencia y throughput: 52,2-60,8 tok/s en decodificación con prompt corto y 45,7 tok/s tras 4K de prompt en el hardware medido; el autor advierte que un escritorio con DDR5 de doble canal calculará más lentamente los expertos que caen en CPU. El prompt de 4K se procesa a 1.519 tok/s (Abyss) frente a 752 tok/s (llama.cpp).
- Nota: el fichero está dividido en dos partes con `llama-gguf-split`; hay que apuntar el motor a la primera parte. El repo incluye `SHA256SUMS`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash-32G96G-GGUF (esta ficha) | 218,9B totales | 32.768 en pruebas | GGUF mixta Q3_K/IQ2_XXS/IQ4_NL/Q8_0 | tencent-hy-license | Hugging Face (zephel01) |
| tencent/Hy4-flash (BF16) | 218,9B totales | no disponible | BF16 | tencent-hy-license | Hugging Face (Tencent) |
| Cuantización Q8_0 de referencia del mismo modelo | 218,9B totales | no disponible | Q8_0 | tencent-hy-license | No publicada como fichero en esta información |

No se dispone de datos de benchmarks ni de especificaciones de modelos competidores de la misma categoría en la información proporcionada, por lo que no es posible una comparativa de rendimiento con alternativas.

## Limitaciones y advertencias

- Estado BETA: las métricas proceden de un único PC y de una versión concreta de Abyss (v1.3.199); el autor pide reportes de otras máquinas.
- Errores conocidos heredados del modelo base: en respuestas largas puede nombrar mal el lago más profundo de Japón (Towada en vez de Tazawa) o confundir el tercero de los "tres grandes ensayos japoneses" o sus épocas; preguntado brevemente da Osaka como prefectura más pequeña (es Kagawa).
- Errores más frecuentes con esta cuantización: puede listar *Ukiyoburo* como uno de los tres grandes ensayos y rara vez acierta la lectura "634 = mu-sa-shi" de la altura de la Tokyo Skytree.
- Mezcla de idiomas: aproximadamente 1 de cada 4 respuestas largas en japonés incluye una palabra en inglés dentro de la frase (por ejemplo, "symbolic な存在").
- Repetición: en temas que no domina puede reformular la misma frase durante un tiempo; no se observó en 56 ejecuciones de la pregunta donde ocurrió, 16 de ellas en v1.3.199.
- Riesgo de alucinación en nombres, años y cifras: el autor recomienda verificarlos antes de confiar en ellos. El inglés se comprobó menos que el japonés.
- Divergencia respecto a BF16 notablemente mayor que una conversión Q8_0 (KL 0,567 vs 0,121 en texto mixto), especialmente en inglés (0,744).
- La cuantización no incluye visión ni el drafter DFly2 del modelo base.
- Licencia `tencent-hy-license`: es necesario revisar los términos del enlace de licencia antes de cualquier uso comercial; la model card no detalla restricciones.
- Requiere Abyss v1.3.199 o superior para que la puerta Engram se calcule como en el modelo original; versiones anteriores divergen.
- El rendimiento depende fuertemente del ancho de banda de memoria del sistema: un escritorio con DDR5 de doble canal será más lento que el equipo LPDDR5X medido.

## Enlaces

- Repositorio Hugging Face de la cuantización: https://huggingface.co/zephel01/Hy4-flash-32G96G-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia del modelo base: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Motor Abyss: https://github.com/zephel01/Abyss
- Issues de Abyss (reportes de rendimiento): https://github.com/zephel01/Abyss/issues
- Documentación de modelos de Abyss (fila Hy4-flash): https://github.com/zephel01/Abyss/blob/main/docs/MODELS.md
- Repositorio trench-gguf (parche de conversión Hy4): https://github.com/zephel01/trench-gguf
