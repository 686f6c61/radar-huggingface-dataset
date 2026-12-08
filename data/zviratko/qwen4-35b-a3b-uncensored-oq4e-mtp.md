# zviratko/Qwen4-35B-A3B-Uncensored-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ4e-mtp es una cuantizacion de 4 bits del modelo Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. El modelo base combina 56.800 millones de parametros totales con aproximadamente 3.000 millones de parametros activos por token (de ahi el sufijo A3B), lo que lo situa en la categoria de modelos MoE de gran capacidad pero coste de inferencia reducido. La variante aqui descrita ha sido publicada por el usuario zviratko y se presenta como una version "uncensored", es decir, presumiblemente con el ajuste de alineacion relajado para reducir rechazos.

El repositorio incluye pesos en formato safetensors cuantizados en 4 bits (esquema oQ4e, una variante de cuantizacion con imatrix) y conserva la cabeza MTP (Multi-Token Prediction), que fue recuantizada a partir de la version actualizada de los pesos oficiales de Qwen publicada en el commit e45bb95. El tronco del modelo permanece sin cambios respecto a la cuantizacion original.

La relevancia de esta ficha es doble: por un lado documenta un ejemplo de cuantizacion de un MoE de ~57.000 millones de parametros para despliegue con requisitos de VRAM moderados; por otro, advierte de que se trata de un modelo derivado, sin licencia declarada, sin idiomas declarados y sin benchmarks publicados, lo que limita seriamente su uso en produccion sin una evaluacion propia previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), etiqueta `qwen4_moe` |
| Parametros totales | 56.823.261.843 (~56,8 mil millones) |
| Parametros activos | ~3 mil millones (inferido del sufijo A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, esquema oQ4e con imatrix y bits/grupos por modulo |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 35,2 GB |
| Cabeza MTP | Incluida y recuantizada (commit e45bb95 de Qwen/Qwen4-35B-A3B) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts, tal como indica la etiqueta `qwen4_moe`. La nomenclatura 35B-A3B sugiere 35.000 millones de parametros en el modelo original y unos 3.000 millones activos por token, aunque el recuento real de safetensors del repositorio asciende a 56.823.261.843 parametros, probablemente porque incluye tensores adicionales (cabeza MTP, embeddings, capas de salida) que no computan en el recuento nominal. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

La innovacion tecnica destacable de esta variante es la preservacion y recuantizacion de la cabeza MTP (Multi-Token Prediction). Segun la model card, todos los tensores `mtp.*` fueron recuantizados a partir de la cabeza actualizada del modelo oficial Qwen/Qwen4-35B-A3B en el commit e45bb95 ("Update MTP weights (1207)"), manteniendo los mismos bits por modulo, los mismos tamanos de grupo y la imatrix original del esquema oQe. El autor indica que la cabeza del modelo fuente era identica byte a byte a la anterior, por lo que el intercambio es equivalente. El tronco del modelo no se modifico respecto a la cuantizacion previa.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B (no verificadas en esta variante).
- Prediccion multi-token mediante la cabeza MTP, que puede habilitar decodificacion especulativa o generacion acelerada si el runtime la soporta.
- Capacidad de codigo y matematicas: no disponible de forma explicita en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (los idiomas no estan declarados en el repositorio).
- Modo "uncensored": la variante pretende reducir los rechazos del modelo alineado, aunque no se documenta el metodo ni el alcance de la modificacion.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Evaluacion de cuantizaciones MoE en 4 bits: el repositorio sirve para medir la perdida de calidad de un MoE de ~57.000 millones de parametros al pasar a oQ4e, comparando contra los pesos oficiales en precision completa.
- Despliegue en una sola GPU de gama alta: con 35,2 GB de pesos, el modelo puede cargarse en una A100 de 80 GB o en una H100, y potencialmente en una RTX 4090 de 24 GB solo si se aplica cuantizacion adicional o descarga por capas, lo que permite experimentar con un MoE grande en hardware de consumo.
- Investigacion sobre decodificacion especulativa: la cabeza MTP recuantizada permite probar tecnicas de prediccion multi-token en runtimes que la soporten, midiendo la ganancia de throughput frente a la decodificacion autoregresiva clasica.
- Pruebas de robustez y seguridad: al tratarse de una variante "uncensored", es util para estudiar como cambia el comportamiento del modelo ante prompts sensibles y para calibrar filtros de salida en pipelines de moderacion.
- Prototipado de asistentes conversacionales de dominio acotado: si el contexto del modelo base es amplio, podria emplearse en tareas de resumen o extraccion sobre documentos largos, siempre con validacion humana.
- Benchmarking interno de infraestructura: sirve para medir latencia y throughput de un MoE de ~3.000 millones de parametros activos en vLLM, llama.cpp u otros motores, comparando con alternativas densas del mismo orden de magnitud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de latencia o throughput, y la model card solo documenta el cambio en la cabeza MTP.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos ~35,2 GB solo para los pesos en 4 bits, mas overhead de activaciones y cache KV; en la practica se recomienda disponer de 40-48 GB para contexto corto y mas si el contexto es largo.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200 o GPUs con 48 GB o mas (RTX A6000, L40S). En una RTX 4090 de 24 GB no cabe completa en 4 bits sin descarga por capas o cuantizacion adicional.
- Cabe en GPU de consumo: solo parcialmente; con llama.cpp y offload a RAM del sistema puede ejecutarse en una RTX 4090 o 3090, a costa de latencia.
- Opciones de despliegue: vLLM (si soporta el formato oQ4e y la arquitectura qwen4_moe), llama.cpp/GGUF tras conversion, TGI y Ollama si se genera el artefacto correspondiente. La compatibilidad exacta no esta verificada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ4e-mtp (este) | ~56,8 mil millones | ~3 mil millones (inferido) | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (modelo base) | ~35 mil millones (nominal) | ~3 mil millones | no disponible | no disponible en esta ficha | Hugging Face oficial |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no puede completarse.

## Limitaciones y advertencias

- Licencia no declarada: no hay informacion sobre permisos de uso comercial, redistribucion o modificacion; usar en produccion sin aclarar la licencia es un riesgo legal.
- Idiomas no declarados: se desconoce el soporte real de castellano y de otras lenguas, por lo que hay que validarlo empiricamente.
- Variante "uncensored": la relajacion de la alineacion puede aumentar la probabilidad de contenido toxico, sesgado o inseguro; requiere filtros de salida propios.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluaciones de fidelidad publicadas para esta cuantizacion.
- Perdida por cuantizacion: el paso a 4 bits (oQ4e) puede degradar tareas sensibles a precision, como matematicas o codigo, sin que el autor haya publicado una comparacion contra el modelo original.
- Cabeza MTP recuantizada: aunque el autor afirma que el intercambio es equivalente, no hay verificacion independiente de que la recuantizacion no introduzca divergencias.
- Sin benchmarks ni descargas: el repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion por parte de la comunidad.
- Compatibilidad de runtime no garantizada: el soporte de la arquitectura qwen4_moe y del esquema oQ4e en vLLM, llama.cpp o TGI no esta confirmado en la informacion disponible.
- Fecha de creacion futura (2026-12-08): conviene verificar la procedencia y la integridad de los pesos antes de usarlos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zviratko/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de actualizacion de pesos MTP: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
