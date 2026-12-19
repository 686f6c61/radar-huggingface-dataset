# Shockem/Qwen4-35b-A3B-Coder-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-Coder-NVFP4-Basalt es un paquete cuantizado en formato Basalt (version 2) de un ajuste fino experimental del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario Shockem. El ajuste se orienta a la generacion de codigo y se ha realizado con LoRA sobre las capas de atencion (attention-only LoRA), mediante supervision fine-tuning sobre ejemplos de Python verificados por ejecucion procedentes de EvalPlus, MBPP y CodeContests. La ronda documentada (ronda 10) utiliza una sola pasada sobre 1.132 ejemplos de entrenamiento con una funcion de perdida suavizada en el token de cierre.

El artefacto principal es `Qwen4-Coder-v10-NVFP4.basalt`, de 32,0 GiB y 20 secciones, cuantizado en NVFP4 y empaquetado para el runtime Basalt, que expone una API compatible con OpenAI. Existe un checkpoint companion en Hugging Face con el adaptador en su formato original. El modelo base Qwen4-35B-A3B es un modelo MoE de 35.000 millones de parametros totales con 3.000 millones activos, segun la nomenclatura del identificador.

La relevancia de esta ficha es limitada pero concreta: se trata de un experimento de investigacion activo, con 0 descargas y 0 likes en el momento de la consulta, cuyo interes reside en la metodologia (LoRA solo en atencion, datos verificados por ejecucion) y en los resultados reportados por el autor sobre HumanEval+ y MBPP+, donde el pack Basalt mejora entre 4 y 7 tareas oficiales respecto al modelo original. No es un modelo listo para produccion sin validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen4-35B-A3B); detalles internos no disponibles |
| Parametros totales | 35.000 millones (segun nomenclatura del modelo base) |
| Parametros activos | 3.000 millones (segun nomenclatura del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (formato Basalt version 2); checkpoint companion en formato original no especificado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt version 2 (`.basalt`, 32,0 GiB, 20 secciones); checkpoint companion en Hugging Face |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos. El ajuste fino de esta ficha es un LoRA restringido a las capas de atencion (attention-only LoRA), aplicado mediante supervised fine-tuning sobre ejemplos de Python verificados por ejecucion. Las fuentes de datos citadas son EvalPlus, MBPP y CodeContests. La ronda 10 emplea una unica pasada sobre 1.132 ejemplos de entrenamiento con una perdida suavizada en el token de cierre (gentle close-token loss). Las tareas de evaluacion reservadas se excluyeron del entrenamiento.

El autor describe el proyecto como una investigacion activa, inspirada de forma laxa en un trabajo previo denominado Terse Coder. No se documentan datos sobre el numero total de tokens de entrenamiento del modelo base, la composicion completa del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se detalla la innovacion tecnica del runtime Basalt mas alla de su formato de empaquetado en secciones y su API compatible con OpenAI. La cuantizacion NVFP4 reduce el peso del checkpoint a 32,0 GiB, lo que permite inferencia en GPU con menos memoria que el formato original.

## Capacidades

- Generacion de codigo en Python, con enfasis en problemas de programacion competitiva y tareas de tipo HumanEval y MBPP.
- Razonamiento sobre codigo y resolucion de problemas de programacion verificables por ejecucion.
- Llamada a herramientas y generacion de JSON estructurado: el autor reporta que todas las pruebas de la suite dura de tool calling y JSON pasaron, incluida la prueba de tool-call JSON, contratos JSON y generacion de esquemas.
- Generacion de codigo para problemas de concurso (CodeContests), con 64/100 problemas previamente no usados resueltos correctamente en el pack Basalt.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento o thinking: no documentado en la model card.
- Vision y audio: no disponibles.

## Casos de uso

- Asistencia de programacion local: el pack Basalt de 32,0 GiB puede servirse mediante el runtime Basalt con API compatible con OpenAI, lo que permite integrarlo en editores y entornos de desarrollo sin depender de servicios en la nube, siempre que se disponga de GPU con memoria suficiente.
- Generacion de codigo en pipelines de CI/CD: el modelo puede invocarse como paso de generacion de parches o tests, con la advertencia de que el autor recomienda revisar el codigo generado y ejecutar las pruebas del proyecto antes de usarlo en produccion.
- Resolucion de problemas de programacion competitiva: los resultados reportados en CodeContests (53/100 en el adaptador de runtime frente a 51/100 del original) lo hacen adecuado para experimentacion en generacion de soluciones de concurso, no para uso como oraculo.
- Generacion de JSON y llamadas a herramientas: al superar la suite dura de tool calling y contratos JSON, puede emplearse en agentes que necesiten emitir llamadas estructuradas a funciones, con validacion posterior del esquema.
- Investigacion sobre fine-tuning de modelos de codigo: el paquete documenta una receta reproducible (LoRA solo en atencion, 1.132 ejemplos, verificacion por ejecucion) util para estudiar el efecto de la cuantizacion NVFP4 sobre el rendimiento en codigo.
- Evaluacion comparativa de cuantizacion: al existir checkpoint companion y pack Basalt, sirve para medir la perdida o ganancia de rendimiento entre el adaptador en runtime y el empaquetado NVFP4 (rango reportado de 93-96/100 frente a 95/100 del adaptador).
- Prototipado de asistentes de codigo para Python en entornos de investigacion con GPU de 48-80 GB.

## Benchmarks y rendimiento

El autor reporta la siguiente evaluacion oficial congelada sobre 50 tareas de HumanEval y 50 de MBPP:

| Metrica | Qwen4 original | Adaptador runtime v10 | Basalt v10 NVFP4 |
|---|---:|---:|---:|
| HumanEval+ | 42/50 | 47/50 | 45-48/50 |
| MBPP+ | 47/50 | 48/50 | 48/50 |
| Combinado oficial | 89/100 | 95/100 | 93-96/100 |
| Practical coding | 20/20 | 19/20 | No medido por separado |
| CodeContests selection holdout | 51/100 | 53/100 | No medido por separado |

Ejecuciones del pack Basalt NVFP4:

| Ejecucion | HumanEval+ | MBPP+ | Combinado |
|---|---:|---:|---:|
| Inicial | 45/50 | 48/50 | 93/100 |
| Repeticion 2 | 48/50 | 48/50 | 96/100 |
| Repeticion 3 | 48/50 | 48/50 | 96/100 |

El autor indica que las salidas greedy variaron entre ejecuciones, por lo que se reporta el rango en lugar del mejor resultado. En problemas de concurso previamente no usados, el pack Basalt resolvio 64/100 con 93/100 generaciones completadas, 7 topes de tokens y 2 fallos de sintaxis. La suite dura de tool calling y JSON obtuvo 15/15. No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el pack Basalt ocupa 32,0 GiB en disco; se requiere al menos una GPU con 40-48 GB de VRAM para cargarlo completo, segun el overhead del runtime.
- GPU recomendadas: A100 80 GB, H100 80 GB, A6000 48 GB o L40S 48 GB. El modelo base de 35B con 3B activos es MoE, por lo que el cuello de botella es la memoria de pesos, no el computo por token.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en NVFP4 sin offloading o cuantizacion adicional; no se dispone de datos sobre variantes GGUF para consumer.
- Opciones de despliegue: runtime Basalt con API compatible con OpenAI (probado por el autor). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Coder-NVFP4-Basalt | 35B totales / 3B activos | No disponible | 93-96/100 combinado HumanEval+/MBPP+ | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | 89/100 combinado HumanEval+/MBPP+ | No disponible | Modelo base referenciado |
| Qwen4-35B-A3B-Coder-NVFP4 (companion) | 35B totales / 3B activos | No disponible | 95/100 combinado HumanEval+/MBPP+ | Apache 2.0 | Hugging Face |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Proyecto de investigacion activo: el autor advierte explicitamente de que los resultados varian entre ejecuciones y entornos de evaluacion, y que el modelo no mejora todas las metricas.
- Regresion en practical coding: el adaptador de runtime obtiene 19/20 frente a 20/20 del modelo original.
- Varianza en generacion greedy: las repeticiones del pack Basalt oscilan entre 93/100 y 96/100, lo que indica inestabilidad no despreciable.
- Riesgo de alucinacion en codigo: como todo modelo generativo de codigo, puede producir APIs inexistentes o logica incorrecta; el autor recomienda revision humana y ejecucion de tests del proyecto antes de usar en produccion.
- Datos insuficientes sobre sesgos, idiomas y contexto: la model card no documenta sesgos conocidos, cobertura linguistica ni longitud de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado; no se documentan restricciones adicionales en la informacion disponible.
- Cobertura de entrenamiento limitada: solo 1.132 ejemplos en una pasada, orientados a Python; el rendimiento en otros lenguajes no esta documentado.
- Dependencia del runtime Basalt: el pack NVFP4 solo se ha probado a traves de la API de Basalt; no hay evidencia de compatibilidad con otros motores de inferencia.
- Cero adopcion verificable: 0 descargas y 0 likes en el momento de la consulta, sin revision independiente de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Shockem/Qwen4-35b-A3B-Coder-NVFP4-Basalt
- Checkpoint companion: https://huggingface.co/Shockem/Qwen4-35b-A3B-Coder-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
