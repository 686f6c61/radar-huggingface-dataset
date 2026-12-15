# SlayerLab/SlayerQ-1B-SR1

## Resumen

SlayerQ-1B-SR1 es un checkpoint experimental de 1.515 millones de parametros (1.07B de nucleo mas una tabla de embeddings de 248.320 tokens) desarrollado por SlayerLab, bilingue en polaco e ingles y orientado a generacion de texto conversacional. Se construye sobre SlayerLab/SlayerQ-1B-SFT mediante destilacion de conocimiento por logits en linea (Aligned Online Logit Knowledge Distillation) desde Qwen/Qwen3.5-9B, con alineacion de prefijo mediante etiquetas think.

Forma parte de la primera iteracion de investigacion completa del proyecto SlayerQ (SR1), que cubre el trasplante de tokenizer desde el tokenizer original de 49.152 tokens al de Qwen 3.5 (248.320 tokens), un ajuste supervisado (SFT) con 420M de tokens y una fase final de destilacion con 210M de tokens en 800 pasos. El modelo se publica con licencia Apache 2.0 y su interes principal es metodologico: la model card documenta de forma explicita un post-mortem de por que las mejoras en conocimiento zero-shot e instrucciones fueron modestas, lo que lo convierte en un caso de estudio util para investigacion sobre trasplante de vocabulario y destilacion de modelos pequenos.

Con 1.515 millones de parametros y un contexto nativo heredado de 16k tokens (RoPE theta = 2.000.000), el modelo se posiciona en la gama de 1B-2B para entornos con recursos limitados, aunque sus resultados actuales estan lejos de los modelos de referencia de su categoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (linea base Slayer1B, con tokenizer Qwen 3.5) |
| Parametros totales | 1.515.363.347 (1.07B de nucleo + 248.320 tokens de vocabulario) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens nativos (RoPE theta = 2.000.000) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en safetensors, repo de 3.0 GB) |
| Idiomas soportados | Polaco (pl) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only densa de 1.07B de parametros de nucleo, heredada de SlayerLab/Slayer1B-1.10-Base-08.12, que originalmente usaba un vocabulario de 49.152 tokens y un contexto nativo de 16k con RoPE theta de 2.000.000. El entrenamiento se estructuro en tres fases encadenadas:

1. **Trasplante de tokenizer (SlayerQ-1B-Base):** Fast Vocabulary Transfer (FVT) al tokenizer de Qwen 3.5 con 248.320 tokens, seguido de una recuperacion en dos etapas con 5.24B de tokens.
2. **SFT (SlayerQ-1B-SFT):** ajuste supervisado con pesos maestros en FP32 y formato ChatML, 420M de tokens.
3. **Destilacion en linea (SR1):** destilacion por logits en linea desde Qwen/Qwen3.5-9B con Top-256 + Tail-Bucket KL (temperatura T=1.0), 210M de tokens y 800 pasos, con alineacion del prefijo del profesor mediante etiquetas think.

La innovacion tecnica mas destacable es el propio analisis de fallos publicado por los autores: identifican que la perdida de rendimiento se produjo durante el trasplante de vocabulario (49k a 248k tokens) y no durante el SFT ni la destilacion, porque la tabla de embeddings ampliada quedo infraentrenada con solo 5.24B de tokens de recuperacion. Los autores recomiendan para SR2 una continuacion de mid-training de 10B-20B tokens sobre mezclas equilibradas (FineWeb-Edu/DCLM, FineMath, PubMed, polaco limpio) y RL con recompensas verificables.

## Capacidades

- Generacion de texto conversacional en formato ChatML de un solo turno, con y sin prompt de sistema.
- Razonamiento basico y respuesta a preguntas de sentido comun y conocimiento general (evaluado en ARC, PIQA, HellaSwag, BoolQ).
- Capacidad matematica limitada (MathQA) y conocimiento medico muy debil (MedMCQA, PubMedQA).
- Comprension linguistica en polaco (MultiBLiMP-PL) e ingles.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso en la informacion disponible.
- No se documenta soporte de vision, audio ni modo thinking activo; las etiquetas think se usan unicamente para alinear el prefijo del profesor durante la destilacion.
- No se documenta capacidad de decodificacion especulativa ni attention lineal.

## Casos de uso

- **Prototipado de investigacion sobre trasplante de tokenizer:** el modelo y su model card sirven como referencia reproducible para estudiar el impacto de ampliar el vocabulario de 49k a 248k tokens en modelos de ~1B, con curvas de rendimiento por etapa publicadas.
- **Generacion de texto conversacional en polaco e ingles en entornos de bajos recursos:** con 1.515M de parametros y pesos safetensors de 3.0 GB, puede desplegarse en una unica GPU consumer para tareas de chat de baja exigencia, siempre que se acepte su calidad limitada.
- **Evaluacion comparativa de destilacion por logits:** la configuracion Top-256 + Tail-Bucket KL con alineacion de prefijo think es directamente reutilizable como receta de destilacion para otros modelos pequenos.
- **Linea base para experimentos de RL con recompensas verificables:** los autores senalan explicitamente que SR2 partira de este linaje para anadir RL de instrucciones, matematicas y uso de herramientas, por lo que SR1 es el punto de partida documentado.
- **Analisis de bucles de repeticion en decodificacion greedy:** el fallo documentado en IFEval (bucles de tokens como "#1 #2 #2 ..." con repetition_penalty=1.0) lo convierte en un caso de prueba para tecnicas de mitigacion en inferencia, como repetition_penalty=1.12.
- **Investigacion sobre perplejidad y convergencia de embeddings:** con WikiText-2 de 1.787 y una tabla de 248.320 entradas, es util para medir cuantos tokens de mid-training hacen falta para converger un vocabulario ampliado en modelos de ~1B.

## Benchmarks y rendimiento

### Media de los 4 benchmarks principales

| Benchmark | OLmicro 454M | Slayer1B 948M | SlayerQ-1B-SR1 |
|---|---:|---:|---:|
| ARC-Challenge | 37.11 | 37.11 | 37.46 |
| PIQA | 72.27 | 67.58 | 69.75 |
| HellaSwag | 52.34 | 55.47 | 53.66 |
| BoolQ | 61.72 | 60.94 | 67.86 |
| Media | 55.86 | 55.27 | 57.18 |

### Progresion completa CodeSOTA (0-shot)

| Benchmark | Slayer 1B 1.09 (49k tok) | Bielik 1.5B v3 | SlayerQ-1B-Base (5.24B) | SlayerQ-1B-SFT | SlayerQ-1B-SR1 |
|---|---:|---:|---:|---:|---:|
| MultiBLiMP (PL) | 98.2 | 94.5 | 96.45 | 96.21 | 96.21 |
| ARC-Easy | 66.2 | 54.6 | 69.74 | 68.73 | 69.53 |
| ARC-Challenge | 35.4 | 36.1 | 37.29 | 38.05 | 37.46 |
| MathQA | 22.0 | 32.4 | 23.85 | 23.85 | 23.65 |
| HellaSwag | 55.3 | 63.7 | 53.58 | 53.87 | 53.66 |
| PIQA | 72.7 | 71.9 | 70.35 | 70.18 | 69.75 |
| Social IQa | 41.8 | 43.6 | 41.20 | 41.20 | 41.66 |
| MedMCQA | 27.9 | 39.1 | 23.55 | 23.55 | 23.57 |
| PubMedQA | 55.2 | 62.4 | 58.60 | 58.60 | 59.20 |
| WikiText-2 (↓) | 1.714 | 1.674 | 1.784 | 1.782 | 1.787 |

### Seguimiento de instrucciones (IFEval)

Evaluado sobre los 541 prompts y 834 instrucciones de google/IFEval, decodificacion greedy en BF16, max_new_tokens=1024, ChatML de un solo turno y sin prompt de sistema:

| Metrica | Slayer 1B 1.09/1.08 | SlayerQ-1B-SR1 |
|---|---:|---:|
| Prompt-level strict | 18.1% | 15.34% |
| Prompt-level loose | — | 16.27% |
| Instruction-level strict | — | 25.06% |
| Instruction-level loose | — | 26.98% |

## Requisitos de hardware

- **VRAM estimada para inferencia:** no se proporcionan cifras oficiales. Como referencia orientativa, un modelo de 1.515M de parametros en BF16 ocupa aproximadamente 3,0 GB solo en pesos, mas overhead de KV cache; en cuantizacion de 8 bits rondaria 1,5 GB y en 4 bits unos 0,8 GB.
- **GPU recomendadas:** no disponible en la informacion proporcionada. Por tamano, cabe en cualquier GPU consumer con 4 GB o mas de VRAM en cuantizacion, y en GPU de datacenter como A100 o H100 sin problema.
- **Cabe en consumer GPU:** si, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4090, entre otras, aunque no hay datos oficiales de despliegue.
- **Opciones de despliegue:** no se documentan en la model card. El formato safetensors es compatible con frameworks estandar como transformers, vLLM o TGI; no se menciona publicacion de GGUF para llama.cpp u Ollama.
- **Latencia y throughput estimados:** no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| **SlayerQ-1B-SR1** | 1.515M | 16k | Apache 2.0 | Media CodeSOTA 57.18; IFEval strict 15.34% |
| Slayer1B 948M (linea base original) | 948M | 16k | No disponible | Media CodeSOTA 55.27; IFEval strict 18.1% |
| Bielik 1.5B v3 | ~1.5B | No disponible | No disponible | Mejor en HellaSwag (63.7), MedMCQA (39.1), PubMedQA (62.4); peor en ARC-Easy (54.6) |
| OLmicro 454M | 454M | No disponible | No disponible | Media de 4 benchmarks 55.86 |

Bielik 1.5B v3 supera a SlayerQ-1B-SR1 en la mayoria de benchmarks de conocimiento y sentido comun, mientras que SlayerQ-1B-SR1 mantiene ventaja en ARC-Easy, ARC-Challenge y MultiBLiMP-PL frente a Bielik. Frente a su linea base Slayer1B 948M, SlayerQ-1B-SR1 mejora la media de los 4 benchmarks (57.18 frente a 55.27) pero empeora en IFEval strict (15.34% frente a 18.1%).

## Limitaciones y advertencias

- **Degradacion por trasplante de vocabulario:** los autores documentan caidas claras respecto a la linea base de 49k tokens en MedMCQA (27.9 a 23.57), PIQA (72.7 a 69.75), HellaSwag (55.3 a 53.66), MultiBLiMP-PL (98.2 a 96.21) y WikiText-2 (1.714 a 1.787), atribuidas a que los embeddings de 248.320 tokens no convergieron con solo 5.24B de tokens de recuperacion.
- **Conocimiento medico y STEM muy debil:** MedMCQA en 23.57% y MathQA en 23.65% estan cerca de niveles aleatorios; no es adecuado para dominios medicos, cientificos o matematicos.
- **Bucles de repeticion en decodificacion greedy:** con repetition_penalty=1.0 se observan bucles de tokens; los autores recomiendan repetition_penalty=1.12 en inferencia.
- **Seguimiento de instrucciones limitado:** IFEval strict del 15.34% y loose del 16.27%, por debajo de la linea base; no se ha realizado RL especifico de instrucciones.
- **Riesgo de alucinacion:** no se documenta evaluacion de factualidad ni de tasas de alucinacion; el conocimiento factual inyectado mediante 210M de tokens de destilacion es limitado por diseno.
- **Solo dos idiomas:** polaco e ingles; no se documenta soporte de castellano ni de otros idiomas.
- **Contexto nativo de 16k:** aunque suficiente para chat, es inferior al de modelos actuales de su gama.
- **Licencia Apache 2.0:** permite uso comercial, pero al tratarse de un checkpoint experimental con calidad documentada como modesta, no se recomienda su uso en produccion sin evaluacion previa.
- **Modelo experimental:** la propia model card lo describe como una iteracion de investigacion (SR1) con mejoras modestas y un plan explicito de reentrenamiento para SR2.

## Enlaces

- Hugging Face: https://huggingface.co/SlayerLab/SlayerQ-1B-SR1
- Modelo base SFT: https://huggingface.co/SlayerLab/SlayerQ-1B-SFT
- Modelo base tras trasplante de tokenizer: https://huggingface.co/SlayerLab/SlayerQ-1B-Base
- Modelo base original: https://huggingface.co/SlayerLab/Slayer1B-1.10-Base-08.12
- Profesor de destilacion: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de evaluacion IFEval: https://huggingface.co/google/IFEval
