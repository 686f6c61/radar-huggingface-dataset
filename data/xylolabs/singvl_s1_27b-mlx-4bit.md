# Xylolabs/SingVL_S1_27B-MLX-4bit

## Resumen

SingVL_S1_27B-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo SingVL_S1_27B, desarrollado por inclusionAI y cuantizado por Xylolabs. El modelo base es un modelo multimodal de decisión construido sobre Qwen3.5-27B que responde preguntas con nombre sobre texto o JSON y hasta cuatro imágenes, devolviendo probabilidades calibradas sobre opciones candidatas en lugar de texto libre generativo.

La cuantización reduce el peso a 16,05 GB manteniendo la torre de visión en BF16 para su uso con mlx-vlm, lo que permite ejecutar un modelo de 27 mil millones de parámetros en hardware Apple Silicon con memoria unificada. La ficha técnica del modelo base reporta un Public Decision Index de 75,76 en el panel de texto y 84,3352 en el panel de visión, con 140.178 y 12.210 peticiones exitosas respectivamente.

Su relevancia radica en que no es un modelo generativo convencional: está diseñado para tareas de clasificación, selección de opciones, evaluación de proposiciones sí/no y puntuación ordinal, lo que lo hace adecuado para sistemas de enrutamiento, moderación, extracción estructurada y evaluación automatizada donde se necesitan probabilidades, no texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en Qwen3.5-27B con atención bidireccional completa y Gated DeltaNet (GDN) causal |
| Parametros totales | 27B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (torre de visión en BF16); la familia Xylolabs ofrece también 3-bit, 6-bit y 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (repo de 16,1 GB; pesos de 16,05 GB) |

## Arquitectura y entrenamiento

El modelo base SingVL_S1_27B se construye sobre Qwen3.5-27B y combina atención bidireccional completa con Gated DeltaNet (GDN) causal para puntuar etiquetas candidatas en la última posición de entrada. Cada pregunta se codifica como un prompt completo y el modelo evalúa las opciones candidatas devolviendo una probabilidad por cada una. Admite tres modos de operación: Choice (selección de opción con probabilidad por candidato), Noul (probabilidad de que una proposición sí/no sea verdadera) y Score (evaluación en 2-10 niveles ordenados con probabilidad por nivel y nivel esperado cero-indexado).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización MLX de 4 bits fue realizada por Xylolabs con la torre de visión mantenida en BF16; la precisión se midió en NVIDIA H200 con PyTorch 2.15.0+cu132, cálculo de dequantización en FP32 y TF32 desactivado, frente a BF16 en WikiText-2, chat y texto held-out.

## Capacidades

- Evaluación multimodal: responde preguntas sobre texto, JSON y hasta cuatro imágenes por petición.
- Modo Choice: selecciona una opción entre candidatas y devuelve la probabilidad de cada una.
- Modo Noul: devuelve la probabilidad de que una proposición sí/no sea verdadera.
- Modo Score: puntúa la entrada en 2-10 niveles ordenados y devuelve la probabilidad de cada nivel y el nivel esperado.
- Comprensión de documentos e infografías: buenos resultados en InfographicVQA (99,59 de precisión) y KIE (96,55).
- Razonamiento visual: CV-Bench 90,48, BLINK 88,66, RealWorldQA 87,27.
- Comprensión de texto y razonamiento: MMLU 90,34, ARC-Challenge 97,61, WinoGrande 97,16, GPQA Diamond 67,35.
- Tool calling y selección de herramientas: BFCL 97,70 de precisión exacta por caso, ToolRet 73,14 nDCG@10, API-Bank 86,42.
- Clasificación de intenciones: BANKING77 94,09 macro-F1, CLINC150+OOS 97,71 macro-F1.
- Inferencia de contratos y NLI: ContractNLI 87,09 macro-F1, ANLI 82,79 macro-F1.
- Moderación de contenido: Hateful Memes 85,49 de precisión.
- No se indica soporte de agentes multi-paso ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Enrutamiento de consultas en sistemas multi-modelo: el modo Choice con probabilidades por candidato permite decidir qué modelo o herramienta debe atender una petición, con RouterBench reportando 79,67 de calidad seleccionada.
- Clasificación de intenciones en atención al cliente: con BANKING77 en 94,09 macro-F1 y CLINC150+OOS en 97,71, el modelo puede etiquetar tickets y consultas con probabilidades calibradas para umbrales de confianza.
- Selección de herramientas en agentes: BFCL con 97,70 de precisión exacta por caso y API-Bank con 86,42 lo hacen adecuado para decidir qué función invocar en pipelines de tool calling.
- Moderación de contenido multimodal: Hateful Memes con 85,49 de precisión permite evaluar memes e imágenes con texto asociado devolviendo probabilidad de que la proposición sea verdadera.
- Extracción de información de documentos: KIE (CORD+FUNSD) con 96,55 e InfographicVQA con 99,59 permiten validar campos extraídos y responder preguntas sobre documentos escaneados.
- Evaluación automatizada de calidad: el modo Score con 2-10 niveles y nivel esperado sirve para puntuar respuestas de otros modelos o anotaciones humanas de forma reproducible.
- Verificación de contratos y cláusulas: ContractNLI con 87,09 macro-F1 permite comprobar si un texto contractual implica una proposición dada.
- Análisis de interfaces y capturas: Mind2Web con 95,79 y RealWorldQA con 87,27 habilitan la comprensión de pantallas y elementos de interfaz para agentes de navegación.

## Benchmarks y rendimiento

Precisión de la cuantización MLX frente a BF16 (medida en H200, dequantización FP32, TF32 desactivado):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| MLX 3-bit | 13,93 GB | 0,095977 | 0,072647 | 0,097441 | 0,088688 | 88,54% |
| MLX 4-bit | 16,05 GB | 0,035996 | 0,025144 | 0,031757 | 0,030966 | 93,32% |
| MLX 6-bit | 22,78 GB | 0,005322 | 0,002158 | 0,002550 | 0,003343 | 98,18% |
| MLX 8-bit | 29,50 GB | 0,000972 | 0,000230 | 0,000186 | 0,000463 | 99,53% |

Public Decision Index 0.3 del modelo base:

| Panel | Indice publico | Peticiones exitosas |
|---|---:|---:|
| Text | 75,76 | 140.178 / 140.178 |
| Vision | 84,3352 | 12.210 / 12.210 |

Resultados de visión (11 benchmarks):

| Benchmark | Precision | Skill |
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

Resultados de texto (selección de 43 benchmarks):

| Benchmark | Metrica original | Raw | Skill |
|---|---|---:|---:|
| BFCL | case exact accuracy | 97,70 | 96,89 |
| ToolRet | nDCG@10 | 73,14 | 68,98 |
| API-Bank | accuracy | 86,42 | 86,16 |
| BANKING77 | macro-F1 | 94,09 | 94,01 |
| CLINC150+OOS | macro-F1 | 97,71 | 97,70 |
| RouterBench | selected quality | 79,67 | 52,33 |
| Home appliance simulator | case exact accuracy | 94,32 | 94,32 |
| SGD/SGD-X | macro-F1 | 71,42 | 52,45 |
| ContractNLI | macro-F1 | 87,09 | 81,33 |
| ANLI | macro-F1 | 82,79 | 74,22 |
| BPoMP | accuracy | 99,31 | 98,61 |
| Humicroedit | accuracy | 69,56 | 39,12 |
| POP909-CL | accuracy | 85,81 | 85,70 |
| cfcolor | accuracy | 73,38 | 46,76 |
| MMLU | accuracy | 90,34 | 87,12 |
| GPQA Diamond | accuracy | 67,35 | 56,46 |
| ARC-Easy | accuracy | 99,37 | 99,16 |
| ARC-Challenge | accuracy | 97,61 | 96,81 |
| WinoGrande | accuracy | 97,16 | 94,32 |

Los benchmarks del modelo base no están desglosados específicamente para la variante 4-bit MLX; la precisión de la cuantización se reporta mediante KL y Top-1 frente a BF16.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 16,05 GB de pesos en 4-bit, más overhead de activaciones y caché KV; el repo ocupa 16,1 GB.
- Formato MLX, orientado a Apple Silicon con memoria unificada; no está pensado para GPUs NVIDIA en su forma actual.
- En Mac con 24 GB de memoria unificada (M2 Pro/M3 Pro o superiores) debería caber con margen ajustado; 32 GB o más ofrece margen cómodo.
- No cabe en GPUs de consumo con 8-12 GB VRAM en este formato; para GPUs NVIDIA habría que usar el modelo base en otro formato de cuantización.
- Despliegue: mlx-vlm (`python -m mlx_vlm.generate`). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este repo concreto.
- Latencia y throughput: no disponibles para la variante MLX 4-bit. El modelo base reporta ejecuciones en PPU-ZW810E y H200, pero sin cifras de latencia en la información proporcionada.
- La torre de visión se mantiene en BF16, por lo que las entradas de imagen consumen más memoria que el resto de la red.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/SingVL_S1_27B-MLX-4bit | 27B | no disponible | Apache-2.0 | MLX safetensors | 16,05 GB, Top-1 93,32% frente a BF16 |
| Xylolabs/SingVL_S1_27B-MLX-3bit | 27B | no disponible | Apache-2.0 | MLX safetensors | 13,93 GB, Top-1 88,54%, para entornos con poca memoria |
| Xylolabs/SingVL_S1_27B-MLX-6bit | 27B | no disponible | Apache-2.0 | MLX safetensors | 22,78 GB, Top-1 98,18% |
| Xylolabs/SingVL_S1_27B-MLX-8bit | 27B | no disponible | Apache-2.0 | MLX safetensors | 29,50 GB, Top-1 99,53% |
| inclusionAI/SingVL_S1_27B | 27B | no disponible | Apache-2.0 | safetensors (BF16) | Modelo base sin cuantizar |

No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado para tareas de decisión y puntuación, no para generación de texto libre; usarlo como chatbot generativo no es su propósito.
- Los benchmarks reportados corresponden al modelo base en BF16, no a la cuantización 4-bit MLX; la degradación medida es de Mean KL 0,030966 y Top-1 93,32% frente a BF16, lo que implica una pérdida de precisión no despreciable en tareas sensibles.
- La torre de visión en BF16 incrementa el consumo de memoria en entradas con imágenes.
- No se dispone de información sobre sesgos, idiomas soportados ni comportamiento fuera del inglés; la model card no detalla la composición del dataset de entrenamiento.
- No se indica la longitud de contexto máxima, lo que impide planificar despliegues con documentos largos.
- El formato MLX limita el despliegue a hardware Apple Silicon; no hay pesos GGUF ni compatibilidad declarada con vLLM, TGI o llama.cpp en este repo.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE del repo para conocer las modificaciones introducidas por la cuantización.
- El modelo tiene 31 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Repo Hugging Face: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-4bit
- Modelo base: https://huggingface.co/inclusionAI/SingVL_S1_27B
- Variante 3-bit: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-3bit
- Variante 6-bit: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-8bit
- Dataset de resultados del Decision Index (texto): https://huggingface.co/datasets/echoxvf/SingVL_S1_27B-DI-results/tree/ced7ce0232967486f5fb47061e25158c186dc188/runs/text
- Dataset de resultados del Decision Index (visión): https://huggingface.co/datasets/echoxvf/SingVL_S1_27B-DI-results/tree/ced7ce0232967486f5fb47061e25158c186dc188/runs/vision
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
