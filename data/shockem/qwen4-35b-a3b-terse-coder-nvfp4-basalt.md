# Shockem/Qwen4-35b-A3B-Terse-Coder-NVFP4-Basalt

## Resumen

Qwen4-35b-A3B-Terse-Coder-NVFP4-Basalt es un fine-tune experimental del modelo Qwen/Qwen4-35B-A3B publicado por el usuario Shockem, orientado a mejorar la fiabilidad del codigo generado y empaquetado en formato Basalt v2 con cuantizacion NVFP4 (32,0 GiB, 20 secciones). El objetivo declarado es el ajuste de generacion de codigo mediante superentrenamiento ligero de LoRA sobre atencion, aplicado en una unica pasada sobre 1.132 ejemplos de Python verificados por ejecucion (EvalPlus, MBPP y datos derivados de CodeContests), en lo que el autor denomina "ronda 10" de su linea de trabajo.

La relevancia es practica: el autor reporta mejoras de 4 a 7 tareas en la evaluacion combinada oficial (HumanEval+ y MBPP+, 100 tareas en total) respecto al modelo original, pasando de 89/100 a un rango de 93–96/100 en el paquete Basalt NVFP4, con 48/50 en MBPP+ y entre 45 y 48 sobre 50 en HumanEval+. Ademas, el paquete es compatible con la API OpenAI de Basalt, lo que facilita su despliegue local.

El modelo se distribuye con licencia Apache 2.0 y ~2.346 descargas en el momento de la consulta. La model card advierte explicitamente de que se trata de un proyecto de investigacion activo, con resultados variables entre ejecuciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE derivada de Qwen4-35B-A3B (detalles internos no disponibles) |
| Parametros totales | 35B (segun nomenclatura del modelo base) |
| Parametros activos | 3B (segun nomenclatura del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (empaquetado Basalt v2); checkpoint complementario NVFP4 en HF |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt version 2 (`.basalt`); checkpoint complementario en formato de Hugging Face (tipo exacto no disponible) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B (un modelo MoE, dado que la nomenclatura A3B indica 3B de parametros activos sobre 35B totales). Sobre esa base, Shockem aplica un fine-tune por LoRA "attention-only" (solo adaptadores en las proyecciones de atencion) mediante superentrenamiento supervisado (SFT) en una unica pasada sobre 1.132 ejemplos de Python con verificacion de ejecucion, procedentes de EvalPlus, MBPP y CodeContests. Se utiliza una funcion de perdida con un termino suave de cierre de token (close-token loss). Las tareas reservadas para evaluacion fueron excluidas del entrenamiento.

El empaquetado final se convierte a Basalt version 2 con cuantizacion NVFP4 (32,0 GiB en disco, 20 secciones) y se valida mediante la API compatible con OpenAI de Basalt. No se especifica si hubo RLHF o DPO en el proceso; el autor describe exclusivamente SFT por LoRA. Carece de innovaciones tecnicas adicionales documentadas (sin decodificacion especulativa ni atencion lineal).

## Capacidades

- Generacion de codigo en Python (objetivo principal del fine-tune), con verificacion de ejecucion en los ejemplos de entrenamiento.
- Razonamiento sobre problemas de programacion competitiva (CodeContests) y algoritmicos.
- Llamada a herramientas y JSON estructurado: el autor reporta que todo el "hard suite" (15/15) paso, incluyendo el test de tool-call JSON, contratos JSON y generacion de esquemas.
- Generacion de codigo para uso en asistencia local.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision, audio o modo de razonamiento explicito: no disponibles.

## Casos de uso

- Asistencia local de edicion de codigo: usado con el runtime Basalt, el modelo responde a peticiones diridas por la API compatible con OpenAI en un entorno local, gracias al empaquetado NVFP4 de 32 GiB.
- Resolucion de problemas de programacion competitiva: el modelo fue entrenado con datos de CodeContests y el autor reporta 53/100 en el holdout de seleccion (frente a 51/100 del modelo original), lo que lo hace adecuado para retos algoritmicos.
- Generacion de llamadas a herramientas y estructuras JSON: el hard suite completo (15/15) validado, incluyendo tool-call JSON y contratos, lo hace viable para agentes que deban invocar funciones con esquemas estrictos.
- Prototipado de scripts de Python en entornos de investigacion: la licencia Apache 2.0 permite integrar el codigo generado en proyectos sin restricciones.
- Evaluacion de pipelines de fine-tuning: sirve como caso de estudio reproducible de SFT con LoRA sobre un modelo MoE, ya que el paquete incluye checkpoint complementario y documentacion de la receta.
- Despliegue en entornos con GPU de cuantizacion NVFP4 (por ejemplo, GPUs Hopper o Blackwell): el formato reduce la huella respecto a un checkpoint en precision completa.

## Benchmarks y rendimiento

Los datos provienen de la evaluacion oficial del autor (50 tareas HumanEval y 50 de MBPP).

| Metric | Original Qwen4 | Runtime v10 adapter | Basalt v10 NVFP4 |
|---|---:|---:|---:|
| HumanEval+ | 42/50 | 47/50 | 45–48/50 |
| MBPP+ | 47/50 | 48/50 | 48/50 |
| Official combined | 89/100 | 95/100 | 93–96/100 |
| Practical coding | 20/20 | 19/20 | no medido |
| CodeContests selection holdout | 51/100 | 53/100 | no medido |

Ejecuciones del paquete Basalt NVFP4:

| Run | HumanEval+ | MBPP+ | Combined |
|---|---:|---:|---:|
| Inicial | 45/50 | 48/50 | 93/100 |
| Repeat 2 | 48/50 | 48/50 | 96/100 |
| Repeat 3 | 48/50 | 48/50 | 96/100 |

Otros resultados reportados: el paquete Basalt paso 64/100 problemas de concurso no usados previamente y completo 93/100 generaciones (7 por limite de tokens y 2 fallos de sintaxis). El full hard suite (15/15) paso sin truncamientos ni caidas a razonamiento.

## Requisitos de hardware

- VRAM estimada: el paquete NVFP4 ocupa 32,0 GiB en disco; la VRAM de inferencia no esta especificada en la informacion disponible.
- GPU recomendadas: no disponibles; por el formato NVFP4 se orienta a GPUs con soporte nativo de cuantizacion de 4 bits por bloque (generaciones Hopper o Blackwell), aunque el autor no detalla modelos concretos.
- Compatibilidad con GPUs de consumo: no disponible. El tamano de 32 GiB excede la VRAM de GPUs de consumo habituales (24 GiB como maximo en RTX 4090), por lo que probablemente requiere GPUs de datacenter o particionado.
- Opciones de despliegue: runtime Basalt (API compatible con OpenAI), documentado y probado por el autor. Otros runtimes (vLLM, llama.cpp, Ollama, TGI) no estan mencionados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ / MBPP+ | Licencia |
|---|---|---|---|---|
| Qwen4-35B-A3B-Terse-Coder-NVFP4-Basalt | 35B (3B activos) | no disponible | 45–48/50 y 48/50 | Apache 2.0 |
| Qwen4-35B-A3B (original) | 35B (3B activos) | no disponible | 42/50 y 47/50 | Apache 2.0 |
| Qwen4-35B-A3B-Coder-NVFP4 (checkpoint complementario) | 35B (3B activos) | no disponible | 47/50 y 48/50 (adapter runtime) | Apache 2.0 |

No se proporcionan comparativas con otros modelos de la misma categoria; los datos disponibles se limitan al modelo base y al checkpoint complementario del mismo autor.

## Limitaciones y advertencias

- Proyecto de investigacion activo: el autor advierte de que los resultados varian entre ejecuciones y entornos de evaluacion, y que el modelo no mejora todas las metricas.
- Rendimiento en codigo practico inferior al original: 19/20 frente a 20/20 en el adapter runtime; el paquete Basalt no lo midio por separado.
- Variabilidad en salidas: se observaron diferencias en HumanEval+ entre ejecuciones repetidas (45, 48 y 48 sobre 50) incluso con decodificacion greedy, por lo que puntaciones puntuales no son reproducibles de forma estricta.
- Riesgo de alucinacion: inherente a los LLM de codigo; el autor recomienda revisar el codigo generado y ejecutar pruebas especificas del proyecto antes de uso en produccion.
- Datos de idiomas no disponibles, por lo que no puede afirmarse soporte multilingue.
- El entrenamiento se realizo exclusivamente sobre Python; el comportamiento en otros lenguajes no esta documentado.
- La cuantizacion NVFP4 puede introducir degradacion respecto al adapter runtime (94–96 vs 95 oficial segun rango).
- Licencia Apache 2.0: permite uso comercial, pero el modelo se distribuye "tal cual" sin garantias explicitas en la informacion proporcionada.

## Enlaces

- [Hugging Face](https://huggingface.co/Shockem/Qwen4-35b-A3B-Terse-Coder-NVFP4-Basalt)
- [Checkpoint complementario Qwen4-35b-A3B-Coder-NVFP4](https://huggingface.co/Shockem/Qwen4-35b-A3B-Coder-NVFP4)
- [Modelo base Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Ko-fi del autor](https://ko-fi.com/V7W82CRCIY)
