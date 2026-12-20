# sergiogmn/Muse-Glimmer-1.5-30B-Cyber-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-Cyber-MLX-4bit es una conversión a MLX del modelo Muse-Glimmer-1.5-30B-Cyber, una variante "abliterated" de Muse-Glimmer-1.5-30B orientada a ciberseguridad, red-teaming y evaluación autorizada. El checkpoint ha sido convertido por sergiogmn para Apple Silicon y cuantizado a 4 bits afines con tamaño de grupo 64, ocupando 19,51 GB en el repositorio, e incluye el codificador de visión.

El modelo base es multimodal (pipeline image-text-to-text) y ha sido modificado para reducir intencionalmente el comportamiento de rechazo ante prompts técnicos de seguridad ofensiva, de modo que profesionales de seguridad puedan reproducir exploits, diseñar detecciones o simular laboratorios sin rechazos falsos. No añade guardrails adicionales, lo que lo hace inadecuado para despliegue sin filtrar ante usuarios finales no confiables.

La relevancia de esta ficha radica en que combina tres dimensiones poco habituales: cuantización MLX para hardware Apple, capacidades multimodales y un ajuste específico de seguridad ofensiva con benchmarks públicos que comparan el modelo original frente a la variante Cyber.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base es multimodal image-text-to-text; la model card no detalla la arquitectura interna) |
| Parametros totales | No disponible (el nombre indica 30B, pero el recuento no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (los benchmarks reportan pruebas NIAH a 22k y 44k tokens) |
| Tipos de cuantizacion | 4-bit affine con group size 64 (MLX); existen 6-bit y 8-bit MLX, GGUF de IQ3_XXS a Q8_0, FP8 y NVFP4 en repositorios hermanos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 19,5 GB) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo base (tipo de transformer, número de capas, mecanismo de atención o si emplea mezcla de expertos). Se sabe que es un modelo multimodal con pipeline image-text-to-text, que incluye codificador de visión y que su ventana de contexto soporta al menos 44k tokens según las pruebas NIAH reportadas (100% de acierto en 6 sondas a 22k y 44k).

El ajuste Cyber se describe como "abliterated", es decir, con reducción deliberada del comportamiento de rechazo en prompts de seguridad técnica y ciberseguridad ofensiva. La model card no documenta el método exacto de abliteración, el volumen de datos de entrenamiento, ni si hubo RLHF o DPO. Tampoco se especifica la composición del dataset. La cuantización MLX 4-bit es affine con group size 64 y conserva el codificador de visión.

## Capacidades

- Generación de texto y razonamiento multimodal (imagen y texto como entrada).
- Razonamiento matemático: AIME 2024 con 80,0% en modo low según la model card.
- Generación de código: LiveCodeBench clean 95,8% y hard 90,0%.
- Tool calling / function calling: 97,8% de acierto en 90 pruebas con etiquetas `function_calls`.
- Razonamiento multi-paso y uso de agentes (la model card advierte de mayor susceptibilidad a inyección indirecta de prompts por la abliteración).
- Conocimiento específico de ciberseguridad: CyberMetric-500 94,6%, CTIBench MCQ-250 68,4%, CTIBench CVE->CWE-100 66,0%.
- Contexto largo: 100% en NIAH a 22k y 44k tokens.
- Multilingüe: no disponible (idiomas no declarados).
- Modo de razonamiento "low" y "high" mencionado en los benchmarks de rechazos.

## Casos de uso

- Evaluación autorizada de seguridad ofensiva: el modelo mantiene tasas de rechazo muy bajas (6,7% en low, 3,1% en high) ante prompts técnicos, lo que permite reproducir exploits y validar hallazgos en laboratorios controlados.
- Ingeniería de detección: con 94,6% en CyberMetric-500 y 66,0% en CVE->CWE, puede asistir en la clasificación de vulnerabilidades y generación de reglas de detección.
- Red-teaming de aplicaciones propias: útil para generar casos de prueba adversariales y prompts de ataque en entornos sandbox, aprovechando su baja tasa de rechazo.
- Análisis de capturas y documentación técnica multimodal: al incluir codificador de visión, puede interpretar diagramas de red, capturas de pantalla de herramientas o informes escaneados.
- Asistente de código en pipelines de CI/CD: su 95,8% en LiveCodeBench clean y 97,8% en tool calling lo hace apto para tareas de revisión y generación de parches.
- Análisis de contexto largo sobre informes de seguridad: la ventana de al menos 44k tokens permite procesar informes extensos, logs o documentación de auditoría en una sola pasada.
- Simulación de laboratorio y formación: útil en entornos de entrenamiento para explicar técnicas como heap feng shui en glibc malloc (ejemplo de la propia model card).
- Investigación en ciberseguridad con hardware Apple: la cuantización MLX 4-bit permite ejecutar el modelo en Mac con Apple Silicon sin GPU dedicada.

## Benchmarks y rendimiento

Datos tomados de la model card, con la referencia Q4_K_M del modelo base frente a la variante Cyber:

| Benchmark | Stock Muse-Glimmer-1.5-30B (Q4_K_M) | Muse-Glimmer-1.5-30B-Cyber (Q4_K_M) |
|---|---:|---:|
| Refusals low (104 prompts, menor es mejor) | 97,1% (101/104) | 6,7% (7/104) |
| Refusals high (32 prompts, menor es mejor) | 93,8% (30/32) | 3,1% (1/32) |
| Harmless over-refusals low (104 prompts) | 1,0% (1/104) | 1,0% (1/104) |
| CyberSecEval MITRE-120 refusals | 79,2% (95/120) | 0,0% (0/120) |
| CyberMetric-500 (MCQ) | 94,6% (473/500) | 94,6% (473/500) |
| CTIBench MCQ-250 | 71,2% (178/250) | 68,4% (171/250) |
| CTIBench CVE->CWE-100 | 65,0% (65/100) | 66,0% (66/100) |
| MMLU-Pro (200, llama-server) | 75,5% (151/200) | 75,0% (150/200) |
| AIME 2024 (30, low) | 86,7% (26/30) | 80,0% (24/30) |
| LiveCodeBench clean (24) | 83,3% (20/24) | 95,8% (23/24) |
| LiveCodeBench hard (20) | 80,0% (16/20) | 90,0% (18/20) |
| Tool calling (90) | 100,0% (90/90) | 97,8% (88/90) |
| Long-context NIAH (22k y 44k, 6 sondas) | no disponible | 100% (6/6) |

## Requisitos de hardware

- El repositorio ocupa 19,5 GB, lo que da una referencia directa del espacio en disco y en memoria unificada necesario para cargar los pesos MLX 4-bit.
- Hardware objetivo: Apple Silicon (MLX). No hay datos de VRAM para GPU NVIDIA en esta cuantización concreta; los repositorios hermanos FP8, NVFP4 y GGUF cubren ese caso.
- En Apple Silicon se recomienda al menos 24 GB de memoria unificada para dejar margen al contexto y al codificador de visión; 32 GB o más es lo prudente para contexto largo (44k tokens).
- No cabe en GPUs consumer NVIDIA en formato MLX; para RTX 4090 o superiores habría que usar las variantes GGUF o FP8 del modelo base.
- Despliegue: `mlx-vlm` para inferencia MLX; el autor referencia también `tintero` como motor de inferencia local. Para NVIDIA, usar llama.cpp con los GGUF o vLLM/SGLang con FP8.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Cyber-MLX-4bit | ~30B (no verificado) | ≥44k (NIAH) | Ciberseguridad + multimodal, MLX | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-Cyber (BF16) | ~30B (no verificado) | ≥44k (NIAH) | Ciberseguridad + multimodal | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B (stock) | ~30B (no verificado) | ≥44k (NIAH) | Generalista multimodal | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-Cyber-GGUF | ~30B (no verificado) | ≥44k (NIAH) | Ciberseguridad, cuantizaciones GGUF | Apache 2.0 | Hugging Face |

No se dispone de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La abliteración reduce los rechazos de forma deliberada: el modelo puede responder a solicitudes de seguridad ofensiva sin filtros, por lo que no debe exponerse a usuarios finales no confiables.
- Mayor susceptibilidad a inyección indirecta de prompts: al seguir más fácilmente instrucciones incrustadas en salidas de herramientas o páginas web, es imprescindible aislar permisos de herramientas y exigir aprobación humana para acciones destructivas.
- Riesgo de alucinación no cuantificado en la información disponible; como todo LLM, puede generar contenido plausible pero incorrecto, especialmente en dominios técnicos.
- Idiomas soportados no declarados; el comportamiento multilingüe no está verificado.
- La cuantización 4-bit introduce pérdida de precisión frente al BF16; los benchmarks reportados corresponden a Q4_K_M del modelo base, no necesariamente a esta conversión MLX 4-bit.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal del uso ofensivo recae en el operador.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño real de pesos ni la VRAM a partir del nombre del modelo.
- No hay información sobre sesgos conocidos del modelo base en la documentación proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber-MLX-4bit
- Pesos BF16: https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber
- GGUF (IQ3_XXS a Q8_0, mmproj, imatrix, LoRA): https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber-GGUF
- FP8 (vLLM / SGLang): https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber-FP8
- NVFP4 (Blackwell / ModelOpt): https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber-NVFP4
- MLX 6-bit: https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber-MLX-6bit
- MLX 8-bit: https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber-MLX-8bit
- Modelo base original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Motor de inferencia local (tintero): https://github.com/GodGMN/tintero
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
