# Squezilia/Senna-Bilge-9B

## Resumen

Senna-Bilge-9B es un modelo de lenguaje de 9,03B parametros desarrollado por Squezilia como post-entrenamiento comunitario sobre el checkpoint base BILGEM-AI/Bilge-9B-base, un modelo turco de arquitectura Qwen3 Causal LM con vocabulario de 144.000 tokens y ventana de contexto nativa de 40.960 tokens. El modelo se entrena integramente en BF16 puro, sin atajos de cuantizacion, mediante un pipeline de cinco etapas que combina cuatro fases de SFT de parametros completos, anclaje de pesos WiSE-FT y DPO con rejection sampling on-policy y recompensas verificables deterministas.

El objetivo principal es dotar al modelo base de capacidades de razonamiento hibrido conmutable (modo thinking activado o desactivado mediante plantilla ChatML de Qwen3), tool calling nativo bilingue en turco e ingles con soporte de llamadas simples, multiples y paralelas, y una mejora sustancial en matematicas y razonamiento practico en turco. Destaca por su comportamiento de abstencion ante herramientas irrelevantes (92,92% en BFCL v3 Irrelevance) y por alcanzar 70,99% en GSM8K-TR, practicamente empatando con Qwen3-8B (71,07%).

Es relevante ahora porque cubre un nicho poco atendido: modelos abiertos de rango 8B-12B con razonamiento y agentic tool calling de calidad en turco, un idioma con escasa representacion en modelos frontera. Su licencia bilge-community-1.0 restringe el uso comercial sin revisar los terminos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 Causal LM (transformer decoder-only) |
| Parametros totales | 9,03B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens (nativo) |
| Tipos de cuantizacion | BF16 (entrenado y publicado en BF16 puro); no se documentan GGUF ni otras |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (licencia "other") |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Senna-Bilge-9B parte de BILGEM-AI/Bilge-9B-base, un transformer causal denso con arquitectura Qwen3, 9,03B parametros, vocabulario de 144.000 tokens y ventana de contexto nativa de 40.960 tokens. El post-entrenamiento se ejecuta en cinco etapas: cuatro fases de SFT de parametros completos en BF16, un anclaje WiSE-FT del 5% de los pesos del modelo base (con embed_tokens y lm_head bloqueados al 100% respecto a la etapa 4) y una fase final de On-Policy Rejection-Sampling DPO con anclaje KL (beta=0,1, rpo_alpha=0,1, LoRA r=32, alpha=64) sobre 1.718 pares estrictamente descontaminados por 10-gramas y verificados de forma determinista, fusionados de vuelta a BF16 puro.

La innovacion tecnica principal es la combinacion de reasoning hibrido conmutable mediante etiquetas think (activables o desactivables via enable_thinking en la plantilla ChatML oficial de Qwen3) y tool calling bilingue nativo con marcadores tools, tool_call y tool_response. El entrenamiento con recompensas verificables deterministas en la fase DPO busca mejorar la fidelidad de las respuestas de razonamiento y la abstencion ante herramientas irrelevantes, sin recurrir a cuantizacion durante el entrenamiento.

## Capacidades

- Generacion de texto en turco e ingles con ventana de contexto de 40.960 tokens.
- Razonamiento hibrido conmutable: modo thinking explicito (etiquetas think) o respuesta directa rapida mediante enable_thinking=True/False.
- Razonamiento matematico en turco (70,99% en GSM8K-TR) y razonamiento practico (40,59% en Global PIQA-TR).
- Tool calling y function calling nativo: llamadas simples, multiples y paralelas en turco e ingles con marcadores tools, tool_call y tool_response.
- Abstencion ante herramientas irrelevantes: 92,92% en BFCL v3 Irrelevance, util para evitar alucinacion de llamadas.
- Soporte de agentes y razonamiento multi-paso mediante cadenas de pensamiento y encadenamiento de llamadas a herramientas.
- Capacidades multilingues limitadas a turco e ingles.
- Evaluacion en comprension lectora (Belebele-TR 63,00%), conocimiento (TurkishMMLU 30,33% 0-shot, 43,56% con CoT) e INCLUDE-TR (44,16%).
- No se documentan capacidades de vision, audio ni generacion de imagenes.

## Casos de uso

- Atencion al cliente en turco: el modelo gestiona conversaciones multi-turno con hasta 40.960 tokens de contexto, manteniendo el historial completo y respondiendo en turco o ingles segun el usuario, con modo thinking desactivable para respuestas de baja latencia.
- Agentes de automatizacion con herramientas: integrado en orquestadores que exponen APIs como funciones, el modelo decide cuando llamar, encadenar o abstenerse (92,92% de abstencion en BFCL Irrelevance) evitando llamadas erroneas en produccion.
- Asistencia matematica educativa en turco: con 70,99% en GSM8K-TR, es adecuado para tutoria de problemas aritmeticos de primaria y secundaria en turco, mostrando el razonamiento paso a paso mediante el modo thinking.
- Generacion de codigo y scripts con soporte de function calling: util en pipelines de CI/CD donde el modelo invoca herramientas de build, test o despliegue en entornos bilingues turco/ingles.
- Procesamiento de documentos largos en turco: resumen, extraccion de entidades y QA sobre contratos o informes de hasta 40.960 tokens, aprovechando la ventana nativa sin truncado agresivo.
- Clasificacion y enrutado de intenciones con function calling: en sistemas de soporte interno, el modelo decide que herramienta o departamento corresponde a cada peticion y devuelve argumentos estructurados validables por AST.
- Razonamiento hibrido para entornos con presupuesto de latencia: en aplicaciones donde el modo thinking es demasiado lento, enable_thinking=False ofrece respuestas directas con el mismo checkpoint.
- Evaluacion comparativa de modelos turcos: referencia abierta para investigadores que necesitan un baseline 8B-12B con benchmarks publicados en turco (TurkishMMLU, Belebele-TR, GSM8K-TR, BFCL v3).

## Benchmarks y rendimiento

Resultados publicados por el autor en el leaderboard de la model card (harness BF16 identico):

| Modelo | Params | TurkishMMLU (0-shot) | Belebele-TR | INCLUDE-TR | TokSuite-TR | Global PIQA-TR | GSM8K-TR | BFCL-AST | BFCL-Irrel | Massive-TR-Fn |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Senna-Bilge-9B (final) | 9,0B | 30,33% (CoT: 43,56%) | 63,00% | 44,16% | 55,72% | 40,59% | 70,99% | 60,88% | 92,92% | 40,21% |
| Bilge-9B-base | 9,0B | 34,78% | 71,11% | 54,20% | 76,65% | 32,04% | 51,48% | — | — | — |
| Qwen3-8B | 8,2B | 60,00% | 81,00% | 55,47% | 68,28% | 35,59% | 71,07% | 90,94% | 85,00% | 69,84% |
| Trendyol-LLM-8B-T1 | 8,2B | 55,11% | 78,11% | 55,29% | 68,76% | 38,58% | 63,78% | — | — | — |
| Turkish-Gemma-9b-T1 | 9,2B | 55,00% | 78,33% | 59,12% | 79,07% | 51,48% | — | — | — | — |
| GLM-Z1-9B-0414 | 9,4B | 37,00% | 61,33% | 46,72% | 53,30% | 34,11% | 67,65% | — | — | — |
| Ministral-8B-Instruct-2410 | 8,0B | 31,44% | 67,89% | 46,72% | 64,57% | 36,05% | 62,34% | — | — | — |
| DeepSeek-R1-Distill-Llama-8B | 8,0B | 24,33% | 46,00% | 35,77% | 44,44% | 33,61% | 47,30% | — | — | — |
| Gemma-3-12b-it (ref. 12B) | 12,2B | 61,78% | 85,33% | 58,58% | 78,74% | 48,90% | 84,13% | — | — | — |

Ablation Stage 4 SFT vs. Stage 5 RS-DPO:

| Metrica | Bilge-9B-base | Stage 4 (SFT) | Stage 5 (RS-DPO) | Delta (5 vs 4) |
|---|---:|---:|---:|---:|
| GSM8K-TR | 51,48% | 65,68% | 70,99% | +5,31% |
| TurkishMMLU-CoT (T=0,6) | 34,78% (raw) | 38,22% | 43,56% | +5,34% |
| Answer Parsed Rate (<=1536 tok) | — | 60,22% | 68,67% | +8,45% |
| Accuracy on Parsed Answers | — | 63,47% | 63,43% | -0,04% |
| BFCL-Irrel | — | 89,17% | 92,92% | +3,75% |
| TokSuite-TR | 76,65% | 53,46% | 55,72% | +2,26% |
| Massive-TR-Fn | — | 38,62% | 40,21% | +1,59% |
| Belebele-TR | 71,11% | 62,44% | 63,00% | +0,56% |
| TurkishMMLU (raw 0-shot) | 34,78% | 30,33% | 30,33% | +0,00% |

Nota: Turkish-Gemma-9b-T1 omite GSM8K-TR por cuello de botella de throughput con atencion eager de Gemma-2 bajo generate() de HF.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18-20 GB para pesos (9,03B x 2 bytes) mas overhead de KV cache; en cuantizacion de 8 bits rondaria 10-12 GB, y en 4 bits 6-8 GB (no se publican pesos cuantizados, habria que generarlos).
- GPU recomendadas para BF16: A100 40GB, H100 80GB o L40S; una RTX 4090 (24GB) puede ejecutar el modelo en BF16 con contexto moderado, y con cuantizacion 4/8 bits cabe comodamente.
- Cabe en GPU consumer: si en RTX 3090/4090 (24GB) en BF16 con contexto limitado; en RTX 4080 (16GB) o inferiores requiere cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), vLLM, TGI y llama.cpp/Ollama tras conversion a GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints gestionados tipo HF Inference Endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Params | Contexto | GSM8K-TR | BFCL-AST | BFCL-Irrel | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---|---|
| Senna-Bilge-9B | 9,0B | 40.960 | 70,99% | 60,88% | 92,92% | bilge-community-1.0 | HF (Squezilia/Senna-Bilge-9B) |
| Qwen3-8B | 8,2B | 40.960 (Qwen3) | 71,07% | 90,94% | 85,00% | Apache 2.0 (Qwen3) | HF oficial |
| Trendyol-LLM-8B-T1 | 8,2B | no disponible | 63,78% | — | — | no disponible | HF |
| Turkish-Gemma-9b-T1 | 9,2B | no disponible | — | — | — | no disponible | HF |
| GLM-Z1-9B-0414 | 9,4B | no disponible | 67,65% | — | — | no disponible | HF |

Senna-Bilge-9B iguala a Qwen3-8B en GSM8K-TR (70,99% vs 71,07%, diferencia de 1 problema sobre 1.319) y supera a Trendyol-LLM-8B-T1 y GLM-Z1-9B-0414 en matematicas turcas, pero queda muy por debajo de Qwen3-8B en tool calling estricto (BFCL-AST 60,88% vs 90,94%) y en Massive-TR-Fn (40,21% vs 69,84%). Su punto fuerte frente a Qwen3-8B es la abstencion ante herramientas irrelevantes (92,92% vs 85,00%).

## Limitaciones y advertencias

- Rendimiento inferior al modelo base en varias tareas: TurkishMMLU 0-shot cae de 34,78% a 30,33%, Belebele-TR de 71,11% a 63,00%, INCLUDE-TR de 54,20% a 44,16% y TokSuite-TR de 76,65% a 55,72%. El post-entrenamiento degrada conocimiento general y comprension lectora.
- Tool calling estricto (BFCL-AST 60,88%) muy por debajo de Qwen3-8B (90,94%): riesgo alto de argumentos incorrectos en produccion si no se valida el AST.
- Riesgo de alucinacion en conocimiento factual, dado el bajo TurkishMMLU 0-shot (30,33%) y la caida respecto al base.
- Cobertura linguistica limitada a turco e ingles; no se garantiza calidad en otros idiomas.
- Licencia bilge-community-1.0 (etiquetada como "other"): es necesario revisar los terminos en https://bilge.gov.tr/license antes de uso comercial; no es una licencia permisiva tipo Apache o MIT.
- Modelo comunitario con 0 descargas y 0 likes en el momento de la ficha: ecosistema, soporte y validacion externa practicamente inexistentes.
- El modo thinking incrementa el consumo de tokens (hasta 1.536 tokens nuevos en evaluacion CoT) y la latencia; el Answer Parsed Rate en CoT es solo 68,67%, lo que implica respuestas truncadas en un tercio de los casos bajo ese presupuesto.
- No se publican pesos cuantizados ni recetas de cuantizacion; el despliegue en hardware limitado requiere conversion propia.
- El modelo se apoya en la plantilla ChatML de Qwen3; usar plantillas distintas puede romper el modo thinking o el tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Squezilia/Senna-Bilge-9B
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia: https://bilge.gov.tr/license
- Dataset GSM8K-TR: https://huggingface.co/datasets/malhajar/gsm8k_tr-v0.2
- Dataset Massive-Agents: https://huggingface.co/datasets/AmazonScience/massive-agents
- No se proporcionan enlaces a paper, blog, repositorio de codigo ni demo adicionales en la informacion disponible.
