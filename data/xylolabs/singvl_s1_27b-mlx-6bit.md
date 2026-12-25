# Xylolabs/SingVL_S1_27B-MLX-6bit

## Resumen

SingVL_S1_27B-MLX-6bit es una cuantización en 6 bits para MLX del modelo multimodal inclusionAI/SingVL_S1_27B, publicada por Xylolabs el 20 de diciembre de 2026. SingVL_S1_27B es un modelo de decisión multimodal construido sobre Qwen3.5-27B que responde preguntas con nombre sobre texto o JSON y hasta cuatro imágenes, puntuando etiquetas candidatas en la última posición de entrada.

La cuantización reduce el peso del repositorio a 22,78 GB manteniendo la torre de visión en BF16 para su uso con `mlx-vlm`. Según las mediciones del autor frente al modelo en BF16, esta versión 6 bits alcanza una divergencia KL media de 0,003343 y un 98,18 % de acuerdo Top-1, lo que la sitúa como una opción de compromiso entre la 4 bits (0,030966 de KL media, 93,32 % Top-1) y la 8 bits (0,000463 de KL media, 99,53 % Top-1).

Su relevancia radica en que permite ejecutar en hardware Apple Silicon un modelo de 27B parámetros con capacidades de visión y decisión estructurada, con una pérdida de fidelidad medida y documentada, y bajo licencia Apache-2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: atención bidireccional completa y Gated DeltaNet (GDN) causal, con torre de visión |
| Parametros totales | 27B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6 bits (torre de visión en BF16); el autor publica también variantes 3, 4 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

SingVL_S1_27B se construye sobre Qwen3.5-27B y emplea una arquitectura híbrida que combina atención bidireccional completa con Gated DeltaNet causal. Cada pregunta se codifica como un prompt completo y el modelo puntúa las etiquetas candidatas en la última posición de entrada. Admite tres modos de decisión: Choice, que selecciona una opción y devuelve una probabilidad por candidato; Noul, que devuelve la probabilidad de que una proposición sí/no sea verdadera; y Score, que evalúa la entrada frente a 2-10 niveles ordenados de menor a mayor y devuelve la probabilidad de cada nivel y el nivel esperado con base cero.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La información sobre el proceso de cuantización indica que se midió sobre NVIDIA H200 con PyTorch 2.15.0+cu132, cómputo de dequantización en FP32 y TF32 desactivado, comparando contra BF16 en WikiText-2 (80x512), chat (37x512) y texto reservado (40x512). El predictor nativo agrupa por lotes preguntas independientes dentro de cada petición de forma predeterminada.

## Capacidades

- Decisión multimodal: responde preguntas con nombre sobre texto o JSON y hasta cuatro imágenes por petición.
- Modos de salida estructurada: Choice (selección con probabilidades), Noul (probabilidad de proposición sí/no) y Score (puntuación en 2-10 niveles con nivel esperado).
- Comprensión de imágenes: evaluación en CV-Bench, BLINK, RealWorldQA, CharXiv, InfographicVQA, Mind2Web, Winoground, KIE (CORD+FUNSD), Hateful Memes, R-Bench-M y MMMU-Pro vision.
- Razonamiento textual: evaluación en 43 benchmarks de texto, incluidos ANLI, ContractNLI, BANKING77, CLINC150+OOS, MMLU y Humicroedit.
- Selección de herramientas y API: evaluado en BFCL (97,70 de exactitud por caso), ToolRet (73,14 nDCG@10) y API-Bank (86,42 de exactitud).
- Enrutamiento de modelos: RouterBench con 79,67 de calidad seleccionada en el objetivo de calidad.
- No se documentan capacidades de generación de texto libre, código, matemáticas, agentes multi-paso, audio ni modo thinking.

## Casos de uso

- Moderación de contenido multimodal: el modelo evalúa memes e imágenes con texto (Hateful Memes, 85,49 de exactitud) devolviendo una probabilidad de que la proposición sea verdadera, integrable en pipelines de revisión previa a publicación.
- Enrutamiento de consultas a modelos: con RouterBench (79,67 de calidad seleccionada), puede decidir qué modelo o herramienta atenderá cada solicitud en una plataforma multi-modelo.
- Selección de herramientas en asistentes: BFCL (97,70) y API-Bank (86,42) lo hacen adecuado para elegir funciones o endpoints entre un catálogo dado antes de invocar un orquestador.
- Clasificación de intenciones en atención al cliente: BANKING77 (94,09 macro-F1) y CLINC150+OOS (97,71 macro-F1) permiten clasificar consultas y detectar peticiones fuera de dominio.
- Extracción de información de documentos: KIE sobre CORD y FUNSD (96,55) y InfographicVQA (99,59) sirven para extraer campos de recibos, formularios e infografías devolviendo etiquetas con probabilidad.
- Evaluación de calidad o preferencia: el modo Score sobre 2-10 niveles permite puntuar respuestas, anuncios o contenidos en tareas de revisión humana aumentada.
- Verificación de implicación textual: ContractNLI (87,09 macro-F1) y ANLI (82,79) permiten comprobar si un fragmento respalda una afirmación en flujos de cumplimiento documental.
- Trabajo en local sobre Apple Silicon: la cuantización MLX 6 bits (22,78 GB) permite ejecutar el modelo en equipos Mac con memoria unificada amplia mediante `mlx-vlm`, sin GPU dedicada.

## Benchmarks y rendimiento

Fidelidad de la cuantización frente a BF16, medida por el autor en H200 (PyTorch 2.15.0+cu132, dequantización FP32, TF32 desactivado):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| MLX 3 bits | 13,93 GB | 0,095977 | 0,072647 | 0,097441 | 0,088688 | 88,54 % |
| MLX 4 bits | 16,05 GB | 0,035996 | 0,025144 | 0,031757 | 0,030966 | 93,32 % |
| MLX 6 bits (esta versión) | 22,78 GB | 0,005322 | 0,002158 | 0,002550 | 0,003343 | 98,18 % |
| MLX 8 bits | 29,50 GB | 0,000972 | 0,000230 | 0,000186 | 0,000463 | 99,53 % |

Índice de decisión público 0.3 del modelo base:

| Panel | Índice público | Peticiones correctas | Configuración |
|---|---:|---:|---|
| Texto | 75,76 | 140.178 / 140.178 | Scheme1 v2, 16 nodos PPU-ZW810E, PyTorch 2.9.0, Transformers 5.2.0, temperatura 1 |
| Visión | 84,3352 | 12.210 / 12.210 | Predictor nativo, 8 nodos PPU-ZW810E, PyTorch 2.10.0, Transformers 5.13.1, flash-linear-attention 0.5.2, límite de 1.638.400 píxeles por imagen |

Resultados por benchmark de visión del modelo base:

| Benchmark | Accuracy | Skill |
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

Resultados seleccionados de texto del modelo base:

| Benchmark | Metrica original | Raw | Skill |
|---|---|---:|---:|
| BFCL | exactitud por caso | 97,70 | 96,89 |
| ToolRet | nDCG@10 | 73,14 | 68,98 |
| API-Bank | exactitud | 86,42 | 86,16 |
| BANKING77 | macro-F1 | 94,09 | 94,01 |
| CLINC150+OOS | macro-F1 | 97,71 | 97,70 |
| RouterBench | calidad seleccionada | 79,67 | 52,33 |
| Simulador de electrodomésticos | exactitud por caso | 94,32 | 94,32 |
| SGD/SGD-X | macro-F1 | 71,42 | 52,45 |
| ContractNLI | macro-F1 | 87,09 | 81,33 |
| ANLI | macro-F1 | 82,79 | 74,22 |
| BPoMP | exactitud | 99,31 | 98,61 |
| Humicroedit | exactitud | 69,56 | 39,12 |
| POP909-CL | exactitud | 85,81 | 85,70 |
| cfcolor | exactitud | 73,38 | 46,76 |

El listado de MMLU aparece truncado en la documentación disponible, sin valor numérico.

## Requisitos de hardware

- Tamaño de pesos: 22,78 GB en disco para la cuantización de 6 bits, con la torre de visión en BF16.
- VRAM/memoria unificada estimada: al menos 23-25 GB libres para la carga de pesos; el margen adicional para activaciones y KV cache depende de la longitud de contexto, no disponible.
- Plataforma: las cuantizaciones MLX están pensadas para Apple Silicon (M1, M2, M3 y M4 en configuraciones Pro, Max y Ultra) con memoria unificada suficiente; no se indica el equipo mínimo medido.
- GPU dedicadas: no aplican a esta versión; el modelo base se ejecutó en aceleradores PPU-ZW810E y las mediciones de cuantización se hicieron en NVIDIA H200.
- Despliegue: `mlx-vlm` en macOS mediante `python -m mlx_vlm.generate`.
- Latencia y throughput: no disponibles para la versión MLX. El modelo base se ejecutó con una petición por dispositivo en la ejecución pública de visión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad | Tamano | Licencia |
|---|---|---|---|---|---|
| SingVL_S1_27B-MLX-6bit | 27B (nombre) | no disponible | 0,003343 KL media, 98,18 % Top-1 (frente a BF16) | 22,78 GB | Apache-2.0 |
| SingVL_S1_27B-MLX-4bit | 27B (nombre) | no disponible | 0,030966 KL media, 93,32 % Top-1 | 16,05 GB | Apache-2.0 |
| SingVL_S1_27B-MLX-8bit | 27B (nombre) | no disponible | 0,000463 KL media, 99,53 % Top-1 | 29,50 GB | Apache-2.0 |
| inclusionAI/SingVL_S1_27B (BF16) | 27B | no disponible | referencia (0 KL) | no indicado | Apache-2.0 |

No se dispone en la información proporcionada de resultados comparativos frente a otros modelos multimodales de decisión de la misma categoría.

## Limitaciones y advertencias

- El modelo está diseñado para puntuar etiquetas y responder preguntas con nombre; no se documenta su uso como generador de texto libre ni en formato conversacional abierto, pese a la etiqueta `conversational`.
- El límite de 1.638.400 píxeles por imagen se aplicó en la ejecución pública de visión; superarlo obliga a redimensionar y puede degradar los resultados.
- Solo admite hasta cuatro imágenes por petición.
- Los resultados de benchmarks corresponden al modelo base en BF16; la cuantización de 6 bits introduce una divergencia KL media de 0,003343 y un 2 % aproximado de pérdida de acuerdo Top-1, por lo que los resultados reales pueden diferir ligeramente.
- La model card no detalla el volumen de entrenamiento ni datos de sesgo o tasas de alucinación, por lo que estos aspectos no están verificados.
- El listado de benchmarks de texto está truncado (faltan contenidos en `SGD/SGD-X`, `RouterBench`, `MMLU` y `Humicroedit`), de modo que la cobertura completa no es auditable en la información disponible.
- No se documentan idiomas soportados; debe verificarse el comportamiento en español antes de desplegar en producción.
- El recuento de parámetros no está verificado y la arquitectura híbrida con Gated DeltaNet puede requerir versiones recientes de las bibliotecas para un rendimiento correcto.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar el archivo NOTICE para detalles sobre la revisión de origen y las modificaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-6bit
- Modelo base: https://huggingface.co/inclusionAI/SingVL_S1_27B
- Variante 3 bits: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-3bit
- Variante 4 bits: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-4bit
- Variante 8 bits: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-8bit
- Resultados del índice de decisión (texto): https://huggingface.co/datasets/echoxvf/SingVL_S1_27B-DI-results/blob/ced7ce0232967486f5fb47061e25158c186dc188/runs/text/scores.json
- Resultados del índice de decisión (visión): https://huggingface.co/datasets/echoxvf/SingVL_S1_27B-DI-results/blob/ced7ce0232967486f5fb47061e25158c186dc188/runs/vision/vision-scores.json
- Repositorio de utilidades de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
