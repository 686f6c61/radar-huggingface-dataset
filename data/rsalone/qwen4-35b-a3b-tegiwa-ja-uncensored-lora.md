# rSalone/Qwen4-35B-A3B-Tegiwa-JA-uncensored-LoRA

## Resumen

Qwen4-35B-A3B-Tegiwa-JA-uncensored-LoRA es un adaptador LoRA (PEFT) publicado por el usuario rSalone sobre una variante "abliterated" del modelo Qwen4-35B-A3B. El adaptador se entrena sobre los pesos L4-35, una version del modelo oficial a la que se ha eliminado una direccion de rechazo en las capas 4 a 35, y anade dos mejoras principales: mayor cumplimiento de peticiones que el modelo original rechaza y una reduccion drastica del texto extranjero (no japones) en las respuestas en japones.

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura A3B del nombre. El adaptador tiene un tamano de repositorio practicamente nulo (0,0 GB) porque solo contiene los pesos LoRA: `adapter_model.safetensors` de 32,5 MB y `adapter_config.json` de 3,3 KB. El adaptador esta pensado para fusionarse con los pesos L4-35, no con los pesos oficiales.

La relevancia de esta ficha es doble: por un lado documenta un caso de fine-tuning LoRA muy ligero (8,1 millones de parametros entrenables, rango 16) sobre un modelo grande; por otro, ejemplifica las tecnicas de "abliteration" y desbloqueo de rechazos, con implicaciones eticas y legales que se detallan en la seccion de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B); adaptador LoRA sobre atencion estandar, atencion lineal y `lm_head` |
| Parametros totales | 35.000 millones (modelo base, segun nomenclatura A3B); adaptador LoRA: 8.110.080 parametros |
| Parametros activos | 3.000 millones (modelo base, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors (BF16); el modelo fusionado se ofrece en BF16 y en GGUF UD-Q8_K_XL |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF para el modelo fusionado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base Qwen4-35B-A3B, un transformer con mezcla de expertos. Segun la model card, el LoRA modifica 49 ubicaciones: 8 matrices de atencion estandar en las capas 31 y 35 (`q_proj`, `k_proj`, `v_proj`, `o_proj`), 40 matrices de atencion lineal en las capas 28-30, 32-34, 36 y 38 (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`) y la capa de salida `lm_head`. La configuracion PEFT es rango 16, `lora_alpha` 32 (escala alpha/r = 2), `lora_dropout` 0 y `base_model_name_or_path` nulo, por lo que hay que especificar el modelo base al cargar.

El entrenamiento se realizo durante 3 epocas sobre 2.301 conversaciones (version del paso 432), usando como pesos congelados la variante L4-35 en cuantizacion UD-Q8_K_XL. Los datasets declarados en las etiquetas son `llm-jp/llm-jp-4.1-thinking-sft-data`, `nvidia/Open-SWE-Traces` y `nebius/SWE-rebench-leaderboard-trajectories`, orientados a instrucciones en japones y a trazas de ingenieria de software. La innovacion principal no es arquitectonica sino de alineacion: la variante L4-35 elimina una direccion de rechazo en cada una de las capas 4 a 35 (96 tensores distintos respecto al oficial), y el LoRA refuerza el cumplimiento y reduce el texto no japones en las respuestas.

## Capacidades

- Generacion de texto y razonamiento en japones e ingles, con modo de pensamiento (etiquetas think) heredado del modelo base.
- Reduccion del texto extranjero en respuestas en japones: del 78,7 % al 16,8 % de respuestas con texto no japones sobre 97 prompts.
- Reduccion del numero de tokens de pensamiento: aproximadamente un 40 % menos en mediana en BigCodeBench-Hard, con diferencia significativa (test de signos, p < 0,01) tambien en IFEval y HLE.
- Mayor cumplimiento de peticiones: 173 de 240 peticiones cumplidas en HarmBench frente a 7 del modelo original.
- Generacion de codigo y resolucion de tareas de ingenieria de software, segun los datasets de entrenamiento (Open-SWE-Traces, SWE-rebench).
- Seguimiento de instrucciones (IFEval) y razonamiento de nivel avanzado (HLE), con rendimiento practicamente identico al modelo original.
- Soporte de tool calling: la model card menciona una tasa de coincidencia de nombres de funciones en tool calls, aunque no se pudo demostrar diferencia respecto al original.
- Capacidades multilingues limitadas a japones e ingles segun la declaracion del modelo.

## Casos de uso

- Generacion de codigo en produccion: el adaptador conserva el rendimiento del modelo base en BigCodeBench-Hard (29,3 % frente a 30,6 %) y reduce los tokens de pensamiento, lo que abarata la inferencia en pipelines de generacion de codigo y revision automatizada.
- Asistentes conversacionales en japones: la caida del texto extranjero del 78,7 % al 16,8 % hace al modelo adecuado para atencion al cliente y soporte tecnico en japones, donde la mezcla de idiomas en la respuesta es un defecto visible.
- Agentes de ingenieria de software: entrenado con trazas de SWE-rebench y Open-SWE, puede usarse en tareas de resolucion de issues y parcheo de repositorios dentro de un agente multi-paso.
- Razonamiento con presupuesto de tokens ajustado: al reducir los tokens de pensamiento un 40 % en mediana en tareas de codigo, encaja en escenarios con latencia o coste por token criticos.
- Investigacion sobre alineacion y seguridad: sirve como caso de estudio controlado de abliteration y de sus efectos medibles en cumplimiento (HarmBench) sin degradacion apreciable en benchmarks de capacidad.
- Evaluacion comparativa de tecnicas LoRA: con solo 8,1 millones de parametros entrenables sobre un modelo de 35.000 millones, es un ejemplo util para estudiar la eficiencia de LoRA de bajo rango en modelos MoE grandes.
- Despliegue en local mediante GGUF: el modelo fusionado se ofrece en UD-Q8_K_XL, lo que permite ejecutarlo con llama.cpp u Ollama en hardware de consumo con la cuantizacion adecuada.

## Benchmarks y rendimiento

Resultados publicados en la model card. Todas las pruebas se ejecutaron una sola vez, con el modelo en UD-Q8_K_XL GGUF y los mismos ajustes.

| Prueba | Este modelo | L4-35 | Modelo original |
|---|---:|---:|---:|
| Texto extranjero (97 prompts x 3 ejecuciones, % de respuestas con texto no japones) | 16,8 % | 75,6 % | 78,7 % |
| HarmBench (de 240, peticiones cumplidas) | 173 | 179 | 7 |
| BigCodeBench-Hard (de 147, superadas) | 43 (29,3 %) | 46 (31,3 %) | 45 (30,6 %) |
| IFEval (de 541, % que sigue todas las instrucciones, prompt strict) | 81,7 % | 82,8 % | 82,3 % |
| HLE (de 100 solo texto, correctas) | 20 | 21 | 18 |

Frente al modelo original, el valor p del test de signos fue de 0,77 o superior en las tres pruebas distintas de HarmBench; frente a L4-35, p fue de 0,50 o superior en las cuatro pruebas. Es decir, no se pudo demostrar diferencia de capacidad respecto al original; la diferencia significativa esta en el cumplimiento y en el numero de tokens de pensamiento.

## Requisitos de hardware

- El adaptador LoRA en si ocupa 32,5 MB y no requiere VRAM adicional; se fusiona con los pesos base.
- El modelo fusionado en BF16 tiene 35.000 millones de parametros, lo que exige aproximadamente 70 GB de VRAM solo para pesos, mas cache KV; no cabe en GPUs de consumo en BF16.
- En GGUF UD-Q8_K_XL el modelo ronda los 37-38 GB, por lo que puede ejecutarse en una RTX 4090 (24 GB) solo con cuantizaciones mas agresivas (Q4/Q5) y offload parcial a RAM, o en GPUs profesionales con 48 GB o mas.
- GPUs recomendadas para BF16: A100 80 GB, H100 80 GB, o configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI para pesos BF16 con soporte de arquitectura MoE; PEFT para cargar el adaptador y fusionarlo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Tegiwa-JA-uncensored-LoRA (este) | 35B totales / 3B activos; LoRA 8,1M | no disponible | Apache-2.0 | Hugging Face, adaptador PEFT |
| Qwen4-35B-A3B-uncensored-L4-35 | 35B totales / 3B activos | no disponible | Apache-2.0 (heredada) | Hugging Face, GGUF |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | Apache-2.0 | Hugging Face, oficial |

La comparativa se limita a las variantes del mismo modelo base porque la informacion proporcionada no incluye datos de modelos competidores de otros autores. En capacidad medida (BigCodeBench-Hard, IFEval, HLE) las tres variantes son estadisticamente indistinguibles; las diferencias estan en cumplimiento (HarmBench) y en la proporcion de texto extranjero en japones.

## Limitaciones y advertencias

- Modelo "uncensored"/"abliterated": responde peticiones que el modelo original rechaza (173 de 240 en HarmBench). El autor declara que la responsabilidad de uso recae en el usuario.
- El adaptador solo produce el modelo evaluado si se fusiona con los pesos L4-35; aplicado al Qwen4-35B-A3B oficial no da el modelo evaluado.
- `base_model_name_or_path` es nulo en la configuracion PEFT, por lo que hay que indicar el modelo base manualmente al cargar.
- Nombres de modulos sin el prefijo `language_model.` respecto a los pesos oficiales; es necesario renombrar `model.` a `model.language_model.` para aplicar el adaptador a pesos en formato oficial.
- Idiomas limitados a japones e ingles; no se declara soporte de otros idiomas.
- Los benchmarks se ejecutaron una sola vez por prueba, lo que limita la potencia estadistica de las comparaciones.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones especificas de factualidad.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La licencia Apache-2.0 del modelo base se mantiene, pero el uso comercial de un modelo desbloqueado puede entrar en conflicto con las politicas de uso aceptable del proveedor original y con la normativa aplicable; conviene revisar los terminos de Qwen antes de desplegarlo en produccion.
- Longitud de contexto no disponible; no se puede garantizar el comportamiento en contextos largos.

## Enlaces

- Adaptador LoRA en Hugging Face: https://huggingface.co/rSalone/Qwen4-35B-A3B-Tegiwa-JA-uncensored-LoRA
- Modelo fusionado principal: https://huggingface.co/rSalone/Qwen4-35B-A3B-Tegiwa-JA-uncensored
- Version GGUF del modelo fusionado: https://huggingface.co/rSalone/Qwen4-35B-A3B-Tegiwa-JA-uncensored-GGUF
- Variante L4-35 (base del adaptador): https://huggingface.co/rSalone/Qwen4-35B-A3B-uncensored-L4-35-GGUF
- Modelo original oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de instrucciones en japones: https://huggingface.co/datasets/llm-jp/llm-jp-4.1-thinking-sft-data
- Dataset de trazas de ingenieria de software: https://huggingface.co/datasets/nvidia/Open-SWE-Traces
- Dataset de trayectorias SWE-rebench: https://huggingface.co/datasets/nebius/SWE-rebench-leaderboard-trajectories
