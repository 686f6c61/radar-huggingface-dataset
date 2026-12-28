# seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit es una version cuantizada en 4 bits para Apple Silicon del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por el usuario seudonym. Se trata de un repack en formato MLX (`group_size=64`, codigos `uint4` y escalas en `bfloat16`) del checkpoint oficial `meta-models/Muse-Glimmer-1.5-30B-INT4`, que Meta entreno mediante destilacion consciente de cuantizacion (QAD, Quantization-Aware Distillation) con `group_size=256`.

El valor diferencial del repack es que preserva de forma bit-exacta los codigos `uint4` del checkpoint QAD de Meta y expande cada bloque `gs=256` a cuatro sub-bloques `gs=64` de MLX sin volver a redondear pesos, evitando la degradacion de perplejidad de entre +3,1 % y +3,7 % que introduciria una re-cuantizacion PTQ estandar. Ademas, al exponer tensores afines estandar, habilita en oMLX 0.8.7+ y MLX 0.32.5+ los kernels de prefill Q4 `gs=64` del Neural Accelerator (NAX) de Apple M5 y la poda `DraftVocabulary` del drafter especulativo DFlash-2.

El modelo cubre generacion de texto, vision (pipeline `image-text-to-text`), generacion de codigo, razonamiento matematico y tool calling, y esta pensado para equipos con Apple Silicon que necesitan ejecutar localmente un modelo de 30B con contexto largo. El repositorio ocupa 17,4 GB y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 30B (segun nombre del repositorio; recuento marcado como sin verificar por Hugging Face) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128K (mencionada en la model card: ~1,74 GB de cache KV a 128K en BF16) |
| Tipos de cuantizacion | 4-bit INT4 (`uint4`, afines, `group_size=64`), escalas y biases en `bfloat16` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (`uint32` empaquetado con 8 codigos por palabra), libreria `mlx` |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base (numero de capas, atencion o composicion del dataset de entrenamiento). Lo que si se documenta es el proceso de cuantizacion: Meta entreno `Muse-Glimmer-1.5-30B-INT4` con QAD usando su formato empaquetado `fractional_q4` con `group_size=256`, segun la formula `w = (q + offset) * scale` con `q` en el rango 0 a 15. Este repack reempaqueta esos pesos al formato afin nativo de MLX, `w = q * scale + bias`, sin alterar ningun codigo de 4 bits.

La conversion (`convert_glimmer15_mlx.py`, incluido en el repositorio) reinterpreta directamente los nibbles `uint8` de Meta (`[N, K/2]`, orden little-endian) como palabras `uint32` de MLX (`[N, K/8]`) y replica cada `scale` y `bias = offset * scale` (calculados en FP32) en cuatro sub-bloques consecutivos de `gs=64`. Las escalas se almacenan en `bfloat16` a partir del `float16` de Meta, con un redondeo medio relativo de aproximadamente 0,5 % (1 ULP de BF16) y un error RMS relativo verificado inferior al 1 %. No se dispone de informacion sobre el entrenamiento del modelo base (tokens, RLHF/DPO ni datos de vision).

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `conversational`).
- Comprension de imagenes y texto combinados (`image-text-to-text`, tag `vision`).
- Generacion y resolucion de codigo, con tool calling y function calling (`tool-calling`).
- Razonamiento matematico avanzado (resultados en MATH-500 y AIME 2026).
- Decodificacion especulativa mediante el drafter DFlash-2 emparejado (1,87 GB), con poda `DraftVocabulary`.
- Ejecucion optimizada en Apple Silicon con kernels NAX de Apple M5 y `quantized_matmul` nativo de MLX.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo local en Apple Silicon: el modelo obtiene 98,17 % en HumanEval y 66,86 % en LiveCodeBench v6, y el repack permite ejecutarlo en un Mac con M5 aprovechando los kernels Q4 `gs=64` del Neural Accelerator, sin depender de la nube.
- Atencion al cliente multimodal: al aceptar imagenes y texto con una ventana de 128K tokens (con solo ~1,74 GB de cache KV en BF16), puede gestionar conversaciones largas en las que el usuario adjunta capturas o documentos.
- Agentes con tool calling: la etiqueta `tool-calling` y la decodificacion especulativa DFlash-2 permiten construir agentes multi-paso sobre APIs locales con menor latencia.
- Tutoria y resolucion de problemas matematicos: con 98,4 % en MATH-500 y 80 % en AIME 2026, es adecuado para explicar y resolver ejercicios de nivel universitario y olimpiadas.
- Analisis de capturas y documentos en escritorio: al ser un repack de 17,4 GB con drafter de 1,87 GB, encaja en equipos Apple Silicon de gama alta para flujos de OCR asistido, resumen de imagenes o revision de diseno.
- Prototipado e investigacion offline: el script de conversion incluido permite auditar y reproducir los pesos desde los checkpoints de Meta, util para validar pipelines de cuantizacion en entornos de investigacion.
- Despliegue en pipelines de generacion de codigo con contexto largo: la combinacion de 128K de contexto y buen rendimiento en LiveCodeBench facilita tareas de refactorizacion o revision sobre repositorios completos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Benchmark | Metrica | Resultado |
|---|---|---|
| LiveCodeBench v6 (175 problemas) | Pass@1 | 66,86 % |
| HumanEval (EvalPlus v0.1.10) | Pass@1 | 98,17 % |
| HumanEval+ (EvalPlus v0.1.10) | Pass@1 | 92,68 % |
| MATH-500 | Accuracy (Pass@1) | 98,4 % |
| AIME 2026 (MathArena) | Accuracy (Pass@1) | 80,0 % |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- Tamano de pesos: 17,40 GB (16,21 GiB) para el modelo y 1,87 GB (1,74 GiB) para el drafter DFlash-2, con un total combinado de 19,28 GB (~17,95 GiB).
- Cache KV: aproximadamente 1,74 GB a 128K de contexto en BF16.
- Memoria unificada recomendada: al menos 24 GB para cargar modelo y drafter con margen; 32 GB o mas si se quiere contexto largo.
- GPU: orientado a Apple Silicon (tags `apple-silicon` y `apple-m5`); no se proporcionan datos para GPU NVIDIA.
- Opciones de despliegue: oMLX 0.8.7+ y `mlx-vlm`/MLX 0.32.5+. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card indica que el repack habilita kernels de prefill Q4 `gs=64` de Apple M5 y `DraftVocabulary` de DFlash-2, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit (este) | 30B (sin verificar) | 128K | HumanEval 98,17 %, MATH-500 98,4 % | Apache-2.0 | HF, formato MLX |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | 30B | 128K | Base del repack; QAD `gs=256` | no disponible en la info | HF |
| meta-models/Muse-Glimmer-1.5-30B | 30B | 128K | Base BF16 de referencia | no disponible en la info | HF |
| seudonym/Muse-Glimmer-1.5-30B-oQ6e-MLX-6bit | 30B | 128K | 6-bit con vision BF16 (27,17 GB) | Apache-2.0 | HF |

No se dispone de resultados comparativos con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Recuento de parametros sin verificar: Hugging Face advierte explicitamente de que el numero de parametros no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de ese dato.
- Sesgos conocidos: la model card no documenta sesgos; el modelo base es de Meta y hereda los sesgos de sus datos de entrenamiento, que no se detallan.
- Riesgo de alucinacion: no se aportan datos especificos; en generacion de codigo y matematicas, los benchmarks son declarados por el autor y no estan verificados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base de Meta, cuya licencia no se especifica en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede garantizar rendimiento en castellano u otros idiomas.
- Cuantizacion: aunque los codigos de 4 bits son bit-exactos, las escalas y biases se redondean de FP16 a BF16 (~0,5 % medio relativo, < 1 % RMS); existe una ligera perdida respecto al checkpoint original.
- Compatibilidad: requiere oMLX 0.8.7+ y MLX 0.32.5+ para aprovechar los kernels NAX; en versiones anteriores o en hardware no Apple el soporte y rendimiento no estan garantizados.
- Vision: la model card se corta en la descripcion de precision; no se detalla el tratamiento exacto de las capas de vision en este repositorio 4-bit (existe una variante hermana de 6 bits con vision en BF16).

## Enlaces

- Hugging Face: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit
- Modelo base QAD: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Modelo base BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash-2: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit
- Variante 6-bit con vision: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-oQ6e-MLX-6bit
- Coleccion completa: https://huggingface.co/collections/seudonym/muse-glimmer-15-30b-mlx-dflash-2-6b25cda7faec90e5a1c9dd13
- Demo de benchmarks en Apple Silicon: https://huggingface.co/spaces/seudonym/apple-silicon-bench
- Paper referenciado (arXiv 2504.13181): https://arxiv.org/abs/2504.13181
- Paper referenciado (arXiv 2609.19969): https://arxiv.org/abs/2609.19969
