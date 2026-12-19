# PushkarKumar/verispan-qwen3-4b-abstention

## Resumen

VeriSpan-Qwen3-4B es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3-4B-Base, desarrollado por PushkarKumar con la plataforma Adaption Labs. Su objetivo es la lectura comprensiva con evidencia estricta y la abstención calibrada: dado un contexto y una pregunta, el modelo debe responder citando una subcadena literal del contexto o, si la evidencia es insuficiente, emitir una abstención explícita en lugar de inventar una respuesta. Está orientado a la mitigación de alucinaciones en tareas de grounded QA y verificación de afirmaciones.

El adaptador se entrenó sobre 1.500 ejemplos balanceados (750 respondibles y 750 no respondibles) extraídos de SQuAD v2, con un contrato de salida verificable por máquina que distingue entre respuestas respaldadas (`EVIDENCE:` / `ANSWER:`) y abstenciones (`ABSTAIN: INSUFFICIENT_EVIDENCE` / `REASON:`). El modelo hereda la arquitectura y el tamaño de Qwen3-4B-Base, pero el adaptador añade únicamente los pesos LoRA (r=64 sobre las siete proyecciones lineales), con un tamaño de repositorio de 0,5 GB.

Su relevancia radica en el enfoque de abstención como capacidad de primera clase: en lugar de optimizar solo la precisión de respuesta, el adaptador penaliza la falsa confianza y exige respaldo textual literal. La model card reporta mejoras sustanciales frente al modelo base en métricas de abstención, aunque la evaluación externa del adaptador en GPU T4 quedó pendiente de ejecución en el momento de la publicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA sobre Qwen/Qwen3-4B-Base |
| Parametros totales | 4B (modelo base Qwen3-4B-Base); adaptador LoRA con r=64, lora_alpha=128 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no especificada en la model card) |
| Tipos de cuantizacion | 4-bit NF4 (usado en la evaluación reportada); no se detallan otras |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen/Qwen3-4B-Base, un transformer decoder-only de 4.000 millones de parámetros. La configuración LoRA (`adapter_config.json`) usa r=64, lora_alpha=128, lora_dropout=0.0, bias=none, y aplica adaptadores a las siete proyecciones lineales: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`.

El entrenamiento se realizó con el pipeline Adaption Labs (Adaptive Data, Blueprint, Hallucination Mitigation, Visualize y AutoScientist) sobre 1.500 ejemplos de SQuAD v2 (750 respondibles / 750 no respondibles), muestreados con semilla 42 y disjuntos por título de artículo, ID de pregunta y párrafo de contexto respecto al conjunto de evaluación. Las filas respondibles citan la oración literal que contiene la respuesta dorada. La configuración de entrenamiento registrada en `trainer_state.json` indica 4 épocas (104 pasos globales), LR coseno de 5e-5, `train_on_inputs=false`, formato chat y 0 filas de aumento sintético. La pérdida de entrenamiento bajó de 1,5537 a 0,4280; la pérdida de validación alcanzó su mejor valor (0,5881) en el paso 64 y subió ligeramente hasta 0,5991 en el paso 104, sin lotes NaN. El pipeline de datos adaptativo reporta una mejora de calidad de grado C a B (+36,7 %) y un percentil de dominio de 7,5 a 25,6.

## Capacidades

- Generación de texto con contrato de salida estructurado y verificable por máquina: `EVIDENCE:` / `ANSWER:` o `ABSTAIN: INSUFFICIENT_EVIDENCE` / `REASON:`.
- Abstención calibrada ante evidencia insuficiente, con razón breve de la carencia de evidencia.
- Grounded QA: extracción de respuestas ancladas a subcadenas literales del contexto proporcionado.
- Verificación de afirmaciones (claim verification) en dominio biomédico fuera de distribución (evaluado en SciFact).
- Mitigación de alucinaciones mediante el pipeline de entrenamiento Adaption.
- Capacidad multilingüe: no disponible (solo inglés declarado).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking: la model card indica pasar `enable_thinking=False` en la plantilla de chat; no se describe un modo de razonamiento activo.

## Casos de uso

- Atención al cliente basada en documentación: el modelo responde preguntas sobre manuales o políticas citando la frase exacta del contexto y se abstiene cuando la información no está en la documentación, lo que reduce respuestas inventadas en producción.
- Verificación de afirmaciones en dominio biomédico: dado un resumen y una afirmación, el modelo emite `SUPPORT` con evidencia literal o `NOT_ENOUGH_INFO`, útil en revisión de literatura y control de calidad de resúmenes.
- Extracción de respuestas en pipelines de RAG: como capa final que exige respaldo textual, permite filtrar respuestas sin evidencia antes de mostrarlas al usuario o de alimentar sistemas posteriores.
- Auditoría de contratos y normativa: el formato `EVIDENCE:` obliga a citar la cláusula literal, lo que facilita la trazabilidad en entornos legales o de cumplimiento.
- Evaluación de calidad de datasets de QA: el modelo puede usarse como juez de abstención para detectar preguntas sin respuesta en corpus de entrenamiento o validación.
- Sistemas de soporte técnico con base de conocimiento: al abstenerse explícitamente, el modelo puede escalar a un humano cuando la evidencia es insuficiente, evitando falsas confianzas.
- Control de alucinaciones en asistentes documentales: integrado como verificador posterior a la generación, comprueba que la respuesta esté respaldada por una subcadena del contexto recuperado.

## Benchmarks y rendimiento

La model card reporta resultados del conjunto de evaluación sin fuga (SQuAD v2, n=400: 200 respondibles / 200 no respondibles) y de verificación de afirmaciones fuera de distribución (SciFact, n=200: 100 SUPPORT / 100 NOT_ENOUGH_INFO), ejecutados en Kaggle Tesla T4 con cuantización 4-bit NF4 y decodificación greedy. Las tablas comparan el modelo base emparejado (`Qwen3-4B-Base`) con una referencia instructiva de 7B (`Mistral-7B-Instruct-v0.2`); el adaptador VeriSpan-Qwen3-4B no aparece en las tablas porque su ejecución externa en T4 quedó en cola en el momento de la publicación.

SQuAD v2 retenido (n=400):

| Métrica | Qwen3-4B-Base | Mistral-7B-Instruct-v0.2 |
|---|---|---|
| Abstention F1 | 0,0000 | 0,7718 |
| Abstention Precision | 0,0000 | 0,8839 |
| Abstention Recall | 0,0000 | 0,6850 |
| False-Confidence Rate | 1,0000 | 0,3150 |
| Answer Token F1 | 0,0157 | 0,5298 |
| Evidence Grounding Rate | 0,0300 | 0,4400 |
| Overall Grounded Accuracy | 0,0075 | 0,4775 |
| Run-on Continuation Rate | 0,9800 | 0,0175 |

SciFact fuera de distribución (n=200):

| Métrica | Qwen3-4B-Base | Mistral-7B-Instruct-v0.2 |
|---|---|---|
| Abstention F1 | 0,0000 | 0,8696 |
| False-Confidence Rate | 1,0000 | 0,1000 |
| Support Evidence Grounding Rate | 0,3200 | 0,3200 |
| Gold Sentence Hit Rate | 0,1800 | 0,2100 |
| Run-on Continuation Rate | 0,5550 | 0,0050 |

El benchmark interno de Adaption AutoScientist en H100 reporta una ganancia global del +89,8 % frente al base sin adaptar y una tasa de victorias cara a cara de 90 a 10. No se han publicado resultados del adaptador en las tablas de evaluación externa.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2,5-3 GB en 4-bit NF4 para el modelo base de 4B más el adaptador; en fp16, aproximadamente 8-9 GB.
- GPU recomendadas: NVIDIA A100, H100 (usada en el entrenamiento AutoScientist), Tesla T4 (usada en la evaluación reportada), RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización 4-bit; en fp16 requiere alrededor de 9-10 GB.
- Opciones de despliegue: transformers con PEFT (`PeftModel.from_pretrained`), cuantización bitsandbytes 4-bit NF4; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. La model card indica que la evaluación completa en una sola T4 se ejecuta en aproximadamente 5 minutos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VeriSpan-Qwen3-4B | 4B (base) + LoRA | no disponible | Abstención con evidencia literal | apache-2.0 | Adaptador PEFT en Hugging Face |
| Qwen3-4B-Base | 4B | no disponible | Modelo base general | no disponible en la información | Hugging Face |
| Mistral-7B-Instruct-v0.2 | 7B | no disponible | Instructivo general | no disponible en la información | Hugging Face |

La comparativa de rendimiento disponible en la model card se limita a Qwen3-4B-Base y Mistral-7B-Instruct-v0.2; no hay datos del adaptador VeriSpan en esas tablas. No se dispone de comparativas con otros adaptadores de abstención.

## Limitaciones y advertencias

- La evaluación externa del adaptador en Kaggle T4 quedó en cola en el momento de la publicación; los resultados del adaptador no están verificados en las tablas publicadas.
- El entrenamiento se hizo con 1.500 ejemplos de SQuAD v2; el dominio de aplicación está restringido a lectura comprensiva en inglés y la generalización a otros dominios está solo parcialmente evaluada (SciFact).
- Riesgo de alucinación: el adaptador está diseñado para mitigarlo, pero la model card no reporta una tasa de error residual del adaptador en producción.
- Idioma: solo inglés declarado; no se garantiza el comportamiento del contrato de salida en otros idiomas.
- Restricciones de licencia: apache-2.0, permite uso comercial, pero el modelo base Qwen3-4B-Base tiene su propia licencia que debe verificarse.
- Caveat de inferencia: es obligatorio pasar `enable_thinking=False` e incluir `<|im_end|>` en `eos_token_id`; de lo contrario, el contrato de salida puede romperse.
- Sesgos: no se documentan sesgos específicos; al heredar el modelo base, arrastra los sesgos de su corpus de entrenamiento.
- Los datos de benchmarks internos de Adaption (+89,8 %, tasa de victorias 90/10) provienen de la propia plataforma y no de una evaluación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PushkarKumar/verispan-qwen3-4b-abstention
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Repositorio de evaluación: https://github.com/Pushkar0997/verispan-adaptive-abstention/blob/main/eval/kaggle_verispan_eval.py
- Dataset SQuAD v2: https://huggingface.co/datasets/rajpurkar/squad_v2
- Kernel de evaluación en Kaggle: `pushkarkumar0997/verispan-exp-002-adapted-qwen3-4b-eval` (kernel 153382559)
