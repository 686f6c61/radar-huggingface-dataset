# Xylolabs/SingVL_S1_27B-MLX-3bit

## Resumen

SingVL_S1_27B-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo multimodal inclusionAI/SingVL_S1_27B, publicada por Xylolabs para su uso con la librería mlx-vlm en hardware Apple Silicon. El modelo base es un modelo de decisión multimodal construido sobre Qwen3.5-27B que responde preguntas con nombre sobre texto o JSON y hasta cuatro imágenes, devolviendo probabilidades calibradas sobre etiquetas candidatas en lugar de texto libre generativo.

La cuantización reduce el peso del repositorio a 13,93 GB manteniendo la torre de visión en BF16, lo que permite ejecutar un modelo de 27B de parámetros en equipos con memoria unificada limitada. Es relevante porque combina una arquitectura híbrida (atención bidireccional completa más Gated DeltaNet causal) con un formato de pesos optimizado para el ecosistema MLX, y porque publica métricas de degradación por cuantización (KL divergence y Top-1) medidos frente a BF16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: atención bidireccional completa + Gated DeltaNet (GDN) causal, sobre Qwen3.5-27B; incluye torre de visión |
| Parámetros totales | 27B (según el nombre del modelo base; recuento no verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 3-bit MLX (torre de visión en BF16); existen variantes 4-bit, 6-bit y 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), librería mlx |

## Arquitectura y entrenamiento

El modelo base SingVL_S1_27B es un modelo de decisión multimodal construido sobre Qwen3.5-27B. Cada pregunta se codifica como un prompt completo y el modelo puntúa las etiquetas candidatas en la última posición de entrada combinando atención bidireccional completa con Gated DeltaNet causal. Soporta tres modos de decisión: Choice (selecciona una opción y devuelve probabilidad por candidato), Noul (probabilidad de que una proposición sí/no sea verdadera) y Score (puntuación en 2-10 niveles ordenados, devolviendo probabilidad por nivel y nivel esperado).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización de Xylolabs emplea un esquema propio (referenciado en el repositorio como tensix-bfp-gptq) y publica métricas de fidelidad frente a BF16 medidas en NVIDIA H200 con cómputo FP32 de dequantización y TF32 desactivado. Para la variante 3-bit, la divergencia KL media es 0,088688 y el Top-1 es 88,54%, frente a 0,030966 y 93,32% en la variante 4-bit y 0,000463 y 99,53% en la 8-bit.

## Capacidades

- Decisión multimodal sobre texto, JSON y hasta cuatro imágenes por pregunta.
- Tres modos de salida con probabilidades calibradas: Choice, Noul y Score.
- Evaluación de preguntas de opción múltiple con devolución de probabilidad por candidato.
- Razonamiento sobre documentos e infografías (InfographicVQA 99,59 de precisión).
- Extracción de información de documentos (KIE CORD+FUNSD 96,55).
- Comprensión de interfaces y acciones web (Mind2Web 95,79).
- Selección de herramientas y APIs (BFCL 97,70; API-Bank 86,42).
- Clasificación de intenciones y moderación de contenido (BANKING77 94,09; CLINC150+OOS 97,71; Hateful Memes 85,49).
- Inferencia de relación textual y NLI (ContractNLI 87,09; ANLI 82,79).
- Razonamiento multimodal de nivel universitario (MMMU-Pro vision 61,04; GPQA Diamond 67,35).
- No se documenta soporte de tool calling generativo, agentes multi-paso ni modo de razonamiento extendido; el modelo está orientado a puntuación de etiquetas, no a generación libre.

## Casos de uso

- Enrutamiento de peticiones a modelos: usar el modo Choice para seleccionar entre varios modelos o rutas candidatas y obtener la probabilidad de cada opción, útil en pipelines de router con RouterBench (79,67 de calidad seleccionada).
- Selección de herramientas en agentes: el modo Choice con BFCL (97,70) permite elegir la función o API correcta entre un conjunto de candidatas antes de ejecutar una llamada.
- Clasificación de intenciones en atención al cliente: con BANKING77 (94,09 macro-F1) y CLINC150+OOS (97,71), el modelo asigna probabilidad a cada intención y detecta consultas fuera de dominio.
- Extracción de campos en documentos: KIE sobre CORD y FUNSD (96,55) permite puntuar valores candidatos extraídos de facturas y formularios.
- Moderación de contenido multimodal: Hateful Memes (85,49) permite evaluar pares imagen-texto con una probabilidad de contenido dañino.
- Comprensión de gráficos e infografías: InfographicVQA (99,59) y CharXiv (88,16) para responder preguntas sobre figuras y tablas en documentos técnicos.
- Verificación de afirmaciones y NLI: ContractNLI (87,09) y ANLI (82,79) para comprobar si un texto implica una proposición dada.
- Automatización de interfaces web: Mind2Web (95,79) para puntuar acciones candidatas sobre capturas de pantalla.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantización frente a BF16 (medidas en H200, cómputo FP32 de dequantización):

| Variante | Tamaño | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| MLX 3-bit | 13,93 GB | 0,095977 | 0,072647 | 0,097441 | 0,088688 | 88,54% |
| MLX 4-bit | 16,05 GB | 0,035996 | 0,025144 | 0,031757 | 0,030966 | 93,32% |
| MLX 6-bit | 22,78 GB | 0,005322 | 0,002158 | 0,002550 | 0,003343 | 98,18% |
| MLX 8-bit | 29,50 GB | 0,000972 | 0,000230 | 0,000186 | 0,000463 | 99,53% |

Resultados del modelo base en el Public Decision Index 0.3:

| Panel | Índice público | Peticiones correctas |
|---|---:|---:|
| Text | 75,76 | 140.178 / 140.178 |
| Vision | 84,3352 | 12.210 / 12.210 |

Resultados por benchmark del modelo base (panel Vision, 11 benchmarks):

| Benchmark | Precisión | Skill |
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

Resultados por benchmark del modelo base (panel Text, selección de 43 benchmarks):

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
| MMLU | accuracy | 90,34 | 87,12 |
| GPQA Diamond | accuracy | 67,35 | 56,46 |
| ARC-Easy | accuracy | 99,37 | 99,16 |
| ARC-Challenge | accuracy | 97,61 | 96,81 |
| WinoGrande | accuracy | 97,16 | 94,32 |

No se han publicado resultados de benchmarks específicos para la variante cuantizada 3-bit más allá de las métricas de KL y Top-1 frente a BF16.

## Requisitos de hardware

- Tamaño de pesos: 13,93 GB en disco para la variante 3-bit, con la torre de visión en BF16.
- Memoria necesaria para inferencia: por encima de los 14 GB de pesos, más overhead de activaciones y KV cache; no se publica un valor exacto de VRAM o memoria unificada.
- Hardware objetivo: Apple Silicon con memoria unificada suficiente para alojar los 13,93 GB de pesos más overhead; ejecutable con mlx-vlm.
- No es un formato ejecutable en GPUs NVIDIA con vLLM o TGI; la librería es mlx y está orientada a Apple Silicon.
- Las métricas de fidelidad se midieron en NVIDIA H200, pero solo como referencia de dequantización, no como entorno de despliegue.
- Latencia y throughput: no disponibles.
- Instalación: `pip install -U mlx-vlm` y ejecución con `python -m mlx_vlm.generate`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| SingVL_S1_27B-MLX-3bit | 27B (no verificado) | no disponible | Apache-2.0 | MLX safetensors, 3-bit | Hugging Face, 28 descargas |
| SingVL_S1_27B-MLX-4bit | 27B (no verificado) | no disponible | Apache-2.0 | MLX safetensors, 4-bit | Hugging Face |
| SingVL_S1_27B-MLX-6bit | 27B (no verificado) | no disponible | Apache-2.0 | MLX safetensors, 6-bit | Hugging Face |
| SingVL_S1_27B (base) | 27B (no verificado) | no disponible | Apache-2.0 | safetensors (BF16) | Hugging Face |

No se dispone de información sobre modelos comparables de otros autores en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización 3-bit degrada notablemente la fidelidad: KL media de 0,088688 y Top-1 de 88,54%, frente a 0,030966 y 93,32% en 4-bit; los benchmarks publicados corresponden al modelo base en BF16, no a esta variante.
- El modelo está diseñado para puntuar etiquetas candidatas (Choice, Noul, Score), no para generación libre de texto; usarlo como modelo conversacional o generativo no es su propósito documentado.
- Máximo de cuatro imágenes por pregunta según la descripción del modelo base.
- Restricción de 1.638.400 píxeles por imagen en la configuración de referencia del panel Vision.
- No se documentan sesgos conocidos ni comportamiento multilingüe; los idiomas soportados figuran como no disponibles.
- Licencia Apache-2.0, compatible con uso comercial; debe consultarse el archivo NOTICE para la revisión de origen y las modificaciones.
- El recuento de parámetros de 27B procede del nombre del modelo y no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Al ser un formato MLX, no es directamente desplegable en infraestructura GPU con vLLM, TGI o llama.cpp.
- Repositorio con 28 descargas y 0 likes; no hay evidencia de adopción en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-3bit
- Modelo base: https://huggingface.co/inclusionAI/SingVL_S1_27B
- Variante 4-bit: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-8bit
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Resultados del Decision Index (texto): https://huggingface.co/datasets/echoxvf/SingVL_S1_27B-DI-results/tree/ced7ce0232967486f5fb47061e25158c186dc188/runs/text
- Resultados del Decision Index (visión): https://huggingface.co/datasets/echoxvf/SingVL_S1_27B-DI-results/tree/ced7ce0232967486f5fb47061e25158c186dc188/runs/vision
- Guía de reproducción: inference/DECISION_INDEX.md (en el repositorio del modelo)
