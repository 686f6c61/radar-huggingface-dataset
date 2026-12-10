# Xylolabs/MiniCPM5-2B-GGUF

## Resumen

MiniCPM5-2B-GGUF es la cuantizacion en formato GGUF del modelo openbmb/MiniCPM5-2B, realizada por Xylolabs. El modelo base es un transformer denso de aproximadamente 2.500 millones de parametros (2.516.756.480 exactos), desarrollado por OpenBMB, y esta pensado para tareas conversacionales y de generacion de texto en entornos con recursos limitados. Esta version GGUF permite ejecutar el modelo en CPU y GPU de consumo mediante llama.cpp, con un abanico de cuantizaciones que va desde BF16 hasta IQ1_S.

La relevancia de esta publicacion radica en la disponibilidad de pesos cuantizados con un proceso de calibracion propio (matriz de importancia o imatrix) y una validacion de precision documentada frente a BF16 sobre WikiText-2, conversacion y texto reservado. Segun la model card, las cuantizaciones de 4,5 bits por peso o superiores deben retener todos los items correctos en BF16, con un KL medio de como maximo 1,5 veces el del Q4_K_M estandar de llama.cpp.

El repositorio ocupa 33,2 GB e incluye 22 archivos GGUF mas un fichero de calibracion. La licencia es Apache 2.0, lo que facilita su uso comercial. El modelo base esta referenciado con la revision `42433e90dad95123ab87729fd7011e7110629556`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base MiniCPM5-2B); detalles de atencion no disponibles |
| Parametros totales | 2.516.756.480 (aprox. 2,5 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (segun el ejemplo de ejecucion con `-c 32768`) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, IQ4_NL, Q4_K_S, Q4_0, IQ4_XS, Q3_K_L, Q3_K_M, IQ3_M, IQ3_S, Q3_K_S, IQ3_XXS, Q2_K, IQ2_XS, IQ2_S, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-2B es un transformer denso de aproximadamente 2,5 mil millones de parametros. La informacion proporcionada no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifican innovaciones de atencion (atencion lineal, decodificacion especulativa u otras) en la documentacion disponible.

La aportacion tecnica de esta publicacion es el proceso de cuantizacion. Xylolabs genera los ficheros con una matriz de importancia (`imatrix.gguf`, 6,3 MB) calculada sobre datos de calibracion, y valida cada cuantizacion comparandola con BF16 mediante divergencia KL y tasa de acierto top-1 en tres particiones (WikiText-2, chat y texto reservado). El criterio de aceptacion para cuantizaciones de 4,5 bpw o superiores exige conservar todos los items correctos en BF16, un KL medio no superior a 1,5 veces el del Q4_K_M estandar y perder como maximo un item adicional frente a este. Por debajo de 4,5 bpw se exige al menos un 80 % de retencion a 3 bits o mas y un 60 % por debajo de 3 bits.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun la etiqueta `conversational` del repositorio.
- Razonamiento y respuesta a preguntas en formato chat (la validacion incluye una particion especifica de chat).
- Compatibilidad con endpoints (`endpoints_compatible`), lo que sugiere integracion con APIs de inferencia tipo OpenAI.
- Ejecucion local en CPU y GPU mediante llama.cpp (requiere b12847 o superior).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio, tool calling o modo de razonamiento explicito: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar dialogos multi-turno con hasta 32.768 tokens de contexto, adecuado para desplegar un chatbot en una maquina sin GPU dedicada usando la cuantizacion Q4_K_M (1,56 GB).
- Prototipado en portatiles: con IQ3_M (1,22 GB) o Q2_K (1,04 GB) se puede ejecutar en equipos con poca RAM, util para pruebas de concepto y demos offline.
- Generacion de texto en el borde (edge computing): el tamano reducido de las cuantizaciones de 4 bits permite integrar el modelo en dispositivos con 2-4 GB de memoria disponible, como mini-PC o Raspberry Pi de gama alta.
- Procesamiento por lotes en CPU: al ser un modelo de 2,5 B, se pueden lanzar varios procesos de llama.cpp en paralelo en un servidor sin GPU para tareas de clasificacion o resumen de documentos.
- Fine-tuning ligero sobre la version BF16: el fichero BF16 (5,04 GB) sirve como punto de partida para ajuste fino con LoRA antes de volver a cuantizar.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas KL y top-1 por fichero, lo que permite a un equipo elegir el equilibrio precision/memoria adecuado para su caso concreto sin hacer pruebas propias.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). En su lugar incluye una tabla de fidelidad de cuantizacion frente a BF16. Los datos disponibles (parciales en la informacion proporcionada) son:

| Cuantizacion | Bytes | bpw | KL medio | Wiki KL | Wiki top-1 | Chat KL | Chat top-1 |
|---|---|---|---|---|---|---|---|
| BF16 | 5.039.005.120 | 16,0175 | 0,000000 | 0,000000 | 100,000 % | 0,000000 | 100,000 % |
| Q8_0 | 2.679.709.600 | 8,5180 | 0,001273 | 0,001249 | 98,172 % | 0,001076 | 98,596 % |
| Q6_K | 2.070.183.840 | 6,5805 | 0,004240 | 0,004035 | 96,304 % | 0,003635 | 97,399 % |
| Q5_K_M | 1.808.043.936 | 5,7472 | 0,010614 | 0,009797 | no disponible | no disponible | no disponible |

El resto de cuantizaciones (Q5_K_S, Q4_K_M, IQ4_NL, Q4_K_S, Q4_0, IQ4_XS, Q3_K_L, Q3_K_M, IQ3_M, IQ3_S, Q3_K_S, Q2_K) no tienen sus valores KL y top-1 reflejados en la informacion proporcionada. Las cuantizaciones IQ3_XXS, IQ2_XS, IQ2_S, IQ2_XXS, IQ1_M e IQ1_S aparecen marcadas como "pending" con bpw entre 2,199 y 3,379.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion (tamano de fichero): IQ1_S ~0,69 GB; IQ1_M ~0,73 GB; IQ2_XXS ~0,80 GB; IQ2_XS ~0,86 GB; IQ2_S ~0,92 GB; Q2_K ~1,04 GB; Q3_K_S ~1,19 GB; IQ3_S ~1,19 GB; IQ3_M ~1,22 GB; Q3_K_M ~1,29 GB; Q3_K_L ~1,38 GB; IQ4_XS ~1,43 GB; Q4_0 ~1,49 GB; Q4_K_S ~1,50 GB; IQ4_NL ~1,50 GB; Q4_K_M ~1,56 GB; Q5_K_S ~1,77 GB; Q5_K_M ~1,81 GB; Q6_K ~2,07 GB; Q8_0 ~2,68 GB; BF16 ~5,04 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para cuantizaciones de 4 bits (GTX 1650, RTX 3050, RTX 4060). Para BF16 se recomienda una GPU con 6 GB o mas (RTX 3060, RTX 4060 Ti).
- Cabe en GPU de consumo: si, en todas las cuantizaciones de 4 bits o inferiores con GPUs de 2 GB o mas; Q8_0 y BF16 requieren 3 GB y 6 GB respectivamente.
- Opciones de despliegue: llama.cpp (b12847 o superior), Ollama (importando el GGUF), llama-cpp-python y servidores compatibles con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada. El ejemplo oficial usa `-ngl 99` para descargar todas las capas en GPU y `--min-p 0` como parametro de muestreo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-2B-GGUF (este) | 2,5 B | 32.768 | Apache 2.0 | GGUF | Cuantizaciones validadas con KL frente a BF16 |
| Qwen2.5-1.5B-Instruct-GGUF | 1,5 B | 32.768 | Apache 2.0 | GGUF | Alternativa de menor tamano de Alibaba |
| Gemma-2-2B-it-GGUF | 2,6 B | 8.192 | Gemma Terms | GGUF | Contexto menor y licencia mas restrictiva |
| Phi-3-mini-4K-Instruct-GGUF | 3,8 B | 4.096 | MIT | GGUF | Mayor numero de parametros, contexto mas corto |

Los datos de rendimiento comparativo entre estos modelos no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que no es posible comparar su calidad frente a otros modelos de forma objetiva con los datos disponibles.
- El modelo base tiene solo 2,5 B de parametros, lo que limita su capacidad en tareas de razonamiento complejo, matematicas avanzadas y generacion de codigo extenso.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano; se recomienda validacion humana en produccion.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento adecuado fuera del ingles sin pruebas propias.
- Las cuantizaciones por debajo de 4,5 bpw (Q3, Q2, IQ3, IQ2, IQ1) estan marcadas por el autor como "for memory-limited use" y pierden precision de forma significativa; no se recomiendan para produccion.
- Las cuantizaciones IQ3_XXS, IQ2_XS, IQ2_S, IQ2_XXS, IQ1_M e IQ1_S figuran como "pending", es decir, su validacion de precision no esta completada.
- Requiere llama.cpp b12847 o superior; versiones anteriores pueden no cargar correctamente los ficheros.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar las condiciones del modelo base openbmb/MiniCPM5-2B por si anaden restricciones adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-2B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B/tree/42433e90dad95123ab87729fd7011e7110629556
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper referenciado (arXiv 2506.07900): https://arxiv.org/abs/2506.07900
- Paper referenciado (arXiv 2602.09003): https://arxiv.org/abs/2602.09003
