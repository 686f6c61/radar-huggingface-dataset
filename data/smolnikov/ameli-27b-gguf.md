# smolnikov/Ameli-27B-GGUF

## Resumen

Ameli-27B v0.8 es un modelo de lenguaje multimodal y orientado a agentes desarrollado por el Centro de Investigación Smolnikov (Kirill Smolnikov / CapyAgent), con prioridad explícita para el idioma ruso. Se distribuye bajo licencia Apache-2.0 y esta ficha cubre la variante cuantizada en GGUF publicada en Hugging Face, pensada para inferencia local con llama.cpp. El modelo combina generación de texto, razonamiento matemático, código, soporte de tool calling y visión, lo que lo sitúa en la categoría de modelos "todo en uno" para despliegues de agentes.

Con 27.320.697.856 parámetros totales (unos 27,3 mil millones), Ameli-27B se posiciona en el segmento de modelos densos de tamaño medio-grande, con un peso en disco de 16,35 GB en IQ4_XS y 17,72 GB en Q4_K_M. Incorpora un mecanismo nativo de decodificación especulativa (MTP, multi-token prediction) que, según el autor, eleva el throughput de 74,0 a 162,1 tok/s en llama-server, y un proyector de visión compacto de 629 MB en Q8_0.

La relevancia de este lanzamiento radica en su entrenamiento en tres etapas (SFT con rsLoRA, GSPO con importance sampling a nivel de secuencia y Length-Aware GSPO para reducir truncamientos en modo razonamiento) y en las mejoras declaradas frente a la versión v0.6, con saltos notables en MATH-500 (+23,2 puntos), HumanEval (+14,6) y BFCL v3 (+9,5). Es un modelo especialmente interesante para quienes necesitan un asistente bilingüe ruso-inglés con capacidades de agente y visión en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con capas de predicción multi-token (MTP, nextn_predict_layers=1) y proyector de visión multimodal |
| Parametros totales | 27.320.697.856 (27,3 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens (usado en la evaluación oficial con llama-server) |
| Tipos de cuantizacion | GGUF: Q4_K_M, IQ4_XS, Q8_0 (proyector de visión), BF16 (proyector de visión) |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors para los pesos originales según el repositorio |

## Arquitectura y entrenamiento

Ameli-27B es un transformer denso de aproximadamente 27,3 mil millones de parámetros que incorpora 15 tensores nativos de predicción multi-token (MTP) con `nextn_predict_layers=1`, lo que habilita decodificación especulativa integrada en llama-server. Dispone además de un proyector de visión multimodal independiente (mmproj) que se distribuye en dos variantes: Q8_0 (629 MB) y BF16 (931 MB), ambas validadas con una puntuación de 5/5 en pruebas de visión según el autor.

El entrenamiento se estructuró en tres etapas según la model card: primero un SFT con rsLoRA en BF16 durante 1.100 pasos sobre 25.785 ejemplos; después una etapa de GSPO (Group Sequence Policy Optimization) con importance sampling a nivel de secuencia y DAPO clip-higher para mejorar la precisión; y finalmente una etapa de Length-Aware GSPO orientada a reducir los truncamientos en modo razonamiento, que según el autor disminuyó los cortes en MATH-500 un 93,7 % (de 111 a 7 casos). El modelo emplea etiquetas think para el modo de razonamiento y se evaluó con `--reasoning-format deepseek` en llama-server. No se especifica en la información disponible el número total de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto conversacional multi-turno en ruso e inglés.
- Razonamiento matemático avanzado, con resultados destacados en MATH-500 (94,8 %) y GSM8K (96,44 %).
- Generación de código en Python y otros lenguajes, con 95,7 % en HumanEval y 93,4 % en MBPP.
- Tool calling y function calling, con 87,68 % de Macro AST en BFCL v3 Non-Live.
- Modo de razonamiento con etiquetas think y formato compatible con DeepSeek (`--reasoning-format deepseek`).
- Capacidades de agente multi-paso, evaluadas internamente con el conjunto Agent80 (96,2 % de acierto).
- Visión multimodal mediante proyector mmproj (imagen a texto).
- Decodificación especulativa nativa vía MTP para acelerar la generación.
- Capacidades multilingües limitadas a ruso e inglés.

## Casos de uso

- Atención al cliente en ruso: el modelo puede gestionar conversaciones multi-turno con hasta 40.960 tokens de contexto, adecuado para historiales largos de soporte técnico o consultas encadenadas en empresas que operan en el mercado rusoparlante.
- Agentes de automatización con tool calling: gracias a su 87,68 % en BFCL v3, puede integrarse en flujos que requieran invocar APIs, consultar bases de datos o ejecutar funciones externas de forma fiable.
- Asistente de programación en producción: con 95,7 % en HumanEval y soporte de tool calling, puede integrarse en pipelines de CI/CD para generación de tests, revisión de código o autocompletado contextualizado.
- Resolución de problemas matemáticos y analítica cuantitativa: su 94,8 % en MATH-500 y 96,44 % en GSM8K lo hacen apto para tutoría matemática, verificación de cálculos financieros o generación de problemas resueltos.
- Procesamiento de documentos con imágenes: el proyector de visión permite extraer información de capturas, diagramas o formularios escaneados, combinándolo con el razonamiento textual para tareas de extracción estructurada.
- Despliegue local en estaciones de trabajo: con 16,35 GB en IQ4_XS cabe en GPUs de 24 GB (RTX 3090/4090) o Macs de 32 GB, lo que permite asistentes privados sin conexión a la nube.
- Investigación en agentes bilingües ruso-inglés: útil para experimentos de razonamiento multi-paso, evaluación de GSPO o estudios sobre decodificación especulativa con MTP.

## Benchmarks y rendimiento

Resultados declarados por el autor para `Ameli-27B-Q4_K_M.gguf` con `temperature=0.0`, `ctx=40960`, `slots=2` en una NVIDIA A100-SXM4-40GB. Los valores no están verificados de forma independiente (`verified: false`).

| Benchmark | Metrica | v0.6 | v0.8 | Delta |
|---|---|---|---|---|
| MATH-500 | Accuracy | 71,6 % | 94,8 % (474/500) | +23,2 |
| HumanEval / HumanEval+ | pass@1 Base / Plus | 81,1 % / 75,6 % | 95,7 % / 92,1 % | +14,6 / +16,5 |
| MBPP / MBPP+ | pass@1 Base / Plus | 75,4 % / 64,0 % | 93,4 % / 78,8 % | +18,0 / +14,8 |
| GSM8K | Accuracy | 92,57 % | 96,44 % (1272/1319) | +3,87 |
| BFCL v3 Non-Live | Macro / Micro AST | 78,18 % / 80,56 % | 87,68 % / 88,79 % | +9,50 / +8,23 |
| IFEval | Prompt / Inst Strict | 78,37 % / 78,66 % | 85,95 % / 88,85 % | +7,58 / +10,19 |
| IFBench | Prompt / Inst Strict | no disponible | 51,33 % / 52,62 % | nuevo |
| MGSM-ru | Accuracy | 88,00 % | 85,60 % (214/250) | -2,40 |

Desglose de MATH-500 por niveles: L1 97,67 %, L2 98,89 %, L3 97,14 %, L4 92,97 %, L5 91,04 %. El autor reporta una reducción del 93,7 % en truncamientos de etiquetas think sobre MATH-500 (de 111 a 7).

## Requisitos de hardware

- VRAM estimada para inferencia: ~16,35 GB (IQ4_XS), ~17,72 GB (Q4_K_M), más ~0,6-0,9 GB adicionales si se usa el proyector de visión.
- GPU recomendadas: NVIDIA A100-SXM4-40GB (usada en la evaluación oficial con 40.960 tokens de contexto y 2 slots), H100 para mayor throughput, RTX 4090/3090 (24 GB) para Q4_K_M o IQ4_XS.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090, RTX 4080 Super (16 GB, justo para IQ4_XS con contexto reducido) y en Mac con 32 GB de memoria unificada.
- Opciones de despliegue: llama.cpp / llama-server (recomendado por el autor, con `--spec-type draft-mtp` para activar MTP), cualquier frontend compatible con GGUF (Ollama, LM Studio, text-generation-webui). vLLM y TGI no se mencionan en la información disponible para esta variante GGUF.
- Throughput declarado: 78,2 tok/s con IQ4_XS, 74,0 tok/s con Q4_K_M sin MTP y 162,1 tok/s con MTP activado (+119 %, 2,19x) en llama-server.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Ameli-27B v0.8 | 27,3 B (denso) | 40.960 | Apache-2.0 | ru, en | Visión, MTP, tool calling, foco ruso |
| Gemma 2 27B | 27 B (denso) | 8.192 | Gemma License | multilingüe | Sin visión nativa, sin MTP |
| Qwen2.5 32B | 32,5 B (denso) | 131.072 | Apache-2.0 | multilingüe | Contexto mayor, sin visión en la variante base |
| Mistral Small 24B | 24 B (denso) | 32.768 | Apache-2.0 | multilingüe | Sin visión nativa, sin MTP |

Los datos de los modelos comparados provienen de conocimiento general y no de la información proporcionada; verificar sus cifras exactas antes de tomar decisiones. No se dispone de comparaciones directas publicadas por el autor frente a estos modelos.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false`); tratar los valores como orientativos.
- El modelo está entrenado principalmente en ruso e inglés; su rendimiento en castellano u otros idiomas no está documentado y probablemente sea inferior.
- Riesgo de alucinación inherente a modelos de 27 B, especialmente en tareas de razonamiento abierto o consultas factuales sin verificación externa.
- El modo de razonamiento con etiquetas think puede generar truncamientos en contextos muy largos o con `max_tokens` insuficiente, aunque el autor reporta una reducción del 93,7 % en MATH-500.
- MGSM-ru empeoró respecto a v0.6 (-2,40 puntos), lo que sugiere una regresión en matemáticas en ruso que conviene validar en el caso de uso concreto.
- La licencia Apache-2.0 permite uso comercial, pero el modelo no incluye garantías ni auditorías de sesgo publicadas.
- No se especifican los datos de entrenamiento ni la composición del dataset, lo que dificulta evaluar sesgos o contaminación de benchmarks.
- La variante GGUF está optimizada para llama.cpp; el soporte en vLLM o TGI no está documentado para esta versión.
- El proyector de visión debe cargarse por separado y su calidad depende del backend (mmproj Q8_0 o BF16).

## Enlaces

- Hugging Face: https://huggingface.co/smolnikov/Ameli-27B-GGUF
- Colección Ameli en Hugging Face: https://huggingface.co/smolnikov/ameli
- Repositorio GitHub: https://github.com/smolnikov-k/ameli
- Demo / sitio del proyecto: https://ameliai.ru
- JSON de benchmarks: https://huggingface.co/smolnikov/Ameli-27B-GGUF/blob/main/benchmarks_public.json
