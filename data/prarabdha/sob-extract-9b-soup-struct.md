# Prarabdha/sob-extract-9b-soup-struct

## Resumen

sob-extract-9b-soup-struct es un ajuste fino derivado de Qwen/Qwen3.5-9B, publicado por el usuario Prarabdha, especializado en extraccion estructurada de informacion condicionada por esquema. El modelo recibe texto y un esquema y devuelve JSON minificado en una sola pasada, sin adaptadores, recuperacion ni llamadas a herramientas externas en inferencia. Es un export de texto puro (`Qwen3_5ForCausalLM`) con 8.953.803.264 parametros unicos, en el que se han eliminado la torre de vision y la cabeza MTP del modelo base, manteniendo tokenizador, RoPE y la ventana de contexto de 262.144 tokens.

El modelo se presenta como participante en el "System One Extraction Challenge" (SOB), una tarea de extraccion de un solo pase orientada a precision estructural. Su receta combina SFT con LoRA, datos sinteticos verificados, aumentacion de contexto largo (8K-64K tokens) y un modelo de mezcla en espacio de pesos (weight soup) que promedia los deltas de un especialista en estructura y un ajuste conjunto sobre la mezcla completa. La plantilla de chat es no-thinking por defecto; el modo de razonamiento solo se activa con `enable_thinking=True`.

La relevancia practica esta en su rendimiento medido con el scorer oficial de SOB: 0,8935 de Overall oficial y 0,979 de VA en el lockbox de documentos reales de LiquidAI, con un throughput de 7,18 registros/s en BF16 y 11,22 en FP8 sobre una RTX PRO 6000 Blackwell. Es un modelo muy joven (creado el 9 de diciembre de 2026) con solo 4 descargas y 0 likes, y su licencia Apache-2.0 facilita la integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Qwen3_5ForCausalLM`), derivado de Qwen/Qwen3.5-9B; sin torre de vision ni cabeza MTP |
| Parametros totales | 8.953.803.264 parametros unicos |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BF16 (pesos fusionados) y FP8 evaluados; no se detallan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 17,9 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3.5, exportado como `Qwen3_5ForCausalLM` de solo texto. Se han retirado la torre de vision y la cabeza MTP del modelo base, y se conservan tokenizador, RoPE y la ventana de 262.144 tokens. La salida esperada es siempre JSON minificado, y la plantilla de chat opera en modo no-thinking por defecto.

La receta de entrenamiento tiene cinco etapas: (1) SFT alineado con el gold de SOB usando LoRA r=64, alpha=128, entropia cruzada solo sobre la respuesta y objetivos exactos de `ground_truth` minificados; (2) SFT mixto con replay de SOB, datos sinteticos programaticos verificados (generador ground-truth-first y hermanos contrafactuales), aumentacion de SOB en contexto largo (8K-64K tokens), el split de entrenamiento de LiquidAI structured-extraction y registros verificados propuestos por profesores; (3) un especialista en estructura con continuacion de baja tasa de aprendizaje sobre documentos sinteticos multi-registro largos (100-400 registros) con replay; (4) SFT conjunto desde el base sobre la mezcla completa en una sola etapa; y (5) una mezcla en espacio de pesos W = W_base + 0,5·delta_especialista + 0,5·delta_conjunto, fusionada y exportada en BF16. Se evaluaron y descartaron GRPO/RLVR, SFT por rejection sampling, restauracion Q/K, perdida de tokens balanceada y anneal de baja tasa, sin ganancia en held-out.

Los datos provienen de SOB `default/train` (derivado de HotpotQA, CC BY-SA 4.0), parrafos de entrenamiento de HotpotQA (CC BY-SA 4.0) usados como distractores y preguntas de aumentacion, LiquidAI/structured-extraction train (Apache-2.0) y datos sinteticos propios con entidades ficticias. Las etiquetas y esquemas de profesor proceden de modelos abiertos servidos por API (DeepSeek-V4.1-Flash, GLM-5.4), y solo se aceptaba una etiqueta si el estudiante la reproducia de forma independiente. Los splits de test, OCR y audio de SOB nunca se usaron en entrenamiento.

## Capacidades

- Extraccion estructurada condicionada por esquema: devuelve JSON minificado de una sola pasada a partir de texto y un esquema dado.
- Extraccion de informacion multi-registro: maneja documentos con 100-400 registros y contexto largo (hasta 262.144 tokens).
- Generacion de texto y conversacion en formato chat completions estandar.
- Modo de razonamiento opcional mediante `enable_thinking=True`; por defecto opera en no-thinking.
- Contexto largo sostenido: la sonda emparejada de 2K, 128K y ~250K tokens mantiene VA de 0,851, 0,853 y 0,855 respectivamente.
- Inferencia de un solo pase sin adaptadores, recuperacion, herramientas ni servicios externos.
- Capacidades de vision y audio: no disponibles en el modelo (texto puro); las filas de imagen y audio en la evaluacion se puntuan sobre el texto OCR y las transcripciones proporcionadas por el benchmark.
- Tool calling / function calling: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.

## Casos de uso

- Extraccion de entidades y relaciones en pipelines de datos: el modelo recibe texto no estructurado y un esquema y devuelve JSON minificado en una sola pasada, lo que simplifica el parseo y reduce la necesidad de postprocesado.
- Procesamiento de documentos legales o financieros: con 262.144 tokens de contexto puede ingerir contratos o informes extensos y extraer campos definidos por esquema sin trocear el documento.
- Enriquecimiento de bases de datos a partir de fuentes heterogeneas: al soportar documentos multi-registro de 100-400 registros, permite convertir lotes de registros en tablas estructuradas de forma directa.
- Digitalizacion de documentos escaneados con OCR previo: aunque el modelo es de texto puro, su VA de 0,624 sobre el texto OCR de SOB lo hace util en pipelines donde el OCR se resuelve por separado.
- Transcripcion de reuniones o llamadas a actas estructuradas: partiendo de la transcripcion, extrae acciones, asistentes y decisiones segun un esquema fijo; su VA de 0,195 en audio sugiere que conviene validar la salida en este dominio.
- Generacion de datasets sinteticos etiquetados: su capacidad de seguir esquemas estrictos permite producir registros estructurados de forma masiva para entrenar otros sistemas.
- Integracion en backend de servicios con vLLM: con latencias p50 de 0,77 s (BF16) y 0,49 s (FP8) en batch-1, es apto para APIs de extraccion con requisitos de respuesta subsegundo en FP8.

## Benchmarks y rendimiento

Evaluacion con el scorer oficial de SOB (commit da785a8), decodificacion greedy, modo no-thinking y lockbox abierto una vez por candidato congelado.

| Suite | BF16 | FP8 |
|---|---|---|
| SOB text VA (test, 5.000) | 0,8678 | 0,8663 |
| SOB image (texto OCR) VA | 0,624 | no disponible |
| SOB audio (transcripcion) VA | 0,195 | no disponible |
| Pooled VA | 0,841 | no disponible |
| Overall oficial (7 metricas, ajustado por cobertura) | 0,8935 | no disponible |
| Lockbox de documentos reales (LiquidAI test_unseen, 300) | 0,979 | no disponible |
| Lockbox sintetico multi-registro (576, tope 128K) | 0,615 | no disponible |
| Sonda emparejada larga 2K / 128K / ~250K (60 mundos) | 0,851 / 0,853 / 0,855 | no disponible |
| Throughput (RTX PRO 6000 Blackwell, registros/s) | 7,18 | 11,22 |
| Latencia p50 batch-1 (s) | 0,77 | 0,49 |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 17,9 GB en BF16, por lo que se necesitan aproximadamente 18 GB solo para pesos, mas margen para cache KV; en FP8 el peso se reduce a la mitad, en torno a 9 GB.
- GPU recomendadas: la evaluacion se realizo en una RTX PRO 6000 Blackwell; para BF16 conviene una GPU con 24 GB o mas (RTX 4090, L40S, A100 40 GB, H100).
- Cabe en GPU de consumo: si, en BF16 en tarjetas de 24 GB como la RTX 4090, y en FP8 en tarjetas de 16 GB, siempre que la implementacion lo soporte.
- Opciones de despliegue: vLLM >= 0.35 con `Qwen3_5ForCausalLM`; no se documentan otras opciones (llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: 0,77 s p50 en BF16 y 0,49 s en FP8 en batch-1; 7,18 registros/s en BF16 y 11,22 en FP8 sobre RTX PRO 6000 Blackwell.
- La ventana de 262.144 tokens implica un coste de cache KV considerable en contextos largos; conviene dimensionar la GPU en funcion de la longitud real de los documentos.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. A continuacion se comparan caracteristicas estructurales con alternativas plausibles de la misma categoria, indicando los datos no disponibles.

| Modelo | Parametros | Contexto | Licencia | Enfoque | Rendimiento |
|---|---|---|---|---|---|
| sob-extract-9b-soup-struct | 8,95B | 262.144 | Apache-2.0 | Extraccion JSON condicionada por esquema, texto puro | Overall SOB 0,8935; VA lockbox real 0,979 |
| Qwen/Qwen3.5-9B (base) | ~9B | 262.144 | no disponible en la informacion | Modelo generalista multimodal (incluye vision y MTP) | no disponible |
| LiquidAI structured-extraction | no disponible | no disponible | Apache-2.0 (segun procedencia de datos) | Extraccion estructurada | no disponible |

## Limitaciones y advertencias

- Modelo muy reciente y con adopcion practicamente nula (4 descargas, 0 likes), sin validacion independiente por parte de la comunidad.
- El autor indica que el alcance del recuento de parametros no esta verificado; el tamano de pesos no debe inferirse del recuento.
- Rendimiento bajo en audio: VA de 0,195 sobre transcripciones, muy por debajo del resto de suites; no debe usarse como extractor fiable sobre transcripciones sin validacion.
- Rendimiento moderado en el lockbox sintetico multi-registro (0,615) y en imagen/OCR (0,624), frente al 0,979 en documentos reales de LiquidAI; el rendimiento depende fuertemente del dominio.
- Riesgo de alucinacion y de JSON invalido fuera del esquema esperado: la salida es minificada y de un solo pase, sin mecanismo de verificacion interno.
- Modelo de texto puro: no procesa imagenes ni audio directamente; requiere OCR o transcripcion previos.
- Idiomas soportados no documentados; el entrenamiento se basa en SOB y HotpotQA, mayoritariamente en ingles, por lo que el rendimiento en castellano no esta garantizado.
- Sesgos heredados de HotpotQA (CC BY-SA 4.0) y de los datos sinteticos con entidades ficticias; los datos de profesor provienen de modelos de terceros.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las obligaciones de atribucion de los datos derivados de HotpotQA (CC BY-SA 4.0).
- Requiere vLLM >= 0.35; el soporte en otros runtimes no esta documentado.
- El modo thinking esta desactivado por defecto; activarlo cambia el comportamiento y no esta evaluado en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Prarabdha/sob-extract-9b-soup-struct
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset SOB: https://huggingface.co/datasets/interfaze-ai/sob
- Dataset LiquidAI structured-extraction: https://huggingface.co/datasets/LiquidAI/structured-extraction
- HotpotQA: https://huggingface.co/datasets/hotpotqa/hotpot_qa
