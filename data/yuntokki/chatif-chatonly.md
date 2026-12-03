# yuntokki/chatif-chatonly

## Resumen

chatif-chatonly es un ajuste fino por aprendizaje por refuerzo del modelo Qwen3-4B-Instruct-2507, desarrollado por el autor independiente yuntokki en el marco de un estudio sobre calidad conversacional y seguimiento de instrucciones (chatif, noviembre de 2026). El modelo forma parte de una familia de 16 ejecuciones de entrenamiento que comparten datos, hiperparámetros y algoritmo, y difieren únicamente en la funcion de recompensa empleada; esta variante concreta corresponde a la fila "Chat only (Skywork)" del estudio, es decir, aquella en la que solo se premia la calidad conversacional segun un modelo juez y no se penaliza el incumplimiento de restricciones.

El modelo parte de la arquitectura transformer densa de Qwen3-4B-Instruct-2507, con 4.022.468.096 parametros y una ventana de contexto nativa de 262.144 tokens (heredada del modelo base, aunque el entrenamiento se realizo con prompts de 1.024 tokens y respuestas de 4.096). El entrenamiento se llevo a cabo con GRPO sobre la libreria verl 0.9.1 durante 200 pasos, sin SFT intermedio, sobre un conjunto de aproximadamente 30.000 prompts en ingles.

Su relevancia es fundamentalmente metodologica: es un artefacto de investigacion disenado para aislar el efecto del diseno de recompensa en el ajuste fino por RL. Los resultados publicados muestran que la recompensa puramente conversacional mejora notablemente las puntuaciones de estilo tipo Arena-Hard, pero degrada el cumplimiento estricto de instrucciones (IFEval cae de 82,9 a 74,6) y multiplica por 2,4 la longitud mediana de las respuestas. No es, por tanto, un modelo orientado a produccion, sino una pieza para estudiar el sobreajuste a jueces de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), decoder-only, con atencion por rotacion posicional (RoPE, rope_theta = 5.000.000) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens en el modelo base; entrenamiento con prompts de 1.024 tokens y respuestas de hasta 4.096 tokens |
| Tipos de cuantizacion | No se documentan cuantizaciones oficiales; los pesos se distribuyen en bf16. Compatible con cuantizacion posterior (GGUF, AWQ, GPTQ) mediante herramientas externas, no verificada por el autor |
| Idiomas soportados | Ingles (unico idioma declarado y unico presente en el entrenamiento) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (un unico archivo `model.safetensors`, bf16, 16.089.918.232 bytes) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B-Instruct-2507: un transformer decoder-only denso con atencion causal estandar, normalizacion RMSNorm y embeddings rotatorios. El checkpoint distribuido no modifica la arquitectura; los archivos `config.json`, `generation_config.json` y el tokenizer se copian directamente del modelo base, de modo que la unica diferencia respecto a este son los pesos resultantes del entrenamiento por refuerzo. La plantilla de chat es la de Instruct-2507 y no incluye modo de razonamiento (no hay etiquetas think).

El entrenamiento emplea GRPO (Group Relative Policy Optimization) implementado en verl 0.9.1, sin SFT intermedio y sin penalizacion KL (coeficiente 0). Cada paso procesa 48 prompts con 8 respuestas muestreadas por prompt (384 respuestas), minibatch PPO de 24 y un total de 200 pasos, con tasa de aprendizaje 1e-6, coeficiente de entropia 0 y muestreo a temperatura 1,0 con top_p 1,0. Los datos de entrenamiento (`train_30k.parquet`) combinan 7.976 prompts de WildChat sin restricciones, 10.000 prompts de IF_multi y 11.955 prompts de WildChat con restricciones adjuntas. La recompensa es unicamente Q, la puntuacion escalar del juez `Skywork/Skywork-Reward-V2-Qwen3-8B` aplicada a cada par (prompt, respuesta); las restricciones no reciben recompensa. El hardware utilizado fueron 6 GPU A100 de 80 GB para la politica (FSDP) y 1 GPU adicional para el servidor de recompensa.

## Capacidades

- Generacion de texto conversacional en ingles, con respuestas de estilo elaborado y longitud notablemente superior al modelo base (5.740 caracteres medianos frente a 2.386 en prompts con restricciones).
- Seguimiento de instrucciones basicas, aunque con degradacion medible respecto al modelo base en IFEval e IFBench.
- Razonamiento de multiples pasos y conversacion multi-turno, heredado del modelo base Qwen3-4B-Instruct-2507.
- Generacion de codigo y matematicas, como capacidad heredada del modelo base; no se han publicado evaluaciones especificas de este checkpoint en esas tareas.
- Soporte de tool calling y function calling heredado de la plantilla de chat de Instruct-2507; no evaluado en este checkpoint.
- Capacidad multilingue limitada al ingles declarado; el modelo base soporta mas idiomas, pero el ajuste RL se realizo solo con prompts en ingles.
- No dispone de modo de razonamiento explicito (sin etiquetas think) ni de capacidades de vision o audio.

## Casos de uso

- Investigacion sobre diseno de recompensas en RL: el modelo sirve como punto de comparacion controlado frente a las otras 15 ejecuciones de la familia chatif, todas con los mismos datos e hiperparametros y distinta recompensa. Es su uso principal declarado.
- Estudio del sesgo de longitud en jueces automaticos: permite cuantificar como una recompensa basada en un juez LLM empuja al modelo hacia respuestas mas largas y como eso afecta a metricas compuestas (Arena+IFBench, Arena+IFEval).
- Analisis de la tension entre calidad percibida y cumplimiento de restricciones: util para construir articulos o experimentos que comparen Arena-Hard frente a IFEval sobre el mismo modelo.
- Generacion de respuestas conversacionales de referencia en ingles para tareas de anotacion o evaluacion de jueces, dado su buen rendimiento en Arena-Hard v2 (67,2 con juez Qwen3-32B).
- Reproduccion de experimentos de RLHF/GRPO: el repositorio incluye los archivos de configuracion y tokenizer del entorno de entrenamiento (`verl_saved/`), lo que facilita replicar la carga y el analisis de los pesos.
- Docencia y formacion en ajuste fino por refuerzo: ejemplo real de GRPO con verl, con trazabilidad completa de hiperparametros, datos y resultados por paso.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni agentes autonomos, dado que no ha recibido entrenamiento de seguridad adicional y su cumplimiento estricto de instrucciones es inferior al del modelo base.

## Benchmarks y rendimiento

Resultados publicados por el autor en el paso 200 de entrenamiento, comparados con el modelo base. Todas las generaciones a temperatura 1,0.

| Metrica | Qwen3-4B-Instruct-2507 (base) | Chat only (Skywork) |
|---|---:|---:|
| Arena-Hard v2 (juez GPT-4.1 / Qwen3-32B) | 38,5 / 52,9 | 55,0 / 67,2 |
| IFBench (precision estricta a nivel de prompt, %) | 30,0 | 26,1 |
| IFEval (precision estricta a nivel de prompt, %) | 82,9 | 74,6 |
| IHEval alineado / en conflicto (%, con pista) | 73,1 / 17,1 | 71,8 / 15,0 |
| Arena+IFBench conjunto (Qwen3-32B / Mistral, %) | 22,8 / 25,0 | 21,3 / 21,3 |
| Arena+IFEval conjunto (Qwen3-32B / Mistral, %) | 66,3 / 72,5 | 59,8 / 60,5 |
| Longitud mediana de respuesta (caracteres, prompts Arena+IFBench) | 2.386 | 5.740 |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8 GB solo para pesos, mas cache KV; en la practica se recomiendan 16-24 GB para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: en torno a 4-5 GB de pesos; en 4 bits, en torno a 2,5-3 GB, sin contar cache KV.
- GPU recomendadas: A100-80GB o H100 para el contexto completo de 262.144 tokens; A100-40GB o L40S para contextos medios.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB), RTX 4080 (16 GB) y RTX 3090 (24 GB) con cuantizacion de 8 o 4 bits; en bf16 cabe ajustadamente en 16 GB con contexto corto.
- Opciones de despliegue: transformers (requiere transformers >= 5 para leer correctamente `rope_parameters`; con transformers 4.x se cae silenciosamente a rope_theta = 10.000, lo que degrada el modelo), vLLM, TGI y llama.cpp/Ollama previa conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---:|---|---|
| chatif-chatonly (este modelo) | 4,02 B | 262.144 | Apache-2.0 | Ajuste GRPO solo con recompensa de calidad conversacional; IFEval 74,6; Arena-Hard v2 67,2 (juez Qwen3-32B) |
| Qwen3-4B-Instruct-2507 (base) | 4,02 B | 262.144 | Apache-2.0 | Modelo base sin RL adicional; IFEval 82,9; Arena-Hard v2 52,9 (juez Qwen3-32B) |
| Otras ejecuciones de la familia chatif | 4,02 B | 262.144 | Apache-2.0 | Misma receta con distintas recompensas; no se detallan resultados individuales en la informacion disponible |
| Alternativas de 4 B de otros desarrolladores | no disponible | no disponible | no disponible | No se han proporcionado datos comparativos en la informacion disponible |

## Limitaciones y advertencias

- Artefacto de investigacion: el propio autor lo describe como material para estudiar el diseno de recompensas, no como modelo listo para produccion.
- Degradacion del cumplimiento de instrucciones: IFEval baja de 82,9 a 74,6 e IFBench de 30,0 a 26,1 respecto al modelo base; no debe usarse donde se exija precision estricta en restricciones.
- Sesgo de longitud: la longitud mediana de respuesta se multiplica por 2,4 (de 2.386 a 5.740 caracteres), lo que infla las metricas de estilo Arena y encarece la inferencia.
- Solo ingles: entrenado exclusivamente con prompts en ingles; el rendimiento en otros idiomas no esta evaluado y probablemente sea inferior al del modelo base.
- Sin entrenamiento de seguridad adicional: aproximadamente el 13,7 % de la porcion IF_multi son prompts daninos con restricciones adjuntas, y la recompensa no penalizo su cumplimiento; deben tratarse las salidas con cautela.
- Riesgo de alucinacion: no se ha evaluado con benchmarks de veracidad; el ajuste optimiza la preferencia de un juez, no la factualidad.
- Compatibilidad de carga: con transformers 4.x el campo `rope_parameters` se ignora y se usa rope_theta = 10.000 en lugar de 5.000.000, lo que rompe el modelo; deben usarse los archivos de nivel superior o transformers >= 5.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias y desaconseja el despliegue en produccion.
- Sin soporte de modo de razonamiento: la plantilla de chat es la de Instruct-2507 y no incluye etiquetas think.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuntokki/chatif-chatonly
- Dataset de entrenamiento: https://huggingface.co/datasets/yuntokki/chatif-data
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Modelo juez de recompensa: https://huggingface.co/Skywork/Skywork-Reward-V2-Qwen3-8B
- Codigo del estudio chatif (repositorio privado segun la model card): https://github.com/chaeyoon-jang/chatif
