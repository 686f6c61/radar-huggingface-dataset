# Xylolabs/INTELLECT-4-GGUF

## Resumen

INTELLECT-4-GGUF es la conversion a formato GGUF de INTELLECT-4, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por PrimeIntellect y distribuido en cuantizaciones por Xylolabs para su uso con `llama.cpp`. El modelo base cuenta con 284.000 millones de parametros totales y 13.000 millones activos por token, y ha sido post-entrenado a partir de DeepSeek-V4-Flash-Base para tareas agenticas de largo horizonte.

Su rasgo diferencial es que esta entrenado de forma nativa como modelo de lenguaje recursivo (RLM): opera escribiendo codigo Python en un kernel persistente, invoca herramientas desde codigo, compacta su propio contexto para superar la ventana y delega subtareas a sub-agentes. Incluye un modo de razonamiento explicito que devuelve primero el razonamiento y despues la respuesta final.

Esta publicacion concreta ofrece cuatro tamanos de cuantizacion (de 81,5 GB a 305,1 GB) optimizados para que los expertos enrutados, que concentran la mayor parte de la memoria, carguen en bits bajos mientras el resto de matrices grandes permanecen en Q6_K o superior. El repo se actualizo el 30 de diciembre de 2026 con tres tamanos adicionales y metricas de fidelidad frente a los pesos BF16 originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (deepseek_v4), transformador con expertos enrutados |
| Parametros totales | 284.334.567.511 (~284B) |
| Parametros activos | 13B |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de arranque usa `-c 32768`) |
| Tipos de cuantizacion | IQ2_XXS (81,5 GB), Q2_K (107,5 GB), IQ3_M (134,5 GB), Q8_0 (305,1 GB), con matriz de importancia (imatrix) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (multiparte, hasta 3 ficheros en los tamanos menores) |

## Arquitectura y entrenamiento

INTELLECT-4 es un MoE de 284B parametros totales con 13B activos, post-entrenado desde DeepSeek-V4-Flash-Base. El entrenamiento se realizo con las herramientas prime-rl y verifiers de PrimeIntellect, orientado a trabajo agentico de largo horizonte. El modelo esta disenado como RLM (recursive language model): actua escribiendo Python en un kernel persistente, llama a herramientas desde ese codigo, compacta su contexto para seguir trabajando mas alla de la ventana y delega subtareas en sub-agentes.

Las cuantizaciones de Xylolabs aplican un reparto asimetrico de bits: los expertos enrutados reciben los bits mas bajos y el resto de matrices grandes se mantienen en Q6_K o superior en los tamanos pequenos. Se publican metricas de fidelidad frente a BF16 (divergencia KL media y acuerdo top-1). El modelo emplea un formato de prompt propio gestionado por la plantilla de chat incluida en el primer fichero, con soporte de herramientas; la salida devuelve primero el razonamiento y despues la respuesta delimitada por etiquetas de contenido, y las llamadas a herramientas se emiten como texto. Las etiquetas think del modelo no se exponen como control de API, sino como parte del turno generado.

## Capacidades

- Generacion de texto conversacional y razonamiento con traza explicita (razonamiento previo a la respuesta).
- Escritura y ejecucion de codigo Python en un kernel persistente como mecanismo de accion principal.
- Llamada a herramientas desde codigo (tool calling y function calling emitidos como texto).
- Comportamiento agentico de multiples pasos: planificacion, ejecucion y verificacion.
- Gestion recursiva de contexto: compactacion automatica y delegacion a sub-agentes.
- Uso recomendado conjuntamente con el harness Prime Agent para tareas RLM.
- Generacion de codigo y resolucion de tareas de ingenieria en pipelines de CI/CD.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de programacion autonomos: el modelo escribe y ejecuta Python en un kernel persistente, llama a herramientas desde el codigo y compacta su contexto para tareas que exceden la ventana, lo que lo hace adecuado para refactorizaciones largas o depuracion iterativa.
- Orquestacion multi-agente: puede delegar subtareas a sub-agentes, util para pipelines que reparten trabajo entre un coordinador y ejecutores especializados.
- Automatizacion de CI/CD: integrado via `llama-server` y tool calling, puede ejecutar tareas de revision, generacion de tests o correccion de errores dentro de un pipeline de integracion continua.
- Analisis de repositorios extensos: la compactacion de contexto permite recorrer arboles de codigo y ficheros grandes sin perder el estado de la tarea, manteniendo el plan en el kernel.
- Atencion al cliente avanzada con acceso a herramientas: la capacidad de function calling permite consultar sistemas externos y encadenar multiples acciones antes de responder.
- Investigacion sobre RLM: el modelo sirve como referencia para estudiar modelos que razonan recursivamente y gestionan su propia memoria, en combinacion con el harness Prime Agent.
- Despliegue en hardware heterogeneo: con `-ot exps=CPU`, los expertos enrutados permanecen en RAM y solo unos 6 GB ocupan la GPU, lo que permite ejecutar tareas agenticas en equipos con una GPU de consumo moderado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion proporcionada. Si se incluyen metricas de fidelidad de la cuantizacion frente a los pesos BF16.

| Cuantizacion | Tamano del fichero | En tarjeta | Mean KL | Mean top-1 | WikiText-2 KL | Chat KL | Held-out KL |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs IQ2_XXS | 81,5 GB | 80,9 GB | 0,2107 | 84,5% | 0,3513 | 0,1046 | 0,1763 |
| Xylolabs Q2_K | 107,5 GB | 106,9 GB | 0,0921 | 90,0% | 0,1579 | 0,0409 | 0,0775 |
| Xylolabs IQ3_M | 134,5 GB | 134,0 GB | 0,0427 | 93,0% | 0,0735 | 0,0204 | 0,0342 |
| Xylolabs Q8_0 | 305,1 GB | 304,0 GB | 0,0124 | 96,4% | 0,0203 | 0,0065 | 0,0102 |

Notas: "En tarjeta" es la memoria de GPU ocupada por los pesos con `-ngl 99` sin contar el contexto. Menor KL significa mayor cercania a los pesos BF16 originales; top-1 mide la frecuencia con la que ambos eligen el mismo token. El metodo detallado esta en `BENCHMARKS.md`.

## Requisitos de hardware

- Memoria de GPU: entre 80,9 GB (IQ2_XXS) y 304,0 GB (Q8_0) solo para pesos con todas las capas en GPU, sin contar contexto.
- GPU recomendadas: para Q8_0, configuraciones multi-GPU con 300+ GB (por ejemplo, 4x H100 80 GB); para IQ2_XXS y Q2_K, nodos con 8x A100/H100 o combinaciones de H200.
- Opcion parcial en GPU: `-ot exps=CPU` mantiene los expertos enrutados en RAM y deja unos 6 GB en la GPU, lo que permite ejecutar en una unica GPU de consumo con suficiente RAM de sistema (se necesita alojar el resto de pesos).
- GPU de consumo: no cabe completo en RTX 4090 o similares; solo es viable con el reparto GPU/RAM mencionado.
- Opciones de despliegue: `llama.cpp` (commit `80d05b1` o posterior), `llama-server`; tambien existen formatos NVFP4, MLX 4-bit y Strata, aunque requieren stacks distintos.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Requisito de formato: los ficheros son multiparte (hasta 3 en los tamanos menores); deben cargarse todos y pasa el primero a `llama-server`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| INTELLECT-4-GGUF (este) | 284B totales / 13B activos | No disponible (ejemplo con 32768) | MIT | GGUF multiparte | Cuantizado por Xylolabs, agentico/RML |
| INTELLECT-4 (BF16) | 284B / 13B | No disponible | MIT | safetensors BF16 | Modelo base sin cuantizar |
| DeepSeek-V4-Flash-Base | No disponible en la informacion | No disponible | No disponible | safetensors | Base sobre la que se post-entreno |

No se dispone de datos de modelos comparables adicionales (rendimiento o contexto) en la informacion proporcionada.

## Limitaciones y advertencias

- No hay datos de benchmarks de tareas, por lo que no se puede comparar de forma cuantitativa con alternativas del mismo tamano.
- Las cuantizaciones de 2 bits (IQ2_XXS, Q2_K) introducen divergencia notable (Mean KL de 0,2107 y 0,0921; top-1 de 84,5% y 90,0%), lo que puede degradar tareas agenticas sensibles.
- El formato de prompt es propio; `llama-server` coincidio con el renderer oficial en 107 de 120 conversaciones de prueba y en 13 modifico o elimino campos (metadatos de mensajes, herramientas sin descripcion), por lo que el tool calling puede no reproducirse exactamente fuera del harness recomendado.
- El ejemplo de arranque funciona con `-c 32768`; la longitud de contexto nativa no se detalla en la informacion.
- Los idiomas soportados no estan declarados, por lo que no se garantiza cobertura multilingue.
- La salida incluye razonamiento y marcas de contenido; los consumidores deben parsear la respuesta delimitada por las etiquetas de contenido y no asumir una salida limpia por defecto.
- El repo ocupa 629,5 GB en total y los ficheros multiparte elevan el coste de descarga y almacenamiento.
- Para tareas agenticas se recomienda usar el harness Prime Agent, dado que el modelo depende de una ejecucion persistente y no solo de una conversacion aislada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/INTELLECT-4-GGUF
- Modelo base: https://huggingface.co/PrimeIntellect/INTELLECT-4
- Modelo base BF16: https://huggingface.co/PrimeIntellect/INTELLECT-4-BF16
- DeepSeek-V4-Flash-Base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Base
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/intellect-4-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Renderers: https://github.com/PrimeIntellect-ai/renderers
- Prime Agent: https://github.com/PrimeIntellect-ai/prime-agent
- prime-rl: https://github.com/PrimeIntellect-ai/prime-rl
- verifiers: https://github.com/PrimeIntellect-ai/verifiers
- Informe tecnico: https://www.primeintellect.ai/papers/intellect-4.pdf
- Blog: https://www.primeintellect.ai/blog/intellect-4
- Formato NVFP4: https://huggingface.co/Xylolabs/INTELLECT-4-NVFP4
- Formato MLX 4-bit: https://huggingface.co/Xylolabs/INTELLECT-4-MLX-4bit
- Formato Strata: https://huggingface.co/Xylolabs/INTELLECT-4-Strata
