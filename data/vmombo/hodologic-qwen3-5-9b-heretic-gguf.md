# vmombo/Hodologic-Qwen3.5-9B-heretic-GGUF

## Resumen

Hodologic-Qwen3.5-9B-heretic-GGUF es una version modificada del modelo Qwen/Qwen3.5-9B, publicada por el usuario vmombo en el marco del proyecto Hodologic (hodologic.fr). La modificacion consiste en una ablacion de rango arbitrario aplicada con la herramienta Heretic 2.1.0, que reduce los mecanismos de rechazo del modelo original y produce una variante "decensored" o "abliterated". El resultado se ha convertido a formato GGUF en cuantizacion Q4_K_M mediante llama.cpp, lo que facilita su despliegue en entornos locales.

El modelo conserva aproximadamente 8.953.803.264 parametros (unos 8,95 mil millones) y se distribuye como modelo de generacion de texto unicamente: el modulo de vision del modelo base no esta incluido. Los idiomas declarados son frances e ingles, y la licencia es Apache 2.0, heredada del modelo original. El repositorio ocupa 5,7 GB y esta pensado para su uso con Ollama, llama.cpp y otros runtimes compatibles con GGUF.

Su relevancia radica en que documenta de forma cuantitativa el compromiso entre reduccion de rechazos y degradacion de comportamiento: segun la model card, los rechazos bajan de 100 a 25 sobre 100 peticiones del conjunto harmful_behaviors, con una divergencia KL de 0,0154 frente al original sobre harmless_alpaca. No obstante, no se han publicado benchmarks generales de esta variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen/Qwen3.5-9B; la model card no detalla la arquitectura) |
| Parametros totales | 8.953.803.264 (aproximadamente 8,95 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion publicada en este repo) |
| Idiomas soportados | Frances (fr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (version safetensors disponible en el repo Hodologic-Qwen3.5-9B-heretic) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base Qwen/Qwen3.5-9B ni los datos de entrenamiento originales (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se documenta es el procedimiento de modificacion: se aplico Heretic 2.1.0 con la tecnica de ablacion de rango arbitrario (Arbitrary-Rank Ablation) sobre las capas comprendidas entre start_layer_index 10 y end_layer_index 32, con los hiperparametros preserve_good_behavior_weight 0.7160, steer_bad_behavior_weight 0.0002, overcorrect_relative_weight 0.7808 y neighbor_count 15, en la pasada 16 sobre 100 con semilla 2026.

Tras la ablacion, los pesos se convirtieron a GGUF Q4_K_M con llama.cpp. La model card reporta dos metricas del proceso de optimizacion (medidas sobre pesos sin comprimir): los rechazos sobre 100 peticiones de mlabonne/harmful_behaviors pasan de 100 en el original a 25 en esta variante, y la divergencia KL sobre 100 peticiones de mlabonne/harmless_alpaca es de 0,0154 frente al original. El autor advierte que el conteo de rechazos se realiza por palabras clave, por lo que es aproximado, y que el conjunto de prueba esta en ingles. No se menciona ninguna innovacion adicional como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en frances e ingles, con pipeline text-generation y etiqueta conversational.
- Reduccion de rechazos respecto al modelo base: segun la model card, 25 rechazos frente a 100 en el original sobre el conjunto de prueba harmful_behaviors.
- Capacidad de razonamiento y generacion de codigo heredada del modelo base Qwen3.5-9B, aunque no se documenta de forma especifica en la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a frances e ingles segun los metadatos.
- Vision: no incluida. La model card indica explicitamente que el modulo de vision no forma parte de esta version.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de texto creativo sin filtros restrictivos: el modelo esta disenado para reducir rechazos en tareas de escritura donde el modelo original se negaria a responder, gracias a la ablacion aplicada sobre las capas 10 a 32.
- Investigacion sobre seguridad y alineacion: permite comparar el comportamiento del modelo original frente a la variante abliterated con las metricas reportadas (rechazos 25 vs 100, KL 0,0154), util para estudiar el efecto de la ablacion en modelos de ~9 B.
- Despliegue local con Ollama: el repositorio incluye un Modelfile y un GGUF Q4_K_M de 5,7 GB, lo que permite ejecutar el modelo en equipos de consumo mediante `ollama create` y `ollama run`.
- Asistente conversacional en frances e ingles: el modelo declara soporte para ambos idiomas y una pipeline conversational, adecuado para prototipos de chat en entornos controlados.
- Evaluacion de cuantizacion Q4_K_M: al ser una conversion de llama.cpp, sirve para medir el impacto de la cuantizacion de 4 bits en un modelo de ~9 B con pesos ya modificados.
- Integracion en pipelines de generacion de texto mediante endpoints compatibles: el tag endpoints_compatible sugiere compatibilidad con APIs de inferencia estandar, aunque no se detallan los runtimes soportados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ha medido ningun benchmark general sobre esta version. Las unicas metricas reportadas son las del proceso de ablacion:

| Metrica | Este modelo | Original |
|---|---|---|
| Rechazos sobre 100 peticiones de mlabonne/harmful_behaviors | 25 | 100 |
| Divergencia KL sobre 100 peticiones de mlabonne/harmless_alpaca | 0,0154 | 0 (por definicion) |

El autor advierte que el conteo de rechazos es por palabras clave y aproximado, y que el conjunto de prueba esta en ingles.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF Q4_K_M ocupa 5,7 GB, por lo que se necesita aproximadamente esa cantidad de VRAM o memoria unificada para cargar los pesos, mas el overhead de contexto y KV cache.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano (Q4_K_M de ~5,7 GB), cabe en GPU de consumo con 8 GB o mas de VRAM, aunque el autor no lo especifica.
- Cabe en consumer GPU: si, previsiblemente en tarjetas con 8 GB o mas de VRAM, dado el tamano del archivo Q4_K_M; no hay confirmacion explicita en la model card.
- Opciones de despliegue: Ollama (la model card incluye instrucciones con Modelfile), llama.cpp (usado para la conversion) y runtimes compatibles con GGUF. El tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hodologic-Qwen3.5-9B-heretic-GGUF | ~8,95 B | No disponible | Sin benchmarks generales; rechazos 25/100 y KL 0,0154 frente al original | Apache 2.0 | GGUF Q4_K_M en este repo; safetensors en Hodologic-Qwen3.5-9B-heretic |
| Qwen/Qwen3.5-9B (original) | ~8,95 B | No disponible | Referencia de la comparativa de ablacion | Apache 2.0 | Hugging Face |
| Hodologic-Qwen3.5-9B-heretic (safetensors) | ~8,95 B | No disponible | Misma modificacion, pesos sin cuantizar | Apache 2.0 | Hugging Face |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo sigue rechazando parte de las peticiones: 25 de 100 en el conjunto de prueba harmful_behaviors.
- Riesgo de alucinacion: la model card advierte que puede inventar hechos o comandos y recomienda verificar las respuestas.
- No se ha medido ningun benchmark general sobre esta version, por lo que su rendimiento en tareas estandar es desconocido.
- Los guardarrailes estan reducidos por diseno; el autor indica que no esta destinado a un servicio publico sin moderacion y que el usuario es responsable del uso y del cumplimiento de la ley.
- Limitacion idiomatica: solo se declaran frances e ingles; el conjunto de prueba de la ablacion esta en ingles.
- El modulo de vision del modelo base no esta incluido: es un modelo exclusivamente de texto.
- La cuantizacion Q4_K_M introduce perdida de precision adicional frente a los pesos safetensors.
- Restricciones de licencia: Apache 2.0, como el modelo original; no se indican restricciones adicionales de uso comercial en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/vmombo/Hodologic-Qwen3.5-9B-heretic-GGUF
- Repositorio safetensors: https://huggingface.co/vmombo/Hodologic-Qwen3.5-9B-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Herramienta Heretic: https://github.com/p-e-w/heretic
- Proyecto Hodologic: https://hodologic.fr
