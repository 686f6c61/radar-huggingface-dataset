# oriel9p/MedUPS-Qwen3.6-27B-SFT

## Resumen

MedUPS-Qwen3.6-27B-SFT es un adaptador LoRA de rango 64 (alpha 256) sobre el modelo causal Qwen/Qwen3.6-27B, ajustado mediante supervised fine-tuning (SFT) para predecir el siguiente paso registrado en casos clinicos poco frecuentes. Lo desarrolla un equipo de la Ben-Gurion University of the Negev (Ofir Ben Shoham, Oriel Perets, Nir Grinberg y Nadav Rappoport) dentro de la familia MedUPS, presentada en el articulo "MedUPS: Towards Diagnostic Assistance in Uncommon Medical Cases with Large Language Models" (arXiv:2608.01012, AAAI 2027).

El modelo no responde a diagnosticos finales: dada una porcion de un caso de paciente y una pregunta sobre que ocurre a continuacion, predice la accion diagnostica o de manejo, el hallazgo esperado o el diagnostico de trabajo que el case report documenta como siguiente paso. Es un adaptador de investigacion pensado para evaluar razonamiento clinico bajo informacion parcial y como linea base supervisada frente al ajuste posterior con GRPO.

El checkpoint publicado es `checkpoint-1200` de un plan de tres epocas (paso 1.200 de 1.743), seleccionado por precision en validacion. El repositorio ocupa 1,3 GB y se distribuye en formato PEFT/safetensors compatible con transformers y peft. No declara licencia ni lista de idiomas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (heredada de Qwen3.6-27B) con adaptador LoRA de rango 64 y alpha 256 |
| Parametros totales | No disponible para el adaptador; el modelo base es Qwen3.6-27B (27.000 millones de parametros segun su nomenclatura) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | No disponible; el adaptador se publica en precision bf16 |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | No disponible |
| Formato de pesos | Safetensors en formato PEFT (adaptador LoRA), libreria peft |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 con alpha 256 montado sobre el modelo causal Qwen3.6-27B. El adaptador se entrena con SFT y perdida de entropia cruzada a nivel de token sobre los mismos pares prompt-referencia empleados despues en el ajuste GRPO del articulo. El objetivo de cada par es el siguiente paso registrado en el case report original, no una etiqueta de diagnostico final.

El conjunto de entrenamiento es el split de entrenamiento de MedUPSQA, con 18.581 puntos de decision extraidos de casos clinicos reales publicados. El entrenamiento se programa en tres epocas y este checkpoint corresponde al paso 1.200 de 1.743; la seleccion se hizo por precision en validacion. Todo se ejecuta en bf16. El prompt de sistema del ejemplo de uso pide al modelo razonar brevemente dentro de etiquetas think y devolver la respuesta final dentro de etiquetas final_answer, de modo que la prediccion se extrae del contenido de la segunda etiqueta.

## Capacidades

- Generacion de texto orientada a razonamiento clinico sobre informacion parcial de un caso medico.
- Prediccion del siguiente paso clinico: accion diagnostica, accion de manejo, hallazgo esperado o diagnostico de trabajo.
- Modo de razonamiento explicito mediante etiquetas think y respuesta final delimitada con etiquetas final_answer.
- Soporte conversacional a traves de plantilla de chat de transformers (`apply_chat_template`).
- Trabajo en ingles exclusivamente segun la model card.
- No dispone de capacidades de vision, audio ni tool calling segun la informacion disponible.
- No esta validado clinicamente; su uso previsto es de investigacion.

## Casos de uso

- Benchmarking de razonamiento clinico bajo informacion parcial: se usa como modelo de referencia para medir precision en MedUPSQA con evaluador de equivalencia DeepSeek y intervalos de confianza bootstrap por cluster de caso.
- Linea base supervisada frente a alineamiento con GRPO: permite comparar SFT (59,6 % en 0-shot) con la variante GRPO (66,7 %) en los mismos pares de entrenamiento, aislando el efecto del metodo de alineamiento.
- Estudio de generalizacion a casos raros: al entrenarse sobre puntos de decision intermedios de case reports, sirve para analizar como los modelos escalan cuando la distribucion difiere de los casos frecuentes.
- Analisis de sensibilidad a la formulacion del prompt: el formato de dos etiquetas (razonamiento y respuesta final) facilita comparar variantes de prompt de sistema y de temperatura sin tocar los pesos.
- Investigacion academica sobre razonamiento multi-paso en dominios medicos: util para replicar el protocolo de evaluacion del articulo con checkpoints intermedios.
- Despliegue de investigacion en un entorno controlado: el adaptador es de 1,3 GB y puede cargarse sobre una copia ya desplegada de Qwen3.6-27B para servir como asistente de razonamiento de casos con fines exclusivamente de investigacion.

## Benchmarks y rendimiento

Precision (%) en el split de test de MedUPSQA con evaluador de equivalencia DeepSeek y intervalos de confianza bootstrap al 95 % agrupados por caso (Tabla 2 del articulo).

| Modelo | 0-shot | 5-shot |
|---|---|---|
| Qwen3.5-397B-A17B (base) | 53,2 [50,7; 55,6] | 47,0 [44,5; 49,5] |
| Qwen3.6-27B (base) | 55,2 [52,9; 57,6] | 51,1 [48,6; 53,7] |
| Qwen3.5-9B (base) | 47,2 [44,7; 49,8] | 42,4 [40,0; 44,8] |
| HuatuoGPT-3-8B (base) | 37,8 [35,3; 40,3] | 39,8 [37,5; 42,0] |
| MedReason-8B (base) | 35,9 [33,6; 38,2] | 32,1 [30,1; 34,2] |
| GPT-5.6 sol (frontier, sin alineamiento) | 60,4 [57,8; 63,2] | 60,4 [58,3; 62,4] |
| GPT-5.6 luna (frontier, sin alineamiento) | 61,2 [58,4; 63,9] | 59,1 [57,2; 60,1] |
| MedUPS-Qwen3.6-27B-SFT (este modelo) | 59,6 [57,1; 62,1] | 58,4 [55,9; 60,8] |
| MedUPS-Qwen3.6-27B (GRPO) | 66,7 [64,3; 69,1] | 59,9 [57,4; 62,4] |
| MedUPS-Qwen3.5-9B-SFT | 55,6 [53,0; 58,1] | 53,2 [50,7; 55,7] |
| MedUPS-Qwen3.5-9B (GRPO) | 57,8 [55,2; 60,3] | 52,2 [49,6; 54,7] |
| MedUPS-HuatuoGPT-3-8B-SFT | 50,0 [47,6; 52,4] | 48,8 [46,5; 51,2] |
| MedUPS-HuatuoGPT-3-8B (GRPO) | 44,4 [42,0; 46,8] | 47,4 [44,9; 49,7] |

Los valores 5-shot de los modelos frontier provienen de la evaluacion original (media e intervalo t sobre cinco remuestreos). No hay datos de otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base Qwen3.6-27B en bf16 requiere en torno a 54 GB solo para los pesos (2 bytes por parametro), por lo que se recomienda hardware con 80 GB o mas o cuantizacion adicional del base.
- GPU recomendadas: A100 80GB, H100 80GB o particiones multi-GPU equivalentes para cargar el base en bf16 y sumar el adaptador.
- GPU consumer: el adaptador es de 1,3 GB y puede cargarse en una RTX 4090 solo si el base se cuantiza a 4 bits (en torno a 14-16 GB) o se descarga por capas; no cabe en una consumer sin cuantizar.
- Opciones de despliegue: transformers + peft (ruta recomendada en la model card), vLLM con soporte de adaptadores LoRA, o llama.cpp/Ollama tras fusionar el adaptador con el base y cuantizar.
- Latencia y throughput: no disponibles en la informacion proporcionada. La generacion del ejemplo usa `max_new_tokens=8192`, `temperature=0.6`, `top_p=0.95` y `top_k=20`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MedUPSQA 0-shot | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedUPS-Qwen3.6-27B-SFT (este) | Base 27B + LoRA r64 | No disponible | 59,6 % | No disponible | HF: oriel9p/MedUPS-Qwen3.6-27B-SFT |
| MedUPS-Qwen3.6-27B (GRPO) | Base 27B + LoRA r64 | No disponible | 66,7 % | No disponible | Coleccion MedUPS en HF |
| MedUPS-Qwen3.5-9B-SFT | Base 9B + LoRA | No disponible | 55,6 % | No disponible | Coleccion MedUPS en HF |
| MedReason-8B | 8B | No disponible | 35,9 % | No disponible | HF |
| HuatuoGPT-3-8B | 8B | No disponible | 37,8 % | No disponible | HF |

La variante GRPO de la misma familia rinde 7,1 puntos por encima en 0-shot con la misma base y los mismos pares, por lo que este checkpoint es preferible como linea base de SFT y no como el mejor resultado de la familia.

## Limitaciones y advertencias

- No validado clinicamente: prohibido para diagnostico, decisiones terapeuticas o cualquier fin orientado al paciente; uso exclusivamente de investigacion.
- Evaluacion dependiente de un juez LLM: ningun clinico ha validado las salidas.
- La referencia de cada punto de decision es el paso que el case report publicado registro a continuacion; puede ser una accion defendible pero no la optima ni la unica valida.
- Sesgos de seleccion: los casos provienen de case reports publicados, que sobrerrepresentan presentaciones inusuales y diagnosticos resueltos, y arrastran sesgos de publicacion, geograficos y demograficos.
- Limite idiomatico: solo ingles.
- Licencia no disponible: no puede confirmarse el permiso de uso comercial ni la compatibilidad con la licencia del modelo base.
- El repositorio tiene 0 descargas y 0 likes a fecha de la consulta; el identificador del adaptador en el ejemplo de la model card (`oriel9p/MedUPS-Qwen36-27B-SFT-Midstream`) no coincide literalmente con el ID del repositorio publicado, conviene verificarlo antes de cargarlo.
- Riesgo de alucinacion inherente a un modelo de razonamiento sobre informacion parcial; las respuestas deben leerse dentro de las etiquetas final_answer.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oriel9p/MedUPS-Qwen3.6-27B-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Coleccion de datasets y modelos MedUPS: https://huggingface.co/collections/oriel9p/medups
- Codigo: https://github.com/nadavlab/MedUPS
- Articulo: https://arxiv.org/abs/2608.01012 (AAAI 2027)
