# Xylolabs/gemma-4-E2B-it-MLX-3bit

## Resumen
`Xylolabs/gemma-4-E2B-it-MLX-3bit` es una cuantizacion de 3 bits en formato MLX del modelo `google/gemma-4-E2B-it`, publicada por Xylolabs. El modelo base pertenece a la familia Gemma 4 de Google DeepMind, una familia multimodal (texto, imagen y audio en los tamanos E2B, E4B y 12B) con ventana de contexto de hasta 128K tokens en los modelos pequenos y 256K en los medianos. La variante E2B esta orientada a ejecucion local en portatiles y dispositivos moviles.

La relevancia de esta publicacion concreta es de eficiencia: reduce el peso del modelo a 2,017 GB (frente a 3,160 GB de la variante 4-bit y 4,918 GB de la 8-bit del mismo autor) mediante cuantizacion GPTQ con mapa de precision heterogeneo por grupo de capas, pensada para entornos con memoria muy limitada. El autor reporta metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16 en WikiText-2, chat en texto plano y prosa reservada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal del modelo base Gemma 4 E2B (detalle de capas no disponible en la informacion proporcionada) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado y no debe inferirse del tamano del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | 128K tokens en los modelos pequenos de la familia Gemma 4 (segun la model card del base); valor exacto para E2B no desglosado |
| Tipos de cuantizacion | 3-bit GPTQ/MLX con precisiones mixtas por grupo: 2, 3, 4, 6 y 8 bits afines; RMSNorm y layer_scalar en BF16 |
| Idiomas soportados | Mas de 140 idiomas en la familia Gemma 4 (segun la model card del base); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx`) |

## Arquitectura y entrenamiento
El modelo es una conversion cuantizada del checkpoint `google/gemma-4-E2B-it` (commit `4adf15748de9`), no un entrenamiento nuevo. La cuantizacion emplea GPTQ sobre MLX con un mapa de precision por grupo de capas: `embed_tokens` (con `lm_head` atado) a 6 bits afines con `group_size=128`; `embed_tokens_per_layer` a 2 bits con `group_size=64` (el autor reporta -48,9 % de MSE); las proyecciones `per_layer_model_projection`, `per_layer_input_gate` y `per_layer_projection` a 8 bits con `group_size=64`; las proyecciones de atencion `q, k, v, o` a 6 bits con `group_size=64`; `mlp.down_proj` a 4 bits con `group_size=128`; y `mlp.gate_proj` y `mlp.up_proj` a 3 bits con `group_size=128`. Los pesos de RMSNorm y `layer_scalar` se mantienen en BF16.

La model card menciona tecnicas de ajuste como L2-MSE clip y ALS para la asignacion de escalas. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si el modelo base uso RLHF o DPO; la model card del base solo indica que Gemma 4 se publica en variantes preentrenada e instruction-tuned y que todos los modelos estan disenados con modos de razonamiento configurables (etiquetas think).

## Capacidades
- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento con modos de pensamiento configurables en la familia Gemma 4 (etiquetas think), desactivables en inferencia (`enable_thinking=False` en las pruebas del autor).
- Capacidades multimodales del modelo base: texto e imagen en todos los modelos de la familia; audio nativo en E2B, E4B y 12B. La cuantizacion MLX cubre el modelo de lenguaje; el soporte multimodal efectivo en este paquete no esta documentado en la informacion disponible.
- Soporte multilingue en mas de 140 idiomas segun la model card del base.
- Soporte nativo de `system` role para conversaciones estructuradas.
- Function calling nativo y capacidades agenticas mejoradas segun la model card del base.
- Generacion de codigo y matematicas: la familia Gemma 4 declara mejoras en benchmarks de codigo, sin cifras concretas en la informacion proporcionada.

## Casos de uso
- Inferencia local en Apple Silicon con memoria unificada limitada: el paquete ocupa 2,017 GB en disco y se ejecuta con `mlx_lm.generate`, lo que permite cargar el modelo en equipos de 8 GB de RAM unificada donde la variante 4-bit (3,160 GB) o la 8-bit (4,918 GB) dejarian poco margen para el contexto KV.
- Asistentes conversacionales en dispositivo: con 128K tokens de contexto en el modelo base y soporte nativo de `system` role, el modelo puede mantener conversaciones largas con instrucciones persistentes de sistema en portatiles o moviles.
- Clasificacion y extraccion de informacion en lote sobre textos: las pruebas del autor en WikiText-2 y prosa reservada muestran un acuerdo top-1 del 73,08 % y 77,40 % frente a BF16, suficiente para tareas de etiquetado o resumen aproximado donde el coste de memoria prima sobre la fidelidad exacta.
- Prototipado de agentes con function calling: el modelo base declara soporte nativo de llamadas a funciones; util para validar flujos de agente en local antes de desplegar en un modelo mayor.
- Evaluacion comparativa de cuantizaciones: el autor publica un mapa de precision y metricas KL por conjunto de datos, lo que permite usar este paquete como referencia para medir el impacto de la cuantizacion 3-bit frente a 4-bit y 8-bit en una tarea concreta.
- Generacion de codigo asistida en editor local: el modelo base declara mejoras en benchmarks de codigo; con 2 GB de pesos es viable integrarlo en un flujo de autocompletado en un portatil sin GPU dedicada.
- Demos y pruebas de regresion de pipelines MLX: util para verificar compatibilidad de `mlx-lm` con pesos cuantizados de forma heterogenea antes de adoptar la tecnica en modelos propios.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente a la referencia BF16 (`bos=2`) en `mlx-lm`, con decodificacion greedy para las comprobaciones de respuesta:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Prosa reservada KL | Prosa reservada top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 2,017 | 0,489960 | 73,08 % | 0,423991 | 79,16 % | 0,451081 | 77,40 % | 6/7 |
| Xylolabs MLX 4-bit | 3,160 | 0,064860 | 89,93 % | 0,056787 | 92,69 % | 0,062832 | 91,54 % | 6/7 |
| Xylolabs MLX 8-bit | 4,918 | 0,008656 | 96,49 % | 0,010666 | 97,23 % | 0,007009 | 97,31 % | no disponible |

Conjuntos: WikiText-2 (80x512), chat en texto plano (38x512) y prosa reservada (40x512). La referencia BF16 obtiene 6/7 en el answer check. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada: 2,017 GB de pesos en disco; la memoria de inferencia anade el contexto KV y buffers de ejecucion, no cuantificados en la informacion disponible.
- Entorno objetivo: Apple Silicon con MLX (la libreria `mlx` y `mlx-lm` no ejecutan en GPU NVIDIA). GPU recomendadas del ecosistema NVIDIA no aplican a este paquete.
- Cabe en equipos consumer con memoria unificada desde 8 GB, siempre que el contexto se mantenga moderado; con contextos largos (hasta 128K en el modelo base) el KV cache puede dominar el consumo.
- Despliegue: `mlx_lm.generate --model Xylolabs/gemma-4-E2B-it-MLX-3bit --prompt "Hello"`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con estos pesos MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano de pesos | Cuantizacion | WikiText-2 top-1 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Xylolabs/gemma-4-E2B-it-MLX-3bit | 2,017 GB | 3-bit mixta (2-8 bits por grupo) | 73,08 % | Apache 2.0 | MLX, 450 descargas |
| Xylolabs/gemma-4-E2B-it-MLX-4bit | 3,160 GB | 4-bit | 89,93 % | Apache 2.0 | MLX |
| Xylolabs/gemma-4-E2B-it-MLX-8bit | 4,918 GB | 8-bit | 96,49 % | Apache 2.0 | MLX |
| google/gemma-4-E2B-it (BF16) | no disponible | BF16 | referencia (6/7 answer check) | Apache 2.0 | Hugging Face |

La comparativa relevante es interna a la familia de cuantizaciones del mismo autor: la 3-bit sacrifica aproximadamente 17 puntos de acuerdo top-1 en WikiText-2 frente a la 4-bit a cambio de un 36 % menos de peso, y unos 23 puntos frente a la 8-bit. Otras alternativas de modelos del mismo tamano no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias
- La cuantizacion 3-bit degrada de forma notable la fidelidad: KL de 0,49 en WikiText-2 frente a 0,065 en 4-bit y 0,0087 en 8-bit; el acuerdo top-1 baja al 73,08 %. No es adecuada para tareas que exijan precision alta en la distribucion de salida.
- El autor la etiqueta explicitamente como "below 4.5 bits per weight: for memory-limited use", es decir, como opcion de compromiso para entornos con memoria restringida.
- Riesgo de alucinacion incrementado respecto al modelo base por la perdida de precision; no hay evaluaciones de veracidad publicadas para esta variante.
- Solo ejecutable en el ecosistema MLX (Apple Silicon); no hay pesos GGUF ni safetensors estandar para vLLM, llama.cpp u otros motores.
- El soporte multimodal (imagen y audio) del modelo base no esta documentado para este paquete cuantizado; el mapa de precision listado solo cubre capas del modelo de lenguaje.
- El recuento de parametros no esta verificado y no debe inferirse del tamano del repositorio.
- Licencia Apache 2.0 declarada por el autor de la cuantizacion; la model card del base enlaza a la licencia de Gemma 4 en `ai.google.dev/gemma/docs/gemma_4_license`, por lo que conviene verificar los terminos aplicables antes de uso comercial.
- No hay datos publicados de sesgos, idiomas efectivamente cubiertos tras la cuantizacion ni latencia en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-8bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e2b-it-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de la tecnica de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
