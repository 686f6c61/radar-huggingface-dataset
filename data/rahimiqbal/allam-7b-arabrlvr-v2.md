# Rahimiqbal/ALLaM-7B-ArabRLVR-v2

## Resumen

ALLaM-7B-ArabRLVR-v2 es un ajuste fino (post-entrenamiento) del modelo humain-ai/ALLaM-7B-Instruct-preview, desarrollado por Rahimiqbal. Se trata de un modelo de lenguaje de 7.000 millones de parametros orientado a razonamiento matematico y tareas soberanas saudies en arabe, entrenado mediante RLVR (Reinforcement Learning with Verifiable Rewards) sobre un entorno procedural de ocho dominios sin contaminacion.

El modelo parte de la arquitectura Llama de 7B de Humain AI (Saudi Data & AI Authority) y aplica una combinacion de destilacion CoT en arabe nativo filtrada por verificador (2.733 episodios con recompensa exactamente 1.0), GRPO on-policy puro y RFT mixto, fusionados mediante un model soup de tres vias (0.60 M3-Distill + 0.25 Mixed-RFT + 0.15 Pure-GRPO).

Su relevancia radica en que, segun la model card, supera a todos los modelos abiertos de 7B-9B en el Sovereign Arabic RLVR Leaderboard con un incremento de +9,69 puntos porcentuales de media macro sobre el modelo base (53,61% a 63,30%, p = 1,91e-7), con cero regresiones en ningun benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (derivado de humain-ai/ALLaM-7B-Instruct-preview) |
| Parametros totales | 7.000.559.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; tamano del repo 14,0 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura decoder-only tipo Llama de ALLaM-7B-Instruct-preview (version `7b-alpha-v2.33.0.30`). El post-entrenamiento se realizo con ArabRLVR, un entorno procedural de RLVR de ocho dominios disenado para evitar contaminacion: Z3 SMT, Lean 4.36.0, aritmetica racional exacta sin punto flotante, Qudrat saudies, ZATCA (IVA/RETT), articulos 84-85 de la legislacion laboral saudie, Mirath (herencias), Zakat, ortografia abjad oriental y restricciones deterministas de Ar-IFEval.

El entrenamiento combina tres componentes: destilacion CoT nativa en arabe desde un modelo M3 filtrada por verificador (2.733 episodios con recompensa exactamente 1.0 y cero solapamiento con test), GRPO on-policy puro (el adaptador ALLaM-7B-Zero-GRPO reporta 88,0% en ArMATH OOD) y RFT mixto. Los tres se fusionaron mediante un model soup ponderado (0,60 M3-Distill + 0,25 Mixed-RFT + 0,15 Pure-GRPO). El dataset de entrenamiento verificado se publica como ArabRLVR-1K.

## Capacidades

- Razonamiento matematico y aritmetico en arabe, entrenado con verificadores exactos (Z3, Lean 4, aritmetica racional sin float).
- Razonamiento con cadena de pensamiento (CoT) en arabe nativo y generacion de respuesta final estructurada.
- Resolucion de problemas de dominio soberano saudie: ZATCA (IVA y RETT), legislacion laboral (articulos 84-85), Mirath, Zakat y Qudrat.
- Cumplimiento de restricciones instruccionales en arabe (Ar-IFEval determinista).
- Ortografia arabe y abjad oriental.
- Conversacion multi-turno (etiqueta `conversational`, plantilla de chat via `apply_chat_template`).
- Generacion de texto en ingles (el modelo base es bilingue ar/en).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- **Automatizacion de calculo de IVA y RETT en Arabia Saudi**: el modelo obtiene 95,0% en el dominio ZATCA del ArabRLVR-Test (19/20), por lo que puede usarse como componente de calculo fiscal en herramientas internas de contabilidad, con verificacion posterior del resultado.
- **Tutoria de matematicas en arabe**: con 87,0% en ArMATH OOD y 60,0% en Arabic-GSM8K, es adecuado para generar explicaciones paso a paso de problemas aritmeticos escolares en arabe.
- **Asistencia en cumplimiento de normativa laboral saudie**: cubre los articulos 84-85 y calculos de Mirath y Zakat (55,0% en ese dominio), util como borrador para revision juridica humana.
- **Generacion de respuestas sujetas a restricciones de formato en arabe**: su 75,0% en Ar-IFEval lo hace apto para tareas que exigen salida estructurada o restricciones deterministas (longitud, formato, palabras prohibidas).
- **Procesamiento de texto con ortografia arabe especializada**: el 60,0% en abjad oriental y ortografia arabe (frente al 0% del modelo base) permite usarlo en normalizacion y transcripcion de textos clasicos o formales.
- **Evaluacion comparativa de modelos arabes**: junto con el leaderboard interactivo y el repo arab-rlvr, sirve como referencia reproducible para medir modelos abiertos de 7B-9B en tareas arabes verificables.
- **Investigacion en RLVR para lenguas de bajos recursos**: el pipeline completo (entorno procedural, verificadores exactos, dataset ArabRLVR-1K) es reutilizable para experimentos de RL con recompensas verificables en arabe.

## Benchmarks y rendimiento

Resultados publicados en la model card (n = 1.097 items sin fuga, greedy, bf16):

| Modelo | Params | ArabRLVR-Test (160) | Arabic-GSM8K (200) | ArMATH (200, OOD) | Arabic_EXAMS (537, OOD) | Macro Avg | Total (1.097) |
|---|---|---|---|---|---|---|---|
| humain-m3-research-preview (API) | 428B MoE | 94,38% | 94,50% | 96,50% | 64,06% | 87,36% | 79,95% |
| **ALLaM-7B-ArabRLVR-v2** | **7B** | **51,25%** | **60,00%** | **87,00%** | **54,93%** | **63,30%** | **61,17%** |
| QCRI/Fanar-1-9B-Instruct | 9B | 35,00% | 74,50% | 89,00% | 54,19% | 63,17% | 61,44% |
| Qwen/Qwen2.5-7B-Instruct | 7B | 32,50% | 72,50% | 92,50% | 51,02% | 62,13% | 59,80% |
| silma-ai/SILMA-9B-Instruct-v1.0 | 9B | 17,50% | 64,00% | 90,50% | 49,53% | 55,38% | 54,97% |
| humain-ai/ALLaM-7B-Instruct (base) | 7B | 21,88% | 55,50% | 82,50% | 54,56% | 53,61% | 55,06% |
| tiiuae/Falcon3-7B-Instruct | 7B | 11,25% | 17,50% | 69,50% | 26,82% | 31,27% | 30,63% |

Desglose en dominios soberanos (ArabRLVR-Test, semillas >= 900.000):

| Dominio | ALLaM-7B-ArabRLVR-v2 | Base ALLaM | Qwen2.5-7B | Fanar-1-9B |
|---|---|---|---|---|
| ZATCA IVA/RETT | 95,0% (19/20) | 55% | 80% | 85% |
| Ar-IFEval | 75,0% (15/20) | no disponible | no disponible | no disponible |
| Abjad oriental y ortografia | 60,0% (12/20) | 0% | 10% | 40% |
| Legislacion laboral / Mirath / Zakat | 55,0% (11/20) | 0% | 0% | 5% |

Nota de la model card: los modelos abiertos de 7B-9B usan scoring exacto de logprob del siguiente token en OALL/Arabic_EXAMS, mientras que la API cerrada humain-m3-research-preview usa extraccion generativa greedy de MCQ (temp=0). Incremento del modelo sobre la base: +9,69 pp de media macro, +67 items resueltos netos, McNemar bilateral exacto p = 1,91e-7.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 14-16 GB solo para pesos (7.000 millones de parametros x 2 bytes), mas overhead de activaciones y KV cache.
- En cuantizacion de 8 bits: aproximadamente 7-8 GB de VRAM; en 4 bits: aproximadamente 4-5 GB (estimacion a partir del tamano de parametros, no documentada por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S para produccion; cabe en consumer GPU de 16-24 GB (RTX 4090, RTX 4080, RTX 3090) en bf16 con `device_map="auto"`, y en GPUs de 8-12 GB con cuantizacion.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag presente), endpoints compatibles; vLLM, llama.cpp u Ollama no estan documentados por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Macro Avg (ArabRLVR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ALLaM-7B-ArabRLVR-v2 | 7B | no disponible | 63,30% | Apache 2.0 | Hugging Face (abierto) |
| QCRI/Fanar-1-9B-Instruct | 9B | no disponible | 63,17% | no disponible | Hugging Face (abierto) |
| Qwen/Qwen2.5-7B-Instruct | 7B | no disponible | 62,13% | no disponible | Hugging Face (abierto) |
| silma-ai/SILMA-9B-Instruct-v1.0 | 9B | no disponible | 55,38% | no disponible | Hugging Face (abierto) |
| humain-ai/ALLaM-7B-Instruct (base) | 7B | no disponible | 53,61% | no disponible | Hugging Face (abierto) |
| tiiuae/Falcon3-7B-Instruct | 7B | no disponible | 31,27% | no disponible | Hugging Face (abierto) |

La ventaja del modelo se concentra en ArabRLVR-Test (51,25% frente a 35,00% de Fanar-1-9B y 32,50% de Qwen2.5-7B) y en los dominios soberanos; en Arabic-GSM8K y ArMATH, Fanar-1-9B y Qwen2.5-7B obtienen puntuaciones superiores.

## Limitaciones y advertencias

- El modelo esta especializado en arabe y tareas soberanas saudies; su rendimiento en ingles y en tareas generales fuera de los dominios entrenados no esta documentado.
- Los benchmarks publicados son autoinformados por el autor en su propio leaderboard y entorno; no hay evaluaciones independientes.
- El modelo base es una version preview de ALLaM-7B-Instruct; los sesgos heredados de ese modelo no se han caracterizado en la informacion disponible.
- Riesgo de alucinacion en calculos fiscales, legales y de herencia: los porcentajes de acierto (55-95% segun dominio) implican que una parte significativa de respuestas es incorrecta, por lo que se requiere verificacion humana en aplicaciones de produccion.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base humain-ai/ALLaM-7B-Instruct-preview, no detallada en la informacion proporcionada.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso en produccion ni de mantenimiento continuado.
- La longitud de contexto no esta documentada, lo que impide planificar cargas con ventanas largas sin verificacion previa.
- El metodo de evaluacion difiere entre modelos abiertos (logprob) y la API cerrada (generacion greedy), lo que limita la comparacion directa con humain-m3-research-preview.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rahimiqbal/ALLaM-7B-ArabRLVR-v2
- Modelo base: https://huggingface.co/humain-ai/ALLaM-7B-Instruct-preview
- Dataset ArabRLVR-1K: https://huggingface.co/datasets/Rahimiqbal/ArabRLVR-1K
- Adaptador GRPO puro: https://huggingface.co/Rahimiqbal/ALLaM-7B-Zero-GRPO
- Leaderboard interactivo: https://huggingface.co/spaces/Rahimiqbal/Sovereign-Arabic-RLVR-Leaderboard
- Codigo y verificadores: https://github.com/abdulrahimiqbal/arab-rlvr
