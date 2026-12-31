# Xylolabs/gemma-4-E2B-it-GGUF

## Resumen
Este repositorio contiene la version cuantizada en GGUF del modelo google/gemma-4-E2B-it, preparada por Xylolabs para su uso con llama.cpp. El modelo base pertenece a la familia Gemma 4 de Google y esta orientado a generacion de texto conversacional con soporte multimodal (vision y audio) mediante proyectores separados. Con 4.647.450.147 parametros de pesos completos y un contexto de 32K segun la documentacion de hardware del autor, el modelo busca ofrecer capacidades de razonamiento y conversacion en un tamano manejable para equipos de consumo.

La relevancia de esta cuantizacion concreta radica en la inclusividad de cuantizaciones y el trabajo de calibracion con imatrix: el autor proporciona archivos desde Q8_0 (4,949 GB) hasta IQ2_XXS (2,085 GB), con metricas de divergencia KL detalladas por cada cuantizacion, permitiendo elegir el compromiso adecuado entre calidad y consumo de VRAM. Ademas, las cuantizaciones Q8_0 y BF16 incluyen los proyectores multimodales, habilitando entrada de vision y audio con llama-mtmd-cli.

El modelo esta disponible bajo licencia Apache 2.0, lo que facilita su uso comercial, y soporta idiomas en y ko segun los metadatos del repositorio.

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base google/gemma-4-E2B-it; cuantizacion GGUF para llama.cpp) |
| Parametros totales | 4.647.450.147 (4,65B) |
| Parametros activos | No disponible |
| Longitud de contexto | 32K (segun la nota de hardware del autor: Q8_0 cabe en 8 GB con 32K de contexto); el ejemplo de llama-cli usa -c 8192 |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ4_NL, Q3_K_M, IQ3_S, IQ3_M, Q2_K, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS; proyectores multimodales en Q8_0 y BF16; imatrix propia (gemma-4-E2B-it.imatrix, 5,66 MB) |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
La arquitectura subyacente corresponde al modelo base google/gemma-4-E2B-it, del cual este repositorio es una cuantizacion. No se dispone de detalles publicados en la informacion proporcionada sobre el tipo de transformer, la composicion del dataset de entrenamiento, el numero de tokens o el uso de tecnicas de alineacion como RLHF o DPO. Los metadatos del Hub indican 4.647.450.147 parametros de pesos completos, lo que confirma el tamano de la red en precision completa.

La innovacion tecnica destacable de este repositorio reside en el proceso de cuantizacion: Xylolabs emplea una matriz de importancia (imatrix) propia de 5,66 MB para calibrar las cuantizaciones, y publica metricas de divergencia KL (con 6 decimales), Top-1 y scores rivales en BENCHMARKS.md y accuracy-by-size.csv. La model card indica que, en las cuantizaciones Q8_0 y BF16, se incluyen proyectores multimodales, habilitando entrada de vision y audio. La cuantizacion Q8_0 alcanza una KL de Wiki de 0,0042 y de Chat de 0,0024, mientras que las cuantizaciones por debajo de 4,5 bpw se marcan como destinadas a entornos de baja memoria. Las versiones IQ1_M e IQ1_S se retiraron el 30 de diciembre de 2026 por respuestas poco fiables.

## Capacidades
- Generacion de texto conversacional multi-turno con contexto de hasta 32K tokens (segun la nota de hardware del autor).
- Entrada multimodal de vision y audio mediante llama-mtmd-cli, disponible en las cuantizaciones con proyectores Q8_0 y BF16.
- Soporte de modo thinking: la model card indica que se puede pasar `--chat-template-kwargs '{"enable_thinking":false}'` para responder directamente, lo que implica que el modelo base tiene un modo de razonamiento con etiquetas think activado por defecto.
- Plantillas de chat compatibles con Jinja (`--jinja`), adecuadas para integracion con agentes de codigo.
- Idiomas: ingles y coreano segun los metadatos.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- Cuantizaciones optimizadas con imatrix propia para preservar calidad en rangos de 2 a 5 bits.

## Casos de uso
- Asistente conversacional local en equipos de consumo: el modelo cabe en una GPU de 8 GB con contexto de 32K usando Q8_0, lo que lo hace adecuado para aplicaciones de escritorio con privacidad de datos y sin dependencia de la nube.
- Integracion en agentes de codigo: la model card proporciona un prompt especifico para que agentes como Claude Code o similares lancen el modelo con llama.cpp y recuperen respuestas siguiendo la plantilla Jinja; el soporte de tool calling y plantilla Jinja lo hace compatible con flujos de codigo asistido.
- Procesamiento de imagenes y audio en local: con llama-mtmd-cli y las cuantizaciones con proyectores multimodales, se puede transcribir audio o describir imagenes sin enviar datos a servicios externos.
- Despliegue en entornos con VRAM limitada: la tabla de cuantizaciones permite elegir entre IQ4_XS (2,983 GB en disco, 1,719 GB en tarjeta) y IQ3_XXS (2,310 GB en disco, 1,047 GB en tarjeta) para sistemas con 4 GB de VRAM o menos, con diferentes compromisos de calidad medidos en KL.
- Aplicaciones en coreano e ingles: dado que el modelo soporta ambos idiomas, es util para atencion al cliente o generacion de contenido bilingue en esos mercados.
- Investigacion academica y prototipado: las metricas detalladas de KL y Top-1 por cuantizacion permiten a investigadores comparar calidad frente a coste de memoria con datos medidos, y la licencia Apache 2.0 facilita la redistribucion y el uso comercial.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo publica metricas de fidelidad de cuantizacion frente a BF16 (divergencia KL y Top-1). Los datos proporcionados son:

| Cuantizacion | Tamano | En tarjeta | Wiki KL | Chat KL | Held KL |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 4,949 GB | 3,007 GB | 0,0042 | 0,0024 | 0,0037 |
| Q6_K | 4,383 GB | 2,441 GB | 0,0064 | 0,0042 | 0,0058 |
| Q5_K_M | 3,354 GB | 2,091 GB | 0,0129 | 0,0106 | 0,0131 |
| Q4_K_M | 3,107 GB | 1,843 GB | 0,0256 | 0,0168 | 0,0207 |
| Q4_K_S | 3,044 GB | 1,780 GB | 0,0295 | 0,0195 | 0,0244 |
| IQ4_XS | 2,983 GB | 1,719 GB | 0,0337 | 0,0241 | 0,0291 |
| IQ4_NL | 2,698 GB | 1,783 GB | 0,0546 | 0,0389 | 0,0568 |
| Q3_K_M | 2,536 GB | 1,621 GB | 0,0649 | 0,0495 | 0,0681 |
| IQ3_S | 2,453 GB | 1,538 GB | 0,0810 | 0,0627 | 0,0870 |
| IQ3_M | 2,373 GB | 1,458 GB | 0,0994 | 0,0770 | 0,0991 |
| Q2_K | 2,325 GB | 1,411 GB | 0,1108 | 0,0863 | 0,1125 |
| IQ3_XXS | 2,310 GB | 1,047 GB | 0,3912 | 0,3171 | 0,3584 |
| IQ2_M | 2,216 GB | 0,953 GB | 0,5673 | 0,4762 | 0,5328 |
| IQ2_S | 2,164 GB | 0,900 GB | 0,6736 | 0,5978 | 0,6582 |
| IQ2_XS | 2,142 GB | 0,878 GB | 0,7193 | 0,6505 | 0,7091 |
| IQ2_XXS | 2,085 GB | 0,822 GB | 1,0286 | 0,8529 | 0,9245 |

Nota del autor: la calibracion comparte pasajes con el test de chat, por lo que conviene comparar las columnas Wiki y Held. Las cuantizaciones marcadas en la model card con asterisco (por debajo de 4,5 bpw) estan orientadas a entornos de baja memoria. IQ3_XXS, IQ2_M y siguientes muestran degradaciones significativas (KL superiores a 0,3).

## Requisitos de hardware
- VRAM estimada: segun la model card, Q8_0 cabe en una GPU de 8 GB con contexto de 32K. Para las demas cuantizaciones, el autor publica el peso en tarjeta con `-ngl 99` sin contexto: Q6_K 2,441 GB, Q4_K_M 1,843 GB, IQ3_XXS 1,047 GB y IQ2_XXS 0,822 GB.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; el criterio del autor es la capacidad de VRAM (8 GB para Q8_0 con 32K). Cualquier GPU con al menos 8 GB de VRAM es candidata para Q8_0, y GPUs de 4-6 GB pueden usar cuantizaciones Q4 y Q3.
- GPU de consumo: si cabe en GPU de consumo; el autor indica explicitamente que Q8_0 cabe en 8 GB, por lo que tarjetas como RTX 3060/4060 de 8 GB o superiores son suficientes. Las cuantizaciones por debajo de 4,5 bpw permiten incluso tarjetas de 4 GB.
- Opciones de despliegue: llama.cpp (llama-cli y llama-mtmd-cli para multimodal), con soporte de descarga directa via `-hf Xylolabs/gemma-4-E2B-it-GGUF:Q4_K_M`; tambien compatible con endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No se dispone de datos de modelos comparables en la informacion proporcionada. El unico punto de comparacion directo es el modelo base google/gemma-4-E2B-it en precision completa (BF16), frente al cual se miden las divergencias KL de la tabla anterior: las cuantizaciones Q8_0 y Q6_K mantienen KL por debajo de 0,007, mientras que por debajo de IQ3_XXS la divergencia supera 0,3.

| Modelo | Parametros | Contexto | Fidelidad vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-it-GGUF (Q8_0) | 4,65B | 32K | Wiki KL 0,0042 | Apache 2.0 | GGUF en HF |
| Xylolabs/gemma-4-E2B-it-GGUF (Q4_K_M) | 4,65B | 32K | Wiki KL 0,0256 | Apache 2.0 | GGUF en HF |
| google/gemma-4-E2B-it (BF16) | 4,65B | No disponible | Referencia | No disponible en la info | HF |

## Limitaciones y advertencias
- Riesgo de alucinacion: inherente a los modelos de lenguaje generativos; no se han publicado tasas concretas en la informacion disponible.
- Sesgos: no se documentan sesgos conocidos en la model card proporcionada.
- Idiomas: solo se listan en y ko; el rendimiento en castellano u otros idiomas no esta documentado y podria ser inferior.
- Cuantizacion: las cuantizaciones por debajo de 4,5 bpw (Q4_K_S, IQ4_XS, IQ4_NL, Q3, Q2, IQ2 y IQ3_XXS) degradan la calidad de forma medible; IQ3_XXS y las IQ2 presentan KL elevadas y no son recomendables para tareas que requieran fidelidad.
- Las versiones IQ1_M e IQ1_S fueron retiradas por respuestas poco fiables; no deben usarse.
- Repositorio actualizado frecuentemente: la model card recomienda volver a descargar tras los cambios del 27, 29 y 30 de diciembre de 2026, ya que los archivos se reemplazaron por versiones mas cercanas al BF16.
- Contexto: aunque el autor menciona 32K, el ejemplo rapido usa 8192; conviene verificar el limite real de contexto del modelo base.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base google/gemma-4-E2B-it tiene su propia licencia que debe verificarse antes de produccion.
- Multimodalidad: solo disponible en cuantizaciones con proyectores Q8_0 y BF16; las demas cuantizaciones no incluyen vision ni audio.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e2b-it-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/gemma-4-E2B-it-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/gemma-4-E2B-it-GGUF/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/gemma-4-E2B-it-GGUF/blob/main/LICENSE
