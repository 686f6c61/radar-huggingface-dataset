# ProKope-AI/ProKope-4B-Eagle-Eye

## Resumen

ProKope-4B-Eagle-Eye es un modelo vision-language multimodal de 4.539 millones de parametros (aproximadamente 4,54 B) desarrollado por ProKope-AI, disenado especificamente para tareas de OCR y parsing de documentos. Se distribuye en formato transformers/safetensors bajo la arquitectura identificada como `qwen3_5` en los metadatos de Hugging Face, lo que sugiere una base derivada de la familia Qwen 3.5 adaptada a un pipeline de imagen-texto.

El modelo se orienta a la extraccion estructurada de informacion a partir de imagenes de documentos, con evaluaciones publicadas en los benchmarks olmOCR-Bench y Parse-Bench. Soporta nueve idiomas (ingles, frances, aleman, espanol, chino, japones, coreano, ruso y arabe), lo que lo hace adecuado para flujos documentales multilingues.

Su relevancia actual radica en la combinacion de un tamano contenido (4,5 B de parametros, repo de 9,1 GB) con capacidades multimodales de parsing documental, lo que permite despliegues en infraestructura moderada. El acceso esta restringido (gated) y la licencia es propietaria (`prokope-proprietary`), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language basada en `qwen3_5` (transformers) |
| Parametros totales | 4.539.265.536 (~4,54 B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, fr, de, es, zh, ja, ko, ru, ar |
| Licencia | prokope-proprietary (licencia propietaria, acceso gated) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo emplea una arquitectura vision-language construida sobre la base `qwen3_5`, con pipeline `image-text-to-text`. Esto implica un codificador visual acoplado a un modelo de lenguaje para procesar imagenes de documentos y generar texto estructurado. No se han publicado detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o mecanismos de atencion lineal. La unica evidencia de evaluacion son los resultados en olmOCR-Bench y Parse-Bench, que apuntan a un entrenamiento orientado al parsing de documentos y OCR.

## Capacidades

- Generacion de texto a partir de imagenes (image-text-to-text) con enfasis en documentos.
- OCR y parsing de documentos estructurados (etiqueta `document-parsing`).
- Evaluacion publicada en olmOCR-Bench y Parse-Bench.
- Soporte multilingue en nueve idiomas: ingles, frances, aleman, espanol, chino, japones, coreano, ruso y arabe.
- Modo conversacional (etiqueta `conversational`).
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de audio o thinking mode: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de facturas y recibos: el modelo puede extraer campos estructurados (importes, fechas, emisores) de imagenes de facturas, aprovechando su entrenamiento especifico en document-parsing y su evaluacion en Parse-Bench.
- Extraccion de datos de formularios multilingues: con soporte para nueve idiomas, es adecuado para procesar formularios en espanol, frances, aleman, chino o arabe dentro de un mismo flujo documental.
- Procesamiento de documentos escaneados en archivos historicos: su capacidad de OCR permite convertir imagenes de documentos en texto estructurado para indexacion y busqueda posterior.
- Automatizacion de ingestion documental en pipelines RPA: al ser compatible con endpoints de Hugging Face y transformers, puede integrarse como paso de extraccion en flujos de automatizacion de back-office.
- Analisis de documentos tecnicos y manuales: el modelo puede extraer tablas y secciones de manuales escaneados para alimentar bases de conocimiento internas.
- Clasificacion y enrutamiento de correspondencia: dado su modo conversacional, puede analizar imagenes de cartas o comunicaciones y generar respuestas o categorizaciones en varios idiomas.
- Extraccion de datos de documentos de identidad o contratos: util para verificacion documental en procesos KYC, siempre que la licencia propietaria lo permita en el caso de uso concreto.

## Benchmarks y rendimiento

Los metadatos indican evaluacion en olmOCR-Bench y Parse-Bench, pero no se han publicado los valores numericos concretos en la informacion disponible.

| Benchmark | Resultado |
|---|---|
| olmOCR-Bench | No disponible |
| Parse-Bench | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa por tamano (4,54 B de parametros), en precision FP16 se requeririan aproximadamente 9-10 GB de VRAM; en cuantizacion de 8 bits, alrededor de 5-6 GB; en 4 bits, alrededor de 3-4 GB. Estos calculos son estimaciones genericas y no proceden de la documentacion del modelo.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; por tamano, seria plausible en GPUs de 16-24 GB en cuantizacion, pero no hay datos oficiales.
- Opciones de despliegue: transformers (libreria declarada) y endpoints de Hugging Face (`endpoints_compatible`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento numerico del modelo ni de comparativas publicadas en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ProKope-4B-Eagle-Eye | ~4,54 B | No disponible | prokope-proprietary | Gated en Hugging Face |
| Alternativas de OCR/vision-language | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia propietaria (`prokope-proprietary`): el uso comercial esta sujeto a las condiciones de la licencia, que deben revisarse antes de cualquier despliegue en produccion.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face para descargar los pesos, lo que anade friccion a la integracion.
- Riesgo de alucinacion: como todo modelo generativo multimodal, puede producir texto plausible pero incorrecto al extraer campos de documentos; se recomienda validacion posterior en flujos criticos.
- Longitud de contexto no documentada: se desconoce el limite de tokens, lo que dificulta planificar el procesamiento de documentos extensos.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de idioma: aunque declara nueve idiomas, no se detalla el nivel de rendimiento por idioma.
- Caveat de produccion: la ausencia de datos de cuantizacion, latencia y throughput obliga a realizar pruebas propias antes de dimensionar infraestructura.

## Enlaces

- Hugging Face: https://huggingface.co/ProKope-AI/ProKope-4B-Eagle-Eye
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
