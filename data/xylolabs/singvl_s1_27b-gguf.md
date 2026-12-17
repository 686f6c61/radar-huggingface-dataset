# Xylolabs/SingVL_S1_27B-GGUF

## Resumen

SingVL S1 27B es un modelo multimodal de decision construido sobre Qwen3.5-27B por inclusionAI. A diferencia de un modelo generativo convencional, responde preguntas con nombre sobre texto o JSON y hasta cuatro imagenes, puntuando etiquetas candidatas en la ultima posicion de entrada. Ofrece tres modos de operacion: Choice (selecciona una opcion y devuelve probabilidad por candidato), Noul (probabilidad de que una proposicion si/no sea cierta) y Score (puntuacion en 2-10 niveles ordenados). La version aqui descrita es la cuantizacion GGUF publicada por Xylolabs, orientada a llama.cpp y con el proyector de vision en F16. Es relevante porque permite ejecutar un modelo multimodal de 27B en GPU de consumo (24 GB con Q4_K_M) manteniendo alta fidelidad respecto al BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en Qwen3.5-27B, con atencion bidireccional completa y causal Gated DeltaNet (GDN) |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | 16K con Q4_K_M en 24 GB; 32K con Q6_K en 32 GB y Q8_0 en 48 GB (segun tabla de hardware del autor); evaluacion publica con prompts de hasta 65.536 tokens en texto y 10.000 en vision |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (decoder); proyector de vision F16 y Q8_0; fichero imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con sidecar mmproj para vision |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-27B e incorpora un proyector de vision que permite procesar hasta cuatro imagenes junto con texto o JSON. Cada pregunta se codifica como un prompt completo y el modelo puntua las etiquetas candidatas en la ultima posicion de entrada, combinando atencion bidireccional completa con Gated DeltaNet causal. La evaluacion publica del indice de decision se realizo con adaptador Scheme1 v2, BF16 SDPA, una pasada forward por pregunta, orden de candidatos original y temperatura 1.

La cuantizacion GGUF de Xylolabs omite el modulo MTP y no incluye el Decision Index, que requiere el checkpoint original y su codigo de inferencia. Se proporciona un fichero imatrix (27,341 MB) para mejorar la calibracion de las cuantizaciones. Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Puntuacion de etiquetas candidatas en tres modos: Choice (seleccion con probabilidad por opcion), Noul (probabilidad de proposicion si/no) y Score (2-10 niveles ordenados con nivel esperado).
- Procesamiento multimodal: texto, JSON y hasta cuatro imagenes por consulta.
- Razonamiento sobre texto con benchmarks de conocimiento (MMLU 89,80; GPQA Diamond 64,29; ARC-Challenge 97,35).
- Capacidades de tool calling y seleccion de herramientas (BFCL 97,40; ToolRet 73,01; API-Bank 86,81).
- Comprension visual: CV-Bench 90,09; BLINK 89,18; RealWorldQA 88,62; CharXiv 88,91; InfographicVQA 99,18; Mind2Web 95,68; Winoground 95,50.
- Extraccion de informacion de documentos (KIE CORD+FUNSD 96,47).
- Moderacion de contenido (Hateful Memes 85,08).
- Clasificacion de intenciones y enrutamiento (BANKING77 94,79; CLINC150+OOS 96,93; RouterBench 79,64).
- Razonamiento multimodal avanzado limitado (MMMU-Pro vision 61,39; R-Bench-M 63,16).
- No se documentan capacidades de generacion de texto libre, codigo generativo, audio ni thinking mode en la informacion disponible.

## Casos de uso

- Enrutamiento de consultas en produccion: usar el modo Choice para clasificar cada peticion entre un conjunto de modelos o herramientas candidatas; RouterBench 79,64 y BFCL 97,40 respaldan su uso como clasificador de intencion y selector de funcion.
- Atencion al cliente automatizada: clasificar intenciones con BANKING77 (94,79 macro-F1) y CLINC150+OOS (96,93) para dirigir conversaciones multi-turno al flujo adecuado.
- Extraccion de datos de documentos: procesar facturas, formularios y recibos con KIE (96,47) y hasta cuatro imagenes por consulta, devolviendo etiquetas estructuradas con probabilidad.
- Moderacion de contenido multimodal: detectar memes ofensivos con Hateful Memes (85,08) combinando texto e imagen en una sola pasada.
- Evaluacion de calidad y scoring: usar el modo Score (2-10 niveles) para puntuar respuestas, articulos o productos con nivel esperado y distribucion de probabilidad.
- Verificacion de afirmaciones: aplicar el modo Noul para comprobar proposiciones si/no sobre contratos (ContractNLI 86,67) o inferencia natural (ANLI 81,98).
- Analisis de interfaces y paginas web: Mind2Web (95,68) permite evaluar capturas de interfaz para tareas de agentes web.
- Comprension de infografias y graficos: InfographicVQA (99,18) y CharXiv (88,91) para extraer datos de visualizaciones complejas.

## Benchmarks y rendimiento

Indice publico de decision (Decision Index 0.3):

| Panel | Indice publico | Peticiones completadas | Errores de inferencia |
|---|---:|---:|---:|
| Texto | 74,50 | 140.178 | 0 |
| Vision | 84,496 | 12.210 | 0 |

Fidelidad de las cuantizaciones GGUF frente al decoder BF16 (media de WikiText-2, chat y held-out):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Q4_K_M | 16,817 GB | 0,036781 | 94,407% | 0,020147 | 93,618% | 0,018942 | 95,343% | 2/2 |
| Q6_K | 22,083 GB | 0,011689 | 97,436% | 0,003349 | 97,775% | 0,002990 | 98,137% | 2/2 |
| Q8_0 | 28,596 GB | 0,007702 | 98,490% | 0,001606 | 98,716% | 0,001278 | 98,843% | 2/2 |

Resultados destacados por benchmark (metrica original / skill):

| Benchmark | Raw | Skill |
|---|---:|---:|
| BFCL | 97,40 | 96,49 |
| API-Bank | 86,81 | 86,56 |
| BANKING77 | 94,79 | 94,72 |
| CLINC150+OOS | 96,93 | 96,91 |
| ContractNLI | 86,67 | 80,72 |
| MMLU | 89,80 | 86,40 |
| GPQA Diamond | 64,29 | 52,38 |
| ARC-Challenge | 97,35 | 96,47 |
| HellaSwag | 98,48 | 97,97 |
| WinoGrande | 95,74 | 91,48 |
| MuSR | 95,08 | 92,18 |
| CV-Bench | 90,09 | 83,65 |
| BLINK | 89,18 | 83,25 |
| RealWorldQA | 88,62 | 81,41 |
| InfographicVQA | 99,18 | 98,91 |
| Mind2Web | 95,68 | 94,24 |
| MMMU-Pro vision | 61,39 | 55,71 |

## Requisitos de hardware

- VRAM estimada: 24 GB para Q4_K_M (16,817 GB) + proyector F16 (0,928 GB) con contexto de 16K; 32 GB para Q6_K (22,083 GB) + proyector F16 con 32K; 48 GB para Q8_0 (28,596 GB) + proyector F16 con 32K.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX A6000 para Q8_0; RTX 4090 (24 GB) o RTX 3090 para Q4_K_M.
- Cabe en GPU de consumo: si, con Q4_K_M en 24 GB (RTX 4090, RTX 3090, RTX 4080 Super con margen ajustado).
- Despliegue: llama.cpp b7990 o superior (llama-cli para texto, llama-mtmd-cli con mmproj para imagen); compatible con endpoints GGUF.
- Latencia y throughput: no disponible en la informacion proporcionada.
- Sidecars: mmproj-SingVL_S1_27B-Q8_0.gguf (0,626 GB) e imatrix (27,341 MB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SingVL S1 27B (GGUF) | ~26,9B | 16K-32K segun cuantizacion | Decision multimodal (Choice/Noul/Score) | Apache 2.0 | GGUF en Hugging Face |
| inclusionAI/SingVL_S1_27B | ~26,9B | hasta 65.536 tokens en texto | Decision multimodal, checkpoint BF16 original | Apache 2.0 | Hugging Face |
| Modelos Qwen3.5-27B base | ~27B | no disponible | Generacion de texto | no disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada; la comparativa se limita a aspecto, contexto y licencia.

## Limitaciones y advertencias

- El modelo es un clasificador/puntuador de etiquetas candidatas, no un generador de texto libre: no debe usarse como chatbot generativo.
- La cuantizacion GGUF omite el modulo MTP y no incluye el Decision Index, que requiere el checkpoint original y su codigo de inferencia.
- Requiere llama.cpp b7990 o superior; versiones anteriores no soportan la entrada de imagen.
- La evaluacion publica uso temperatura 1 y una unica pasada forward por pregunta; el comportamiento puede variar con otras configuraciones.
- El contexto maximo depende de la cuantizacion y la VRAM disponible (16K con Q4_K_M en 24 GB).
- Sesgos conocidos: no documentados en la informacion disponible; los resultados en Hateful Memes (85,08) sugieren margen de mejora en moderacion.
- Riesgo de alucinacion: no aplica de forma directa por ser un modelo de puntuacion, pero la calibracion de probabilidades puede degradarse en dominios fuera de distribucion.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue.
- Licencia Apache 2.0 permite uso comercial con atribucion; las modificaciones deben documentarse en NOTICE.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Xylolabs/SingVL_S1_27B-GGUF
- Modelo base: https://huggingface.co/inclusionAI/SingVL_S1_27B
- Model card original fijada: https://huggingface.co/inclusionAI/SingVL_S1_27B/blob/d8282123fdb9a345767477a676bd1e53faded594/README.md
- Codigo de inferencia original: https://huggingface.co/inclusionAI/SingVL_S1_27B/tree/d8282123fdb9a345767477a676bd1e53faded594/inference
- llama.cpp b7990: https://github.com/ggml-org/llama.cpp/releases/tag/b7990
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
