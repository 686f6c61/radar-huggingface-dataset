# patrickamadeus/alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.4000.5234

## Resumen

`patrickamadeus/alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.4000.5234` es un fine-tune completo de `meta-llama/Llama-3.2-3B-Instruct` orientado a tareas de agente en el entorno ALFWorld (tareas domesticas de TextWorld). Lo publica el usuario de Hugging Face patrickamadeus como parte del proyecto `imagined-experience`, un experimento de investigacion sobre modelos del mundo (world models) aplicados a planificacion de agentes. El checkpoint corresponde al paso 4.000 de un plan de 5.234 pasos, por lo que es una instantanea intermedia y no el modelo final de la ejecucion.

El entrenamiento combina dos fases: primero, 59.495 filas de tipo world model que mapean (estado, accion) a la siguiente observacion, mezclando transiciones expertas reales con alternativas generadas por el propio Llama-3.2-3B-Instruct mediante un procedimiento denominado MemoSim r2; despues, 21.335 filas expertas de ALFWorld (`osunlp/early-experience`, `alfworld/expert_sft.jsonl`). El resultado reportado es una tasa de exito del 77,3 % en 128 episodios del split visto de ALFWorld.

Su relevancia es acotada pero concreta: es un ejemplo reproducible de como un modelo de 3.600 millones de parametros puede adaptarse con SFT completo a un dominio de agentes textuales, con configuracion de entrenamiento, hashes de dataset y convencion de nombres documentados. No es un modelo de proposito general ni una alternativa a los instructivos lanzados por laboratorios; es un artefacto de investigacion con un unico caso de uso bien delimitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), fine-tune completo de `meta-llama/Llama-3.2-3B-Instruct` |
| Parametros totales | 3.606.752.256 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento); la ventana nativa del modelo base no se detalla en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el repo solo contiene pesos en safetensors; no se publican versiones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponibles (la model card no declara idiomas; hereda el comportamiento del modelo base) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (tamano del repo: 7,2 GB) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct sin modificaciones estructurales: un transformer decoder-only con atencion por grupos de consultas, RoPE y normalizacion RMSNorm, ajustado con SFT completo (no LoRA ni adaptadores). El entrenamiento se hizo con LlamaFactory en precision bf16, optimizador paged AdamW de 8 bits, tasa de aprendizaje 1e-5 con planificador coseno y un 3 % de warmup por fase, longitud maxima de 4.096 tokens, semilla 0 y tamano de lote efectivo de 16 filas por paso de optimizador.

La fase 1 (`WM.3719.3719`) cubre 59.495 filas de world model, es decir, pares (estado, accion) con la siguiente observacion como objetivo, y completa una epoca exacta en 3.719 pasos. Las filas combinan transiciones expertas con la observacion real siguiente y transiciones alternativas propuestas por Llama-3.2-3B-Instruct mediante MemoSim r2, un procedimiento que segun la model card emplea Qwen3.8-27B-FP8 con memoria completa. La fase 2 (`IL.4000.5234`) parte de los pesos de la fase 1 y entrena sobre 21.335 filas expertas de ALFWorld durante 3 epocas; el checkpoint publicado es una instantanea en el paso 4.000 de los 5.234 previstos, es decir, aproximadamente el 76 % del plan de la segunda fase. El estado del optimizador no se publica; el directorio `resume/` del repo contiene la configuracion exacta, los hashes de los datasets y el commit de git.

## Capacidades

- Generacion de texto y razonamiento en el dominio de tareas domesticas de ALFWorld: interpretar observaciones, elegir acciones y encadenar pasos hacia un objetivo.
- Modelado de transiciones: la fase de world model entrena al modelo para predecir la siguiente observacion dado un estado y una accion, lo que permite usarlo como simulador interno de entorno.
- Razonamiento multi-paso orientado a agentes: la evaluacion se realiza con 50 pasos por episodio, lo que exige mantener coherencia a lo largo de una trayectoria.
- Capacidades heredadas del modelo base (Llama 3.2 3B Instruct): generacion de codigo, matematicas basicas, resumen y conversacion general, aunque no han sido evaluadas ni reforzadas en este fine-tune.
- Soporte multilingue: no disponible; la model card no documenta idiomas y el entrenamiento se hizo sobre datos en ingles de ALFWorld.
- Tool calling y function calling: no disponible; no se documenta ningun formato de llamada a herramientas.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Evaluacion de agentes en ALFWorld: el modelo sirve como politica de referencia para reproducir el resultado de 77,3 % de exito en 128 episodios del split visto con semillas 1000+, temperatura 0,4 y 50 pasos, lo que permite comparar variantes de entrenamiento bajo un protocolo fijo.
- Simulador de entorno para planificacion: gracias a la fase de world model, el modelo puede predecir la siguiente observacion tras una accion candidata, lo que permite hacer rollouts internos antes de ejecutar en el entorno real.
- Investigacion sobre imaginacion y experiencia: el checkpoint es un punto de comparacion para el brazo IWM del proyecto `imagined-experience`, util para medir el efecto de anadir filas de world model frente a entrenar solo con filas expertas.
- Generacion de datos sinteticos de trayectorias: el modelo puede proponer transiciones alternativas que, filtradas, alimenten nuevas rondas de entrenamiento, tal como se hizo con MemoSim r2 en la fase 1.
- Analisis de estabilidad del entrenamiento: al ser una instantanea en el paso 4.000 de 5.234, permite estudiar la curva de aprendizaje y el efecto de continuar el SFT sobre filas expertas.
- Prototipado de agentes textuales en entornos de tipo TextWorld: con 3.600 millones de parametros y contexto de 4.096 tokens, es viable ejecutarlo en una unica GPU de consumo para iterar rapidamente sobre prompts y politicas.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ALFWorld, split visto | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4 | 77,3 % de exito (pesos en el paso 4.000 de 5.234) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Tampoco se aportan resultados del modelo base ni de la ablacion sin world model, por lo que no es posible cuantificar la ganancia atribuible a la fase 1.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo de pesos, mas cache KV; con contexto de 4.096 tokens y lotes pequenos, el consumo realista se situa en torno a 9-11 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4-5 GB de pesos; en 4 bits, alrededor de 2,5-3 GB. No se publican versiones cuantizadas en el repo, por lo que habria que generarlas con herramientas externas.
- GPU recomendadas: A100 40 GB, H100, L40S o A10G para servicio con lotes concurrentes; RTX 4090 o RTX 3090 para inferencia en bf16 con un solo usuario.
- GPU de consumo: cabe en tarjetas con 12 GB o mas en bf16 (RTX 3060 12 GB, RTX 4070, RTX 4080) y en tarjetas de 8 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con `AutoModelForCausalLM`; al ser un fine-tune de Llama 3.2 3B, los formatos GGUF generados con llama.cpp son compatibles.
- Latencia y throughput: no disponibles; la model card no reporta mediciones de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (alfworld_Llama-3.2-3B_IWMmemosim, paso 4.000) | 3,6 B | 4.096 tokens en entrenamiento | 77,3 % de exito (128 episodios, split visto) | llama3.2 | Hugging Face, safetensors |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens | no disponible en la informacion proporcionada | llama3.2 | Hugging Face, safetensors |
| Qwen3.8-27B-FP8 (mencionado como generador de alternativas en MemoSim r2) | 27 B (aprox.) | no disponible | no disponible | no disponible | no disponible |
| Modelos SFT sobre `osunlp/early-experience` alfworld/expert_sft.jsonl | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa es limitada: no se dispone de resultados de ALFWorld para el modelo base ni para otros fine-tunes del mismo dataset en la informacion proporcionada, por lo que la cifra de 77,3 % no puede contextualizarse frente a alternativas.

## Limitaciones y advertencias

- Es una instantanea intermedia: los pesos corresponden al paso 4.000 de 5.234 de la segunda fase, por lo que el rendimiento final del plan de entrenamiento puede diferir.
- Dominio estrecho: el entrenamiento se limita a ALFWorld y a transiciones de world model derivadas de ese entorno; el comportamiento fuera de tareas domesticas de TextWorld no esta caracterizado y puede degradar las capacidades generales del modelo base.
- Riesgo de alucinacion en observaciones simuladas: la fase de world model predice observaciones, y las alternativas generadas por el propio modelo pueden introducir transiciones inexistentes en el entorno real.
- Idiomas no documentados: no hay evaluacion multilingue y los datos de entrenamiento estan en ingles.
- Licencia Llama 3.2 Community License: permite uso comercial bajo condiciones, pero impone obligaciones de atribucion, politica de uso aceptable y, para titulares con mas de 700 millones de usuarios mensuales, requisitos adicionales; conviene revisar el texto completo antes de desplegar en produccion.
- Sin cuantizaciones oficiales ni resultados de benchmarks generales: no hay datos de MMLU, HumanEval ni GSM8K que permitan estimar el impacto del fine-tune en capacidades generales.
- Reproducibilidad parcial: el estado del optimizador no se publica y el checkpoint es intermedio; la configuracion, los hashes de dataset y el commit de git estan en el directorio `resume/` del repo.
- Sin pipeline declarado en el Hub: la inferencia requiere cargar el modelo manualmente con transformers o convertirlo a GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.4000.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset de filas expertas: https://huggingface.co/datasets/osunlp/early-experience (archivo `alfworld/expert_sft.jsonl`)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
