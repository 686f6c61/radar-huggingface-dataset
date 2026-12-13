# Son-Of-Zeus/Nemotron-8B-WSP-SFT

## Resumen

Nemotron-8B-WSP-SFT es un adaptador LoRA de tipo SFT (supervised fine-tuning) publicado por el usuario Son-Of-Zeus sobre el modelo base nvidia/Nemotron-Orchestrator-8B. El adaptador entrena al modelo para una tarea muy concreta: generar codigo Python capaz de editar los pesos de otra red neuronal a partir de ejemplos de sonda (probe examples) y algebra lineal, una tecnica que el autor denomina "weight-space programming" (WSP) y que se ejecuta sin gradientes. El adaptador se entreno con la herramienta Halo 1.3.0 en el marco de la White Circle Halo Competition.

Se trata de un adaptador PEFT (LoRA con rank 64 y alpha 128) de aproximadamente 0,3 GB, no de un modelo completo. Requiere cargarse sobre el checkpoint concreto de Nemotron-Orchestrator-8B indicado en la model card y usar el tokenizer de ese modelo base. El entrenamiento uso 885 demostraciones scriptadas con un split de validacion del 5 %, learning rate de 0,0001 y semilla 42; corresponde al epoch 2 del SFT v3, paso 106.

Su relevancia es acotada pero especifica: demuestra que un modelo de 8B puede aprender a escribir programas que manipulan pesos de redes mediante tecnicas de algebra lineal, un nicho de investigacion en interpretabilidad y edicion de modelos. No obstante, es un artefacto de competicion con cero descargas y sin benchmarks publicados mas alla de la evaluacion interna de episodios del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Nemotron-Orchestrator-8B |
| Parametros totales | No disponible (adaptador de ~0,3 GB; el modelo base es de 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA License (other, license_name: nvidia) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rank 64 y alpha 128 aplicado sobre nvidia/Nemotron-Orchestrator-8B, un transformer de 8B parametros. El entrenamiento se realizo con Halo 1.3.0 mediante SFT supervisado (no RLHF ni DPO en esta fase), usando 885 demostraciones scriptadas del dataset Son-Of-Zeus/halo-wsp-py-v4, con un 5 % reservado para validacion, learning rate de 0,0001 y semilla 42. La receta concreta es `editor/wsp_py/jobs/sft_orchestrator_wsp_py_v3.yaml`, correspondiente al epoch 2 (paso 106) del SFT v3.

La innovacion tecnica del proyecto es la tarea en si: el modelo aprende a generar codigo Python que edita los pesos de otra red a partir de ejemplos de sonda y operaciones de algebra lineal, sin usar gradientes en la edicion. Segun la model card, este adaptador se fusiono en el backbone antes de entrenar un adaptador GRPO separado (checkpoint 64), lo que indica un pipeline de dos fases: SFT para la habilidad base y GRPO para refinamiento posterior. No se detallan la composicion del dataset ni el numero de tokens de entrenamiento.

## Capacidades

- Generacion de codigo Python orientado a manipulacion de pesos de redes neuronales mediante algebra lineal y ejemplos de sonda.
- Razonamiento de tipo multi-step para resolver episodios de "weight-space programming" (edicion de pesos sin gradientes).
- Capacidad de orquestacion heredada del modelo base Nemotron-Orchestrator-8B (orientado a tareas de orquestacion de agentes, segun el nombre del checkpoint base).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible para este adaptador.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: ninguna adicional documentada (sin vision ni audio); el foco es la generacion de scripts de edicion de pesos.

## Casos de uso

- Investigacion en interpretabilidad y edicion de modelos: usar el adaptador para generar scripts que modifiquen pesos de una red objetivo a partir de pares entrada-salida de sonda, acelerando experimentos de edicion sin reentrenamiento.
- Prototipado de tecnicas de weight-space programming: servir de base reproducible (receta y dataset publicos) para que otros equipos repliquen o extiendan el enfoque WSP sobre Nemotron.
- Generacion automatizada de codigo de algebra lineal: producir rutinas Python que resuelvan sistemas de ecuaciones derivados de ejemplos de sonda, utiles en laboratorios de aprendizaje automatico.
- Educacion e investigacion docente: ilustrar como un modelo de 8B puede aprender una tarea tecnica estrecha mediante SFT con pocas demostraciones (885 ejemplos).
- Punto de partida para fine-tuning posterior: al ser un adaptador LoRA fusionable, puede combinarse con el backbone y usarse como inicializacion para fases de RL (como el GRPO del propio proyecto).
- Evaluacion comparativa de pipelines SFT frente a SFT+GRPO: el ecosistema del proyecto (adaptador SFT, backbone fusionado y checkpoint GRPO) permite estudiar el impacto de cada fase en una tarea concreta.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Contexto |
|---|---|---|
| Episodios resueltos (adaptador SFT) | 251 de 354 con task reward >= 0,95 | Comparacion de tres etapas del autor |
| Evaluacion final emparejada | Original NVIDIA vs GRPO checkpoint 64 | Resultado numerico no disponible en la informacion |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos son la evaluacion interna de episodios del autor, que no es directamente comparable con benchmarks publicos.

## Requisitos de hardware

- El adaptador pesa ~0,3 GB, pero requiere cargar el modelo base Nemotron-Orchestrator-8B (8B parametros) para inferencia.
- VRAM estimada para el modelo base en FP16: aproximadamente 16 GB; en cuantizacion de 8 bits, ~8-9 GB; en 4 bits, ~5-6 GB (estimaciones orientativas, no confirmadas para este checkpoint).
- GPU recomendadas: A100 40/80 GB o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) suficiente para FP16 del modelo base; RTX 3090/4080 (16-24 GB) viables con cuantizacion.
- Cabe en GPU de consumo (RTX 4090, 3090) con cuantizacion; en FP16 requiere al menos 16 GB.
- Opciones de despliegue: PEFT + transformers (carga del adaptador), vLLM o TGI para el modelo fusionado; llama.cpp/Ollama solo si se dispone de una version GGUF del modelo fusionado (no disponible en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-8B-WSP-SFT (este) | Adaptador sobre 8B | No disponible | LoRA SFT | NVIDIA License | Hugging Face, 0 descargas |
| nvidia/Nemotron-Orchestrator-8B | 8B | No disponible | Modelo base completo | NVIDIA License | Hugging Face (oficial) |
| Son-Of-Zeus/Nemotron-8B-WSP-SFT-Merged | 8B | No disponible | Backbone fusionado | NVIDIA License | Hugging Face |
| Son-Of-Zeus/Nemotron-8B-Weight-Space-Programming | Adaptador sobre 8B | No disponible | LoRA GRPO checkpoint 64 | NVIDIA License | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada; la unica comparacion interna es la evaluacion emparejada original vs GRPO checkpoint 64, cuyo resultado numerico no se detalla.

## Limitaciones y advertencias

- Es un artefacto de competicion con cero descargas y cero likes; no hay evidencia de uso en produccion ni validacion externa.
- Solo es valido cargado sobre el checkpoint exacto de nvidia/Nemotron-Orchestrator-8B indicado; usar otro checkpoint o tokenizer puede romper el adaptador.
- La tarea entrenada es muy estrecha (generacion de codigo de edicion de pesos); el rendimiento en tareas generales de lenguaje no esta documentado y probablemente herede el del modelo base sin mejoras.
- Riesgo de alucinacion en el codigo generado: la model card advierte explicitamente de ejecutar el Python generado solo en un entorno desechable y sin credenciales.
- Licencia NVIDIA: restricciones de uso comercial segun los terminos de NVIDIA License aplicables a los pesos base y sus derivados; revisar el archivo LICENSE antes de cualquier uso.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue especifico.
- No hay benchmarks estandar publicados; las cifras de episodios resueltos provienen de la evaluacion interna del autor y no son verificables de forma independiente.
- Longitud de contexto y requisitos de cuantizacion no especificados para este adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Son-Of-Zeus/Nemotron-8B-WSP-SFT
- Modelo base: https://huggingface.co/nvidia/Nemotron-Orchestrator-8B/tree/26df4b9aad5abdc5b7871ee4c71063ce888feb26
- Demo interactiva y writeup: https://halotrifecta.lovable.app/
- Checkpoint GRPO v4 (64): https://huggingface.co/Son-Of-Zeus/Nemotron-8B-Weight-Space-Programming
- Backbone SFT fusionado: https://huggingface.co/Son-Of-Zeus/Nemotron-8B-WSP-SFT-Merged
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/Son-Of-Zeus/halo-wsp-py-v4
- Licencia NVIDIA: archivo LICENSE en el repositorio del modelo
