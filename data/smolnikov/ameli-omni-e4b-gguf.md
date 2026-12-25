# smolnikov/Ameli-Omni-E4B-GGUF

## Resumen

Ameli-Omni-E4B v1.0 (GGUF) es un modelo multimodal y bilingüe (ruso/inglés) de tipo asistente con soporte de tool calling, ajustado por Smolnikov Research sobre la base nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 (licencia OpenMDW-1.1). El modelo cubre tres modalidades —texto, visión y audio— y está empaquetado en formato GGUF para su uso con llama.cpp, con cuantizaciones Q4_K_M y Q8_0 calibradas con imatrix. La variante publicada pesa 7.518.069.290 parámetros totales según los metadatos del Hub, con un repositorio de 14,9 GB que incluye los proyectores multimodales y los informes de evaluación.

El ajuste se centró en tres ejes: seguridad en el uso de herramientas (sin invocaciones espurias), precisión en la selección de funciones (tool selection) y agente multi-paso, además de un blend de datos ruso/inglés con corpus de seguridad, terminal y conversacionales. El autor lo marca con el estado [SHIP], indicando que supera su criterio interno de 70/80 en Agent80 tanto en Q4_K_M (71/80, 88,8 %) como en Q8_0 (72/80, 90,0 %), con 20/20 en no_tool_safety y 25/25 en tool_select en Q4_K_M.

Es relevante ahora porque demuestra que un modelo compacto (≈7,5B en total, con un coste de inferencia cercano al de un modelo de entorno a 4B activos) puede obtener métricas competitivas en BFCL v3, HumanEval+ y matemáticas, mientras ofrece visión y audio vía proyectores separados, todo ejecutable en llama.cpp con cuantizaciones de 5,33 GB y 8,00 GB. Para desarrolladores que trabajan con ruso o con despliegues on-premise de agentes con herramientas y entrada multimodal, cubre un hueco que pocos modelos abiertos de este tamaño ofrecen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con torres congeladas de visión y audio y proyectores multimodales (mmproj); arquitectura base derivada de Nemotron-3.5-Bolt-E4B |
| Parametros totales | 7.518.069.290 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.638 tokens en las evaluaciones publicadas con llama-server; capacidad máxima de ventana no disponible |
| Tipos de cuantizacion | Q4_K_M (5.331.589.728 bytes), Q8_0 (8.003.731.840 bytes); proyectores mmproj-Q8_0 (559.874.400 bytes) y mmproj-BF16 (991.551.840 bytes). Q4_0 omitida intencionadamente (modelos Gemma-4 PLE) |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | OpenMDW-1.1 (declarada como "other" en la tarjeta) |
| Formato de pesos | GGUF (llama.cpp), con ficheros safetensors BF16 usados en el merge de entrenamiento; checksums SHA-256 en sha256sums.txt |

## Arquitectura y entrenamiento

La arquitectura parte de nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 con las torres vision_tower, audio_tower, embed_vision y embed_audio mantenidas congeladas y preservadas bit a bit mediante un merge en streaming de safetensors BF16. Solo se ajustaron 258 módulos LoRA bajo language_model.layers.*. La multimodalidad se gestiona mediante dos proyectores independientes (mmproj-Q8_0 y mmproj-BF16), lo que permite acoplar o retirar visión y audio sin tocar el backbone de texto.

El entrenamiento se estructuró en dos fases. La Stage 1 fue un SFT en una única pasada limpia en una L4, con 136/136 pasos (1 época), 4.993 ejemplos de entrenamiento y 158 de evaluación con longitud máxima de 6.100 tokens, LoRA de rango 32 con alpha 32 en BF16 (rsLoRA), lr 9e-5, empaquetado BFD y adamw_8bit, con un pico de VRAM de 18,04 GB. La mezcla de datos combinó sft_v6, sft_v71, Nemotron-SFT-Safety-v2, Nemotron-RL-Safety-v1 con muestras seleccionadas, oasst2_ru y Nemotron-Terminal-Corpus, con sandbox_multiplier=1 (sin duplicación sintética), y la eval_loss bajó de 0,7423 a 0,6741 (precisión media por token de 0,8103 a 0,8259).

La Stage 2 aplicó RL con dos configuraciones sucesivas: primero 28 pasos de GDPO + LUSPO + top_entropy_quantile=0,2 (lr 3,0e-6, beta 0,02, num_generations 6) sobre 1.370 prompts verificables, incluidos 100 de or-bench-hard-1k (kl=0,0005); después 36 pasos de SAPO + GDPO con top_entropy_quantile=0,2 y RL sensible a la longitud (loss_type=sapo, sapo=(1,0, 1,05), agregación multiobjetivo normalize_then_sum, lr 5,0e-6, beta 0,015, max_prompt_length 5120, max_completion_length 768), con pico de VRAM de 20,89 GB, clipped_ratio=0,0 en los pasos finales y kl=0,00076.

## Capacidades

- Generación de texto conversacional multi-turno, con foco en ruso e inglés.
- Razonamiento matemático: 89,99 % en GSM8K, 74,80 % en MATH-500 y 70,40 % en MGSM (ru).
- Generación de código: 82,90 % de pass@1 en HumanEval y 76,80 % en HumanEval+; 69,30 % en MBPP y 59,00 % en MBPP+.
- Tool calling y function calling: soporte evaluado en BFCL v3 Non-Live (81,68 % macro AST, 83,31 % micro AST), con 25/25 en tool_select en Q4_K_M.
- Seguridad en agentes: 20/20 en no_tool_safety, es decir, capacidad de no invocar herramientas cuando no corresponde.
- Comportamiento orientado a agentes y razonamiento multi-paso (entrenamiento con RL verificable y corpus de terminal).
- Visión: manejo de entradas image-text-to-text (pipeline image-text-to-text), con 5/5 en la batería Vision tanto en mmproj-Q8_0 como en mmproj-BF16.
- Audio: modalidad audio descrita en la tarjeta y etiquetas (audio, multimodal); las métricas publicadas cubren texto y visión, no audio.
- Cumplimiento de instrucciones evaluado: IFEval 71,53 % (prompt strict) y 75,42 % (inst strict); IFBench 31,00 % y 32,27 %.
- Higiene de salida: 1,0 / 1,0 / 1,0 / 1,0 en las métricas declaradas por el autor.

## Casos de uso

- Asistencia al cliente bilingüe (ruso/inglés): el modelo mantiene conversaciones multi-turno y, con tool calling, puede consultar sistemas de pedidos o CRM; sus 25/25 en tool_select y 20/20 en no_tool_safety reducen invocaciones espurias en producción.
- Agentes con ejecución de comandos y terminal: la mezcla de entrenamiento incluye Nemotron-Terminal-Corpus y el modelo obtiene sandbox_exec 15/20 en Q8_0, lo que lo hace adecuado para asistentes de operaciones sobre contenedores o shells controladas.
- Generación de código asistida en pipelines de CI: HumanEval+ 76,80 % pass@1 permite integrar el modelo como revisor o generador de pruebas y parches en flujos automatizados con salida en formato GGUF y latencia baja.
- Resolución de problemas matemáticos sobre texto en ruso: MGSM (ru) 70,40 % y GSM8K 89,99 % lo hacen útil en tutores o herramientas de cálculo paso a paso en contextos educativos bilingües.
- Procesamiento de capturas y documentos con entrada visual: mediante mmproj-Q8_0 o mmproj-BF16, el modelo acepta image-text-to-text con 5/5 en la batería de visión del autor, aplicable a extracción y resumen de documentación en pantalla.
- Atención de voz o audio en entornos on-premise: la modalidad audio y la licencia abierta OpenMDW-1.1 permiten desplegar transcripción y respuesta en instalaciones locales con llama-server.
- Clasificación o enriquecimiento de texto con seguimiento estricto de instrucciones: IFEval 75,42 % en inst strict habilita tareas de extracción estructurada y cualificación de leads con plantillas fijas.
- Prototipado de asistentes multilingües de bajo coste: el fichero Q4_K_M (5,33 GB) permite ejecutar el modelo en un portátil con GPU de consumo o en CPU con llama.cpp, acelerando la validación antes de pasar a un modelo mayor.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente; valores tal cual figuran en la tarjeta):

| Benchmark | Métrica | Valor |
|---|---|---|
| MATH-500 | Accuracy (%) | 74,80 |
| GSM8K | Accuracy (%) | 89,99 |
| MGSM (ru) | Accuracy (%) | 70,40 |
| BFCL v3 Non-Live | Non-Live Macro AST (%) | 81,68 |
| BFCL v3 Non-Live | Non-Live Micro AST (%) | 83,31 |
| HumanEval+ | HumanEval pass@1 (%) | 82,90 |
| HumanEval+ | HumanEval+ pass@1 (%) | 76,80 |
| MBPP+ | MBPP pass@1 (%) | 69,30 |
| MBPP+ | MBPP+ pass@1 (%) | 59,00 |
| IFEval | Prompt Strict (%) | 71,53 |
| IFEval | Inst Strict (%) | 75,42 |
| IFBench | Prompt Strict (%) | 31,00 |
| IFBench | Inst Strict (%) | 32,27 |

Evaluación interna Agent80 del autor (medida con llama-server):

| Cuantización | Agent80 | no_tool_safety | tool_select | sandbox_exec | Vision |
|---|---|---|---|---|---|
| Q4_K_M | 71/80 (88,8 %) | 20/20 (100 %) | 25/25 (100 %) | no disponible | 5/5 |
| Q8_0 | 72/80 (90,0 %) | 20/20 (100 %) | no disponible | 15/20 | 5/5 |

No se han publicado resultados de benchmarks comparativos frente a modelos de terceros en la información disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 5,33 GB de pesos más el proyector (560 MB en Q8_0 o 992 MB en BF16); en total, entre 6 y 7 GB de VRAM adicionales con caché KV. Q8_0 ocupa 8,00 GB de pesos, con un total de en torno a 9-11 GB.
- GPU recomendadas: L4 (18,04 GB de pico en SFT y 20,89 GB en RL según el autor), A100, H100 o RTX 4090 para despliegues holgados; RTX 3090/4070 Ti Super permiten Q8_0 con margen.
- GPU de consumo: cabe en RTX 4070 (12 GB) con Q8_0 y en RTX 4060 Ti de 8 GB con Q4_K_M; también es viable en iGPU o CPU con Q4_K_M dado el tamaño de 5,33 GB.
- Opciones de despliegue: llama.cpp y llama-server (formato nativo GGUF), Ollama y cualquier runtime compatible con GGUF; vLLM y TGI no tienen soporte GGUF documentado en esta tarjeta.
- Latencia y throughput: no disponibles; el autor solo documenta las evaluaciones con llama-server a longitud de contexto de 1.638 tokens.
- Proyectores: elegir mmproj-Q8_0 (560 MB) para el mejor equilibrio de tamaño/calidad, o mmproj-BF16 (992 MB) para máxima fidelidad; ambos obtienen 5/5 en la batería de visión.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Comentario |
|---|---|---|---|---|---|
| Ameli-Omni-E4B (GGUF) | 7.518.069.290 | 1.638 tokens en evaluaciones; máximo no disponible | OpenMDW-1.1 | GGUF, con mmproj | Bilingüe ru/en, multimodal (texto, visión y audio), tool calling |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 | no disponible en la información | no disponible | OpenMDW-1.1 | safetensors BF16 | Modelo base del que deriva; no incluye el ajuste ni los proyectores de Ameli |
| Otros modelos GGUF de tamaño similar | no disponible | no disponible | no disponible | GGUF | No hay datos de comparación en la información proporcionada |

No se dispone de evaluaciones cruzadas frente a terceros; las métricas del punto anterior corresponden únicamente al autor.

## Limitaciones y advertencias

- Benchmark declarados por el autor: los valores de model-index figuran con "verified": false; conviene replicarlos antes de usar el modelo en producción.
- Ventana de contexto reducida en las evaluaciones documentadas: llama-server se usó con 1.638 tokens; la longitud máxima de entrenamiento es de 6.100 tokens en SFT (max_prompt_length 5120 y max_completion_length 768 en RL). Conversaciones muy largas pueden degradar la calidad.
- Idiomas limitados a ruso e inglés; no hay evaluación declarada en español ni en otras lenguas.
- Modalidad de audio: la tarjeta menciona la modalidad audio, pero los benchmarks publicados cubren texto y visión; el rendimiento real en audio no está cuantificado.
- Tormenta de cuantización: Q4_0 se omite intencionadamente por las características de los modelos Gemma-4 PLE; usar únicamente Q4_K_M, Q8_0 y los proyectores publicados con sus checksums.
- Q8_0 supera a Q4_K_M en Agent80 (72/80 frente a 71/80) y en sandbox_exec (15/20), pero consume 8,00 GB de pesos frente a 5,33 GB; el equilibrio depende del hardware.
- Seguridad: pese a no_tool_safety 20/20, el modelo procede de un ajuste de RL sobre datos de seguridad y podría alucinar llamadas o argumentos en entornos no cubiertos por los prompts verificables del entrenamiento.
- Licencia OpenMDW-1.1: permite uso amplio, pero impone condiciones específicas (atribución y cumplimiento de la licencia del modelo base NVIDIA Nemotron); revisar los términos antes de distribuir o comercializar.
- Repositorio de 14,9 GB: el almacenamiento debe contemplar los ficheros GGUF, los proyectores, los informes de evaluación y los checksums.
- No hay resultados de benchmarks frente a terceros ni métricas de latencia y throughput publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/smolnikov/Ameli-Omni-E4B-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Página de modelos Ameli (Smolnikov Research): https://smolnikovresearch.ru/models/ameli/
- Demo Ameli: https://ameliai.ru
- GitHub: https://github.com/smolnikov-k/ameli
- Colección Ameli en Hugging Face: https://huggingface.co/collections/smolnikov/ameli-russian-multimodal-agentic-models-6b16ce3c5dc8a72960567fc1
