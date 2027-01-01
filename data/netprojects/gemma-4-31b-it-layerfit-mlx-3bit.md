# netprojects/gemma-4-31B-it-LayerFit-MLX-3bit

## Resumen

netprojects/gemma-4-31B-it-LayerFit-MLX-3bit es una cuantizacion en 3 bits del modelo google/gemma-4-31B-it, un transformer denso de 31.000 millones de parametros de Google con entrada de texto e imagen. La conversion la firma NetProjects (Paris Michalas) y esta orientada exclusivamente a Apple Silicon: usa la libreria MLX y el runtime mlx-vlm, de modo que solo se ejecuta en Macs con chip de la serie M.

La aportacion tecnica principal es LayerFit, un metodo de cuantizacion mixta por capas: en lugar de asignar el mismo numero de bits a todas las capas, mide cuanto se degrada cada bloque (atencion, MLP, embeddings) al bajar precision y reparte el presupuesto de bits donde mas ayuda. El resultado ocupa 14,6 GB en disco (13,4 GB de pesos de lenguaje) frente a los 19,5 GB de una cuantizacion 3 bits uniforme de Unsloth, y conserva un 88,8% de coincidencia top-1 con el modelo en bf16.

Es relevante ahora porque permite ejecutar un modelo multimodal de 31B en un Mac de 24 GB de memoria unificada, un umbral al que las cuantizaciones uniformes de 4 bits no llegan con holgura. El precio es una perdida medible de fidelidad frente al bf16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto e imagen), segun el modelo base google/gemma-4-31B-it |
| Parametros totales | 31B (modelo base); recuento no verificado en esta build |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3 bits mixta por capas (LayerFit); existen variantes 4, 3, 2,5 bits y TCQ |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors en formato MLX; tamano del repo 14,6 GB |

## Arquitectura y entrenamiento

La build deriva de google/gemma-4-31B-it, un transformer denso multimodal que acepta texto e imagen como entrada (pipeline image-text-to-text) y expone modo de razonamiento con etiquetas think, cuyas caracteristicas detalladas remite el autor a la model card original de Google. No se publican en esta ficha el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

La innovacion propia es LayerFit: un proceso de busqueda por capa que evalua el dano de cuantizar cada sub-bloque (atencion, expertos/MLP de cada capa, embeddings) y optimiza la asignacion de bits bajo un presupuesto fijo de tamano. El autor publica la receta exacta en `layerfit-recipe.json`. En la comparativa del autor, LayerFit 3 bits (13,4 GB de pesos de lenguaje) obtiene 88,8% de top-1 frente a 84,9% de un 3 bits uniforme del mismo tamano, y un KL de 0,2640 frente a 0,4465, medido en un harness propio con plantilla de chat y thinking desactivado. En el conjunto retenido (ultrachat test_sft y GSM8K items 20-69), LayerFit 3 bits alcanza 88,7% de top-1, KL 0,1433 y 47/50 en GSM8K, mientras que la cuantizacion de Unsloth llega a 91,5% / 0,0801 / 47/50 pero con 19,5 GB. La torre de vision y los embeddings se mantienen en bf16, lo que explica que la descarga supere el tamano de los pesos de lenguaje. El modelo se valido con mlx-vlm 0.7.11 en un MacBook Pro M5 Max.

## Capacidades

- Generacion de texto conversacional y razonamiento, con modo de razonamiento (etiquetas think) heredado del modelo base.
- Entrada multimodal: acepta imagenes junto con texto mediante `--image` en `mlx_vlm.generate`.
- Generacion de codigo (Python y otros lenguajes) y resolucion de problemas matematicos; el autor reporta 47/50 en GSM8K con thinking desactivado.
- Capacidad multilingue: heredada del modelo base, aunque los idiomas concretos no estan listados en esta ficha.
- Servidor compatible con OpenAI mediante `mlx_vlm.server`, que facilita integraciones con frameworks de agentes y herramientas.
- Soporte de function calling y agentes: no documentado especificamente para esta build; a comprobar en la card del modelo base.

## Casos de uso

- Asistente conversacional local en un Mac de 24 GB: el modelo cabe en memoria unificada gracias a los 13,4 GB de pesos (14,6 GB en disco) y puede servir respuestas multiusuario mediante `mlx_vlm.server` con la API compatible con OpenAI.
- Preguntas y respuestas sobre imagenes en flujos de trabajo personales: capturas de pantalla, documentos escaneados o fotos; la torre de vision mantiene precision bf16, por lo que el coste de la cuantizacion recae sobre el lenguaje.
- Apoyo al desarrollo en entornos sin GPU dedicada: generacion y revision de codigo Python desde la CLI de mlx-vlm, util en portatiles con chip Apple M que no pueden alojar un 31B en 4 bits.
- Prototipado de agentes locales: el servidor OpenAI-compatible permite conectar el modelo a orquestadores de agentes sin salir del Mac, manteniendo los datos en local.
- Investigacion sobre cuantizacion: el repositorio incluye la receta LayerFit (`layerfit-recipe.json`) y metricas por conjunto, lo que permite reproducir o extender la asignacion de bits.
- Evaluacion comparativa de precision: los conjuntos retenidos (ultrachat test_sft y GSM8K 20-69) ofrecen una referencia publica para medir el impacto de cuantizaciones alternativas.
- Inferencia offline en campo: al no depender de servicios en la nube, encaja en escenarios con requisitos de privacidad o conectividad intermitente.

## Benchmarks y rendimiento

Resultados reportados por el autor en su harness (pesos de lenguaje frente a la conversion bf16 propia, thinking desactivado):

| Prueba (chat + GSM8K 20, 29 nov 2026) | Pesos texto | Top-1 vs bf16 | Error (KL) | GSM8K |
|---|---|---|---|---|
| LayerFit 3-bit (esta build) | 13,4 GB | 88,8% | 0,2640 | 20/20 |
| 3-bit estandar (mismo tamano) | 13,4 GB | 84,9% | 0,4465 | 20/20 |
| unsloth/gemma-4-31b-it-UD-MLX-3bit | 19,5 GB | 90,6% | 0,1851 | 20/20 |

| Conjunto retenido (chats nuevos + GSM8K 50) | Pesos texto | Top-1 vs bf16 | Error (KL) | GSM8K |
|---|---|---|---|---|
| LayerFit 3-bit (esta build) | 13,4 GB | 88,7% | 0,1433 | 47/50 |
| unsloth/gemma-4-31b-it-UD-MLX-3bit | 19,5 GB | 91,5% | 0,0801 | 47/50 |
| bf16 original (referencia) | — | 100% | 0 | 47/50 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni otros benchmarks estandar; el autor remite a la card de google/gemma-4-31B-it para las puntuaciones publicadas del modelo base.

## Requisitos de hardware

- Memoria: 24 GB de memoria unificada es el minimo sugerido para esta build de 14,6 GB en disco (la variante 4 bits pide 32 GB o 24 GB "justos").
- Plataforma: exclusivamente Apple Silicon con MLX; no hay pesos GGUF ni safetensors compatibles con CUDA.
- GPU recomendadas: chips Apple M de gama alta (el autor probo en MacBook Pro M5 Max); no aplica A100, H100 ni RTX 4090 por falta de soporte MLX.
- Consumidores: cabe en Macs de 24 GB o mas de memoria unificada; no cabe en configuraciones de 16 GB.
- Despliegue: `mlx-vlm` (CLI y servidor OpenAI-compatible); no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo reporta que se ejecuto correctamente con mlx-vlm 0.7.11.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pesos de lenguaje | Fidelidad (top-1 retenido) | Licencia | Plataforma |
|---|---|---|---|---|---|---|
| Esta build (LayerFit MLX 3-bit) | 31B base | No disponible | 13,4 GB | 88,7% | Apache-2.0 | Apple Silicon (MLX) |
| unsloth/gemma-4-31b-it-UD-MLX-3bit | 31B base | No disponible | 19,5 GB | 91,5% | Apache-2.0 (segun autor) | Apple Silicon (MLX) |
| netprojects LayerFit MLX 4-bit | 31B base | No disponible | No disponible (18,4 GB en disco) | No disponible | Apache-2.0 | Apple Silicon (MLX) |
| netprojects LayerFit TCQ 3-bit | 31B base | No disponible | 13,0 GB en disco | No disponible | Apache-2.0 | Apple Silicon (MLX, `--trust-remote-code`) |
| google/gemma-4-31B-it (bf16) | 31B | No disponible | Referencia | 100% | Apache-2.0 | Multitud de backends |

## Limitaciones y advertencias

- Perdida de fidelidad frente al bf16: 88,8% de top-1 en chat y KL 0,2640 en el conjunto de desarrollo, mayor que la cuantizacion 3 bits de Unsloth (90,6% / 0,1851) pese a ser mas pequena.
- Dependencia de Apple Silicon: no hay artefactos para CUDA ni para llama.cpp; el uso en servidores Linux con GPU queda descartado.
- Los benchmarks reportados proceden de un harness propio y de conjuntos pequenos (GSM8K 20/50 items); no hay evaluaciones independientes publicadas.
- La torre de vision se conserva en bf16, por lo que la descarga (14,6 GB) excede el tamano de los pesos de lenguaje; no se han publicado metricas de fidelidad multimodal especificas.
- Idiomas soportados no documentados en esta ficha; el rendimiento multilingue en las lenguas no cubiertas por el modelo base puede degradarse mas que en ingles y en los idiomas principales.
- Riesgo de alucinacion inherente a un 31B, agravado por la cuantizacion; se recomienda thinking activado cuando la precision importe.
- Requiere 24 GB de memoria unificada; en Macs de 16 GB no es viable.
- La licencia Apache-2.0 se declara como la del modelo base, pero conviene verificar en la card original de Google las condiciones vigentes para uso comercial, ya que las builds derivadas no son oficiales de Google.
- Build no afiliada a Google; NetProjects firma la conversion y LayerFit es marca registrada, lo que implica que el soporte y mantenimiento dependen del autor.
- Las variantes TCQ requieren `--trust-remote-code`, con el riesgo de seguridad que esto supone.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Variante LayerFit MLX 4-bit: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-4bit
- Variante LayerFit MLX 2.5-bit: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-2.5bit
- Variante LayerFit TCQ MLX 3-bit: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-3bit
- Comparativa Unsloth 3-bit: https://huggingface.co/unsloth/gemma-4-31b-it-UD-MLX-3bit
- Coleccion de builds LayerFit: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Autor: https://netprojects.com
