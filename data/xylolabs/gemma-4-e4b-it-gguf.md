# Xylolabs/gemma-4-E4B-it-GGUF

## Resumen

Gemma 4 E4B IT GGUF es la versión cuantizada en formato GGUF del modelo google/gemma-4-E4B-it, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer de 7.518.069.290 parámetros (aproximadamente 7,5 mil millones) desarrollado por Google, afinado para instrucciones (IT) y orientado a generación de texto conversacional. Esta conversión elimina las torres de visión y audio del modelo original, por lo que se distribuye únicamente como modelo de lenguaje.

La relevancia de esta ficha radica en que ofrece un conjunto amplio de cuantizaciones (desde IQ2_M de 3,55 GB hasta Q6_K de 7,07 GB) con métricas de fidelidad respecto a BF16 publicadas por el autor, lo que permite elegir el equilibrio entre tamaño y precisión con datos objetivos. El repositorio incluye un fichero imatrix para cuantización asistida y tablas de rendimiento medidas en hardware concreto.

La licencia es Apache 2.0 y los idiomas declarados son inglés y coreano. El contexto máximo indicado en las tablas de hardware del autor es de 128K tokens. La información disponible no detalla la arquitectura interna del modelo base más allá de su naturaleza transformer ni los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base google/gemma-4-E4B-it); no se detalla la variante interna |
| Parametros totales | 7.518.069.290 (dato real de safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K tokens (según tablas de hardware del autor) |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_M, Q2_K, IQ2_M |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, release b12531 o posterior) |

## Arquitectura y entrenamiento

El modelo base es un transformer de aproximadamente 7,5 mil millones de parámetros afinado para instrucciones. La model card de esta conversión no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos corresponden a la documentación del modelo original de Google, que no forma parte de la información proporcionada. Tampoco se especifica si el modelo base emplea mezcla de expertos u otra variante arquitectónica.

La innovación técnica destacable de esta publicación es el proceso de cuantización: Xylolabs ha generado las cuantizaciones con un fichero imatrix propio (gemma-4-E4B-it.imatrix, 8,89 MB) y ha publicado métricas de divergencia KL y acuerdo top-1 frente a BF16 sobre WikiText-2, conversaciones retenidas del chat template y un conjunto held-out. Además, se han omitido explícitamente las torres de visión y audio del modelo original, de modo que esta conversión es solo de texto. El modelo soporta un modo de razonamiento que puede desactivarse pasando `--chat-template-kwargs '{"enable_thinking":false}'` a llama.cpp.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat propia (requiere `--jinja` en llama.cpp).
- Modo de razonamiento (thinking) activable o desactivable mediante parámetros de plantilla de chat.
- Conversión solo de texto: no incluye visión ni audio, aunque el modelo base original sí dispusiera de esas torres.
- Idiomas: inglés y coreano según los metadatos del autor.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de contexto largo de hasta 128K tokens según las tablas de hardware publicadas.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni flujos de agentes multi-paso.

## Casos de uso

- Asistente conversacional local: el modelo puede mantener diálogos multi-turno en inglés o coreano con una ventana de hasta 128K tokens, adecuado para desplegar un chatbot privado en una estación de trabajo con una sola GPU de 24 GB usando Q6_K.
- Procesamiento de documentos largos: con 128K de contexto, permite resumir o extraer información de contratos, informes o transcripciones extensas sin fragmentación agresiva, ejecutándose en local con llama-server.
- Generación de texto en dispositivos de borde: la cuantización Q4_K_M (4,98 GB) permite ejecución en hardware con memoria limitada; el autor reporta 24,48 tok/s de generación en un iPad Air M4 de 12 GB con PocketPal.
- Despliegue en infraestructura sin GPU dedicada: las variantes IQ2_M (3,55 GB) y Q2_K (3,64 GB) caben en sistemas con poca memoria, a costa de una fidelidad menor (top-1 del 85-88 % frente a BF16).
- Servicio de inferencia autoalojado: mediante llama-server con `--jinja` y `-ngl 99`, se puede exponer una API compatible con endpoints en una H100 o B200 con el fichero Q6_K y contexto completo.
- Experimentación e investigación en cuantización: la publicación incluye imatrix y métricas KL y top-1 por fichero, lo que facilita estudios comparativos sobre el impacto de la cuantización en modelos de ~7,5B.
- Prototipado de aplicaciones en coreano: al declarar soporte de coreano, sirve para pruebas de asistentes o generación de contenido en ese idioma, aunque no se aportan evaluaciones específicas de calidad por idioma.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización frente a BF16 (divergencia KL y acuerdo top-1), no benchmarks de tareas como MMLU o HumanEval. No se han publicado resultados de benchmarks de capacidad en la información disponible.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| IQ2_M | 3,545 GB | 0,145291 | 85,123 % | 0,120633 | 88,990 % | 0,138921 | 87,559 % |
| Q2_K | 3,643 GB | 0,116908 | 86,627 % | 0,097999 | 90,284 % | 0,114853 | 88,618 % |
| IQ3_M | 3,717 GB | 0,101507 | 87,417 % | 0,086792 | 90,873 % | 0,104041 | 89,147 % |
| Q3_K_M | 4,058 GB | 0,064535 | 89,745 % | 0,061062 | 91,863 % | 0,061970 | 91,382 % |
| IQ4_XS | 4,715 GB | 0,027604 | 93,299 % | 0,027729 | 94,676 % | 0,026384 | 94,304 % |
| Q4_K_S | 4,845 GB | 0,027684 | 93,275 % | 0,023422 | 95,078 % | 0,024669 | 94,627 % |
| Q4_K_M | 4,977 GB | 0,022757 | 94,020 % | 0,020117 | 95,412 % | 0,019967 | 95,020 % |
| Q5_K_S | 5,405 GB | 0,014282 | 95,020 % | 0,011529 | 96,343 % | 0,012316 | 96,098 % |
| Q5_K_M | 5,482 GB | 0,013250 | 95,319 % | 0,010749 | 96,578 % | 0,011395 | 96,255 % |
| Q6_K | 7,073 GB | 0,005638 | 96,961 % | 0,004307 | 98,108 % | 0,004469 | 97,549 % |

Velocidad medida por el autor:

| Hardware | Runtime | Fichero | Prompt processing | Generación | Contexto | Fecha |
|---|---|---|---:|---:|---:|---|
| iPad Air 13" M4, 12 GB | PocketPal 1.24.0 (llama.cpp b12292), Metal | Q4_K_M | 516,85 tok/s (pp512) | 24,48 tok/s (tg128) | profundidad 0, batch 1 | 2026-11-28 |

## Requisitos de hardware

- VRAM estimada: entre 3,55 GB (IQ2_M) y 7,07 GB (Q6_K) solo para los pesos; hay que sumar la memoria del contexto KV, que crece con la ventana utilizada.
- GPU recomendadas por el autor: RTX 4090 o RTX 3090 (24 GB) con Q6_K y 128K de contexto; RTX 5090 (32 GB); RTX 6000 Ada o 2 x 24 GB (48 GB); H100 (80 GB); RTX PRO 6000 Blackwell (96 GB); H200 (141 GB); B200 (192 GB); B300 (288 GB).
- Cabe en GPU de consumo: sí, desde tarjetas de 24 GB con Q6_K; con cuantizaciones Q4_K_M o inferiores es viable en equipos con menos VRAM, y el autor demuestra ejecución en un iPad Air M4 con 12 GB de memoria unificada.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y Mac Studio M5 Ultra (256 GB y 512 GB) aparecen en la tabla del autor con Q6_K y 128K de contexto.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server) con la release b12531 o posterior; compilación con `-DGGML_CUDA=ON` para GPU NVIDIA; PocketPal en iOS. No se documentan otras opciones como vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: única medición publicada, 516,85 tok/s de procesamiento de prompt y 24,48 tok/s de generación en iPad Air M4 con Q4_K_M. No hay mediciones en GPU en la información disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de capacidad ni de especificaciones de modelos alternativos en la información proporcionada, por lo que no es posible establecer una comparativa rigurosa con otros modelos de la misma categoría.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma 4 E4B IT GGUF (Xylolabs) | 7,52 B | 128K | Apache 2.0 | GGUF | Solo texto; 10 cuantizaciones; métricas KL publicadas |
| Alternativas de ~7B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo base es de Google y esta conversión solo redistribuye pesos cuantizados; las limitaciones de sesgo y alucinación del modelo original se heredan y no se documentan en esta model card.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se aportan evaluaciones de veracidad.
- Solo idiomas inglés y coreano declarados; el rendimiento en castellano no está evaluado y no debe asumirse.
- Esta conversión omite las torres de visión y audio: no admite entradas de imagen ni audio aunque el modelo base original las tuviera.
- Las cuantizaciones bajas (IQ2_M, Q2_K) degradan notablemente la fidelidad: acuerdo top-1 del 85-88 % frente a BF16, con divergencia KL de 0,12-0,15 en WikiText-2.
- Requiere llama.cpp b12531 o posterior; versiones anteriores pueden no cargar correctamente el modelo o la plantilla de chat.
- El modo de razonamiento debe desactivarse explícitamente con `--chat-template-kwargs '{"enable_thinking":false}'` si se busca respuesta directa; de lo contrario el modelo puede emitir etiquetas think y razonamiento previo.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del modelo base de Google por si imponen condiciones adicionales.
- No se documentan evaluaciones de tool calling ni de comportamiento en agentes; no se recomienda asumir esas capacidades en producción sin validación propia.
- El repositorio tiene 47,5 GB y 0 likes en el momento de la consulta; es una conversión de terceros, no oficial de Google.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- llama.cpp (release b12531): https://github.com/ggml-org/llama.cpp/tree/b12531
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md dentro del repositorio de Hugging Face
- Licencia: LICENSE dentro del repositorio de Hugging Face
