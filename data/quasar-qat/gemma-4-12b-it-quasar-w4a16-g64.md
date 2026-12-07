# QUASAR-QAT/gemma-4-12B-it-QUASAR-W4A16-G64

## Resumen

Gemma 4 12B-it QUASAR W4A16-G64 es un checkpoint cuantizado a 4 bits del modelo multimodal google/gemma-4-12B-it, producido por QUASAR-QAT mediante entrenamiento consciente de la cuantizacion (quantization-aware training, QAT). A diferencia de una cuantizacion post-entrenamiento, los codigos INT4 provienen directamente del proceso de entrenamiento, lo que reduce la degradacion respecto al modelo BF16 original. El resultado se exporta a formato compressed-tensors estandar para su uso en vLLM sin sobrecoste de inferencia.

El modelo conserva las capacidades del Gemma 4 12B-it base: generacion de texto, razonamiento con modo thinking, codigo, function calling, agenticidad, vision y audio, con una ventana de contexto de 262.144 tokens. La cuantizacion afecta a 328 capas lineales del decodificador (int4 simetrico, group size 64, escalas fp16), mientras el resto de tensores permanece en bf16, resultando en un repositorio de 7,9 GB y 4,25 bits por peso.

Su relevancia practica es doble: por un lado, reduce el coste de memoria frente al modelo BF16 manteniendo alta fidelidad (KL de 0,034 frente al profesor BF16, con 95,5% de acuerdo top-1); por otro, el autor reporta mejores resultados que el checkpoint QAT oficial de Google en los cuatro benchmarks downstream publicados, con menos bits por peso. Esta pensado para despliegue en servidor con vLLM; para entornos locales (llama.cpp, Ollama, LM Studio) existe un gemelo GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (gemma4_unified), capas de atencion completa con K/V compartidas (attention_k_eq_v) |
| Parametros totales | 11.959.730.224 (11,96 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | W4A16: int4 simetrico, group_size 64, escalas fp16; resto en bf16; compressed-tensors pack-quantized |
| Idiomas soportados | en, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), libreria transformers; gemelo GGUF disponible por separado |
| Bits por peso (cuantizado) | 4,25 bpw |
| Capas cuantizadas | 328 lineales del decodificador |
| Tamano del repositorio | 7,9 GB |
| Modelo base | google/gemma-4-12B-it |
| Pipeline | any-to-any (image-text-to-text, audio) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 12B-it, un transformer multimodal de aproximadamente 12.000 millones de parametros con soporte de texto, imagen y audio, razonamiento con modo thinking, function calling y contexto largo de 262.144 tokens. La exportacion cuantizada mantiene exactamente la definicion del modelo base, incluyendo el esquema de atencion con K/V compartidas en las capas de atencion completa. Solo se cuantizan 328 capas lineales del decodificador a int4 simetrico con group size 64 y escalas fp16; el resto de tensores (embeddings, cabezas, proyectores multimodales, etc.) permanece en bf16.

El entrenamiento sigue el metodo QUASAR (arXiv:2608.13966), una QAT sensible a la perdida que mejora la reconstruccion en baja precision durante el entrenamiento y luego exporta a formatos estandar de despliegue. En concreto, el checkpoint se "curo" (healing) contra el profesor BF16 durante aproximadamente 600 millones de tokens: una epoca sobre unas 377.000 prompts auto-destilados del Gemma 4 12B-it BF16 con thinking activado, pesos maestros en fp32 y cuantizacion INT4 group-64. El archivo export_receipt.json permite verificar la exportacion tensor a tensor, y el gemelo GGUF incluye un script de verificacion cruzada entre ambos ficheros.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de 262.144 tokens.
- Razonamiento explicito en modo thinking (etiquetas think).
- Generacion y comprension de codigo.
- Function calling y tool calling, orientado a flujos agenticos.
- Razonamiento multi-paso y uso de agentes.
- Capacidades multimodales: vision (image-text-to-text) y audio segun los tags del modelo base.
- Multilingue (etiqueta multilingual; el modelo base declara soporte multilingue).
- Capacidad any-to-any declarada en el pipeline tag.
- Compatible con clientes OpenAI a traves de vLLM (endpoints_compatible).

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con historial extenso gracias a los 262.144 tokens de contexto, desplegado en vLLM con API compatible con OpenAI para integrarse en el backend existente.
- Asistentes agenticos con herramientas: el soporte de function calling y razonamiento multi-paso permite construir agentes que consulten APIs, bases de datos o sistemas internos y encadenen varias llamadas antes de responder.
- Generacion de codigo en produccion: integracion en pipelines de CI/CD o asistentes de IDE mediante el endpoint de vLLM, aprovechando el modo thinking para tareas de depuracion y refactorizacion complejas.
- Analisis de documentos largos: resumen, extraccion y preguntas sobre contratos, informes o expedientes que superan ampliamente el contexto de modelos de 8K-32K, con una sola pasada.
- Procesamiento de imagenes y audio en servidor: al conservar los proyectores multimodales en bf16, el checkpoint mantiene las rutas de vision y audio del modelo base; para vision en local el autor recomienda el gemelo GGUF con su proyector.
- Razonamiento asistido en investigacion: tareas de matematicas, logica y analisis que se benefician del modo thinking y de un contexto largo para incorporar material de referencia.
- Despliegue con restricciones de memoria: al ocupar 7,9 GB en pesos, permite servir un modelo de 12B en GPUs de 24 GB o en configuraciones multi-GPU mas ajustadas que la version BF16, manteniendo una fidelidad alta respecto al original.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. La comparacion se realiza contra el checkpoint QAT oficial de Google (google/gemma-4-12B-it-qat-w4a16-ct), con el mismo harness y backend.

| Metrica | QUASAR (g64) | Google QAT (g32) |
|---|---:|---:|
| KL a BF16 (menor es mejor) | 0,034 | 0,044 |
| Acuerdo top-1 | 95,5% | 94,8% |
| Bits por peso cuantizado | 4,25 | 4,5 |
| MMLU | 70,4 | 67,8 |
| IFEval | 87,6 | 87,3 |
| ARC-Challenge | 51,3 | 50,1 |
| AGIEval | 24,2 | 22,6 |
| Media de los cuatro benchmarks | 58,4 | 57,0 |

La evaluacion KL se hizo con teacher forcing contra google/gemma-4-12B-it sobre 512 prompts de chat reservados, con thinking activado. La mejora en MMLU es de +2,6 puntos (IC 95% [+2,0, +3,2], bootstrap emparejado sobre 14.042 preguntas). El gemelo GGUF reporta de forma independiente 0,048 de KL frente a 0,069 del Q4_0 QAT de Google en llama.cpp (30% menor). No se han publicado en la informacion disponible resultados de HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 7,9 GB; con cache KV para contexto largo la huella crece de forma significativa. Para 262K tokens de contexto se recomienda planificar varias decenas de GB adicionales o limitar la longitud de contexto segun el caso de uso.
- GPU recomendadas: A100 40/80 GB y H100 para contexto completo y mayor throughput; L40S o RTX 6000 Ada como alternativas de 48 GB; RTX 4090 (24 GB) suficiente para los pesos y contextos moderados.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y GPUs de 24 GB o mas con contexto limitado; en 16 GB el margen es muy ajustado por la cache KV.
- Despliegue: vLLM (probado en versiones 0.28.0 y 0.29.0 con --dtype float16 y --limit-mm-per-prompt '{"image":0}'); para llama.cpp, Ollama o LM Studio usar el gemelo GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Fidelidad / rendimiento |
|---|---|---|---|---|---|
| QUASAR gemma-4-12B-it W4A16-G64 | 11,96 B | 262.144 | W4A16, 4,25 bpw | apache-2.0 | KL 0,034; media 58,4 en 4 benchmarks |
| Google gemma-4-12B-it QAT W4A16 | 11,96 B (base) | 262.144 (base) | W4A16, 4,5 bpw | apache-2.0 | KL 0,044; media 57,0 |
| QUASAR gemma-4-12B-it Q4_0 GGUF | 11,96 B | 262.144 | GGUF Q4_0 | apache-2.0 | KL 0,048 en llama.cpp |
| google/gemma-4-12B-it (BF16) | 11,96 B | 262.144 | bf16 | apache-2.0 | Referencia de fidelidad |

## Limitaciones y advertencias

- La cuantizacion introduce degradacion respecto al BF16: 0,034 de KL y 95,5% de acuerdo top-1, lo que implica un 4,5% de discrepancias en la distribucion de salida.
- Los benchmarks publicados son los del autor; conviene replicarlos en el propio harness antes de decisiones de produccion.
- En vLLM el autor limita las entradas de imagen a cero en el comando de ejemplo; la ruta de vision se cubre con el gemelo GGUF y su proyector, no con este checkpoint en vLLM.
- El soporte de audio y vision no esta validado de forma independiente en la informacion disponible.
- Riesgo de alucinacion inherente al modelo base; el modo thinking no elimina este riesgo y puede aumentar la latencia.
- El idioma principal declarado es ingles con soporte multilingue; el rendimiento en castellano no esta documentado.
- Licencia apache-2.0 segun la model card, con enlace a la licencia del modelo base de Google; verificar los terminos de uso de Gemma 4 antes de un despliegue comercial.
- El contexto de 262K encarece la cache KV; en GPUs de consumo hay que limitar la longitud efectiva.
- Requiere versiones recientes de vLLM (0.28.0 o 0.29.0) y --dtype float16 para preservar las escalas fp16 almacenadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/QUASAR-QAT/gemma-4-12B-it-QUASAR-W4A16-G64
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- QAT oficial de Google: https://huggingface.co/google/gemma-4-12B-it-qat-w4a16-ct
- Gemelo GGUF: https://huggingface.co/QUASAR-QAT/gemma-4-12B-it-QUASAR-Q4_0-GGUF
- GGUF Q4_0 QAT de Google: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-gguf/blob/main/gemma-4-12b-it-qat-q4_0.gguf
- Gemma 4 E4B QUASAR (GGUF): https://huggingface.co/QUASAR-QAT/gemma-4-E4B-it-QUASAR-Q4_0-GGUF
- Gemma 4 E4B QUASAR (W4A16): https://huggingface.co/QUASAR-QAT/gemma-4-E4B-it-QUASAR-W4A16-G64
- Coleccion QUASAR 4-bit QAT: https://huggingface.co/collections/QUASAR-QAT/quasar-native-4-bit-gemma-4-6aa3561770e6e4001271bf1e
- Paper QUASAR: https://arxiv.org/abs/2608.13966
- Pagina del proyecto: https://quasar-qat.github.io/
- Codigo: https://github.com/vincentcounathe/quasar-qat
- Organizacion: https://huggingface.co/QUASAR-QAT
- Evaluacion detallada: https://huggingface.co/QUASAR-QAT/gemma-4-12B-it-QUASAR-W4A16-G64/blob/main/EVAL.md
- Recibo de exportacion: https://huggingface.co/QUASAR-QAT/gemma-4-12B-it-QUASAR-W4A16-G64/blob/main/export_receipt.json
