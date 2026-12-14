# yabaimimi/OS-Software__Qwen4-35B-A3B-Uncensored-Heretic-v3-EXL3

## Resumen

`yabaimimi/OS-Software__Qwen4-35B-A3B-Uncensored-Heretic-v3-EXL3` es una version cuantizada en formato EXL3 del modelo `OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3`, un fine-tune sin censura ("uncensored") de la familia Qwen con arquitectura Mixture-of-Experts (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, segun indica el nombre del modelo. La cuantizacion se ha realizado con exllamav3 v1.7.2 y esta pensada para su uso con el motor de inferencia ExLlamaV3 y el servidor TabbyAPI.

El modelo resuelve el problema de desplegar un MoE de 35B en GPUs de consumo o en entornos con VRAM limitada, reduciendo el peso de los pesos mediante cuantizacion EXL3 (una familia de cuantizacion de precision mixta orientada a GPUs NVIDIA Ampere y posteriores). Al estar basado en un fine-tune "uncensored", esta orientado a casos de uso donde se requiere menor rechazo de contenido, lo que conlleva implicaciones legales y de seguridad que se detallan en las advertencias.

La relevancia actual es limitada: la ficha del repositorio registra 0 descargas y 0 likes, no hay informacion sobre el pipeline ni sobre los idiomas soportados, y la model card es minima (solo describe la cuantizacion y los terminos de uso). No se dispone de datos de entrenamiento, benchmarks ni evaluaciones publicadas en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), segun el nombre del modelo (detalles internos no disponibles) |
| Parametros totales | 35B (segun el nombre del modelo; no confirmado en la model card) |
| Parametros activos | 3B (segun el nombre del modelo; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (cuantizacion de precision mixta de ExLlamaV3); se menciona QTIP en los tags |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (formato propietario de ExLlamaV3; no GGUF ni safetensors estandar) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es `OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3`, un fine-tune de la familia Qwen con arquitectura MoE de 35B parametros totales y 3B activos. La model card de esta version cuantizada no aporta detalles sobre la arquitectura interna (numero de capas, dimensiones, mecanismo de atencion, tipo de expertos) ni sobre el proceso de entrenamiento del modelo base: no se indica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras.

La unica innovacion tecnica documentada es el proceso de cuantizacion: el modelo se ha convertido a formato EXL3 mediante exllamav3 version 1.7.2. EXL3 es un esquema de cuantizacion de precision mixta disenado para GPUs NVIDIA (Ampere, Ada y Hopper) que permite reducir el peso del modelo manteniendo una calidad de inferencia cercana al modelo en precision completa, a costa de requerir un motor de inferencia especifico (ExLlamaV3/TabbyAPI) y de no ser portable a otros runtimes como llama.cpp u Ollama. Los tags incluyen tambien QTIP, lo que sugiere que la cuantizacion puede emplear tecnicas de cuantizacion por producto tensorial, aunque no se especifica el bit-width exacto ni la configuracion de cuantizacion.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B (no verificadas en la informacion disponible).
- Fine-tune "uncensored": el modelo esta ajustado para reducir los rechazos de contenido, lo que amplia el rango de respuestas generadas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (el campo de idiomas no esta informado).
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Ejecucion eficiente en GPU mediante ExLlamaV3 y servidor TabbyAPI, con soporte de cuantizacion EXL3.

## Casos de uso

- Despliegue local de un MoE de 35B en GPU de consumo: gracias a la cuantizacion EXL3, el modelo puede cargarse en GPUs NVIDIA con 24 GB de VRAM (por ejemplo, RTX 3090 o RTX 4090) usando ExLlamaV3, lo que permite ejecutar un modelo de 35B totales con solo 3B activos por token en hardware asequible.
- Servidor de inferencia compatible con OpenAI API: mediante TabbyAPI, el modelo puede exponerse como endpoint compatible con la API de OpenAI para integrarse en aplicaciones existentes sin reescribir el cliente.
- Generacion de texto creativo sin filtros: el ajuste "uncensored" lo hace adecuado para tareas de escritura creativa, roleplay o generacion de contenido donde los modelos alineados rechazan peticiones, siempre que el usuario asuma la responsabilidad legal del uso.
- Experimentacion en investigacion sobre alineacion y censura: util para estudiar el comportamiento de modelos sin alineacion de seguridad y comparar respuestas frente a versiones alineadas del mismo modelo base.
- Procesamiento por lotes en entornos con VRAM limitada: el bajo numero de parametros activos (3B) reduce el coste computacional por token, lo que permite procesar lotes grandes en una sola GPU con la cuantizacion EXL3.
- Prototipado de asistentes conversacionales de dominio especifico: al ser un fine-tune, puede servir como base para ajustes adicionales o para evaluar el comportamiento del modelo en conversaciones multi-turno antes de invertir en infraestructura mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa, un modelo MoE de 35B totales cuantizado en EXL3 (tipicamente en torno a 3-4 bits por peso) suele ocupar del orden de 15-20 GB de VRAM para los pesos, mas la cache KV, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: GPUs NVIDIA Ampere o posteriores (RTX 3090, RTX 4090, A100, H100), ya que EXL3 requiere soporte de instrucciones y kernels especificos de ExLlamaV3.
- Cabe en GPU de consumo: previsiblemente si en RTX 3090/4090 (24 GB) con contexto moderado, aunque no hay datos confirmados en la informacion disponible.
- Opciones de despliegue: ExLlamaV3 y TabbyAPI (segun los tags); no es compatible con llama.cpp, Ollama ni TGI en su formato EXL3.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| yabaimimi/OS-Software__Qwen4-35B-A3B-Uncensored-Heretic-v3-EXL3 | 35B totales / 3B activos (segun nombre) | no disponible | Apache 2.0 | EXL3 | 0 descargas, 0 likes |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3 | 35B totales / 3B activos (segun nombre) | no disponible | no disponible | no disponible | modelo base referenciado |
| Otros MoE de ~30-35B (p. ej. Qwen3-30B-A3B) | ~30B totales / ~3B activos | no disponible en esta ficha | no disponible | safetensors, GGUF | no disponible |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada; la comparativa se limita a parametros y formato de distribucion.

## Limitaciones y advertencias

- Modelo "uncensored": el fine-tune reduce los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido danino, ilegal o inapropiado. El autor declina toda responsabilidad y exige al usuario ser adulto (18+) y aceptar los terminos de uso.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; al ser un fine-tune sin datos de entrenamiento documentados, el riesgo de alucinacion no puede acotarse.
- Limitaciones de contexto e idioma: no se dispone de informacion sobre la longitud de contexto ni sobre los idiomas soportados.
- Restricciones de licencia: la licencia declarada es Apache 2.0, pero los terminos de uso adicionales de la model card imponen condiciones (responsabilidad del usuario, mayoria de edad) que deben revisarse antes de uso comercial.
- Portabilidad limitada: el formato EXL3 solo es utilizable con ExLlamaV3/TabbyAPI y GPUs NVIDIA compatibles; no se puede cargar en llama.cpp, Ollama, TGI ni en GPUs AMD/Apple.
- Falta de validacion: el repositorio tiene 0 descargas y 0 likes, sin pipeline declarado ni evaluaciones publicadas, por lo que no hay evidencia externa de calidad o estabilidad en produccion.
- La cuantizacion EXL3 introduce una perdida de precision respecto al modelo base; no se han publicado mediciones de la degradacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yabaimimi/OS-Software__Qwen4-35B-A3B-Uncensored-Heretic-v3-EXL3
- Modelo base: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
