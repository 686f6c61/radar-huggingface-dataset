# Xylolabs/Hy-MT3-1.8B-MLX-8bit

## Resumen

Hy-MT3-1.8B-MLX-8bit es una cuantizacion en 8 bits del modelo de traduccion tencent/Hy-MT3-1.8B, publicada por Xylolabs y empaquetada en formato MLX para su uso con la libreria `mlx-lm` en hardware Apple Silicon. El modelo original, desarrollado por Tencent, es un transformer denso de 1.791 millones de parametros especializado en traduccion automatica multilingue con soporte declarado para 102 idiomas. Esta version concreta no entrena nada nuevo: convierte los pesos BF16 originales a 8 bits y los adapta al framework MLX, reduciendo el peso del repositorio a 1,9 GB.

La relevancia de esta ficha radica en que permite ejecutar un modelo de traduccion de cobertura linguistica amplia en un Mac sin GPU dedicada, con una ventana de contexto declarada de 256K tokens y una perdida de calidad medida frente al BF16 original muy contenida (KL de 0,000859 en WikiText-2 y chrF++ medio de 41,64 en 1.200 segmentos de WMT24++). Es, por tanto, una opcion practica para traduccion local, procesamiento por lotes y despliegues en el borde donde no se quiere enviar texto a un servicio en la nube.

El modelo base pertenece a la familia Hunyuan (arquitectura `hunyuan_v1_dense` segun los tags de Hugging Face) y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial. La cuantizacion mantiene esa misma licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Hunyuan, tag `hunyuan_v1_dense`) |
| Parametros totales | 1.791.080.448 (1,8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits (esta publicacion); el ecosistema Xylolabs menciona tambien una variante de 4 bits |
| Idiomas soportados | 102 idiomas, entre ellos zh, en, es, fr, de, it, pt, ru, ja, ko, ar, hi, entre otros |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx-lm`), cuantizado a 8 bits |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 1,8B parametros orientado a traduccion. Los tags de Hugging Face lo clasifican como `hunyuan_v1_dense`, lo que lo situa en la familia Hunyuan de Tencent. Esta publicacion de Xylolabs es exclusivamente una conversion de formato y una cuantizacion: toma los pesos BF16 de `tencent/Hy-MT3-1.8B`, los cuantiza a 8 bits y los empaqueta para `mlx-lm` version 0.32.2. No hay informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo original.

La innovacion tecnica relevante de esta ficha es el proceso de cuantizacion y su evaluacion. Xylolabs reporta metricas de divergencia KL frente al modelo BF16 en tres conjuntos (WikiText-2, chat y texto reservado), acompanadas de precision top-1, y una evaluacion de calidad de traduccion mediante chrF++ sobre 1.200 segmentos de WMT24++ en seis direcciones (en-zh, zh-en, en-ko, ko-en, en-ja, ja-en). El resultado es una cuantizacion que preserva el 98,2-99,0% de la precision top-1 del modelo original segun el conjunto evaluado.

## Capacidades

- Traduccion automatica multilingue en 102 idiomas, con especial cobertura de pares que incluyen chino, ingles, coreano y japones.
- Traduccion bidireccional: la model card muestra evaluaciones en direcciones en-zh y zh-en, en-ko y ko-en, en-ja y ja-en.
- Instrucciones de traduccion con formato de prompt: el ejemplo oficial pide traducir y limitar la salida al texto traducido, sin explicaciones adicionales.
- Procesamiento de contexto largo: la tabla de hardware declara 256K tokens de contexto, util para documentos extensos o lotes de segmentos.
- Ejecucion local en Apple Silicon mediante MLX, sin dependencia de servicios externos.
- Capacidad de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Traduccion de documentacion tecnica en local: con 256K tokens de contexto, el modelo puede procesar manuales o especificaciones completas en una sola pasada en un Mac Studio, evitando enviar propiedad intelectual a APIs externas.
- Localizacion de productos de software: traducir cadenas de interfaz y ficheros de recursos entre los 102 idiomas soportados, con un modelo de 1,9 GB que cabe en memoria unificada de 36 GB o menos.
- Subtitulado y doblaje: traduccion de guiones y subtitulos en pares como en-ja, en-ko o zh-en, donde la model card reporta chrF++ de 47,58 a 51,73 en las direcciones hacia ingles.
- Atencion al cliente multilingue en el borde: desplegar traduccion en tiempo real en un Mac mini o Mac Studio como paso previo a un sistema de respuestas, sin coste por token.
- Investigacion en traduccion automatica: usar la variante 8-bit como referencia ligera para comparar con el BF16 original, dado que la model card publica metricas de KL y chrF++ reproducibles.
- Procesamiento por lotes de corpus: traducir grandes volumenes de texto en pipelines offline en hardware Apple, donde el throughput importa mas que la latencia interactiva.
- Traduccion de lenguas de bajos recursos: el modelo declara cobertura de idiomas como km, my, bo, ug, ckb, sd o war, poco habituales en modelos de este tamano.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente al BF16 y de calidad de traduccion. No se incluyen comparaciones con otros modelos de traduccion.

| Metrica | Valor |
|---|---|
| KL en WikiText-2 | 0,000859 |
| Precision top-1 en WikiText-2 | 98,225% |
| KL en chat | 0,000559 |
| Precision top-1 en chat | 98,961% |
| KL en texto reservado | 0,000940 |
| Precision top-1 en texto reservado | 98,529% |
| chrF++ medio (6 direcciones, WMT24++) | 41,64 |

| Direccion | chrF++ |
|---|---:|
| en-zh | 34,25 |
| zh-en | 50,27 |
| en-ko | 34,14 |
| ko-en | 51,73 |
| en-ja | 31,86 |
| ja-en | 47,58 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, algo esperable en un modelo especializado en traduccion.

## Requisitos de hardware

- VRAM/memoria unificada: el fichero de 8 bits ocupa 1,9 GB; con overhead de ejecucion en MLX, un equipo con 16 GB de memoria unificada deberia ser suficiente, aunque la model card solo lista configuraciones desde 36 GB.
- GPU recomendadas segun la model card: Mac Studio M5 Max (32 o 40 nucleos de GPU) y Mac Studio M5 Ultra (hasta 80 nucleos de GPU), con memoria unificada de 36 GB a 512 GB.
- Cabe en GPU de consumo: si, en Apple Silicon; la model card no menciona soporte para GPU NVIDIA ni AMD en esta publicacion concreta.
- Opciones de despliegue: `mlx-lm` version 0.32.2 mediante `mlx_lm.generate`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No hay en la informacion proporcionada datos de rendimiento de modelos alternativos de traduccion (por ejemplo, NLLB, M2M-100 o SeamlessM4T) que permitan una comparacion cuantitativa rigurosa. La model card menciona "rivals" en BENCHMARKS.md, pero no se incluyen sus cifras en el material disponible.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Hy-MT3-1.8B-MLX-8bit | 1,8B | 256K | Apache 2.0 | MLX safetensors 8-bit |
| tencent/Hy-MT3-1.8B (BF16) | 1,8B | no disponible | Apache 2.0 | safetensors BF16 |
| Alternativas de traduccion | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una cuantizacion, no un modelo nuevo: hereda los sesgos y limitaciones del modelo base de Tencent, sobre los que la model card no aporta informacion.
- Riesgo de alucinacion y de traduccion libre: la model card insiste en instruir al modelo para que solo devuelva el texto traducido, lo que sugiere que sin ese control puede anadir explicaciones o reformular.
- La evaluacion de calidad se limita a seis direcciones (en/zh, en/ko, en/ja) y 1.200 segmentos; el rendimiento en los otros 96 idiomas declarados no esta verificado en la informacion disponible.
- Dependencia de hardware Apple: el formato MLX no es portable a GPU NVIDIA sin conversion adicional; queda fuera de la mayoria de servidores de produccion convencionales.
- La version de `mlx-lm` esta fijada en 0.32.2 en el ejemplo oficial; versiones distintas pueden requerir ajustes.
- Aunque la licencia es Apache 2.0, conviene revisar `LICENSE.txt` y `NOTICE` del repositorio para confirmar obligaciones de atribucion.
- El modelo esta especializado en traduccion; no debe usarse como modelo generalista de razonamiento o codigo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-MLX-8bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-MLX-8bit/blob/main/BENCHMARKS.md
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
