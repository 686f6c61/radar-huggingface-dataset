# oriel9p/MedUPS-Qwen36-27B-GRPO-Midstream

## Resumen

MedUPS-Qwen36-27B-GRPO-Midstream es un adaptador LoRA (rango 16, alfa 64) sobre el modelo base Qwen/Qwen3.6-27B, desarrollado por Ofir Ben Shoham, Oriel Perets, Nir Grinberg y Nadav Rappoport (Ben-Gurion University of the Negev) como parte de la familia MedUPS, presentada en el articulo "MedUPS: Towards Diagnostic Assistance in Uncommon Medical Cases with Large Language Models" (AAAI 2027). El adaptador no resuelve el diagnostico final: predice el siguiente paso registrado en la trayectoria de un caso clinico (una accion diagnostica o de manejo, un hallazgo esperado o un diagnostico de trabajo) a partir de informacion parcial del caso.

La relevancia del modelo radica en su metodo de alineamiento: se entrena con GRPO (Group Relative Policy Optimization) sobre 18.581 puntos de decision extraidos de informes de casos reales, usando como recompensa una rubrica de cuatro criterios (correcto, especifico, fundamentado y completo) evaluada por un juez LLM externo (DeepSeek). En la particion de test de MedUPSQA alcanza un 66,7 % de exactitud en 0-shot, por encima del modelo base Qwen3.6-27B (55,2 %) y de la variante SFT (59,6 %), lo que lo convierte en una referencia para estudiar alineamiento en razonamiento clinico con informacion parcial.

El checkpoint publicado es el `checkpoint-800`, seleccionado por exactitud de validacion, y se distribuye como adaptador PEFT en safetensors con un tamano de repositorio de 1,3 GB. El modelo esta orientado exclusivamente a investigacion y no cuenta con validacion clinica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16, alfa 64) sobre un modelo de lenguaje causal Qwen3.6-27B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base es de 27B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenado en bf16; el adaptador se distribuye en safetensors) |
| Idiomas soportados | Ingles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (PEFT/LoRA), libreria `peft` |
| Modelo base | Qwen/Qwen3.6-27B |
| Checkpoint | checkpoint-800 (seleccionado por exactitud de validacion) |
| Precision de entrenamiento | bf16 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alfa 64 acoplado a Qwen/Qwen3.6-27B, un transformer causal de 27.000 millones de parametros. El adaptador no introduce cambios estructurales en el modelo base: modifica los pesos mediante matrices de bajo rango entrenadas con la libreria TRL y el algoritmo GRPO. En cada prompt se muestrean 8 completaciones y se aplica una penalizacion KL frente al modelo base congelado, durante una unica epoca.

El conjunto de entrenamiento es la particion de entrenamiento de MedUPSQA, con 18.581 puntos de decision procedentes de informes de casos reales. La recompensa se calcula con una rubrica de cuatro criterios (correcto, especifico, fundamentado y completo) puntuada por un juez LLM externo (DeepSeek). El prompt de sistema indicado en la model card pide razonar brevemente dentro de etiquetas think y emitir la respuesta final envuelta en etiquetas `final_answer`. Como innovacion destacable, el entrenamiento se realiza sobre puntos intermedios de la trayectoria del paciente y no sobre etiquetas de diagnostico final, lo que alinea el modelo con la prediccion del siguiente paso clinico.

## Capacidades

- Generacion de texto en ingles con razonamiento clinico bajo informacion parcial.
- Prediccion del siguiente paso registrado en un caso clinico: accion diagnostica o de manejo, hallazgo esperado o diagnostico de trabajo.
- Modo de razonamiento explicito mediante etiquetas think, seguido de una respuesta final delimitada con etiquetas `final_answer`.
- Razonamiento multi-paso orientado a la resolucion de casos clinicos poco frecuentes.
- Capacidad de seguir instrucciones mediante plantilla de chat (`apply_chat_template`).
- No se documenta soporte de tool calling, function calling, vision, audio ni agentes autonomos.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Investigacion en razonamiento clinico con informacion parcial: el modelo permite reproducir y ampliar experimentos de prediccion del siguiente paso sobre MedUPSQA, comparando alineamiento GRPO frente a SFT sobre los mismos pares de datos.
- Evaluacion de metodos de alineamiento: sirve como referencia para estudiar el efecto de GRPO con recompensa por rubrica LLM en dominios medicos, ya que la model card reporta resultados de SFT y GRPO sobre el mismo modelo base.
- Generacion de conjuntos de datos sinteticos de pasos clinicos: puede utilizarse para proponer acciones diagnosticas o de manejo en casos de estudio y construir corpus de entrenamiento o evaluacion, siempre con revision posterior.
- Benchmarking de modelos medicos: el adaptador permite medir la brecha entre modelos de pesos abiertos y modelos frontera en tareas de razonamiento clinico, con intervalos de confianza por bootstrap agrupado por caso.
- Analisis de sesgos en informes de casos: al estar entrenado sobre casos publicados, puede emplearse para estudiar sesgos de publicacion, geograficos y demograficos en la prediccion de decisiones clinicas.
- Prototipado de asistentes de razonamiento clinico en entornos de investigacion: integrado via PEFT y transformers, permite experimentar con prompts de sistema y estrategias de muestreo (temperatura 0,6, top-p 0,95, top-k 20) antes de validar cualquier aproximacion con clinicos.

## Benchmarks y rendimiento

Exactitud (%) en la particion de test de MedUPSQA con el juez de equivalencia DeepSeek e intervalos de confianza del 95 % por bootstrap agrupado por caso (tabla 2 del articulo):

| Modelo | 0-shot | 5-shot |
|---|---|---|
| Qwen3.5-397B-A17B | 53,2 [50,7; 55,6] | 47,0 [44,5; 49,5] |
| Qwen3.6-27B | 55,2 [52,9; 57,6] | 51,1 [48,6; 53,7] |
| Qwen3.5-9B | 47,2 [44,7; 49,8] | 42,4 [40,0; 44,8] |
| HuatuoGPT-3-8B | 37,8 [35,3; 40,3] | 39,8 [37,5; 42,0] |
| MedReason-8B | 35,9 [33,6; 38,2] | 32,1 [30,1; 34,2] |
| GPT-5.6 sol | 60,4 [57,8; 63,2] | 60,4 [58,3; 62,4] |
| GPT-5.6 luna | 61,2 [58,4; 63,9] | 59,1 [57,2; 60,1] |
| MedUPS-Qwen3.6-27B-SFT | 59,6 [57,1; 62,1] | 58,4 [55,9; 60,8] |
| MedUPS-Qwen3.6-27B (GRPO, este modelo) | 66,7 [64,3; 69,1] | 59,9 [57,4; 62,4] |
| MedUPS-Qwen3.5-9B-SFT | 55,6 [53,0; 58,1] | 53,2 [50,7; 55,7] |
| MedUPS-Qwen3.5-9B (GRPO) | 57,8 [55,2; 60,3] | 52,2 [49,6; 54,7] |
| MedUPS-HuatuoGPT-3-8B-SFT | 50,0 [47,6; 52,4] | 48,8 [46,5; 51,2] |
| MedUPS-HuatuoGPT-3-8B (GRPO) | 44,4 [42,0; 46,8] | 47,4 [44,9; 49,7] |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general, un modelo base de 27B en bf16 requiere del orden de 54 GB solo para pesos, mas memoria para el adaptador LoRA y la cache KV; en cuantizacion de 8 bits o 4 bits las necesidades se reducen aproximadamente a la mitad y a un cuarto respectivamente, pero la model card no documenta cuantizaciones probadas.
- GPU recomendadas: no disponible. El ejemplo de la model card usa `device_map="auto"` con `torch_dtype=torch.bfloat16`, lo que sugiere despliegue multi-GPU en tarjetas de gama alta tipo A100 o H100 para precision completa.
- Cabe en GPU de consumo: no disponible. El modelo base de 27B no cabe en una RTX 4090 de 24 GB en bf16; solo seria posible con cuantizaciones agresivas no documentadas por el autor.
- Opciones de despliegue: `transformers` combinado con `peft` (`PeftModel.from_pretrained`) segun el ejemplo oficial. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MedUPSQA 0-shot (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedUPS-Qwen3.6-27B (GRPO, este modelo) | Adaptador LoRA sobre 27B | No disponible | 66,7 | No disponible | Hugging Face (24 descargas, 1 like) |
| MedUPS-Qwen3.6-27B-SFT | Adaptador sobre 27B | No disponible | 59,6 | No disponible | Coleccion MedUPS en Hugging Face |
| Qwen3.6-27B (base) | 27B | No disponible | 55,2 | No disponible | Hugging Face |
| MedUPS-Qwen3.5-9B (GRPO) | Adaptador sobre 9B | No disponible | 57,8 | No disponible | Coleccion MedUPS en Hugging Face |
| HuatuoGPT-3-8B | 8B | No disponible | 37,8 | No disponible | Hugging Face |
| MedReason-8B | 8B | No disponible | 35,9 | No disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo no esta validado clinicamente y no debe usarse para diagnostico, decisiones de tratamiento ni fines orientados al paciente; su uso previsto es exclusivamente de investigacion.
- El entrenamiento y la evaluacion dependen de un juez LLM (DeepSeek); ningun clinico ha validado las salidas del modelo.
- La referencia de cada punto de decision es el paso que registro el informe de caso publicado a continuacion, que es una accion defendible pero no necesariamente la unica ni la optima.
- Los casos de entrenamiento proceden de informes de casos publicados, que sobrerrepresentan presentaciones inusuales y diagnosticamente resueltas, e introducen sesgos de publicacion, geograficos y demograficos.
- La licencia no esta disponible en la informacion proporcionada, por lo que no puede confirmarse si se permite el uso comercial.
- El soporte de idiomas se limita al ingles segun la model card.
- La longitud de contexto y las opciones de cuantizacion no estan documentadas.
- El repositorio tiene un uso muy bajo (24 descargas, 1 like) y el modelo base Qwen3.6-27B no dispone de datos verificados en esta ficha.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/oriel9p/MedUPS-Qwen36-27B-GRPO-Midstream
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Codigo: https://github.com/nadavlab/MedUPS
- Coleccion MedUPS (dataset y modelos): https://huggingface.co/collections/oriel9p/medups
- Articulo: https://arxiv.org/abs/2608.01012 (AAAI 2027)
