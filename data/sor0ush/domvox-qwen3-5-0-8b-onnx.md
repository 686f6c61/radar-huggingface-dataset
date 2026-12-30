# Sor0ush/domvox-qwen3.5-0.8b-onnx

## Resumen

DomVox Qwen3.5-0.8B ONNX es un modelo de 0,8 mil millones de parametros derivado de Qwen/Qwen3.5-0.8B mediante ajuste fino con LoRA SFT y exportado a ONNX en cuantizacion de 4 bits. Lo desarrolla el usuario Sor0ush y su proposito es la narracion automatica de tablas HTML y formulas KaTeX/MathML con conciencia de maquetacion, pensada para ejecutarse integramente en el navegador mediante Transformers.js v4 sobre WebGPU o WASM. El entrenamiento se realizo sobre el conjunto Sor0ush/domvox-traces, con trazas verificadas por varios profesores (Qwen4-35B-A3B, Gemma-4-31B-it, GPT-OSS-120B y GLM-5.3-Flash).

El modelo resuelve un problema muy concreto: convertir representaciones tabulares y matematicas en texto hablado limpio, preservando la paridad numerica y evitando artefactos que rompen un motor de sintesis de voz. Frente al modelo base, que obtiene un 18,38 % en la metrica spoken_clarity, la version ajustada alcanza el 68,65 %, manteniendo un 89,73 % de paridad numerica y un 100 % de higiene TTS en el banco de pruebas T-19 con 185 filas retenidas.

Su relevancia actual radica en que demuestra que un modelo de 0,8B cuantizado a 4 bits puede ofrecer funciones de lectura asistida de calidad aceptable sin salir del navegador: el paquete ONNX completo ocupa 667,14 MB, por debajo del limite de 850 MB impuesto en el entorno de ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrida Qwen3.5 (10 proyecciones hibridas), grafo ONNX-OPT partido |
| Parametros totales | 0,8 mil millones (modelo base Qwen/Qwen3.5-0.8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4 (pesos asimetricos MatMulNBits de 4 bits con activaciones FP32); ademas se archiva una variante q4f16 en la rama ort-genai-q4f16 |
| Idiomas soportados | no disponibles (el modelo base se define para el ingles, pero la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (embed_tokens_q4.onnx + decoder_model_merged_q4.onnx, con ficheros .data asociados); adaptador PEFT LoRA archivado en la rama lora-adapter |
| Tamano del repositorio | 1,2 GB (bundle ONNX principal: 667,14 MB) |
| Libreria | transformers.js (v4, WebGPU y WASM) |
| Pipeline | image-text-to-text (carga como LM causal solo texto, sin torre de vision) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo Qwen3.5-0.8B, un transformer causal de tipo hibrido con 10 proyecciones susceptibles de adaptacion LoRA. El ajuste se realizo con LoRA de rango 16 y alpha 32 aplicado a todas ellas, con perdida calculada solo sobre la completion (completion-only loss) y con el modo de razonamiento desactivado (enable_thinking=False, etiquetas think deshabilitadas). El entrenamiento duro 3,0 epocas (228 pasos) con learning rate 0,0002, sobre 1220 filas de entrenamiento y 152 de validacion separadas a nivel de documento para evitar fugas. Las perdidas finales fueron train_loss=0,41315 y eval_loss=0,4661.

Los datos provienen de Sor0ush/domvox-traces, construido con positivos SFT verificados por cuatro profesores distintos: Qwen/Qwen4-35B-A3B, google/gemma-4-31B-it, openai/gpt-oss-120b y zai-org/GLM-5.3-Flash. La exportacion a ONNX consistio en trasplantar las 150 matrices MatMulNBits fusionadas del LoRA al grafo q4 de onnx-community/Qwen3.5-0.8B-ONNX-OPT, dividido en un modulo de embedding y un decoder fusionado, de modo que el conjunto quepa en el limite de 850 MB del navegador. La model card indica una limitacion conocida de Transformers.js 4.3.2: es necesario sobrescribir _get_text_only_rope_index() para corregir el signo de mrope_position_deltas (+ seqLen en lugar de - seqLen).

## Capacidades

- Generacion de texto orientada a narracion hablada (text-to-speech-friendly), con higiene TTS del 100 % en el banco T-19.
- Descripcion y resumen de tablas HTML con conciencia de maquetacion (filas, columnas, cabeceras).
- Conversion de formulas KaTeX y MathML en expresiones habladas con paridad numerica del 89,73 %.
- Razonamiento matematico limitado (reformulacion de formulas, no resolucion simbolica avanzada).
- Soporte de conversacion multiturno mediante plantilla de chat (apply_chat_template).
- Ejecucion en navegador via WebGPU (sin requerir shader-f16) y WASM CPU.
- Generacion determinista disponible (do_sample=false) con EOS configurables (248044, 248046).
- No dispone de torre de vision: la etiqueta image-text-to-text refleja el pipeline declarado, pero el modelo carga como LM de solo texto.

## Casos de uso

- Lectura asistida de tablas financieras en portales web: un navegador puede invocar el modelo sobre el DOM de una tabla HTML y generar una narracion descriptiva comprensible por un lector de pantalla, manteniendo cifras exactas gracias a su paridad numerica del 89,73 %.
- Accesibilidad de articulos tecnicos con formulas: se detecta el bloque KaTeX/MathML en la pagina y el modelo produce su lectura en castellano o ingles hablado, sin simbolos que rompan el motor TTS.
- Resumen de tablas extensas para asistentes de lectura rapida: el modelo produce resumenes breves ajustados a un limite de longitud (86 % de cumplimiento en la metrica length_budget del banco), adecuado para previsualizaciones o notas de pantalla.
- Demos y cuadernos pedagogicos en navegador: al no necesitar backend, se puede integrar en una aplicacion web estatica que permita al usuario pegar una tabla o formula y escuchar el resultado.
- Extension de navegador para lectura de informes en PDF renderizados a HTML: el modelo actua como capa intermedia entre el DOM tabular y el sintetizador de voz.
- Integracion en pipelines de generacion de audiolibros tecnicos: junto a un TTS externo, el modelo preprocesa tablas y formulas para que la locucion resulte natural, reduciendo tiempos de postproceso.
- Evaluacion educativa: transcripcion hablada de ejercicios con tablas y formulas para exámenes o materiales de autoaprendizaje.

## Benchmarks y rendimiento

Resultados del banco retenido T-19 (n=185 filas congeladas). El brazo finetuned_onnx se ejecuto sobre NVIDIA L4 con CUDAExecutionProvider usando el grafo q4f16 archivado.

| Backend | spoken_clarity Judge | numeric_parity | tts_hygiene | Ambas superadas | Latencia p50 / p95 | Coste de generacion |
|---|---:|---:|---:|---:|---:|---:|
| naive_js | 0,00 % | 95,14 % | 100,00 % | 0,00 % | 0,4 / 1,7 ms | 0,000 USD |
| base_qwen3.5_0.8b | 18,38 % | 47,03 % | 96,22 % | 16,22 % | 4553,1 / 21221,9 ms | 0,000 USD |
| finetuned_onnx (q4f16 CUDA) | 68,65 % | 89,73 % | 100,00 % | 65,95 % | 1627,2 / 4767,4 ms | 0,000 USD |
| teacher_frontier (GLM-5.4) | 92,43 % | 99,46 % | 100,00 % | 91,89 % | 3102,1 / 9752,4 ms | 1,098 USD |

Pruebas de McNemar emparejadas (finetuned_onnx frente a baselines): frente al modelo base, +50,27 puntos en Judge (99 vs 6, p < 1e-6), +42,70 puntos en paridad numerica (p < 1e-6) y +3,78 puntos en higiene TTS (p 0,015625). Frente a naive_js, +68,65 puntos en Judge (p < 1e-6) y -5,41 puntos en paridad numerica (p 0,087159, no significativo). Frente al teacher_frontier (GLM-5.4), -23,78 puntos en Judge (p < 1e-6) y -9,73 puntos en paridad numerica (p 0,000008).

Desglose por categoria (Judge / paridad numerica):

| Slice | n | base_qwen3.5_0.8b | finetuned_onnx | teacher_frontier |
|---|---:|---:|---:|---:|
| table_detailed | 93 | 22,58 % / 33,33 % | 79,57 % / 86,02 % | 98,92 % / 98,92 % |
| math_detailed | 42 | 0,00 % / 78,57 % | 64,29 % / 97,62 % | 73,81 % / 100,00 % |
| table_summary | 50 | 26,00 % / 46,00 % | 52,00 % / 90,00 % | 96,00 % / 100,00 % |

Desglose por cohorte de retencion (Judge / paridad numerica):

| Cohorte | n | base_qwen3.5_0.8b | finetuned_onnx | teacher_frontier |
|---|---:|---:|---:|---:|
| generated_holdout | 153 | 19,61 % / 47,06 % | 75,16 % / 94,12 % | 94,77 % / 99,35 % |
| starter_holdout | 32 | 12,50 % / 46,88 % | 37,50 % / 68,75 % | 81,25 % / 100,00 % |

Coste total de evaluacion declarado: 2,549 USD (1,098 USD de generacion frontier y 1,451 USD en 740 veredictos del juez).

## Requisitos de hardware

- El bundle ONNX q4 ocupa 667,14 MB, por lo que encaja en navegadores con limite de paquete de 850 MB y en equipos con memoria moderada.
- En WebGPU funciona sin necesidad de shader-f16, lo que amplia la compatibilidad a GPUs de navegador mas modestas (integradas de ultima generacion y dedicadas de gama media).
- En WASM CPU se ejecuta sin GPU; el rendimiento es menor, pero la model card no declara cifras de tokens por segundo.
- El banco T-19 reporto latencias de 1627,2 ms en p50 y 4767,4 ms en p95 sobre NVIDIA L4 con CUDAExecutionProvider, sirviendo como referencia de orden de magnitud para variantes GPU dedicadas.
- Opciones de despliegue: Transformers.js v4 (WebGPU o WASM), ONNX Runtime (CUDAExecutionProvider en servidor) y onnxruntime-genai para la variante q4f16 archivada. No se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI.
- Para uso servidor, una GPU tipo L4 o superior (A100, H100, RTX 4090) ofrece holgura suficiente; en consumer GPU el modelo cabe sin problemas, ya que el peso ronda los 0,7 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en spoken_clarity | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| domvox-qwen3.5-0.8b-onnx (este) | 0,8B | no disponible | 68,65 % (T-19) | Apache 2.0 | HF: Sor0ush/domvox-qwen3.5-0.8b-onnx |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | 18,38 % (T-19) | Apache 2.0 | HF: Qwen/Qwen3.5-0.8B |
| zai-org/GLM-5.4 (teacher_frontier) | no disponible | no disponible | 92,43 % (T-19) | no disponible | HF: zai-org/GLM-5.4 |
| naive_js (baseline) | no aplica | no aplica | 0,00 % (T-19) | no aplica | baseline interno |

Los datos de parametros y contexto de GLM-5.4 no se recogen en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en narracion hablada de tablas y formulas; su uso generico como asistente de chat degrada respecto al Qwen3.5-0.8B original.
- El cohorte starter_holdout, con 32 filas de 19 maquetaciones HTML no vistas, obtiene solo un 37,50 % en Judge y un 68,75 % en paridad numerica: las tablas fuera de distribucion reducen notablemente la calidad.
- table_summary es el slice mas debil (52,00 % en Judge y 86,0 % en cuanto a cumplimiento del limite de longitud); los resueltos de tabla extensos son un punto debil conocido.
- Riesgo de alucinacion numerica: aunque la paridad numerica es del 89,73 %, existe margen para transcribir mal cifras en tablas complejas o muy densas, lo que puede ser critico en contextos financieros o medicos.
- El modelo base se define para el ingles; la model card no declara la lista de idiomas, por lo que no se garantiza un rendimiento equivalente en castellano u otros idiomas.
- La exportacion a ONNX en Transformers.js 4.3.2 requiere un parche manual de _get_text_only_rope_index() para corregir el signo de mrope_position_deltas; sin el, el comportamiento puede ser erroneo.
- La licencia Apache 2.0 permite uso comercial sin restricciones documentadas, pero el autor no ofrece garantia sobre la idoneidad del modelo en produccion.
- La etiqueta image-text-to-text del pipeline no implica capacidad de vision: el modelo carga sin torre visual.
- La etiqueta del repositorio es de baja adopcion (219 descargas, 1 like); la estabilidad del modelo en diferentes runtime y versiones de Transformers.js no esta ampliamente validada por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sor0ush/domvox-qwen3.5-0.8b-onnx
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/Sor0ush/domvox-traces
- Grafo ONNX origen: https://huggingface.co/onnx-community/Qwen3.5-0.8B-ONNX-OPT
- Space de referencia WebGPU: https://huggingface.co/spaces/webml-community/Qwen3.5-WebGPU
- Libreria Transformers.js: https://www.npmjs.com/package/@huggingface/transformers
- Rama lora-adapter: https://huggingface.co/Sor0ush/domvox-qwen3.5-0.8b-onnx/tree/lora-adapter
- Rama ort-genai-q4f16: https://huggingface.co/Sor0ush/domvox-qwen3.5-0.8b-onnx/tree/ort-genai-q4f16
