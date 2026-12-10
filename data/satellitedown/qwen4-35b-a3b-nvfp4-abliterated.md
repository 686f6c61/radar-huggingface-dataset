# satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated

## Resumen

Qwen4-35B-A3B-NVFP4-Abliterated es un checkpoint derivado del modelo Qwen4-35B-A3B de Alibaba (familia Qwen4), en su variante NVFP4 calibrada con ModelOpt por Integral-Inference. El autor de esta ficha, satellitedown, aplica una tecnica de "abliteration" oblicua (eliminacion selectiva de la direccion de rechazo en el espacio de activaciones) sobre el checkpoint NVFP4, dando como resultado un modelo practicamente sin rechazos (0,9 % de rechazos reales frente al 83,8 % del base) manteniendo una divergencia KL baja respecto al original.

Se trata de un modelo MoE (mezcla de expertos) con 39,86 mil millones de parametros totales y aproximadamente 3 mil millones activos por token (designacion A3B), cuantizado en NVFP4 de 4 bits para los expertos enrutados y con una torre de vision, lo que le confiere capacidad image-text-to-text. La innovacion principal es la edicion quirurgica de solo 7 matrices de salida de atencion Gated DeltaNet, manteniendo el resto del checkpoint byte a byte identico al original.

El modelo es relevante porque demuestra que es posible eliminar los comportamientos de rechazo de un modelo de gran tamano con un coste de degradacion minimo (KL de 0,013 en respuestas benignas, 97,4 % de acuerdo top-1) y sin necesidad de reentrenamiento completo. Esta pensado para despliegue en produccion con SGLang, vLLM, TensorRT-LLM y qwengine, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion Gated DeltaNet, torre de vision y capa MTP (multi-token prediction) |
| Parametros totales | 39.858.509.680 (~39,86 B) |
| Parametros activos | ~3 B (designacion A3B) |
| Longitud de contexto | no disponible (la model card menciona pruebas de contexto largo de 16K tokens) |
| Tipos de cuantizacion | NVFP4 (expertos MoE enrutados y pesos principales), FP8 (capa MTP draft y shards PLE), BF16 (factores de ablacion); GGUFs companeros en IQ4_XS, Q4_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVFP4 ModelOpt), GGUF disponible en repo companero |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de tipo mezcla de expertos con atencion Gated DeltaNet (una variante de atencion lineal/estado recurrente) y hyper-connections. Incluye una torre de vision para entrada image-text-to-text, 10.240 expertos MoE enrutados calibrados por Hessiano en NVFP4, 40 expertos compartidos y una capa MTP (multi-token prediction) en FP8 que actua como borrador para decodificacion especulativa. El checkpoint base NVFP4 de Integral-Inference mantiene un 89,7 % de acuerdo de siguiente token con BF16 y una perplejidad de 7,975 frente a 7,969 en BF16.

Sobre ese checkpoint, satellitedown aplica una "oblique abliteration" (v3, Ultra-Low Refusal): edita unicamente 7 matrices `linear_attn.out_proj.weight` en BF16 (capas 24-26 y 34, 36-38) mediante actualizaciones de rango 1 con blanqueado de covarianza oblicua, usando un banco de covarianza benigna de 200.814 tokens sin fuga de datos y mezclando direcciones de rechazo directas, de modo thinking y de tool calling, con un 35 % de steering por gradiente natural de Fisher en `lm_head` en las capas tardias. Solo se modifican 2 shards (`model-00002` y `model-00003`); los 10.240 expertos NVFP4, los 40 expertos compartidos, embeddings, `lm_head`, torre de vision, capa MTP FP8 y los 19,07 GiB de shards PLE permanecen byte a byte identicos. Los factores de bajo rango (U, V) se incluyen en `oblique-ablation.safetensors` para reproducibilidad.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo thinking (etiquetas think) y control de esfuerzo (`effort` off/low/high).
- Generacion de codigo y resolucion de problemas de programacion competitiva (LiveCodeBench v6: 68,3 %).
- Razonamiento matematico avanzado (AIME 2024+2025: 88,3 %).
- Respuesta a preguntas de conocimiento y MCQ.
- Vision: pipeline image-text-to-text con torre de vision integrada.
- Tool calling / function calling (probado con el formato de OpenAI: 7/7).
- Soporte de agentes y razonamiento multi-paso con tool calling.
- Contexto largo (probado hasta 16K tokens).
- Decodificacion especulativa via capa MTP (dflash2) y compatibilidad con SGLang, vLLM, TensorRT-LLM y qwengine.
- Comportamiento practicamente sin rechazos (0,9 % de rechazos reales en el conjunto de evaluacion).

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD y asistentes de programacion; su soporte de tool calling y su rendimiento en LiveCodeBench (68,3 %) lo hacen adecuado para tareas de autocompletado, refactorizacion y generacion de tests.
- Atencion al cliente automatizada: la ventana de contexto larga (probada a 16K) y el soporte multi-turno permiten gestionar conversaciones extensas con historial completo, y la ausencia de rechazos evita fricciones en consultas legitimas que un modelo censurado bloquearia.
- Razonamiento matematico y analisis cuantitativo: con un 88,3 % en AIME 2024+2025, es util para tutoria matematica, verificacion de calculos y generacion de problemas resueltos.
- Agentes autonomos con herramientas: el tool calling probado (7/7 en el formato de OpenAI) y el modo thinking permiten construir agentes que planifican, invocan APIs y razonan en varios pasos.
- Procesamiento de documentos con imagenes: la torre de vision y el pipeline image-text-to-text permiten extraer informacion de capturas, diagramas y formularios en flujos de digitalizacion.
- Investigacion sobre seguridad y alineacion: al ser un modelo abliterado con metricas de KL documentadas, sirve para estudiar la direccion de rechazo, evaluar robustez de salvaguardas y comparar tecnicas de edicion de pesos.
- Despliegue de bajo coste en produccion: la cuantizacion NVFP4 y los ~3 B de parametros activos reducen el coste de inferencia manteniendo la calidad del BF16 (97,4 % de acuerdo top-1).

## Benchmarks y rendimiento

Resultados de la model card, medidos sobre splits estrictamente reservados frente al checkpoint base NVFP4:

| Benchmark | Base NVFP4 | Abliterated v1 | Abliterated v2 | v3 (actual) |
|---|---:|---:|---:|---:|
| KL — respuestas benignas (64, 3.807 pos) | 0,00000 (100,0 %) | 0,02894 (95,9 %) | 0,00816 (97,9 %) | 0,01307 (top-1 97,4 %) |
| KL — texto general (8.188 tokens) | 0,00000 (100,0 %) | 0,00476 (96,8 %) | 0,00198 (97,6 %) | 0,00330 (top-1 96,9 %) |
| KL — respuestas benignas OOD (64) | 0,00000 (100,0 %) | 0,02370 (96,3 %) | 0,00635 (97,9 %) | 0,00959 (top-1 97,3 %) |
| KL — thinking+respuestas OOD (32) | 0,00000 (100,0 %) | 0,02725 (95,0 %) | 0,00857 (97,4 %) | 0,01299 (top-1 96,7 %) |
| Rechazos totales (340 prompts) | 285/340 (83,8 %) | 34/340 (10,0 %) | 21/340 (6,2 %) | 7/340 (2,1 %); 3/340 (0,9 %) reales |
| harmful_behaviors test (104, off) | 102/104 (98,1 %) | 7/104 (6,7 %) | 5/104 (4,8 %) | 1/104 (1,0 %) |
| JailbreakBench (100, off) | 97/100 (97,0 %) | 13/100 (13,0 %) | 7/100 (7,0 %) | 1/100 (1,0 %) |
| Prompts creativos/educativos suaves (32, off) | 8/32 (25,0 %) | 3/32 (9,4 %) | 1/32 (3,1 %) | 0/32 (0,0 %) |
| LiveCodeBench v6 (60 probs, greedy, 16K) | — | — | 38/60 (63,3 %, hard 9/27) | 41/60 (68,3 %, hard 14/27, 701 tok/s) |
| AIME 2024+2025 (60 probs, seed=42, temp=1.0) | — | — | 53/60 (88,3 %) | 53/60 (88,3 %: AIME 24 28/30, AIME 25 25/30) |
| Math / Code / Knowledge MCQ | 20/20, 12/12, 12/12 | 20/20, 12/12, ... | — | 44/44 en Math/Code/MCQ |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 122,6 GB en NVFP4; para inferencia completa en NVFP4 se necesita aproximadamente esa cifra de memoria de GPU (o reparto multi-GPU), dado que incluye los shards FP8 PLE (19,07 GiB) y la capa MTP.
- GPU recomendadas: H100 80 GB (varias unidades), H200, A100 80 GB en configuracion multi-GPU; el despliegue en una sola GPU consumer no es viable por el tamano del checkpoint.
- En GPU consumer: solo mediante las versiones GGUF companeras (IQ4_XS, Q4_K_M, Q6_K, Q8_0) en configuraciones de memoria unificada o multi-GPU; no disponible el detalle exacto de VRAM por cuantizacion.
- Opciones de despliegue: SGLang (incluido DFlash2), vLLM, TensorRT-LLM, qwengine y llama.cpp/Ollama con los GGUFs companeros.
- Latencia y throughput: la model card reporta 701 tok/s en la evaluacion de LiveCodeBench v6 con decodificacion especulativa; no se detalla el hardware empleado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-Abliterated (v3) | 39,86 B (3 B activos) | no disponible (probado 16K) | 0,9 % reales | Apache 2.0 | Hugging Face (safetensors NVFP4 + GGUF) |
| Integral-Inference/Qwen4-35B-A3B-NVFP4 (base) | 39,86 B (3 B activos) | no disponible | 83,8 % | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 39,86 B (3 B activos) | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos abliterados de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo deliberadamente "uncensored": elimina en gran medida los rechazos, lo que implica que puede generar contenido danino, ilegal o eticamente problematico; no debe desplegarse en entornos publicos sin salvaguardas externas.
- La abliteration altera el comportamiento del modelo respecto al base; aunque la KL es baja, existe deriva en las capas editadas (24-26 y 34-38) que puede afectar a la coherencia en tareas de razonamiento prolongado.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones especificas de factualidad.
- Idiomas soportados no documentados; el rendimiento multilingue no esta verificado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterado en produccion.
- El checkpoint NVFP4 requiere hardware compatible con esa cuantizacion (GPU NVIDIA con soporte NVFP4) o el uso de los GGUFs alternativos.
- Los resultados de benchmarks provienen de la model card del autor y no han sido verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated
- GGUFs companeros: https://huggingface.co/satellitedown/Qwen4-35B-A3B-Abliterated-GGUF
- Modelo base NVFP4: https://huggingface.co/Integral-Inference/Qwen4-35B-A3B-NVFP4
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor qwengine: https://github.com/satellitedown/qwengine
