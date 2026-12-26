# whoashish115/Kitsune-Tales-E4B-EN-LoRA

## Resumen

Kitsune-Tales-E4B-EN-LoRA es un adaptador LoRA (PEFT) sobre el modelo base `google/gemma-4-E4B-it` de Google, desarrollado por el usuario whoashish115. Su proposito es especializar el modelo en generacion de texto creativo en ingles, concretamente en escritura de novelas ligeras y fantasia, mediante un ajuste fino supervisado (SFT) seguido de optimizacion por preferencias (DPO). El adaptador almacena 77,8 millones de parametros entrenables, aproximadamente el 0,97 % del checkpoint base.

El modelo resuelve la necesidad de generar narrativa coherente y estilisticamente consistente en el dominio de fantasia y light novel, un caso de uso donde los modelos generalistas suelen producir prosa generica. Es relevante por su receta de entrenamiento documentada (6.647 ejemplos de SFT y 1.596 pares de preferencias para DPO) y por su publicacion abierta bajo licencia Apache 2.0, con pesos consolidados, version GGUF y conjunto de datos disponibles.

Se trata de un adaptador de bajo rango con rango 32, alpha 64 y dropout 0,05, entrenado en bf16 con una longitud maxima de 2.048 tokens. No modifica la arquitectura del modelo base; debe cargarse sobre el checkpoint exacto `ee0ef6023621cff504d758262d4e04895a5af4a2` de `google/gemma-4-E4B-it`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer `google/gemma-4-E4B-it` |
| Parametros totales | 77,8 M entrenables en el adaptador (0,97 % del checkpoint base); totales del base: no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 2.048 tokens (longitud maxima usada en entrenamiento) |
| Tipos de cuantizacion | bf16 para pesos y adaptador; version GGUF disponible en repositorio separado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT); GGUF en `whoashish115/Kitsune-Tales-E4B-EN-GGUF` |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con rango 32, alpha 64 y dropout 0,05 sobre todas las capas lineales del modelo de lenguaje (atencion y MLP) del checkpoint `google/gemma-4-E4B-it` en la revision `ee0ef6023621cff504d758262d4e04895a5af4a2`. Los pesos del adaptador y del modelo base se mantienen en bf16. La arquitectura subyacente es la del modelo Gemma 4 E4B instruct de Google; los detalles internos de esa arquitectura no se especifican en la informacion disponible.

El entrenamiento consta de dos fases de una epoca cada una: primero SFT sobre 6.647 ejemplos del dataset `whoashish115/Kitsune-Tales-EN-Fantasy-SFT`, y despues DPO sobre 1.596 pares de preferencias, compuestos por 1.168 pares etiquetados por juez, 293 basados en reglas y 135 pares de rechazo. Se uso el optimizador AdamW con schedule coseno, tasa de aprendizaje 2e-4 en SFT y 2e-5 en DPO (beta 0,1), tamano de batch efectivo 16 y semilla 42. El repositorio contiene el adaptador de DPO, que ya incorpora la actualizacion de la fase SFT. No se menciona el uso de RLHF ni de tecnicas adicionales como decodificacion especulativa.

## Capacidades

- Generacion de texto creativo en ingles, orientada a narrativa de fantasia y novelas ligeras.
- Generacion conversacional en formato de chat (pipeline `text-generation`).
- Escritura de prosa narrativa con control de estilo mediante el prompt de sistema y formato de peticion indicados en la model card del modelo consolidado.
- Capacidades heredadas del modelo base `google/gemma-4-E4B-it`: no detalladas en la informacion disponible.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles, segun el campo `language`.

## Casos de uso

- Generacion de capitulos de novela ligera: el adaptador ha sido ajustado especificamente sobre SFT y preferencias en fantasia y light novel, por lo que puede generar prosa narrativa en ingles con el tono y registro del dominio, usando el prompt de sistema y formato recomendados en la model card del modelo consolidado.
- Escritura de ficcion asistida en ingles: integrado en una interfaz de chat, el modelo puede producir escenas, dialogos y descripciones, con una ventana de contexto de 2.048 tokens suficiente para escenas individuales.
- Prototipado de narrativa interactiva: al ser un adaptador LoRA de 77,8 M de parametros, puede intercambiarse o combinarse sobre el modelo base en experimentos de investigacion sin recargar un checkpoint completo.
- Generacion de variantes de texto mediante DPO: los 1.596 pares de preferencias orientan las respuestas hacia estilos preferidos, util en tareas de reescritura o ajuste de tono en narrativa.
- Evaluacion de tecnicas de ajuste: sirve como referencia reproducible de una receta SFT + DPO completa (hiperparametros, dataset y curvas documentados en el sitio del proyecto) para investigadores que quieran replicar el proceso.
- Despliegue ligero en local: al cargarse como adaptador sobre el base y existir version GGUF, puede probarse en entornos de desarrollo con recursos moderados, aunque las requisitos concretos no estan documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card del modelo consolidado `whoashish115/Kitsune-Tales-E4B-EN` para la evaluacion completa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base `google/gemma-4-E4B-it` y de la cuantizacion empleada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el adaptador pesa 0,3 GB, pero el requisito de memoria lo determina el modelo base cargado en bf16 o cuantizado.
- Opciones de despliegue: carga mediante `peft` y `transformers` con el codigo de la model card; version GGUF disponible en `whoashish115/Kitsune-Tales-E4B-EN-GGUF` para motores que soporten GGUF.
- Latencia y throughput estimados: no disponible.
- Parametros de inferencia recomendados: temperatura 0,8, top-p 0,95, top-k 50 y penalizacion por repeticion 1,05.

## Comparativa con modelos similares

| Modelo | Relacion | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kitsune-Tales-E4B-EN-LoRA | Adaptador LoRA sobre Gemma 4 E4B | 77,8 M entrenables (0,97 % del base) | 2.048 tokens | Apache 2.0 | Hugging Face, 35 descargas |
| Kitsune-Tales-E4B-EN | Version consolidada del mismo proyecto | no disponible | no disponible | Apache 2.0 (segun repositorio) | Hugging Face |
| google/gemma-4-E4B-it | Modelo base generalista | no disponible | no disponible | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparado entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo esta entrenado para ingles; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- La longitud maxima de entrenamiento es de 2.048 tokens, lo que limita la generacion de textos largos en una sola pasada y puede requerir estrategias de encadenamiento.
- Al ser un ajuste especializado en fantasia y light novel, es probable que el rendimiento en tareas generales (codigo, matematicas, razonamiento) se degrade respecto al modelo base; no hay evaluaciones publicadas que lo cuantifiquen.
- Debe cargarse sobre la revision exacta `ee0ef6023621cff504d758262d4e04895a5af4a2` de `google/gemma-4-E4B-it`; usar otra revision puede provocar inconsistencia de pesos.
- No se han documentado sesgos especificos ni tasas de alucinacion en la informacion disponible.
- El uso de la licencia Apache 2.0 del adaptador no exime de revisar los terminos del modelo base de Google, cuya licencia no se detalla en la informacion proporcionada.
- Con 35 descargas y 0 likes, el modelo tiene validacion externa minima; conviene realizar evaluaciones propias antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/whoashish115/Kitsune-Tales-E4B-EN-LoRA
- Modelo consolidado: https://huggingface.co/whoashish115/Kitsune-Tales-E4B-EN
- Version GGUF: https://huggingface.co/whoashish115/Kitsune-Tales-E4B-EN-GGUF
- Dataset: https://huggingface.co/datasets/whoashish115/Kitsune-Tales-EN-Fantasy-SFT
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Sitio del proyecto: https://kitsune-tales-qwen.vercel.app
- GitHub: https://github.com/whoashish115/kitsune-tales-qwen
- Informe: https://github.com/whoashish115/kitsune-tales-qwen/blob/main/REPORT.md
- W&B: https://wandb.ai/whoashish115-base/Kitsune-Tales-E4B
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/whoashish115/Kitsune-Tales
