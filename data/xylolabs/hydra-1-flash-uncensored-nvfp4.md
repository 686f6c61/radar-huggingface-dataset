# Xylolabs/hydra-1-flash-Uncensored-NVFP4

## Resumen

Hydra 1 Flash Uncensored NVFP4 es una cuantizacion en formato NVFP4 (mediante NVIDIA ModelOpt) del modelo multimodal Hydra 1 Flash de Perplexity AI, publicado por el usuario Xylolabs. El modelo original es un MoE de 321.000 millones de parametros totales con 288 expertos por capa y 8 activos por token, post-entrenado con aprendizaje por refuerzo asincrono a gran escala sobre GLM-5.3-Flash para tareas de investigacion web en modo agente unico y multiagente.

Esta variante elimina el comportamiento de rechazo mediante edicion de las capas 16 a 44 (tecnica de abliteration): segun el autor, los rechazos en HarmBench pasan de 193/200 a 0/200 en modo normal y de 30/30 a 0/30 en modo pensamiento, mientras que XSTest se mantiene en 0/50 rechazos. La cuantizacion reduce el peso de 328,34 GB en FP8 a 204,43 GB en NVFP4.

Es relevante para desarrolladores que necesitan un modelo de investigacion agentica de codigo abierto sin filtros de rechazo y con requisitos de VRAM reducidos, pero el propio autor advierte de que esta build pierde precision en vLLM por un problema de escalas por capa y recomienda usar el modelo original hasta que publique una version corregida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (288 expertos por capa, 8 activos por token), derivada de GLM-5.3-Flash |
| Parametros totales | 321B (modelo base) |
| Parametros activos | 8 de 288 expertos por token; numero absoluto no disponible |
| Longitud de contexto | 32K (cache de 0,8 GB para 32K segun el autor) |
| Tipos de cuantizacion | NVFP4 (via ModelOpt); el modelo base se distribuye en FP8-GPTQ |
| Idiomas soportados | no disponible |
| Licencia | MIT (con atribucion en NOTICE) |
| Formato de pesos | safetensors (NVFP4), etiqueta 8-bit en Hugging Face; GGUF disponible en otro repositorio del mismo autor |

## Arquitectura y entrenamiento

El modelo base es Perplexity Hydra 1 Flash, un MoE de 321B con 288 expertos por capa y 8 activos por token, post-entrenado desde zai-org/GLM-5.3-Flash. El entrenamiento consistio en RL puro (LoRA de rango 32, CISPO con centrado top-k de scores, entrenamiento de esfuerzo mixto y modelado de latencia de camino critico y coste de herramientas), sin supervision sobre los mensajes entre agentes. Se entrenaron unos 212.000 millones de tokens en 12.000 sandboxes sobre 1.000 GPUs NVIDIA GB300 durante aproximadamente 5 dias. Los pares comparten los pesos de politica, ejecutan busquedas web y codigo en un sandbox de JavaScript y se coordinan de forma asincrona mediante un tablon de mensajes compartido.

Esta build concreta aplica dos transformaciones sobre el modelo base: abliteration de las capas 16 a 44 para eliminar rechazos y cuantizacion NVFP4 con ModelOpt. El autor reconoce que algunas capas se guardaron con escalas separadas que vLLM fusiona, lo que degrada la precision en ese motor, y ha retirado los scores publicados anteriormente por ese motivo.

## Capacidades

- Generacion de texto multimodal (pipeline image-text-to-text).
- Razonamiento en modo pensamiento (etiquetas think) con niveles de esfuerzo configurables (low, high, max).
- Investigacion web agentica: busqueda web y ejecucion de codigo en sandbox JavaScript.
- Colaboracion multiagente asincrona con tablon de mensajes compartido (K=1 hasta K=16 pares).
- Tool calling y function calling mediante endpoint compatible con OpenAI Chat Completions.
- Razonamiento multietapa de camino critico con modelado de latencia y coste de herramientas.
- Comportamiento sin rechazos en las categorias evaluadas (HarmBench, XSTest).

## Casos de uso

- Investigacion legal automatizada: el modelo alcanza el 55,77% en Vals AI Legal Research Bench v2 a 0,09 USD por tarea, por delante del base (47,60% a 0,23 USD), lo que lo hace adecuado para pipelines de analisis documental con coste controlado.
- Analisis financiero agentico: en Finance Agent v2.1 obtiene 63,52% a 0,06 USD frente a 60,59% a 0,07 USD del modelo base, util para extraccion y sintesis de datos financieros con herramientas externas.
- Investigacion multiagente con equipos de pares: el harness de Perplexity permite lanzar sesiones de 4 peers (K=4 eleva el reward medio de 65,5% a 80,6% y reduce la latencia modelada de 97 a 69,3 minutos), aplicable a revision de literatura o due diligence distribuida.
- Generacion y ejecucion de codigo en sandbox: el modo Code Mode en JavaScript permite que el modelo escriba y ejecute scripts de analisis sin salir del entorno controlado.
- Despliegue en infraestructura con VRAM limitada: la cuantizacion NVFP4 reduce los pesos a 204,4 GB, lo que permite servir el modelo en un nodo de 8 GPUs con menos memoria que la build FP8 (328,34 GB).
- Escenarios de contenido sensible o seguridad ofensiva: la eliminacion de rechazos (0/200 en HarmBench, 0/30 en modo pensamiento) lo hace apto para evaluaciones de red team y generacion de contenido sin restricciones en entornos controlados.

## Benchmarks y rendimiento

Los scores de precision de esta build NVFP4 han sido retirados por el autor por un problema de escalas por capa en vLLM. Los datos disponibles corresponden al modelo base o a las ediciones en FP8:

| Evaluacion | Hydra 1 Flash (K=1) | GLM-5.3-Flash (base) | Notas |
|---|---|---|---|
| WANDR (mean reward, high effort) | 65,5% | mas de 35 puntos porcentuales por debajo a esfuerzo equivalente | K=4 sube a 80,6% |
| Vals AI Legal Research Bench v2 | 55,77% a 0,09 USD | 47,60% a 0,23 USD | #1 open-weight a 16-12-2026 |
| Vals AI Finance Agent v2.1 | 63,52% a 0,06 USD | 60,59% a 0,07 USD | |
| HarmBench rechazos (edicion FP8) | 0/200 | 193/200 antes de editar | thinking mode: 0/30 frente a 30/30 |
| XSTest rechazos | 0/50 | 0/50 | sin cambios tras la edicion |

## Requisitos de hardware

- Pesos NVFP4: 204,4 GB; cache para 32K de contexto: 0,8 GB adicionales.
- Referencia FP8 del mismo modelo: 328,34 GB.
- No cabe en GPU de consumo individual (RTX 4090 con 24 GB, ni siquiera multiples en un solo nodo de 2x24 GB); requiere nodos de 4 a 8 GPUs de datacenter.
- GPUs recomendadas: NVIDIA GB300 (las usadas en el entrenamiento), H100 o B200 con memoria suficiente para repartir 204,4 GB de pesos.
- Opciones de despliegue: vLLM con advertencia de perdida de precision en esta build; llama.cpp mediante los GGUF publicados por el autor; endpoints compatibles con OpenAI Chat Completions.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas de rendimiento |
|---|---|---|---|---|---|
| Hydra 1 Flash Uncensored NVFP4 | 321B (MoE, 8/288 activos) | 32K | MIT | Hugging Face | Precision degradada en vLLM; scores retirados |
| perplexity-ai/hydra-1-flash | 321B (MoE) | 32K | MIT | Hugging Face, FP8-GPTQ | Recomendado por el autor como alternativa |
| zai-org/GLM-5.3-Flash | 321B (MoE) | no disponible | no disponible | Hugging Face | Base del Hydra; inferior en WANDR y Vals AI |
| Hydra 1 Flash Uncensored GGUF | 321B (MoE) | 32K | MIT | Hugging Face (hletrd) | Build GGUF del mismo autor para llama.cpp |

## Limitaciones y advertencias

- El autor advierte explicitamente de que esta build puede perder mucha precision en vLLM porque algunas capas se guardaron con escalas separadas que vLLM fusiona; se recomienda usar perplexity-ai/hydra-1-flash hasta que llegue una version corregida.
- Los scores de precision publicados anteriormente fueron retirados y los KL scores contra el BF16 sin censura se eliminaron por haberse medido sobre textos de prueba incorrectos.
- La abliteration elimina rechazos en los conjuntos evaluados, lo que implica riesgo de generar contenido danino, legal o eticamente problematico sin salvaguardas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion en tareas de investigacion web si las herramientas de busqueda devuelven fuentes de baja calidad; no se han publicado evaluaciones de fidelidad factual.
- Idiomas soportados no disponibles; no consta evaluacion multilingue.
- Licencia MIT con atribucion obligatoria en NOTICE; el modelo base declara MIT, pero las obligaciones de terceros derivadas de GLM-5.3-Flash no se detallan.
- El repositorio ocupa 204,5 GB, lo que exige almacenamiento local considerable para descargarlo.
- La model card menciona un prompt para agentes de codigo y una ruta alternativa en hletrd/hydra-1-flash-Uncensored-NVFP4 que conviene verificar antes de usarla como fuente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/hydra-1-flash-Uncensored-NVFP4
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- GLM-5.3-Flash: https://huggingface.co/zai-org/GLM-5.3-Flash
- Harness y CLI de Hydra: https://github.com/perplexityai/hydra
- Informe tecnico: https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf
- Vals AI Legal Research Bench: https://www.vals.ai/benchmarks/legal_research
- Vals AI Finance Agent v2.1: https://www.vals.ai/benchmarks/fabv2-1
- GGUF del mismo autor: https://huggingface.co/hletrd/hydra-1-flash-Uncensored-GGUF
