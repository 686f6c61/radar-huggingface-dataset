# oriel9p/MedUPS-HuatuoGPT-3-8B-GRPO-Midstream

## Resumen

MedUPS-HuatuoGPT-3-8B-GRPO-Midstream es un adaptador LoRA (rango 16, alfa 64) entrenado con GRPO sobre el modelo base FreedomIntelligence/HuatuoGPT-3-8B, un modelo causal de 8.000 millones de parametros especializado en dominio medico. Lo desarrollan Ofir Ben Shoham, Oriel Perets, Nir Grinberg y Nadav Rappoport (Ben-Gurion University of the Negev) como parte de la familia MedUPS, presentada en el articulo *MedUPS: Towards Diagnostic Assistance in Uncommon Medical Cases with Large Language Models* (AAAI 2027).

El adaptador resuelve una tarea concreta: dado un caso clinico parcial y una pregunta sobre que ocurre a continuacion, predice el siguiente paso registrado en el caso (una accion diagnostica o de manejo, un hallazgo esperado o un diagnostico de trabajo). A diferencia de los modelos entrenados sobre etiquetas de diagnostico final, este se entrena sobre puntos de decision intermedios de la trayectoria del paciente, lo que lo hace relevante para investigacion en razonamiento clinico bajo informacion parcial y para estudiar alineamiento "mid-stream".

El checkpoint publicado es `checkpoint-1400`, seleccionado por precision de validacion. El repositorio ocupa 0,2 GB (solo los pesos del adaptador, no el modelo base) y acumula 25 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16, alfa 64) sobre un modelo de lenguaje causal (HuatuoGPT-3-8B) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenado en bf16; el adaptador se distribuye en safetensors) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT de tipo LoRA con rango 16 y alfa 64 acoplado a HuatuoGPT-3-8B, un transformer causal de 8.000 millones de parametros. El adaptador no modifica la arquitectura del modelo base; se carga con `PeftModel.from_pretrained` sobre el checkpoint original. El prompt de sistema indicado en la model card pide al modelo razonar brevemente dentro de etiquetas think y emitir la respuesta final envuelta en etiquetas `final_answer`.

El entrenamiento se realizo con GRPO (Group Relative Policy Optimization) sobre el split de entrenamiento de MedUPSQA: 18.581 puntos de decision extraidos de informes de casos reales. En cada prompt se muestrearon 8 completions y se aplico una penalizacion KL frente al modelo base congelado, durante una epoca, en precision bf16. La recompensa proviene de una rubrica de cuatro criterios (correcto, especifico, fundamentado, completo) evaluada por un juez LLM externo (DeepSeek). El checkpoint publicado corresponde al paso 1400.

## Capacidades

- Prediccion del siguiente paso clinico en casos medicos poco frecuentes: acciones diagnosticas o de manejo, hallazgos esperados y diagnosticos de trabajo.
- Razonamiento clinico bajo informacion parcial, con un modo de razonamiento explicito delimitado por etiquetas think antes de la respuesta final.
- Generacion de texto conversacional en ingles con plantilla de chat (`apply_chat_template`).
- Salida estructurada mediante etiquetas `final_answer`, lo que facilita el parseo en pipelines de evaluacion.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Investigacion en razonamiento clinico bajo informacion parcial: el adaptador permite reproducir y ampliar los experimentos de next-step prediction sobre MedUPSQA, comparando alineamiento GRPO frente a SFT sobre los mismos pares de datos.
- Benchmarking de modelos medicos: sirve como referencia de un modelo de 8B alineado con GRPO para medir la brecha frente a modelos frontera y modelos abiertos de mayor tamano en tareas de decision clinica intermedia.
- Estudio de alineamiento mid-stream: al entrenarse sobre puntos de decision intermedios y no sobre etiquetas finales, permite analizar como el RL con juez LLM afecta a la calidad del razonamiento paso a paso.
- Generacion de hipotesis para revision de casos: en un entorno de investigacion, el modelo puede proponer el siguiente paso plausible de un caso publicado y contrastarlo con el paso realmente registrado, como ejercicio de evaluacion cualitativa.
- Analisis de sensibilidad a la rubrica de recompensa: los cuatro criterios (correcto, especifico, fundamentado, completo) permiten estudiar que dimensiones del razonamiento clinico mejora o degrada el GRPO.
- Construccion de datasets sinteticos de trayectorias clinicas: las predicciones del adaptador pueden usarse como candidatos para anotacion posterior por expertos en la creacion de conjuntos de evaluacion.

## Benchmarks y rendimiento

Precision (%) en el split de test de MedUPSQA con juez de equivalencia DeepSeek e intervalos de confianza bootstrap del 95% agrupados por caso (Tabla 2 del articulo):

| Modelo | 0-shot | 5-shot |
|---|---|---|
| Qwen3.5-397B-A17B | 53,2 [50,7; 55,6] | 47,0 [44,5; 49,5] |
| Qwen3.6-27B | 55,2 [52,9; 57,6] | 51,1 [48,6; 53,7] |
| Qwen3.5-9B | 47,2 [44,7; 49,8] | 42,4 [40,0; 44,8] |
| HuatuoGPT-3-8B (base) | 37,8 [35,3; 40,3] | 39,8 [37,5; 42,0] |
| MedReason-8B | 35,9 [33,6; 38,2] | 32,1 [30,1; 34,2] |
| GPT-5.6 sol | 60,4 [57,8; 63,2] | 60,4 [58,3; 62,4] |
| GPT-5.6 luna | 61,2 [58,4; 63,9] | 59,1 [57,2; 60,1] |
| MedUPS-Qwen3.6-27B-SFT | 59,6 [57,1; 62,1] | 58,4 [55,9; 60,8] |
| MedUPS-Qwen3.6-27B (GRPO) | 66,7 [64,3; 69,1] | 59,9 [57,4; 62,4] |
| MedUPS-Qwen3.5-9B-SFT | 55,6 [53,0; 58,1] | 53,2 [50,7; 55,7] |
| MedUPS-Qwen3.5-9B (GRPO) | 57,8 [55,2; 60,3] | 52,2 [49,6; 54,7] |
| MedUPS-HuatuoGPT-3-8B-SFT | 50,0 [47,6; 52,4] | 48,8 [46,5; 51,2] |
| **MedUPS-HuatuoGPT-3-8B (GRPO, este modelo)** | **44,4** [42,0; 46,8] | **47,4** [44,9; 49,7] |

Los valores 5-shot de los modelos frontera provienen de la evaluacion original (media e intervalo t sobre cinco remuestreos). En este modelo, el GRPO mejora el 5-shot respecto al SFT (47,4 frente a 48,8 no, en realidad lo empeora) pero empeora el 0-shot (44,4 frente a 50,0).

## Requisitos de hardware

- El adaptador pesa 0,2 GB; el modelo base HuatuoGPT-3-8B debe cargarse aparte en bf16, lo que supone aproximadamente 16 GB de VRAM.
- En cuantizacion de 4 bits (no publicada por el autor, pero aplicable al base con herramientas estandar) el base ocuparia aproximadamente 5-6 GB, mas el adaptador.
- GPU recomendadas: A100 40GB o H100 para bf16 sin cuantizar; RTX 4090 (24 GB) para bf16 con `device_map="auto"`; GPUs consumer de 12-16 GB solo con cuantizacion del modelo base.
- Despliegue: el ejemplo oficial usa `transformers` + `peft`. No se documentan integraciones con vLLM, TGI, llama.cpp ni Ollama; la combinacion de LoRA sobre base en transformers es el camino soportado.
- Latencia y throughput: no disponibles. La generacion de ejemplo usa `max_new_tokens=4096`, `temperature=0.6`, `top_p=0.95` y `top_k=20` con muestreo, lo que implica generaciones largas por el razonamiento previo a la respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MedUPSQA 0-shot | MedUPSQA 5-shot | Licencia |
|---|---|---|---|---|---|
| MedUPS-HuatuoGPT-3-8B (GRPO) | 8B + LoRA | No disponible | 44,4 | 47,4 | No disponible |
| HuatuoGPT-3-8B (base) | 8B | No disponible | 37,8 | 39,8 | No disponible |
| MedReason-8B | 8B | No disponible | 35,9 | 32,1 | No disponible |
| MedUPS-Qwen3.5-9B (GRPO) | 9B | No disponible | 57,8 | 52,2 | No disponible |

Frente al base HuatuoGPT-3-8B, el adaptador gana 6,6 puntos en 0-shot y 7,6 en 5-shot. Frente a MedReason-8B, lo supera en ambas configuraciones. Sin embargo, queda por debajo de MedUPS-Qwen3.5-9B-SFT y GRPO, y muy lejos de los modelos frontera y del MedUPS-Qwen3.6-27B (66,7 en 0-shot).

## Limitaciones y advertencias

- No esta validado clinicamente y no debe usarse para diagnostico, decisiones de tratamiento ni ningun proposito orientado a pacientes; es solo para investigacion.
- El entrenamiento y la evaluacion dependen de un juez LLM (DeepSeek); ningun clinico valido las salidas del modelo.
- La referencia de cada punto de decision es el paso que registro un informe de caso publicado, que es una accion defendible pero no necesariamente la unica ni la optima.
- Los casos provienen de informes publicados, que sobrerrepresentan presentaciones inusuales y diagnosticamente resueltas, con sesgos de publicacion, geograficos y demograficos.
- El GRPO empeora el rendimiento 0-shot respecto al SFT sobre los mismos pares (44,4 frente a 50,0), lo que sugiere una alineacion inestable en regimen sin ejemplos.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial ni las condiciones de redistribucion.
- El modelo esta entrenado y documentado solo en ingles; no hay datos sobre comportamiento en castellano u otros idiomas.
- El prompt de sistema completo solo se publica en el apendice del articulo; el ejemplo de la model card es una version reducida.
- El checkpoint fue seleccionado por precision de validacion en un unico paso (1400) y una unica epoca, sin analisis de varianza entre semillas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oriel9p/MedUPS-HuatuoGPT-3-8B-GRPO-Midstream
- Modelo base: https://huggingface.co/FreedomIntelligence/HuatuoGPT-3-8B
- Codigo: https://github.com/nadavlab/MedUPS
- Coleccion MedUPS: https://huggingface.co/collections/oriel9p/medups
- Articulo: https://arxiv.org/abs/2608.01012
