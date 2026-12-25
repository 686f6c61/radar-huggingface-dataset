# prithivMLmods/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF es una distribucion en formato GGUF de un modelo de razonamiento de 4.000 millones de parametros derivado de la familia Qwen3.5 y destilado a partir de DeepSeek-V4-Pro en modo Max Effect. Lo publica el usuario prithivMLmods sobre el checkpoint xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic, que a su vez parte del fine-tune LoRA de Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B. El modelo esta orientado a matematicas y disciplinas STEM y no incluye datos de SFT especificos de programacion.

Su rasgo diferencial es la aplicacion de una ablacion de rango arbitrario (Arbitrary-Rank Ablation, ARA) con la herramienta Heretic v2.0.0 sobre las capas 16 a 32, que reduce las negativas del modelo base de 99/100 a 5/100 con una divergencia KL de 0,0378 respecto al original. El repositorio empaqueta el modelo en GGUF con soporte de Multi-Token Prediction (MTP) para decodificacion especulativa integrada en los propios pesos, lo que permite acelerar la inferencia local sin necesidad de un modelo borrador independiente.

La relevancia practica del lanzamiento reside en que combina un modelo de 4B con un pipeline de cuantizacion por matriz de importancia (imatrix) que cubre desde BF16 hasta IQ2_XXS, con ficheros de 8,67 GB en precision completa y de 1,68 GB en la variante mas agresiva. Esta pensado para despliegues locales en hardware modesto con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Multi-Token Prediction (MTP); familia Qwen3.5 |
| Parametros totales | 4B (segun denominacion del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 64K (evaluado en llama.cpp con 64K de contexto) |
| Tipos de cuantizacion | BF16, F16, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_NL (calibracion imatrix) |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y llama-cli) |

## Arquitectura y entrenamiento

El modelo base Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B es un fine-tune LoRA de Qwen3.5-4B realizado con Unsloth y fusionado a BF16, destilado de DeepSeek-V4-Pro (modo Max Effect) sobre aproximadamente 250.000 muestras de razonamiento matematico y cientifico, sin datos de SFT orientados a codigo. Sobre ese checkpoint se aplico Heretic v2.0.0 mediante Arbitrary-Rank Ablation en las capas 16 a 32, con los parametros `preserve_good_behavior_weight=0.9854`, `steer_bad_behavior_weight=0.0002`, `overcorrect_relative_weight=0.6587` y `neighbor_count=10`.

Los ficheros GGUF incorporan cabezas adicionales de Multi-Token Prediction dentro de la arquitectura principal, de modo que la decodificacion especulativa se realiza con el propio modelo en lugar de con un borrador externo. La cuantizacion usa matrices de importancia (imatrix) con calibracion, lo que mejora la preservation de calidad en los niveles bajos de bits respecto a cuantizaciones estandar.

## Capacidades

- Generacion de texto y razonamiento matemático y cientifico (matematicas, fisica, quimica).
- Modo de razonamiento con etiquetas think (reasoning).
- Capacidad multimodal de tipo image-text-to-text segun el pipeline declarado (imagenentrada + texto).
- Soporte multilingue en ingles, chino, coreano, japones, espanol y ruso.
- Decodificacion especulativa acelerada mediante MTP integrado en los pesos.
- Comportamiento decensored/abliterated: el autor informa de una reduccion de negativas de 99/100 a 5/100.
- Compatibilidad declarada con transformers, text-generation-inference, llama.cpp y llama-cli.
- Soporte de conversacion (`conversational`).

## Casos de uso

- Resolucion de problemas matematicos en local: con 91,77% de pass@1 en GSM8K, el modelo sirve para asistencia paso a paso en calculo, algebra y estadistica en entornos sin conexion a API.
- Tutoria de materias STEM: el entrenamiento sobre ~250.000 muestras cientificas permite explicar conceptos de fisica y quimica con razonamiento detallado.
- Analisis de problemas tecnicos academicos: consultas con contexto largo (hasta 64K) para revisar enunciados extensos, articulos o conjuntos de ejercicios.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones IQ2 a IQ4 caben en 2-4 GB de VRAM y permiten ejecutar un modelo de razonamiento sin servidor.
- Aceleracion de inferencia en produccion local: el formato MTP con decodificacion especulativa reduce el coste por token frente a un borrador separado.
- Aplicaciones multilingues moderadas: atencion o resumen en espanol, chino, ruso, coreano o japones dentro de los idiomas declarados.
- Analisis de imagenes con texto asociado: segun el pipeline `image-text-to-text`, puede procesar entradas de imagen y texto.
- Entornos de investigacion con requisitos de contenido permisivo: al estar decensored, es util para estudios de seguridad o evaluacion de politicas de rechazo.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos en GGUF Q8 con MTP activado (contexto 64K, borrador n=2) sobre el checkpoint base:

| Benchmark | Resultado |
|---|---|
| GSM8K (pass@1, dos ejecuciones, 1.319 preguntas) | 91,77% |
| MMLU-Pro STEM (media de 1.500 preguntas) | 76,47% |
| MMLU-Pro Math | 80,40% |
| MMLU-Pro Physics | 74,20% |
| MMLU-Pro Chemistry | 74,80% |
| No seguros (refusals) del base antes de ARA | 99/100 |
| No seguros (refusals) tras ARA | 5/100 |
| Divergencia KL respecto al original | 0,0378 |

No se han publicado resultados de HumanEval ni de benchmarks de codigo, coherente con la ausencia de SFT especifico de programacion.

## Requisitos de hardware

- VRAM estimada: 1,68 GB (IQ2_XXS) hasta 8,67 GB (BF16/F16) solo para pesos; con contexto de 64K hay que sumar la cache KV.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas en cuantizaciones IQ2 a IQ4; BF16 y F16 requieren 12 GB o mas.
- GPU recomendadas: RTX 3060 12 GB o RTX 4090 para BF16/F16; RTX 4060 8 GB en IQ4_NL; tarjetas con 4 GB en IQ3; integradas o con 2 GB solo en IQ2.
- Despliegue: llama.cpp, llama-cli (soporte MTP nativo), text-generation-inference y transformers para el formato no cuantizado.
- Decodificacion especulativa MTP activada con `n=2` para acelerar generacion.
- Latencia y throughput: no disponible de forma numerica en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic (este) | 4B | 64K | GSM8K 91,77%; MMLU-Pro STEM 76,47% | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-4B (base original) | 4B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B | 4B | no disponible | metricas del base sin ablacion | no disponible | Hugging Face |
| Otros modelos 4B decensored (p. ej. Llama-3.x abliterated) | 4B | no disponible | no disponible | depende del base | GGUF en Hugging Face |

La comparativa con Llama abliterated es generica: no se han proporcionado datos concretos de rendimiento de esas alternativas en la busqueda.

## Limitaciones y advertencias

- El modelo ha sido deliberadamente abliterated; sus respuestas pueden evadir politicas de seguridad y producir contenido no apropiado, lo que limita su uso directo en productos de cara al publico.
- La destilacion se centro en matematicas y STEM sin SFT de programacion; el rendimiento en generacion de codigo no esta garantizado.
- Las cuantizaciones IQ2_XXS, IQ2_XS e IQ2_S presentan perdida de calidad reconocida por el autor.
- Riesgo de alucinacion en razonamiento cientifico y en contextos muy largos (64K), no evaluado de forma especifica.
- El recuento de parametros y el tamano de pesos no estan verificados; el repo ocupa 97,2 GB por incluir todas las cuantizaciones.
- Licencia Apache 2.0 permite uso comercial, pero la modificacion ARA altera el comportamiento y la responsabilidad de uso recae en el desplegador.
- No hay datos publicados de sesgos ni de evaluacion en idiomas distintos del ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prithivMLmods/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Base original del fine-tune: Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B (en Hugging Face)
- No se han encontrado papers, blogs, repos adicionales ni demos en la busqueda web proporcionada.
