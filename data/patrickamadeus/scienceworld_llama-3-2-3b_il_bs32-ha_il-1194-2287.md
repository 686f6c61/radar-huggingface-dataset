# patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32-hA_IL.1194.2287

## Resumen

scienceworld_Llama-3.2-3B_IL_bs32-hA_IL.1194.2287 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, desarrollado por el usuario patrickamadeus. El modelo está especializado en el entorno de agentes ScienceWorld, un benchmark de razonamiento cientifico interactivo donde un agente debe completar tareas experimentales mediante acciones textuales. El entrenamiento se ha realizado mediante aprendizaje por imitacion (imitation learning o SFT) sobre trayectorias expertas, no mediante RLHF ni DPO.

El modelo resuelve el problema de la adaptacion de un LLM generalista de 3.600 millones de parametros a un dominio de agente con acciones estructuradas y observaciones de estado. Su relevancia radica en que demuestra que un ajuste fino de bajo coste sobre un modelo pequeno puede alcanzar un 70,0% de exito en las 200 partidas de test de ScienceWorld segun AgentGym, un resultado competitivo para la categoria de 3B en tareas de agentes.

Arquitectura transformer decoder-only de Llama 3.2, con 3.606.752.256 parametros y una longitud de contexto de entrenamiento de 4.096 tokens. El repositorio ocupa 7,2 GB en safetensors y la licencia es llama3.2. El checkpoint publicado corresponde al paso 1.194 de un schedule de 2.287 pasos, es decir, una instantanea a mitad de entrenamiento (1,00 epochs sobre 38.119 filas expertas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors compatible con cuantizacion estandar (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | no disponible (heredados del modelo base Llama 3.2, sin evaluacion especifica) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso con atencion causal estandar. El ajuste es un full fine-tune realizado con LlamaFactory SFT, con learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precision bf16, optimizador paged AdamW de 8 bits, longitud maxima de 4.096 tokens y semilla 0. No se aplican tecnicas de atencion lineal, decodificacion especulativa ni modulos MoE.

Los datos de entrenamiento son 38.119 trayectorias expertas de ScienceWorld, con una muestra por estado y las respuestas previas reducidas a la accion. El batch efectivo es de 32 filas por paso, y un paso equivale a una actualizacion del optimizador. El schedule total es de 2.287 pasos (1,00 epoch sobre las 38.119 filas); el checkpoint publicado es una instantanea en el paso 1.194, por lo que el entrenamiento no esta finalizado. La tarea es aprendizaje por imitacion sobre pares (estado, accion), sin refuerzo ni preferencias humanas.

## Capacidades

- Generacion de texto y razonamiento en el dominio de tareas cientificas interactivas de ScienceWorld.
- Seleccion de acciones de agente a partir de observaciones de estado textuales (imitacion de politicas expertas).
- Razonamiento multi-paso dentro de episodios de hasta 30 rondas (configuracion de evaluacion).
- Capacidades heredadas del modelo base Llama-3.2-3B-Instruct: generacion de texto general, codigo basico y matematicas elementales, no evaluadas en esta ficha.
- Soporte de tool calling y function calling: no documentado en la model card; heredado potencialmente del base Instruct, sin verificacion.
- Capacidades multilingues: no documentadas; el entrenamiento especifico es en ingles (ScienceWorld).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Evaluacion de agentes en entornos simulados: el modelo actua como politica de agente en ScienceWorld, recibiendo el estado textual del entorno y emitiendo la siguiente accion; es adecuado porque ha sido entrenado especificamente sobre pares (estado, accion) de ese benchmark.
- Investigacion en aprendizaje por imitacion: sirve como linea base reproducible para comparar tecnicas de SFT sobre trayectorias expertas, dado que el nombre del checkpoint documenta batch, pasos y epochs de forma explicita.
- Prototipado de agentes cientificos: permite experimentar con bucles de razonamiento de hasta 30 rondas en tareas de laboratorio simulado sin coste de modelos grandes.
- Generacion de datos sinteticos de trayectorias: puede utilizarse para producir rollouts de agente que luego se filtren y reutilicen en entrenamiento de modelos mayores.
- Benchmarking de infraestructura de agentes: util para validar pipelines de evaluacion tipo AgentGym con un modelo de 3B que cabe en una sola GPU consumer.
- Educacion e investigacion docente: como ejemplo practico de ajuste fino de Llama 3.2 para tareas de agente con acciones estructuradas y contexto de 4.096 tokens.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| ScienceWorld (AgentGym, 200 partidas de test y 139 no vistas) | Tasa de exito | 70,0 | 30 rondas, temperatura 0,4, pesos en el update 1.194 de 2.287 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones numericas con modelos similares.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica unos 9-12 GB para inferencia con contexto de 4.096 tokens.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 4 GB de pesos; en 4 bits, alrededor de 2 GB.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluacion a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia comoda en bf16.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso en GPUs de 8-12 GB con cuantizacion a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con safetensors; para cuantizacion, conversion a GGUF o AWQ/GPTQ mediante herramientas externas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ScienceWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_IL (este modelo) | 3,6B | 4.096 | 70,0 de exito (AgentGym, 200 partidas) | llama3.2 | Hugging Face, 42 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128K (nominal) | no disponible en esta ficha | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de agente especificos para ScienceWorld de mayor tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint publicado es una instantanea a mitad de entrenamiento (paso 1.194 de 2.287), por lo que el rendimiento final del schedule completo puede diferir del 70,0 reportado.
- El modelo esta especializado en ScienceWorld; su rendimiento fuera de ese entorno no esta evaluado y probablemente degrade respecto al base Instruct.
- Riesgo de alucinacion: inherente a los LLM; en tareas de agente puede manifestarse como acciones invalidas o no reconocidas por el entorno.
- Sesgos conocidos: no documentados en la model card; hereda los sesgos del modelo base Llama 3.2, sin evaluacion especifica.
- Limitaciones de idioma: el entrenamiento especifico es en ingles (ScienceWorld); no hay evaluacion multilingue.
- Restricciones de licencia: licencia llama3.2, que impone condiciones de uso comercial y requisitos de atribucion; revisar los terminos de la licencia Llama 3.2 antes de uso en produccion.
- Contexto limitado a 4.096 tokens en entrenamiento, inferior a la ventana nominal del base; no apto para tareas que requieran contexto largo.
- Uso en produccion: no recomendado como modelo generalista; su valor es como politica de agente especializada o como objeto de estudio.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32-hA_IL.1194.2287
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- ScienceWorld (benchmark): https://github.com/allenai/scienceworld
- AgentGym (framework de evaluacion): https://github.com/WooooDyy/AgentGym
- LlamaFactory (herramienta de SFT): https://github.com/hiyouga/LLaMA-Factory
