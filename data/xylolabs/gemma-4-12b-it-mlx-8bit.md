# Xylolabs/gemma-4-12B-it-MLX-8bit

## Resumen

`Xylolabs/gemma-4-12B-it-MLX-8bit` es una cuantizacion en 8 bits del modelo instructivo `google/gemma-4-12B-it` de Google DeepMind, convertida al formato MLX para su ejecucion con `mlx-lm` en hardware Apple Silicon. El repositorio incluye unicamente los pesos de texto: las torres de vision y audio del modelo original han sido omitidas, por lo que se trata de un modelo estrictamente de generacion de texto.

El modelo base pertenece a la familia Gemma 4, que combina arquitecturas densas y MoE, ventana de contexto de hasta 256K tokens en los modelos medianos y soporte multilingue en mas de 140 idiomas. La version 12B es multimodal nativa (texto, imagen, video y audio) y esta disenada para despliegue en GPU de consumo y estaciones de trabajo.

La relevancia de esta ficha radica en que ofrece una alternativa cuantizada (12,65 GB) para ejecutar un modelo de 12B en Macs con memoria unificada, manteniendo una divergencia KL de 0,261 frente a los pesos BF16 en WikiText-2 y una tasa de acierto de 7/7 en comprobaciones de respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida con atencion local de ventana deslizante intercalada con atencion global completa (ultima capa siempre global); familia Gemma 4 |
| Parametros totales | 12B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | no aplica (variante densa de 12B) |
| Longitud de contexto | Hasta 256K tokens en modelos medianos de la familia Gemma 4 (valor para 12B no confirmado de forma explicita en la informacion) |
| Tipos de cuantizacion | 8-bit (MLX); existe tambien una variante 4-bit del mismo autor |
| Idiomas soportados | Mas de 140 idiomas (segun la model card de Gemma 4); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), tamano del repo 12,7 GB; archivo principal 12,652 GB |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-12B-it` emplea una arquitectura transformer con atencion hibrida: intercala capas de atencion local con ventana deslizante y capas de atencion global completa, garantizando que la ultima capa sea siempre global. Este diseno reduce el coste de memoria y mejora la velocidad de procesamiento manteniendo el acceso a contexto largo. La familia Gemma 4 incluye variantes densas y MoE (26B A4B), y la version 12B es multimodal nativa con soporte de texto, imagen, video y audio sin encoders separados.

El modelo original es instructivo (`-it`), con soporte nativo del rol `system` y modos de razonamiento configurables (etiquetas think). No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La cuantizacion realizada por Xylolabs convierte los pesos a MLX y los comprime a 8 bits, omitiendo las torres de vision y audio.

## Capacidades

- Generacion de texto conversacional con plantilla de chat instructiva.
- Razonamiento con modos de pensamiento configurables (etiquetas think).
- Generacion de codigo y matematicas (mejoras destacadas en la familia Gemma 4).
- Soporte nativo de function calling y flujos agénticos multi-paso.
- Soporte del rol `system` para conversaciones estructuradas.
- Capacidades multilingues en mas de 140 idiomas.
- En el modelo base: comprension de imagen, video y audio; en esta cuantizacion MLX dichas capacidades no estan disponibles al haberse omitido las torres correspondientes.

## Casos de uso

- Asistente conversacional local en macOS: ejecucion con `mlx_lm.chat` en un Mac con memoria unificada suficiente, aprovechando la ventana de contexto larga para conversaciones multi-turno con historial extenso.
- Generacion de codigo en el editor: integracion via `mlx-lm` como backend local para autocompletado y explicacion de codigo, sin enviar datos a la nube.
- Agentes autonomos con function calling: el soporte nativo de tool calling y el rol `system` permiten construir agentes que invocan APIs y encadenan pasos de razonamiento.
- Procesamiento de documentos largos: con contexto de hasta 256K tokens, resumen y extraccion de informacion sobre contratos, informes o articulos extensos.
- Atencion al cliente automatizada: gestion de conversaciones multi-turno con instrucciones de sistema persistentes y respuesta multilingue.
- Prototipado de investigacion en MLX: evaluacion de tecnicas de cuantizacion y comparacion de divergencia KL frente a BF16 usando los datos publicados por el autor.
- Traduccion y generacion multilingue: cobertura de mas de 140 idiomas para tareas de redaccion y localizacion.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantizacion (comparacion con pesos MLX BF16 del modelo base en WikiText-2 sin plantilla de chat):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 12,652 GB | 0,261352 | 83,902% | 0,211011 | 88,284% | 7/7 |
| Xylolabs MLX 4-bit | 6,895771 GB | 1,004519 | 64,735% | 0,677568 | 73,902% | 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 12,7 GB para los pesos en 8 bits, mas overhead de contexto y KV cache; se recomienda al menos 16 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (MLX). No es ejecutable directamente en GPU NVIDIA sin conversion previa a otro formato.
- Cabe en Macs de gama alta con 16-32 GB de memoria unificada (M1 Pro/Max en adelante, M2/M3/M4).
- Despliegue: `mlx-lm==0.32.2` con `mlx_lm.generate` y `mlx_lm.chat`. No compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-it-MLX-8bit | 12B | Hasta 256K (familia) | MLX 8-bit, 12,7 GB | Apache 2.0 | Solo texto; requiere Apple Silicon |
| Xylolabs/gemma-4-12B-it-MLX-4bit | 12B | Hasta 256K (familia) | MLX 4-bit, 6,9 GB | Apache 2.0 | Menor huella, mayor divergencia KL (1,00) |
| google/gemma-4-12B-it | 12B | Hasta 256K (familia) | Pesos originales (multimodal) | Apache 2.0 | Incluye vision y audio; mayor requisito de memoria |

## Limitaciones y advertencias

- Solo texto: las torres de vision y audio han sido omitidas, por lo que no puede procesar imagenes, video ni audio.
- Exclusivo para MLX: no se puede cargar en vLLM, llama.cpp, Ollama ni TGI sin reconversion.
- Divergencia de cuantizacion: KL de 0,261 en WikiText-2 frente a BF16; el autor advierte que el modelo instructivo produce KL alto en texto sin plantilla de chat.
- Riesgo de alucinacion inherente a modelos de 12B; no se han publicado evaluaciones de seguridad o sesgos especificas.
- Lista concreta de idiomas no disponible; el soporte de 140 idiomas proviene de la model card de la familia.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos de la licencia de Gemma 4 enlazada por Google.
- El recuento de parametros no esta verificado; no inferir VRAM a partir del mismo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
