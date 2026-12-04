# zjardyn/Qwen4-35B-A3B-Radiance-W6NL64-I8-GPTQ

## Resumen

Qwen4-35B-A3B-Radiance-W6NL64-I8-GPTQ es una conversión cuantizada del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) desarrollado por Alibaba Qwen. El autor de esta conversión, zjardyn, lo ha empaquetado en el formato propietario Radiance mediante la herramienta `rad-convert` y lo sirve con el plugin `qwen4exp_fp8`, correspondiente a la arquitectura de Qwen3.8-Flash-Next.

La relevancia de esta ficha no reside en el modelo base (del que no se aportan especificaciones completas en la información disponible), sino en el proceso de cuantización: se trata de un contenedor único de 46,9 GiB que combina expertos enrutados con un codebook de 6 bits (w6nl), lineales del tronco en int8 y matrices de mezcla y MTP en FP8 E4M3, manteniendo el torre de visión en bf16 (333 tensores sin cuantizar). El autor documenta una fidelidad frente al BF16 con una KL media de 0,0205 y un acuerdo top-1 del 94,5% sobre 721.329 posiciones evaluadas.

El modelo está pensado para despliegue en el ecosistema Radiance y no en formatos estándar como safetensors o GGUF, lo que limita su portabilidad a infraestructuras que soporten dicho runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con torre de vision, hiper-conexiones y MTP; servido con plugin qwen4exp_fp8 |
| Parametros totales | 35B (segun el nombre del modelo base) |
| Parametros activos | A3B (aproximadamente 3B activos, segun el nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados w6nl (6 bits) con grupo 64; tronco int8 (grupo 128, escala bf16); mezclas hc y MTP en FP8 E4M3; torre de vision en bf16; tabla n-gram en E4M3 |
| Idiomas soportados | no disponible (la evaluacion de fidelidad cubre textos en arabe, italiano, espanol, griego, hindi, japones, frances, indonesio, vietnamita, checo, turco, aleman, sueco, polaco, neerlandes, bengali, tailandes, chino, finlandes, hebreo, danes, hungaro y ruso) |
| Licencia | qwen-license (license: other) |
| Formato de pesos | Contenedor Radiance (`.rad`), fichero unico `q4m35b-w6nl64-i8-gptq.rad` de 46,9 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con aproximadamente 35B parametros totales y unos 3B activos por token (A3B). La arquitectura incluye expertos enrutados en las capas feed-forward, hiper-conexiones para la mezcla de representaciones, proyecciones de atencion lineal y un modulo MTP (multi-token prediction). Ademas incorpora una torre de vision, lo que indica capacidades multimodales de entrada. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La innovacion tecnica de esta publicacion es el pipeline de cuantizacion Radiance. El autor detalla una receta en dos pasadas: la primera (la que corresponde a este checkpoint) aplica round-to-nearest con busqueda de codebook (rule=search) sin calibracion ni GPTQ para los expertos enrutados, int8 simetrico por grupo 128 para las proyecciones de atencion, FP8 E4M3 para las matrices de mezcla de hiper-conexiones y MTP, y una escala fija E4M3 para la tabla n-gram. La segunda pasada, con GPTQ y descenso de coordenadas (cd=3) mas calibracion, se aplica despues de que el modelo sirva. Se usa una transformacion FWHT de 128 puntos sobre los expertos y el checkpoint de origen en block-fp8 se re-codifica por completo para que ningun tensor llegue al motor en ese formato.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento de vision: la torre de vision se conserva en bf16, por lo que el modelo mantiene entrada multimodal de imagenes.
- Prediccion multi-token (MTP): el modulo MTP se conserva cuantizado en FP8, lo que sugiere soporte para decodificacion especulativa o generacion acelerada.
- Capacidades multilingues: la evaluacion de fidelidad cubre mas de veinte idiomas, incluido el espanol, aunque no se documenta el nivel de competencia real.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.
- Capacidades de codigo y matematicas: el corpus de evaluacion incluye stackv2-edu, the-stack-smol-xl, stackexchange y finemath-4plus, lo que indica que el modelo base fue evaluado en esos dominios, pero no se aportan resultados de benchmarks de capacidad.

## Casos de uso

- Despliegue en infraestructura Radiance: el modelo esta empaquetado como contenedor `.rad` y solo puede servirse con el plugin `qwen4exp_fp8`, por lo que su uso principal es en entornos que ya operan el runtime Radiance y necesitan un Qwen4 MoE cuantizado en un unico fichero de 46,9 GiB.
- Evaluacion de fidelidad de cuantizacion: investigadores que estudien tecnicas de compresion pueden usar este checkpoint como referencia, ya que el autor publica metricas detalladas de KL, acuerdo top-1 y ratio de perplejidad por fuente de datos.
- Procesamiento de documentos cientificos: el corpus de evaluacion incluye arxiv, pubmed y peS2o con buena fidelidad (KL media entre 0,0108 y 0,0164), lo que sugiere un comportamiento estable en texto academico y biomedico.
- Analisis de codigo: las fuentes stackv2-edu y the-stack-smol-xl presentan la mejor fidelidad (KL media 0,0073 y 0,0090, top-1 superior al 97%), por lo que el modelo es adecuado para tareas de asistencia sobre repositorios de codigo.
- Procesamiento multilingue en produccion: con fidelidad documentada en espanol (KL media 0,0295, top-1 93,2%), italiano, frances, aleman y otros idiomas europeos, puede emplearse en pipelines de traduccion o analisis de contenido multilingue, siempre que el runtime soporte el formato.
- Investigacion en arquitecturas MoE con vision: al conservar la torre de vision en bf16 y el modulo MTP, sirve como banco de pruebas para estudiar el impacto de la cuantizacion selectiva en modelos multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor unicamente documenta metricas de fidelidad de cuantizacion frente al contenedor BF16, evaluadas sobre 462 documentos de texto plano y 721.329 posiciones:

| Metrica | Valor |
|---|---|
| KL media | 0,0205 |
| KL mediana | 0,0054 |
| KL p99 | 0,236 |
| Acuerdo top-1 | 94,5% |
| Perplejidad candidato / referencia | 5,770 / 5,768 = 1,000 |

Las peores fuentes por KL media son fineweb2-hq/rus_Cyrl (0,0706), fineweb2-hq/hun_Latn (0,0530) y fineweb2-hq/dan_Latn (0,0518); las mejores son stackv2-edu (0,0073), the-stack-smol-xl (0,0090) y arxiv (0,0108). No se aportan comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el contenedor pesa 46,9 GiB, por lo que se necesita al menos esa cantidad de memoria, mas overhead del runtime y de la cache KV. En la practica, se requieren GPUs con 48 GB o mas.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU con GPUs de 48 GB (A6000, L40S).
- Cabe en consumer GPU: no en una sola unidad; una RTX 4090 (24 GB) no es suficiente. Seria necesario repartir el modelo entre varias GPUs consumer, lo cual no esta documentado para el runtime Radiance.
- Opciones de despliegue: exclusivamente el runtime Radiance con el plugin `qwen4exp_fp8`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado el formato propietario `.rad`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento del modelo base ni de alternativas, y el formato Radiance no es directamente comparable con publicaciones en safetensors o GGUF.

## Limitaciones y advertencias

- Formato propietario: el checkpoint solo es utilizable con el runtime Radiance y el plugin `qwen4exp_fp8`; no es portable a ecosistemas estandar.
- Primera pasada sin calibracion: la receta indica que este checkpoint se genero sin GPTQ ni calibracion en los expertos enrutados (round-to-nearest con busqueda de codebook), lo que puede dejar margen de mejora frente a la version con GPTQ y cd=3.
- Fidelidad desigual por idioma: el ruso, el hungaro y el danes muestran la peor fidelidad (KL media por encima de 0,05), y el chino presenta un acuerdo top-1 del 87,2%, notablemente inferior al de otros idiomas.
- Riesgo de alucinacion: no evaluado en la informacion disponible; se desconoce el comportamiento del modelo base en este aspecto.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia qwen-license: es una licencia "other" que puede imponer restricciones al uso comercial; es necesario revisar los terminos completos antes de desplegar en produccion.
- Idiomas soportados: no se declara una lista oficial; la cobertura linguistica solo puede inferirse del corpus de evaluacion.
- Contexto: no se documenta la longitud de contexto, lo que impide planificar casos de uso con ventanas largas.
- Ausencia de benchmarks de capacidad: no hay datos de MMLU, HumanEval ni similares, por lo que la calidad real del modelo no puede contrastarse con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zjardyn/Qwen4-35B-A3B-Radiance-W6NL64-I8-GPTQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
