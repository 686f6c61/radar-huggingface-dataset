# Xylolabs/Llama-3.1-8B-Instruct-MLX-3bit

## Resumen

Llama-3.1-8B-Instruct-MLX-3bit es una cuantizacion de 3 bits del modelo meta-llama/Llama-3.1-8B-Instruct, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion en hardware Apple Silicon. El modelo base es un transformer autoregresivo de 8.000 millones de parametros desarrollado por Meta, con atencion de consulta agrupada (GQA), ventana de contexto de 128.000 tokens y entrenamiento sobre mas de 15 billones de tokens con ajuste supervisado y RLHF. Esta version concreta aplica cuantizacion OBS/GPTQ con group_size=64 sobre los pesos originales en BF16.

La relevancia de esta ficha radica en que ofrece un punto de entrada de bajo consumo de memoria para ejecutar un modelo de la familia Llama 3.1 en portatiles y equipos de sobremesa con chip de Apple. El repositorio ocupa 4,2 GB y el autor reporta 4,20 bits efectivos por peso, lo que lo situa por debajo del umbral de 4,5 bits que el propio autor marca como "uso limitado por memoria". Frente a la variante de 4 bits del mismo autor (4,643 GB), la version de 3 bits reduce el peso pero degrada la fidelidad respecto a la referencia BF16.

La ficha describe tanto las caracteristicas heredadas del modelo base de Meta como los datos de cuantizacion publicados por Xylolabs, incluyendo la tabla de fidelidad frente a la referencia. No se dispone de informacion sobre el proceso de calibracion mas alla de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo con Grouped-Query Attention (GQA), derivado de Llama 3.1 |
| Parametros totales | 8B (modelo base); recuento no verificado |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (modelo base) |
| Tipos de cuantizacion | 3 bits efectivos (4,20 bits/peso); mezcla por modulo: embed_tokens y lm_head en 8 bits afino (g64), v_proj en 6 bits afino (g64), q/k/o_proj y gate/up/down_proj en 3 bits afino (g64), norms en float16 |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes (modelo base) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (MLX) |
| Tamano del repositorio | 4,2 GB |
| Metodo de cuantizacion | OBS/GPTQ, group_size=64 |
| Libreria | mlx-lm |
| Fecha de publicacion | 2026-12-05 |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only autoregresivo de Meta con 8.000 millones de parametros, atencion de consulta agrupada (GQA) para mejorar la escalabilidad en inferencia y una ventana de contexto de 128.000 tokens. Segun la model card upstream, el preentrenamiento se realizo sobre una mezcla nueva de datos publicos en linea con mas de 15 billones de tokens, con fecha de corte de conocimiento en diciembre de 2023. La version Instruct se alinea mediante ajuste supervisado (SFT) y aprendizaje por refuerzo con retroalimentacion humana (RLHF).

Sobre esta base, Xylolabs aplica una cuantizacion post-entrenamiento con el metodo OBS/GPTQ y group_size=64, partiendo del checkpoint `0e9e39f249a1` en BF16. La estrategia no es uniforme: las capas mas sensibles (embeddings y cabeza de salida) se mantienen en 8 bits, las proyecciones de valor de atencion en 6 bits y el resto de proyecciones lineales en 3 bits, mientras que las normalizaciones permanecen en float16. El resultado son 4,20 bits efectivos por peso y un peso total de 4,221 GB. No se documenta en la informacion disponible el dataset de calibracion ni el numero de muestras empleadas.

## Capacidades

- Generacion de texto conversacional y de proposito general, heredada del modelo Instruct de Meta.
- Razonamiento y respuesta a instrucciones en formato de chat multi-turno.
- Generacion de codigo y texto tecnico, dado que el modelo base se entreno con datos multilingues de texto y codigo.
- Capacidades multilingues en ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes.
- Soporte de contexto largo de hasta 128.000 tokens en el modelo base (la fidelidad efectiva en esta cuantizacion de 3 bits no esta documentada).
- Compatibilidad con el ecosistema mlx-lm para generacion local en Apple Silicon.
- No se documenta soporte especifico de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Asistente conversacional local en portatiles Apple Silicon: el modelo puede ejecutarse con mlx-lm en equipos con memoria unificada limitada gracias a sus 4,2 GB de pesos, gestionando conversaciones multi-turno en local sin conexion.
- Prototipado rapido de aplicaciones de chat: util para validar prompts, flujos de conversacion y formatos de respuesta en un Mac antes de migrar a una version de mayor precision o a infraestructura de servidor.
- Generacion de texto y resumenes en espanol: el modelo base soporta espanol, por lo que puede emplearse para resumir documentos o redactar borradores en este idioma, asumiendo la perdida de fidelidad de la cuantizacion.
- Educacion e investigacion sobre cuantizacion: sirve como caso practico para estudiar el impacto de la cuantizacion de 3 bits frente a 4 y 8 bits usando la tabla de fidelidad publicada por el autor.
- Procesamiento de documentos largos en local: la ventana de 128.000 tokens del modelo base permite ingerir documentos extensos, aunque la calidad en contextos largos con cuantizacion agresiva debe validarse empiricamente.
- Desarrollo de asistentes de codigo en entornos sin GPU dedicada: el modelo puede generar y explicar fragmentos de codigo en un Mac, integrable en editores o scripts mediante la API de mlx-lm.
- Evaluacion comparativa de variantes cuantizadas: util para equipos que necesiten decidir entre las versiones de 3, 4, 6 y 8 bits del mismo autor segun su presupuesto de memoria.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de fidelidad de la cuantizacion frente a la referencia BF16 de meta-llama/Llama-3.1-8B-Instruct, medidas con `bos=128000` y `step=256`.

| Variante | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8,532 | 0,000373 | 99,15 | 0,000483 | 98,59 | 6/7 |
| Xylolabs MLX 6-bit | 6,525 | 0,002071 | 98,00 | 0,002190 | 97,57 | 6/7 |
| Xylolabs MLX 4-bit | 4,643 | 0,049026 | 88,53 | 0,046646 | 89,28 | 6/7 |
| Xylolabs MLX 3-bit | 4,221 | 0,098257 | 86,02 | 0,103999 | 84,87 | 5/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) para esta variante cuantizada en la informacion disponible. Los datos de la tabla miden fidelidad respecto a la referencia, no capacidad absoluta del modelo.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 4,2 GB solo para los pesos; con overhead de ejecucion y cache KV conviene reservar entre 5 y 8 GB, cifra orientativa no publicada por el autor.
- Hardware objetivo: chips de Apple Silicon (series M1, M2, M3, M4 y superiores) con memoria unificada suficiente; el formato MLX esta disenado para este ecosistema.
- Cabe en equipos consumer Apple con 8 GB de memoria unificada o mas, aunque con margen ajustado; 16 GB ofrece holgura para contextos moderados.
- No es un formato ejecutable en GPU NVIDIA o AMD mediante CUDA/ROCm sin conversion previa a otro formato (por ejemplo GGUF para llama.cpp).
- Opciones de despliegue: mlx-lm (libreria oficial del ecosistema MLX); ejemplo de uso con `mlx_lm.generate`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano de pesos | Licencia | Notas |
|---|---|---:|---:|---|---|
| Xylolabs Llama-3.1-8B-Instruct-MLX-3bit | 8B | 128k | 4,221 GB | Llama 3.1 Community | 4,20 bits/peso, GPTQ g64, MLX |
| Xylolabs Llama-3.1-8B-Instruct-MLX-4bit | 8B | 128k | 4,643 GB | Llama 3.1 Community | Mayor fidelidad (6/7 answer check), MLX |
| meta-llama/Llama-3.1-8B-Instruct (BF16) | 8B | 128k | no disponible en la informacion | Llama 3.1 Community | Referencia de fidelidad; requiere mas memoria |
| Xylolabs Llama-3.1-8B-Instruct-MLX-8bit | 8B | 128k | 8,532 GB | Llama 3.1 Community | Practicamente sin perdida (99,15% top-1 en WikiText-2) |

No se dispone de datos para comparar con cuantizaciones de otros autores o con modelos de distinta familia en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 3 bits degrada la fidelidad de forma notable: KL de 0,098257 en WikiText-2 y 86,02% de coincidencia top-1 frente a la referencia BF16, ademas de 5/7 en la comprobacion de respuestas frente a 6/7 de las variantes de 4, 6 y 8 bits.
- El propio autor etiqueta esta variante como "para uso limitado por memoria", recomendando la version de 4 bits cuando la memoria lo permita.
- Riesgo de alucinacion y de degradacion en tareas de razonamiento o codigo por la perdida de precision en las proyecciones lineales.
- La fidelidad en contextos largos (hasta 128.000 tokens) no esta documentada para esta cuantizacion; la perdida de precision puede acentuarse con secuencias extensas.
- El modelo base esta entrenado principalmente en ocho idiomas; el rendimiento en otros idiomas no esta garantizado.
- Licencia Llama 3.1 Community: permite uso comercial con condiciones, pero incluye la politica de uso aceptable (USE_POLICY.md) y obligaciones de atribucion ("Built with Llama"); debe revisarse antes de desplegar en produccion.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente portable a servidores con GPU NVIDIA.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento explicito en esta variante.
- Repositorio con 309 descargas y 0 likes en el momento de la consulta; conviene validar empiricamente el comportamiento antes de adoptarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-3bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Variante de 4 bits del mismo autor: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-4bit
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- Repositorio de recetas de Llama: https://github.com/meta-llama/llama-recipes
- Repositorio de Llama 3: https://github.com/meta-llama/llama3
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
