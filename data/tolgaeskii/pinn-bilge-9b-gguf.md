# tolgaeskii/Pinn-Bilge-9B-GGUF

## Resumen

Pinn Bilge 9B GGUF es una colección de cuantizaciones en formato GGUF del modelo base BILGEM-AI/Bilge-9B-base, desarrollado originalmente por TÜBİTAK BİLGEM (el centro de investigación en informática y matemáticas aplicadas del consejo científico y tecnológico de Turquía). Esta release, publicada por el usuario independiente tolgaeskii, no está afiliada ni certificada por TÜBİTAK, y su principal valor añadido es una cadena de cuantización completa (27 tipos de llama.cpp, desde IQ1_S hasta Q8_0, más conversión BF16) calibrada específicamente para turco.

El modelo base cuenta con 9.031.693.312 parámetros y es un modelo de tipo base, no un modelo de chat: continúa texto en lugar de seguir instrucciones. La aportación técnica más destacada de esta release es el uso del pre-tokenizador turco correcto (`tokenizer.ggml.pre = bilge`), frente a otras subidas que emplean reglas orientadas al inglés y penalizan entre un 3,8 % y un 14,5 % la eficiencia en bits por carácter sobre texto turco. Además, incorpora una importance matrix calibrada con datos turcos de TÜBİTAK.

La relevancia actual radica en que permite ejecutar un modelo turco-first de 9B en hardware de consumo, con métricas de divergencia (KLD, acuerdo de top-token, perplejidad) publicadas para cada cuantización, algo poco habitual en releases comunitarias. La licencia es `bilge-community-1.0`, distinta de las licencias open source habituales, y debe revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base, no chat); detalles internos de capas y atención no disponibles |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de ejecucion usa `-c 8192`; la model card estima ~1 GB de memoria por cada 8k tokens) |
| Tipos de cuantizacion | 27 tipos llama.cpp: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_0, Q5_1, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mas BF16 |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (license_name: bilge-community-1.0) |
| Formato de pesos | GGUF (llama.cpp); BF16 de referencia incluido en el repo |
| Tamano del repo | 5,5 GB |
| Modelo base | BILGEM-AI/Bilge-9B-base (relacion: quantized) |
| Pre-tokenizador | `tokenizer.ggml.pre = bilge` (soporte en llama.cpp PR #34408) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (numero de capas, dimensiones de atencion, tipo de positional encoding ni composicion exacta del dataset de preentrenamiento). Se sabe que es un transformer decoder-only de 9.031.693.312 parametros, orientado a generacion de texto y con foco en turco, y que se distribuye como modelo base sin ajuste de instrucciones ni de chat. No se documentan en la informacion proporcionada fases de RLHF, DPO ni SFT.

La innovacion tecnica de esta release reside en la cadena de cuantizacion: se emplea una importance matrix calibrada con datos turcos propios de TÜBİTAK (BILGE-Synthetic-Web, Apache 2.0), lo que según el autor reduce la divergencia respecto a BF16 un 29 % en Q4_K_M frente a la misma cuantizacion sin imatrix. Tambien se corrige el pre-tokenizador: con los mismos pesos, la regla de Llama 3 cuesta un 3,8 % mas de bits por caracter en turco y la de Qwen 3.5 un 14,5 % mas, porque fragmentan sufijos con apostrofo del tipo `Ankara'da` en `Ankara | 'd | a`. Todas las cuantizaciones se midieron con `llama-perplexity` sobre 400k caracteres de Wikipedia turca no usada en calibracion (BILGE-Wiki-Tr-Plus, revision `ba6cf9c1`, contexto 512).

## Capacidades

- Generacion y continuacion de texto en turco; el modelo es de tipo base, por lo que completa texto en lugar de obedecer instrucciones de forma nativa.
- Finalizacion de frases y autocompletado de texto turco (uso recomendado por el autor para cuantizaciones bajas).
- Aprendizaje few-shot: puede usarse con prompts de pocos ejemplos para tareas de patron como etiquetado o reformateo.
- Punto de partida para fine-tuning propio (el autor lo presenta explicitamente como base para ajustes posteriores).
- Plantilla de prompt estilo chat (`<|im_start|>user ... <|im_end|>`) que mejora la calidad en uso conversacional, aunque no convierte el modelo en un asistente entrenado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al turco segun los metadatos (idiomas: tr).
- Capacidades especiales (vision, audio, modo thinking): no disponibles en la informacion proporcionada.

## Casos de uso

- Autocompletado y finalizacion de frases en editores turcos: las cuantizaciones IQ2_M (3,31 GB) e IQ3_M (4,25 GB) permiten sugerir continuaciones de texto en maquinas con 4-6 GB de VRAM o CPU con 8 GB de RAM, con la salvedad de que el autor recomienda revisar humanamente la salida en esos tamanos.
- Pruebas de integracion de pipelines llama.cpp: usar IQ2_M o IQ3_M para validar plantillas de prompt, servidores `llama-server` y flujos de aplicacion de extremo a extremo antes de pasar a una cuantizacion mayor, con bajo consumo de memoria.
- Fine-tuning especifico de dominio en turco: partir del BF16 de referencia (16,8 GB) o de Q8_0 (9,60 GB) para ajustar el modelo a tareas concretas (legal, sanitario, atencion al ciudadano) y luego recuantizar.
- Investigacion sobre cuantizacion en modelos turco-first: la tabla completa de KLD, acuerdo de top-token y perplejidad por cuantizacion permite estudiar el impacto del bit-width y del tokenizador en un modelo no ingles.
- Tareas de etiquetado o reformateo con salidas cortas en modo few-shot: el autor indica que las cuantizaciones IQ1/IQ2 pueden servir para tareas de patron con respuestas breves, tras validar con ejemplos propios.
- Generacion de texto asistida en entornos con GPU de 8-12 GB: con IQ4_XS (5,00 GB), Q4_K_M (5,53 GB) o Q5_K_M (6,44 GB) se obtiene un 91,7-93,5 % de acuerdo de top-token con BF16, adecuado para borradores de texto que un humano revisa.
- Despliegue en servidor con GPU de 16-24 GB: Q6_K (7,42 GB) u Q8_0 (9,60 GB) ofrecen un 93,9-97,3 % de acuerdo de top-token, apropiado para generacion de texto a mayor escala con calidad cercana a la referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si incluye mediciones de cuantizacion con `llama-perplexity` sobre 400k caracteres de Wikipedia turca (contexto 512, perplejidad BF16 de referencia: 11,24):

| Cuantizacion | Tamano (GB) | KLD media | Mismo top-token que BF16 | PPL |
|---|---:|---:|---:|---:|
| IQ1_S | 2,26 | 0,9274 | 59,4 % | 27,49 |
| IQ1_M | 2,42 | 0,7317 | 63,1 % | 22,81 |
| IQ2_XXS | 2,69 | 0,3769 | 70,9 % | 16,03 |
| IQ2_XS | 2,93 | 0,2776 | 74,0 % | 14,60 |
| IQ2_S | 3,09 | 0,2508 | 75,0 % | 14,28 |
| IQ2_M | 3,31 | 0,1776 | 78,3 % | 13,23 |
| Q2_K_S | 3,35 | 0,1575 | 80,3 % | 13,07 |
| Q2_K | 3,57 | 0,1198 | 82,5 % | 12,56 |
| IQ3_XXS | 3,68 | 0,1056 | 82,7 % | 12,36 |
| IQ3_XS | 3,95 | 0,0649 | 87,4 % | 11,94 |
| Q3_K_S | 4,12 | 0,0801 | 84,6 % | 12,17 |
| IQ3_S | 4,14 | 0,0499 | 88,6 % | 11,73 |
| IQ3_M | 4,25 | 0,0526 | 88,6 % | 11,77 |
| Q3_K_M | 4,51 | 0,0361 | 89,2 % | 11,66 |
| Q3_K_L | 4,86 | 0,0327 | 89,6 % | 11,61 |
| IQ4_XS | 5,00 | 0,0179 | 91,7 % | 11,41 |
| Q4_0 | 5,25 | 0,0266 | 90,2 % | 11,57 |
| IQ4_NL | 5,26 | 0,0178 | 91,9 % | 11,41 |
| Q4_K_S | 5,27 | 0,0167 | 92,1 % | 11,45 |
| Q4_K_M | 5,53 | 0,0152 | 92,3 % | 11,42 |
| Q4_1 | 5,77 | 0,0168 | 92,2 % | 11,43 |
| Q5_K_S | 6,29 | 0,0098 | 93,4 % | 11,34 |
| Q5_0 | 6,31 | 0,0116 | 93,0 % | 11,37 |
| Q5_K_M | 6,44 | 0,0095 | 93,5 % | 11,33 |
| Q5_1 | 6,82 | 0,0097 | 93,4 % | 11,34 |
| Q6_K | 7,42 | 0,0081 | 93,9 % | 11,33 |
| Q8_0 | 9,60 | 0,0016 | 97,3 % | 11,26 |
| Q4_K_M sin imatrix (referencia) | 5,53 | 0,0213 | 91,1 % | 11,46 |

## Requisitos de hardware

- VRAM estimada (solo pesos): desde 2,26 GB (IQ1_S) hasta 9,60 GB (Q8_0); BF16 de referencia 16,8 GB. Anadir aproximadamente 1 GB por cada 8k tokens de contexto.
- GPU de 4 GB: IQ2_M (3,31 GB), con las limitaciones de calidad descritas por el autor.
- GPU de 6 GB: IQ3_M o Q3_K_M (4,25 / 4,51 GB, 88,6 % / 89,2 % de acuerdo de top-token).
- GPU de 8 GB: IQ4_XS (5,00 GB, 91,7 %); GPU de 8-10 GB: Q4_K_M (5,53 GB, 92,3 %).
- GPU de 12 GB: Q5_K_M (6,44 GB, 93,5 %).
- GPU de 16 GB o mas: Q6_K (7,42 GB) u Q8_0 (9,60 GB, 97,3 %).
- GPU de 24 GB: BF16 de referencia o para generar cuantizaciones propias.
- Cabe en GPU de consumo (RTX 3060 12 GB, RTX 4070, RTX 4090, etc.) en cuantizaciones de hasta Q5_K_M o Q6_K; en CPU con 8 GB de RAM funciona IQ2_M.
- Opciones de despliegue: llama.cpp mediante `llama-server` (ejemplo del autor: `llama-server -m Pinn-Bilge-9B-Q4_K_M.gguf -c 8192 -ngl 99 --temp 0.6 --top-p 0.9 --repeat-penalty 1.1`). Requiere una build de llama.cpp con soporte del pre-tokenizador Bilge (PR #34408, 11 de diciembre de 2026); la imagen Docker oficial `ghcr.io/ggml-org/llama.cpp:server-cuda` desde la build b13209 lo incluye, el binario de Windows b13171 no. Ollama y LM Studio: la model card indica que no son compatibles (texto truncado en la informacion disponible).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento (benchmarks estandar) de modelos comparables de la misma categoria (modelos turco-first de ~9B), por lo que la comparacion cuantitativa no esta disponible. A continuacion se comparan unicamente aspectos estructurales verificables:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Pinn-Bilge-9B-GGUF (esta release) | 9,03B | no disponible | GGUF (27 cuants + BF16) | bilge-community-1.0 | Hugging Face, repo de 5,5 GB |
| BILGEM-AI/Bilge-9B-base (modelo base) | 9,03B | no disponible | safetensors (presumiblemente) | bilge-community-1.0 | Hugging Face |
| Otras subidas GGUF de Bilge-9B en Hugging Face | 9,03B | no disponible | GGUF | bilge-community-1.0 | Hugging Face (9 de 29 repos usan pre-tokenizador orientado al ingles segun el autor) |
| Modelos turco-first de tamano similar (p. ej. Trendyol, Cosmos) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo base, no un modelo de chat: no sigue instrucciones de forma fiable ni se detiene solo en una conversacion; requiere plantilla estilo chat o fine-tuning para uso conversacional.
- Las cuantizaciones IQ1 e IQ2 pierden mucha calidad: IQ1_S solo coincide con el top-token de BF16 el 59,4 % de las veces y mas que duplica la perplejidad. El autor las declara no aptas para respuestas factuales, razonamiento, aritmetica, codigo ni texto largo coherente.
- Riesgo de alucinacion: no se documenta ninguna evaluacion de factualidad; al ser un modelo base sin alineacion, la generacion de afirmaciones incorrectas es esperable.
- Cobertura linguistica limitada al turco; no hay datos de rendimiento en castellano ni en otros idiomas.
- Licencia `bilge-community-1.0`: no es una licencia open source estandar; deben revisarse los terminos en https://bilge.gov.tr/license antes de cualquier uso comercial o redistribucion.
- Esta release es independiente y no esta afiliada, respaldada, probada ni certificada por TÜBİTAK ni por TÜBİTAK BİLGEM.
- Requiere una build reciente de llama.cpp con soporte del pre-tokenizador Bilge (PR #34408); versiones anteriores o binarios como el de Windows b13171 no lo incluyen, y Ollama y LM Studio no son compatibles segun la model card.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre estas cuantizaciones.
- La fecha de creacion del repositorio (13 de diciembre de 2026) y la de la PR de llama.cpp (11 de diciembre de 2026) son posteriores a la fecha habitual de referencia; conviene verificar la vigencia de los enlaces.
- No se dispone de informacion sobre sesgos del modelo base ni sobre su composicion de datos de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tolgaeskii/Pinn-Bilge-9B-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Articulo del autor sobre el pre-tokenizador turco: https://github.com/tolgaeskii/bilge
- PR de llama.cpp con soporte del pre-tokenizador Bilge: https://github.com/ggml-org/llama.cpp/pull/34408
- Imagen Docker de llama.cpp: ghcr.io/ggml-org/llama.cpp:server-cuda
- Web de Bilge: https://bilge.gov.tr
