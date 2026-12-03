# Xylolabs/gemma-4-12B-it-MLX-8bit

## Resumen

Gemma 4 12B IT es un modelo de lenguaje multimodal desarrollado por Google DeepMind, perteneciente a la familia Gemma 4 de pesos abiertos. Esta ficha concreta corresponde a la cuantización MLX de 8 bits publicada por Xylolabs, derivada del modelo original `google/gemma-4-12B-it`. El modelo base integra de forma nativa comprensión de texto, imagen, vídeo y audio mediante una arquitectura unificada sin codificadores separados (encoder-free), lo que simplifica el despliegue en dispositivos locales.

La versión de Xylolabs está pensada para su uso con `mlx-lm` en hardware Apple Silicon. Para reducir tamaño y facilitar la inferencia en equipos de consumo, se han omitido las torres de visión y audio, de modo que esta variante concreta es solo de texto. Los pesos están cuantizados a 8 bits, con un tamaño de repositorio de 12,7 GB y 11.907.350.272 parámetros.

El interés de esta publicación radica en ofrecer una alternativa de inferencia local eficiente en Mac con una degradación de calidad medida y documentada frente a los pesos BF16 originales. El modelo base destaca por su ventana de contexto de hasta 256K tokens, su soporte multilingüe en más de 140 idiomas y sus modos de razonamiento configurables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal unificada (encoder-free) del modelo base; esta variante MLX conserva solo el stack de texto |
| Parametros totales | 11.907.350.272 |
| Parametros activos | no disponible (el modelo base 12B es denso; la familia incluye variantes MoE, pero no esta ficha) |
| Longitud de contexto | 32K tokens segun la guia de hardware de Xylolabs (el modelo base soporta hasta 256K) |
| Tipos de cuantizacion | 8 bits (esta publicacion); existe tambien una version MLX 4-bit y pesos GGUF del mismo autor |
| Idiomas soportados | no disponibles en la ficha de Xylolabs; el modelo base declara mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`), cuantizacion 8-bit |
| Tamano del repositorio | 12,7 GB |
| Modelo base | google/gemma-4-12B-it |
| Libreria de inferencia | mlx-lm 0.32.2 |
| Modalidades en esta variante | solo texto (torres de vision y audio omitidas) |

## Arquitectura y entrenamiento

El modelo base Gemma 4 12B IT emplea una arquitectura transformer multimodal unificada en la que las entradas de texto, imagen, video y audio se procesan sin codificadores independientes, integrando la informacion multimodal directamente en el modelo. La familia Gemma 4 combina variantes densas y de mezcla de expertos (MoE); el modelo 12B es una variante densa de aproximadamente 12.000 millones de parametros. El modelo base incorpora modos de pensamiento (thinking) configurables y soporte de ratios de aspecto y resoluciones variables en imagen.

Esta publicacion de Xylolabs no entrena el modelo: convierte los pesos originales a formato MLX y los cuantiza a 8 bits. Segun la model card, se han eliminado las torres de vision y audio para dejar unicamente los pesos de texto. El proceso de cuantizacion se evalua con `mlx-lm` comparando frente a los pesos MLX BF16 del modelo, midiendo divergencia KL y acuerdo top-1 sobre WikiText-2 en texto sin plantilla de chat y sobre un conjunto held-out. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno en esta variante MLX (solo texto).
- Razonamiento con modos de pensamiento configurables, heredado del modelo base.
- Generacion de codigo y tareas de matematicas, segun la descripcion de la familia Gemma 4.
- Capacidades multilingues del modelo base (mas de 140 idiomas), aunque la ficha de la cuantizacion no las detalla.
- En el modelo base: comprension de imagen, video y audio de forma nativa; no disponible en esta variante al omitirse las torres correspondientes.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidad de contexto extendido del modelo base (hasta 256K tokens); la guia de hardware de esta cuantizacion indica 32K.

## Casos de uso

- Asistente de texto local en Mac: gracias a sus 12,7 GB y a la integracion con `mlx-lm`, se puede ejecutar un asistente conversacional en un Mac mini M4 con 24 GB de memoria unificada sin depender de la nube.
- Procesamiento de documentos largos: con la ventana de 32K tokens indicada para esta cuantizacion, es adecuado para resumir y extraer informacion de informes, contratos o articulos extensos en local.
- Generacion y revision de codigo: el modelo base esta orientado a tareas de codigo y razonamiento; en esta variante de texto puede integrarse en editores o scripts de desarrollo que corran sobre Apple Silicon.
- Prototipado e investigacion: la cuantizacion 8-bit con una divergencia KL baja frente a BF16 (0,261 en WikiText-2) permite experimentar con un modelo cercano al original en equipos de sobremesa.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en local, los datos no salen del dispositivo, lo que encaja en escenarios con datos sensibles.
- Educacion y demostraciones: su tamano contenido y la disponibilidad de variantes 4-bit y GGUF facilitan su uso en talleres y cursos sobre modelos abiertos.
- Evaluacion comparativa de cuantizaciones: util para estudiar el impacto de la cuantizacion 8-bit frente a 4-bit en tareas de generacion de texto, con metricas publicadas por el autor.

## Benchmarks y rendimiento

La model card de Xylolabs publica metricas de fidelidad de la cuantizacion frente a los pesos MLX BF16 del modelo base, medidas con `mlx-lm` sobre WikiText-2 en texto sin plantilla de chat y sobre un conjunto held-out:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 12,652 GB | 0,261352 | 83,902% | 0,211011 | 88,284% | 7/7 |
| MLX 4-bit | 6,896 GB | 1,004519 | 64,735% | 0,677568 | 73,902% | 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible para esta cuantizacion.

## Requisitos de hardware

- VRAM/memoria unificada: 12,7 GB para los pesos 8-bit; se recomienda al menos 24 GB de memoria unificada en Apple Silicon para dejar margen al contexto y al runtime.
- Hardware recomendado segun el autor: Mac mini M4 con 24 GB, Mac Studio M5 Max (36, 48, 64 o 128 GB) y Mac Studio M5 Ultra (96, 256 o 512 GB).
- Opcion de menor consumo: la variante MLX 4-bit (6,9 GB) cabe en un Mac mini M4 con 16 GB de memoria unificada.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables a esta cuantizacion, que esta pensada para MLX en Apple Silicon; para otras plataformas el autor remite a los pesos GGUF.
- Opciones de despliegue: `mlx-lm` 0.32.2 mediante `mlx_lm.generate` y `mlx_lm.chat`; los pesos GGUF permiten alternativas como llama.cpp u Ollama, aunque no se detallan en esta ficha.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-it-MLX-8bit | 11,9B | 32K (segun guia) | MLX 8-bit, 12,7 GB | Apache 2.0 | Solo texto; optimizado para Apple Silicon |
| Xylolabs/gemma-4-12B-it-MLX-4bit | no disponible | 32K (segun guia) | MLX 4-bit, 6,9 GB | Apache 2.0 | Mayor compresion, KL mas alta (1,0045 en WikiText-2) |
| google/gemma-4-12B-it | no disponible | hasta 256K | BF16 original | Apache 2.0 | Modelo base multimodal completo (texto, imagen, video, audio) |
| Xylolabs/gemma-4-12B-it-GGUF | no disponible | no disponible | GGUF | Apache 2.0 | Alternativa para ecosistema llama.cpp |

## Limitaciones y advertencias

- Esta variante omite las torres de vision y audio: no puede procesar imagenes, video ni audio, a diferencia del modelo base.
- La ventana de contexto indicada para esta cuantizacion es de 32K tokens, muy inferior a los 256K del modelo base.
- La cuantizacion introduce degradacion: la KL de 0,261 y el acuerdo top-1 del 83,9% en WikiText-2 implican divergencias frente a BF16, que pueden acentuarse en tareas de razonamiento o codigo.
- El autor advierte que, al tratarse de un modelo ajustado por instrucciones evaluado sobre texto sin plantilla de chat, la KL es alta y las puntuaciones con plantilla de chat seguiran esa tendencia.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es un riesgo inherente a los modelos generativos.
- Sesgos: no documentados en la informacion proporcionada.
- Idiomas: la ficha de la cuantizacion no detalla los idiomas soportados; las capacidades multilingues del modelo base no estan verificadas en esta variante.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el aviso `NOTICE` del repositorio por la conversion y cuantizacion realizadas por Xylolabs.
- Dependencia de `mlx-lm` 0.32.2: versiones distintas pueden presentar incompatibilidades.
- Popularidad muy baja (40 descargas, 0 likes en el momento de la consulta): menor validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Cuantizacion MLX 4-bit: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-4bit
- Pesos GGUF: https://huggingface.co/Xylolabs/gemma-4-12B-it-GGUF
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
