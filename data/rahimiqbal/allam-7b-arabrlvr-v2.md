# Rahimiqbal/ALLaM-7B-ArabRLVR-v2

## Resumen

ALLaM-7B-ArabRLVR-v2 es un ajuste fino (post-entrenamiento) del modelo humain-ai/ALLaM-7B-Instruct-preview, desarrollado por Rahimiqbal, orientado a razonamiento matematico y normativo en arabe mediante RLVR (Reinforcement Learning with Verifiable Rewards). El modelo parte de una arquitectura transformer tipo Llama con 7.000.559.616 parametros y se entrena sobre un entorno procedural de 8 dominios con verificadores deterministas (Z3 SMT, Lean 4.36.0, aritmetica racional exacta, normativa saudita de ZATCA, derecho laboral y herencia).

La relevancia del modelo radica en su enfoque en "soberania linguistica arabe": combina destilacion de cadena de pensamiento nativa en arabe (2.733 episodios con reward igual a 1.0) con GRPO on-policy y RFT mixto, fusionados mediante un model soup ponderado (0.60 M3-Distill + 0.25 Mixed-RFT + 0.15 Pure-GRPO). Segun la model card, supera a la base en +9,69 puntos porcentuales de media macro sobre 1.097 items de test sin fuga, con McNemar p = 1,91e-7, y se posiciona como el mejor modelo abierto de 7B-9B en su leaderboard de referencia.

El modelo esta publicado bajo licencia Apache 2.0, soporta arabe e ingles, y esta disponible en formato safetensors para transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (derivado de ALLaM-7B-Instruct-preview) |
| Parametros totales | 7.000.559.616 (aproximadamente 7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; la model card usa bf16) |
| Idiomas soportados | Arabe (ar) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de ALLaM-7B-Instruct-preview (version 7b-alpha-v2.33.0.30), con 7.000.559.616 parametros. El post-entrenamiento se realiza con ArabRLVR, un entorno procedural de 8 dominios con verificadores deterministas que incluyen Z3 SMT, Lean 4.36.0, aritmetica racional exacta sin coma flotante, examenes Qudrat sauditas, calculo de IVA y RETT de ZATCA, articulos 84-85 de la legislacion laboral saudita, herencia (Mirath), Zakat, ortografia abjad oriental y restricciones deterministas de Ar-IFEval.

El pipeline de entrenamiento combina tres componentes: destilacion de cadena de pensamiento nativa en arabe filtrada por verificador (2.733 episodios estrictamente con reward igual a 1.0 y sin solapamiento con test), GRPO puro on-policy (ALLaM-7B-Zero-GRPO) y RFT mixto. Los tres se fusionan mediante un model soup ponderado (0,60 M3-Distill + 0,25 Mixed-RFT + 0,15 Pure-GRPO). El dataset de entrenamiento asociado es Rahimiqbal/ArabRLVR-1K. No se detalla el numero total de tokens de entrenamiento ni la composicion completa del corpus base.

## Capacidades

- Generacion de texto conversacional en arabe e ingles con plantilla de chat (apply_chat_template).
- Razonamiento matematico con cadena de pensamiento explicita en arabe, incluyendo problemas aritmeticos de varios pasos y formato de respuesta final estructurado (por ejemplo, FINAL_ANSWER).
- Razonamiento normativo y regulatorio saudita: calculo de IVA y RETT (ZATCA), articulos 84-85 de la legislacion laboral, herencia (Mirath) y Zakat.
- Cumplimiento de restricciones de instrucciones en arabe (Ar-IFEval).
- Ortografia arabe avanzada, incluyendo abjad oriental.
- Capacidad de razonamiento en modo cadena de pensamiento nativo en arabe.
- No se documenta soporte explicito de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente en arabe con calculo normativo: el modelo puede resolver consultas sobre IVA, RETT o derechos laborales sauditas con pasos intermedios verificables, adecuado por su entrenamiento especifico en normativa ZATCA y legislacion laboral.
- Automatizacion de calculo de herencia (Mirath) y Zakat: util para herramientas de planificacion patrimonial en mercados arabes, donde el modelo demuestra 55% en el bloque de derecho laboral, Mirath y Zakat frente al 0% de la base.
- Generacion de codigo y razonamiento matematico en arabe: el modelo produce cadenas de pensamiento en arabe con verificacion aritmetica exacta, util en tutoria educativa y resolucion de problemas de examenes Qudrat.
- Evaluacion y cumplimiento de instrucciones en arabe (Ar-IFEval): puede usarse como componente de validacion de respuestas que deben cumplir restricciones de formato o contenido en arabe, con 75% en el bloque Ar-IFEval.
- Procesamiento de documentos administrativos sauditas: extraccion y calculo de impuestos o prestaciones sobre textos en arabe, apoyandose en su especializacion en normativa fiscal y laboral.
- Sistemas de tutoria matematica en arabe: el modelo genera explicaciones paso a paso en arabe con respuesta final estructurada, adecuado para plataformas educativas en la region.
- Investigacion en RLVR y post-entrenamiento: el modelo y su dataset asociado (ArabRLVR-1K) sirven como referencia reproducible para experimentos de RL con recompensas verificables en arabe.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 1.097 items de test sin fuga, en modo greedy bf16:

| Modelo | Parametros | ArabRLVR-Test (160) | Arabic-GSM8K (200) | ArMATH (200, OOD) | Arabic_EXAMS (537, OOD) | Macro Avg | Total (1.097) |
|---|---|---|---|---|---|---|---|
| humain-m3-research-preview (API) | 428B MoE | 94,38% | 94,50% | 96,50% | 64,06% | 87,36% | 79,95% |
| ALLaM-7B-ArabRLVR-v2 | 7B | 51,25% | 60,00% | 87,00% | 54,93% | 63,30% | 61,17% |
| QCRI/Fanar-1-9B-Instruct | 9B | 35,00% | 74,50% | 89,00% | 54,19% | 63,17% | 61,44% |
| Qwen/Qwen2.5-7B-Instruct | 7B | 32,50% | 72,50% | 92,50% | 51,02% | 62,13% | 59,80% |
| silma-ai/SILMA-9B-Instruct-v1.0 | 9B | 17,50% | 64,00% | 90,50% | 49,53% | 55,38% | 54,97% |
| humain-ai/ALLaM-7B-Instruct (base) | 7B | 21,88% | 55,50% | 82,50% | 54,56% | 53,61% | 55,06% |

Desglose en dominios soberanos sauditas (ArabRLVR-Test, semillas no vistas >= 900.000):

| Dominio | ALLaM-7B-ArabRLVR-v2 | Base ALLaM | Qwen2.5-7B | Fanar-9B |
|---|---|---|---|---|
| ZATCA VAT / RETT | 95,0% (19/20) | 55% | 80% | 85% |
| Arabic IFEval | 75,0% (15/20) | No disponible | No disponible | No disponible |
| Abjad oriental y ortografia arabe | 60,0% (12/20) | 0% | 10% | 40% |
| Derecho laboral Art. 84-85 / Mirath / Zakat | 55,0% (11/20) | 0% | 0% | 5% |

Mejora frente a la base: +9,69 pp de media macro (53,61% a 63,30%), +67 items resueltos netos, McNemar bilateral exacto p = 1,91e-7, sin regresion en ningun benchmark segun la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 14 GB solo para pesos (7B parametros a 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomienda al menos 16-18 GB para contexto moderado.
- En cuantizacion de 8 bits: aproximadamente 7-8 GB de pesos; en 4 bits: aproximadamente 4-5 GB (no se publican cuantizaciones oficiales GGUF en la informacion disponible).
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para bf16; RTX 3090 (24 GB) tambien es viable en bf16 con contexto moderado.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090 y, con cuantizacion, en GPUs de 8-12 GB.
- Opciones de despliegue: transformers (safetensors), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas oficialmente).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro Avg (ArabRLVR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ALLaM-7B-ArabRLVR-v2 | 7B | No disponible | 63,30% | Apache 2.0 | Hugging Face |
| QCRI/Fanar-1-9B-Instruct | 9B | No disponible | 63,17% | No disponible | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | 7B | No disponible | 62,13% | No disponible | Hugging Face |
| silma-ai/SILMA-9B-Instruct-v1.0 | 9B | No disponible | 55,38% | No disponible | Hugging Face |
| humain-ai/ALLaM-7B-Instruct (base) | 7B | No disponible | 53,61% | No disponible | Hugging Face |

La comparativa se limita a los datos publicados en la model card; no se dispone de contexto ni de otros benchmarks estandar (MMLU, HumanEval, GSM8K en ingles) para estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks publicados son autoinformados por el autor y se centran en tareas arabes y sauditas; no hay evaluaciones independientes ni resultados en benchmarks estandar como MMLU o HumanEval.
- El modelo esta especializado en dominios concretos (matematicas, normativa saudita, ortografia arabe); su rendimiento fuera de esos dominios puede degradarse respecto a la base.
- Riesgo de alucinacion en calculos normativos y legales: aunque el entrenamiento usa verificadores deterministas, en produccion no hay garantia de verificacion en tiempo de inferencia.
- Cobertura linguistica limitada a arabe e ingles; no se documenta soporte de otros idiomas.
- Longitud de contexto no documentada, lo que dificulta planificar despliegues con conversaciones largas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base (ALLaM-7B-Instruct-preview) puede tener condiciones adicionales no detalladas en la informacion disponible; conviene revisar la licencia del modelo base antes de uso comercial.
- No se publican cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware consumer sin conversion manual.
- El modelo tiene 111 descargas y 0 likes en el momento de la consulta; es un artefacto reciente con poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rahimiqbal/ALLaM-7B-ArabRLVR-v2
- Modelo base: https://huggingface.co/humain-ai/ALLaM-7B-Instruct-preview
- Dataset ArabRLVR-1K: https://huggingface.co/datasets/Rahimiqbal/ArabRLVR-1K
- Leaderboard interactivo: https://huggingface.co/spaces/Rahimiqbal/Sovereign-Arabic-RLVR-Leaderboard
- Codigo y verificadores: https://github.com/abdulrahimiqbal/arab-rlvr
- Adaptador GRPO puro: https://huggingface.co/Rahimiqbal/ALLaM-7B-Zero-GRPO
