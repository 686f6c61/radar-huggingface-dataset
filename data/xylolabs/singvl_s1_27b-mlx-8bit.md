# Xylolabs/SingVL_S1_27B-MLX-8bit

## Resumen

SingVL_S1_27B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo multimodal SingVL_S1_27B, desarrollado por inclusionAI y cuantizado por Xylolabs. El modelo original se construye sobre Qwen3.5-27B y no es un generador de texto al uso: es un "modelo de decision" multimodal que responde preguntas con nombre sobre texto, JSON y hasta cuatro imagenes, devolviendo probabilidades sobre etiquetas candidatas en lugar de texto libre.

La cuantizacion 8-bit reduce el peso del repositorio a 29,50 GB manteniendo la torre de vision en BF16, pensada para ejecutarse con `mlx-vlm` en hardware Apple Silicon. Segun las mediciones del autor, esta version 8-bit alcanza un 99,53 % de acuerdo Top-1 con el modelo BF16 en WikiText-2, chat y texto retenido, con una divergencia KL media de 0,000463, lo que la convierte en la variante mas fiel de la familia de cuantizaciones publicadas por Xylolabs.

Su relevancia actual radica en que ofrece un modelo de 27B con capacidades de vision y decision estructurada (seleccion de opciones, verificacion de proposiciones si/no y puntuacion ordinal) ejecutable en equipos con memoria unificada de Apple, con licencia Apache-2.0 y sin dependencia de GPUs NVIDIA para inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal basada en Qwen3.5-27B con atencion bidireccional completa y Gated DeltaNet (GDN) causal; torre de vision en BF16 |
| Parametros totales | 27B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit MLX (pesos cuantizados, torre de vision en BF16); el autor publica tambien variantes 3-bit, 4-bit y 6-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), tamano del repo 29,5 GB |

## Arquitectura y entrenamiento

El modelo base SingVL_S1_27B se construye sobre Qwen3.5-27B y combina atencion bidireccional completa con Gated DeltaNet (GDN) causal. Cada pregunta se codifica como un prompt completo y el modelo puntua las etiquetas candidatas en la ultima posicion de entrada. Soporta tres modos de decision: Choice (selecciona una opcion y devuelve probabilidad por candidato), Noul (probabilidad de que una proposicion si/no sea cierta) y Score (puntuacion ordinal en 2-10 niveles, devolviendo probabilidad por nivel y el nivel esperado indexado desde cero).

La cuantizacion de Xylolabs aplica 8 bits a los pesos del modelo manteniendo la torre de vision en BF16 para su uso con `mlx-vlm`. La evaluacion de fidelidad se realizo en NVIDIA H200 con PyTorch 2.15.0+cu132, desquantizacion en FP32 y TF32 desactivado, comparando contra el modelo BF16. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo etapas de RLHF o DPO.

## Capacidades

- Decision multimodal estructurada: seleccion de opciones con probabilidades por candidato, verificacion de proposiciones si/no y puntuacion ordinal en escalas de 2 a 10 niveles.
- Procesamiento conjunto de texto, JSON y hasta cuatro imagenes por consulta.
- Razonamiento visual: interpretacion de imagenes, graficos, infografias, documentos escaneados y capturas de interfaz.
- Comprension de texto para tareas de clasificacion, inferencia de lenguaje natural y extraccion de informacion.
- Capacidades de tool calling y seleccion de herramientas, con resultados destacados en BFCL (97,70 de exactitud por caso) y API-Bank (86,42).
- Capacidades de enrutamiento y moderacion de contenido (RouterBench, Hateful Memes).
- No es un modelo generativo de texto libre: su salida son puntuaciones y probabilidades sobre etiquetas, no respuestas conversacionales.

## Casos de uso

- Sistemas de moderacion de contenido multimodal: el modelo evalua publicaciones con imagen y texto y devuelve la probabilidad de que la combinacion sea dañina o inapropiada, con 85,49 de exactitud en Hateful Memes, integrable como filtro previo a la publicacion.
- Extraccion de informacion de documentos (KIE): procesa facturas, formularios y recibos (CORD, FUNSD) con 96,55 de exactitud, devolviendo probabilidades por campo candidato utiles para umbrales de confianza en pipelines de digitalizacion.
- Enrutamiento de consultas a herramientas o modelos: con BFCL a 97,70 y API-Bank a 86,42, puede decidir que funcion o API invocar ante una peticion del usuario, actuando como router determinista con probabilidades calibradas.
- Clasificacion de intenciones en atencion al cliente: con CLINC150+OOS a 97,71 de macro-F1 y BANKING77 a 94,09, clasifica tickets y conversaciones en categorias predefinidas con opcion de rechazo fuera de dominio.
- Verificacion de afirmaciones y contratos: ContractNLI (87,09 macro-F1) y ANLI (82,79 macro-F1) permiten comprobar si una proposicion se sigue de un documento, util en revision de clausulas o fact-checking asistido.
- Evaluacion visual de interfaces y agentes web: Mind2Web a 95,79 y RealWorldQA a 87,27 lo hacen adecuado para decidir acciones sobre capturas de pantalla en automatizacion de navegador.
- Puntuacion ordinal de calidad: el modo Score con 2-10 niveles sirve para evaluar respuestas de otros modelos o valorar relevancia de resultados de busqueda con una escala calibrada y probabilidades por nivel.

## Benchmarks y rendimiento

Fidelidad de la cuantizacion frente al modelo BF16 (medida en H200, KL y acuerdo Top-1):

| Cuantizacion | Tamano | KL WikiText-2 | KL Chat | KL Held-out | KL medio | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| MLX 3-bit | 13,93 GB | 0,095977 | 0,072647 | 0,097441 | 0,088688 | 88,54 % |
| MLX 4-bit | 16,05 GB | 0,035996 | 0,025144 | 0,031757 | 0,030966 | 93,32 % |
| MLX 6-bit | 22,78 GB | 0,005322 | 0,002158 | 0,002550 | 0,003343 | 98,18 % |
| MLX 8-bit | 29,50 GB | 0,000972 | 0,000230 | 0,000186 | 0,000463 | 99,53 % |

Indice publico de decision (Public Decision Index 0.3) del modelo base:

| Panel | Indice publico | Peticiones correctas |
|---|---:|---:|
| Texto | 75,76 | 140.178 / 140.178 |
| Vision | 84,3352 | 12.210 / 12.210 |

Resultados por benchmark de vision (11 benchmarks):

| Benchmark | Exactitud | Skill |
|---|---:|---:|
| CV-Bench | 90,48 | 84,30 |
| BLINK | 88,66 | 82,44 |
| RealWorldQA | 87,27 | 79,19 |
| CharXiv | 88,16 | 84,21 |
| InfographicVQA | 99,59 | 99,45 |
| Mind2Web | 95,79 | 94,38 |
| Winoground | 95,50 | 91,00 |
| KIE (CORD+FUNSD) | 96,55 | 94,32 |
| Moderation (Hateful Memes) | 85,49 | 70,98 |
| R-Bench-M | 63,61 | 56,32 |
| MMMU-Pro vision | 61,04 | 55,32 |

Resultados por benchmark de texto (seleccion de 43 benchmarks; la informacion disponible esta truncada):

| Benchmark | Metrica original | Raw | Skill |
|---|---|---:|---:|
| BFCL | exactitud por caso | 97,70 | 96,89 |
| ToolRet | nDCG@10 | 73,14 | 68,98 |
| API-Bank | exactitud | 86,42 | 86,16 |
| BANKING77 | macro-F1 | 94,09 | 94,01 |
| CLINC150+OOS | macro-F1 | 97,71 | 97,70 |
| RouterBench | calidad seleccionada | 79,67 | 52,33 |
| Home appliance simulator | exactitud por caso | 94,32 | 94,32 |
| SGD/SGD-X | macro-F1 | 71,42 | 52,45 |
| ContractNLI | macro-F1 | 87,09 | 81,33 |
| ANLI | macro-F1 | 82,79 | 74,22 |
| BPoMP | exactitud | 99,31 | 98,61 |
| Humicroedit | exactitud | 69,56 | 39,12 |
| POP909-CL | exactitud | 85,81 | 85,70 |
| cfcolor | exactitud | 73,38 | 46,76 |

Los resultados de MMLU y el resto de benchmarks de texto hasta completar los 43 no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 29,50 GB en 8-bit; se necesita memoria unificada de al menos ~30 GB para cargar los pesos, mas overhead de contexto y activaciones (orientativo: 36-48 GB de memoria unificada para uso comodo).
- Hardware objetivo: Apple Silicon con memoria unificada suficiente (Mac Studio M2/M3 Ultra de 64 GB o superiores; los modelos de 32 GB quedan muy justos). La libreria es MLX, por lo que no se ejecuta en GPUs NVIDIA.
- Alternativas para GPUs con menos memoria: las variantes 6-bit (22,78 GB), 4-bit (16,05 GB) y 3-bit (13,93 GB) del mismo autor reducen los requisitos, a costa de fidelidad (Top-1 de 98,18 %, 93,32 % y 88,54 % respectivamente).
- Despliegue: `mlx-vlm` es la via oficial (`python -m mlx_vlm.generate --model Xylolabs/SingVL_S1_27B-MLX-8bit --image image.png --prompt "..." --max-tokens 512`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles para la version MLX; las mediciones del autor se hicieron en NVIDIA H200 con PyTorch, no representativas del rendimiento en Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano | Top-1 vs BF16 | Licencia | Plataforma |
|---|---|---|---|---|---|---|
| SingVL_S1_27B-MLX-8bit | 27B | 8-bit MLX | 29,50 GB | 99,53 % | Apache-2.0 | Apple Silicon (MLX) |
| SingVL_S1_27B-MLX-6bit | 27B | 6-bit MLX | 22,78 GB | 98,18 % | Apache-2.0 | Apple Silicon (MLX) |
| SingVL_S1_27B-MLX-4bit | 27B | 4-bit MLX | 16,05 GB | 93,32 % | Apache-2.0 | Apple Silicon (MLX) |
| SingVL_S1_27B-MLX-3bit | 27B | 3-bit MLX | 13,93 GB | 88,54 % | Apache-2.0 | Apple Silicon (MLX) |
| inclusionAI/SingVL_S1_27B (BF16) | 27B | BF16 | no disponible | referencia | Apache-2.0 | PyTorch / PPU / GPU |

La comparativa con modelos de otras familias (por ejemplo, otros VLM de ~27B en formato MLX) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto libre: solo puntua etiquetas candidatas. No debe usarse como chatbot ni para generacion abierta; cualquier caso de uso debe reformularse como seleccion, si/no o puntuacion ordinal.
- El recuento de parametros de 27B procede del nombre y no esta verificado por la plataforma; no debe inferirse VRAM a partir de ese dato sin comprobar los pesos reales.
- La evaluacion de fidelidad de la cuantizacion se hizo en H200 con PyTorch y desquantizacion FP32; el comportamiento real en Apple Silicon con MLX puede diferir.
- La torre de vision se mantiene en BF16, por lo que el ahorro de memoria de la cuantizacion es menor en cargas con muchas imagenes.
- El limite de cuatro imagenes por consulta y el tope de 1.638.400 pixeles por imagen (en la ejecucion publica) restringen los casos de uso con documentos muy extensos o resoluciones altas.
- Riesgo de alucinacion en la interpretacion de imagenes: los benchmarks de vision mas dificiles (MMMU-Pro vision 61,04; R-Bench-M 63,61) muestran margen de error considerable en razonamiento visual complejo.
- Los benchmarks de texto con resultados mas bajos (Humicroedit 69,56; cfcolor 73,38; SGD/SGD-X 71,42) indican debilidad en tareas de matiz linguistico, atributos de color y dialogos de dominio especifico.
- Idiomas soportados no disponibles: no hay garantia documentada de rendimiento multilingue fuera del ingles.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE del repositorio, que documenta la revision de origen y las modificaciones de la cuantizacion.
- El modelo tiene muy poca traccion en la plataforma (56 descargas, 0 likes en el momento de la consulta), por lo que el soporte de la comunidad es limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-8bit
- Modelo base: https://huggingface.co/inclusionAI/SingVL_S1_27B
- Revision del modelo base citada: https://huggingface.co/inclusionAI/SingVL_S1_27B/tree/4e42b47570d43d46cb45b5e1e5f11a3caa2c8920
- Variante 3-bit: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-6bit
- Resultados del Public Decision Index (dataset): https://huggingface.co/datasets/echoxvf/SingVL_S1_27B-DI-results
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de mlx-vlm: https://github.com/Blaizzy/mlx-vlm
