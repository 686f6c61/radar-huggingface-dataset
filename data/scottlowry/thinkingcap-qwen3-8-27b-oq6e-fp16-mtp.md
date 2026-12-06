# scottlowry/ThinkingCap-Qwen3.8-27B-oQ6e-fp16-mtp

## Resumen

ThinkingCap-Qwen3.8-27B-oQ6e-fp16-mtp es una cuantizacion mixta del modelo bottlecapai/ThinkingCap-Qwen3.8-27B, publicada por el usuario scottlowry. El checkpoint conserva la practica totalidad de los pesos en precision reducida mediante cuantizacion afina de 6 y 8 bits con grupos de 64, manteniendo en FP16 y FP32 unicamente las capas sensibles (vision y cabezales). El resultado es un unico fichero de aproximadamente 23,1 GiB que empaqueta 27.781 millones de parametros logicos con un promedio efectivo de 7,138 bits por peso.

El modelo base es un transformer multimodal de la familia Qwen3.5 (tag `qwen3_5`), con 27.781 millones de parametros totales, un cabezal de vision de 461 millones y un cabezal MTP (multi-token prediction) de 425 millones. La variante incorpora decodificacion especulativa mediante dicho cabezal MTP, lo que permite acelerar la generacion en entornos MLX. Esta pensada para ejecutarse en Apple Silicon a traves del framework MLX, no en GPUs NVIDIA.

Su relevancia actual radica en que permite desplegar un modelo de casi 28.000 millones de parametros en memorias unificadas de 32-64 GB de equipos Mac, manteniendo una calidad cercana al checkpoint original gracias a la cuantizacion mixta selectiva. Es, por tanto, una opcion practica para inferencia local de modelos grandes en hardware de consumo de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 con cabezal MTP (multi-token prediction) |
| Parametros totales | 27.781.427.952 (27,781B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 6-bit grupo 64 (88,345 %), affine 8-bit grupo 64 (9,798 %), FP16 (0,198 %), FP32 (1,658 %); promedio efectivo 7,138 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx) |
| Tamano del repositorio | 24,8 GB (23,085 GiB de pesos) |
| Modelo base | bottlecapai/ThinkingCap-Qwen3.8-27B |
| Herramienta de cuantizacion | oQ / oMLX v0.7.4.dev1 |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion, no un entrenamiento nuevo. La arquitectura subyacente corresponde a la familia Qwen3.5, un transformer multimodal con un cabezal de vision (0,461B de parametros) y un cabezal MTP (0,425B) para prediccion multi-token. El modelo de lenguaje concentra 26,896B de parametros. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

La innovacion tecnica de esta publicacion es la estrategia de cuantizacion mixta: se aplica affine 6-bit con grupo 64 al 88,345 % de los pesos, affine 8-bit al 9,798 %, y se preservan en FP16 y FP32 los tensores mas sensibles (vision y algunos cabezales). El cabezal MTP se mantiene en precision alta (FP16/FP32) para no degradar la decodificacion especulativa. La model card indica que el checkpoint se re-cuantizo el 2026-11-11 con oMLX v0.7.4.dev1 y recomienda descargar de nuevo si se tenia una copia anterior.

## Capacidades

- Generacion de texto y razonamiento: al tratarse de un modelo de la familia Qwen3.5, se espera capacidad de razonamiento general, aunque no se detalla en la model card.
- Vision: incluye un cabezal de vision de 461 millones de parametros, por lo que admite entrada de imagenes.
- Decodificacion especulativa: el cabezal MTP permite prediccion multi-token y aceleracion de la generacion en MLX.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con memoria unificada de 32-64 GB: el checkpoint de 23,1 GiB cabe en equipos Apple Silicon de gama alta, permitiendo ejecutar un modelo de 27,8B sin GPU dedicada.
- Prototipado de asistentes multimodales en local: gracias al cabezal de vision, se puede construir un asistente que procese imagenes y texto sin enviar datos a la nube.
- Investigacion sobre cuantizacion mixta: el reparto detallado de bits por componente sirve como referencia para estudiar el impacto de la precision selectiva en modelos grandes.
- Evaluacion de decodificacion especulativa con MTP: el cabezal MTP conservado en alta precision permite medir ganancias de throughput frente a generacion autoregresiva estandar en MLX.
- Desarrollo de aplicaciones de escritorio offline: al no requerir conexion, encaja en herramientas de productividad que procesan documentos e imagenes localmente.
- Pruebas de calidad de cuantizacion: util para comparar el rendimiento del checkpoint cuantizado frente al modelo base original en tareas concretas.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en hardware local, evita el envio de datos sensibles a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 23,1 GiB de pesos; en la practica se recomienda al menos 32 GB de memoria unificada para dejar margen a la cache KV y al contexto.
- GPU recomendadas: Apple Silicon con memoria unificada de 32 GB o superior (M2 Max, M3 Max, M2 Ultra, M3 Ultra). No es compatible con CUDA de forma nativa segun los tags (mlx).
- Cabe en GPU de consumo: si, en equipos Mac con 32 GB o mas de memoria unificada; no en GPUs NVIDIA de consumo mediante MLX.
- Opciones de despliegue: MLX y oMLX (libreria declarada `mlx`). No se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen3.8-27B-oQ6e-fp16-mtp | 27,781B | no disponible | Mixta 6/8-bit, 7,138 bits/peso | no disponible | MLX (safetensors) |
| bottlecapai/ThinkingCap-Qwen3.8-27B (base) | 27,781B | no disponible | Original (sin cuantizar) | no disponible | no disponible |
| Otros modelos Qwen3.5 de ~27B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion mixta introduce perdida de precision respecto al modelo base; no se han publicado evaluaciones del impacto en calidad.
- No se especifica la licencia, por lo que no se puede confirmar el uso comercial.
- No se detallan los idiomas soportados ni la longitud de contexto, lo que dificulta planificar despliegues multilingues o de contexto largo.
- El formato esta atado a MLX; no es directamente utilizable en ecosistemas CUDA, llama.cpp u Ollama.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La model card advierte de que hubo una re-cuantizacion el 2026-11-11; copias anteriores pueden diferir.
- Solo 98 descargas y 0 likes en el momento de la consulta, lo que sugiere validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/scottlowry/ThinkingCap-Qwen3.8-27B-oQ6e-fp16-mtp
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-27B
- Repositorio oQ / oMLX: https://github.com/jundot/omlx
