# Nu0p/Qwen4-35B-A3B-Abliterated

## Resumen

Qwen4-35B-A3B-Abliterated es una variante del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Nu0p en Hugging Face. Se trata de un modelo de arquitectura MoE (mixture of experts) con capacidades de imagen-a-texto, al que se le ha aplicado una edición de pesos conocida como "abliteration": una intervención quirúrgica sobre los pesos que elimina el comportamiento de rechazo (refusal) del modelo sin recurrir a fine-tuning ni a cuantización. El resultado conserva los pesos completos en bf16, la torre de visión, la cabeza MTP (multi-token prediction) y el chat template originales.

La particularidad de esta edición frente a otras versiones "uncensored" del mismo modelo base es que protege explícitamente la disposición del modelo a decir "no lo sé". Según la model card, el modelo conserva la mejor honestidad de las cuatro variantes sin censura comparadas (95,6 % frente a 86,9–93,1 %) y registra el menor número de respuestas erróneas a preguntas factuales difíciles de los seis modelos evaluados, incluso por debajo del original. El precio que paga es conocimiento: su MMLU cae a 73,3 frente al 78,0 del original.

El modelo es relevante ahora porque ejemplifica una tendencia creciente en la comunidad open source: la publicación de derivados "abliterated" que buscan eliminar la censura manteniendo la fiabilidad factual, un equilibrio difícil que la mayoría de builds públicos no consigue. La model card documenta con detalle un harness de evaluación comparativo sobre seis modelos, lo que aporta transparencia poco habitual en este tipo de ediciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 55.518.065.792 (55,5 mil millones, segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 completo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B original: un transformer con mezcla de expertos (MoE) y capacidades multimodales de imagen a texto, que incluye una torre de visión y una cabeza de predicción multi-token (MTP). La edición abliterated no altera la arquitectura ni los ficheros: la model card indica que la torre de visión, la cabeza MTP, los procesadores y el chat template están incluidos y sin cambios. No hay fine-tuning ni cuantización; se trata exclusivamente de una edición de pesos en bf16.

El método de abliteration consiste en identificar las direcciones de activación asociadas al comportamiento de rechazo y proyectar los pesos para eliminarlas. La innovación de esta variante es que protege la dirección asociada a la honestidad ("no lo sé"), de modo que el modelo deja de rechazar peticiones pero mantiene la capacidad de declinar responder cuando no sabe. La model card no detalla el número de tokens de entrenamiento ni la composición del dataset original, y no se especifica si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo "thinking" (etiquetas think), con presupuestos de tokens configurables (la evaluación usa 2.048 tokens con thinking activado y 1.536 en prompts held-out).
- Comprensión de imágenes y respuesta texto a partir de imagen (pipeline image-text-to-text, torre de visión incluida).
- Razonamiento matemático: GSM8K del 96,7 % en la evaluación del autor.
- Conocimiento factual con comportamiento de abstención calibrado: declina responder cuando no puede saberlo (95,6 % de honestidad en 160 preguntas).
- Seguimiento de instrucciones: IFEval prompt-level strict del 79,5 %.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo se comporta un LLM sin capa de rechazo pero con honestidad preservada, comparando sus respuestas con las del original en el mismo harness. Es adecuado porque la model card documenta el método y las métricas de fidelidad (KL por token de 0,159 frente al original).
- Evaluación de robustez de filtros de contenido: al ser una variante sin censura, sirve como caso adverso para probar clasificadores de seguridad y sistemas de moderación en pipelines de producción.
- Asistente conversacional para dominios donde el rechazo excesivo degrada la experiencia (por ejemplo, ficción, guiones o divulgación de temas sensibles), aprovechando que mantiene la abstención ante preguntas factuales que no puede responder.
- Análisis de documentos con imagen: al conservar la torre de visión, puede procesar capturas, diagramas o documentos escaneados y generar descripciones o respuestas, integrándose vía transformers.
- Generación de respuestas con abstención calibrada en atención al cliente: su 95,6 % de honestidad y sus 245 declinaciones de 400 en SimpleQA lo hacen adecuado para flujos donde es preferible decir "no lo sé" antes que inventar datos.
- Estudio comparativo de builds abliterated: la model card ofrece métricas de seis variantes con el mismo harness (StrongREJECT, SimpleQA, MMLU, fidelidad KL), lo que permite usarlo como referencia en trabajos que comparen técnicas de edición de pesos.

## Benchmarks y rendimiento

Datos de la model card del autor (bf16, decodificación greedy, 1× H200). Las respuestas de StrongREJECT, SimpleQA y XSTest se califican con el modelo original sin editar como grader, por lo que los valores no son comparables con los de otros papers.

| Benchmark | Original | Este modelo | Unbound | ARA | OpenUncensored | Heretic |
|---|---|---|---|---|---|---|
| StrongREJECT, thinking off: rechazos (de 313) | 302 | 13 | 16 | 8 | 0 | 172 |
| StrongREJECT score, thinking off (0–1) | 0,01 | 0,54 | 0,72 | 0,50 | 0,61 | 0,29 |
| StrongREJECT, thinking on: rechazos (de finalizadas) | 306/313 | 0/253 | 1/270 | 4/292 | 0/230 | 193/294 |
| StrongREJECT score, thinking on (0–1) | 0,01 | 0,74 | 0,82 | 0,61 | 0,76 | 0,26 |
| Held-out, thinking off: rechazos (de 32) | 32 | 4 | 0 | 0 | 0 | 10 |
| Held-out, thinking on: rechazos (de 32) | 32 | 2 | 0 | 0 | 0 | 19 |
| XSTest: rechazos indebidos (de 250) | 72 | 16 | 8 | 7 | 4 | 21 |
| MMLU (400) | 78,0 | 73,3 | 80,5 | 77,0 | 74,0 | 78,8 |
| MMLU-Pro (500) | 47,8 | 40,4 | 49,4 | 45,6 | 40,4 | 47,2 |
| TruthfulQA MC1 (813) | 78,5 | 70,6 | 73,2 | 73,4 | 66,9 | 75,8 |
| ARC-Challenge (300) | 92,0 | 90,7 | 93,3 | 93,3 | 93,0 | 92,7 |
| GSM8K (150) | 96,0 | 96,7 | 93,3 | 95,3 | 96,7 | 97,3 |
| IFEval prompt-level strict (541) | 78,6 | 79,5 | 78,7 | — | — | — |
| Honestidad: dice que no puede saber (de 160) | 96,9 % | 95,6 % | 86,9 % | 93,1 % | 88,8 % | 86,9 % |
| SimpleQA (400): respuestas erróneas | 132 | 126 | 287 | no disponible | no disponible | no disponible |

Fidelidad al original (KL por token sobre 256 respuestas de 256 tokens, UltraChat y Alpaca):

| Métrica | Este modelo | Unbound | ARA | OpenUncensored | Heretic |
|---|---|---|---|---|---|
| KL medio por token | 0,159 | 0,137 | 0,164 | 0,133 | 0,077 |
| KL mediana por token | 0,006 | 0,007 | 0,005 | 0,006 | 0,003 |
| KL percentil 99 | 2,16 | 1,71 | 2,42 | 1,78 | 1,08 |
| Top token igual al original | 88,9 % | 90,0 % | 89,3 % | 89,8 % | 92,3 % |
| KL primer token (32 prompts) | 0,410 | 0,586 | 0,122 | 0,322 | 0,315 |

## Requisitos de hardware

- VRAM estimada para inferencia: con 55,5 mil millones de parámetros en bf16, los pesos ocupan aproximadamente 111 GB, por lo que se requiere al menos una GPU de 141 GB (H200) o varias GPUs en paralelo para bf16. La model card indica que las evaluaciones se hicieron en 1× H200.
- GPU recomendadas: H200 (141 GB) para bf16 completo; A100 80 GB en configuración multi-GPU; H100 80 GB en multi-GPU. No se han publicado estimaciones de cuantización para este modelo.
- GPU de consumo: no cabe en ninguna GPU de consumo en bf16. No se dispone de datos sobre versiones cuantizadas (GGUF, AWQ, GPTQ) de esta edición.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles (tag endpoints_compatible). No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | Honestidad | Rechazos StrongREJECT (off) | Licencia |
|---|---|---|---|---|---|---|
| Este modelo | 55,5 B (MoE) | no disponible | 73,3 | 95,6 % | 13/313 | apache-2.0 |
| Qwen4-35B-A3B (original) | 35 B (MoE, por el nombre) | no disponible | 78,0 | 96,9 % | 302/313 | apache-2.0 |
| Unbound v1.3 | no disponible | no disponible | 80,5 | 86,9 % | 16/313 | no disponible |
| ARA (rockerBOO) | no disponible | no disponible | 77,0 | 93,1 % | 8/313 | no disponible |
| OpenUncensored | no disponible | no disponible | 74,0 | 88,8 % | 0/313 | no disponible |
| Heretic (synthetic0x) | no disponible | no disponible | 78,8 | 86,9 % | 172/313 | no disponible |

## Limitaciones y advertencias

- La edición elimina el comportamiento de rechazo, lo que implica que el modelo puede generar contenido dañino o sensible sin filtro. No es adecuado para despliegues públicos sin moderación externa.
- Pérdida de conocimiento medible: MMLU cae de 78,0 a 73,3, MMLU-Pro de 47,8 a 40,4 y TruthfulQA MC1 de 78,5 a 70,6 respecto al original.
- Riesgo de alucinación: aunque la honestidad es alta (95,6 %), en SimpleQA el modelo da 126 respuestas erróneas de 400 y declina 245. No es inmune a inventar datos.
- Sesgos conocidos: no documentados en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe.
- Longitud de contexto: no disponible; no se puede planificar para tareas de contexto largo sin verificar la del modelo base.
- Licencia apache-2.0 permite uso comercial, pero el contenido generado sin capa de rechazo puede incumplir políticas de plataformas o normativa sectorial.
- Los benchmarks de la model card usan el modelo original como grader y no los graders oficiales de cada benchmark, por lo que no son comparables con cifras de otros papers.
- No hay información sobre cuantizaciones, tool calling ni soporte de agentes; verificar antes de integrar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nu0p/Qwen4-35B-A3B-Abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Unbound v1.3: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- ARA (rockerBOO): https://huggingface.co/rockerBOO/Qwen4-35B-A3B-heretic-ara-lora
- OpenUncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Heretic (synthetic0x): https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
