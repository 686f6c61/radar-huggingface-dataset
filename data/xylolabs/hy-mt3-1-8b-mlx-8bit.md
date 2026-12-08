# Xylolabs/Hy-MT3-1.8B-MLX-8bit

## Resumen

Hy-MT3-1.8B-MLX-8bit es una cuantizacion en 8 bits del modelo de traduccion tencent/Hy-MT3-1.8B, publicada por Xylolabs y empaquetada en formato MLX para su uso con la libreria `mlx-lm` en hardware Apple Silicon. El modelo base, desarrollado por Tencent, es un transformer denso de 1.791 millones de parametros orientado especificamente a traduccion automatica multilingue, con soporte declarado para 102 idiomas.

El modelo resuelve el problema de la traduccion automatica de alta cobertura linguistica en entornos locales: al estar cuantizado a 8 bits, ocupa 1,9 GB en disco y puede ejecutarse en equipos Mac con memoria unificada, sin necesidad de GPU dedicada ni de servicios en la nube. La cuantizacion de Xylolabs preserva practicamente el comportamiento del modelo en BF16: la divergencia KL frente a BF16 en WikiText-2 es de 0,000859 y la precision top-1 alcanza el 98,225%.

Su relevancia actual radica en la combinacion de licencia Apache 2.0, cobertura de 102 idiomas (incluidos idiomas de bajos recursos como cebuano, waray, yiddish o bambara) y una calidad de traduccion medida con chrF++ sobre 1.200 segmentos de WMT24++. Es una opcion practica para pipelines de traduccion en produccion sobre hardware de consumo Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (`hunyuan_v1_dense`) |
| Parametros totales | 1.791.080.448 (1,8B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 256K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits (esta publicacion); existe variante 4 bits del mismo autor |
| Idiomas soportados | 102 idiomas, entre ellos es, en, zh, fr, de, pt, it, ja, ko, ar, hi, ru, y idiomas de bajos recursos como ceb, war, yi, ba, ht, mg |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, cuantizado 8 bits) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia `hunyuan_v1_dense` de Tencent, con 1,8B de parametros. La model card de esta publicacion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion corresponderia a la model card del modelo original tencent/Hy-MT3-1.8B y no aparece en la informacion disponible.

La innovacion tecnica de esta publicacion concreta es la cuantizacion a 8 bits realizada por Xylolabs mediante su herramienta tensix-bfp-gptq, empaquetada para MLX. La model card reporta metricas de fidelidad frente al modelo en BF16: divergencia KL de 0,000859 en WikiText-2, 0,000559 en datos de chat y 0,000940 en texto reservado, con precision top-1 superior al 98% en los tres conjuntos. El formato MLX permite aprovechar la memoria unificada de los chips Apple Silicon y la libreria `mlx-lm` (version 0.32.2 recomendada).

## Capacidades

- Traduccion automatica multilingue en 102 idiomas, con prompt de instruccion en lenguaje natural.
- Traduccion bidireccional: la model card reporta resultados en las seis direcciones en-zh, zh-en, en-ko, ko-en, en-ja y ja-en.
- Salida controlada: el prompt de ejemplo indica al modelo que solo devuelva el texto traducido sin explicaciones adicionales.
- Cobertura de idiomas de bajos recursos: cebuano, waray, yiddish, bambara, haitiano, malgache, entre otros.
- Ejecucion local en Apple Silicon mediante `mlx-lm`.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo puede traducir manuales y guias entre los 102 idiomas soportados ejecutandose localmente en un Mac, lo que evita enviar contenido propietario a servicios externos.
- Localizacion de productos de software: integrado en un pipeline que procesa cadenas de interfaz y ficheros de recursos, aprovecha la instruccion de salida limpia para devolver solo el texto traducido.
- Traduccion de atencion al cliente: con 256K tokens de contexto puede procesar hilos de conversacion largos o historiales completos de tickets sin truncar.
- Subtitulado y transcripcion multilingue: traduccion de segmentos cortos en lotes, adecuada para idiomas de bajos recursos donde los servicios comerciales tienen poca cobertura.
- Investigacion en traduccion automatica: al ser Apache 2.0 y ejecutable en local, sirve como linea base reproducible para experimentos con WMT24++ y comparaciones de cuantizacion.
- Procesamiento por lotes en estaciones de trabajo Mac: la variante de 1,9 GB permite mantener el modelo cargado en memoria unificada junto con otros procesos, sin GPU dedicada.
- Traduccion de contenido editorial y corpus: la metrica chrF++ de 41,64 en la media de seis direcciones respalda su uso en traduccion de volumen medio con revision humana.

## Benchmarks y rendimiento

Datos reportados por el autor de la cuantizacion. KL y top-1 se miden frente al modelo en BF16; chrF++ es la media de seis direcciones sobre 1.200 segmentos de WMT24++.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Reservado KL | top-1 | chrF++ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8 bits | 1,90 GB | 0,000859 | 98,225% | 0,000559 | 98,961% | 0,000940 | 98,529% | 41,64 |
| MLX 4 bits | 1,04 GB | 0,070610 | 85,275% | 0,070797 | 87,020% | 0,080821 | 85,294% | 40,91 |

chrF++ por direccion:

| Cuantizacion | en-zh | zh-en | en-ko | ko-en | en-ja | ja-en |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8 bits | 34,25 | 50,27 | 34,14 | 51,73 | 31,86 | 47,58 |
| MLX 4 bits | 33,54 | 50,47 | 33,09 | 51,20 | 30,36 | 46,83 |

No se han publicado en la informacion disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K, que no aplican a un modelo especializado en traduccion.

## Requisitos de hardware

- VRAM/memoria: 1,9 GB de pesos en 8 bits; con overhead de inferencia y contexto, la model card asocia el modelo a equipos con 36 GB de memoria unificada en adelante.
- Hardware objetivo: Apple Silicon con memoria unificada (Mac Studio M5 Max de 32 y 40 nucleos de GPU, M5 Ultra de 80 nucleos).
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este formato MLX; requeririan el modelo base en safetensors o una cuantizacion GGUF.
- Cabe en cualquier Mac moderno con al menos 36 GB de memoria unificada segun la tabla del autor; el limite practico es el soporte de MLX, no la memoria.
- Despliegue: `mlx-lm` version 0.32.2 mediante `mlx_lm.generate`; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Hy-MT3-1.8B-MLX-8bit | 1,8B | 256K | Apache 2.0 | MLX safetensors 8 bits | chrF++ 41,64; solo Apple Silicon |
| Xylolabs/Hy-MT3-1.8B-MLX-4bit | 1,8B | 256K | Apache 2.0 | MLX safetensors 4 bits | chrF++ 40,91; 1,04 GB |
| tencent/Hy-MT3-1.8B | 1,8B | no disponible | Apache 2.0 | safetensors BF16 | Modelo base sin cuantizar |

No se dispone en la informacion proporcionada de datos de otros modelos de traduccion comparables (por ejemplo, NLLB o M2M-100) para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en traduccion; no esta disenado para generacion general, codigo, matematicas ni razonamiento.
- La cuantizacion a 8 bits introduce una divergencia pequena pero no nula frente a BF16 (KL de 0,000859 en WikiText-2); para evaluaciones de maxima fidelidad conviene usar el modelo base.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a GPU NVIDIA o AMD sin reconvertir.
- No se documentan en la informacion disponible sesgos conocidos, tasas de alucinacion ni limitaciones por idioma mas alla de las metricas agregadas.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar `LICENSE.txt` y `NOTICE` del repositorio.
- La calidad varia notablemente por direccion: chrF++ de 31,86 en en-ja frente a 51,73 en ko-en, por lo que la revision humana es recomendable en pares con resultados bajos.
- El modelo tiene 184 descargas y 0 likes en el momento de la consulta; es una publicacion reciente (creada el 2026-11-26) con poca validacion externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-MLX-8bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Variante 4 bits: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-MLX-4bit
- Benchmarks completos: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-MLX-8bit/blob/main/BENCHMARKS.md
- Libreria MLX: https://github.com/ml-explore/mlx
- Herramienta de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
