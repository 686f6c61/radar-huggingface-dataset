# qyou0721/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario qyou0721 y cuantizada por AtomicChat. Se trata de una variante "uncensored" obtenida mediante tecnicas de abliteration, que elimina o reduce los mecanismos de rechazo del modelo base, y distribuida en multiples formatos de cuantizacion (IQ2, IQ3, IQ4, Q4_K_M) en dos versiones, v1.8 y v6, esta ultima con un LoRA de reparacion separado. El pipeline es image-text-to-text, lo que indica que el modelo base es multimodal.

El modelo base, Qwen4-35B-A3B, sigue la nomenclatura de modelos MoE de Qwen (35B parametros totales, 3B activos), aunque la model card no detalla la arquitectura ni la longitud de contexto. El repositorio ocupa 517,5 GB y esta pensado para ejecutarse localmente con llama.cpp y Atomic Chat, con la promesa de un 19,1% menos de tokens de salida y un 17,1% menos de tiempo en la version v6 con Repair frente a la v1.8 en 2.400 ejecuciones emparejadas.

La relevancia actual radica en la demanda de modelos sin filtros de contenido ejecutables en hardware local, asi como en la existencia de un ecosistema de cuantizaciones dinamicas (Atomic Dynamic GGUFs) que permite ajustar el modelo a distintas capacidades de VRAM. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida de la nomenclatura A3B; no detallada en la model card) |
| Parametros totales | 35B (segun nomenclatura del modelo base) |
| Parametros activos | 3B (segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AD-IQ2_XS, AD-IQ2_XXS, AD-IQ3_S, AD-IQ4_XS, AD-Q4_K_M (en GGUF); BF16, FP8 y NVFP4 en Safetensors (version 1.8) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), Safetensors (BF16/FP8/NVFP4), MLX 4-bit (repositorio separado) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo base Qwen4-35B-A3B. Por la nomenclatura (35B-A3B) se infiere una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, aunque este dato no esta confirmado en la informacion disponible. El pipeline image-text-to-text indica que el modelo base acepta entradas de imagen y texto.

El proceso de "uncensoring" se realiza mediante abliteration, una tecnica que identifica y elimina las direcciones de activacion asociadas al rechazo de contenido. La cuantizacion emplea imatrix (matrices de importancia) para preservar la calidad en formatos de baja precision. La version v6 incorpora un LoRA de reparacion separado que, segun el autor, reduce el numero de tokens de salida en un 19,1% y el tiempo de ejecucion en un 17,1% frente a la v1.8 en 2.400 ejecuciones emparejadas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, heredadas del modelo base Qwen4-35B-A3B.
- Capacidades multimodales de imagen y texto (pipeline image-text-to-text).
- Codigo y matematicas: presumiblemente presentes por el modelo base, aunque no se detallan en la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo "uncensored": reduccion de los rechazos de contenido mediante abliteration.
- Ejecucion local con llama.cpp y Atomic Chat.
- Compatibilidad con LoRA de reparacion (v6) para mejorar la eficiencia de generacion.

## Casos de uso

- Generacion de texto creativo sin filtros: el modelo permite explorar narrativas y contenido que los modelos alineados rechazan, gracias a la abliteration aplicada sobre el modelo base.
- Investigacion sobre seguridad y alineacion: util para estudiar el comportamiento de modelos sin mecanismos de rechazo y comparar con versiones alineadas en experimentos controlados.
- Ejecucion local en estaciones de trabajo: la disponibilidad de cuantizaciones desde IQ2 hasta Q4_K_M permite desplegar el modelo en equipos con distintos niveles de VRAM mediante llama.cpp.
- Procesamiento de imagenes y texto: el pipeline image-text-to-text permite tareas de descripcion de imagenes, extraccion de informacion visual y conversacion multimodal en local.
- Desarrollo de asistentes personalizados: la licencia Apache 2.0 facilita la integracion en productos propios sin restricciones de uso comercial, siempre que se cumplan las condiciones de la licencia.
- Evaluacion de cuantizaciones: el repositorio ofrece comparativas entre formatos y versiones (v1.8 frente a v6 con Repair), util para seleccionar el equilibrio entre calidad y rendimiento en produccion.
- Despliegue en entornos con privacidad de datos: al ejecutarse localmente con llama.cpp, los datos no salen del equipo, lo que resulta adecuado para entornos con requisitos de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica proporcionada es la comparativa interna entre versiones: en 2.400 ejecuciones emparejadas, la v6 con Repair uso un 19,1% menos de tokens de salida y tardo un 17,1% menos de tiempo que la v1.8. No se detallan las tareas evaluadas ni la calidad de las respuestas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. La model card advierte que el recuento de parametros no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM. El repo ocupa 517,5 GB en total, lo que incluye todas las cuantizaciones y versiones.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabida en GPU de consumo: no confirmada. Las cuantizaciones IQ2 e IQ3 estan disenadas para reducir el consumo de memoria, pero no se especifican requisitos minimos.
- Opciones de despliegue: llama.cpp (mencionado explicitamente) y Atomic Chat (aplicacion del cuantizador). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible. Solo se conoce la mejora relativa de la v6 con Repair frente a la v1.8 (17,1% menos de tiempo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF (este) | 35B totales / 3B activos (inferido) | no disponible | Apache 2.0 | GGUF, Safetensors, MLX 4-bit |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (inferido) | no disponible | no disponible | Hugging Face |
| Qwen4-35B-A3B-Uncensored-MLX-AD-4bit | 35B totales / 3B activos (inferido) | no disponible | Apache 2.0 | MLX 4-bit |

No se dispone de datos de rendimiento comparativo entre estas variantes ni con modelos de otros fabricantes de la misma categoria.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido danino, sesgado o ilegal sin advertencia. No es apto para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; el proceso de abliteration puede degradar la calidad general del modelo.
- La model card no detalla la longitud de contexto, los idiomas soportados ni las capacidades de tool calling, lo que dificulta planificar su uso en produccion.
- El recuento de parametros no esta verificado y no debe usarse para estimar VRAM.
- El repositorio tiene 0 descargas y 0 likes, sin validacion de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado por un modelo sin filtros puede incumplir normativas locales; el usuario asume la responsabilidad legal.
- La version v6 requiere cargar un LoRA de reparacion separado para obtener las mejoras de eficiencia; sin el, el comportamiento es el de la v1.8.
- Los archivos de v1.8 y v6 comparten nombres, por lo que deben mantenerse en carpetas separadas para evitar confusiones.
- No se especifican requisitos minimos de hardware ni latencias, lo que impide garantizar un rendimiento concreto en un despliegue dado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qyou0721/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Atomic Chat: https://atomic.chat/
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X de Atomic Chat: https://x.com/atomic_chat_hq
- Coleccion Uncensored: https://huggingface.co/collections/AtomicChat/qwen4-35b-a3b-uncensored-6b12666ecac890776f865b5d
- API Uncensored: https://aimlapi.com/uncensored-ai-api
- Version MLX 4-bit: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- LoRA de reparacion (v6): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/resolve/v6/Qwen4-35B-A3B-Uncensored-Repair-LoRA.gguf
