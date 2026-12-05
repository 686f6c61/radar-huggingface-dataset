# Xylolabs/medgemma-2-E4B-it-GGUF

## Resumen

MedGemma 2 E4B-it es un modelo multimodal instruccional desarrollado por Google dentro de la familia MedGemma, construido sobre la arquitectura Gemma 4 sin modificaciones estructurales de la base. Esta variante concreta, publicada por Xylolabs, son pesos cuantizados en formato GGUF del checkpoint original `google/medgemma-2-E4B-it`, pensados para su uso en llama.cpp con soporte de vision y audio mediante el fichero `mmproj-BF16.gguf`. El modelo resuelve el problema de desplegar un modelo medico multimodal de tamano contenido en entornos locales, de borde o con recursos limitados.

La relevancia de esta publicacion radica en la combinacion de un modelo especializado en texto e imagen medicos con una ventana de contexto de hasta 128K tokens y una estrategia de cuantizacion que preserva las puertas y proyecciones por capa en BF16 sin perdida, reinvirtiendo el presupuesto de bytes ahorrado en pesos de atencion y FFN de mayor precision. Esto permite obtener ficheros de entre 3,5 GB y 8,6 GB con divergencia KL baja frente a la referencia BF16, algo critico en dominios clinicos donde pequenos errores de representacion pueden afectar a la calidad de la respuesta.

El modelo esta orientado a desarrolladores que construyen aplicaciones sanitarias: comprension de texto medico, pares pregunta-respuesta clinicos, datos EHR basados en FHIR e imagenes de radiologia 2D y 3D. Su licencia HAI-DEF (Health AI Developer Foundations) impone condiciones especificas de uso que deben revisarse antes de cualquier despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E4B densa, sin modificaciones de base) |
| Parametros totales | 7.518.069.290 (checkpoint safetensors); variante E4B con 4B parametros efectivos |
| Parametros activos | No aplica (variante densa; el modelo MoE A4B es una variante distinta) |
| Longitud de contexto | Hasta 128K tokens |
| Tipos de cuantizacion | IQ2_M, Q2_K_XL, IQ3_XXS, Q3_K_XL, Q4_K_XL, Q5_K_XL, Q6_K_XL, Q8_K_XL (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | health-ai-developer-foundations (HAI-DEF Terms of Use) |
| Formato de pesos | GGUF (con `mmproj-BF16.gguf` para vision y audio) |

## Arquitectura y entrenamiento

MedGemma 2 emplea la misma arquitectura transformer decoder-only de Gemma 4, sin cambios en la base. La variante E4B sigue el diseno denso de Gemma 4 E4B, con 4B parametros efectivos y un checkpoint safetensors de aproximadamente 7.500 millones de parametros totales. El componente LLM se post-entrena a partir de Gemma 4 usando un conjunto diverso de datos medicos desidentificados y con licencia: texto medico, pares pregunta-respuesta clinicos, datos EHR basados en FHIR, imagenes de radiologia 2D y 3D e histopatologia. La model card menciona post-entrenamiento sobre el modelo base, aunque no detalla el numero exacto de tokens ni la composicion precisa del dataset ni si se empleo RLHF o DPO de forma explicita.

La innovacion tecnica destacable de esta publicacion GGUF es el metodo de cuantizacion de Xylolabs: cada cuantizacion mantiene las puertas de entrada y proyecciones por capa en BF16 sin perdida (igual que el checkpoint BF16 original, en lugar de expandirlas a F32) y reinvierte el presupuesto de bytes ahorrado en pesos de atencion y FFN de mayor numero de bits. La calibracion se realiza con una matriz de importancia disjunta del conjunto de evaluacion y con Full-Hessian Block-OBS mas Intra-Block GPTQ. El resultado son ficheros que igualan o reducen el tamano de las builds comunitarias comparables manteniendo una divergencia KL menor frente a la referencia BF16.

## Capacidades

- Generacion de texto y razonamiento clinico: el modelo esta post-entrenado para pasar de respuesta pasiva a razonamiento multimodal orientado a flujos de trabajo clinicos reales.
- Comprension de imagen medica: soporta entrada de imagen-texto (pipeline `image-text-to-text`), incluyendo radiologia 2D y 3D e histopatologia.
- Entrada de audio: el fichero `mmproj-BF16.gguf` habilita entrada multimodal de vision y audio en llama.cpp.
- Procesamiento de texto medico y pares pregunta-respuesta clinicos.
- Manejo de datos EHR estructurados basados en FHIR.
- Ventana de contexto larga de hasta 128K tokens, adecuada para historiales clinicos extensos o multiples imagenes en una misma consulta.
- Capacidades conversacionales multi-turno (tag `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia en lectura de radiologia: el modelo puede recibir imagenes 2D o 3D junto con texto clinico y generar descripciones o respuestas contextualizadas, aprovechando su entrenamiento especifico en radiologia e histopatologia. Es adecuado porque ha sido post-entrenado con imagenes medicas reales desidentificadas.
- Resumen de historiales clinicos largos: con 128K tokens de contexto, puede procesar un historial EHR completo basado en FHIR y generar un resumen estructurado para el clinico, reduciendo el tiempo de revision manual.
- Sistemas de pregunta-respuesta clinica: integrado en una aplicacion de soporte a la decision, responde consultas sobre guias, diagnosticos diferenciales o interacciones, apoyandose en su post-entrenamiento sobre pares pregunta-respuesta medicos.
- Despliegue en dispositivos de borde: la variante E4B y las cuantizaciones de 3,5 a 5 GB permiten ejecutar el modelo en portatiles o estaciones de trabajo sin GPU de datacenter, util para entornos rurales o consultas sin infraestructura cloud.
- Triaje asistido en atencion primaria: el modelo puede clasificar y priorizar casos a partir de texto e imagenes, con la ventaja de que las cuantizaciones Q4_K_XL y Q5_K_XL mantienen una divergencia KL muy baja (0,007215 y 0,002097 en WikiText-2) respecto a BF16.
- Procesamiento por lotes de informes medicos: en pipelines de investigacion o auditoria, el modelo puede extraer entidades y relaciones de grandes volumenes de informes, beneficiandose de la compatibilidad con llama.cpp y de la opcion de cuantizacion Q8_K_XL para maxima fidelidad.
- Prototipado local de aplicaciones sanitarias: desarrolladores pueden validar ideas con el fichero IQ2_M (3,5 GB) en hardware modesto antes de escalar a la variante 26B MoE en servidores on-premises.

## Benchmarks y rendimiento

Los datos publicados por Xylolabs miden la fidelidad de la cuantizacion frente a la referencia BF16, no el rendimiento en tareas clinicas. Se evaluan con `llama-perplexity --kl-divergence` sobre WikiText-2 (80x512), chat de Gemma 4 (40x512) y texto retenido (40x512).

| Cuantizacion | Tamano (GB) | KL WikiText-2 | Top-1 WikiText-2 | KL chat | Top-1 chat | KL retenido | Top-1 retenido | 7-Prompt |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| IQ2_M | 3,528 | 0,048707 | 91,34% | 0,032417 | 93,60% | 0,041451 | 92,78% | 5/7 |
| Q2_K_XL | 3,700 | 0,041587 | 92,01% | 0,027424 | 93,91% | 0,037661 | 93,05% | 5/7 |
| IQ3_XXS | 3,740 | 0,040546 | 92,18% | 0,027067 | 93,95% | 0,036624 | 93,01% | 5/7 |
| Q3_K_XL | 4,571 | 0,014728 | 95,13% | 0,010189 | 96,72% | 0,014604 | 95,71% | 5/7 |
| Q4_K_XL | 5,109 | 0,007215 | 96,58% | 0,004763 | 97,41% | 0,006536 | 96,98% | 5/7 |
| Q5_K_XL | 6,639 | 0,002097 | 98,24% | 0,001183 | 98,73% | 0,001839 | 98,39% | 5/7 |
| Q6_K_XL | 7,360 | 0,001316 | 98,46% | 0,000845 | 98,99% | 0,001069 | 98,66% | 5/7 |
| Q8_K_XL | 8,601 | 0,001123 | 98,74% | 0,000634 | 99,13% | 0,000857 | 99,03% | 5/7 |

No se han publicado resultados de benchmarks clinicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas overhead de contexto y del proyector multimodal (`mmproj-BF16.gguf`). Para IQ2_M, unos 3,5 GB de pesos; para Q8_K_XL, unos 8,6 GB.
- GPU recomendadas: RTX 3060 12 GB o superior para cuantizaciones Q4 a Q8; RTX 4090 24 GB para Q8_K_XL con contexto largo; A100 o H100 para despliegues de produccion con contexto de 128K y multiples usuarios concurrentes.
- Cabe en GPU de consumo: si. Las cuantizaciones IQ2_M (3,5 GB), Q2_K_XL (3,7 GB) y Q3_K_XL (4,6 GB) caben en GPUs de 6-8 GB; Q4_K_XL (5,1 GB) y Q5_K_XL (6,6 GB) en GPUs de 8-12 GB; Q8_K_XL (8,6 GB) en GPUs de 12 GB o mas.
- Opciones de despliegue: llama.cpp (soporte nativo de GGUF y del proyector multimodal), Ollama si importa el GGUF, y servidores compatibles con endpoints. vLLM y TGI no estan confirmados en la informacion disponible para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| MedGemma 2 E4B-it (este, GGUF de Xylolabs) | 4B efectivos (7,5B totales en safetensors) | 128K | Texto, imagen, audio | HAI-DEF | GGUF |
| MedGemma 2 26B MoE (A4B) | 26B totales, ~4B activos | 256K | Texto, imagen, audio | HAI-DEF | No disponible en esta publicacion |
| MedGemma 1.5 | No disponible | No disponible | Texto e imagen | HAI-DEF | No disponible |
| MedGemma 1 | No disponible | No disponible | Texto e imagen | HAI-DEF | No disponible |

La comparacion con modelos de proposito general de tamano similar (por ejemplo, Gemma 4 E4B sin post-entrenamiento medico) no esta disponible en la informacion proporcionada. La ventaja diferencial de esta publicacion frente a otras builds GGUF del mismo checkpoint es la metodologia de cuantizacion con KL menor a igual tamano, segun los datos del propio autor.

## Limitaciones y advertencias

- El modelo es una herramienta de asistencia para desarrolladores, no un dispositivo medico. No debe usarse como sustituto del juicio clinico profesional ni para diagnostico autonomo.
- Riesgo de alucinacion: como todo LLM, puede generar afirmaciones medicas incorrectas o inventar referencias; la licencia y la documentacion de Google inciden en la necesidad de validacion humana.
- Sesgos conocidos: no se detallan en la informacion proporcionada; los datos de entrenamiento medico desidentificados pueden no representar a todas las poblaciones.
- Idiomas soportados: no disponibles; se desconoce el alcance multilingue real y el rendimiento fuera del ingles.
- Licencia HAI-DEF: impone terminos especificos de uso, con restricciones que deben revisarse antes de cualquier despliegue comercial o clinico. No es una licencia de codigo abierto permisiva.
- La cuantizacion introduce degradacion respecto a BF16; las variantes de 2-3 bits (IQ2_M, Q2_K_XL, IQ3_XXS) muestran divergencia KL notablemente mayor y un 5/7 en la prueba de 7 prompts, por lo que no son recomendables para uso clinico real.
- El fichero `mmproj-BF16.gguf` es necesario para las entradas de vision y audio; sin el, el modelo funciona solo como texto.
- La informacion sobre tool calling, agentes y modo thinking no esta disponible, por lo que no debe asumirse su soporte en produccion.
- El repo ocupa 87,8 GB e incluye todas las cuantizaciones; conviene descargar solo el fichero necesario.

## Enlaces

- Hugging Face (esta publicacion): https://huggingface.co/Xylolabs/medgemma-2-E4B-it-GGUF
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Coleccion MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- GitHub de Google Health: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigacion: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentacion HAI-DEF: https://developers.google.com/health-ai-developer-foundations/medgemma
- Terminos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Model card de Gemma 4: https://gemma.ai/models/gemma-4/model-card/
- Benchmarks completos de la cuantizacion: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-GGUF/blob/main/BENCHMARKS.md
- Medidas crudas: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-GGUF/blob/main/accuracy-by-size.csv
- Model card de MedGemma 1.5: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1.5
- Model card de MedGemma 1: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1
