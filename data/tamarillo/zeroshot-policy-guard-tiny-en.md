# Tamarillo/zeroshot-policy-guard-tiny-en

## Resumen

Tamarillo/zeroshot-policy-guard-tiny-en es un modelo de clasificación zero-shot y NLI desarrollado por Tamarillo, orientado a guardrails de politicas y seguridad en IA. Esta construido sobre el encoder Ettin de 32 millones de parametros (jhu-clsp/ettin-encoder-32m), una arquitectura derivada de ModernBERT, y se publica bajo licencia Apache-2.0. Su funcion principal es evaluar si un texto (premisa) implica una etiqueta o politica arbitraria definida en tiempo de inferencia, sin necesidad de reentrenamiento.

El modelo resuelve el problema de clasificar intenciones, temas, clausulas NLI y politicas personalizadas en escenarios fuera de dominio con un footprint minimo, orientado a despliegues ligeros (incluido navegador mediante WASM). Soporta ventanas de hasta 3.584 tokens y se distribuye en safetensors y ONNX (FP32 y FP16), sin requerir `trust_remote_code`.

Es relevante por su enfoque en evaluacion estrictamente OOD y por estar disenado como capa de policy guardrails para sistemas de IA, con un tamano de 32,0 millones de parametros que lo hace viable en CPU consumer y entornos edge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo ModernBERT (base: Ettin encoder 32M) |
| Parametros totales | 32.031.746 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 3.584 tokens |
| Tipos de cuantizacion | FP32, FP16 (artefactos ONNX); safetensors en precision de entrenamiento |
| Idiomas soportados | Ingles (en); evaluacion con suite multilingue OOD XNLI-15 y SIB-200 |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 128,4 MB / FP16 64,3 MB) |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencias (`AutoModelForSequenceClassification`) con dos etiquetas: `entailment` (indice 0) y `not_entailment` (indice 1). Se emplea en modo zero-shot aplicando una plantilla de hipotesis por etiqueta candidata (por ejemplo, "This text is about {}.") y aplicando softmax sobre la salida del par premisa-hipotesis. La base es el encoder Ettin de 32M, derivado de ModernBERT, con atencion tipo encoder y ventana efectiva de hasta 3.584 tokens. No se indica uso de decodificacion especulativa ni mecanismos de atencion lineal en la informacion disponible.

La version v4 se entrena desde cero sobre la base canonica `jhu-clsp/ettin-encoder-32m`. Los datasets declarados incluyen `MoritzLaurer/synthetic_zeroshot_mixtral_v0.1`, `nyu-mll/multi_nli`, `alisawuffles/WANLI`, `lytang/C2D-and-D2C-MiniCheck`, `mteb/amazon_massive_intent`, `mteb/amazon_massive_scenario`, `ToxicityPrompts/PolyGuardMix`, `Tamarillo/multilingual-zeroshot-policy-2026` y `Tamarillo/multilingual-nli-clause-entailment-2026`. No se detalla el numero total de tokens ni si hubo RLHF o DPO; no obstante, el objetivo declarado es clasificacion por entailment, por lo que el entrenamiento se orienta a objetivos supervisados tipo NLI.

## Capacidades

- Clasificacion zero-shot de politicas, intenciones, temas y clausulas NLI definidas en tiempo de inferencia.
- Clasificacion de entailment / not_entailment con dos etiquetas de salida.
- Soporte de `pipeline("zero-shot-classification")` de transformers y ejecucion por ONNX Runtime sin PyTorch.
- Ventana de contexto de hasta 3.584 tokens con truncado `only_first`.
- Ejecucion en navegador via WASM y en CPU de bajo coste.
- Multilenguaje parcial: aunque la lengua objetivo es ingles, se evalua en suites multilingues OOD (XNLI-15, SIB-200), con rendimiento limitado fuera de ingles.
- No se declaran capacidades de generacion, razonamiento generativo, tool calling, agentes, vision ni audio.

## Casos de uso

- Guardrails de politicas de contenido en aplicaciones de IA: el modelo recibe un texto y una lista de politicas y devuelve probabilidades de incumplimiento, permitiendo bloquear o enrutar peticiones antes de invocar un LLM generativo.
- Clasificacion de intenciones zero-shot en atencion al cliente: con 3.584 tokens de contexto, puede procesar transcripciones largas y asignar la intencion entre etiquetas arbitrarias (por ejemplo, para plataformas tipo Banking77 o CLINC-150).
- Verificacion de consistencia en pipelines de datos: comprobar si un texto implica afirmaciones (NLI) y etiquetar entradas en tareas de validacion documental.
- Moderacion de contenido y toxicidad: usando el entrenamiento sobre `PolyGuardMix` y sinteticos NLI, puede actuar como filtro previo en sistemas conversacionales.
- Despliegue edge/browser en demos interactivas: por su tamano (32M) y artefactos ONNX (64,3 MB FP16), puede ejecutarse en navegador via WASM con latencias en CPU del orden de milisegundos.
- Filtrado previo en sistemas de recuperacion o routing de documentos: clasificar si un documento pertenece a un dominio (AG News, SIB-200) en entornos con presupuesto computacional minimo.
- Pre-filtro de jailbreaks y abusos en proxies de API: sus etiquetas tipo entailment pueden combinarse con heuristicas para disparar revisiones adicionales.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en evaluacion OOD v4 clean-room:

| Benchmark | Metrica | Valor |
|---|---|---|
| OOD CLINC-150 (10-way intent, n=400) | Accuracy | 0,7300 |
| OOD Banking77 intent (n=300) | Accuracy | 0,6467 |
| OOD AG News topic (n=400) | Accuracy | 0,6650 |
| OOD SIB-200 (15 idiomas, n=900) | Accuracy | 0,3011 |
| OOD XNLI-15 (n=1.800) | Macro ROC-AUC | 0,6793 |
| OOD XNLI-15 en ingles | ROC-AUC | 0,9187 |
| OOD ContractNLI (n=400) | ROC-AUC | 0,6624 (Ent F1=0,0947) |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: viable. El autor reporta 9,5 ms por muestra en CPU con 64 hilos y 0,75 s con 2.048 tokens (artefacto ONNX FP32).
- VRAM estimada para GPU: el modelo (32M parametros, ~128 MB FP32 / ~64 MB FP16) cabe con amplio margen en cualquier GPU consumer (RTX 3060, RTX 4090, etc.); no requiere VRAM significativa.
- GPU recomendadas: no se especifican; el enfasis del proyecto es CPU y WASM.
- Consumer GPU: si, cabe en cualquier GPU con mas de 1 GB de memoria.
- Opciones de despliegue: ONNX Runtime (`onnx/model.onnx` FP32, `onnx/model_fp16.onnx` FP16), PyTorch `transformers` (paridad 1:1 con ONNX), pipeline `zero-shot-classification`, WASM en navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un encoder de clasificacion).
- Latencia/throughput: 9,5 ms @ 64 hilos en CPU (FP32, 64 tokens); 0,75 s para 2.048 tokens. Diferencia maxima de probabilidad entre FP32 y FP16: 0,00781.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/zeroshot-policy-guard-tiny-en | 32,0M | 3.584 | Encoder ModernBERT/Ettin | Apache-2.0 | HF + ONNX + WASM |
| jhu-clsp/ettin-encoder-32m (base) | 32,0M | no disponible en esta ficha | Encoder | no disponible en esta ficha | HF |
| MoritzLaurer/DeBERTa-v3-base-mnli (referencia NLI) | ~184M | no disponible en esta ficha | Encoder DeBERTa | no disponible en esta ficha | HF |

No se dispone en la informacion proporcionada de resultados comparativos de benchmarks frente a alternativas concretas. No disponible.

## Limitaciones y advertencias

- Rendimiento fuera de ingles muy limitado: OOD SIB-200 cae a 0,3011 y XNLI-15 macro ROC-AUC a 0,6793, frente a 0,9187 en ingles.
- Rendimiento bajo en tareas de contrato/entailment fino: ContractNLI ROC-AUC 0,6624 y Ent F1 0,0947, insuficiente para uso autonomo en revisiones contractuales.
- Riesgo de alucinacion de etiquetas aun siendo un clasificador: probabilidades softmax pueden dar falsa confianza en etiquetas no relacionadas; se recomienda umbral y calibracion.
- Sesgos desconocidos: no se publica analisis de sesgos en la informacion disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificacion sin obligaciones de reentrenamiento; conservar avisos de licencia.
- Evaluaciones declaradas por el autor y marcadas como no verificadas; no debe asumirse equivalencia en dominios propios sin evaluacion previa.
- Adecuado como guardrail complementario, no como unico mecanismo de seguridad.
- La truncacion es `only_first`, por lo que premisas muy largas pueden perder informacion relevante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/zeroshot-policy-guard-tiny-en
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Demo WASM: https://huggingface.co/spaces/Tamarillo/zeroshot-policy-guard-demo
- Dataset: https://huggingface.co/datasets/Tamarillo/multilingual-zeroshot-policy-2026
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
