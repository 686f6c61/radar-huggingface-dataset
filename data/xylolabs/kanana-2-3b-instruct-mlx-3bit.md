# Xylolabs/kanana-2-3b-instruct-MLX-3bit

## Resumen

kanana-2-3b-instruct-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo kakaocorp/kanana-2-3b-instruct, publicado por Xylolabs el 21 de diciembre de 2026. El modelo base es un SLM (Small Language Model) de 3.000 millones de parametros desarrollado por Kakao (Corea del Sur) como parte de la segunda generacion de su serie Kanana, disenada para ofrecer capacidades de lenguaje e instrucciones en un tamano compacto desplegable en hardware limitado.

Esta variante concreta reduce el peso del verificador a 1,59 GB en disco mediante cuantizacion de 3 bits para la libreria mlx-lm, pensada para Mac con Apple Silicon y entornos con memoria restringida. El modelo base fue preentrenado desde cero en clusters de TPU y ajustado con supervised fine-tuning y reinforcement learning, con una ventana de contexto nativa de 32.768 tokens.

Su relevancia ahora radica en que permite ejecutar un modelo instructivo de 3B en equipos Apple con memoria unificada de 8 GB o menos, a costa de una degradacion notable de precision frente a las cuantizaciones de 4, 6 y 8 bits del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion por ventana deslizante (SWA) hibrida 3:1 y YaRN en capas de atencion completa |
| Parametros totales | 3B (modelo base kanana-2-3b-instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | MLX 3-bit (esta variante); el autor publica tambien 4, 6 y 8 bits |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Kanana Open License (licencia de Kakao) |
| Formato de pesos | safetensors (MLX), cuantizacion de 3 bits |
| Tamano del repositorio | 1,59 GB |
| Libreria | mlx-lm |
| Modelo base | kakaocorp/kanana-2-3b-instruct (revision 6a5d788996) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base emplea un transformer con atencion hibrida: un layout 3:1 de capas de atencion por ventana deslizante (SWA) y capas de atencion completa. La ventana deslizante es de 1024 tokens, lo que reduce las lecturas de KV-cache por token y, segun la model card, rebaja el uso de KV-cache hasta un ~72,7% a 32K de contexto frente a un modelo solo de atencion completa. Las capas de atencion completa aplican YaRN para preservar el alcance de contexto largo, mientras que las capas SWA mantienen RoPE.

El preentrenamiento se realizo desde cero en clusters de TPU y el post-entrenamiento combino supervised fine-tuning y reinforcement learning. El tokenizador Kanana-2 mejora la eficiencia de tokenizacion en coreano en mas de un 30% respecto a la generacion anterior, segun el autor. Kakao declara que no se uso datos de usuarios de Kakao ni en preentrenamiento ni en post-entrenamiento. La cuantizacion a 3 bits la realiza Xylolabs con su pipeline tensix-bfp-gptq, y la evaluacion de fidelidad se midio contra el modelo base en BF16 sobre un H200.

## Capacidades

- Generacion de texto conversacional e instrucciones en un unico turno y multi-turno.
- Razonamiento y seguimiento de instrucciones mejorados mediante SFT y RL en el modelo base.
- Contexto largo nativo de hasta 32.768 tokens gracias a la atencion hibrida SWA/YaRN.
- Tokenizacion optimizada para coreano (mas de un 30% de mejora segun el autor).
- Ejecucion local en Apple Silicon mediante MLX (mlx-lm).
- Capacidades de tool calling, function calling y agentes: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think), vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales locales en Mac: el modelo corre con mlx_lm.generate en equipos Apple Silicon con memoria unificada reducida, gracias a un peso de 1,59 GB en 3 bits.
- Procesamiento de documentos largos en local: la ventana de 32.768 tokens permite resumir o extraer informacion de articulos, informes o contratos sin enviar datos a la nube.
- Prototipado rapido de chatbots en portatiles: instalacion en dos comandos (pip install mlx-lm y mlx_lm.generate) para validar prompts y flujos conversacionales antes de pasar a modelos mayores.
- Aplicaciones de escritorio para macOS con requisitos de privacidad: al ejecutarse en local sin conexion, es adecuado para entornos donde no se pueden usar APIs externas.
- Procesamiento de texto en coreano: el tokenizador Kanana-2 reduce el numero de tokens en coreano, lo que abarata tareas de clasificacion, extraccion y resumen en ese idioma.
- Evaluacion comparativa de cuantizaciones: util para medir el impacto de 3 bits frente a 4, 6 y 8 bits del mismo modelo usando las metricas KL y Top-1 publicadas por Xylolabs.
- Generacion de codigo en produccion y pipelines de CI/CD: no disponible como caso verificado en la informacion proporcionada; no se documentan capacidades de tool calling ni benchmarks de codigo.

## Benchmarks y rendimiento

La model card publica una tabla de fidelidad de la cuantizacion medida en una GPU NVIDIA H200 con el modelo en BF16 como referencia, sobre 80 fragmentos de WikiText-2, 35 de chat sintetico y 39 de prosa reservada, a 512 tokens:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 3,38 GB | 0,00296 | 0,00297 | 0,00296 | 0,00296 | 97,42% |
| MLX 6-bit | 2,58 GB | 0,00645 | 0,00659 | 0,00651 | 0,00652 | 95,89% |
| MLX 4-bit | 1,99 GB | 0,04280 | 0,05182 | 0,04911 | 0,04791 | 88,79% |
| **MLX 3-bit** | **1,59 GB** | **0,20069** | **0,22717** | **0,20392** | **0,21059** | **77,03%** |

El propio autor advierte de que la version de 3 bits esta pensada para entornos con memoria limitada: el Mean KL es practicamente 4,4 veces mayor que en 4 bits y la coincidencia Top-1 cae al 77,03%. No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 1,59 GB en peso de 3 bits; a eso hay que sumar el KV-cache y los buffers de ejecucion. La inferencia en formato MLX esta pensada para Apple Silicon.
- GPU recomendadas: Apple Silicon (series M1/M2/M3/M4) con mlx-lm; la evaluacion de fidelidad del autor se hizo en un NVIDIA H200 con el modelo BF16 de referencia, no con la version 3-bit.
- Equipos consumer: cabe con holgura en Mac con 8 GB de memoria unificada o mas, dado el tamano de 1,59 GB.
- Opciones de despliegue: mlx-lm (libreria oficial del ecosistema MLX). vLLM, llama.cpp, Ollama y TGI: no disponibles o no aplicables para pesos MLX segun la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Tamano | Rendimiento | Licencia |
|---|---|---|---|---|---|---|
| kanana-2-3b-instruct-MLX-3bit | 3B | 32.768 | MLX 3-bit | 1,59 GB | Mean KL 0,21059; Top-1 77,03% | Kanana Open License |
| kanana-2-3b-instruct-MLX-4bit (mismo autor) | 3B | 32.768 | MLX 4-bit | 1,99 GB | Mean KL 0,04791; Top-1 88,79% | Kanana Open License |
| kanana-2-3b-instruct-MLX-8bit (mismo autor) | 3B | 32.768 | MLX 8-bit | 3,38 GB | Mean KL 0,00296; Top-1 97,42% | Kanana Open License |
| kakaocorp/kanana-2-3b-instruct (BF16 original) | 3B | 32.768 | safetensors BF16 | no disponible | Referencia de las metricas KL | Kanana Open License |

No se dispone en la informacion proporcionada de comparativas con modelos de otras familias (por ejemplo, de 3B en formato GGUF para llama.cpp).

## Limitaciones y advertencias

- Perdida de precision significativa: la cuantizacion a 3 bits presenta un Mean KL de 0,21059 y una coincidencia Top-1 del 77,03%, frente al 88,79% del 4-bit y el 97,42% del 8-bit; el autor la destina explicitamente a configuraciones con memoria limitada.
- La cuantizacion es especifica para MLX, por lo que no es portable a vLLM, llama.cpp, Ollama o TGI sin reconversion.
- Licencia Kanana Open License: el uso debe cumplir las leyes aplicables y las Guidelines for Responsible AI de Kakao, y esa obligacion se transmite a cualquiera que reciba los archivos; conviene revisar los terminos completos antes de un uso comercial.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; el modelo es de 3B parametros, lo que condiciona su fiabilidad en tareas factuales o complejas.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles de forma explicita; la model card solo detalla la mejora en tokenizacion coreana, por lo que el rendimiento en otros idiomas no esta verificado.
- Sin datos publicados de benchmarks estandar ni de soporte de tool calling o agentes, lo que limita su evaluacion para flujos de produccion que dependan de esas capacidades.
- El recuento de parametros de la ficha de Hugging Face figura como no verificado; el dato de 3B procede del nombre y la model card del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-3bit
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Coleccion Kanana-2 SLM: https://huggingface.co/collections/kakaocorp/kanana-2-slm
- Blog tecnico de Kakao sobre Kanana-2 SLM: https://tech.kakao.com/posts/826
- Guia de ejecucion Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/kanana-2-3b-instruct-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-4bit
- Guidelines for Responsible AI de Kakao: https://www.kakaocorp.com/page/responsible/detail/guidelinesForResponsibleAI
