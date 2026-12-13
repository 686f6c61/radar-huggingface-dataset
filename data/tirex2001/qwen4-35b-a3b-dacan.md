# tirex2001/Qwen4-35B-A3B-DACAN

## Resumen

Qwen4-35B-A3B-DACAN es una cuantización del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario tirex2001 bajo el nombre comercial "Higgins Face 35B". Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 55.518.096.512 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (top-8 sobre 256 expertos enrutables por capa), pensado para generación de texto conversacional y razonamiento. El paquete no es un GGUF convencional: combina expertos en formato NVFP4 con proyecciones densas, embeddings y la tabla PLE en Q8_0, y requiere un motor con soporte explícito de la arquitectura `qwen4exp`.

La relevancia de esta ficha es doble. Por un lado, documenta un formato de cuantización poco habitual (NVFP4 para expertos, con escala FP32 por matriz, más Q8_0 para el resto) que busca reducir el peso a 44,4 GB manteniendo el contexto nativo declarado de 1.048.576 tokens. Por otro, expone de forma transparente los problemas conocidos del cuantizado: bucles de repetición con decodificación fusionada, colapso en modo thinking cuando se adjuntan herramientas, formato de tool calling roto y filtraciones de caracteres CJK en texto ruso.

El modelo está etiquetado para ruso e inglés, se distribuye en dos shards GGUF que deben cargarse conjuntamente y se publica bajo licencia Apache 2.0, con la salvedad de que los expertos NVFP4 quedan sujetos a la NVIDIA Open Model License. No incluye visión ni MTP en este paquete.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (variante `qwen4exp`), 40 capas, 256 expertos enrutables por capa, top-8 |
| Parámetros totales | 55.518.096.512 |
| Parámetros activos | Aproximadamente 3.000 millones (top-8 sobre 256 expertos) |
| Longitud de contexto | 1.048.576 tokens (metadatos; no medido ni garantizado en VRAM) |
| Tipos de cuantización | NVFP4 (expertos gate/up/down, escala FP32 por matriz), Q8_0 (PLE, proyecciones densas, embeddings, salida), BF16/F16/F32 en tensores sensibles |
| Idiomas soportados | Ruso, inglés (etiquetados); se documentan filtraciones de CJK en ruso |
| Licencia | Apache 2.0 (base y cuantizado); expertos NVFP4 bajo NVIDIA Open Model License |
| Formato de pesos | GGUF en dos shards, más `pack/`, `tokenizer-compat/` y `SHA256SUMS` |
| Tamaño del repositorio | 44,4 GB |
| Tokenizador | `qwen4` (BPE con `ignore_merges`) |
| Modelo base | Qwen/Qwen4-35B-A3B (revisión `849378c8db0d4537b7c6731738147378729d8920`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE con 40 capas y 256 expertos enrutables por capa, de los cuales se activan 8 por token (top-8). El cuantizado conserva esa topología y aplica NVFP4 a las matrices gate/up/down de los expertos, con una escala FP32 independiente para cada una de las 30.720 matrices resultantes (40 capas × 256 expertos × 3 proyecciones). El resto de componentes se guarda en Q8_0: la tabla PLE (160.003.584 filas × 128 valores, 21.760.487.424 bytes), las proyecciones densas, los embeddings y la cabeza de salida. Los tensores sensibles se mantienen en BF16/F16/F32 según un mapa de tipos publicado en `quant-types.json`.

El cuantizado se generó a partir de los pesos BF16 originales, no de un GGUF previo, y según el autor no intervino GPU en el proceso. No se documentan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) ni innovaciones de decodificación propias más allá del motor DACAN. Este motor incluye una ruta de decodificación fusionada (`DACAN_QFUSE`) que el autor desaconseja explícitamente para este cuantizado: con ella, las respuestas degeneran en repeticiones tras unas 500 palabras, mientras que sin ella el rendimiento es igual o superior (115-119 frente a 97-115 tokens/s en su banco de pruebas).

## Capacidades

- Generación de texto conversacional multi-turno en ruso e inglés.
- Razonamiento explícito en modo thinking, con la salvedad de que se degrada cuando se adjuntan herramientas.
- Soporte de tool calling / function calling, aunque con un formato propio defectuoso que requiere recuperación por parser.
- Razonamiento multi-paso y uso de agentes, condicionado a la recuperación de llamadas a herramientas.
- Contexto largo declarado de hasta 1.048.576 tokens, con soporte del motor para residentización parcial en RAM.
- Capacidad multilingüe limitada a ruso e inglés según etiquetado, con problemas documentados de inserción de caracteres CJK en ruso.
- No incluye visión ni MTP en este paquete, pese a que el modelo base pudiera disponer de ellos.

## Casos de uso

- Asistencia conversacional en ruso e inglés: el modelo mantiene diálogos multi-turno con contexto amplio, adecuado para atención al cliente o asistentes internos donde el contexto de la conversación crece y se necesita la ventana de 1M tokens declarada.
- Procesamiento de documentos largos en ruso: resumen y extracción sobre corpus extensos, aprovechando la ventana nativa y la posibilidad de mantener la tabla PLE en memoria del sistema en lugar de VRAM.
- Generación de código con integración de herramientas: siempre que se implemente la recuperación de `tool_calls` en el orquestador, puede emplearse en pipelines que requieran invocar funciones externas, con la advertencia de que el modo thinking más tools colapsa en el 100% de los casos observados por el autor.
- Despliegue en hardware de gama alta de consumo: con dos RTX 2080 Ti de 22 GB se alcanzan 127,6-128,8 tokens/s en decodificación y 3.610-3.871 tokens/s en prefiltrado, lo que permite servir un asistente local para uno o dos usuarios.
- Investigación sobre cuantización NVFP4: el paquete sirve como referencia reproducible de un pipeline de cuantización mixta NVFP4/Q8_0 con escalas por matriz, útil para estudiar el impacto de formatos de baja precisión en modelos MoE.
- Evaluación de robustez lingüística: los fallos documentados (bucles, CJK en ruso, tool calling roto) lo convierten en un banco de pruebas para técnicas de mitigación como el logit-ban de tokens CJK o los adaptadores correctivos publicados por la comunidad.
- Servicio con contexto extremo en una sola GPU: con una tarjeta de 22 GB y `--kv-resident 131072`, el motor arranca y responde a contextos de hasta 1M tokens a costa de 34 GB de RAM fijada y unos 289 segundos de arranque, útil para escenarios por lotes donde la latencia de arranque no es crítica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos numéricos corresponden a mediciones de rendimiento del motor DACAN sobre este cuantizado:

| Escenario | Hardware | Decodificación | Prefiltrado | Notas |
|---|---|---|---|---|
| Un usuario | 2× RTX 2080 Ti 22 GB (sm75) | 127,6-128,8 tok/s | 3.610-3.871 tok/s | CUDA 13, driver 620.70.10 |
| Dos usuarios (`--batch 2`) | 2× RTX 2080 Ti 22 GB | 13-105 tok/s agregados | no disponible | Punto de trabajo: contexto 131.072 |
| 1M × 2 slots vía RAM | 2× RTX 2080 Ti 22 GB | ~100 tok/s por slot | no disponible | 34 GB de RAM fijada, ~289 s de arranque |
| Contexto 128k | 1× GPU 22 GB, `--threads 32` | 82,6 tok/s | no disponible | RSS 38,7 GB |
| Contexto 256k | 1× GPU 22 GB | 77,9 tok/s | no disponible | RSS 42,3 GB |
| Contexto 512k | 1× GPU 22 GB | 83,3 tok/s | no disponible | RSS 45,2 GB |
| Contexto 1M | 1× GPU 22 GB | 78,8 tok/s | no disponible | RSS 50,9 GB |
| Con logit-ban CJK | no especificado | ~24% de penalización en respuestas cortas | no disponible | 30/30 respuestas sin CJK en 30×120 tokens |

## Requisitos de hardware

- VRAM: el paquete pesa 44,4 GB; con dos GPU de 22 GB (44 GB) el autor reporta funcionamiento estable. Con una sola GPU de 22 GB es posible servir contextos de hasta 1M tokens, pero con un RSS de 38,7 a 50,9 GB de memoria del sistema, es decir, descargando parte del modelo a RAM.
- GPU recomendadas: el autor valida 2× RTX 2080 Ti de 22 GB (sm75). Por tamaño, cabría esperar buen comportamiento en A100 80 GB, H100 80 GB o configuraciones multi-GPU de 24 GB o más, aunque no se documentan mediciones en esas tarjetas.
- GPU de consumo: sí, en configuraciones de dos tarjetas de 22 GB o más. Una sola tarjeta de 24 GB no cubre los 44,4 GB del paquete sin descarga a RAM.
- Despliegue: requiere un motor con arquitectura `qwen4exp`, tokenizador `qwen4` (BPE con `ignore_merges`), soporte NVFP4 y escalas de expertos. El autor cita DACAN (`dacan --native <shard 1> ... --serve`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Memoria del sistema: la tabla PLE (21,76 GB en Q8_0) puede residir en RAM del sistema, lo que alivia la presión sobre VRAM.
- Latencia y throughput: ver tabla de benchmarks. El arranque con contexto extremo residente en RAM ronda los 289 segundos.
- Parámetros de motor recomendados por el autor: `reasoning_budget_tokens: 4096` y `repeat_stop_tokens: 64` para mitigar bucles en modo thinking con herramientas; `tool_call_recovery` para reconstruir llamadas a herramientas.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-DACAN (este) | 55,5 B | ~3 B | 1.048.576 (metadatos) | Apache 2.0 + NVIDIA Open Model License (expertos) | GGUF NVFP4/Q8_0, 2 shards | Hugging Face, 134 descargas |
| Qwen/Qwen4-35B-A3B (base) | 55,5 B | ~3 B | no disponible en la información | Apache 2.0 | BF16 safetensors | Hugging Face |
| Russian-Fix-LoRA (adaptador) | no disponible | no disponible | no disponible | no disponible | LoRA | Hugging Face |
| Multilingual-Fix-LoRA (adaptador) | no disponible | no disponible | no disponible | no disponible | LoRA | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar calidad frente a alternativas de la misma categoría. Los adaptadores listados no son modelos independientes, sino correctivos de la base para los problemas de CJK documentados.

## Limitaciones y advertencias

- Bucles de repetición con decodificación fusionada: con `DACAN_QFUSE` activo, las respuestas degeneran en repeticiones tras unas 500 palabras. El autor recomienda desactivarlo.
- Colapso en modo thinking con herramientas: 32 de 32 fallos en 24 horas con thinking más tools, independientemente de la longitud del prompt. Mitigable con presupuesto de razonamiento y tokens de parada por repetición.
- Formato de tool calling roto: el modelo emite construcciones inválidas como `<tool_call>read_file>`, `17=browser_vision({"…"})` o `terminal<command>…`; requiere un parser de recuperación que el autor limita a cinco formas.
- Filtración de caracteres CJK en ruso: la base inserta ideogramas en texto ruso por causa de los pesos. El logit-ban de tokens CJK lo corrige (30/30 respuestas limpias) con una penalización de aproximadamente el 24% de velocidad en respuestas cortas, y solo funciona con un único slot.
- Contexto declarado no verificado: los 1.048.576 tokens son metadatos, no una longitud medida ni garantizada en VRAM.
- Idiomas limitados: solo ruso e inglés etiquetados; el rendimiento en castellano no está documentado.
- Licencia mixta: aunque la base y el cuantizado son Apache 2.0, los expertos NVFP4 están sujetos a la NVIDIA Open Model License, lo que puede condicionar el uso comercial.
- Sin visión ni MTP en este paquete, a diferencia de lo que el modelo base pudiera ofrecer.
- Dependencia de un motor específico: sin soporte de `qwen4exp`, NVFP4 y escalas de expertos, el modelo no es cargable en los runners habituales.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; los fallos de repetición y de formato agravan el riesgo en producción.
- Integridad: es necesario verificar `SHA256SUMS`; la línea de `README.md` corresponde al readme técnico del cuantizador, no a esta tarjeta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tirex2001/Qwen4-35B-A3B-DACAN
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor DACAN: https://github.com/tirex999/DACAN
- Adaptador Russian-Fix-LoRA: https://huggingface.co/0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA
- Adaptador Multilingual-Fix-LoRA: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Mapa de tipos de cuantización: `./quant-types.json` (incluido en el repositorio)
- Sumas de verificación: `./SHA256SUMS` (incluido en el repositorio)
