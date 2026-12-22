# Sunbird/Sunflower-Qwen3.5-9B-GGUF

## Resumen

Sunflower-Qwen3.5-9B-GGUF es la distribucion cuantizada en formato GGUF del modelo Sunflower-Qwen3.5-9B, desarrollado por Sunbird (diciembre de 2026). Se trata de un modelo de texto de 8.953.803.264 parametros orientado a la traduccion entre ingles y 67 lenguas africanas, ademas de frances, con capacidad de seguir instrucciones, responder preguntas y razonar en esos idiomas. La distribucion GGUF esta pensada para llama.cpp y runtimes compatibles en equipos modestos.

La relevancia de esta version radica en que, segun el autor, el modelo de 9B se situa a aproximadamente un punto del modelo Sunflower de 27B en su conjunto de prueba de 67 idiomas, y por delante de otros modelos abiertos evaluados. Al estar cuantizado en GGUF con matrices de importancia (imatrix), permite ejecutar traduccion de calidad en portatiles con 8 GB de memoria, algo poco habitual en un modelo de casi 9.000 millones de parametros con cobertura de decenas de idiomas de bajos recursos.

Esta ficha cubre la version GGUF (solo texto, sin codificador de vision). Para tareas de comprension, matematicas o uso de herramientas, el autor recomienda el modelo de 27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion (Qwen3.5, modelo de atencion hibrida) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de servidor usa `-c 16384` |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0; incluye fichero imatrix (9 MB) |
| Idiomas soportados | 69 en total: ingles, frances y 67 lenguas africanas (afrikaans, zulu, suajili, chichewa, xhosa, pidgin nigeriano, lingala, somali, malgache, igbo, sotho, hausa, luganda, kinyarwanda, tswana, amharique, yoruba, shona, ndebele, kirundi, luo, runyoro, ewe, runyankole, lusoga, acholi, kikuyu, oromo, rukiga, bemba, rutooro, akan, bambara, kabyle, wolof, dagbani, berber, fulani, dinka, etc.) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (los pesos completos en safetensors estan en el repositorio principal) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Qwen3.5, descrita por el autor como un modelo de atencion hibrida. La distribucion GGUF se genero con llama.cpp (commit `c873d17`, diciembre de 2026) a partir del commit `1953a9b` del repositorio principal. Las cuantizaciones Q4_K_M y Q6_K utilizan una matriz de importancia calculada sobre aproximadamente 570.000 tokens de datos propios reservados del proyecto Sunflower, en formato de chat: traducciones e instrucciones en sus lenguas africanas, trazas de razonamiento y llamadas a herramientas.

El autor no detalla en esta model card el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La perplejidad se midio sobre 2.148 frases de prueba reservadas de SALT-68 en todos sus idiomas, con una referencia bf16 de 24,53 y un margen de ±0,38.

## Capacidades

- Traduccion entre ingles y 67 lenguas africanas, ademas de frances; calidad variable segun el idioma (29 idiomas en nivel bueno con chrF medio de 50 o mas, 20 en nivel moderado entre 35 y 50, y 18 en nivel basico por debajo de 35).
- Generacion de texto conversacional e instrucciones en los idiomas soportados.
- Razonamiento con modo de pensamiento (etiquetas think) activable; el autor recomienda desactivarlo para traduccion y mantenerlo para tareas de razonamiento con al menos 2.048 tokens nuevos.
- Llamadas a herramientas (tool calls), segun los datos usados para construir la matriz de importancia.
- Comprension y respuesta a preguntas en los idiomas soportados, aunque el autor remite al modelo de 27B para comprension, matematicas y uso de herramientas.
- Solo texto: el codificador de vision no esta incluido en esta distribucion GGUF.
- Plantilla de chat embebida en los ficheros GGUF, compatible con llama.cpp y servidor compatible con OpenAI (`--jinja`).

## Casos de uso

- Traduccion automatica de documentos y contenido web hacia y desde lenguas africanas: con decodificacion greedy y modo de pensamiento desactivado, el modelo produce traducciones con calidad comparable a la version de 27B en el conjunto de prueba del autor, y puede ejecutarse en un portatil con 8 GB de memoria usando Q4_K_M.
- Localizacion de interfaces y aplicaciones moviles: integrado via `llama-server` con API compatible con OpenAI, permite traducir cadenas de texto en lotes para idiomas como suajili, zulu, hausa o amharique, que estan en el grupo de calidad buena (chrF 50 o superior).
- Atencion al cliente multilingue en mercados africanos: el modelo sigue instrucciones y mantiene conversaciones en los idiomas soportados, lo que permite desplegar un asistente en luganda, kinyarwanda o yoruba sobre hardware modesto.
- Traduccion en entornos con conectividad limitada o requisitos de privacidad: al ser un GGUF ejecutable en local con llama.cpp, se puede desplegar en equipos sin GPU dedicada o en servidores pequenos sin enviar datos a la nube.
- Generacion aumentada por recuperacion (RAG) multilingue: el modelo responde preguntas sobre documentos en lenguas africanas, aunque el autor recomienda el modelo de 27B para tareas de comprension mas exigentes.
- Prototipado de asistentes con llamadas a herramientas en idiomas de bajos recursos: los datos de la matriz de importancia incluyen llamadas a herramientas, por lo que el modelo puede integrarse en flujos agenticos basicos, con la advertencia de que el autor sugiere el 27B para uso de herramientas en produccion.
- Evaluacion e investigacion linguistica: el modelo y su conjunto SALT-68 permiten medir calidad de traduccion por idioma y comparar con otros modelos abiertos, util para proyectos de preservacion linguistica.

## Benchmarks y rendimiento

El autor publica la calidad de traduccion por idioma en el conjunto SALT-68 (chrF medio del modelo en precision completa) y la perplejidad de las cuantizaciones:

| Metrica | Valor |
|---|---|
| Idiomas con chrF medio >= 50 (calidad buena) | 29 |
| Idiomas con chrF medio entre 35 y 50 (calidad moderada) | 20 |
| Idiomas con chrF medio < 35 (calidad basica) | 18 |
| Perplejidad bf16 (SALT-68, 2.148 frases) | 24,53 |
| Perplejidad Q4_K_M | 24,81 (+1,1 %) |
| Perplejidad Q6_K | 24,67 (sin perdida medible) |
| Perplejidad Q8_0 | 24,53 (sin perdida medible) |
| Margen de medicion | ±0,38 |

No se han publicado resultados de benchmarks de proposito general (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q4_K_M 5,7 GB; Q6_K 7,4 GB; Q8_0 9,5 GB (tamanos de fichero; la VRAM real depende del contexto y del runtime).
- El autor indica que Q4_K_M es adecuado para portatiles con 8 GB de memoria.
- GPU recomendadas: no se especifican modelos concretos; el ejemplo de uso emplea `-ngl 99` para descargar todas las capas en GPU. Por tamano, cabe en GPUs consumer como RTX 3060 12 GB, RTX 4070 o RTX 4090 con Q4_K_M o Q6_K; en A100 o H100 sobra capacidad.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server` con API compatible con OpenAI y `--jinja`), y runtimes compatibles con GGUF. Se requiere una version reciente de llama.cpp por la arquitectura Qwen3.5 hibrida; versiones antiguas fallaran al cargar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sunflower-Qwen3.5-9B-GGUF | ~9B | no disponible | Traduccion y conversacion en 67 lenguas africanas | Apache 2.0 | GGUF en Hugging Face |
| Sunflower-Qwen3.8-27B-GGUF | ~27B | no disponible | Mismo enfoque, mejor para comprension, matematicas y herramientas | Apache 2.0 | GGUF en Hugging Face |
| Otros modelos abiertos evaluados por el autor | no disponible | no disponible | no disponible | no disponible | no disponible |

El autor afirma que el 9B se situa a aproximadamente un punto del 27B en su conjunto de prueba de 67 idiomas y por delante de otros modelos abiertos evaluados, pero no identifica esos modelos ni publica sus cifras en la informacion disponible.

## Limitaciones y advertencias

- Calidad de traduccion desigual: 18 idiomas estan en nivel basico (chrF por debajo de 35), incluidos alur, kakwa, karamojong, dagbani, berber, ma'di, fulani, dinka, lendu, luhya, kalenjin, kanuri y pokot. El autor recomienda que un hablante nativo revise la salida antes de confiar en ella.
- Solo texto: no incluye codificador de vision; no admite tareas de imagen.
- Para comprension, matematicas y uso de herramientas el autor recomienda el modelo de 27B, lo que sugiere limitaciones en estas tareas en la version de 9B.
- Requiere una version reciente de llama.cpp por la arquitectura Qwen3.5 hibrida; runtimes que empaquetan versiones antiguas fallaran al cargar los ficheros.
- Riesgo de alucinacion: no se detalla en la informacion disponible, pero es inherente a los modelos de lenguaje; conviene validar en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios.
- La cuantizacion Q4_K_M introduce una perdida de perplejidad del 1,1 % frente a bf16; para maxima fidelidad usar Q6_K, Q8_0 o los pesos safetensors.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Sunbird/Sunflower-Qwen3.5-9B-GGUF
- Repositorio principal (safetensors): https://huggingface.co/Sunbird/Sunflower-Qwen3.5-9B
- Modelo de 27B en GGUF: https://huggingface.co/Sunbird/Sunflower-Qwen3.8-27B-GGUF
- Los resultados de busqueda web no contienen enlaces relevantes al modelo (los resultados sobre "Sunbird" corresponden a software no relacionado: Mozilla Sunbird, Sunbird DCIM y plugins de Discord).
