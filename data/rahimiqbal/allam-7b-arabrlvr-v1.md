# Rahimiqbal/ALLaM-7B-ArabRLVR-v1

## Resumen
ALLaM-7B-ArabRLVR-v1 es un ajuste fino de tipo post-entrenamiento sobre `humain-ai/ALLaM-7B-Instruct-preview` (`7b-alpha-v2.33.0.30`), el modelo de lenguaje de 7.000 millones de parametros orientado al arabe desarrollado por Humain (Arabia Saudi). El autor, Rahimiqbal, aplica un pipeline de RLVR (Reinforcement Learning with Verifiable Rewards) denominado ArabRLVR, un entorno procedural de 8 dominios con verificacion determinista (Z3 SMT, Lean 4.36.0, aritmetica racional exacta sin coma flotante, Qudrat saudita, normativa ZATCA de IVA/RETT, articulos 84-85 de la ley laboral saudita, Mirath, Zakat, ortografia/Abjad arabe y restricciones deterministicas de Ar-IFEval).

El modelo combina GRPO puramente on-policy (720 rollouts puntuados por verificadores, surrogate recortado y penalizacion KL K3) con un enfoque de Cold-Start RFT + Online GRPO, fusionados mediante un Task-Arithmetic Model Soup (0.60 Pure-GRPO + 0.40 RFT+GRPO). Segun la model card, este post-entrenamiento mejora de forma superaditiva al modelo base en benchmarks de matematicas en arabe, con una ganancia agregada de +2.73 puntos porcentuales sobre 1.097 items de test sin fuga de datos (p = 0.0140, McNemar exacto).

Su relevancia actual radica en que es un ejemplo reciente de RLVR aplicado a un idioma de bajos recursos como el arabe, con verificadores simbolicos y un dataset de entrenamiento publico (ArabRLVR-1K) y codigo abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama, segun tag `llama`) |
| Parametros totales | 7.000.559.616 (~7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Arabe (ar), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 14.0 GB) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura del backbone `humain-ai/ALLaM-7B-Instruct-preview`, un transformer decoder-only de 7B parametros de la familia Llama. El post-entrenamiento se realiza con un pipeline RLVR en dos fases: una fase de Pure On-Policy GRPO con 720 rollouts puntuados por verificadores en vivo (surrogate recortado y penalizacion KL K3), y una fase de Cold-Start RFT seguida de Online GRPO. Ambas ramas se fusionan con un Task-Arithmetic Model Soup con pesos 0.60 (Pure-GRPO) y 0.40 (RFT+GRPO).

El entorno de recompensa, ArabRLVR, es un gym procedural de 8 dominios con verificacion determinista y sin contaminacion: Z3 SMT, Lean 4.36.0, aritmetica racional exacta sin coma flotante, examenes Qudrat sauditas, normativa fiscal ZATCA (IVA/RETT), articulos 84-85 de la legislacion laboral saudita, Mirath, Zakat, ortografia/Abjad arabe y restricciones Ar-IFEval. El dataset de entrenamiento verificado por verificadores es `Rahimiqbal/ArabRLVR-1K`. No se documentan el numero total de tokens de entrenamiento ni la composicion completa del corpus del modelo base.

## Capacidades
- Generacion de texto en arabe e ingles con especial enfasis en matematicas y razonamiento aritmetico.
- Razonamiento paso a paso en arabe, con formato de respuesta final verificable (por ejemplo, terminacion con `FINAL_ANSWER: <integer>`).
- Resolucion de problemas de dominio saudita: Qudrat, Zakat, Mirath, normativa ZATCA (IVA/RETT) y articulos 84-85 de la ley laboral.
- Cumplimiento de restricciones deterministicas de instrucciones (Ar-IFEval).
- Conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- Capacidades multilingues limitadas a arabe e ingles.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso
- Tutoria de matematicas en arabe: el modelo puede resolver problemas aritmeticos paso a paso y emitir una respuesta final en formato verificable, util para plataformas educativas que corrigen automaticamente.
- Preparacion de examenes Qudrat: entrenado en el dominio de los examenes de admision sauditas, puede generar explicaciones y respuestas para practicas de examen.
- Calculo de Zakat y herencia (Mirath): util en herramientas financieras y religiosas que requieren aritmetica exacta y verificable en arabe.
- Cumplimiento fiscal ZATCA: asistencia en calculos de IVA y RETT para pequenas empresas sauditas que operan en arabe.
- Consultas sobre legislacion laboral saudita: soporte a RRHH para interpretar los articulos 84-85 (terminacion de contrato y indemnizaciones) con respuestas en arabe.
- Generacion de contenido en arabe con restricciones de formato: el entrenamiento en Ar-IFEval permite producir respuestas que cumplen restricciones deterministicas (longitud, formato, palabras clave).
- Chatbot conversacional bilingue ar/en para atencion al cliente en el mercado del Golfo.

## Benchmarks y rendimiento
Resultados publicados en la model card (decodificacion greedy, n = 1.097 items de test sin fuga de datos):

| Benchmark | Base ALLaM-7B-Instruct | ALLaM-7B-ArabRLVR-v1 | Delta | McNemar exacto (p) |
|---|---|---|---|---|
| IFM/Arabic-gsm8k_verified (n=200) | 111/200 (55.50%) | 122/200 (61.00%) | +5.50 pp | 0.2000 |
| OALL/Arabic_EXAMS (n=537, OOD) | 293/537 (54.56%) | 298/537 (55.49%) | +0.93 pp | 0.1250 |
| ArabRLVR-Test (n=160, seeds no vistas) | 35/160 (21.88%) | 52/160 (32.50%) | +10.62 pp | 0.0060 |
| khalidalt/arMath (n=200, OOD) | 165/200 (82.50%) | 162/200 (81.00%) | -1.50 pp | 0.7428 |
| Agregado (n=1.097) | 604/1097 (55.06%) | 634/1097 (57.79%) | +2.73 pp | 0.0140 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 14-16 GB en bfloat16/fp16 para los 7B parametros; alrededor de 4-6 GB con cuantizacion de 4 bits (no documentada oficialmente).
- GPU recomendadas: A100 40GB, H100, L40S, RTX 4090 (24 GB) para bfloat16; RTX 3090/4080 con cuantizacion.
- Cabe en GPU de consumo: si, en tarjetas con 16-24 GB en bfloat16 y en tarjetas de 8-12 GB con cuantizacion de 4-8 bits.
- Opciones de despliegue: transformers (documentado), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM, llama.cpp y Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en arabe | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ALLaM-7B-ArabRLVR-v1 | 7B | No disponible | 57.79% agregado (n=1.097) | Apache 2.0 | Hugging Face |
| humain-ai/ALLaM-7B-Instruct-preview (base) | 7B | No disponible | 55.06% agregado (n=1.097) | Apache 2.0 | Hugging Face |
| Rahimiqbal/ALLaM-7B-Zero-GRPO | 7B | No disponible | 88.0% en ArMATH OOD (segun model card) | Apache 2.0 (presumible) | Hugging Face |

La model card no ofrece comparativas directas con modelos de otros proveedores (Jais, AceGPT, SILMA, etc.); no disponible.

## Limitaciones y advertencias
- El modelo esta especializado en dominios sauditas y matematicas en arabe; su rendimiento general fuera de esos dominios puede degradarse respecto al base (de hecho, arMath OOD baja 1.50 pp).
- Riesgo de alucinacion en calculos y en normativa legal/fiscal; el entrenamiento RLVR reduce pero no elimina errores.
- Ventana de contexto no documentada; no se recomienda asumir contextos largos.
- Soporte limitado a arabe e ingles; otros idiomas no estan cubiertos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento deben verificarse por separado.
- No se documentan sesgos conocidos, pero el sesgo hacia contenido saudita (Qudrat, ZATCA, ley laboral) puede limitar la generalizacion a otros paises arabes.
- Las cifras de benchmarks son del autor y no han sido replicadas de forma independiente; los tamanos de muestra son pequenos (n=160 a 537 por benchmark).
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario no verificados.

## Enlaces
- Hugging Face: https://huggingface.co/Rahimiqbal/ALLaM-7B-ArabRLVR-v1
- Modelo base: https://huggingface.co/humain-ai/ALLaM-7B-Instruct-preview
- Dataset de entrenamiento: https://huggingface.co/datasets/Rahimiqbal/ArabRLVR-1K
- Codigo y ablation: https://github.com/abdulrahimiqbal/arab-rlvr
- Adapter Pure Zero-SFT GRPO: https://huggingface.co/Rahimiqbal/ALLaM-7B-Zero-GRPO
