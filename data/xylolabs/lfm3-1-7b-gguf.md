# Xylolabs/LFM3-1.7B-GGUF

## Resumen

LFM3-1.7B-GGUF es la colección de cuantizaciones en formato GGUF del modelo base LiquidAI/LFM3-1.7B, publicada por Xylolabs. Se trata de un modelo de lenguaje conversacional de 1.728.801.600 parámetros (aproximadamente 1,7 mil millones) desarrollado originalmente por Liquid AI y distribuido aquí en versiones optimizadas para inferencia local mediante llama.cpp, desde BF16 hasta IQ1_S. El problema que resuelve es el de permitir ejecutar un modelo de la familia LFM3 en hardware de consumo y entornos con memoria limitada, ofreciendo distintos compromisos entre tamaño en disco y fidelidad respecto al original en BF16.

La relevancia actual de esta ficha radica en que Xylolabs no se limita a publicar los ficheros, sino que acompaña cada cuantización con métricas de fidelidad medibles (KL divergence y top-1 agreement frente a BF16 sobre WikiText-2, chat y texto reservado), lo que permite elegir el nivel de compresión con criterio cuantitativo en lugar de a ciegas. La colección incluye además una matriz de calibración (imatrix.gguf) y un conjunto de variantes MIX e IQ, con advertencias explícitas para los niveles por debajo de 4,5 bits por peso.

El modelo base pertenece a la familia LFM3 de Liquid AI y la licencia aplicada es LFM Open 1.0 (lfm1.0), una licencia "other" que conviene revisar antes de un uso comercial. El repositorio ocupa 13,5 GB en total y acumula 2.980 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3 de Liquid AI; la model card de la cuantizacion no detalla la arquitectura) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 4096`) |
| Tipos de cuantizacion | BF16, Q8_0, MIX-Q6_K, MIX-Q5_K_M, MIX-Q4_K_M, MIX-IQ4_XS, MIX-Q3_K_M, MIX-Q2_K, IQ1_S, IQ2_S, IQ3_XXS, más imatrix |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (LFM Open 1.0, licencia "other") |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card de esta cuantizacion no describe la arquitectura interna del modelo base LiquidAI/LFM3-1.7B: no se detallan el tipo de transformer, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO. Lo unico verificable a partir de la informacion proporcionada es el recuento de parametros (1.728.801.600) y que se trata de un modelo conversacional (tag `conversational`) pensado para generacion de texto.

La innovacion tecnica documentada en este repositorio no esta en el modelo sino en el proceso de cuantizacion. Xylolabs emplea variantes "MIX" que combinan tipos de cuantizacion por capa, calibradas con una imatrix propia (`imatrix.gguf`, 3.658.144 bytes), y publica para cada fichero el número de bits por peso (bpw), la divergencia KL media y por split, y el top-1 agreement frente a BF16. Segun la model card, los niveles iguales o superiores a 4,5 bits por peso retienen todos los items correctos en BF16 y superan la comparacion con el Q4_K_M estandar de llama.cpp, mientras que los niveles inferiores se marcan como "for memory-limited use". El control con el Q4_K_M estandar de llama.cpp reporta un KL medio de 0,118317, frente a 0,055928 del MIX-Q4_K_M de Xylolabs.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag `conversational` del repositorio.
- Inferencia local en CPU y con offload a GPU mediante llama.cpp (se requiere la build b12531 o superior con soporte LFM3).
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere su uso detras de APIs compatibles.
- Ejecucion en entornos con memoria muy limitada gracias a las variantes de 1 a 3 bits por peso.
- No se documentan en la informacion disponible capacidades de tool calling, razonamiento multi-paso, vision, audio ni modo thinking.
- No se detallan capacidades multilingues concretas.

## Casos de uso

- Prototipado local en portatiles: con el fichero MIX-Q4_K_M (1.092.391.392 bytes) el modelo cabe en equipos con poca RAM y permite iterar sobre prompts conversacionales sin depender de la nube.
- Despliegue en dispositivos de borde con memoria restringida: las variantes IQ2_S (628.611.616 bytes) e IQ1_S (487.085.600 bytes) permiten ejecutar el modelo en entornos donde un Q4 no caberia, aceptando la perdida de fidelidad documentada.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye CSV de precision por tamano y graficas de KL y top-1, utiles para investigar el impacto de la compresion en modelos pequenos.
- Servicio de chat ligero autohospedado: usando llama.cpp con offload parcial a GPU se puede montar un endpoint conversacional de bajo coste para tareas de clasificacion o respuesta breve.
- Filtrado y preprocesado de texto a gran escala: un modelo de 1,7B cuantizado a Q8_0 (1.846.237.920 bytes) ofrece un equilibrio razonable entre calidad y velocidad para tareas de etiquetado.
- Base para fine-tuning o experimentacion: el fichero BF16 (3.466.625.568 bytes) sirve como referencia de fidelidad maxima para comparar resultados de las demas variantes.

## Benchmarks y rendimiento

Los datos publicados no son benchmarks de tareas estandar (MMLU, HumanEval, GSM8K), sino metricas de fidelidad de la cuantizacion frente a BF16. Se reproducen a continuacion.

| Quant | Bytes | bpw | Mean KL | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 |
|---|---|---|---|---|---|---|
| BF16 | 3.466.625.568 | 16,0418 | 0,000000 | 0,000000 / 100,000% | 0,000000 / 99,980% | 0,000000 / 100,000% |
| Q8_0 | 1.846.237.920 | 8,5434 | 0,003382 | 0,003029 / 97,108% | 0,002407 / 97,843% | 0,004711 / 95,882% |
| MIX-Q6_K | 1.427.495.648 | 6,6064 | 0,011109 | 0,009675 / 94,706% | 0,008362 / 96,167% | 0,015291 / 93,471% |
| MIX-Q5_K_M | 1.258.660.320 | 5,8244 | 0,024086 | 0,024431 / 92,103% | 0,018961 / 94,206% | 0,028867 / 91,225% |
| MIX-Q4_K_M | 1.092.391.392 | 5,0555 | 0,055928 | 0,051033 / 88,951% | 0,047796 / 90,225% | 0,068954 / 86,206% |
| MIX-IQ4_XS | 999.981.792 | 4,6274 | 0,098494 | 0,088222 / 85,230% | 0,079256 / 87,882% | 0,128004 / 81,471% |
| MIX-Q3_K_M | 872.110.816 | 4,0363 | 0,204621 | 0,177787 / 79,775% | 0,153397 / 83,157% | 0,282679 / 72,863% |
| MIX-Q2_K | 651.256.800 | 3,0155 | 0,491281 | 0,460006 / 67,422% | 0,420535 / 71,843% | 0,593301 / 63,235% |

Control con el Q4_K_M estandar de llama.cpp: KL medio 0,118317; respuestas estrictas 2/6; respuestas clave 4/6; items BF16 conservados 4/4. En el conjunto de preguntas de evaluacion, el BF16 obtiene 3/6 respuestas estrictas y 4/6 respuestas clave. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para pesos: desde 487.085.600 bytes (IQ1_S) hasta 3.466.625.568 bytes (BF16); a ello hay que sumar memoria para el runtime y la KV cache, segun advierte la model card.
- GPU recomendadas: no se especifican modelos concretos; llama.cpp soporta offload a GPU, por lo que cualquier GPU compatible con la build b12531 o superior puede acelerar la inferencia.
- Cabe en GPU de consumo: si, dado que el fichero mas grande (BF16, 3,47 GB) cabe en tarjetas con 8 GB o mas; las variantes Q4 y menores caben en 4-6 GB.
- Opciones de despliegue: llama.cpp (build b12531 o superior con soporte LFM3); el ejemplo oficial es `llama-cli -m LFM3-1.7B-MIX-Q4_K_M.gguf -c 4096 -p "Explain how a heat pump works." -n 128`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-GGUF (esta ficha) | 1.728.801.600 | no disponible | lfm1.0 | GGUF | Cuantizaciones MIX e IQ con metricas KL publicadas |
| LiquidAI/LFM3-1.7B | 1.728.801.600 | no disponible | lfm1.0 | safetensors | Modelo base original del que deriva esta cuantizacion |
| Q4_K_M estandar de llama.cpp | 1.728.801.600 | no disponible | lfm1.0 | GGUF | Control de referencia: KL medio 0,118317 frente a 0,055928 del MIX-Q4_K_M |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Las variantes por debajo de 4,5 bits por peso (MIX-Q3_K_M, MIX-Q2_K, IQ1_S, IQ2_S, IQ3_XXS) estan marcadas por el autor como "for memory-limited use", con perdida sustancial de fidelidad (KL medio de 0,20 a 0,49).
- Riesgo de alucinacion inherente a un modelo de 1,7B; no se documentan evaluaciones de veracidad.
- No se detallan sesgos conocidos ni composicion del dataset de entrenamiento en la informacion disponible.
- Idiomas soportados no especificados; el rendimiento fuera del ingles no esta documentado.
- La licencia lfm1.0 (LFM Open 1.0) es de tipo "other": deben revisarse sus terminos antes de cualquier uso comercial.
- El modelo requiere llama.cpp b12531 o superior; versiones anteriores no soportan LFM3.
- La model card original aparece truncada ("License and noti"), por lo que pueden faltar avisos legales o tecnicos adicionales.
- No se documentan capacidades de tool calling, agentes ni vision, por lo que no deben asumirse en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/LFM3-1.7B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Revision upstream usada: https://huggingface.co/LiquidAI/LFM3-1.7B/tree/f382538cba9c99c6706a608e91c567c7b530b751
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper referenciado en tags: arxiv:2612.00514
