# Xylolabs/Pine-1

## Resumen

Pine-1 es un modelo multimodal de tipo Mixture-of-Experts (MoE) desarrollado por Xylolabs mediante ajuste fino supervisado y aprendizaje por refuerzo verificable sobre `Qwen/Qwen4-35B-A3B`. Está orientado a razonamiento, generación de código y uso de herramientas, con soporte específico para inglés y coreano. El modelo conserva el codificador de visión de su base y añade una cabeza nativa de predicción multi-token (MTP) que acelera la decodificación.

La arquitectura combina capas híbridas de Gated DeltaNet y atención dispersa (sparse attention) en un esquema de 40 capas, con 256 expertos enrutados de los que se activan 8 más uno compartido por token. El modelo total declara 35B de parámetros con 3B activos por token, más un embedding n-gram de 20B. La longitud máxima de contexto alcanza 1.048.576 posiciones, lo que lo sitúa en la categoría de contexto largo.

Su relevancia actual radica en el rendimiento declarado en benchmarks de razonamiento (AIME 2026, GPQA Diamond) y conocimiento coreano, superando a su modelo base en varias tareas, con licencia Apache-2.0 que facilita el uso comercial. El repositorio ocupa 113,7 GB y los pesos completos declarados en el Hub suman 56.823.261.843 parámetros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida (Gated DeltaNet + Sparse Attention) + codificador de visión + MTP nativo |
| Parámetros totales | 35B (más 20B de embedding n-gram) según model card; 56.823.261.843 según metadatos del Hub |
| Parámetros activos | 3B por token (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens (max position embeddings) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre `Qwen/Qwen4-35B-A3B` con una arquitectura híbrida de 40 capas organizadas en 10 bloques de 3 capas Gated DeltaNet más 1 capa de sparse attention. La dimensión oculta es 2.048, con 32 cabezas V y 16 QK (dimensión 128) en DeltaNet, y 16 cabezas Q y 2 KV (dimensión 256) en la atención dispersa. El MoE cuenta con 256 expertos enrutados de dimensión 512, de los que se activan 8 más uno compartido. El vocabulario es de 248.320 tokens con LM head no atada, y se conserva intacto el codificador de visión de la base.

El post-entrenamiento consistió en ajuste fino supervisado en inglés y coreano más aprendizaje por refuerzo verificable. La cabeza MTP nativa (31 tensores, K=1..3) se entrenó con los pesos base congelados, con una deriva de logits base declarada de 0.000000 y tasas de aceptación de token del 82,0% (K=1), 74,1% (K=2) y 66,4% (K=3), lo que habilita decodificación especulativa interna.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento extendido (variante Full) y modo estándar (Std).
- Generación y comprensión de código, con soporte para benchmarks de programación competitiva y funcional.
- Capacidades matemáticas avanzadas (AIME, HMMT, MATH-500).
- Comprensión de imágenes mediante el codificador de visión heredado (evaluado en MMMU-Pro).
- Soporte de tool calling y function calling (evaluado en BFCL v4 y AutomationBench).
- Razonamiento agéntico y automatización de flujos multi-paso.
- Capacidades multilingües centradas en inglés y coreano, con conocimiento específico de cultura y exámenes coreanos.
- Contexto largo de hasta 1.048.576 tokens para tareas de recuperación y razonamiento sobre documentos extensos.
- Decodificación especulativa nativa mediante la cabeza MTP.

## Casos de uso

- Razonamiento matemático y científico asistido: el modelo puede resolver problemas de competición y derivaciones multi-paso, adecuado por su rendimiento declarado en AIME 2026 (83,3%) y GPQA Diamond (86,4%).
- Generación de código en producción: con soporte de tool calling y buenos resultados en HumanEval+ (78,7%) y MBPP+ (80,2%), puede integrarse en pipelines de CI/CD para generación, revisión y corrección de código.
- Agentes de automatización de flujos: su rendimiento en BFCL v4 (73,0%) y AutomationBench lo hace apto para orquestar llamadas a APIs y tareas encadenadas.
- Atención al cliente en coreano e inglés: la ventana de contexto de más de un millón de tokens permite gestionar conversaciones multi-turno con historial extenso y documentación adjunta.
- Análisis de documentos largos y recuperación de información: con contexto de 1M tokens y AA-LCR de 29,0%, sirve para resumir y extraer datos de contratos, informes o expedientes.
- Procesamiento multimodal de imágenes con texto: el codificador de visión permite describir capturas, extraer información de gráficos o responder preguntas sobre imágenes (MMMU-Pro 70,7%).
- Evaluación y tutoría en contexto educativo coreano: su conocimiento específico (CSAT 2027, KMMLU-Pro) lo hace útil para sistemas de preparación de exámenes.

## Benchmarks y rendimiento

Resultados declarados en la model card (variante Full salvo indicación):

| Categoría | Benchmark | Pine-1 (Full) | Qwen4-35B-A3B | Raon-1-mini | Kanana-2-30B-Inst |
|---|---|---:|---:|---:|---:|
| Razonamiento | AIME 2026 | 83,3% | 50,0% | 30,0% | 23,3% |
| Razonamiento | GPQA Diamond | 86,4% | 70,7% | 54,6% | 49,5% |
| Razonamiento | MATH-500 | 84,8% | 78,4% | 74,4% | 83,6% |
| Razonamiento | HLE (Text) | 18,6% | 11,4% | 13,8% | 7,2% |
| Código | LiveCodeBench v6 | 57,7% | 36,6% | 58,9% | 29,7% |
| Código | HumanEval+ (pass@1) | 78,7% | 76,2% | 63,4% | 66,5% |
| Código | MBPP+ (pass@1) | 80,2% | 76,2% | 75,1% | 61,4% |
| Instrucciones | IFEval (EN, Inst/Prompt) | 90,4% / 85,6% | 74,3% / 69,0% | 81,7% / 82,3% | 91,6% / 87,8% |
| Instrucciones | IFBench (Inst/Prompt) | 50,9% / 48,7% | 22,1% / 22,0% | 36,6% / 38,0% | 50,6% / 46,7% |
| Contexto largo | AA-LCR | 29,0% | 13,0% | 31,0% | 17,0% |
| Agentes | BFCL v4 (Micro) | 73,0% | 70,3% | 80,6% | 80,2% |
| Conocimiento | MMLU-Pro | 83,6% | 64,7% | 78,9% | 49,6% |
| Conocimiento | SuperGPQA | 64,8% | 41,3% | 58,8% | 29,3% |
| Visión | MMMU-Pro (10-opt) | 70,7% | 72,3% | - | - |
| Coreano | CLIcK (Micro) | 79,8% | 78,4% | 74,7% | 71,2% |
| Coreano | KMMLU-Pro 2026 (Micro) | 70,2% | 65,9% | 59,7% | 57,3% |
| Coreano | KoBALT-700 | 55,1% | 50,7% | 36,7% | 32,1% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con pesos safetensors de 113,7 GB en el repositorio, la inferencia en precisión completa exige múltiples GPU de alta capacidad.
- GPU recomendadas: para pesos completos, clústeres con A100/H100 de 80 GB en paralelo; no se especifican requisitos oficiales.
- Cabe en GPU de consumo: no disponible; con cuantización agresiva podría intentarse en GPUs de 24 GB, pero no hay datos oficiales de cuantizaciones publicadas.
- Opciones de despliegue: compatible con `transformers`; no se confirman integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles; la cabeza MTP podría mejorar la decodificación especulativa, pero no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Pine-1 | 35B (3B activos) | 1.048.576 | Apache-2.0 | Multimodal, EN/KO, MTP nativo |
| Qwen4-35B-A3B | 35B (3B activos) | no disponible | no disponible | Modelo base; Pine-1 lo supera en razonamiento y conocimiento |
| Raon-1-mini | no disponible | no disponible | no disponible | Mejor en LiveCodeBench v6 y BFCL v4, peor en razonamiento |
| Kanana-2-30B-Inst | 30B | no disponible | no disponible | Mejor en IFEval EN, peor en razonamiento y código |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo en la model card.
- Riesgo de alucinación: el índice AA-Omniscience es -9,33, lo que indica una tasa de respuestas incorrectas o no fundamentadas considerable en conocimiento factual.
- Limitaciones de idioma: el soporte declarado se limita a inglés y coreano; el rendimiento en otros idiomas no está evaluado.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B.
- Caveat de producción: el modelo se distribuye como "Preview" y con pocas descargas (62) y sin likes, lo que sugiere validación comunitaria limitada.
- Los benchmarks son declarados por el autor y no se han verificado de forma independiente.
- El rendimiento en tareas agénticas (AutomationBench 26,7% pass) es inferior al de su modelo base, lo que limita su uso en automatización compleja.
- No se publican detalles sobre cuantizaciones ni requisitos de hardware oficiales.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Pine-1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Página del autor: https://xylolabs.com/en/
- Organización en Hugging Face: https://huggingface.co/Xylolabs
- GitHub: https://github.com/XylolabsInc
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
