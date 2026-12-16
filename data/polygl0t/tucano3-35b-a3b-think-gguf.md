# Polygl0t/Tucano3-35B-A3B-Think-GGUF

## Resumen

Tucano3-35B-A3B-Think-GGUF es la distribucion en formato GGUF del checkpoint de razonamiento Tucano3-35B-A3B-Think, desarrollado por Polyglot (Universidad de Bonn). Se trata de un modelo de lenguaje decoder-only hibrido con arquitectura de mezcla de expertos (MoE) que combina atencion completa y atencion lineal en sus 40 capas, con 33.854 millones de parametros totales y unos 2,65 mil millones activos por token. La model card lo describe como un modelo orientado al portugues, con tokenizer disenado especificamente para ese idioma y una ventana de contexto de 131.072 tokens.

El modelo parte de Tucano3-35B-A3B-Base y se ha afinado mediante SFT sobre unas 3,1 millones de conversaciones de razonamiento, seguido de optimizacion de preferencias con APO sobre unas 339.000 parejas. Su rasgo distintivo es que genera la traza de razonamiento en portugues mediante etiquetas think antes de la respuesta, y ese modo de razonamiento esta activado por defecto sin interruptor para desactivarlo.

Este repositorio concreto contiene tres conversiones GGUF para llama.cpp: BF16 (67,76 GB), Q8_0 (36,04 GB) y Q4_K_M (20,60 GB). La relevancia practica es que permite ejecutar un MoE de ~34B con solo ~2,65B activos en entornos de inferencia local o con llama.cpp, manteniendo la arquitectura, tokenizer y datos de entrenamiento del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only hibrida Transformer con mezcla de expertos (`Qwen3_5MoeForCausalLM`); atencion completa en 10 capas y atencion lineal en 30 |
| Parametros totales | 33.854.190.208 |
| Parametros activos | ~2,65B por token |
| Longitud de contexto | 131.072 tokens (RoPE lineal, factor 8, `rope_theta` = 10.000.000, factor rotatorio parcial 0,25) |
| Tipos de cuantizacion | GGUF BF16, Q8_0 y Q4_K_M |
| Idiomas soportados | Portugues (principal), ingles y codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (BF16, Q8_0, Q4_K_M); el checkpoint original esta en BF16 y existe variante FP8 |

Otros datos tecnicos de la model card: 40 capas, hidden size 2048, 16 cabezas de consulta y 2 cabezas KV (GQA) con dimension de cabeza 256; 256 expertos enrutados por capa con top-8 por token, tamano de experto 512 y un experto compartido de tamano 512; vocabulario de 51.440 tokens con embeddings de entrada y salida no atados. Plantilla de chat estilo ChatML (`<|im_start|>role` ... `<|im_end|>`) y tokens especiales `<|im_start|>` (BOS, id 1), `<|im_end|>` (EOS, id 2), `<|pad|>` (id 49109) y `<|unk|>` (id 0).

## Arquitectura y entrenamiento

La arquitectura es un Transformer decoder-only hibrido con mezcla de expertos. De las 40 capas, 10 usan atencion completa (una de cada cuatro) y las otras 30 usan atencion lineal, lo que reduce el coste computacional en contextos largos. En cada capa hay 256 expertos enrutados con enrutamiento top-8 por token, mas un experto compartido de tamano 512; con hidden size 2048 y dimension de experto 512, solo se activan unos 2,65B de los 33,9B parametros por token. La atencion usa GQA con 16 cabezas de consulta y 2 cabezas KV, dimension de cabeza 256, y un factor rotatorio parcial de 0,25 con `rope_theta` de 10.000.000 y escalado lineal de factor 8 para alcanzar los 131.072 tokens de contexto.

El entrenamiento parte de Tucano3-35B-A3B-Base y aplica primero SFT sobre aproximadamente 3,1 millones de conversaciones de razonamiento (dataset `Polygl0t/gigaverbo-v3-sft`) y despues optimizacion de preferencias con APO sobre unas 339.000 parejas (`Polygl0t/gigaverbo-v3-preferences`). La model card menciona "tokenizer transplantation" entre sus etiquetas, es decir, el tokenizer Tucano de 51.440 tokens esta disenado con foco en portugues para una tokenizacion mas eficiente que otros tokenizers. Se publican especificaciones y registros por paso de entrenamiento y validacion en la carpeta `logs/` del repositorio original. No se detalla en la informacion disponible el numero total de tokens de preentrenamiento ni la composicion completa del dataset de la base.

## Capacidades

- Generacion de texto en portugues e ingles, con foco principal en portugues.
- Razonamiento multi-paso con traza de pensamiento generada en portugues mediante etiquetas think antes de la respuesta; el razonamiento esta activado por defecto y no hay interruptor para desactivarlo.
- Seguimiento de instrucciones y conversacion multi-turno con plantilla ChatML.
- Razonamiento matematico y tareas de logica, segun los benchmarks en portugues reportados para el checkpoint BF16.
- Generacion de codigo (el ingles y el codigo figuran como idiomas soportados).
- Tokenizacion eficiente para portugues gracias al tokenizer Tucano.
- Contexto largo de hasta 131.072 tokens, util para documentos extensos y conversaciones largas.
- No se menciona soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente en portugues: el modelo puede gestionar conversaciones multi-turno con hasta 131.072 tokens de contexto, manteniendo el historial completo de la interaccion y respondiendo en portugues nativo con tokenizacion eficiente.
- Asistentes de razonamiento en portugues: para tareas que requieren explicar el proceso antes de la respuesta (analisis de problemas, tutoria educativa), la traza de razonamiento en portugues mediante etiquetas think hace visible el paso a paso en el idioma del usuario.
- Procesamiento de documentos largos en portugues: contratos, informes o expedientes de decenas de miles de tokens caben en la ventana de 131.072 tokens, permitiendo resumen, extraccion y preguntas sobre el documento en una sola pasada.
- Despliegue local con llama.cpp: las conversiones Q4_K_M (20,60 GB) y Q8_0 (36,04 GB) permiten ejecutar el modelo en estaciones de trabajo o servidores sin GPU de gran memoria mediante llama.cpp y aplicaciones compatibles.
- Generacion de codigo asistida en entornos de desarrollo con portugues como idioma de interaccion, aprovechando el soporte de codigo y la ventana de contexto larga para incluir varios ficheros.
- Investigacion sobre modelos MoE y razonamiento en lenguas menos representadas: los registros de entrenamiento por paso publicados en `logs/` y el diseno del tokenizer permiten estudiar el efecto del SFT y APO en portugues.
- Clasificacion y analisis de texto en portugues en pipelines por lotes: el coste por token reducido (solo ~2,65B activos) hace viable procesar volumenes grandes de texto con llama.cpp en CPU o GPU modesta.

## Benchmarks y rendimiento

La model card indica que Tucano3-35B-A3B-Think se compara con 6 modelos de pesos abiertos (con razonamiento activado) de otros laboratorios, todos evaluados en BF16 sobre nueve benchmarks en portugues con la misma configuracion de harness, con puntuaciones en porcentaje y media aritmetica de los nueve. Sin embargo, la tabla concreta de resultados no aparece en la informacion proporcionada (solo se referencia una imagen SVG de puntuaciones medias), y la model card advierte que los ficheros GGUF de este repositorio no se reevaluaron por separado.

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun el fichero GGUF: Q4_K_M ocupa 20,60 GB, Q8_0 ocupa 36,04 GB y BF16 ocupa 67,76 GB; a esto hay que sumar la memoria de la cache KV para el contexto, que crece con la longitud de la secuencia (hasta 131.072 tokens).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano de los ficheros, Q4_K_M requiere al menos ~21 GB de memoria y Q8_0 ~36 GB, lo que excluye GPUs consumer de 24 GB para Q8_0 y deja Q4_K_M al limite en GPUs de 24 GB.
- Cabe en GPU consumer: Q4_K_M (20,60 GB) es el unico formato que puede caber en GPUs de 24 GB (por ejemplo, RTX 4090) con margen limitado para la cache KV; BF16 y Q8_0 no caben en GPUs consumer.
- Opciones de despliegue: llama.cpp y aplicaciones compatibles con GGUF (la model card indica que esta probado con builds recientes de llama.cpp). El checkpoint original BF16 esta pensado para Transformers y vLLM, y la variante FP8 para vLLM en GPUs con soporte nativo de FP8.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos numericos de los modelos comparables en la informacion proporcionada. La model card menciona que se compara con 6 modelos de pesos abiertos de otros laboratorios en nueve benchmarks en portugues, pero no incluye la tabla de resultados ni los nombres de los modelos. Como referencia estructural del propio modelo:

| Modelo | Parametros | Activos por token | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Tucano3-35B-A3B-Think-GGUF | 33,85B | ~2,65B | 131.072 | Apache 2.0 | GGUF (BF16, Q8_0, Q4_K_M) |
| Tucano3-35B-A3B-Think | 33,85B | ~2,65B | 131.072 | Apache 2.0 | BF16 (Transformers, vLLM) |
| Tucano3-35B-A3B-Think-FP8 | 33,85B | ~2,65B | 131.072 | Apache 2.0 | FP8 (vLLM) |
| Alternativas de otros laboratorios | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El razonamiento esta activado por defecto y no existe interruptor para desactivarlo; toda respuesta genera una traza en portugues mediante etiquetas think, lo que incrementa tokens de salida y latencia.
- El modelo esta orientado al portugues; el rendimiento en otros idiomas distintos del portugues, ingles y codigo no esta documentado.
- Riesgo de alucinacion: no se documentan tasas de alucinacion en la informacion disponible; como modelo generativo de ~34B con SFT y APO, debe validarse en dominios sensibles.
- Sesgos conocidos: no disponible.
- La evaluacion reportada corresponde al checkpoint BF16 original; los ficheros GGUF de este repositorio no se reevaluaron por separado, por lo que puede haber degradacion por cuantizacion no medida.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben revisarse las condiciones de los datasets de entrenamiento (`Polygl0t/gigaverbo-v3-sft` y `Polygl0t/gigaverbo-v3-preferences`) si se redistribuye o se usa en produccion.
- El repositorio ocupa 124,4 GB en total por contener los tres formatos; la descarga y el almacenamiento deben planificarse.
- El contexto de 131.072 tokens depende de escalado lineal de RoPE con factor 8; la calidad en longitudes cercanas al maximo no esta documentada en la informacion disponible.
- La model card esta mayoritariamente en ingles; la traza de razonamiento se genera en portugues, lo que puede ser indeseado en aplicaciones no portuguesas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Polygl0t/Tucano3-35B-A3B-Think-GGUF
- Checkpoint original BF16: https://huggingface.co/Polygl0t/Tucano3-35B-A3B-Think
- Variante FP8: https://huggingface.co/Polygl0t/Tucano3-35B-A3B-Think-FP8
- Modelo base: https://huggingface.co/Polygl0t/Tucano3-35B-A3B-Base
- Logs de entrenamiento: https://huggingface.co/Polygl0t/Tucano3-35B-A3B-Think/tree/main/logs
- Dataset SFT: https://huggingface.co/datasets/Polygl0t/gigaverbo-v3-sft
- Dataset de preferencias: https://huggingface.co/datasets/Polygl0t/gigaverbo-v3-preferences
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper referenciado (arXiv:2603.03543): https://arxiv.org/abs/2603.03543
