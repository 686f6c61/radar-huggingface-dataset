# Xylolabs/SingVL_S1_27B-MLX-4bit

## Resumen

SingVL_S1_27B-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo multimodal SingVL_S1_27B, desarrollado originalmente por inclusionAI y cuantizado por Xylolabs. SingVL S1 27B es un modelo de decisión multimodal construido sobre el backbone Qwen3.5-27B que responde preguntas con nombre sobre texto o JSON y hasta cuatro imágenes. A diferencia de un modelo generativo habitual, puntúa etiquetas candidatas en la última posición de entrada mediante atención bidireccional completa combinada con Gated DeltaNet (GDN) causal, y devuelve distribuciones de probabilidad sobre las opciones.

El modelo soporta tres modos de decisión: Choice (selecciona una opción y devuelve probabilidad por candidato), Noul (probabilidad de que una proposición sí/no sea cierta) y Score (puntuación frente a 2-10 niveles ordenados, con probabilidad por nivel y nivel esperado). La versión aquí publicada está cuantizada a 4 bits con el vision tower mantenido en BF16 para su uso con `mlx-vlm`, ocupa 16,05 GB en el repositorio y está pensada para ejecutarse en hardware Apple Silicon vía MLX.

Es relevante ahora porque reduce el peso de un modelo de 27B multimodal a un tamaño manejable en equipos de consumo con memoria unificada, manteniendo una fidelidad de cuantización de 93,32% de acuerdo Top-1 y una divergencia KL media de 0,030966 frente a BF16 en los conjuntos evaluados por el autor de la cuantización. Su licencia Apache-2.0 facilita el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Multimodal basada en Qwen3.5-27B con atención bidireccional completa y Gated DeltaNet (GDN) causal; vision tower en BF16 |
| Parámetros totales | 27B (según el nombre del modelo base; recuento no verificado) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4 bits (MLX); el autor ofrece también 3, 6 y 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 16,05 GB |

## Arquitectura y entrenamiento

SingVL S1 27B parte de Qwen3.5-27B y añade una torre de visión que procesa hasta cuatro imágenes por pregunta. Cada pregunta se codifica como un prompt completo y el modelo puntúa las etiquetas candidatas en la última posición de entrada, combinando atención bidireccional completa con Gated DeltaNet (GDN) causal. Esta combinación le permite funcionar como un clasificador de decisión flexible en lugar de un generador autoregresivo clásico: no produce texto libre, sino probabilidades sobre opciones, proposiciones sí/no o niveles de puntuación.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en la información proporcionada. La cuantización de Xylolabs es de tipo 4 bits para los pesos del transformer con la torre de visión preservada en BF16, y las métricas de fidelidad se midieron en NVIDIA H200 con PyTorch 2.15.0+cu132, cómputo de desquantización en FP32 y TF32 desactivado, frente a BF16 sobre WikiText-2 (80x512), chat (37x512) y texto retenido (40x512).

## Capacidades

- Modelo de decisión multimodal sobre texto y JSON, con hasta cuatro imágenes por petición.
- Modo Choice: selección entre opciones con probabilidad por candidato.
- Modo Noul: probabilidad de verdad de proposiciones sí/no.
- Modo Score: puntuación frente a 2-10 niveles ordenados con probabilidad por nivel y nivel esperado.
- Procesamiento de imágenes con tope configurable de píxeles (1.638.400 en la evaluación pública de visión).
- Respuestas a preguntas con nombre y entrada estructurada en JSON.
- No es un modelo generativo de texto libre: no se documenta generación abierta, tool calling, agentes ni modo de razonamiento.
- Idiomas y capacidades multilingües: no disponibles.

## Casos de uso

- Enrutado de modelos y selección de calidad: usar RouterBench y el modo Score para asignar niveles ordenados a respuestas candidatas y elegir la mejor salida en un pipeline de inferencia con múltiples modelos.
- Moderación de contenido multimodal: aplicar el modo Noul a imágenes y texto (el benchmark Hateful Memes aparece en la evaluación de visión) para decidir si un contenido infringe una política.
- Clasificación de intenciones en atención al cliente: con CLINC150+OOS y BANKING77 evaluados, el modelo puede asignar una intención entre etiquetas candidatas con probabilidad calibrada.
- Selección de herramientas y APIs: con BFCL (97,70 de exactitud de caso) y API-Bank (86,42), puede elegir la herramienta o llamada correcta entre candidatos en un orquestador de agentes.
- Extracción de información de documentos: con KIE (CORD+FUNSD, 96,55) e InfographicVQA (99,59), puede puntuar campos candidatos extraídos de recibos, formularios e infografías.
- Verificación de contratos y afirmaciones: con ContractNLI (87,09 macro-F1) y ANLI (82,79 macro-F1), puede puntuar si una cláusula o proposición está respaldada por el texto.
- Evaluación de interfaces y agentes web: con Mind2Web (95,79) y RealWorldQA (87,27), puede puntuar si una acción o elemento de interfaz corresponde a un objetivo.
- Razonamiento visual sobre gráficos y diagramas: con CharXiv (88,16) y CV-Bench (90,48), puede clasificar preguntas sobre figuras y gráficos de artículos.

## Benchmarks y rendimiento

Fidelidad de la cuantización 4 bits frente a BF16 (medida en H200, desquantización en FP32, TF32 desactivado):

| Cuantización | Tamaño | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| MLX 3-bit | 13,93 GB | 0,095977 | 0,072647 | 0,097441 | 0,088688 | 88,54% |
| MLX 4-bit | 16,05 GB | 0,035996 | 0,025144 | 0,031757 | 0,030966 | 93,32% |
| MLX 6-bit | 22,78 GB | 0,005322 | 0,002158 | 0,002550 | 0,003343 | 98,18% |
| MLX 8-bit | 29,50 GB | 0,000972 | 0,000230 | 0,000186 | 0,000463 | 99,53% |

Public Decision Index 0.3 del modelo base:

| Panel | Índice público | Peticiones exitosas |
|---|---:|---:|
| Text | 75,76 | 140.178 / 140.178 |
| Vision | 84,3352 | 12.210 / 12.210 |

Resultados por benchmark de visión (11 benchmarks):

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

Resultados por benchmark de texto (43 benchmarks; se muestran los publicados en la model card):

| Benchmark | Métrica original | Raw | Skill |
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

No se publican resultados de MMLU completos ni de HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 16,1 GB (4 bits, vision tower en BF16). La VRAM o memoria unificada necesaria para inferencia es superior al peso de los archivos por el estado de KV y las activaciones; el tamaño exacto de VRAM no está disponible.
- Formato MLX: requiere hardware Apple Silicon (SoC M1/M2/M3/M4 y variantes Pro/Max/Ultra), con memoria unificada suficiente para alojar los 16,05 GB de pesos más estados de inferencia.
- En GPUs NVIDIA (A100, H100, RTX 4090) este paquete MLX no es desplegable directamente; habría que usar el modelo base SingVL_S1_27B en BF16 u otras cuantizaciones.
- Despliegue: librería `mlx-vlm` mediante `python -m mlx_vlm.generate`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este paquete.
- Latencia y throughput estimados: no disponibles para la cuantización MLX.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SingVL_S1_27B-MLX-4bit | 27B (4 bits, 16,05 GB) | No disponible | Índice público Text 75,76 / Vision 84,3352 (base); Top-1 93,32% frente a BF16 | Apache-2.0 | Hugging Face (MLX) |
| SingVL_S1_27B-MLX-3bit | 27B (3 bits, 13,93 GB) | No disponible | Top-1 88,54% frente a BF16 | Apache-2.0 | Hugging Face (MLX) |
| SingVL_S1_27B-MLX-6bit | 27B (6 bits, 22,78 GB) | No disponible | Top-1 98,18% frente a BF16 | Apache-2.0 | Hugging Face (MLX) |
| SingVL_S1_27B (base) | 27B | No disponible | Referencia BF16 | Apache-2.0 | Hugging Face |

No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de decisión, no un generador de texto libre: no responde preguntas abiertas ni produce texto conversacional; solo puntúa opciones, proposiciones o niveles.
- El recuento de parámetros (27B) procede del nombre del modelo y no está verificado.
- No se especifican idiomas soportados; el rendimiento fuera de inglés no está documentado.
- Existen sesgos conocidos probables en una torre de visión entrenada con datos web; el benchmark de moderación (Hateful Memes) obtiene un Skill de 70,98, el más bajo del panel de visión, lo que indica margen de mejora en ese dominio.
- Riesgo de alucinación en tareas de decisión: la salida es una distribución de probabilidad, que debe interpretarse con umbrales calibrados en producción.
- En benchmarks de texto con Skill bajo (RouterBench 52,33, Humicroedit 39,12, cfcolor 46,76) la calidad es limitada, pese a los Raw altos.
- La cuantización 4 bits introduce una divergencia KL media de 0,030966 y pierde un 6,68% de acuerdo Top-1 frente a BF16; para tareas sensibles a un punto porcentual puede requerirse la variante 6 u 8 bits.
- Restricción de plataforma: al estar en formato MLX, no funciona en GPUs NVIDIA ni AMD sin reconversión.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar el NOTICE del repositorio por las modificaciones introducidas por Xylolabs.
- La evaluación pública del modelo base se realizó en hardware PPU-ZW810E y con versiones específicas de PyTorch, Transformers y flash-linear-attention; la reproducibilidad en otros entornos no está garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-4bit
- Modelo base: https://huggingface.co/inclusionAI/SingVL_S1_27B
- Revisión base citada: https://huggingface.co/inclusionAI/SingVL_S1_27B/tree/4e42b47570d43d46cb45b5e1e5f11a3caa2c8920
- Variantes de cuantización: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-3bit, https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-6bit, https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-8bit
- Resultados de Decision Index (texto): https://huggingface.co/datasets/echoxvf/SingVL_S1_27B-DI-results/tree/ced7ce0232967486f5fb47061e25158c186dc188/runs/text
- Resultados de Decision Index (visión): https://huggingface.co/datasets/echoxvf/SingVL_S1_27B-DI-results/tree/ced7ce0232967486f5fb47061e25158c186dc188/runs/vision
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
