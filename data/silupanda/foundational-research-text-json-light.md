# silupanda/foundational-research-text-json-light

## Resumen

`foundational-research-text-json-light` es un adaptador rsLoRA sobre el modelo multimodal Gemma 4 E4B (en su variante instruct, `unsloth/gemma-4-E4B-it`) desarrollado por el autor independiente silupanda. Su proposito es convertir imagenes de documentos —impresos, manuscritos, fotografiados con movil, fax, sellados, con letra pequena, rotados o escaneos ruidosos— en un objeto JSON estricto de ocho claves con esquema validado. Resuelve el problema de la extraccion estructurada fiable en pipelines documentales, donde la salida debe ser parseable sin postprocesado.

Tecnicamente es un adaptador de bajo rango (rsLoRA, `r=64`, `alpha=128`, 193,3 M de parametros entrenables, almacenado en BF16 a 368,8 MB) sobre una base de unos 4B de parametros efectivos con capacidades de vision. El entrenamiento combina SFT sobre 13 datasets (2.433 vistas de documento) y una segunda etapa de RL con GRPO sobre documentos dificiles minados, con seis recompensas programaticas. La version v3 elimina la cuantizacion 4-bit del entrenamiento y duplica la densidad de tokens visuales (560 a 1.120 tokens a 1280 px).

Es relevante porque demuestra que un adaptador pequeno sobre un modelo abierto puede alcanzar JSON estricto al 100% y F1 suave cercano al 95% en un benchmark de 65 documentos de 13 fuentes, sin necesidad de fallback a decodificacion restringida (XGrammar). Esta publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador rsLoRA (PEFT) sobre transformer multimodal Gemma 4 E4B (vision + lenguaje) |
| Parametros totales | No disponible (base Gemma 4 E4B; adaptador con 193,3 M entrenables) |
| Parametros activos | No disponible (la base E4B sugiere arquitectura con parametros efectivos; no confirmado en la informacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Entrenado y almacenado en BF16; no se documentan otras cuantizaciones del adaptador |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); libreria `peft` |

## Arquitectura y entrenamiento

El modelo es un adaptador rsLoRA aplicado sobre todas las capas de vision, proyeccion multimodal y lenguaje de Gemma 4 E4B. La version v3 entrena en BF16 completo (sin QLoRA 4-bit), con `r=64`, `alpha=128`, 193,3 M de parametros entrenables y 1.120 tokens visuales de alta densidad a 1280 px (frente a 560 en versiones anteriores). El SFT cubre 2,0 epocas completas (406 pasos, mejor `eval_loss = 0,0964`) sobre 13 datasets y 2.433 vistas, incluyendo facturas, recibos, formularios manuscritos, lineas IAM, formularios FUNSD, GNHK y un conjunto de datos sinteticos de estres (fax, escaneos degradados, tablas con lineas, documentos sellados, letra pequena, texto rotado, totales de factura). Se aplican aumentaciones de perspectiva y grano de papel.

La segunda etapa usa GRPO con minado de casos dificiles: 42 documentos de entrenamiento con F1 medio de 0,7098 mas 16 anclas, 24 pasos de RL estables (11,88 minutos en una L4) y seis recompensas programaticas (JSON/esquema, F1 exacta y suave, digitos e identificadores exactos, completitud de filas de tabla, reconciliacion aritmetica fila-total y anti-duplicacion de columnas). Se emplea `GRPO_BETA=0.0`, `G=4` y 0% de truncamiento. La etapa GRPO mejora a la SFT en todas las fuentes manuscritas y mixtas (por ejemplo, +3,39 pp en formularios fax y +0,86 pp en escritura manuscrita de movil GNHK) sin regresion en documentos impresos. La decodificacion es greedy de una sola pasada, sin fallback a XGrammar.

## Capacidades

- Extraccion de JSON estricto con un esquema fijo de ocho claves (document_type, writing_style, title, fields, line_items, checkboxes, signatures, handwritten_notes).
- Reconocimiento de texto impreso y manuscrito, incluida escritura cursiva (IAM) y formularios rellenados a mano.
- Procesamiento de documentos fotografiados con movil, fax, escaneos degradados, documentos sellados, letra muy pequena (5-6 pt) y texto rotado o en margenes.
- Extraccion de tablas con lineas de rejilla complejas y reconciliacion aritmetica de subtotales, depositos e importes a pagar.
- Clasificacion del estilo de escritura (impreso, manuscrito o mixto) con el 100% de acierto en el benchmark de 65 documentos.
- Deteccion de casillas de verificacion y firmas.
- Salida conversacional multimodal (pipeline `image-text-to-text`).
- Cumplimiento estricto de esquema sin necesidad de decodificacion restringida (0/65 fallbacks XGrammar).
- No se documenta soporte de tool calling, agentes ni modo de razonamiento explicito.

## Casos de uso

- Digitalizacion de facturas y recibos: el modelo mapea la imagen a JSON con campos, lineas de pedido y totales, adecuado para contabilidad automatizada gracias a la reconciliacion aritmetica fila-total entrenada.
- Procesamiento de formularios manuscritos: formularios KYC, admision de pacientes y notas manuscritas se convierten en `fields`, `checkboxes` y `handwritten_notes` con F1 suave del 98,56% en formularios manuscritos del benchmark.
- Digitalizacion de faxes y escaneos degradados: el entrenamiento sintetico con fax, malos escaneos y grano de papel permite extraer datos de documentos de baja calidad sin preprocesado agresivo.
- Tramitacion de documentacion con sellos y letra pequena: los datasets de estres de sellos solapados y letra de 5-6 pt permiten procesar contratos y escrituras con anotaciones al margen.
- Extraccion de tablas financieras: las recompensas de completitud de filas y anti-duplicacion de columnas lo hacen adecuado para tablas con lineas de rejilla complejas en informes y extractos.
- Automatizacion de intake documental en back office: la salida JSON estricta y el 100% de adherencia al esquema permiten insertar el resultado directamente en una base de datos o cola de mensajes sin parseo adicional.
- Clasificacion y enrutado de documentos: el campo `document_type` y `writing_style` permiten dirigir cada imagen al pipeline correspondiente (impreso frente a manuscrito, factura frente a formulario).

## Benchmarks y rendimiento

Benchmark principal de 25 documentos retenidos identicos:

| Metrica | Base Gemma 4 E4B | v2 SoTA | v3 final (SFT + GRPO) |
|---|---|---|---|
| JSON estricto | 100,0% | 100,0% | 100,0% (0/25 fallbacks) |
| Adherencia al esquema | 100,0% | 100,0% | 100,0% |
| Acierto estilo de escritura | 72,0% | 100,0% | 100,0% |
| F1 exacta global de slots | 41,36% | 77,33% | 77,52% |
| F1 suave (OCR) global | 55,52% | 88,93% | 92,32% |
| F1 suave impresos | 67,66% | 96,03% | 96,49% |
| F1 suave manuscritos | 52,47% | 97,51% | 98,56% |
| F1 suave FUNSD (formularios escaneados mixtos) | 37,35% | 57,55% | 71,48% |

Benchmark extendido de 65 documentos y 13 fuentes (v3): 100,0% JSON estricto, esquema y estilo de escritura; 95,39% F1 suave global; 85,70% F1 exacta global; 98,80% en documentos impresos. En el benchmark de 45 documentos de v2 con oro corregido: 93,50% F1 suave y 79,67% F1 exacta en tablas. No se aportan resultados de MMLU, HumanEval ni GSM8K, que quedan fuera del alcance de esta ficha.

## Requisitos de hardware

- El adaptador pesa 368,8 MB en BF16; el modelo base Gemma 4 E4B debe cargarse aparte.
- VRAM estimada: no disponible de forma explicita; el entrenamiento se realizo en una NVIDIA L4 (24 GB) en BF16, lo que sugiere que la inferencia en BF16 cabe en GPUs de 24 GB o mas.
- GPUs recomendadas: L4, A100, H100 para produccion; una RTX 4090 (24 GB) deberia poder alojar la base en BF16 o cuantizada, aunque no se confirma en la model card.
- Cabe en GPU de consumo: probable en RTX 3090/4090 con cuantizacion de la base; no confirmado.
- Despliegue: compatible con el ecosistema PEFT/Hugging Face Transformers; se menciona Unsloth para entrenamiento y XGrammar como opcion de decodificacion restringida (no necesaria). No se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la decodificacion es greedy de una sola pasada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| foundational-research-text-json-light | Adaptador 193,3 M sobre Gemma 4 E4B | No disponible | Documento a JSON estricto | Apache 2.0 | Hugging Face |
| Donut (naver-clova-ix) | ~200 M | No disponible | Documento a JSON (OCR-free) | MIT | Hugging Face |
| Pix2Struct / MatCha | ~282 M / ~282 M | No disponible | Comprension de documentos | Apache 2.0 | Hugging Face |
| Gemma 4 E4B base | ~4B efectivos | No disponible | Multimodal general | Gemma license | Hugging Face |

La comparacion cuantitativa con Donut o Pix2Struct no esta disponible en la informacion proporcionada; los benchmarks del autor solo comparan contra la base Gemma 4 E4B y versiones previas del propio adaptador.

## Limitaciones y advertencias

- El esquema de salida es fijo de ocho claves; no admite esquemas personalizados sin reentrenamiento.
- Los benchmarks se basan en conjuntos retenidos de 25, 45 y 65 documentos, tamanos reducidos que limitan la significacion estadistica.
- No se documentan los idiomas soportados; el entrenamiento usa datasets mayoritariamente en ingles (CORD, FUNSD, IAM), por lo que el rendimiento en castellano no esta validado.
- Riesgo de alucinacion en campos no visibles o ilegibles no cuantificado en la model card.
- No se reportan sesgos demograficos ni de otro tipo; al ser un modelo de extraccion, el riesgo principal es la sustitucion o invencion de valores.
- Licencia Apache 2.0 para el adaptador, pero el uso esta sujeto tambien a los terminos del modelo base Gemma 4 E4B.
- El autor declara que el lanzamiento es a titulo personal y no representa a su empleador.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines agenticos sin capa externa.
- La longitud de contexto no esta publicada, lo que impide garantizar el procesamiento de documentos multipagina.

## Enlaces

- Hugging Face: https://huggingface.co/silupanda/foundational-research-text-json-light
- Codigo de entrenamiento, notebooks y registro de auditoria: https://github.com/SiluPanda/foundational-research/tree/main/text-json-light
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it
