# tartuNLP/Llama-3.1-EstLLM-70B-Instruct-1126

## Resumen

Llama-3.1-EstLLM-70B-Instruct-1126 es un modelo de lenguaje causal de 70.553.706.496 parámetros desarrollado por los grupos de investigación TartuNLP y TalTechNLP, financiado por el Ministerio de Educación e Investigación de Estonia dentro del programa "Estonian Language Technology Program 2018-2027". Se construye a partir de meta-llama/Llama-3.1-70B mediante preentrenamiento continuado sobre aproximadamente 60.000 millones de tokens, dando lugar a la base tartuNLP/Llama-3.1-EstLLM-70B-0826, sobre la que después se aplican ajuste supervisado (SFT) y optimización directa de preferencias (DPO).

El problema que resuelve es la brecha de competencia en estonio de los modelos generalistas de gran tamaño: el modelo está especializado en estonio (et) y mantiene inglés (en), con la variante de Võro (vro) declarada en los metadatos. Es relevante porque, según la evaluación publicada por sus autores, lidera IFEval-et con 0,7916 de precisión estricta a nivel de instrucción, por delante de modelos mucho mayores como Kimi-K2-Instruct (0,7891) o DeepSeek-V3.2 (0,7221), y ocupa el segundo puesto en IFEval-en con 0,9184.

La relevancia práctica radica en que ofrece rendimiento de nivel frontera en seguimiento de instrucciones en una lengua de bajos recursos, con pesos abiertos bajo licencia Llama 3.1 Community License y compatibilidad con el ecosistema transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only), derivada de Llama-3.1-70B |
| Parametros totales | 70.553.706.496 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama-3.1-70B soporta 128.000 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el repo publica pesos safetensors en precision completa (141,1 GB) |
| Idiomas soportados | estonio (et), ingles (en); vro (Võro) declarado en los metadatos de la model card |
| Licencia | Llama 3.1 Community License Agreement |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer causal de Llama-3.1-70B, sin cambios estructurales documentados en la informacion disponible. El proceso consta de tres fases: preentrenamiento continuado sobre aproximadamente 60.000 millones de tokens partiendo de meta-llama/Llama-3.1-70B, lo que produce la base tartuNLP/Llama-3.1-EstLLM-70B-0826; ajuste supervisado (SFT) sobre esa base; y optimizacion directa de preferencias (DPO) para alinear el comportamiento conversacional.

No se detalla en la informacion proporcionada la composicion exacta del corpus de preentrenamiento continuado, ni el numero de ejemplos de SFT o de pares de preferencia usados en DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o modos de razonamiento extendido. La model card incluye una plantilla de chat (`apply_chat_template`) y recomienda temperatura 0,4 y `eos_token_id` del tokenizer para detener la generacion al final de la respuesta del asistente.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat.
- Seguimiento de instrucciones complejas, con resultados destacados en IFEval-et (0,7916) e IFEval-en (0,9184).
- Competencia linguistica en estonio: los benchmarks de gramatica (Grammar-et) e inflexion (Inflection-et) se evaluan en modo de opcion multiple, aunque los valores concretos no estan disponibles en la informacion proporcionada.
- Capacidad multilingue limitada a estonio e ingles (mas vro declarado en metadatos).
- Razonamiento y generacion de codigo: no se han publicado resultados especificos en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles; el pipeline es text-generation.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en estonio: el modelo puede gestionar conversaciones multi-turno en estonio con seguimiento estricto de instrucciones (0,7916 en IFEval-et), lo que permite imponer formatos de respuesta, restricciones de longitud y politicas de escalado en un chatbot de soporte para administraciones publicas o empresas estonias.
- Generacion de contenido administrativo y legal en estonio: redaccion de borradores de documentos, resumenes y comunicaciones oficiales, aprovechando su competencia gramatical e inflexional en una lengua con morfologia compleja.
- Traduccion y adaptacion estonio-ingles: el modelo maneja ambos idiomas con buen rendimiento en seguimiento de instrucciones (0,9184 en IFEval-en), adecuado para pipelines de traduccion asistida con control de formato.
- Educacion y tutoria en estonio: generacion de explicaciones, ejercicios y correcciones en estonio, con la posibilidad de fijar plantillas de respuesta mediante la plantilla de chat.
- Procesamiento de lenguaje natural para preservacion del vro: el modelo declara soporte de Võro en los metadatos, lo que permite experimentar con generacion de texto y normalizacion en esta lengua regional de bajos recursos.
- Evaluacion comparativa de modelos para lenguas de bajos recursos: sirve como referencia de alto rendimiento en estonio para investigacion en NLP, dado que los autores publican los conjuntos IFEval-et e IFEval-en.
- Despliegue en entornos con GPU de gran memoria: con 141,1 GB de pesos en precision completa, encaja en infraestructuras con multiples A100/H100 para servir cargas de inferencia en estonio a escala institucional.

## Benchmarks y rendimiento

Los datos publicados por los autores corresponden a evaluacion generativa con temperatura 0 y plantilla de prompt comun para todos los modelos. Se reporta precision estricta a nivel de instruccion en IFEval.

| Modelo | Parametros | IFEval-et | IFEval-en |
|---|---|---|---|
| moonshotai/Kimi-K2-Instruct | no disponible | 0,7891 | no disponible |
| deepseek-ai/DeepSeek-V3.2 | no disponible | 0,7221 | no disponible |
| deepseek-ai/DeepSeek-V3-0324 | no disponible | 0,7171 | no disponible |
| mistralai/Mistral-Large-3-675B-Instruct-2512 | 675B | 0,7097 | no disponible |
| meta-llama/Llama-3.1-405B-Instruct | 405B | 0,7159 | no disponible |
| Qwen/Qwen2.5-72B-Instruct | 72B | 0,7407 | 0,8843 |
| meta-llama/Llama-3.3-70B-Instruct | 70B | 0,7705 | 0,9281 |
| meta-llama/Llama-3.1-70B-Instruct | 70B | 0,6836 | 0,8904 |
| tartuNLP/Llama-3.1-EstLLM-70B-Instruct-1126 | 70B | 0,7916 | 0,9184 |
| tartuNLP/Llama-3.1-EstLLM-70B-Instruct-0826 | 70B | 0,7581 | 0,9147 |
| swiss-ai/Apertus-70B-Instruct-2509 | 70B | 0,5993 | 0,5993 |
| google/gemma-3-27b-it | 27B | 0,7655 | 0,8660 |
| utter-project/EuroLLM-22B-Instruct-2512 | 22B | 0,6414 | 0,8210 |
| google/gemma-3-12b-it | 12B | 0,7556 | 0,8526 |
| utter-project/EuroLLM-9B-Instruct-2512 | 9B | 0,5571 | 0,7564 |
| utter-project/EuroLLM-9B-Instruct | 9B | 0,5397 | 0,7004 |
| mistralai/Ministral-3-8B-Instruct-2512 | 8B | 0,4888 | 0,6845 |
| swiss-ai/Apertus-8B-Instruct-2509 | 8B | 0,5484 | 0,7808 |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 0,3797 | 0,8106 |
| tartuNLP/Llama-3.1-EstLLM-8B-Instruct-1125 | 8B | 0,6141 | 0,8173 |
| tartuNLP/Llama-3.1-EstLLM-8B-Instruct-0825 | 8B | 0,5174 | 0,7527 |
| BSC-LT/salamandra-7b-instruct-2606 | 7B | 0,6464 | 0,7588 |
| BSC-LT/salamandra-7b-instruct | 7B | 0,5195 | 0,3289 |
| tartuNLP/Llammas | no disponible | 0,3524 | 0,4373 |
| Qwen/Qwen2.5-7B-Instruct | 7B | 0,4988 | 0,7954 |
| CohereLabs/tiny-aya-global | no disponible | 0,6687 | no disponible |

En la tabla original, la mejor puntuacion de cada columna aparece en negrita y la segunda en negrita cursiva. El modelo evaluado obtiene 0,7916 en IFEval-et (mejor puntuacion de la tabla) y 0,9184 en IFEval-en (segunda mejor, solo por detras de Llama-3.3-70B-Instruct con 0,9281). La model card indica ademas que existen evaluaciones de opcion multiple (Grammar-et, Inflection-et y Winogrande-et en 3-shot), pero los valores no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: la model card indica que la carga con `transformers` en precision completa requiere mas de 140 GB de VRAM (el repositorio ocupa 141,1 GB en safetensors).
- GPU recomendadas: configuraciones multi-GPU con A100 80 GB, H100 80 GB o equivalentes; con 141 GB de pesos se necesitan al menos dos A100/H100 de 80 GB para cargar el modelo sin cuantizar.
- GPU de consumo: no cabe en GPUs de consumo (RTX 4090 con 24 GB) en precision completa; seria necesario cuantizar a 4 bits o inferior, aunque no se documentan cuantizaciones oficiales en la informacion disponible.
- Opciones de despliegue: transformers con `device_map="auto"`, text-generation-inference (el modelo esta etiquetado como endpoints_compatible y text-generation-inference). No se mencionan soportes especificos para vLLM, llama.cpp u Ollama en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval-et | IFEval-en | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tartuNLP/Llama-3.1-EstLLM-70B-Instruct-1126 | 70B | no disponible | 0,7916 | 0,9184 | Llama 3.1 Community | Hugging Face (tartuNLP) |
| meta-llama/Llama-3.1-70B-Instruct | 70B | 128.000 tokens (segun Llama 3.1) | 0,6836 | 0,8904 | Llama 3.1 Community | Hugging Face (meta-llama) |
| meta-llama/Llama-3.3-70B-Instruct | 70B | 128.000 tokens (segun Llama 3.3) | 0,7705 | 0,9281 | Llama 3.3 Community | Hugging Face (meta-llama) |
| Qwen/Qwen2.5-72B-Instruct | 72B | no disponible | 0,7407 | 0,8843 | Qwen License | Hugging Face (Qwen) |
| utter-project/EuroLLM-22B-Instruct-2512 | 22B | no disponible | 0,6414 | 0,8210 | no disponible | Hugging Face (utter-project) |

Frente al Llama-3.1-70B-Instruct original, el modelo de TartuNLP mejora en +0,1080 puntos en IFEval-et y +0,0280 en IFEval-en. Frente a Llama-3.3-70B-Instruct, gana en estonio (+0,0211) pero pierde ligeramente en ingles (-0,0097). Frente a Qwen2.5-72B-Instruct, supera en ambos idiomas (+0,0509 en et y +0,0341 en en).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al derivar de Llama-3.1-70B hereda los sesgos del modelo base.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad o factualidad en la informacion disponible; el modelo es un LM causal y puede generar contenido incorrecto.
- Limitaciones de contexto o idioma: la longitud de contexto no se especifica en la model card; los idiomas soportados son estonio e ingles (con vro declarado en metadatos), por lo que el rendimiento en otras lenguas no esta garantizado.
- Restricciones de licencia: Llama 3.1 Community License Agreement, que impone condiciones de uso, atribucion y restricciones para empresas con mas de 700 millones de usuarios mensuales, ademas de la politica de uso aceptable de Llama.
- Caveat de evaluacion: los autores advierten que todos los modelos se evaluaron con la misma plantilla de prompt para comparabilidad, por lo que las puntuaciones pueden no reflejar el mejor rendimiento posible de cada modelo.
- Requisitos de despliegue: mas de 140 GB de VRAM en precision completa, lo que excluye GPUs de consumo sin cuantizacion adicional no documentada.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento extendido, por lo que no deben asumirse en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tartuNLP/Llama-3.1-EstLLM-70B-Instruct-1126
- Modelo base (preentrenamiento continuado): https://huggingface.co/tartuNLP/Llama-3.1-EstLLM-70B-0826
- Modelo original Llama 3.1 70B: https://huggingface.co/meta-llama/Llama-3.1-70B
- Organizacion TartuNLP: https://huggingface.co/tartuNLP
- Organizacion TalTechNLP: https://huggingface.co/TalTechNLP
- Dataset IFEval-et: https://huggingface.co/datasets/tartuNLP/ifeval_et
- Dataset IFEval-en: https://huggingface.co/datasets/tartuNLP/ifeval_en
- Dataset Grammar-et: https://huggingface.co/datasets/TalTechNLP/grammar_et
- Dataset Inflection-et: https://huggingface.co/datasets/TalTechNLP/inflection_et (enlace parcial en la model card)
- Paper (arXiv): https://arxiv.org/abs/2603.02041
