# yyrgzn/Qwen4-35B-A3B-FP8-ninfer-v3

## Resumen

Qwen4-35B-A3B-FP8-ninfer-v3 es un artefacto de inferencia en formato `.ninfer` v3 para el motor NInfer, derivado del checkpoint oficial en BF16 de Qwen/Qwen4-35B-A3B (publicado el 3 de diciembre de 2026 bajo licencia Apache-2.0). Lo publica el usuario yyrgzn y no es un modelo nuevo, sino una conversión optimizada del modelo base para ejecutarse con cuantización FP8 E4M3 en GPUs con arquitectura sm_89 (Ada Lovelace, como la RTX 4090).

El modelo subyacente, Qwen4-35B-A3B, es un transformer híbrido con arquitectura MoE: 40 capas que alternan 3 capas de atención lineal Gated DeltaNet con 1 capa de atención dispersa, 256 expertos enrutados de anchura 512 con selección top-8 más un experto compartido, y una ventana de contexto nativa de 1.048.576 tokens. Incluye además un bloque MTP de 2B para decodificación especulativa y una torre de visión.

Su relevancia radica en que permite ejecutar un modelo MoE de 35B parámetros totales con solo 3B activos en GPUs de consumo mediante FP8 nativo en tensor cores sm_89, reduciendo el artefacto a 34,84 GiB frente al checkpoint BF16 original, con una pérdida de calidad verificada como nula en las pruebas A/B publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 40 capas (3 Gated DeltaNet lineal + 1 atención dispersa), 256 expertos enrutados top-8 + 1 compartido |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun nombre del modelo) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | FP8 E4M3 row-scaled (361 objetos), BF16 (864 objetos), FP32 (60 objetos), GGUF Q8_0 (4 objetos MTP), Q8 g32 fp16 (embedding) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` v3 (artefacto propietario del motor NInfer; 1296 objetos tensoriales, 34,84 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B (`Qwen4ExpForCausalLM`) emplea una arquitectura híbrida que combina capas de atención lineal Gated DeltaNet con capas de atención dispersa en una proporción 3:1, con un tamaño oculto de 2048. La capa MoE cuenta con 256 expertos enrutados de anchura 512, selección top-8 y un experto compartido adicional. Incorpora una tabla de embeddings n-gram con hash (PLE), un bloque MTP de 2B parámetros para decodificación especulativa y una torre de visión. El contexto nativo alcanza 1.048.576 tokens.

Esta conversión concreta no implica reentrenamiento: parte del checkpoint oficial BF16 y aplica cuantización FP8 E4M3 con escalado por fila a 201 proyecciones de texto (cabeza de salida, atención q/k/v/gate/output, GDN q/k/v/z/output) y a 160 objetos de expertos MoE (enrutados y compartido, gate/up/down). El resto de componentes permanece en BF16 sin pérdida (proyecciones GDN a/b, PLE key/value, matrices HC, lineales MTP, router/norm, visión). Los expertos del bloque MTP se almacenan en GGUF Q8_0 porque el drafter no está en la ruta crítica, y el embedding de tokens usa Q8 g32 fp16 porque el kernel de gather FP8 no tiene ruta para dimensión oculta 2048.

La conversión se realizó en CPU con Python 3.11.18 y torch 2.15.0 en aproximadamente 43 minutos, usando el conversor del fork ninfer-all con la receta `qwen3_8_flash_next_q8` y la sobrescritura `qw4fp8ovr.py`. Una prueba A/B contra la ruta de dos pasos (checkpoint FP8 oficial → decodificar → recuantizar) no encontró diferencias de calidad: MATH-500 (100 problemas difíciles) 87% = 87%, C-Eval (60 problemas) 93,3% = 93,3%, cero desacuerdos reales.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento matemático y de propósito general (verificado en MATH-500 y C-Eval).
- Capacidades multimodales mediante la torre de visión incluida en el artefacto.
- Decodificación especulativa mediante el bloque MTP de 2B parámetros incluido (sin componente DFlash2 drafter).
- Contexto ultralargo de hasta 1.048.576 tokens, adecuado para documentos extensos y conversaciones multi-turno largas.
- Arquitectura MoE con solo 3B parámetros activos por token, lo que reduce el coste computacional por inferencia.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1.048.576 tokens, manteniendo el historial completo de interacciones sin truncamiento y respondiendo en inglés o chino.
- Análisis de documentos extensos: con un millón de tokens de contexto, es adecuado para procesar contratos, informes técnicos o bases de código completas en una sola pasada sin técnicas de chunking.
- Generación de código en producción: el modelo base Qwen4-35B-A3B está orientado a tareas de código; el artefacto FP8 permite desplegarlo en GPUs sm_89 con menor huella de memoria que el checkpoint BF16.
- Inferencia de bajo coste en GPUs de consumo: con 3B parámetros activos y cuantización FP8, puede ejecutarse en una RTX 4090 (24 GB VRAM) usando el motor NInfer con residencia de expertos en host/disk (PR #830).
- Procesamiento multimodal: la torre de visión incluida permite tareas de comprensión de imágenes combinadas con texto, como extracción de información de documentos escaneados o descripción de contenido visual.
- Servicio de chat multilingüe inglés-chino: para aplicaciones que requieran alternar entre ambos idiomas con contexto largo, como sistemas de soporte técnico bilingüe.
- Investigación en eficiencia de inferencia: el artefacto sirve como referencia reproducible de cuantización FP8 row-scaled sobre MoE con arquitectura híbrida lineal/dispersa, con procedencia documentada en `conversion.json`.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de la prueba A/B de calidad entre rutas de conversión:

| Benchmark | Ruta BF16→FP8 (este artefacto) | Ruta FP8 oficial→recuantizar | Diferencia |
|---|---|---|---|
| MATH-500 (100 problemas difíciles) | 87% | 87% | 0 |
| C-Eval (60 problemas) | 93,3% | 93,3% | 0 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto ocupa 34,84 GiB en disco; con residencia de expertos en host/disk (PR #830 del motor NInfer) la VRAM necesaria se reduce significativamente, aunque la cifra exacta no está disponible.
- GPU recomendadas: arquitectura sm_89 (Ada Lovelace) para aprovechar los tensor cores FP8 E4M3 nativos, como la RTX 4090 (24 GB). GPUs de centro de datos como A100 o H100 no están confirmadas como compatibles con esta ruta FP8 específica (sm_89).
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con la adaptación de residencia host/disk de expertos; sin esa adaptación, el artefacto de 34,84 GiB no cabe en 24 GB.
- Opciones de despliegue: exclusivamente el motor NInfer (formato `.ninfer` v3); no es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual. Builds disponibles en los releases del repositorio ninfer-all.
- Latencia y throughput estimados: no disponible en la información proporcionada.
- Nota: la tabla de embeddings n-gram PLE no forma parte del artefacto y debe proporcionarse en tiempo de ejecución.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-ninfer-v3 (este) | 35B totales / 3B activos | 1.048.576 | Apache-2.0 | `.ninfer` v3 (FP8 E4M3) | Artefacto para motor NInfer, sm_89 |
| Qwen/Qwen4-35B-A3B (base oficial) | 35B totales / 3B activos | 1.048.576 | Apache-2.0 | BF16 (safetensors) | Checkpoint oficial, mayor huella de memoria |
| Qwen4-35B-A3B-FP8 oficial | 35B totales / 3B activos | 1.048.576 | Apache-2.0 | FP8 block-scaled | Checkpoint FP8 oficial de Qwen; calidad equivalente según la prueba A/B |

No se dispone de datos sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El artefacto es específico del motor NInfer (formato `.ninfer` v3) y no puede cargarse con frameworks estándar como transformers, vLLM o llama.cpp.
- La ruta FP8 nativa está adaptada para sm_89 (Ada Lovelace); no se confirma compatibilidad con otras arquitecturas de GPU.
- La tabla de embeddings n-gram PLE no está incluida en el artefacto y debe suministrarse en tiempo de ejecución; sin ella el modelo no funciona correctamente.
- El artefacto no incluye el componente DFlash2 drafter; la decodificación especulativa depende únicamente del bloque MTP incluido.
- Idiomas soportados limitados a inglés y chino; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación: no documentado en la información proporcionada, pero aplicable a cualquier modelo generativo; se recomienda validación en producción.
- Sesgos conocidos: no disponible en la información proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución; el modelo base también es Apache-2.0.
- El nombre interno del artefacto (`qwen4-35b-a3b-fp8-bf16src`) difiere del nombre del repositorio; el identificador autoritativo es `artifact_id baab103197f04c418362df7f6eeb0d11`.
- Solo 91 descargas y 0 likes en el momento de la consulta: ecosistema pequeño, poca validación comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yyrgzn/Qwen4-35B-A3B-FP8-ninfer-v3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor NInfer (repositorio): https://github.com/iamwavecut/ninfer-all
- Releases del motor NInfer: https://github.com/iamwavecut/ninfer-all/releases
- PR #827 (expertos FP8 nativos y fallback a16/int8): https://github.com/iamwavecut/ninfer-all/pull/827
- PR #830 (residencia de expertos en host/disk): https://github.com/iamwavecut/ninfer-all/pull/830
