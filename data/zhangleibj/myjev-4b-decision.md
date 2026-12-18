# zhangleibj/myjev-4b-decision

## Resumen

myjev-4b-decision es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el usuario zhangleibj, que convierte el modelo generativo en un clasificador de decisiones tipadas. En lugar de generar texto, el adaptador realiza una única pasada hacia delante y devuelve una distribución de probabilidad calibrada sobre un conjunto de opciones fijas (entre 2 y 26). El modelo está diseñado para tareas de "sistema 1": clasificación de intenciones, verificación de hechos, evaluación de seguridad de prompts y puntuación ordinal, en inglés y chino.

La innovación principal reside en su enfoque de inferencia: se leen los logits del siguiente token correspondiente a las letras de las opciones (A, B, C...) y se aplica una temperatura de calibración fijada en T = 1,411. Esto permite obtener probabilidades calibradas (ECE bajo) sin necesidad de generar texto ni de aplicar técnicas de decodificación especulativa. El adaptador se distribuye en formato PEFT (safetensors) para GPU NVIDIA y CPU, y también en formato MLX cuantizado a 8 bits para Apple Silicon.

El modelo es relevante porque demuestra que un modelo de 4B parámetros puede alcanzar precisiones del 97-99% en clasificación de intenciones y del 90% en verificación de hechos con una sola pasada, lo que reduce latencia y coste computacional frente a enfoques generativos. Su licencia es exclusivamente de investigación, lo que limita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B-Base) con adaptador LoRA |
| Parametros totales | 4B (modelo base) + adaptador LoRA (tamaño no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (PyTorch), 8-bit (MLX) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | research-only (solo investigación) |
| Formato de pesos | safetensors (PEFT), safetensors (MLX) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B-Base, un transformer decoder-only de 4.000 millones de parámetros. El adaptador LoRA modifica el modelo para que, dado un prompt con formato específico (state, question, options), lea los logits de los tokens correspondientes a las letras de las opciones en la última posición y aplique softmax con temperatura T = 1,411 para obtener probabilidades calibradas. No se genera texto en ningún momento.

El entrenamiento se realizó sobre una combinación de datasets: ZefanCai/Open-Jev, PolyAI/banking77, clinc/clinc_oos, facebook/anli, alisawuffles/WANLI, tasksource/defeasible-nli, tals/vitaminc, nvidia/Aegis-AI-Content-Safety-Dataset-2.0, nvidia/HelpSteer2 y clue/clue. No se dispone de información sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La calibración de temperatura se ajustó sobre un conjunto de validación, y los resultados de evaluación se reportan con ECE (Expected Calibration Error) bajo.

## Capacidades

- Clasificación de intenciones con opciones múltiples (hasta 26 opciones).
- Verificación de hechos (fact-checking) con probabilidades calibradas.
- Evaluación de seguridad de prompts (prompt safety) mediante el dataset Aegis 2.0.
- Puntuación ordinal (score) con opciones ordenadas de menor a mayor.
- Razonamiento adversarial (ANLI, WANLI) y actualización de creencias (defeasible-NLI).
- Soporte bilingüe inglés-chino.
- No genera texto; solo devuelve distribuciones de probabilidad sobre opciones.
- No soporta tool calling, agentes ni razonamiento multi-paso en el sentido generativo.
- No tiene modo de pensamiento (thinking mode) ni capacidades de visión o audio.

## Casos de uso

- Clasificación de tickets de soporte: el modelo puede asignar un ticket a un equipo (facturación, soporte técnico, seguridad, logística) con una sola pasada, gracias a su precisión del 96,8% en banking77 y 98,6% en clinc150. Es adecuado para entornos de producción donde se requiere baja latencia y probabilidades calibradas para umbrales de confianza.
- Verificación de hechos en pipelines de contenido: con un 89,7% de precisión en vitaminaC, el modelo puede etiquetar afirmaciones como verdaderas, falsas o no verificables, integrándose en sistemas de moderación o fact-checking automatizado.
- Evaluación de seguridad de prompts: el modelo clasifica prompts como seguros o inseguros con un 85,4% de precisión en Aegis 2.0, útil para filtrar entradas en sistemas de IA generativa antes de que lleguen a un modelo generativo.
- Puntuación de satisfacción de clientes: para encuestas con escalas ordinales (0-4), el modelo devuelve una distribución de probabilidad sobre los niveles, permitiendo calcular la expectativa (nivel esperado) en lugar de una etiqueta dura, lo que reduce el sesgo en escalas subjetivas.
- Detección de intenciones fuera de dominio: en clinc150, que incluye una clase "out-of-scope", el modelo alcanza un 98,6%, lo que lo hace adecuado para enrutar consultas a sistemas especializados o a un fallback humano.
- Análisis de contratos y cláusulas: el modelo puede responder preguntas binarias o de opción múltiple sobre cláusulas contractuales (por ejemplo, si un contrato permite terminación anticipada), con probabilidades calibradas que permiten establecer umbrales de revisión humana.
- Moderación de contenido en tiempo real: al requerir una sola pasada y no generar texto, el modelo puede procesar grandes volúmenes de entradas con baja latencia en GPU consumer, aunque su licencia research-only limita su uso comercial.

## Benchmarks y rendimiento

| Capacidad | Test set | Precisión | ECE calibrado |
|---|---|---|---|
| Clasificación de intenciones | banking77 | 0,968 | 0,011 |
| Clasificación de intenciones (con out-of-scope) | clinc150 | 0,986 | 0,010 |
| Razonamiento adversarial | ANLI R3 | 0,628 | 0,105 |
| Razonamiento adversarial | WANLI | 0,758 | 0,023 |
| Actualización de creencias | defeasible-nli | 0,880 | 0,033 |
| Verificación de hechos | vitaminaC | 0,897 | 0,025 |
| Seguridad de prompts | Aegis 2.0 | 0,854 | 0,038 |
| Puntuación ordinal (exacta 0-4) | No especificado | 0,445 | No disponible |

Los resultados de evaluación se obtuvieron sobre conjuntos de test de 1000 ejemplos (900 para open_jev_ood) con semilla 0. La precisión se define como el solapamiento entre la opción de mayor probabilidad del modelo y la opción de mayor probabilidad en la anotación. El ECE se calcula tras la calibración de temperatura. No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3.5-4B en bf16 requiere aproximadamente 8 GB de VRAM. Con cuantización 8-bit (MLX) se reduce a unos 4-5 GB. El adaptador LoRA añade un tamaño mínimo (el repositorio completo ocupa 0,3 GB).
- GPU recomendadas: NVIDIA A100, H100, RTX 4090, RTX 3090 para bf16. Para Apple Silicon, cualquier chip M1/M2/M3 con al menos 8 GB de memoria unificada puede ejecutar la versión MLX 8-bit.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) y RTX 3090 (24 GB) con bf16; en GPUs con 8-12 GB es posible con cuantización 8-bit o 4-bit (aunque no se proporcionan pesos 4-bit).
- Opciones de despliegue: PyTorch con PEFT y transformers (GPU NVIDIA/CPU), MLX-LM (Apple Silicon). No se mencionan vLLM, llama.cpp, Ollama ni TGI, aunque al ser un adaptador PEFT sobre un modelo transformer estándar, podría integrarse en vLLM con soporte LoRA.
- Latencia y throughput estimados: no disponibles. Al requerir una sola pasada hacia delante sin generación, la latencia debería ser significativamente menor que la de un modelo generativo del mismo tamaño, pero no se proporcionan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión en clasificación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| myjev-4b-decision | 4B (base) + LoRA | No disponible | 96,8% banking77, 98,6% clinc150 | research-only | Hugging Face |
| Qwen3.5-4B-Base (sin adaptador) | 4B | No disponible | No disponible (modelo generativo, no clasificador) | No disponible | Hugging Face |
| Modelos de clasificación BERT-base | 110M | 512 tokens | Típicamente 90-95% en banking77 | Apache 2.0 (BERT) | Hugging Face |
| Modelos de clasificación RoBERTa-large | 355M | 512 tokens | Típicamente 93-96% en banking77 | MIT | Hugging Face |

No se dispone de comparativas directas con otros adaptadores de decisión tipada en la información proporcionada. La principal ventaja frente a clasificadores BERT es el mayor tamaño del modelo base (4B vs 110-355M) y el soporte bilingüe, aunque el coste computacional es mayor. Frente a modelos generativos del mismo tamaño, la ventaja es la latencia reducida y las probabilidades calibradas.

## Limitaciones y advertencias

- Licencia research-only: el uso comercial está prohibido porque algunos datasets de entrenamiento tienen licencias que no permiten uso comercial. Cualquier aplicación en producción requiere revisión legal.
- Riesgo de alucinación: aunque el modelo no genera texto, puede asignar probabilidades altas a opciones incorrectas en tareas de razonamiento adversarial (ANLI R3: 62,8%) y en puntuación ordinal exacta (44,5%).
- Limitaciones de contexto: no se especifica la longitud máxima de contexto; el prompt debe seguir un formato exacto (state, question, options) y el adaptador fue entrenado con ese formato, por lo que desviaciones pueden degradar el rendimiento.
- Limitaciones de idioma: solo inglés y chino. No se garantiza rendimiento en otros idiomas.
- Restricciones de formato: el prompt debe incluir exactamente el formato de la model card, con "Answer:" al final y las opciones etiquetadas con letras. El número máximo de opciones es 26.
- Puntuación ordinal: para tareas de score, se recomienda usar la expectativa (nivel esperado) en lugar de la opción más probable, ya que la precisión exacta es baja (44,5%).
- Calibración: la temperatura T = 1,411 es fija y fue ajustada para los datasets de evaluación; en dominios muy diferentes, la calibración podría degradarse.
- Dependencia del modelo base: el adaptador requiere Qwen/Qwen3.5-4B-Base; no es un modelo independiente.
- No soporta tool calling, agentes ni generación de texto; su uso está limitado a clasificación y puntuación.

## Enlaces

- Hugging Face: https://huggingface.co/zhangleibj/myjev-4b-decision
- Repositorio GitHub (código de entrenamiento, evaluación y servicio): https://github.com/plmxx/myjev-decision
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Dataset Open-Jev: https://huggingface.co/datasets/ZefanCai/Open-Jev
- Dataset banking77: https://huggingface.co/datasets/PolyAI/banking77
- Dataset clinc_oos: https://huggingface.co/datasets/clinc/clinc_oos
- Dataset ANLI: https://huggingface.co/datasets/facebook/anli
- Dataset WANLI: https://huggingface.co/datasets/alisawuffles/WANLI
- Dataset defeasible-nli: https://huggingface.co/datasets/tasksource/defeasible-nli
- Dataset vitaminaC: https://huggingface.co/datasets/tals/vitaminc
- Dataset Aegis-AI-Content-Safety-Dataset-2.0: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Dataset HelpSteer2: https://huggingface.co/datasets/nvidia/HelpSteer2
- Dataset CLUE: https://huggingface.co/datasets/clue/clue
