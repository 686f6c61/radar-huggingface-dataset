# prithivMLmods/Uni-Merge-Qwen3.5-4B-General-10in1-GGUF

## Resumen

Uni-Merge-Qwen3.5-4B-General-10in1 es un checkpoint multimodal unificado de 4 000 millones de parámetros en `bfloat16` desarrollado por InclusionAI, construido sobre Qwen/Qwen3.5-4B. Su particularidad es que fusiona diez especialistas abiertos (cinco LLM y cinco MLLM) mediante CADS-Flow, un método de merging sin entrenamiento adicional y sin coste extra en inferencia, cubriendo dominios como codigo 3D, matematicas, razonamiento, salida estructurada, uso de herramientas, OCR y extraccion de documentos, GUI grounding y razonamiento espacial.

La version publicada por prithivMLmods redistribuye el modelo en formato GGUF con calibracion por matriz de importancia (`imatrix`), pensada para `llama.cpp`, Ollama y LM Studio, e incluye el codificador visual en un archivo aparte (`mmproj-F16.gguf`). El modelo base declara una retencion del 113,73 % en el conjunto Common-8 y una absorcion global del 95,47 % de las capacidades de los especialistas fusionados, lo que lo convierte en una opcion compacta para despliegues multimodales en hardware de consumo.

Es relevante ahora porque demuestra que el merging estructurado puede consolidar diez capacidades especializadas en un unico modelo de 4B sin reentrenamiento, algo especialmente util cuando se quiere un unico checkpoint multiuso en lugar de orquestar varios modelos especializados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLM + codificador visual), con soporte de multi-token prediction (MTP) |
| Parametros totales | 4 326 350 848 (4,33 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 20 480 tokens (valor indicado para `--max-model-len` en vLLM) |
| Tipos de cuantizacion | GGUF: Q8_0, Q4_K_M; BF16 completo; `mmproj-F16.gguf` para el codificador visual |
| Idiomas soportados | Ingles (etiqueta `language: en`); el modelo declara tags multilingues pero no se detallan idiomas adicionales |
| Licencia | `other` (restricciones comerciales/de ingresos por `llamaindex/OCRia-1`, Modified AI Pubs OpenRAIL-M; base y resto de especialistas Apache 2.0) |
| Formato de pesos | Safetensors (BF16 para Transformers/vLLM) y GGUF (llama.cpp/Ollama/LM Studio) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y aplica CADS-Flow, una tecnica de fusion de modelos sin entrenamiento (training-free) que combina diez especialistas abiertos: cinco LLM y cinco MLLM. Segun la model card, la fusion no introduce sobrecoste en inferencia y preserva las capacidades de los especialistas originales con una absorcion global del 95,47 % (94,92 % en LLM y 96,03 % en MLLM). El checkpoint resultante es multimodal (image-text-to-text) e incorpora un codificador visual separado en el empaquetado GGUF.

El modelo incluye soporte de multi-token prediction (MTP) con repaquetado, lo que habilita decodificacion especulativa. La cuantizacion GGUF se ha realizado con calibracion mediante matriz de importancia (`imatrix`), orientada a preservar calidad en cuantizaciones bajas. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO sobre el modelo fusionado.

## Capacidades

- Generacion de texto y razonamiento general, con mejora declarada en BBH (48,89 a 67,41) y MMLU (56,98 a 80,35).
- Matematicas y resolucion de problemas: GSM8K (75,36 a 94,24) y MATH-500 a 16K (50,40 a 80,40).
- Codigo: LiveCodeBench (28,00 a 33,71) y capacidad de codigo 3D.
- Vision y multimodalidad: MMMU (40,44 a 60,67), MMBench-EN (87,50 a 90,20), MMStar (65,87 a 68,07) y HallusionBench (66,14 a 74,03).
- OCR y parsing de documentos: olmOCR-Bench (44,51 a 48,87) y HR-Bench-4K (72,62 a 74,25).
- GUI grounding y razonamiento espacial: ZoomBench (46,56 a 52,96) y vstar (79,58 a 81,68).
- Salida estructurada y SQL, segun los tags del modelo.
- Tool calling y uso de herramientas, segun los tags del modelo.
- Razonamiento multi-paso y soporte de agentes (tags `reasoning`, `embodied-ai`).
- Dominios especializados: medico/sanitario (Jev-Decisions 56,00 a 70,80), comercio electronico y traduccion.
- Capacidad de decodificacion especulativa via MTP.

## Casos de uso

- Parsing de documentos y OCR en produccion: el modelo puede extraer texto y estructura de documentos e imagenes, con rendimiento medido en olmOCR-Bench y HR-Bench-4K; adecuado para pipelines de digitalizacion y extraccion de datos.
- Automatizacion de tareas GUI: con capacidades de GUI grounding y razonamiento espacial (ZoomBench, vstar), puede interpretar capturas de pantalla y localizar elementos de interfaz para agentes de automatizacion.
- Asistente multimodal de atencion al cliente: al combinar vision y texto con 20 480 tokens de contexto, puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas, facturas, productos).
- Generacion y revision de codigo: soporta codigo y tool calling, integrable en pipelines de CI/CD para sugerencias, revisiones o generacion de scripts con salida estructurada.
- Razonamiento matematico y tutorizacion: con GSM8K al 94,24 y MATH-500 al 80,40, resulta util en aplicaciones educativas o de resolucion asistida de problemas.
- Clasificacion y decision en ambito sanitario: el tag `medical`/`healthcare` y los resultados en Jev-Decisions (70,80) permiten prototipos de apoyo a decisiones, siempre con supervision humana.
- Traduccion y comercio electronico: los tags `translation` y `ecommerce` indican uso en catalogos multilingues y fichas de producto, aunque el idioma declarado es solo ingles.
- Despliegue edge con cuantizacion: las builds Q4_K_M (2,77 GiB) y Q8_0 (4,30 GiB) permiten ejecucion local en equipos de consumo con llama.cpp u Ollama.

## Benchmarks y rendimiento

| Benchmark | Base Qwen3.5-4B | Uni-Merge 10in1 | Variacion |
|---|---|---|---|
| MMMU | 40,44 | 60,67 | +20,23 |
| BBH | 48,89 | 67,41 | +18,52 |
| HallusionBench | 66,14 | 74,03 | +7,89 |
| C-Eval | 69,69 | 74,52 | +4,83 |
| ARC-Challenge | 90,78 | 93,69 | +2,91 |
| MMBench-EN | 87,50 | 90,20 | +2,70 |
| MMStar | 65,87 | 68,07 | +2,20 |
| MATH-500 16K | 50,40 | 80,40 | +30,00 |
| MMLU | 56,98 | 80,35 | +23,37 |
| GSM8K | 75,36 | 94,24 | +18,88 |
| Jev-Decisions | 56,00 | 70,80 | +14,80 |
| ZoomBench | 46,56 | 52,96 | +6,40 |
| LiveCodeBench | 28,00 | 33,71 | +5,71 |
| olmOCR-Bench | 44,51 | 48,87 | +4,36 |
| vstar | 79,58 | 81,68 | +2,10 |
| HR-Bench-4K | 72,62 | 74,25 | +1,63 |

Los datos provienen de la model card del modelo base y no se han verificado de forma independiente. No se han publicado resultados de benchmarks para las cuantizaciones GGUF especificas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 2,77 GiB de pesos; Q8_0 ocupa 4,30 GiB; el codificador visual `mmproj-F16.gguf` anade 641,3 MiB. Con contexto de 20 480 tokens hay que sumar la cache KV, por lo que se recomienda al menos 8-12 GB de VRAM para Q4_K_M y 12-16 GB para Q8_0 en uso multimodal.
- GPU recomendadas: cualquier GPU con 8 GB o mas para Q4_K_M; RTX 3060/4060/4070/4090, A10, L4, A100 o H100 para BF16 y vLLM.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores con cuantizacion Q4_K_M; Q8_0 requiere 12 GB o mas.
- Opciones de despliegue: `llama.cpp` (`llama-cli`), Ollama, LM Studio, Transformers y vLLM (con `--max-model-len 20480`).
- Latencia y throughput: no disponibles en la informacion proporcionada. El soporte de MTP y decodificacion especulativa puede reducir la latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Uni-Merge-Qwen3.5-4B-General-10in1 | 4,33 B | 20 480 | other (restricciones OpenRAIL-M) | Fusion multimodal de 10 especialistas, GGUF + BF16 |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible | Apache 2.0 | Modelo base sin fusion; rendimiento inferior en los benchmarks listados |
| Especialistas individuales fusionados (5 LLM + 5 MLLM) | variable | variable | Apache 2.0 en su mayoria (ZoomGain-4B sin licencia explicita) | Requieren orquestacion de varios modelos; el merge los unifica en uno |

No se dispone de comparativas con otros modelos de 4B de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia `other`: las restricciones comerciales y de ingresos derivadas de `llamaindex/OCRia-1` (Modified AI Pubs OpenRAIL-M) condicionan el uso comercial del modelo fusionado. Ademas, `ZoomGain-4B` carece de licencia upstream explicita.
- Idioma: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta documentado pese a los tags multilingues.
- Riesgo de alucinacion: como todo modelo de 4B, puede generar contenido incorrecto, especialmente en dominios medicos o de razonamiento complejo; los resultados de benchmarks no garantizan fiabilidad en produccion.
- Los benchmarks provienen de la model card del autor y no han sido verificados de forma independiente.
- El modelo es resultado de un merge sin reentrenamiento: puede heredar sesgos y limitaciones de los diez especialistas originales.
- Las cuantizaciones GGUF (Q4_K_M, Q8_0) pueden degradar el rendimiento respecto al BF16; no hay evaluaciones publicadas de las versiones cuantizadas.
- El repo ocupa 60,5 GB en total por incluir multiples artefactos; conviene seleccionar solo el archivo GGUF y el `mmproj` necesarios.
- Uso en ambito sanitario o de decisiones (Jev-Decisions) requiere supervision humana y no debe emplearse como unico criterio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/Uni-Merge-Qwen3.5-4B-General-10in1-GGUF
- Modelo base: inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1 (referenciado como `base_model` en el Hub)
- Paper: arXiv:2612.38977 (citado en la model card)
- Repositorio de cuantizaciones relacionadas enlazadas en la model card: https://huggingface.co/prithivMLmods/MiniCPM-o-5_5-GGUF (referencia cruzada presente en el README)
