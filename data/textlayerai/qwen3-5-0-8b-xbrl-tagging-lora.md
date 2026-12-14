# TextLayerAI/qwen3.5-0.8b-xbrl-tagging-lora

## Resumen

`TextLayerAI/qwen3.5-0.8b-xbrl-tagging-lora` es un adaptador LoRA (PEFT) que convierte el modelo base `Qwen/Qwen3.5-0.8B` en un etiquetador de conceptos XBRL US-GAAP para cifras que aparecen en las notas de estados financieros de empresas estadounidenses (formularios 10-K y 10-Q). Dado un numero marcado dentro de una frase, el adaptador responde con uno de los 139 conceptos de FiNER-139 o con `none`.

El adaptador se entrena sobre el dataset `nlpaueb/finer-139` y se evalua tambien sobre notas reales de 10-K y 10-Q con fechas de informe de 2025 y 2026. Alcanza un Entity F1 de 0,573 en la muestra de test de FiNER-139 y de 0,462 en las notas de 2025-2026, frente a un F1 de 0,050 del modelo base sin adaptador en la misma muestra. Es relevante porque demuestra que un adaptador pequeno sobre un modelo de 0,8B puede resolver una tarea de extraccion financiera especializada sin necesidad de un LLM grande.

El adaptador esta publicado bajo licencia Apache 2.0, con formato de pesos safetensors y libreria PEFT, y esta disenado para inferencia en MLX (Apple Silicon) o con transformers + PEFT en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-0.8B (transformer) |
| Parametros totales | No disponible (adaptador LoRA; el base tiene 0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato safetensors del adaptador; cuantizacion del base no especificada) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA entrenado sobre `Qwen/Qwen3.5-0.8B`, un transformer de 0,8B de parametros. La tarea es de token classification / text generation: se le presenta una frase con una cifra envuelta en `[[ ]]` y debe devolver un unico nombre de concepto US-GAAP (sin prefijo `us-gaap:`) o `none`. La inferencia recomendada usa decodificacion greedy, hasta 40 tokens nuevos y `enable_thinking=False` en la plantilla de chat.

El entrenamiento se realizo sobre `nlpaueb/finer-139` (139 conceptos) y sobre frases de notas de formularios 10-K y 10-Q de 2016 a 2020. El adaptador se entreno con 138 de los 139 conceptos: nunca responde `DebtInstrumentMaturityDate`, cuyos valores son fechas. Se uso una muestra de 2.000 frases del split de validacion de FiNER-139 para desarrollo. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Etiquetado de cifras financieras con conceptos XBRL US-GAAP de FiNER-139 (139 conceptos, 138 efectivos).
- Respuesta `none` cuando la cifra no lleva concepto.
- Procesamiento de frases con una cifra marcada por peticion (una cifra por request).
- Inferencia en Apple Silicon mediante MLX y en GPU con transformers + PEFT.
- Decodificacion greedy con plantilla de chat y modo thinking desactivado.
- No se documentan capacidades de tool calling, agentes, vision, audio ni multilingue.

## Casos de uso

- Extraccion de conceptos XBRL en notas de estados financieros: dado un parrafo de notas de un 10-K o 10-Q, se marca cada cifra y se pide al adaptador el concepto US-GAAP correspondiente; util para pipelines de etiquetado semiautomatico de filings.
- Validacion de etiquetado existente: comparar los conceptos asignados por el adaptador con los de un filing ya etiquetado para detectar cifras sin concepto o mal clasificadas.
- Preprocesado para analisis financiero: convertir texto libre de notas en pares (cifra, concepto) que alimenten bases de datos o modelos de scoring.
- Prototipado rapido en Apple Silicon: con MLX y un modelo de 0,8B, se puede ejecutar en un portatil para experimentar con FiNER-139 sin GPU dedicada.
- Filtrado de cifras relevantes: usar el recall alto (0,698 en FiNER, 0,695 en filings 2025-2026) para recuperar candidatos y luego revisarlos manualmente, aprovechando que el adaptador sobra-etiqueta.
- Investigacion academica sobre extraccion de informacion financiera: punto de partida para comparar adaptadores LoRA pequenos frente a taggers especializados como `nbroad/finer-139-xtremedistil-l12-h384`.
- Generacion de datasets de entrenamiento: usar las etiquetas del adaptador como preetiquetado para revision humana en corpus nuevos de notas financieras.

## Benchmarks y rendimiento

Resultados publicados en la model card. Entity F1 cuenta como acierto solo si coinciden cifra y concepto. Evaluado sobre una muestra aleatoria de 5.000 frases del test de FiNER-139 (1.451 cifras etiquetadas) y sobre 5.000 frases de notas de 10-K y 10-Q con fechas de informe 2025-2026 (755 cifras etiquetadas, 81 empresas).

| Medida | Adaptador, test FiNER | Base sin adaptador, test FiNER | Adaptador, filings 2025-2026 |
|---|---|---|---|
| Entity F1 | 0,573 | 0,050 | 0,462 |
| Precision | 0,486 | 0,032 | 0,346 |
| Recall | 0,698 | 0,108 | 0,695 |
| Macro F1 sobre conceptos | 0,538 | 0,044 | 0,485 |
| Etiquetas emitidas | 2.084 | 4.840 | 1.518 |

Tiempo mediano por frase en la muestra de FiNER sobre un Apple M5 Pro: 0,19 s.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al tratarse de un adaptador LoRA sobre un modelo base de 0,8B, la huella es la del base en bfloat16 mas el adaptador, por lo que cabe en GPUs consumer.
- GPU recomendadas: no se especifican; el modelo base de 0,8B es compatible con RTX 4090, RTX 3090 y GPUs de gama media con suficiente VRAM para el base en bfloat16.
- Cabe en consumer GPU: si, al ser un base de 0,8B.
- Opciones de despliegue: transformers + PEFT (ejemplo en la model card con `AutoModelForImageTextToText` y `PeftModel`), MLX en Apple Silicon; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,19 s medianos por frase en un Apple M5 Pro sobre la muestra de FiNER; no se publican mas datos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entity F1 (muestra FiNER) | Entity F1 (filings 2025-2026) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este adaptador (Qwen3.5-0.8B + LoRA) | 0,8B base | No disponible | 0,573 | 0,462 | Apache 2.0 | Hugging Face |
| `nbroad/finer-139-xtremedistil-l12-h384` | No disponible | No disponible | 0,593 | 0,504 | No disponible | Hugging Face |
| Mejor resultado publicado en el test completo de FiNER | No disponible | No disponible | ~0,82 | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Un tagger publico mas pequeno (`nbroad/finer-139-xtremedistil-l12-h384`) obtiene mejor puntuacion en las mismas frases: 0,593 en FiNER y 0,504 en filings 2025-2026.
- Sobra-etiqueta: emitio 2.084 etiquetas donde la clave tiene 1.451 en FiNER, y 1.518 donde la clave tiene 755 en filings 2025-2026.
- Entrenado con 138 de los 139 conceptos: nunca responde `DebtInstrumentMaturityDate` (valores de fecha). Las cifras con conceptos fuera de los 139 se tratan como no etiquetadas en FiNER y el modelo no las distingue de forma fiable a partir de una sola frase.
- Confunde conceptos vecinos: capacidad maxima frente a capacidad actual de una linea de credito, tipo de interes declarado frente a efectivo, e importe contable frente a nominal de deuda.
- Etiqueta una cifra a la vez y devuelve una unica posicion de token; los spans de FiNER de mas de un token (2,8 %, como "three years") y las fechas con nombre de mes no se pueden emparejar exactamente.
- Entrenado con filings de 2016 a 2020 y frases de notas; las tablas y el texto fuera de las notas no estan probados.
- Se uso una muestra de 2.000 frases de validacion de FiNER-139 para desarrollo; las frases de test se usaron para puntuar el adaptador y un checkpoint intermedio se puntuo en 96 de ellas sin cambios derivados.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen/Qwen3.5-0.8B tiene su propia licencia que debe verificarse.
- Riesgo de alucinacion en la asignacion de conceptos: al devolver siempre un concepto o `none`, puede asignar conceptos plausibles pero incorrectos en cifras ambiguas.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/TextLayerAI/qwen3.5-0.8b-xbrl-tagging-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset FiNER-139: https://huggingface.co/datasets/nlpaueb/finer-139
- Tagger comparable: https://huggingface.co/nbroad/finer-139-xtremedistil-l12-h384
