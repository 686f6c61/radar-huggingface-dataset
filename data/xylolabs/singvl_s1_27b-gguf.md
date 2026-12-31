# Xylolabs/SingVL_S1_27B-GGUF

## Resumen

SingVL S1 27B GGUF es la versión cuantizada en formato GGUF de SingVL S1 27B, un modelo multimodal de decisión desarrollado por inclusionAI (Xylolabs publica la cuantización) construido sobre Qwen3.5-27B. A diferencia de un modelo generativo al uso, SingVL está diseñado para responder preguntas con etiquetas cerradas sobre texto o JSON y hasta cuatro imágenes, devolviendo una probabilidad para cada opción candidata. Soporta tres modos: selección de opción (choice), probabilidad de una proposición sí/no (noul) y puntuación en una escala ordenada de 2 a 10 niveles (score).

El modelo resuelve un problema concreto: clasificación, enrutamiento, moderación y evaluación con incertidumbre calibrada, en lugar de generación abierta. Puntúa las etiquetas candidatas en la última posición de entrada mediante atención bidireccional completa y Gated DeltaNet (GDN) causal. Con 26.895.998.464 parámetros y ventanas de hasta 65.536 tokens en texto, es relevante ahora porque ofrece alternativas cuantizadas que caben en GPUs de consumo (desde 10,7 GB en Q2_K) manteniendo una fidelidad alta respecto a BF16 (KL de 0,00069 en Q4_K_M).

La cuantización está pensada para llama.cpp e incluye un proyector multimodal mmproj en Q8_0. La licencia es Apache 2.0 y el repositorio ocupa 127,1 GB en total con todas las variantes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Multimodal basada en Qwen3.5-27B con atención bidireccional completa y Gated DeltaNet (GDN) causal |
| Parámetros totales | 26.895.998.464 (26,9 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 65.536 tokens en texto; 10.000 tokens en visión (64–2.304 tokens de imagen) |
| Tipos de cuantización | Q2_K, Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (más BF16 de referencia) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector mmproj en Q8_0 |

## Arquitectura y entrenamiento

SingVL S1 27B es un modelo multimodal de decisión derivado de Qwen3.5-27B. Cada pregunta se codifica como un prompt completo y el modelo puntúa las etiquetas candidatas en la última posición de entrada combinando atención bidireccional completa con Gated DeltaNet (GDN) causal. Admite entradas de texto, JSON y hasta cuatro imágenes. El procesamiento de imagen usa un grid de fusión de 32 píxeles, con 64–2.304 tokens de imagen que equivalen a 65.536–2.359.296 píxeles.

La evaluación pública se realizó con el adaptador Scheme1 v2, BF16 SDPA, un forward pass por pregunta, orden original de candidatos y temperatura 1. No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO. La versión GGUF está cuantizada con imatrix y se recomienda llama.cpp b13681 con `-b` y `-ub` iguales a `-c` para que el prompt quepa en un solo paso.

## Capacidades

- Clasificación con etiquetas candidatas (modo choice): devuelve una probabilidad para cada opción.
- Evaluación de proposiciones sí/no (modo noul): probabilidad de que una afirmación sea verdadera.
- Puntuación en escala ordenada (modo score): 2–10 niveles y nivel esperado base cero.
- Procesamiento multimodal: texto, JSON y hasta cuatro imágenes por pregunta.
- Comprensión de documentos e infografías, OCR y extracción de información de formularios.
- Enrutamiento y atención al cliente: clasificación de intenciones y asignación de equipos.
- Selección de herramientas y function calling (BFCL, ToolRet, API-Bank).
- Moderación de contenido multimodal (Hateful Memes).
- Evaluación de contratos y NLI (ContractNLI, ANLI).
- Capacidad multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo clasifica el mensaje del cliente entre opciones (facturación, envío, soporte técnico) devolviendo probabilidades; con 65.536 tokens de contexto en texto puede incluir historial largo o JSON del pedido.
- Moderación de contenido multimodal: evalúa publicaciones con texto e imágenes (puntuación de 85,33 en Hateful Memes) y devuelve una probabilidad calibrada de que el contenido sea dañino.
- Selección de herramientas en agentes: dado un prompt y un catálogo de funciones, elige la herramienta correcta (97,70 de precisión exacta en BFCL) para pipelines de orquestación.
- Extracción de campos en documentos e infografías: sobre imágenes de facturas o formularios (96,43 en KIE CORD+FUNSD, 99,59 en InfographicVQA) devuelve la etiqueta extraída con probabilidad.
- Evaluación de contratos y cláusulas: verifica si un contrato cumple una cláusula concreta (87,09 macro-F1 en ContractNLI) dentro de flujos legales automatizados.
- Clasificación de intenciones en asistentes de voz o chat: 94,09 macro-F1 en BANKING77 y 97,71 en CLINC150+OOS, adecuado para producción con umbral de confianza.
- Puntuación de calidad en pipelines de datos: usa el modo score para valorar respuestas o anuncios en una escala de 2 a 10 niveles ordenados.
- Automatización de tareas web y agentes (Mind2Web, 96,20) para seleccionar acciones o elementos de interfaz sobre capturas de pantalla.

## Benchmarks y rendimiento

Índice público de decisión (Public Decision Index 0.3):

| Panel | Índice público | Peticiones completadas | Errores de inferencia |
|---|---:|---:|---:|
| Texto | 75,76 | 140.178 | 0 |
| Visión | 84,5116 | 12.210 | 0 |

Resultados de visión (11 benchmarks):

| Benchmark | Precisión | Skill |
|---|---:|---:|
| CV-Bench | 90,33 | 84,05 |
| BLINK | 88,66 | 82,44 |
| RealWorldQA | 87,78 | 80,02 |
| CharXiv | 88,53 | 84,71 |
| InfographicVQA | 99,59 | 99,45 |
| Mind2Web | 96,20 | 94,93 |
| Winoground | 95,75 | 91,50 |
| KIE (CORD+FUNSD) | 96,43 | 94,12 |
| Moderation (Hateful Memes) | 85,33 | 70,65 |
| R-Bench-M | 63,16 | 55,78 |
| MMMU-Pro visión | 62,37 | 56,84 |

Resultados de texto (43 benchmarks; extracto):

| Benchmark | Métrica original | Raw | Skill |
|---|---|---:|---:|
| BFCL | case exact accuracy | 97,70 | 96,89 |
| ToolRet | nDCG@10 | 73,14 | 68,98 |
| API-Bank | accuracy | 86,42 | 86,16 |
| BANKING77 | macro-F1 | 94,09 | 94,01 |
| CLINC150+OOS | macro-F1 | 97,71 | 97,70 |
| RouterBench † | selected quality | 79,67 | 52,33 |
| Home appliance simulator | case exact accuracy | 94,32 | 94,32 |
| SGD/SGD-X † | macro-F1 | 71,42 | 52,45 |
| ContractNLI | macro-F1 | 87,09 | 81,33 |
| ANLI | macro-F1 | 82,79 | 74,22 |
| BPoMP | accuracy | 99,31 | 98,61 |
| Humicroedit | accuracy | 69,56 | 39,12 |
| POP909-CL | accuracy | 85,81 | 85,70 |
| cfcolor | accuracy | 73,38 | 46,76 |

Fidelidad de cuantización (900 decisiones de ocho datasets públicos, contexto 8K y proyector Q8_0; cada 8K adicional añade 2,6 GiB):

| Cuantización | Tamaño | Memoria (GiB) | KL | Misma elección | Aciertos |
|---|---:|---:|---:|---:|---:|
| Q2_K | 10,712 GB | 13,4 | 0,00973 | 98,1 % | 91,7 % |
| Q3_K_M | 13,301 GB | 15,8 | 0,00381 | 98,7 % | 92,2 % |
| IQ4_XS | 15,083 GB | 17,4 | 0,00088 | 99,3 % | 92,3 % |
| Q4_K_M | 16,547 GB | 18,8 | 0,00069 | 99,3 % | 92,3 % |
| Q5_K_M | 19,231 GB | 21,3 | 0,00033 | 99,4 % | 92,7 % |
| Q6_K | 22,083 GB | 24,0 | 0,00012 | 99,9 % | 92,4 % |
| Q8_0 | 28,596 GB | 30,0 | 0,00006 | 99,8 % | 92,3 % |
| BF16 | 53,8 GB | no disponible | 0 | 100 % | 92,3 % |

## Requisitos de hardware

- VRAM estimada para inferencia a 8K de contexto con proyector Q8_0: 13,4 GiB (Q2_K), 15,8 GiB (Q3_K_M), 17,4 GiB (IQ4_XS), 18,8 GiB (Q4_K_M), 21,3 GiB (Q5_K_M), 24,0 GiB (Q6_K) y 30,0 GiB (Q8_0). Cada 8K extra de contexto suma 2,6 GiB.
- En GPU de consumo cabe con cuantizaciones bajas o medias: Q4_K_M (18,8 GiB) puede ejecutarse en una RTX 4090 (24 GB) con ventana de 8K; Q2_K y Q3_K_M caben en GPUs de 16 GB.
- GPU recomendadas para calidad máxima sin pérdida apreciable: A100 (80 GB), H100 o RTX 6000 Ada para Q8_0 con contextos largos; RTX 4090 para Q4_K_M o Q5_K_M.
- Despliegue con llama.cpp b13681 (`llama-server`) usando `--mmproj mmproj-SingVL_S1_27B-Q8_0.gguf`, `-c 8192 -b 8192 -ub 8192 -np 1`. El prompt debe caber en un solo paso. No se indica soporte de vLLM, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SingVL S1 27B GGUF (esta ficha) | 26,9 B | 65.536 texto / 10.000 visión | Multimodal de decisión (choice/noul/score) | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-27B (base) | 27 B | no disponible | Generativo de texto/visión | no disponible | no disponible |
| inclusionAI/SingVL_S1_27B_GGUF | 26,9 B | igual | Multimodal de decisión con procesado propio | Apache 2.0 | GGUF en Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparativa cuantitativa de benchmarks.

## Limitaciones y advertencias

- El modelo está orientado a decisión con etiquetas cerradas; su uso como generador de texto abierto no está documentado ni garantizado.
- Riesgo de alucinación en preguntas abiertas o mal estructuradas; el formato de prompt (etiquetas im_start/im_end y etiquetas think en el ejemplo del autor) debe respetarse para evitar salidas inválidas.
- Rendimiento más bajo en tareas fuera de distribución: Humicroedit (69,56), R-Bench-M (63,16) y MMMU-Pro visión (62,37) muestran márgenes amplios de mejora.
- Requiere llama.cpp b13681 y que el prompt quepa en un único paso (`-b` y `-ub` iguales a `-c`); configuraciones más antiguas pueden fallar.
- Cada 8K de contexto adicional consume 2,6 GiB, lo que limita los contextos máximos en GPUs de consumo.
- Idiomas soportados no documentados; no se puede asumir rendimiento en castellano u otros idiomas.
- La cuantización Q2_K baja el KL a 0,00973 y la coincidencia de elección al 98,1 %; para producción con probabilidades calibradas se recomienda Q4_K_M o superior.
- Los archivos se reconstruyeron el 30 de diciembre de 2026; versiones anteriores deben descargarse de nuevo.
- Licencia Apache 2.0: uso comercial permitido con atribución y notificación de modificaciones (ver NOTICE).

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/SingVL_S1_27B-GGUF
- Modelo base: https://huggingface.co/inclusionAI/SingVL_S1_27B
- Model card fijada de inclusionAI: https://huggingface.co/inclusionAI/SingVL_S1_27B/blob/70b27f6f80e7/README.md
- Procesado de imágenes de referencia: https://huggingface.co/inclusionAI/SingVL_S1_27B_GGUF/tree/main/processing
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/singvl_s1_27b-gguf/
- Release de llama.cpp b13681: https://github.com/ggml-org/llama.cpp/releases/tag/b13681
- BENCHMARKS.md del repositorio: ./BENCHMARKS.md (relativo al repo en Hugging Face)
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
