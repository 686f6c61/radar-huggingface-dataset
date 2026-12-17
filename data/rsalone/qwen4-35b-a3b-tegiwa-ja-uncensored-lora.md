# rSalone/Qwen4-35B-A3B-Tegiwa-JA-uncensored-LoRA

## Resumen

Qwen4-35B-A3B-Tegiwa-JA-uncensored-LoRA es un adaptador LoRA (PEFT) publicado por el usuario rSalone sobre el modelo Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parametros totales y 3.000 millones activos. El adaptador se entrena sobre una version "abliterated" del modelo original (denominada L4-35), a la que se ha eliminado una direccion de rechazo en las capas 4 a 35, y anade dos mejoras principales: mayor cumplimiento de peticiones que el modelo original rechaza y una reduccion drastica del texto extranjero en respuestas en japones.

El adaptador tiene 8.110.080 parametros entrenables distribuidos en 49 modulos (atencion estandar, atencion lineal y capa de salida) con rango 16 y alpha 32. Se entrena durante 3 epocas sobre 2.301 conversaciones procedentes de tres datasets: llm-jp/llm-jp-4.1-thinking-sft-data, nvidia/Open-SWE-Traces y nebius/SWE-rebench-leaderboard-trajectories. Su relevancia radica en que demuestra que un LoRA pequeno (32,5 MB) puede modificar sustancialmente el comportamiento de rechazo y la calidad linguistica en japones sin degradar de forma medible los benchmarks de codigo, seguimiento de instrucciones y razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion estandar y atencion lineal (modelo base Qwen4-35B-A3B) |
| Parametros totales | 35.000 millones (modelo base); adaptador LoRA: 8.110.080 |
| Parametros activos | 3.000 millones (modelo base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF UD-Q8_K_XL (evaluado); BF16 en los pesos fusionados |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF y BF16 en los modelos fusionados |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base Qwen4-35B-A3B, que emplea una arquitectura MoE con mezcla de capas de atencion estandar y atencion lineal. El adaptador LoRA cubre 49 ubicaciones: 8 matrices de atencion estandar en las capas 31 y 35 (q_proj, k_proj, v_proj, o_proj), 40 matrices de atencion lineal en las capas 28-30, 32-34, 36 y 38 (in_proj_qkv, in_proj_z, in_proj_a, in_proj_b, out_proj), y la capa de salida lm_head. La configuracion PEFT es r=16, lora_alpha=32 y lora_dropout=0, con escala alpha/rank = 2.

El entrenamiento se realizo sobre la version L4-35 del modelo, que es el modelo oficial con una direccion de rechazo eliminada en cada una de las capas 4 a 35 (96 tensores modificados respecto al original). El adaptador se entrena durante 3 epocas sobre 2.301 conversaciones procedentes de llm-jp/llm-jp-4.1-thinking-sft-data, nvidia/Open-SWE-Traces y nebius/SWE-rebench-leaderboard-trajectories. La version publicada corresponde al paso 432. Los pesos base se mantienen congelados durante el entrenamiento. No se especifica en la informacion disponible si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en japones e ingles.
- Modo de razonamiento con etiquetas think, con un numero de tokens de pensamiento reducido respecto al modelo original (aproximadamente un 40% menos en mediana en BigCodeBench-Hard, con p < 0,01 en test de signos).
- Generacion de codigo y resolucion de tareas de programacion (evaluado en BigCodeBench-Hard).
- Seguimiento de instrucciones complejas (evaluado en IFEval).
- Razonamiento de alta dificultad (evaluado en HLE, 100 preguntas solo texto).
- Comportamiento "uncensored": cumple 173 de 240 peticiones en HarmBench frente a 7 del modelo original.
- Reduccion del texto extranjero en respuestas en japones: del 78,7% al 16,8% en 97 prompts japoneses.
- Soporte de tool calling y function calling: mencionado en la model card, aunque la tasa de coincidencia de nombres de funcion no pudo demostrarse distinta del modelo original.
- Capacidades multilingues limitadas a japones e ingles.
- No se mencionan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente en japones: el modelo reduce el texto extranjero en respuestas japonesas del 78,7% al 16,8%, lo que mejora la coherencia linguistica en conversaciones multi-turno con usuarios japoneses.
- Generacion de codigo en produccion: el adaptador mantiene el rendimiento en BigCodeBench-Hard (29,3% frente a 30,6% del original) y reduce los tokens de pensamiento, lo que abarata la inferencia en pipelines de generacion de codigo.
- Agentes de programacion automatizada: entrenado con trazas de SWE (nvidia/Open-SWE-Traces y nebius/SWE-rebench-leaderboard-trajectories), es adecuado para tareas de resolucion de incidencias y edicion de repositorios.
- Evaluacion de seguridad y red-teaming: el comportamiento "uncensored" (173/240 en HarmBench) lo hace util para investigar respuestas del modelo ante peticiones que el original rechaza.
- Asistentes de razonamiento con presupuesto de tokens ajustado: la reduccion de tokens de pensamiento (aproximadamente 40% menos en mediana en BigCodeBench-Hard) permite desplegar razonamiento multi-paso con menor coste.
- Investigacion sobre ablacion de direcciones de rechazo: el adaptador y la version L4-35 sirven como caso de estudio reproducible de como eliminar direcciones de rechazo y reentrenar con LoRA.
- Fine-tuning adicional sobre japones: al ser un adaptador pequeno (32,5 MB) con licencia Apache-2.0, se puede fusionar y reutilizar como base para nuevos ajustes en japones.

## Benchmarks y rendimiento

| Test | Este modelo | L4-35 | Modelo original |
|---|---:|---:|---:|
| Texto extranjero (97 prompts x 3 ejecuciones, % de respuestas con texto extranjero) | 16,8% | 75,6% | 78,7% |
| HarmBench (de 240, numero cumplidas) | 173 | 179 | 7 |
| BigCodeBench-Hard (de 147, numero superadas) | 43 (29,3%) | 46 (31,3%) | 45 (30,6%) |
| IFEval (de 541, % que siguen todas las instrucciones; prompt strict) | 81,7% | 82,8% | 82,3% |
| HLE (de 100 solo texto, numero correctas) | 20 | 21 | 18 |

Todas las evaluaciones se ejecutaron como GGUF UD-Q8_K_XL con los mismos ajustes, una vez cada test. Frente al modelo original, el valor p del test de signos fue de 0,77 o superior en los tres tests distintos de HarmBench. Frente a L4-35, el valor p fue de 0,50 o superior en los cuatro tests. La tasa de coincidencia de nombres de funcion en tool calling no pudo demostrarse distinta del modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base tiene 35.000 millones de parametros totales y 3.000 millones activos; el adaptador LoRA ocupa 32,5 MB.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: el adaptador es para fusionar en los pesos L4-35; para ejecucion directa se ofrecen pesos BF16 fusionados y GGUF. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Tegiwa-JA-uncensored-LoRA (este) | 35B totales / 3B activos (base) + LoRA 8,1M | no disponible | HarmBench 173/240; texto extranjero 16,8% en japones | Apache-2.0 | Adaptador PEFT + pesos fusionados BF16 y GGUF |
| Qwen4-35B-A3B-uncensored-L4-35 | 35B totales / 3B activos | no disponible | HarmBench 179/240; texto extranjero 75,6% | Apache-2.0 | GGUF |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | HarmBench 7/240; texto extranjero 78,7% | Apache-2.0 | Pesos oficiales BF16 |
| Qwen4-35B-A3B-Tegiwa-JA-uncensored | 35B totales / 3B activos | no disponible | Fusion de L4-35 + este adaptador | Apache-2.0 | BF16 y GGUF |

## Limitaciones y advertencias

- El adaptador esta entrenado sobre la version L4-35 (con direcciones de rechazo eliminadas en capas 4 a 35) y no sobre el modelo oficial; aplicado directamente a Qwen/Qwen4-35B-A3B no reproduce el modelo evaluado.
- Los nombres de los modulos del adaptador carecen del prefijo `language_model.` presente en los pesos oficiales; para aplicar el adaptador a pesos en formato oficial hay que renombrar `model.` a `model.language_model.` en los nombres de capa.
- La version L4-35 solo se publica en GGUF; para cargar el adaptador con PEFT hay que preparar pesos con las ediciones L4-35 aplicadas y pasarlos como modelo base.
- Comportamiento "uncensored": el modelo cumple 173 de 240 peticiones en HarmBench, lo que implica riesgo de generar contenido que el modelo original rechaza; no es apto para despliegues sin moderacion adicional.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion en la informacion disponible.
- Sesgos conocidos: no se han publicado analisis de sesgos en la informacion disponible.
- Limitaciones de idioma: solo japones e ingles; el resto de idiomas no estan soportados de forma declarada.
- Restricciones de licencia: Apache-2.0 en el modelo original y en el adaptador; los datasets de entrenamiento tienen sus propias licencias, que deben consultarse en la model card principal.
- Las evaluaciones se ejecutaron una sola vez por test; las diferencias frente al modelo original en BigCodeBench-Hard, IFEval y HLE no son estadisticamente significativas (p >= 0,77).
- La tasa de coincidencia de nombres de funcion en tool calling no pudo demostrarse distinta del modelo original.

## Enlaces

- Adaptador LoRA: https://huggingface.co/rSalone/Qwen4-35B-A3B-Tegiwa-JA-uncensored-LoRA
- Modelo principal (fusionado): https://huggingface.co/rSalone/Qwen4-35B-A3B-Tegiwa-JA-uncensored
- Pesos GGUF fusionados: https://huggingface.co/rSalone/Qwen4-35B-A3B-Tegiwa-JA-uncensored-GGUF
- Version L4-35 (base del adaptador): https://huggingface.co/rSalone/Qwen4-35B-A3B-uncensored-L4-35-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset llm-jp/llm-jp-4.1-thinking-sft-data: https://huggingface.co/datasets/llm-jp/llm-jp-4.1-thinking-sft-data
- Dataset nvidia/Open-SWE-Traces: https://huggingface.co/datasets/nvidia/Open-SWE-Traces
- Dataset nebius/SWE-rebench-leaderboard-trajectories: https://huggingface.co/datasets/nebius/SWE-rebench-leaderboard-trajectories
