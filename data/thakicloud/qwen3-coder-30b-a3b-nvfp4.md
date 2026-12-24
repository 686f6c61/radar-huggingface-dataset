# ThakiCloud/Qwen3-Coder-30B-A3B-NVFP4

## Resumen

Qwen3-Coder-30B-A3B-NVFP4 es una cuantización en formato NVFP4 del modelo Qwen3-Coder-30B-A3B-Instruct, publicada por ThakiCloud. Se trata de un modelo MoE (Mixture of Experts) especializado en generación de código, convertido de precisión completa (61,08 GB) a 4 bits por peso y activación (18,11 GB de pesos, relación de compresión 3,37x). El objetivo es reducir la huella de memoria y aprovechar los núcleos tensoriales FP4 nativos de las GPU Blackwell (sm100) para mejorar tanto el rendimiento como la eficiencia energética frente a FP8 y W4A16.

La cuantización se realizó con `llm-compressor` usando GPTQ con esquema NVFP4, manteniendo el router MoE en alta precisión (patrón `re:.*mlp.gate$`), de modo que solo los pesos y activaciones de expertos pasan a FP4. En pruebas con vLLM 0.27.1 sobre una única B200, el modelo supera a FP8 en throughput en todos los niveles de concurrencia medidos (de 1,07x a 1,32x) y a W4A16 de 1,40x a 1,83x, sin diferencias estadísticamente significativas en HumanEval respecto al baseline bf16.

Su relevancia actual reside en mostrar el contraste entre dos formatos de 4 bits: W4A16 ahorra memoria pero paga cómputo al descomprimir, mientras que NVFP4 cuantiza también las activaciones y se ejecuta nativamente en hardware Blackwell, ahorrando memoria y cómputo simultáneamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen3 MoE, transformer con mezcla de expertos) |
| Parametros totales | 30B (según el identificador del modelo base Qwen3-Coder-30B-A3B; el autor no publica desglose) |
| Parametros activos | 3B (según el identificador A3B del modelo base) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 (4 bits pesos + 4 bits activaciones, GPTQ vía llm-compressor, método `nvfp4-pack-quantized`, formato `compressed-tensors`) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato comprimido `compressed-tensors`) |

## Arquitectura y entrenamiento

El modelo base, Qwen3-Coder-30B-A3B-Instruct, es un transformer de arquitectura MoE con 30B de parámetros totales y 3B activos por token, orientado a tareas de código e instrucciones conversacionales. La variante NVFP4 conserva esa arquitectura y solo cuantiza los pesos y activaciones de los expertos mediante GPTQ (`scheme=NVFP4`), excluyendo el router MoE (`re:.*mlp.gate$`) para mantenerlo en alta precisión. La calibración se realizó con 1024 muestras de longitud 2048.

La innovación técnica clave es el uso de NVFP4 sobre hardware Blackwell: el modelo se ejecuta en la ruta de kernel nativa FP4 (`FLASHINFER_TRTLLM`, sin avisos de fallback) en sm100. En la evaluación comparativa con vLLM 0.27.1 sobre una B200, el backend MoE seleccionado para la variante NVFP4 fue `FLASHINFER_TRTLLM`, confirmando el uso de la ruta FP4 nativa. No se han publicado detalles sobre los datos de entrenamiento del modelo base ni sobre procesos de RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto y código en inglés (único idioma declarado).
- Generación de código especializada: el modelo base es de la línea Coder de Qwen3.
- Razonamiento conversacional multi-turno (pipeline `text-generation`, conversacional).
- Compatible con endpoints de inferencia (`endpoints_compatible`).
- Capacidades de tool calling y agentes: no disponibles en la información proporcionada para esta ficha (dependen de las capacidades del modelo base).
- No se declaran capacidades de visión ni audio.
- Cuantización optimizada para hardware Blackwell con FP4 nativo.

## Casos de uso

- Asistente de programación en producción sobre una única B200: el modelo logra 0,9024 de pass@1 en HumanEval y un throughput de hasta 9941,8 tokens/s con concurrencia 128, lo que lo hace apto para servir completions a múltiples usuarios simultáneos.
- Generación de código en entornos con restricciones de memoria: al ocupar 18,11 GB frente a los 61,08 GB de bf16, permite desplegar el modelo en una GPU con menos VRAM manteniendo el rendimiento.
- Despliegue con eficiencia energética: con 12,82 tokens/julio a concurrencia 128, es adecuado para clústeres donde el coste energético es un factor crítico.
- Procesamiento de lotes de código en pipelines de CI/CD: la escalabilidad en throughput (hasta 7608 tokens/s con concurrencia 64) permite evaluar o generar código de forma masiva.
- Servicio conversacional de asistencia técnica en inglés, aprovechando la naturaleza conversacional del pipeline.
- Integración en frameworks que consumen `compressed-tensors` y safetensors (transformers, vLLM), como caso de validación de cuantizaciones NVFP4 en producción.

## Benchmarks y rendimiento

Evaluación de calidad de código (HumanEval pass@1, n=164, lm-eval 0.4.12, vLLM 0.27.1, B200):

| Modelo | pass@1 | stderr |
|---|---|---|
| bf16 | 0,9207 | 0,0212 |
| fp8 | 0,9146 | 0,0219 |
| w4a16 | 0,9268 | 0,0204 |
| nvfp4 (este modelo) | 0,9024 | 0,0232 |

La diferencia entre NVFP4 y bf16 es de 1,83 puntos porcentuales con z = -0,58, no estadísticamente significativa; el autor afirma "sin pérdida detectable" respecto a bf16, sin poder afirmar que iguale o supere a las otras variantes.

Throughput (tokens/s) en una B200:

| Concurrencia | bf16 | fp8 | w4a16 | nvfp4 | nvfp4/fp8 | nvfp4/w4a16 |
|---|---|---|---|---|---|---|
| 1 | 300,6 | 257,6 | 215,9 | 303,3 | 1,18x | 1,41x |
| 8 | 1707,1 | 1491,5 | 1311,2 | 1962,2 | 1,32x | 1,50x |
| 32 | 4454,2 | 3978,8 | 3013,3 | 5099,2 | 1,28x | 1,69x |
| 64 | 6448,2 | 6054,7 | 4292,4 | 7608,3 | 1,26x | 1,77x |
| 128 | 8586,2 | 8130,3 | 5427,7 | 9941,8 | 1,22x | 1,83x |
| 256 | 5982,5 | 6002,4 | 4584,5 | 6422,6 | 1,07x | 1,40x |
| 512 | 6858,7 | 6302,0 | 4103,3 | 6925,4 | 1,10x | 1,69x |

Eficiencia energética (tokens/julio), concurrencia 128: NVFP4 alcanza 12,82 frente a 9,48 de FP8 (1,35x).

## Requisitos de hardware

- VRAM estimada: 18,11 GB de pesos (según el autor); la memoria real de inferencia debe sumar overhead de activaciones y KV cache, no disponible en la información proporcionada.
- GPU recomendadas: B200 (medida de referencia del autor); requiere sm100 para la ruta FP4 nativa.
- Otras GPU: el autor no confirma compatibilidad ni rendimiento en otras GPU consumer o datacenter.
- Opciones de despliegue: vLLM 0.27.1 (probado), `transformers` con `compressed-tensors`; no se confirman llama.cpp, Ollama ni TGI.
- Latencia y throughput: medidos en B200 con vLLM (ver tabla anterior); no hay datos para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval pass@1 | Licencia |
|---|---|---|---|---|
| Este modelo (NVFP4) | 30B totales / 3B activos | no disponible | 0,9024 | Apache 2.0 |
| Qwen3-Coder-30B-A3B W4A16 (hermano) | 30B / 3B | no disponible | 0,9268 | Apache 2.0 |
| Qwen3-Coder-30B-A3B-Instruct bf16 (base) | 30B / 3B | no disponible | 0,9207 | Apache 2.0 |
| Qwen3-Coder-30B-A3B Prune3-W4A16 (hermano) | no disponible | no disponible | no disponible | Apache 2.0 (según base) |

Dentro del mismo modelo base, la variante NVFP4 es la que ofrece mayor throughput y eficiencia energética en B200, con calidad de código equivalente dentro del margen de error estadístico.

## Limitaciones y advertencias

- Idioma: solo inglés declarado; no se garantiza el rendimiento en otros idiomas.
- Contexto: no se especifica la longitud de contexto en la información disponible.
- Rendimiento dependiente de hardware: la ventaja de NVFP4 se basa en los núcleos tensoriales FP4 nativos de Blackwell (sm100); en hardware sin soporte nativo el beneficio puede desaparecer o convertirse en penalización por descompresión.
- Calidad: NVFP4 es numéricamente la puntuación más baja de las cuatro variantes en HumanEval; la muestra (n=164) no permite afirmar superioridad, solo ausencia de pérdida estadísticamente detectable frente a bf16.
- Riesgo de alucinación y sesgos: no cuantificados en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, siempre que se cumplan las condiciones de la licencia y las del modelo base.
- Los benchmarks se realizaron con `VLLM_USE_DEEP_GEMM=0` y backend de atención por defecto; la reproducción requiere las condiciones indicadas por el autor.
- El recuento de descargas (28) y likes (0) sugiere una adopción temprana; considerar pruebas propias antes de uso en producción.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/ThakiCloud/Qwen3-Coder-30B-A3B-NVFP4
- Hermano W4A16: https://huggingface.co/ThakiCloud/Qwen3-Coder-30B-A3B-W4A16
- Hermano Prune3-W4A16: https://huggingface.co/ThakiCloud/Qwen3-Coder-30B-A3B-Prune3-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
