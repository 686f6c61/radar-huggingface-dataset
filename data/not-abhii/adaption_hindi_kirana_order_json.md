# not-abhii/adaption_hindi_kirana_order_json

## Resumen

`adaption_hindi_kirana_order_json` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base `Qwen/Qwen3.5-2B`, un transformer de 2.000 millones de parametros. Lo publica el usuario `not-abhii` y el entrenamiento se ha realizado con AutoScientist de Adaption (adaptionlabs.ai), una plataforma que automatiza el ajuste fino supervisado de modelos abiertos.

El adaptador esta especializado en la generacion de pedidos en formato JSON para el dominio de tiendas kirana (comercio minorista indio), segun indica el nombre del repositorio, aunque la model card declara que el 100 % de las filas de entrenamiento pertenecen al dominio "code". El conjunto de datos consta de 8.602 filas en formato de chat y el entrenamiento se ha ejecutado durante 3 epocas con LoRA de rango 16.

Su relevancia es limitada pero concreta: demuestra un flujo de trabajo reproducible de ajuste fino ligero (adaptador de ~0,1 GB) sobre un modelo base pequeno, pensado para tareas estructuradas de extraccion o generacion de JSON en un dominio vertical. No es un modelo generalista ni compite con modelos frontera; es una pieza de un pipeline de adaptacion automatizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-2B) + adaptador LoRA (PEFT) |
| Parametros totales | No disponible (modelo base de 2B; el adaptador LoRA no declara numero de parametros) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se guarda en FP32; el modelo base admite las cuantizaciones habituales de Qwen3.5-2B) |
| Idiomas soportados | Ingles (etiqueta `en` en la model card) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA en FP32) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-2B`, un modelo de lenguaje tipo transformer. El ajuste se realiza con LoRA de rango 16 y alpha 32, sin dropout (`lora_dropout: 0`), sobre los modulos `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj`. El entrenamiento es SFT en formato de chat, con `train_on_inputs: false`, 3 epocas, tasa de aprendizaje 1e-4, scheduler coseno con 0,5 ciclos, warmup del 10 %, `weight_decay: 0` y `max_grad_norm: 1`. Se ejecuta en precision mixta BF16 con pesos maestros FP32, y el adaptador se guarda directamente en FP32 sin cuantizar.

El conjunto de datos tiene 8.602 filas con distribucion de dominio declarada: code 100 %, data-analysis-visualization 0 %, how-to 0 %. No se documenta el numero total de tokens, la composicion linguistica real del dataset ni si hubo etapas de RLHF o DPO (el metodo declarado es unicamente SFT). No se mencionan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y respuestas en formato de chat sobre el modelo base Qwen3.5-2B.
- Generacion de salida estructurada en JSON orientada a pedidos de tienda kirana, segun el nombre y el proposito declarado del adaptador.
- Ajuste especializado en el dominio "code" segun la distribucion del dataset de entrenamiento.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (heredado del modelo base, no verificado en el adaptador).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles; el nombre sugiere hindi pero la model card no lo confirma como idioma soportado.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Generacion de pedidos estructurados en JSON para comercio minorista: el adaptador puede recibir una peticion en lenguaje natural y devolver un objeto JSON con los campos del pedido (productos, cantidades, totales), que es la tarea para la que se ha ajustado.
- Integracion en un backend de pedidos: el JSON generado puede validarse contra un esquema y enviarse a un sistema de gestion de inventario o a una pasarela de pago, reduciendo el parseo manual de texto libre.
- Prototipado rapido de asistentes de pedido: al ser un adaptador de ~0,1 GB sobre un modelo de 2B, permite iterar sobre el formato de salida sin reentrenar el modelo base.
- Extraccion de entidades en conversaciones de cliente: el modelo base Qwen3.5-2B puede recibir un turno de conversacion y el adaptador sesga la salida hacia JSON estructurado, util para pipelines de normalizacion de datos.
- Evaluacion de pipelines de adaptacion automatica: sirve como caso de estudio reproducible de AutoScientist con hiperparametros documentados, util para equipos que quieran comparar configuraciones de LoRA.
- Educacion y experimentacion: el ejemplo de uso con `transformers` + `peft` y `merge_and_unload()` permite a desarrolladores probar el flujo completo de carga, fusion y generacion en una GPU consumer.
- Generacion de datos sinteticos de pedidos: el adaptador puede producir ejemplos JSON etiquetados para aumentar un dataset de entrenamiento de un sistema de pedidos.

## Benchmarks y rendimiento

La unica metrica publicada es la tasa de victoria frente al modelo base en un conjunto de test held-out dentro de la distribucion:

| Dominio | Win rate vs. modelo base |
|---|---|
| code | 52 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La tasa de victoria del 52 % indica una mejora marginal sobre el modelo base, sin datos de significancia estadistica ni del tamano del conjunto de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base es de 2B parametros; en FP16/BF16 requiere aproximadamente 4-5 GB de VRAM, y en cuantizacion de 4 bits puede bajar a 1,5-2 GB. El adaptador en FP32 anade un consumo minimo (~0,1 GB en disco).
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano del modelo base, cabria en GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4090, y en GPUs de datacenter como A100 o H100 sin problema.
- Cabe en consumer GPU: si, previsiblemente en cualquier GPU con 6 GB o mas de VRAM en BF16, y en GPUs de 4 GB con cuantizacion (no confirmado por el autor).
- Opciones de despliegue: la model card documenta `transformers` + `peft` + `accelerate`, con fusion del adaptador mediante `merge_and_unload()`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador PEFT sobre Qwen3.5-2B, la compatibilidad con esos motores depende del soporte del modelo base y no esta verificada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del adaptador frente a alternativas, por lo que la comparativa se limita a caracteristicas estructurales del modelo base y del adaptador.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| adaption_hindi_kirana_order_json | 2B (base) + LoRA | no disponible | other | safetensors (PEFT) | Adaptador especializado en JSON de pedidos kirana |
| Qwen/Qwen3.5-2B | 2B | no disponible | no disponible en esta ficha | safetensors | Modelo base sin ajuste; referencia de comparacion |
| Adaptadores LoRA similares en el Hub | no disponible | no disponible | variable | safetensors (PEFT) | No se han identificado alternativas concretas en la informacion proporcionada |

No disponible: comparativa con modelos de la misma categoria (p. ej. otros adaptadores de Qwen3.5-2B o modelos de 2B ajustados para JSON) con datos de benchmarks.

## Limitaciones y advertencias

- La licencia es "other" y no se detallan sus terminos; antes de un uso comercial hay que revisar el archivo de licencia del repositorio y la licencia del modelo base `Qwen/Qwen3.5-2B`.
- La model card declara idioma ingles, pero el nombre del adaptador sugiere hindi; no hay confirmacion de que el adaptador funcione correctamente en hindi ni en otros idiomas.
- El dataset de entrenamiento es pequeno (8.602 filas) y con distribucion de dominio declarada como 100 % code, lo que puede no reflejar la tarea real de pedidos kirana; existe riesgo de sobreajuste al formato exacto de las respuestas de entrenamiento.
- La tasa de victoria frente al modelo base es del 52 %, una mejora muy ajustada; no hay datos de evaluacion fuera de distribucion ni de robustez ante entradas mal formadas.
- Riesgo de alucinacion: al ser un modelo de 2B ajustado con SFT, puede generar campos JSON inexistentes o valores inventados; se recomienda validar la salida contra un esquema antes de usarla en produccion.
- No hay informacion sobre sesgos, longitud de contexto efectiva ni comportamiento con prompts largos.
- El adaptador se guarda en FP32, lo que aumenta ligeramente el tamano en disco respecto a un guardado en BF16; no es un problema de rendimiento tras la fusion, pero conviene tenerlo en cuenta en despliegues con memoria limitada.
- No se documenta soporte de tool calling, agentes ni modo thinking en el adaptador; cualquier capacidad de este tipo depende del modelo base y no esta verificada.

## Enlaces

- Hugging Face: https://huggingface.co/not-abhii/adaption_hindi_kirana_order_json
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Adaption (plataforma de entrenamiento): https://adaptionlabs.ai
