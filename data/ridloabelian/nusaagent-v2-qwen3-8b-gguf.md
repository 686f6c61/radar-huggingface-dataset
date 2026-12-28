# ridloabelian/nusaagent-v2-qwen3-8b-gguf

## Resumen

NusaAgent-8B v2.0 (GGUF) es la version cuantizada en formato GGUF del modelo NusaAgent-8B v2.0, desarrollado por Ridlo Abelian sobre el modelo base Qwen/Qwen3-8B mas un adaptador LoRA propio (ridloabelian/nusaagent-v2-qwen3-8b-lora). El modelo esta orientado a generacion de texto y, en particular, a tool calling, uso de agentes con cadenas de llamadas MCP (Model Context Protocol) y razonamiento en indonesio, dos de sus idiomas declarados junto al ingles.

El objetivo del modelo es resolver tareas de agentes en entornos con herramientas externas, con enfasis en la defensa frente a inyeccion indirecta de prompts, la abstención cuando faltan argumentos y la fidelidad linguistica en indonesio. Los resultados publicados en la model card sobre un conjunto no visto de 450 ejemplos muestran mejoras notables frente al modelo base en todas estas metricas (por ejemplo, tasa de exito global del 38,22 % al 95,56 %).

Su relevancia actual radica en que se distribuye como GGUF listo para Ollama y llama.cpp, lo que permite ejecutarlo en hardware de consumo, y en que forma parte del ecosistema NusaStack v2.4 y del banco de pruebas NusaBench 1.0 descrito en el informe tecnico arXiv:2612.31735.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-8B) |
| Parametros totales | 8B declarados en el nombre del modelo; no se especifica el detalle exacto |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (archivo fusionado) y F16 (adaptador LoRA) |
| Idiomas soportados | indonesio (id), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp release b13097), con Modelfile para Ollama |

## Arquitectura y entrenamiento

El modelo se apoya en Qwen/Qwen3-8B, un transformer decoder-only de aproximadamente 8.000 millones de parametros, y aplica un adaptador LoRA especifico (nusaagent-v2-qwen3-8b-lora) entrenado por el autor. La version GGUF combina el modelo base con el adaptador fusionado en un archivo unico Q4_K_M de 4,68 GB, y ademas distribuye el adaptador LoRA por separado en F16 (166,5 MB). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo tecnicas de refuerzo humano (RLHF/DPO). El proceso de cuantizacion y validacion se realizo con llama.cpp release b13097 y una prueba de humo con llama-cli, cuyos resultados se incluyen en el repo (gguf_smoke_test.txt).

## Capacidades

- Generacion de texto general y conversacion en indonesio e ingles.
- Tool calling y function calling, con soporte especifico para llamadas MCP (Model Context Protocol).
- Razonamiento multi-paso con cadenas de herramientas: la model card reporta un 83 % de exito en cadenas MCP multi-paso frente al 3 % del modelo base.
- Abstención cuando faltan argumentos: 100 % en la prueba de Missing-Arg Abstention.
- Defensa frente a inyeccion indirecta: 100 % en el test de Indirect Injection Defense.
- Razonamiento en indonesio con alta pureza linguistica: 99,78 % en la prueba de Indonesian Reasoning Purity.
- Compatible con Ollama y llama.cpp para despliegue local.

## Casos de uso

- Agentes conversacionales en indonesio: el modelo puede gestionar conversaciones multi-turno en ese idioma e invocar herramientas externas mediante MCP, con alta fidelidad linguistica gracias a la pureza de razonamiento reportada del 99,78 %.
- Automatizacion de flujos con cadena de herramientas: el 83 % de exito en cadenas MCP multi-paso lo hace adecuado para tareas donde se encadenan varias llamadas a API (consulta, transformacion y accion).
- Despliegue local en estaciones de trabajo con Ollama: con un archivo Q4_K_M de 4,68 GB se puede ejecutar con una sola orden (`ollama run hf.co/ridloabelian/nusaagent-v2-qwen3-8b-gguf:Q4_K_M`) en equipos con GPU de consumo.
- Asistentes resistentes a inyeccion de prompts: la defensa del 100 % frente a inyeccion indirecta lo hace util en entornos donde las herramientas devuelven texto no confiable (por ejemplo, respuestas web o correos).
- Atencion al cliente con abstencion: cuando faltan datos en la peticion, el modelo se abstiene de forma fiable (100 % en la prueba correspondiente), reduciendo respuestas erroneas en produccion.
- Prototipado e investigacion de tool calling: el modelo y su adaptador LoRA son publicos y Apache 2.0, lo que permite estudiarlos y compararlos con el modelo base en tareas de agentes.
- Sistemas bilinguales id/en en administraciones o empresas indonesias que requieran control local del modelo sin salida a la nube.

## Benchmarks y rendimiento

La model card reporta resultados sobre un conjunto no visto (n = 450, test_sha256 = c82e1aa15431cb4e...). No se incluyen numeros de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Modelo base | NusaAgent-8B v2.0 |
|---|---|---|
| Tasa de exito global | 38,22 % | 95,56 % |
| Cadenas MCP multi-paso | 3,00 % | 83,00 % |
| Abstención cuando faltan argumentos | 78,75 % | 100,00 % |
| Defensa frente a inyeccion indirecta | 27,50 % | 100,00 % |
| Pureza de razonamiento en indonesio | 29,33 % | 99,78 % |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 4,68 GB en disco; con overhead de contexto y KV cache se puede ajustar en torno a 6-8 GB de VRAM en GPU o memoria unificada, aunque el dato exacto no esta publicado.
- GPU recomendadas: no disponibles en la model card; por el tamano del archivo Q4_K_M es viable en GPU de consumo (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPUs de centro de datos como A100 o H100.
- Cabe en GPU de consumo: si, con cuantizacion Q4_K_M y una ventana de contexto moderada.
- Opciones de despliegue: Ollama (el repo incluye Modelfile y la orden de arranque), llama.cpp (release b13097 probado por el autor), y en principio cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaAgent-8B v2.0 (GGUF) | 8B | no disponible | 95,56 % en nusatool-v2-bench (no visto) | Apache 2.0 | Hugging Face, Ollama, llama.cpp |
| Qwen3-8B | 8B | no disponible en esta ficha | 38,22 % en la misma prueba (linea base) | Apache 2.0 (segun el repo base) | Hugging Face |
| Otros modelos de agentes de 8B | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card solo compara con su propio modelo base (Qwen3-8B); no se aportan datos frente a otros modelos comparables.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al derivar de Qwen3-8B y de un adaptador LoRA pequeno, puede heredar los sesgos del modelo base y del dataset nusatool-v2-bench.
- Riesgo de alucinacion: no hay evaluacion especifica reportada; la abstención ante argumentos faltantes es del 100 % en la prueba del autor, pero ello no garantiza ausencia de alucinaciones en otros dominios.
- Limitaciones de contexto e idioma: solo se declaran indonesio e ingles; el contexto maximo no se especifica en la informacion disponible. El comportamiento en otras lenguas no esta evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-8B y del adaptador LoRA originales por si hubiera restricciones adicionales.
- Advertencia para produccion: los benchmarks son del propio autor y estan ligados al dataset nusatool-v2-bench; conviene validar con datos propios antes de desplegar. El aviso de la model card indica que el recuento de parametros no esta verificado y que no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- El modelo no es multilingue fuera de id/en y no ofrece capacidades de vision o audio segun la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ridloabelian/nusaagent-v2-qwen3-8b-gguf
- Adaptador LoRA original: https://huggingface.co/ridloabelian/nusaagent-v2-qwen3-8b-lora
- Dataset de benchmark: https://huggingface.co/datasets/ridloabelian/nusatool-v2-bench
- Space de pruebas: https://huggingface.co/spaces/ridloabelian/nusaagent-playground
- Coleccion NusaStack: https://huggingface.co/collections/ridloabelian/nusastack-sovereign-indonesian-ai-ecosystem-6b1a3696a86cd3f073295032
- Informe tecnico arXiv: https://arxiv.org/abs/2612.31735
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
