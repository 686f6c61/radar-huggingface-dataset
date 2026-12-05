# Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix-BFP4

## Resumen

Phi-4-reasoning-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo microsoft/Phi-4-reasoning realizada por Xylolabs, optimizada especificamente para su ejecucion en aceleradores NPU Tensix de Tenstorrent. El modelo base es un transformer decoder-only de 14.659.507.200 parametros (aproximadamente 14,7 mil millones) desarrollado por Microsoft, orientado a tareas de razonamiento con un modo de pensamiento explicito que genera un bloque de razonamiento antes de la respuesta final.

La contribucion principal de esta version es el uso de formatos de punto flotante en bloque (block floating point, BFP), concretamente bfloat4_b para las capas MLP y bfloat8_b para las capas de atencion, mientras el resto de pesos se mantiene en bf16. El resultado es un paquete de 11,034 GB que reduce el peso del modelo BF16 original (29,32 GB) en cerca de un 62 %, con una divergencia KL media de 0,015808 frente al modelo en BF16, medida sobre 14.528 posiciones de texto en ingles y coreano.

Es relevante para desarrolladores que trabajan con hardware de Tenstorrent y necesitan desplegar un modelo de razonamiento de ~14B con un consumo de memoria reducido, manteniendo la fidelidad respecto al original. La licencia MIT del modelo base se conserva, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: microsoft/Phi-4-reasoning) |
| Parametros totales | 14.659.507.200 (~14,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat4_b (MLP), bfloat8_b (atencion), bf16 (resto); tambien disponible Q4_K_M en llama.cpp como referencia comparativa |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (carpeta `bfp4/`), con metadatos JSON de cuantizacion (`quant4.json`) |

## Arquitectura y entrenamiento

El modelo base microsoft/Phi-4-reasoning es un transformer decoder-only de aproximadamente 14,7 mil millones de parametros. Esta version concreta no modifica la arquitectura: aplica cuantizacion post-entrenamiento sobre los pesos del modelo original. La innovacion tecnica reside en el esquema de cuantizacion por bloques: las matrices de las capas MLP se almacenan en bfloat4_b (4 bits con exponente compartido por bloque) y las de atencion en bfloat8_b (8 bits con exponente compartido), mientras que el resto de tensores permanece en bf16.

El proceso de cuantizacion se documenta en el repositorio tensix-bfp-gptq v0.1.0 e incluye scripts de empaquetado (`pack_tensix.py`) y verificacion (`verify_grid.py`) que permiten comprobar el round-trip de los valores empaquetados contra los originales. No se dispone de informacion sobre el dataset de calibracion empleado en la cuantizacion, salvo que la evaluacion de la divergencia KL se realizo sobre WikiText-2 test y Wikipedia en coreano. Los detalles de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) no se incluyen en la informacion proporcionada.

## Capacidades

- Generacion de texto con modo de razonamiento: el modelo escribe un bloque de pensamiento (etiquetas think) antes de emitir la respuesta final.
- Razonamiento multi-paso y resolucion de problemas complejos, heredado del modelo base Phi-4-reasoning.
- Generacion de codigo y matematicas (capacidades propias de la familia Phi-4).
- Soporte de conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- Inferencia en hardware Tenstorrent Tensix mediante ttnn, con soporte de empaquetado de matrices en bfloat4_b y bfloat8_b.
- Ejecucion estandar en transformers con `AutoModelForCausalLM` en bfloat16.
- Capacidades multilingues limitadas: la model card declara unicamente ingles, aunque la evaluacion KL incluyo texto en coreano.

## Casos de uso

- Razonamiento asistido en entornos con NPU Tenstorrent: el modelo se ejecuta sobre aceleradores Tensix mediante ttnn, lo que permite desplegar un modelo de ~14B en hardware de inferencia dedicado con 11 GB de pesos empaquetados en lugar de 29 GB.
- Generacion de codigo en pipelines internos: la capacidad de razonamiento del modelo base permite resolver problemas de programacion con explicaciones paso a paso, util en revision de codigo y generacion de tests.
- Analisis y resolucion de problemas matematicos: el modo de pensamiento explicito facilita auditar el razonamiento intermedio en aplicaciones educativas o de verificacion.
- Prototipado de agentes de razonamiento: la estructura de bloque de pensamiento permite separar la traza de razonamiento de la respuesta final en sistemas que necesitan registrar o validar el proceso.
- Evaluacion comparativa de cuantizacion: el paquete incluye herramientas de verificacion (`verify_grid.py`) que permiten validar la fidelidad de los pesos empaquetados frente al modelo BF16, util en investigacion sobre tecnicas BFP.
- Despliegue en ingles para tareas de asistencia tecnica: al estar el modelo orientado a ingles, encaja en entornos donde el idioma de trabajo sea ese y se requiera razonamiento con contexto de conversacion.
- Investigacion en eficiencia de memoria: sirve como referencia para estudiar el compromiso entre tamano de pesos y divergencia KL (0,015808 frente a BF16) en formatos de punto flotante en bloque.

## Benchmarks y rendimiento

| Modelo / formato | Tamano empaquetado (GB) | KL media frente a BF16 |
|---|---|---|
| bfp4 (MLP bfloat4_b, atencion bfloat8_b, resto bf16) | 11,034 | 0,015808 |
| BF16 (microsoft/Phi-4-reasoning) | 29,32 | 0 |
| Q4_K_M (llama.cpp) | 9,059 | 0,011492 |

La divergencia KL se calculo sobre 14.528 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11 GB para los pesos empaquetados en bfp4; el modelo se carga con `dtype="bfloat16"` en transformers, por lo que la huella efectiva en GPU convencional puede ser mayor.
- Hardware objetivo: NPU Tenstorrent Tensix, con soporte nativo de ttnn para los formatos bfloat4_b y bfloat8_b.
- GPU convencionales: no se especifican requisitos en la informacion disponible; el ejemplo de la model card usa `device_map="auto"` en transformers.
- Cabe en GPU de consumo: no confirmado en la informacion proporcionada; el tamano de pesos (11 GB) es compatible con GPUs de 16 GB o mas si la carga efectiva se mantiene en ese rango.
- Opciones de despliegue: transformers (ejemplo oficial), ttnn para Tensix con `pack_tensix.py` y `verify_grid.py`; existe una version Q4_K_M para llama.cpp como referencia alternativa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / hardware |
|---|---|---|---|---|
| Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix-BFP4 | ~14,7B | no disponible | MIT | safetensors BFP4, Tensix |
| microsoft/Phi-4-reasoning (BF16) | ~14,7B | no disponible | MIT | safetensors BF16, GPU |
| Q4_K_M de Phi-4-reasoning (llama.cpp) | ~14,7B | no disponible | MIT | GGUF Q4_K_M, CPU/GPU |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de otros modelos de la misma categoria. La diferencia clave entre las tres opciones es el formato y el hardware objetivo: BFP4 para Tensix, BF16 para GPU y Q4_K_M para llama.cpp. En terminos de fidelidad, Q4_K_M presenta menor divergencia KL (0,011492) que el formato BFP4 (0,015808), aunque este ultimo esta disenado especificamente para el hardware Tensix.

## Limitaciones y advertencias

- Idioma: la model card declara unicamente ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Fidelidad de cuantizacion: la divergencia KL media de 0,015808 implica una degradacion medible frente al modelo BF16, que puede afectar a tareas de razonamiento de alta precision.
- Dependencia de hardware: el formato BFP4 esta pensado para NPUs Tensix; su uso en GPU convencionales requiere la carga en bfloat16 y no aprovecha el empaquetado.
- Riesgo de alucinacion: inherente a los modelos de razonamiento generativos; el bloque de pensamiento no garantiza la correccion de la respuesta final.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion proporcionada.
- Contexto: no se especifica la longitud de contexto soportada en la informacion disponible.
- Licencia: MIT, igual que el modelo base, lo que permite uso comercial; los scripts `pack_tensix.py` y `verify_grid.py` estan bajo Apache-2.0.
- Cambios de nombre y estructura: el repositorio se renombro el 2026-11-27 y los archivos se movieron a `bfp4/`, lo que puede romper rutas en integraciones existentes.

## Enlaces

- [Hugging Face: Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix-BFP4](https://huggingface.co/Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix-BFP4)
- [Modelo base: microsoft/Phi-4-reasoning](https://huggingface.co/microsoft/Phi-4-reasoning)
- [Repositorio tensix-bfp-gptq v0.1.0](https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0)
- [Documentacion de Tenstorrent](https://docs.tenstorrent.com)
