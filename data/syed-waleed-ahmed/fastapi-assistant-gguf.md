# syed-waleed-ahmed/fastapi-assistant-gguf

## Resumen

FastAPI Assistant GGUF es un ajuste fino mediante LoRA de Qwen/Qwen2.5-Coder-1.5B-Instruct, publicado por el usuario syed-waleed-ahmed, especializado en responder preguntas sobre el framework web FastAPI. El repositorio distribuye el modelo fusionado con el adaptador y cuantizado en un unico archivo GGUF para su uso con llama.cpp, con una ventana de contexto de 2.048 tokens y licencia Apache 2.0.

El modelo resuelve un nicho concreto: ofrecer respuestas breves y ejemplos de codigo minimos sobre FastAPI a desarrolladores que puedan verificarlos, sin necesidad de GPU. Su relevancia actual radica en que demuestra un flujo completo de ajuste fino de nicho (LoRA sobre un modelo de 1,5B), cuantizacion a GGUF y despliegue ligero (el propio autor menciona un servicio con endpoint compatible con OpenAI y recuperacion sobre la documentacion de FastAPI), todo reproducible a partir del codigo fuente publicado.

El modelo esta orientado exclusivamente a ingles y FastAPI, con 427 descargas y sin likes en el momento de la consulta, y se actualiza con etiquetas de version (por ejemplo, v2026.11.14-72d6b37) que permiten fijar las revisiones exactas de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen2.5-Coder-1.5B-Instruct) con adaptador LoRA fusionado |
| Parametros totales | 1,5B (heredados del modelo base; no se indica recuento propio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | GGUF cuantizado; se menciona Q4_K_M en el ejemplo de uso |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo, tamano de repositorio 1,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-1.5B-Instruct, un transformer de 1,5B parametros, y se ha ajustado mediante LoRA con perdida de solo completado (solo se entrenan los tokens de respuesta), usando la misma plantilla de chat en entrenamiento, evaluacion y servicio. La configuracion de LoRA es r=16, alpha=32, dropout=0,05, con modulos objetivo q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. El entrenamiento se realizo durante 3 epocas con tasa de aprendizaje 2e-4 y longitud maxima de secuencia de 512 tokens.

Los datos de entrenamiento son pares de pregunta-respuesta curados sobre FastAPI disponibles en el repositorio fuente (carpeta data/); el conjunto de evaluacion retenido de 108 preguntas nunca se uso para entrenamiento ni para seleccion de checkpoints. El adaptador se fusiono con el modelo base y se convirtio a GGUF, aplicando cuantizacion antes del despliegue. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en ingles sobre FastAPI, con respuestas concisas y ejemplos de codigo minimos.
- Generacion de codigo Python valido para casos de uso de FastAPI (el autor reporta una tasa de validez de codigo del 0,856 en la evaluacion automatica).
- Formato de chat con plantilla heredada de Qwen2.5-Coder-1.5B-Instruct, con prompt de sistema recomendado para orientar las respuestas al dominio.
- No dispone de tool calling, function calling ni capacidades de agentes multi-paso documentadas.
- No dispone de vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Asistencia a desarrolladores noveles en FastAPI: el modelo responde preguntas con ejemplos minimos ejecutables, apropiado para integraciones en editores o documentacion interactiva donde el desarrollador puede verificar la respuesta contra la documentacion oficial.
- Integracion en un servicio HTTP con endpoint compatible con OpenAI: el repositorio fuente incluye un servicio con streaming y recuperacion sobre la documentacion de FastAPI, lo que permite desplegar un asistente de nicho autoalojado.
- Generacion de esqueletos de endpoints: puede producir ejemplos basicos de rutas POST/GET con codigos de estado (por ejemplo, devolver 201 en un POST), adecuado como borrador inicial para revision humana.
- Entrenamiento y demostracion de pipelines de ajuste fino LoRA: el repositorio incluye el pipeline completo y las etiquetas de version, lo que lo convierte en referencia practica para reproducir el proceso con otro dominio.
- Evaluacion de cuantizacion GGUF frente al modelo no cuantizado: el autor puntua el GGUF con llama.cpp antes del despliegue, lo que sirve como caso de estudio de control de calidad en el flujo de cuantizacion.
- Despliegue en entornos sin GPU: con aproximadamente 1,0 GB de RAM para los pesos en Q4_K_M, el modelo puede ejecutarse en CPUs de portatiles o servidores ligeros para consultas puntuales sobre FastAPI.

## Benchmarks y rendimiento

El autor reporta una evaluacion automatica sobre 108 preguntas retenidas de FastAPI con decodificacion voraz. Las metricas son lexicas y automaticas: recall de palabras clave (nombres de API que debe mencionar la respuesta), validez de codigo (los bloques Python deben parsearse) y ROUGE-L frente a una respuesta de referencia. La puntuacion compuesta es la media por pregunta.

| Metrica | Esta version | Modelo base |
|---|---|---|
| Puntuacion compuesta | 0,672 | 0,576 |
| Recall de palabras clave | 0,711 | 0,622 |
| Validez de codigo | 0,856 | 0,779 |
| ROUGE-L | 0,455 | 0,345 |

El autor indica que las respuestas del modelo base se volvieron a puntuar con el evaluador de la version 2.4.5, que elevo su validez de codigo de 0,721 y su compuesto de 0,558, sin cambios en las puntuaciones de esta version. No hay resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Memoria estimada: aproximadamente 1,0 GB de RAM para los pesos en cuantizacion Q4_K_M, segun la model card.
- CPU: el autor indica que una CPU es suficiente para la inferencia con llama-cpp-python.
- GPU: no disponible; no se proporcionan recomendaciones de GPU concreta en la informacion disponible.
- Opciones de despliegue: llama.cpp y llama-cpp-python; el repositorio fuente ofrece un servicio HTTP con streaming, recuperacion sobre documentacion y endpoint compatible con OpenAI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| fastapi-assistant-gguf (este) | 1,5B | 2.048 tokens | Apache 2.0 | GGUF en Hugging Face | Ajuste de nicho en FastAPI, ingles, puntuacion compuesta 0,672 en evaluacion propia |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1,5B | 2.048 tokens segun su uso aqui (no disponible en esta ficha) | Apache 2.0 | Hugging Face | Referencia directa; puntuacion compuesta 0,576 con el evaluador del autor |
| Qwen2.5-Coder-7B-Instruct | 7B | No disponible | Apache 2.0 | Hugging Face | Modelo generalista de codigo de mayor tamano; sin evaluacion comparable en la informacion disponible |

No se dispone de datos comparativos con otros ajustes finos de nicho en FastAPI.

## Limitaciones y advertencias

- Con 1,5B parametros, el modelo se equivoca a menudo, incluso en codigo que parsea: inventa parametros y API y los afirma con seguridad. Las respuestas deben verificarse contra la documentacion de FastAPI.
- El codigo generado no es de confianza: debe revisarse y ejecutarse solo en un entorno aislado.
- Alcance limitado a FastAPI e ingles, con una ventana de contexto de 2.048 tokens.
- Las metricas de evaluacion son automaticas y lexicas: premian nombrar las API correctas y que el codigo parsee, no la correccion factual.
- Los marcadores de rol de la plantilla (etiquetas como im_end, im_start, user, system y assistant) son texto plano para este modelo y no tokens especiales; si no termina una respuesta con el token de fin de secuencia, continua con un turno inventado, por lo que hay que detener la generacion en cualquiera de esos marcadores.
- Las cuantizaciones GGUF se puntuan de nuevo con llama.cpp antes del despliegue; no se detalla en la informacion disponible el impacto exacto de la cuantizacion sobre cada metrica.
- La licencia Apache 2.0 permite uso comercial, aunque el repositorio contiene trabajo modificado derivado del modelo base y se recomienda revisar el archivo NOTICE.
- No se documentan sesgos conocidos en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/syed-waleed-ahmed/fastapi-assistant-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Demostracion en vivo: https://fastapi-assistant-edge.fastapi-assistant-edge.workers.dev
- Codigo fuente y pipeline: https://github.com/syed-waleed-ahmed/Niche-Finetuned-Model
- Documentacion: https://syed-waleed-ahmed.github.io/Niche-Finetuned-Model/
- Model card completa: https://github.com/syed-waleed-ahmed/Niche-Finetuned-Model/blob/main/MODEL_CARD.md
- Datos de entrenamiento: https://github.com/syed-waleed-ahmed/Niche-Finetuned-Model/tree/main/data
- Documentacion de FastAPI: https://fastapi.tiangolo.com/
- llama-cpp-python: https://github.com/abetlen/llama-cpp-python
