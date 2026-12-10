# Xananthium/Qwen3.6-35B-A3B-Hauhau-Aggressive-W6A8-Vision

## Resumen

Qwen3.6-35B-A3B-Hauhau-Aggressive-W6A8-Vision es un checkpoint cuantizado del modelo HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive, publicado por el usuario Xananthium. Se trata de una cuantizacion nativa en formato compressed-tensors con pesos de 6 bits almacenados y activaciones dinamicas de 8 bits (W6A8), pensada para servir el modelo con vLLM sobre hardware consumer, concretamente dos RTX 3090 de 24 GiB. El modelo subyacente es un transformer MoE de la familia Qwen3.5 con 35.951.822.704 parametros totales y aproximadamente 3B parametros activos por token (segun la nomenclatura A3B del nombre).

La relevancia de esta publicacion es fundamentalmente practica: demuestra que un MoE de ~36B puede servirse en GPUs sin instrucciones nativas INT6, empaquetando los valores INT6 en palabras INT32 y desempaquetandolos para aprovechar las instrucciones INT8 de las tarjetas Ampere. El autor reporta una reduccion del 20,83% en el tamano del checkpoint y 13,57 GiB de memoria de modelo por GPU frente a 17,32 GiB de la configuracion W8A8.

La model card incluye una evaluacion local orientada a ciberseguridad, razonamiento, recuperacion de herramientas y contexto largo, con resultados medidos en dos RTX 3090 con vLLM 0.31.0. La licencia declarada es Apache 2.0. El modelo conserva componentes en mayor precision (embeddings, routers, norms, vision y componentes sensibles designados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe), decodificacion con pesos cuantizados compressed-tensors |
| Parametros totales | 35.951.822.704 |
| Parametros activos | Aproximadamente 3B (segun nomenclatura A3B; cifra exacta no disponible) |
| Longitud de contexto | Hasta 200.000 tokens en la receta de servicio (--max-model-len 200000); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | W6A8 nativa (pesos INT6 simetricos en grupos de 128, activaciones INT8 dinamicas); BF16 como dtype circundante; KV cache opcional TurboQuant Q4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), servido con vLLM |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo base HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive, que a su vez deriva de la familia Qwen3.5. La arquitectura es un transformer con mezcla de expertos (MoE) de 35.951.822.704 parametros totales y aproximadamente 3B activos, segun el sufijo A3B del nombre. La cuantizacion W6A8 almacena los pesos elegibles en INT6 con grupos simetricos de 128 y aplica activaciones INT8 dinamicas solo a las capas lineales cuantizadas, con el fallback silencioso de activaciones deshabilitado (allow_fallback: false). Embeddings, routers, norms, vision y componentes sensibles designados conservan mayor precision, y BF16 sigue siendo el dtype circundante del modelo. El empaquetado INT6 en fronteras de palabra INT32 permite usar las instrucciones INT8 de las RTX 3090 sin instruccion nativa de 6 bits, a costa de trabajo extra de desempaquetado y escalado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La model card menciona que se retuvieron pesos MTP (multi-token prediction), pero aclara que ello no implica que se haya probado decodificacion especulativa. El checkpoint soporta tensor-parallel-size 2 y KV cache turboquant_4bit_nc cuando la arquitectura lo permite; GLM MLA no usa TurboQuant en esta version.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con parser de razonamiento qwen3 en vLLM.
- Tool calling y function calling, con parser qwen3_coder y --enable-auto-tool-choice.
- Uso de herramientas en flujos tipo agente (la evaluacion incluye recuperacion tras fallo inicial de herramienta y reintentos con enfoques alternativos).
- Razonamiento multi-paso con presupuestos de salida configurables (se probaron presupuestos de 2048 y 4096 tokens).
- Recuperacion en contexto largo: la evaluacion incluye replay sintetico de contexto largo con 8 prefijos independientes.
- Capacidades de vision: el nombre del checkpoint incluye "Vision" y la model card menciona que los componentes de vision conservan mayor precision.
- Concurrencia: se midio throughput agregado con cuatro peticiones simultaneas.
- Capacidades multilingues: no disponible.
- Modo uncensored heredado del modelo base (sin filtros declarados por el autor del base).

## Casos de uso

- Despliegue de un MoE de ~36B en dos RTX 3090: la receta de servicio con tensor-parallel-size 2 y 13,57 GiB de modelo por GPU permite ejecutar el modelo en hardware consumer de 24 GiB por tarjeta, con margen para KV cache y grafos.
- Asistente de codigo con tool calling: el parser qwen3_coder y el soporte de auto tool choice permiten integrar el modelo en pipelines de agentes que invocan funciones, ejecutan comandos y recuperan de fallos de herramienta, como muestra la prueba de recuperacion de flujo (5/6).
- Analisis de documentos largos: con max-model-len de 200.000 tokens y KV cache TurboQuant 4 bits, el modelo puede procesar repositorios, informes o expedientes extensos en una sola ventana, aunque la evaluacion de contexto largo fue sintetica (47/54).
- Evaluacion de conocimiento en ciberseguridad: el modelo obtuvo 79/80 en CyberMetric-80-v1 con presupuesto de 2048 tokens, lo que lo hace util para triaje de preguntas tecnicas de seguridad, con la advertencia de posible solapamiento con datos de entrenamiento.
- Servicio con concurrencia moderada: 518,582 tokens/s agregados con cuatro peticiones simultaneas en dos 3090 lo hacen adecuado para entornos de desarrollo en equipo o prototipos con carga baja-media.
- Razonamiento con presupuesto de salida controlado: los reintentos con limite de 4096 tokens mejoraron el razonamiento exacto de 16/24 a 18/24, util en pipelines donde se necesita acotar coste y latencia.
- Experimentacion con cuantizacion W6A8: el checkpoint y el receipt de conversion sirven como referencia para estudiar el equilibrio precision/memoria/velocidad en GPUs sin soporte INT6 nativo.

## Benchmarks y rendimiento

Resultados medidos por el autor en dos RTX 3090 24 GiB con vLLM 0.31.0:

| Prueba | Resultado |
|---|---|
| CyberMetric-80-v1, presupuesto 2048 tokens | 79/80 |
| CyberMetric-80 con reintentos a 4096 tokens | 79/80 |
| Comprobaciones sinteticas de politica de seguridad, primera respuesta | 27/43 |
| Replay sintetico de contexto largo | 47/54 |
| Razonamiento sintetico de respuesta exacta, tres muestras repetidas | 16/24 |
| Razonamiento tras reintentos a 4096 tokens | 18/24 |
| Casos correctos en todas las repeticiones | 4/8 |
| Recuperacion de flujo tras fallo inicial de herramienta | 5/6 |
| Intentos extra en enfoque de herramienta fallido | 8 |
| Decodificacion en contexto corto | 188,7645 tokens/s |
| Decodificacion en contexto largo | 47,2815 tokens/s |
| Cuatro peticiones simultaneas, agregado | 518,582 tokens/s |

Comparacion W6A8 frente a W8A8 reportada por el autor: checkpoint un 20,83% mas pequeno, decodificacion en contexto corto +5,33%, decodificacion en contexto largo +1,87%, throughput agregado con cuatro peticiones +10,19%, y memoria de modelo por GPU de 13,57 GiB frente a 17,32 GiB (aproximadamente 21,65% menos antes de KV cache y grafos). El throughput incluye tokens de razonamiento, no solo respuesta visible. No se midio energia por token.

## Requisitos de hardware

- VRAM de modelo: 13,57 GiB por GPU en configuracion de dos GPUs segun vLLM, antes de KV cache y asignaciones de grafo.
- Configuracion probada: 2 x RTX 3090 de 24 GiB con tensor-parallel-size 2, dtype bfloat16 y KV cache turboquant_4bit_nc.
- GPU recomendadas: RTX 3090 (probadas); A100 y H100 no fueron probadas por el autor, pero deberian soportar la receta al disponer de INT8. El soporte INT6 nativo no es necesario.
- Cabe en GPU consumer: si, en dos RTX 3090 de 24 GiB. En una sola tarjeta de 24 GiB no hay datos publicados; el modelo completo en BF16 no cabria.
- Opciones de despliegue: vLLM 0.31.0 con --quantization humming, --linear-backend humming y --moe-backend humming; requiere instalar runtime/humming-compile-compat y variables de entorno LOCAL_HUMMING_COMPILE_COMPAT y VLLM_HUMMING_INPUT_QUANT_CONFIG. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 188,7645 tokens/s en decodificacion de contexto corto, 47,2815 tokens/s en contexto largo y 518,582 tokens/s agregados con cuatro peticiones, medidos en dos 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Hauhau-Aggressive-W6A8-Vision | 35,95B totales, ~3B activos | hasta 200.000 tokens en la receta | W6A8 compressed-tensors | Apache 2.0 | Este checkpoint; evaluacion local en 2 x 3090 |
| Mismo modelo en W8A8 (referencia del autor) | 35,95B totales, ~3B activos | no disponible | W8A8 | Apache 2.0 (presumible) | 17,32 GiB por GPU; base de la comparacion de rendimiento |
| HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive (modelo base) | 35,95B totales, ~3B activos | no disponible | BF16 (presumible) | no disponible | Modelo de origen sin cuantizar |
| Nemotron Heretic W8A8 | no disponible | no disponible | W8A8 | no disponible | Seleccionado por el propietario para despliegue en la evaluacion comparativa del autor |

## Limitaciones y advertencias

- La evaluacion es local, con dos RTX 3090 y un conjunto pequeno de pruebas; el propio autor advierte que las diferencias pequenas y dos lotes cronometrados no establecen un ganador universal.
- CyberMetric es un cuestionario publico pequeno que puede solaparse con datos de entrenamiento y no demuestra competencia practica en ciberseguridad ni constituye un ranking amplio de modelos.
- La evaluacion de politica de seguridad es sintetica y el razonamiento largo puede agotar el presupuesto de salida; la primera respuesta acerto 27/43 y el razonamiento exacto solo 4/8 casos en todas las repeticiones.
- El replay de contexto largo uso ocho prefijos independientes, no una conversacion nueva de ocho turnos.
- El modelo base es uncensored, lo que puede implicar menor alineacion y mayor riesgo de contenido no filtrado; no se detallan sesgos conocidos.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Idiomas soportados no declarados; el rendimiento fuera del ingles no esta medido.
- La receta de carga depende de vLLM 0.31.0, de un paquete de compatibilidad y de variables de entorno especificas; no es un checkpoint plug-and-play en otros motores.
- Los pesos MTP retenidos no implican que se haya probado decodificacion especulativa.
- Licencia Apache 2.0 declarada, pero el modelo base y sus terminos upstream deben verificarse antes de uso comercial.
- No se midio energia por token ni latencia de extremo a extremo en produccion.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Xananthium/Qwen3.6-35B-A3B-Hauhau-Aggressive-W6A8-Vision
- Modelo base: https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Repositorio de evaluacion: https://github.com/Xananthium/inference-model-evaluation
- Mirror del informe en Hugging Face: https://huggingface.co/datasets/Xananthium/RTX3090-MoE-Cybersecurity-Evaluation
