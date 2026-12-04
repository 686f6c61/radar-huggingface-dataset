# Xylolabs/Qwen3.5-4B-Base-GGUF

## Resumen

Qwen3.5-4B-Base-GGUF es una cuantización en formato GGUF del modelo base Qwen/Qwen3.5-4B-Base, publicada por el usuario Xylolabs para su uso con llama.cpp. Se trata de una conversión de pesos, no de un modelo entrenado desde cero: el autor original del modelo es el equipo Qwen, y esta ficha describe la versión cuantizada que se distribuye en este repositorio. El modelo base es un transformer denso de aproximadamente 4.326 millones de parámetros (4,3 B), orientado a generación de texto y a servir como punto de partida para fine-tuning.

La relevancia de esta publicación es práctica: ofrece pesos Q4_K_M de 2,783 GB que caben en GPUs de consumo con 24 GB o menos, e incluye una tabla de precisión comparativa frente a BF16 (divergencia KL y acuerdo top-1 sobre WikiText-2) que permite elegir el nivel de cuantización con criterio. El repositorio también documenta el contexto recomendado (32K) para distintos hardwares.

Cabe señalar que esta es una variante base, sin ajuste por instrucciones, y que la conversión omite el codificador de visión del modelo original. El modelo declara soporte para inglés y coreano, licencia Apache 2.0 y compatibilidad con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.5) |
| Parametros totales | 4.326.350.848 (4,3 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K segun la tabla de hardware de la model card |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado en este repo); la model card compara ademas Q2_K, Q3_K_S/M/L, Q4_K_S, Q5_K_S/M, Q6_K, Q8_0 e IQ1/IQ2/IQ3/IQ4 de mradermacher |
| Idiomas soportados | Ingles y coreano (en, ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de 4,3 B de parametros, publicado por Qwen como modelo base (sin ajuste por instrucciones). La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card del modelo original Qwen/Qwen3.5-4B-Base, no incluida en la informacion disponible.

La innovacion tecnica de esta publicacion es la propia cuantizacion: se ofrece un unico archivo Q4_K_M de 2,783 GB generado con llama.cpp (build concreto referenciado en la model card) y se documenta su fidelidad frente a los pesos BF16 mediante divergencia KL y acuerdo top-1 sobre WikiText-2. Segun esos datos, Q4_K_M alcanza un KL de 0,022297 y un top-1 del 92,902 % en WikiText-2, y un KL de 0,027617 y top-1 del 91,804 % en el conjunto held-out. La model card indica explicitamente que el codificador de vision del modelo original se ha omitido en esta conversion.

## Capacidades

- Generacion de texto autoregresiva: el modelo es de tipo completion, pensado para continuar un prefijo de texto (la model card usa `llama-completion` con `-no-cnv`).
- Modelo base sin ajuste por instrucciones: no esta alineado para seguir ordenes ni para formato conversacional de forma nativa, aunque el repositorio incluye la etiqueta "conversational".
- Razonamiento y codigo: capacidades heredadas del modelo base Qwen3.5-4B-Base, sin datos de benchmarks especificos en la informacion disponible.
- Multilingue: ingles y coreano declarados.
- Sin vision: el codificador de vision se ha eliminado en esta cuantizacion.
- Sin soporte documentado de tool calling, function calling ni modos de razonamiento extendido (thinking) en esta variante base.
- Compatibilidad con endpoints: etiqueta `endpoints_compatible` en el repositorio.

## Casos de uso

- Prototipado local de generacion de texto: con 2,783 GB en Q4_K_M, el modelo se puede ejecutar en un portatil con GPU de 8-12 GB o incluso en CPU, lo que permite experimentar con un modelo de 4,3 B sin infraestructura dedicada.
- Fine-tuning como punto de partida: al ser un modelo base, es adecuado para ajuste supervisado sobre dominios concretos (legal, medico, tecnico) antes de desplegar.
- Generacion de texto en ingles y coreano: util para aplicaciones de redaccion o resumen en esos dos idiomas, que son los declarados.
- Completion en pipelines de procesado por lotes: la invocacion via `llama-completion` con un fichero de prompt encaja en tareas de continuacion masiva de texto sin interfaz conversacional.
- Evaluacion de cuantizaciones: la tabla de precision del repositorio permite comparar Q4_K_M con otras cuantizaciones (Q5_K_M, Q6_K, Q8_0) para decidir el equilibrio tamano/calidad en un despliegue.
- Despliegue en hardware de gama alta con contexto largo: la model card indica 32K de contexto en GPUs como RTX 4090, H100 o DGX Spark, adecuado para documentos largos.
- Base para experimentos de investigacion: modelo pequeno y con licencia Apache 2.0 que facilita reproducir experimentos sin restricciones de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo aporta metricas de fidelidad de cuantizacion sobre WikiText-2:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q4_K_M (este repo) | 2,783 GB | 0,022297 | 92,902 % | 0,027617 | 91,804 % |
| llama.cpp Q5_K_M | 3,161 GB | 0,006444 | 95,794 % | 0,007754 | 95,294 % |
| llama.cpp Q6_K | 3,563 GB | 0,002520 | 97,377 % | 0,003082 | 96,931 % |
| llama.cpp Q8_0 | 4,611 GB | 0,000581 | 98,632 % | 0,000711 | 98,608 % |
| mradermacher Q2_K | 1,915 GB | 0,769163 | 61,961 % | 0,962537 | 58,098 % |

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa 2,783 GB; con overhead de llama.cpp y cache KV para 32K de contexto, el consumo real sera superior, aunque la model card no da cifras exactas de VRAM total.
- GPU recomendadas segun la model card: RTX 4090 / RTX 3090 (24 GB) con contexto 32K; RTX 5090 (32 GB); RTX 6000 Ada o 2 x 24 GB (48 GB); H100 (80 GB); RTX PRO 6000 Blackwell (96 GB); DGX Spark (128 GB unificada); Mac Studio M5 Max (128 GB unificada).
- Cabe en GPU de consumo: si, el archivo de 2,8 GB es apto para GPUs de consumo; la model card lo valida explicitamente en RTX 4090 y RTX 3090.
- Opciones de despliegue: llama.cpp (build concreto referenciado en la model card); al ser GGUF, tambien es compatible con otros runners de llama.cpp como Ollama o llama-cpp-python, aunque la model card solo documenta llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-Base-GGUF (este) | 4,3 B | 32K | GGUF Q4_K_M | Apache 2.0 | Modelo base cuantizado, sin vision |
| Qwen/Qwen3.5-4B-Base | 4,3 B | No disponible | safetensors | Apache 2.0 | Modelo original, incluye codificador de vision |
| mradermacher Q4_K_M (mismo base) | 4,3 B | 32K | GGUF Q4_K_M | Apache 2.0 | Cuantizacion alternativa de 2,709 GB con KL 0,022267 |

No se dispone de datos de rendimiento en tareas para comparar con modelos de otras familias del mismo tamano.

## Limitaciones y advertencias

- Es un modelo base, no ajustado por instrucciones: no responde de forma fiable a ordenes ni a formatos conversacionales; requiere prompting de continuacion o fine-tuning.
- Sin codificador de vision: no puede procesar imagenes, a diferencia del modelo original.
- Idiomas limitados a ingles y coreano segun la model card; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en un modelo base sin alineacion.
- La cuantizacion Q4_K_M introduce perdida de fidelidad (KL 0,022 frente a BF16); para tareas sensibles a la precision conviene valorar Q5_K_M o Q6_K.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base original.
- El repositorio tiene 0 likes y unas 1.093 descargas, por lo que es una publicacion de terceros sin validacion comunitaria amplia; para produccion es preferible contrastar con la version oficial de Qwen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Build de llama.cpp referenciado: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Licencia: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-GGUF/blob/main/LICENSE
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
