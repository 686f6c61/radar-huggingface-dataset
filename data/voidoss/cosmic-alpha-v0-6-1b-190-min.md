# VoidOSS/Cosmic-Alpha-v0.6-1B-190-min

## Resumen

Cosmic Alpha v0.6 (checkpoint `190-min`) es un modelo de lenguaje de aproximadamente 1B de parámetros (980,63M exactos) desarrollado por Talmeez Ahmad bajo el sello VoidOSS. Se trata de un experimento de arquitectura propia denominada `Cosmic v0.6`, implementada íntegramente en Rust y CUDA nativo, sin PyTorch ni atención Transformer clásica (`Q × K^T`). El modelo combina un MoE disperso de 8 expertos con Top-2 activación por capa, atención con alcance dual (`Scoped Attention`), un contexto de rejilla 2D aprendido y un bus de recuperación denominado `knowledge.rs`.

Su relevancia radica en el enfoque de entrenamiento: 190 minutos (3 h 10 min) de entrenamiento desde cero sobre una única GPU de consumo RTX 4060 Ti de 8 GB, con un pico de VRAM de 4,78 GB y sin destilación ni datasets tipo FineWeb-Edu. El corpus final de la etapa 4 ocupa 26,80 MB (59.500 ejemplos) con mezcla de replay y código Python/JS/Three.js. El modelo se distribuye con pesos en formato propietario `ccosmic` (checkpoint BF16 resumible de 2,86 GB) y una versión comprimida a 4 bits de 935,20 MB.

Es un modelo de nicho orientado a generación de código (Python tipado, JavaScript y escenas Three.js) y razonamiento con etiquetas think, con licencia Apache-2.0 y soporte únicamente en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cosmic v0.6 (Sparse MoE 8E/Top-2, L=16, D=1280, F_exp=1792, KN_D=128), sin atención Transformer clásica |
| Parametros totales | 980.631.040 (≈1B) |
| Parametros activos | 320,03M por token (Top-2 de 8 expertos SwiGLU por capa) |
| Longitud de contexto | No disponible (el modelo usa contexto de rejilla 2D aprendido y atención con alcance dual; no se especifica ventana numérica) |
| Tipos de cuantizacion | Compresión Cosmic 4-bit Block-64 (lossless); checkpoint BF16 resumible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `ccosmic` (checkpoint BF16 resumible) y `ccosmic-cb` (compresión 4-bit Block-64); tokenizador `cbpe` |
| Tokenizador | BPE-6144 propio en Rust (`cosmic_bpe_6144.cbpe`) |
| VRAM de entrenamiento | 4,78 GB (RTX 4060 Ti 8 GB, sin offload a CPU) |
| Throughput reportado | 4.653 tok/s (9.505 chars/s) |
| Tiempo de entrenamiento | 190 minutos (3 h 10 min), 3.202 pasos acumulados, ~52,5M tokens BPE |
| BPC de validación | 0,6979 (v3 val, sin picos); 0,7023 tras recarga en 4 bits (delta +0,0044) |
| Tamaño del repositorio | 4,0 GB |

## Arquitectura y entrenamiento

La arquitectura `Cosmic v0.6` es un diseño propio de secuencia en streaming implementado en Rust puro con CUDA nativo. Prescinde por completo de la atención Transformer estándar (`Q × K^T`) y la sustituye por una atención con alcance dual (`Scoped Attention`) de dos escalas temporales, combinada con un contexto de rejilla 2D aprendido. El bloque MoE dispone de 8 expertos SwiGLU por capa con enrutado Top-2, lo que reduce los parámetros activos a 320,03M por token frente a los 980,63M totales. La dimensión del modelo es D=1280, con 16 capas, dimensión de expansión F_exp=1792 y KN_D=128. El entrenamiento utiliza `Cosmic Optimizer v4` con acumulación de gradientes de VRAM cero y un bus de recuperación (`knowledge.rs`) para recall quirúrgico.

El entrenamiento se realizó desde cero en 190 minutos sobre una RTX 4060 Ti de 8 GB, con 3.202 pasos acumulados y ~52,5M tokens BPE procesados, sin destilación ni FineWeb-Edu. La etapa 4 (de 140 a 190 minutos) empleó un corpus v3 de 26,80 MB (59.500 ejemplos), compuesto aproximadamente por un 55% de replay y más de 12.000 ejemplos reales de Python (`python_code_instructions_18k_alpaca`), algoritmos dirigidos de Python/JS y escenas Three.js ampliadas (`InstancedMesh` para terreno voxel, portales luminosos, órbitas y física). El modelo reporta causalidad estricta verificada con `past_diff = 0.00e+00` (sin fuga de tokens futuros). La compresión 4-bit Block-64 reduce el checkpoint de 1.870,41 MB en BF16 a 935,20 MB (2,00×), con RMSE de 0,00135 y un delta de BPC de +0,0044 tras recarga en vivo.

## Capacidades

- Generación de código Python tipado: funciones como `count_words(sentence: str) -> dict[str, int]`, `reverse_string`, `is_palindrome`, `remove_duplicates` o `find_max`, con etiquetas think de razonamiento.
- Generación de JavaScript limpio: `clamp(value, min, max)` con `Math.min(Math.max(...))`, `sumArray`, `removeEvens`, sin contaminación de sintaxis Java.
- Generación de escenas Three.js: módulos ES con `OrbitControls`, `PCFSoftShadowMap`, iluminación PBR y sombras de suelo.
- Generación de terreno voxel con `InstancedMesh`: funciones `createVoxelTerrain`, `BoxGeometry(1, 1, 1)`, dummy `Object3D`, bucles anidados `x/z` y colores por bioma.
- Razonamiento con etiquetas think en la salida.
- Identidad preservada: se presenta como `Cosmic Alpha v0.6`, desarrollado en Rust y CUDA por Talmeez Ahmad, sin olvido catastrófico apreciable gracias a la mezcla de replay.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita.
- Capacidades multilingües: limitadas a inglés.
- Capacidades de visión, audio o multimodalidad: no disponibles.

## Casos de uso

- Generación de funciones Python tipadas en pipelines de datos: el modelo produce firmas con anotaciones de tipo (`str`, `dict[str, int]`) y lógica verificable, adecuado para prototipado rápido de utilidades de procesamiento de texto en scripts internos.
- Creación de escenas Three.js para prototipos web 3D: genera módulos ES con `OrbitControls`, sombras PCF y materiales PBR, útil para demos de producto o pruebas de concepto de visualización en navegador.
- Generación procedural de terreno voxel: las funciones con `InstancedMesh` y bucles `x/z` permiten arrancar prototipos de mundos voxel sin escribir el boilerplate de instanciación.
- Refactorización de utilidades JavaScript: funciones cortas como `clamp`, `sumArray` o `removeEvens` con implementaciones idiomáticas, aptas para snippets de documentación o tests unitarios de ejemplo.
- Evaluación de arquitecturas MoE dispersas en investigación: el código Rust + CUDA y los checkpoints intermedios (`90-min`, `140-min`, `190-min`) permiten reproducir el escalado de entrenamiento en hardware de consumo.
- Experimentos de compresión de pesos: el formato 4-bit Block-64 con delta de BPC de +0,0044 sirve como caso de estudio de cuantización lossless en modelos pequeños.
- Educación en entrenamiento desde cero: el repositorio incluye tokenizador BPE propio, optimizador y scripts de compilación, útil para cursos o talleres sobre implementación de LLM sin frameworks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos cuantitativos reportados son métricas internas de entrenamiento y validación:

| Metrica | Valor |
|---|---|
| BPC de validación (v3 val, BF16) | 0,6979 |
| BPC tras recarga en 4-bit Block-64 | 0,7023 |
| Delta de BPC por compresión | +0,0044 |
| RMSE de compresión | 0,00135 |
| Throughput de entrenamiento | 4.653 tok/s (9.505 chars/s) |
| Causalidad estricta (`past_diff`) | 0,00e+00 |
| Tokens BPE entrenados | ~52,5M |
| Pasos acumulados | 3.202 |

## Requisitos de hardware

- VRAM de entrenamiento reportada: 4,78 GB (4.898,5 MB) en RTX 4060 Ti de 8 GB, sin offload a CPU.
- VRAM de inferencia: no disponible de forma explícita; el checkpoint BF16 pesa 2,86 GB y la versión 4-bit 935,20 MB, por lo que la inferencia en 4 bits debería caber en GPUs de consumo con 4-6 GB, aunque no se confirma.
- GPU recomendadas: RTX 4060 Ti 8 GB (usada en entrenamiento); no se han publicado recomendaciones para otras GPUs.
- Compatibilidad con GPU de consumo: sí, el entrenamiento cabe en una RTX 4060 Ti de 8 GB; la inferencia en 4 bits es plausible en GPUs de gama media, sin datos confirmados.
- Opciones de despliegue: binario propio `cosmic.exe` compilado con Cargo (`cargo build --release --features gpu`) y script `build_cosmic_gpu.bat` para Windows + CUDA. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato de pesos es propietario (`ccosmic`).
- Latencia y throughput de inferencia: no disponibles; solo se reporta throughput de entrenamiento (4.653 tok/s).

## Comparativa con modelos similares

No se dispone de comparativas publicadas frente a modelos de la misma categoría. Como referencia estructural, se compara con alternativas MoE pequeñas de código abierto, aunque los datos de rendimiento de Cosmic Alpha v0.6 no son directamente comparables por ausencia de benchmarks estándar.

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Cosmic Alpha v0.6 (190-min) | 980,63M | 320,03M | No disponible | Apache-2.0 | `ccosmic` / `ccosmic-cb` |
| Qwen2.5-Coder-1.5B | 1,54B | 1,54B (denso) | 32.768 | Apache-2.0 | safetensors / GGUF |
| SmolLM2-1.7B | 1,71B | 1,71B (denso) | 8.192 | Apache-2.0 | safetensors / GGUF |
| DeepSeek-Coder-1.3B | 1,3B | 1,3B (denso) | 16.384 | DeepSeek License | safetensors |

La comparativa de rendimiento no está disponible porque Cosmic Alpha v0.6 no publica resultados en benchmarks estandarizados. La diferencia clave es arquitectónica y de ecosistema: Cosmic usa formato propietario y runtime propio en Rust/CUDA, mientras que los modelos citados son compatibles con llama.cpp, vLLM y Ollama.

## Limitaciones y advertencias

- Deriva en generaciones largas: en secuencias recurrentes de más de ~400 tokens, los colores hexadecimales exactos o nombres de variables tardíos pueden desviarse (por ejemplo, `0x6366f1` frente a `0x00e5ff`).
- Aritmética multi-dígito no vista: el propio autor la señala como objetivo pendiente para entrenamientos más largos y para `Cosmic v0.7`.
- Corpus de entrenamiento muy pequeño: 26,80 MB en la etapa final y ~52,5M tokens totales, órdenes de magnitud por debajo de modelos comparables, lo que limita la generalización fuera de Python, JS y Three.js.
- Solo inglés: el modelo no soporta otros idiomas.
- Ecosistema cerrado: formato de pesos propietario (`ccosmic`, `cbpe`) y runtime propio; no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que complica el despliegue en producción.
- Sin benchmarks públicos: no hay evaluación en MMLU, HumanEval, GSM8K ni comparativas independientes; la calidad solo está respaldada por métricas internas de BPC y evaluaciones cualitativas del autor.
- Licencia Apache-2.0: permite uso comercial, pero el modelo se marca como `[Legacy]` en la model card, lo que sugiere que no es la versión recomendada para nuevos desarrollos.
- Riesgo de alucinación: no evaluado de forma independiente; el tamaño reducido y el corpus limitado aumentan el riesgo en dominios fuera de código.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni soporte activo demostrado.

## Enlaces

- Hugging Face: https://huggingface.co/VoidOSS/Cosmic-Alpha-v0.6-1B-190-min
- Checkpoint `90-min`: https://huggingface.co/VoidOSS/Cosmic-Alpha-v0.6-1B
- Checkpoint `140-min`: https://huggingface.co/VoidOSS/Cosmic-Alpha-v0.6-1B-140-min
- Repositorio GitHub: https://github.com/TerminalDev-1/Cosmic
