# tlwu/Muse-Glimmer-1.5-30B-ONNX

## Resumen

Muse-Glimmer-1.5-30B-ONNX es un paquete cuantizado en formato ONNX Runtime GenAI del modelo base meta-models/Muse-Glimmer-1.5-30B, publicado por el usuario tlwu. Se distribuye como un artefacto listo para inferencia en GPU NVIDIA mediante el execution provider CUDA de ONNX Runtime, con pesos cuantizados en INT4 GPTQ (bloque 32), cabeza LM en INT8 y cache KV en INT8. El paquete es solo texto: el codificador de percepcion del modelo original no se ha exportado.

La relevancia de este artefacto radica en que permite ejecutar un modelo de 30.000 millones de parametros con una ventana de contexto de 256.000 tokens dentro de unos 30 GiB de memoria GPU, gracias a la cuantizacion agresiva y al uso de CUDA graphs. Segun las mediciones del autor en una NVIDIA H200, el paquete alcanza 151 tokens/s en decodificacion y un pico de VRAM de entre 21,8 y 24,4 GiB para una peticion de 256K tokens, con una divergencia KL media de 0,0153 respecto al modelo en BF16.

El repositorio ocupa 18,4 GB y se publica bajo licencia Apache 2.0. No consta informacion sobre idiomas soportados ni sobre el proceso de entrenamiento del modelo base en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, detalles no especificados) |
| Parametros totales | 30B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | INT4 GPTQ (bloque 32) en proyecciones del decodificador, LM head INT8, cache KV INT8 con escalas por canal calibradas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (onnxruntime-genai), pesos MatMulNBits prepacked en layout CUDA SM80 fpA_intB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base meta-models/Muse-Glimmer-1.5-30B: no se especifica si es un transformer denso, un MoE o una arquitectura hibrida, ni el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de RLHF o DPO. El paquete ONNX conserva el decodificador de texto completo pero omite el codificador de percepcion, por lo que la inferencia es exclusivamente textual.

La innovacion tecnica destacable de este artefacto es la cuantizacion: todas las proyecciones del decodificador usan INT4 con codigos GPTQ calibrados parcialmente con respuestas generadas por el propio modelo; la cabeza LM usa INT8 con activaciones FP16; y la cache KV usa INT8 con escalas por canal calibradas. Los pesos MatMulNBits estan prepacked en el layout CUDA SM80 fpA_intB. El paquete requiere builds de ONNX Runtime y ONNX Runtime GenAI con el operador SandwichNorm y soporte de output-gate en PagedAttention (rama tlwu/glimmer), y aprovecha CUDA graphs para reducir la latencia de decodificacion.

## Capacidades

- Generacion de texto en modo solo texto (sin vision, audio ni percepcion multimodal).
- Razonamiento de varios pasos con "reasoning effort high" configurable, segun la metodologia de evaluacion del autor.
- Generacion de codigo, evaluada con LiveCodeBench v6 (91,4% en 160 problemas).
- Conocimiento general y razonamiento academico, evaluado con MMLU-Pro (85,5% en 200 preguntas).
- Ventana de contexto de 256.000 tokens, adecuada para documentos largos y conversaciones multi-turno extensas.
- No consta soporte explicito de tool calling, function calling ni agentes en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Analisis de repositorios y documentacion extensa: con 256K tokens de contexto, el modelo puede ingerir codebases completos o manuales tecnicos y responder preguntas sobre ellos en una sola pasada, sin necesidad de recuperacion fragmentada.
- Generacion de codigo en produccion: el rendimiento de 91,4% en LiveCodeBench v6 lo hace adecuado para autocompletado, generacion de tests y revision de codigo en pipelines de CI/CD, siempre que se integre via ONNX Runtime GenAI.
- Asistentes de razonamiento tecnico: el modo de razonamiento con esfuerzo alto permite resolver problemas matematicos y de logica complejos, util en herramientas de analisis y soporte experto.
- Despliegue en infraestructura con VRAM limitada: al caber en unos 30 GiB, puede ejecutarse en GPUs de gama profesional (A100 40GB, L40S, H100) donde un modelo de 30B en BF16 no cabria con contexto largo.
- Procesamiento por lotes de documentos largos: la ventana de 256K y el throughput de 135-152 tokens/s permiten resumir, clasificar o extraer informacion de contratos, informes o articulos extensos.
- Evaluacion y benchmarking interno: el paquete incluye metricas de fidelidad (KLD 0,0153, Top-1 96,3%) que permiten comparar el impacto de la cuantizacion frente al modelo BF16 en tareas propias.
- Servicio de chat de un solo turno o multi-turno en entornos con CUDA graphs: la latencia reducida de decodificacion lo hace viable para aplicaciones interactivas.

## Benchmarks y rendimiento

Datos medidos por el autor en una NVIDIA H200 (141 GB), un proceso por GPU:

| Metrica | Resultado |
|---|---|
| KLD (vs. BF16) | 0,0153 |
| Top-1 (acuerdo de argmax) | 96,3% |
| MMLU-Pro (200 preguntas) | 85,5% (171 aciertos) |
| LiveCodeBench v6 (160 problemas) | 91,4% |
| Decode tok/s (peticion unica, CUDA graphs) | 151 |
| SPEED-Bench v1.1, concurrencia 1, prompts cortos | 152 tok/s por peticion |
| SPEED-Bench v1.1, contexto de 98K tokens | 135 tok/s |
| Pico de VRAM, peticion de 256K | 21,8 GiB (embedding en CPU) / 24,4 GiB (embedding en GPU) |

Metodologia: KLD sobre 21.806 posiciones de wikitext-2, codigo y tres respuestas de razonamiento generadas por el modelo; MMLU-Pro con decodificacion greedy y hasta 8192 tokens nuevos; LiveCodeBench v6 con una muestra por problema (temperatura 1,0, top_k 20, top_p 0,95) y evaluador oficial. El autor indica que en MMLU-Pro el paquete iguala una build de referencia todo-INT8 (85,5%) y que una variante con proyecciones de atencion INT8 reduce la KLD a 0,0117 a costa de un 10% menos de velocidad de decodificacion, no publicada porque ambas superan los controles de calidad.

## Requisitos de hardware

- VRAM estimada: aproximadamente 18,3 GB de pesos; pico medido de 21,8 GiB con embedding en CPU y 24,4 GiB con embedding en GPU para una peticion de 261.000 tokens mas 128 tokens nuevos.
- GPU recomendadas: NVIDIA H200 (medicion de referencia), H100, A100 40GB y L40S son candidatas por VRAM; el layout CUDA SM80 fpA_intB apunta a Ampere o superior.
- GPU de consumo: no se han publicado mediciones en RTX 4090 u otras consumer; con 24 GB (RTX 4090) el margen seria muy ajustado para contexto de 256K, aunque podria caber con contextos menores.
- Despliegue: exclusivamente ONNX Runtime GenAI con el execution provider CUDA (rama tlwu/glimmer con SandwichNorm y PagedAttention output-gate). No hay pesos GGUF ni soporte documentado para vLLM, llama.cpp u Ollama en este paquete.
- Latencia y throughput: 151 tokens/s en decodificacion con peticion unica y CUDA graphs; 152 tokens/s en prompts cortos y 135 tokens/s a 98K de contexto (SPEED-Bench v1.1, concurrencia 1).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-ONNX (este) | 30B | 256K | ONNX INT4 GPTQ | Apache 2.0 | Solo texto; 151 tok/s en H200; requiere ONNX Runtime GenAI |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B | no disponible | BF16 (presumible) | no disponible | Incluye codificador de percepcion; referencia de calidad BF16 |
| Alternativas de 30B en otros formatos | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion facilitada; la unica comparacion documentada es contra el modelo base en BF16 mediante KLD y Top-1.

## Limitaciones y advertencias

- Solo texto: el codificador de percepcion del modelo base no se ha exportado, por lo que no hay capacidades de vision, audio ni multimodalidad.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion; como cualquier modelo generativo de 30B, puede producir contenido plausible pero incorrecto, especialmente en contextos muy largos.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento en castellano u otros idiomas distintos del ingles.
- Dependencia de builds especificos: requiere ONNX Runtime y ONNX Runtime GenAI con el operador SandwichNorm y soporte PagedAttention output-gate de la rama tlwu/glimmer; no funciona con versiones estandar sin esos cambios.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base meta-models/Muse-Glimmer-1.5-30B, no disponible en la informacion.
- Calidad de cuantizacion: la KLD de 0,0153 y el Top-1 de 96,3% implican una pequena degradacion frente a BF16; en tareas sensibles a la precision conviene validar con evaluaciones propias.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que el paquete no ha sido ampliamente validado por la comunidad.
- Sin soporte documentado de tool calling ni agentes; si se necesitan, habria que implementarlos externamente.
- Requiere GPU NVIDIA con soporte CUDA SM80 o superior; no hay ruta de despliegue en CPU documentada.

## Enlaces

- Hugging Face: https://huggingface.co/tlwu/Muse-Glimmer-1.5-30B-ONNX
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- ONNX Runtime GenAI: https://github.com/microsoft/onnxruntime-genai
- Paquete int4_gptq_kv8: https://huggingface.co/tlwu/Muse-Glimmer-1.5-30B-ONNX/tree/main/int4_gptq_kv8
