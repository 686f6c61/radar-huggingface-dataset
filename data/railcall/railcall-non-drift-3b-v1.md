# RailCall/railcall-non-drift-3b-v1

## Resumen

RailCall-Non-Drift-3B-v1 es un ajuste fino (fine-tuning) del modelo Qwen2.5-Coder-3B-Instruct desarrollado por RailCall, un proyecto orientado a asistentes locales para Apple Silicon. El modelo se presenta como un especialista ligero de 3.000 millones de parametros enfocado en aritmetica exacta con BigInt en centimos, generacion de patrones seguros frente a ReDoS, produccion de AST y HTML validos, y adherencia estricta a instrucciones (lo que el autor denomina "non-drift", es decir, sin desviacion del objetivo original de la tarea).

El ajuste se realizo con MLX LoRA sobre Apple Silicon, con 150 iteraciones y 3,326 millones de parametros entrenables, partiendo de un conjunto de 263 ejemplos verificados por un oraculo (237 de entrenamiento y 26 de validacion). La perdida de validacion paso de 0,928 en la iteracion 1 a 0,453 en la 150, una reduccion del 51,2 %. El modelo se distribuye en formato safetensors fusionado (fused) y esta pensado para ejecutarse en local con la libreria MLX.

Es relevante ahora porque representa una tendencia de micro-especializacion: en lugar de competir en capacidades generales, el modelo apunta a tareas deterministas y verificables donde un modelo pequeno con datos curados puede ofrecer un comportamiento mas predecible que un modelo grande. Su licencia Apache 2.0 y su tamano lo hacen accesible para desarrollo en portatiles con chip Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste LoRA fusionado |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion via MLX, no documentada por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (fused, libreria mlx) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-Coder-3B-Instruct, con atencion causal estandar y sin modificaciones estructurales. El autor no documenta cambios en la arquitectura base; el ajuste se limita a un LoRA fusionado sobre los pesos originales. El entrenamiento se realizo con MLX LoRA en Apple Silicon, con 150 iteraciones y 3.326.000 parametros entrenables, lo que supone una fraccion minima del total del modelo.

El dataset de ajuste consta de 263 ejemplos deduplicados, todos verificados por un oraculo con puntuacion igual o superior a 95/100, divididos en 237 de entrenamiento y 26 de validacion. La perdida de validacion descendio de 0,928 a 0,453 en 150 iteraciones. El autor declara un coste de entrenamiento de 0,00 dolares (uso de hardware local). No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. La innovacion principal declarada es el caracter "non-drift" del ajuste: los ejemplos estan filtrados para que el modelo mantenga la instruccion exacta sin derivar hacia respuestas genericas, algo relevante en tareas de routing y generacion determinista.

## Capacidades

- Generacion de texto y codigo en ingles, con enfasis en JavaScript y aritmetica exacta mediante BigInt (calculos en centimos, impuestos, redondeos).
- Generacion de patrones seguros frente a ReDoS (expresiones regulares con complejidad controlada).
- Produccion de AST y HTML validos, orientada a pipelines de generacion y validacion estructural.
- Adherencia estricta a instrucciones ("non-drift"), pensada para tareas de routing de LLM y clasificacion de intenciones.
- Soporte de conversacion multi-turno (pipeline text-generation, tags conversational).
- Capacidad de tool calling / function calling: no documentada explicitamente por el autor; heredada potencialmente del modelo base, pero no verificada en la model card.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales: modo de razonamiento extendido, vision o audio no documentados.

## Casos de uso

- Routing de LLM en local: el modelo puede clasificar peticiones y decidir a que modelo o herramienta derivar, aprovechando su enfoque "non-drift" para mantener la intencion original sin desviarse. Adecuado por su tamano reducido y su entrenamiento en adherencia estricta.
- Calculo financiero exacto: generacion de funciones en JavaScript con BigInt para calcular importes en centimos, impuestos y redondeos sin errores de coma flotante. El modelo fue ajustado especificamente con ejemplos verificados de este tipo.
- Generacion de expresiones regulares seguras: produccion de patrones ReDoS-safe para validacion de formularios, parseo de logs o filtros de entrada en aplicaciones web, reduciendo el riesgo de denegacion de servicio por backtracking.
- Generacion y validacion de HTML/AST: creacion de fragmentos HTML o arboles sintacticos validos en pipelines de renderizado o transformacion de codigo, con verificacion estructural previa a produccion.
- Asistente de codigo en el IDE para Apple Silicon: integracion via MLX en un portatil Mac para autocompletado y generacion de funciones pequenas, con un pico de memoria de 6,22 GB y sin dependencia de la nube.
- Evaluacion determinista de modelos: uso del conjunto non-drift-eval-100 para comparar la adherencia a instrucciones entre modelos pequenos en entornos de CI, aprovechando que el modelo fue entrenado sobre esa misma distribucion de tareas.
- Prototipado de agentes locales: al ejecutarse con MLX en hardware Apple, sirve como componente de bajo coste en flujos de agentes que requieren generacion de codigo y validacion estructural sin enviar datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta la evolucion de la perdida de validacion durante el ajuste (0,928 en la iteracion 1 a 0,453 en la 150) y un pico de memoria de inferencia de 6,22 GB en Apple Silicon. No hay datos de MMLU, HumanEval, GSM8K ni de la suite non-drift-eval-100 en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor reporta un pico de 6,22 GB en Apple Silicon con los pesos en safetensors sin cuantizar adicional. En GPUs NVIDIA, una estimacion razonable seria de 6 a 7 GB en FP16/BF16 para los 3.085 millones de parametros mas overhead.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4) mediante MLX, que es el entorno objetivo declarado. En el ecosistema NVIDIA, una RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o superiores serian suficientes; A100 y H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM en cuantizacion de 4 bits, y en 12 GB o mas en precision completa.
- Opciones de despliegue: MLX (mlx-lm) es la via documentada por el autor. No se documenta soporte oficial para vLLM, llama.cpp, Ollama o TGI, aunque al ser un modelo Qwen2 en safetensors podria convertirse a GGUF con herramientas externas, sin garantia del autor.
- Latencia y throughput estimados: no disponibles. El unico dato de rendimiento es el pico de memoria de 6,22 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RailCall-Non-Drift-3B-v1 | 3,09 B | no disponible | Especialista en codigo determinista y routing | Apache 2.0 | Hugging Face (MLX) |
| Qwen2.5-Coder-3B-Instruct | 3,09 B | 32.768 tokens (modelo base) | Codigo generalista | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | 1,54 B | 32.768 tokens (modelo base) | Codigo generalista, menor huella | Apache 2.0 | Hugging Face |
| CodeLlama-7B-Instruct | 6,74 B | 16.384 tokens | Codigo generalista | Llama 2 | Hugging Face |

La comparativa se limita a parametros, contexto y licencia, ya que no hay benchmarks publicados del modelo de RailCall. Frente a su modelo base, la diferencia principal es la especializacion en tareas verificables y el formato MLX; frente a alternativas mas grandes como CodeLlama-7B, la ventaja es el menor consumo de memoria y la licencia Apache 2.0, a costa de una capacidad general menor.

## Limitaciones y advertencias

- El ajuste se realizo sobre solo 263 ejemplos, lo que limita la generalizacion fuera de la distribucion de tareas del conjunto de entrenamiento.
- El modelo esta entrenado unicamente en ingles; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Riesgo de alucinacion en tareas fuera del dominio de especializacion (aritmetica BigInt, ReDoS, AST/HTML, routing); el autor no documenta evaluaciones de robustez.
- No se documentan sesgos conocidos, pero al derivar de Qwen2.5-Coder hereda los sesgos del corpus de entrenamiento del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo se distribuye sin evaluacion independiente.
- El soporte de tool calling, agentes y razonamiento multi-paso no esta verificado en la model card, aunque pueda heredarse del modelo base.
- La longitud de contexto no esta documentada; no se debe asumir la ventana de 32.768 tokens del modelo base sin verificacion.
- El despliegue esta orientado a MLX en Apple Silicon; el uso en otros entornos (vLLM, llama.cpp) requiere conversion no oficial y puede degradar el comportamiento.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RailCall/railcall-non-drift-3b-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Workspace del autor: https://railcall.ai
- Descargas de RailCall Desktop: https://railcall.ai/downloads/chat
- Space de demostracion: https://huggingface.co/spaces/RailCall/railcall
- Suite de evaluacion non-drift-eval-100: https://huggingface.co/datasets/RailCall/non-drift-eval-100
- Libreria MLX: https://github.com/ml-explore/mlx
