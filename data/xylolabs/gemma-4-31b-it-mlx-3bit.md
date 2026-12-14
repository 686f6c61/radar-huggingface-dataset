# Xylolabs/gemma-4-31B-it-MLX-3bit

## Resumen

Xylolabs/gemma-4-31B-it-MLX-3bit es una cuantizacion de 3 bits (3,84 bits por peso) del modelo google/gemma-4-31B-it, convertida al formato MLX para su ejecucion en Apple Silicon mediante la libreria mlx-lm. La desarrolla Xylolabs, un tercero independiente de Google, y su objetivo es permitir la inferencia del modelo Gemma 4 de 31B en equipos con memoria unificada limitada (a partir de 24 GB), donde las versiones de 4, 6 y 8 bits no caben. El repositorio ocupa 14,8 GB e incluye unicamente los pesos de texto: la torre de vision del modelo original se ha omitido en esta conversion.

El modelo base, Gemma 4, es una familia multimodal de Google DeepMind disponible en cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B), con arquitecturas densas y MoE, ventana de contexto de hasta 256K tokens, soporte de mas de 140 idiomas y modos de razonamiento configurables. La variante de 31B es densa y forma parte de los modelos de tamano medio orientados a estaciones de trabajo y GPUs de consumo.

La relevancia de esta ficha concreta esta en el compromiso que asume: segun la model card, mantiene una puntuacion de 7/7 en su comprobacion de respuestas y reduce a la mitad la divergencia KL de plantilla de chat frente al 3-bit estandar de mlx-lm (0,215754 frente a 0,436248), a costa de una caida notable en la coincidencia top-1 con BF16 (84,779 %). Es, por tanto, una opcion para entornos con memoria muy ajustada, no para produccion con requisitos de fidelidad alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Gemma 4; la familia incluye variantes densas y MoE) |
| Parametros totales | no disponible (el recuento del repositorio no esta verificado; no debe inferirse del tamano de los pesos) |
| Parametros activos | no aplica (variante densa) |
| Longitud de contexto | 32K tokens segun la tabla de hardware de la model card para este fichero de 3 bits (el modelo base soporta hasta 256K) |
| Tipos de cuantizacion | 3 bits, 3,84 bits por peso, con OBS y reconstruccion por bloques |
| Idiomas soportados | no disponible en esta ficha; el modelo base declara mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx-lm 0.32.2) |

## Arquitectura y entrenamiento

Esta publicacion no entrena ningun modelo: es una conversion y cuantizacion de los pesos de google/gemma-4-31B-it (revision @842da3794eaa) al formato MLX. La cuantizacion se realizo con las tecnicas OBS (Optimal Brain Surgeon) y reconstruccion por bloques, segun se detalla en el fichero NOTICE del repositorio. Se han eliminado los pesos de la torre de vision, por lo que el resultado es un modelo exclusivamente de texto, pese a que el modelo base es multimodal (texto, imagen, video y, en otras variantes de la familia, audio).

El modelo base Gemma 4 incorpora, segun la documentacion de Google DeepMind, modos de razonamiento configurables, soporte nativo del rol system, function calling y una ventana de contexto de hasta 256K tokens en los modelos de tamano medio. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF o DPO empleadas por Google en esta ficha.

## Capacidades

- Generacion de texto y conversacion multi-turno, con soporte de plantilla de chat propia del modelo.
- Razonamiento con modos de pensamiento configurables (etiquetas think), heredado del modelo base.
- Generacion de codigo y capacidades agénticas, con soporte nativo de function calling en el modelo original.
- Soporte nativo del rol system para conversaciones estructuradas.
- Capacidades multilingues amplias en el modelo base (mas de 140 idiomas); no verificadas especificamente en esta cuantizacion.
- Sin vision: la torre de imagen ha sido omitida en esta conversion, por lo que no procesa imagenes ni video.
- Sin audio: el audio solo esta presente de forma nativa en las variantes E2B, E4B y 12B del modelo base.

## Casos de uso

- Inferencia local en Mac con 24 GB de memoria unificada: es el escenario objetivo declarado; permite ejecutar un modelo de 31B donde las cuantizaciones de 4 bits o superiores no caben, con contexto de 32K tokens.
- Prototipado y evaluacion de agentes en portatiles Apple Silicon: el soporte de function calling y del rol system del modelo base permite probar flujos agénticos sin acceso a GPUs dedicadas.
- Asistentes de codigo en local: generacion y explicacion de codigo en un equipo de sobremesa, aceptando la perdida de fidelidad frente a BF16 a cambio de confidencialidad y coste cero de API.
- Procesamiento por lotes de documentos de hasta 32K tokens: resumenes, extraccion de entidades y clasificacion de textos largos en maquinas con memoria limitada.
- Conversaciones multi-turno con contexto medio: la ventana de 32K permite mantener historiales extensos en tareas de soporte o analisis, aunque con menor calidad que las variantes de 4 bits o superiores.
- Experimentacion con cuantizacion extrema: util para investigadores que comparan el impacto de OBS y reconstruccion por bloques frente al 3-bit estandar de mlx-lm en terminos de KL y top-1.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en NVIDIA H200 con mlx-lm frente a BF16 sobre WikiText-2, chat y texto reservado:

| Cuantizacion | Tamano | KL plantilla de chat | Top-1 | Respuestas |
|---|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 32,617 GB | 0,003032 | 98,360 % | 7/7 |
| Xylolabs MLX 6-bit | 24,943 GB | 0,007726 | 97,676 % | 7/7 |
| Xylolabs MLX 4-bit | 17,974 GB | 0,061549 | 92,135 % | 7/7 |
| Xylolabs MLX 3-bit (esta ficha) | 14,726 GB | 0,215754 | 84,779 % | 7/7 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) para esta cuantizacion concreta. La comparacion con el 3-bit estandar de mlx-lm se limita a la divergencia KL de plantilla de chat (0,215754 frente a 0,436248).

## Requisitos de hardware

- VRAM o memoria unificada estimada: el fichero pesa 14,726 GB; se recomienda un minimo de 24 GB de memoria unificada para dejar margen a la cache KV y al contexto.
- Apple Silicon: Mac con 24 GB de memoria unificada para esta variante de 3 bits con contexto de 32K; Mac Studio M5 Max de 32 nucleos GPU y 36 GB para la variante de 4 bits con 73K de contexto; 48 GB para la de 6 bits con 96K; 64-512 GB para la de 8 bits con 128K-256K.
- GPU dedicadas: no es el destino de esta conversion, que requiere MLX; para CUDA habria que recurrir a otras cuantizaciones del modelo base.
- Cabe en GPU de consumo solo a traves de Apple Silicon; no se ha validado en GPUs NVIDIA o AMD consumer con este formato.
- Despliegue: mlx-lm 0.32.2 (comandos mlx_lm.generate y mlx_lm.chat); no compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin conversion adicional.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs gemma-4-31B-it MLX 3-bit | no disponible (base 31B) | 32K | MLX safetensors | Apache 2.0 | Top-1 84,779 % frente a BF16; 14,7 GB |
| Xylolabs gemma-4-31B-it MLX 4-bit | no disponible (base 31B) | 73K | MLX safetensors | Apache 2.0 | Top-1 92,135 %; 18,0 GB |
| Xylolabs gemma-4-31B-it MLX 8-bit | no disponible (base 31B) | 128K-256K | MLX safetensors | Apache 2.0 | Top-1 98,360 %; 32,6 GB |
| google/gemma-4-31B-it (BF16) | 31B (segun nombre del modelo base) | hasta 256K | safetensors | Apache 2.0 | Referencia de fidelidad; multimodal completa |

La comparacion con modelos de otros fabricantes del mismo tamano no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de fidelidad significativa: la coincidencia top-1 con BF16 cae al 84,779 %, frente al 92,135 % de la variante de 4 bits; la divergencia KL de plantilla de chat es 3,5 veces mayor que en 4 bits.
- Sin vision: la torre de imagen ha sido eliminada, por lo que no puede procesar imagenes ni video aunque el modelo base sea multimodal.
- Contexto reducido a 32K en esta configuracion, frente a los 256K del modelo base.
- La comprobacion de calidad publicada se basa en solo 7 items, una muestra demasiado pequena para conclusiones robustas en produccion.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones especificas de sesgo ni de tasas de alucinacion para esta cuantizacion; los sesgos del modelo base se heredan y pueden amplificarse con la cuantizacion.
- Idiomas: aunque el modelo base cubre mas de 140 idiomas, no hay evaluacion del impacto de la cuantizacion de 3 bits en idiomas distintos del ingles.
- Licencia Apache 2.0, que permite uso comercial, pero conviene revisar el NOTICE y los terminos del modelo base de Google antes de desplegar.
- Dependencia de una version concreta de mlx-lm (0.32.2); cambios de version pueden alterar el comportamiento de la plantilla de chat.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano real a partir del peso de los ficheros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Variante 4 bits: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-8bit
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
