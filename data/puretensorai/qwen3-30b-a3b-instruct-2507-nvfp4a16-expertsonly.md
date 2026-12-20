# PureTensorAI/Qwen3-30B-A3B-Instruct-2507-NVFP4A16-ExpertsOnly

## Resumen

Qwen3-30B-A3B-Instruct-2507-NVFP4A16-ExpertsOnly es una cuantizacion NVFP4 de Qwen/Qwen3-30B-A3B-Instruct-2507 publicada por PureTensorAI. Se trata de un modelo de mezcla de expertos (MoE) con 48 bloques, 128 expertos por bloque y 8 expertos activos por token, en el que unicamente las capas de expertos se han cuantizado a 4 bits; las proyecciones de atencion, los routers, los embeddings, las normas y todas las activaciones permanecen en BF16.

El resultado ocupa 19,40 GB frente a los 61,08 GB del BF16 original, una reduccion de aproximadamente 3,1 veces en disco, con una divergencia KL media frente al BF16 de 0,0199 en WikiText-2 y 0,0153 en conversaciones de chat. La ficha se publica como una release de prueba, sin afiliacion ni respaldo de los autores del modelo base.

Su interes practico reside en que conserva una fidelidad alta al modelo original (MMLU 79,90 frente a 80,12 del BF16, diferencia no significativa con p = 0,12) mientras reduce el peso de forma sustancial, a costa de 1,3 GB adicionales y una velocidad de servicio entre un 4 y un 11 % inferior respecto a la version completamente cuantizada del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe), 48 bloques, 128 expertos por bloque, 8 activos por token |
| Parametros totales | No disponible de forma verificada (el recuento de parametros del repo no esta verificado y no se debe inferir el tamano a partir de el); el nombre del modelo indica 30B-A3B |
| Parametros activos | No disponible de forma verificada; el nombre del modelo indica 3B activos |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4A16 (4 bits E2M1 en expertos, escala FP8 E4M3 por grupo de 16, escala FP32 por tensor); atencion, routers, embeddings, normas y activaciones en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, formato compressed-tensors `nvfp4-pack-quantized` |

## Arquitectura y entrenamiento

El modelo base es un MoE de tipo qwen3_moe con 48 bloques, 128 expertos por bloque y 8 expertos activos por token. La cuantizacion se aplica exclusivamente a las 18.432 capas de expertos, que representan el 97 % de los pesos de bloque; las proyecciones de atencion (3 % de los pesos de bloque) se mantienen en BF16, lo que anade 1,3 GB respecto a la version completamente cuantizada. Los routers de expertos, los embeddings de token, la cabeza de salida, todas las normas y todas las activaciones permanecen tambien en 16 bits.

El metodo empleado es GPTQ con `block_size` 128, `dampening_frac` 0,01 y `actorder` estatico, ejecutado sobre los pesos BF16 oficiales. La calibracion usa 512 muestras en formato chat de `mlabonne/open-perfectblend`, con hasta 2.048 tokens cada una. En la calibracion de expertos, cada token de calibracion pasa por todos los expertos, y los tokens que el router no envio a un experto cuentan con peso 0,1 en las estadisticas de ese experto. Las herramientas utilizadas fueron llm-compressor 0.15.0, compressed-tensors 0.20.1, transformers 5.21.0 y torch 2.14.1.

No se dispone de informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF o DPO) en la documentacion proporcionada.

## Capacidades

- Generacion de texto conversacional, con plantilla de chat heredada del modelo base Instruct.
- Razonamiento y matematicas: GSM8K con 88,25 de exact match en la evaluacion del autor.
- Conocimiento general y comprension lectora segun MMLU (79,90), ARC-Challenge (59,90), HellaSwag (60,83) y Winogrande (73,16).
- Veracidad factual medida con TruthfulQA mc2 (60,94).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; no se declaran idiomas en la model card.
- Capacidades de vision o audio: no disponibles.
- Modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada.
- Inferencia optimizada mediante vLLM, con compatibilidad declarada con el formato compressed-tensors.

## Casos de uso

- Servicio de chat conversacional en produccion: el modelo puede atender conversaciones multi-turno con la plantilla de chat del modelo base, sirviendose con vLLM sobre GPUs Blackwell y ocupando 19,40 GB de pesos, lo que permite desplegarlo en una unica GPU de gama profesional.
- Asistente de matematicas y resolucion de problemas: con un 88,25 de exact match en GSM8K, es adecuado para tutoria automatica de problemas aritmeticos de varios pasos en entornos educativos o de soporte interno.
- Clasificacion y respuesta a preguntas de conocimiento general: los resultados en MMLU (79,90) y Winogrande (73,16) lo hacen util para sistemas de QA interno sobre dominios generales donde no se requiere conocimiento especializado.
- Evaluacion de pipelines de cuantizacion: al publicarse con metricas detalladas de divergencia KL, eleccion de expertos y comparativas pareadas frente al BF16, sirve como referencia para validar herramientas de cuantizacion NVFP4 en arquitecturas MoE.
- Prototipado en estaciones de trabajo con GPU Blackwell: el formato NVFP4 esta pensado para el motor de tensor cores de cuarta generacion de NVIDIA, por lo que encaja en entornos de desarrollo con GPUs de esa generacion y compute capability 12.0.
- Filtrado y generacion de contenido en lote: con 3B parametros activos por token, el coste por token es bajo en comparacion con un modelo denso de 30B, lo que lo hace viable para tareas de generacion masiva siempre que el despliegue se haga con vLLM.
- Base para ajuste fino ligero o destilacion: al conservar la atencion y los routers en BF16, la representacion interna queda mas cerca del original, lo que facilita reutilizar el checkpoint como punto de partida en experimentos de adaptacion.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados) y comparativa frente al BF16 de referencia y a la version completamente cuantizada del mismo autor:

| Benchmark | BF16 | Version completamente cuantizada | Este checkpoint | p frente a BF16 |
|---|---:|---:|---:|---:|
| MMLU (14.042 preguntas) | 80,12 | 79,66 | 79,90 | 0,12 |
| ARC-Challenge | 60,84 | 60,07 | 59,90 | 0,20 |
| HellaSwag | 61,15 | 60,98 | 60,83 | 0,02 |
| Winogrande | 72,93 | 72,69 | 73,16 | 0,81 |
| TruthfulQA (mc2) | 61,67 | 60,53 | 60,94 | 0,02 |
| GSM8K via vLLM completions (1.319 problemas) | 88,70 | 89,46 | 88,25 | 0,53 |
| Divergencia KL media, WikiText-2 | 0 | 0,0292 | 0,0199 | - |
| Divergencia KL media, chat | 0 | 0,0238 | 0,0153 | - |
| Misma eleccion de expertos que BF16 | 100 % | 95,3 % | 96,3 % | - |
| Tamano de fichero | 61,08 GB | 18,09 GB | 19,40 GB | - |

Notas metodologicas del autor: los benchmarks se ejecutaron con lm-evaluation-harness 0.4.13 en configuracion por defecto, sin plantilla de chat, en local con Transformers salvo GSM8K, que se sirvio mediante la API de completions de vLLM. El test pareado es un test exacto de McNemar sobre correccion por pregunta. La divergencia KL se calculo sobre la distribucion completa del siguiente token con 48 ventanas de WikiText-2 y 96 conversaciones de `HuggingFaceH4/ultrachat_200k` (`test_sft`) de 1.024 tokens cada una; el autor advierte que el conjunto de chat pertenece a la misma familia que parte de los datos de calibracion, por lo que esa cifra resulta favorable. La comparacion frente a la version completamente cuantizada da p = 0,09 en MMLU y p = 0,05 en GSM8K servido, sin correccion por comparaciones multiples, por lo que el autor la interpreta como ausencia de diferencia fiable en tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 19,4 GB solo para los pesos, mas overhead de contexto KV y activaciones; el autor indica que la version completamente cuantizada sirve entre un 4 y un 11 % mas rapido que este checkpoint y que ambas son entre 1,3 y 2,1 veces mas rapidas que BF16 en vLLM.
- GPU recomendadas: NVIDIA Blackwell con compute capability 12.0, que es la plataforma sobre la que el autor sirvio el modelo con vLLM 0.34.0; el formato NVFP4 depende del soporte hardware de esa generacion.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada; el requisito de compute capability 12.0 restringe el despliegue a GPUs Blackwell.
- Opciones de despliegue: vLLM (obligatorio segun el autor; cargar el checkpoint de la forma habitual en Transformers produce salidas incorrectas sin lanzar ningun error). Otras opciones como llama.cpp, Ollama o TGI no estan documentadas para este formato.
- Latencia y throughput estimados: no se publican cifras absolutas de tokens por segundo; solo las relaciones relativas frente al BF16 y a la version completamente cuantizada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Tamano en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-30B-A3B-Instruct-2507-NVFP4A16-ExpertsOnly (este) | MoE 30B-A3B (no verificado) | No disponible | 79,90 | 19,40 GB | Apache 2.0 | Hugging Face, 214 descargas |
| Qwen3-30B-A3B-Instruct-2507-NVFP4A16 (completamente cuantizado, mismo autor) | MoE 30B-A3B (no verificado) | No disponible | 79,66 | 18,09 GB | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-30B-A3B-Instruct-2507 (BF16 original) | MoE 30B-A3B (no verificado) | No disponible | 80,12 | 61,08 GB | Apache 2.0 | Hugging Face |

La diferencia entre las tres variantes es de cuantizacion, no de arquitectura: el modelo base y sus dos derivados comparten la misma estructura MoE. Frente a la version completamente cuantizada, este checkpoint gana 1,3 GB de peso y pierde entre un 4 y un 11 % de velocidad a cambio de una divergencia KL un tercio menor y una tasa de coincidencia de expertos con el BF16 de 96,3 % frente a 95,3 %.

## Limitaciones y advertencias

- Es una release de prueba publicada por un tercero (PureTensorAI), sin afiliacion ni respaldo de los autores de Qwen3; no debe tratarse como una version oficial.
- Cargar el checkpoint con Transformers de la forma habitual produce salidas incorrectas sin lanzar ningun error; es imprescindible usar vLLM.
- El formato NVFP4 requiere GPUs NVIDIA Blackwell con compute capability 12.0, lo que limita el despliegue a esa generacion de hardware.
- Riesgo de alucinacion inherente al modelo base; TruthfulQA mc2 de 60,94 indica margen de mejora en veracidad factual.
- En HellaSwag y TruthfulQA la diferencia frente al BF16 alcanza significacion estadistica con p = 0,02, por lo que la cuantizacion no es neutra en todas las tareas.
- Las metricas de divergencia KL en chat pueden estar sesgadas al alza porque el conjunto de evaluacion pertenece a la misma familia que parte de los datos de calibracion, segun reconoce el propio autor.
- La calibracion se realizo con una unica muestra de 512 conversaciones; el autor indica que el ruido de muestreo es pequeno a este tamano, pero no se han publicado intervalos de confianza para todos los benchmarks.
- No se declaran idiomas soportados en la model card, por lo que el rendimiento multilingue no esta documentado.
- La licencia Apache 2.0 permite uso comercial, pero al ser un derivado de cuantizacion conviene verificar las condiciones del modelo base y citar correctamente la procedencia.
- El recuento de parametros del repositorio no esta verificado; no se deben inferir tamanos de pesos o requisitos de VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PureTensorAI/Qwen3-30B-A3B-Instruct-2507-NVFP4A16-ExpertsOnly
- Version completamente cuantizada del mismo autor: https://huggingface.co/PureTensorAI/Qwen3-30B-A3B-Instruct-2507-NVFP4A16
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Dataset de calibracion: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Dataset de evaluacion de chat: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Articulos referenciados en los tags del repositorio: arxiv:2406.08155, arxiv:2605.23078, arxiv:2606.17118 (no se dispone de titulo ni contenido en la informacion proporcionada)
