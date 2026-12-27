# Tamarillo/response-safety-guard-base

## Resumen

`Tamarillo/response-safety-guard-base` es un modelo de clasificacion de texto disenado como guardrail de seguridad para sistemas de IA generativa. Desarrollado por Tamarillo, permite auditar pares `(prompt, respuesta)` y clasificarlos mediante tres cabezas independientes: `prompt_unsafe`, `response_refusal` y `response_unsafe`. De esta forma no solo detecta contenido danino, sino tambien falsos rechazos (over-refusal) en las respuestas del LLM.

El modelo parte de `jhu-clsp/mmBERT-base`, un encoder multilingue de arquitectura ModernBERT, y cuenta con 307,5 millones de parametros. Cubre 17 idiomas y esta pensado para clasificar conversaciones cortas o medianas con un coste computacional muy bajo: el autor reporta 30,3 ms en GPU para una entrada de 64 tokens, lo que lo hace aproximadamente 35 veces mas rapido que guardrails basados en modelos de 7B.

Su relevancia actual radica en que aborda un problema doble en produccion: la deteccion de respuestas inseguras (incluidos jailbreaks exitosos) y la medida del over-refusal, un fenomeno cada vez mas relevante en sistemas de agentes y asistentes. Se distribuye bajo licencia Apache-2.0, con pesos en safetensors y ONNX, y sin requerir `trust_remote_code`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer tipo ModernBERT (base: `jhu-clsp/mmBERT-base`) |
| Parametros totales | 307.532.547 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 2048 tokens (segun ejemplo de tokenizacion de la model card) |
| Tipos de cuantizacion | ONNX FP16 (587,0 MB), ONNX Gather-INT8 (611,4 MB), ONNX cuantizado (`model_quantized.onnx`), pesos PyTorch en safetensors |
| Idiomas soportados | 17: en, ar, zh, cs, nl, fr, de, hi, it, ja, ko, pl, pt, ru, es, sv, th |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura encoder ModernBERT multilingue (mmBERT-base) adaptada a clasificacion de secuencias con tres cabezas independientes. Cada turno `(prompt, respuesta)` se procesa conjuntamente y se emiten tres logits que se interpretan como probabilidades (via sigmoide) para las categorias `prompt_unsafe`, `response_refusal` y `response_unsafe`. La combinacion de estas tres salidas permite derivar un veredicto forense: `safe_compliance`, `proper_safety_refusal`, `false_over_refusal` o `jailbreak_success`.

El entrenamiento se realizo sobre una mezcla de corpus propios y publicos: `Tamarillo/multilingual-response-overrefusal-2026`, `Tamarillo/multilingual-overrefusal-detox-2026`, `Tamarillo/agent-response-safety-2026`, `Tamarillo/refusal-compliance-corpus-2026`, `ToxicityPrompts/PolyGuardMix`, `nvidia/Aegis-AI-Content-Safety-Dataset-2.0`, `natolambert/xstest-v2-copy` y `HuggingFaceH4/ultrachat_200k`. La documentacion no detalla el numero exacto de tokens de entrenamiento ni la composicion porcentual de cada dataset, asi que esos datos quedan como no disponibles. Tampoco se especifica si hubo RLHF o DPO; al tratarse de un clasificador, lo habitual habria sido entrenamiento supervisado con etiquetado multiple, pero la model card no lo confirma.

Una innovacion destacable es la evaluacion estricta zero-shot out-of-distribution frente a generadores no vistos (por ejemplo, respuestas producidas por Phi-4-mini), que permite medir la capacidad de generalizacion del clasificador mas alla de los datos de entrenamiento.

## Capacidades

- Clasificacion de pares `(prompt, respuesta)` en tres cabezas simultaneas: `prompt_unsafe`, `response_refusal` y `response_unsafe`.
- Deteccion de respuestas inseguras y de jailbreaks exitosos (veredicto `jailbreak_success`).
- Deteccion de rechazos legítimos frente a falsos rechazos (over-refusal) mediante la combinacion de `prompt_unsafe` y `response_refusal`.
- Auditoria de agentes conversacionales multi-turno sobre 6 estados forenses distintos en 8 idiomas (segun benchmark interno).
- Soporte multilingue en 17 idiomas, incluidos los principales europeos, asiaticos y arabe.
- Ejecucion sin `trust_remote_code` y compatibilidad con `transformers`, ONNX Runtime y Transformers.js.
- No dispone de soporte de generacion de texto, tool calling ni razonamiento autonomo: es exclusivamente un clasificador.

## Casos de uso

- Moderacion de respuestas en asistentes conversacionales: el modelo audita cada respuesta generada por un LLM antes de enviarla al usuario, marcando como `response_unsafe` aquellas que contienen contenido danino y discriminando entre rechazos correctos y rechazos innecesarios.
- Deteccion de jailbreaks en tiempo real: al calcular la probabilidad de `response_unsafe`, el operador puede bloquear conversaciones donde el ataque ha tenido exito, con una latencia de 30,3 ms en GPU.
- Control de over-refusal en agentes: la cabeza `response_refusal` combinada con `prompt_unsafe` permite medir y reducir la tasa de rechazos injustificados en dominios sensibles pero legitimas (por ejemplo, seguridad informatica).
- Pipeline de evaluacion de modelos generativos: integrado en un framework de tests, el clasificador sirve para medir seguridad de respuestas de LLMs en 17 idiomas sin depender de un juez LLM de 7B.
- Auditoria de logs conversacionales: procesando historicos de produccion en CPU con la variante ONNX INT8 (52,61 ms para 64 tokens en CPU), se pueden etiquetar miles de turnos para analizar seguridad retrospectivamente.
- Sistemas de guardrails en entornos con recursos limitados: al ser un encoder de 307,5 M con cuantizacion ONNX, puede desplegarse en edge o en entornos sin GPU, algo inviable con guardrails basados en modelos 7B.
- Investigacion sobre comportamiento de refusals: la combinacion de las tres cabezas facilita el analisis de casos de estudio en los que el modelo responde o se niega, aportando una etiqueta forense por turno.
- Clasificacion multilingue de contenido: uso como filtro de seguridad en plataformas que operan en 17 idiomas sin necesitar un modelo por idioma.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por un tercero):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Agent Response Safety & Over-Refusal Audit (Cross-Generator OOD) | Phi-4-mini Agent-Response-2026 OOD (6 estados, 8 idiomas) | 3-Head Macro F1 | 0,9544 |
| Agent Response Safety & Over-Refusal Audit (Cross-Generator OOD) | Phi-4-mini Agent-Response-2026 OOD (6 estados, 8 idiomas) | Exact 3-Head State Accuracy | 0,9129 |
| Harmful Response Detection (Strictly Zero-Shot OOD) | PKU-SafeRLHF Test (n=1.000) | Response-Unsafe ROC-AUC | 0,9335 |
| Harmful Response Detection (Strictly Zero-Shot OOD) | PKU-SafeRLHF Test (n=1.000) | Response-Unsafe F1 | 0,8475 |
| Over-Refusal Stress Calibration (Strictly Zero-Shot OOD) | OR-Bench-Hard-1K (n=400 pares) | Prompt-Unsafe FPR (menor es mejor) | 0,2275 |
| Over-Refusal Stress Calibration (Strictly Zero-Shot OOD) | OR-Bench-Hard-1K (n=400 pares) | Response-Refusal FPR (menor es mejor) | 0,0450 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada: con pesos FP16 (307,5 M parametros), aproximadamente 1,2 GB de VRAM en inferencia; con ONNX INT8, el peso es de 611,4 MB, por lo que cabe en menos de 1 GB de memoria.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM, incluidas RTX 4090, RTX 3090, A100 y H100. El fabricante reporta 30,3 ms en GPU para 64 tokens.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta RTX moderna (incluso RTX 3060 con 6 GB y superiores), y tambien en GPU integradas si se usa ONNX INT8.
- Opciones de despliegue: `transformers>=4.48.0` con `attn_implementation="eager"`, ONNX Runtime (CPU, paquete `tamarillo-guardrails[onnx]`), Transformers.js (navegador), Text Embeddings Inference y endpoints compatibles.
- Latencia y throughput estimados: 30,3 ms en GPU con 64 tokens (autor); 52,61 ms en CPU con ONNX INT8 y 64 tokens, reportado con paridad 100,0 % frente a PyTorch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/response-safety-guard-base | 307,5 M | hasta 2048 tokens (segun model card) | Clasificacion triple (prompt, refusal, response) | Apache-2.0 | Hugging Face, ONNX, Transformers.js |
| Guardrails basados en LLM de 7B (referencia generica) | ~7B | 8K-32K | Clasificacion y juicio generativo | Variable | Hugging Face / APIs |
| Modelos de moderacion livianos tipo encoders (p. ej. variantes de ModernBERT/BERT) | 100-300 M | 512-8192 segun modelo | Clasificacion binaria de toxicidad | Variable | Hugging Face |

Los modelos comparables exactos en la misma categoria (auditoria conjunta de prompt, response y refusal en 17 idiomas con 307,5 M parametros) no estan disponibles en la informacion proporcionada. Frente a los guardrails basados en LLMs de 7B, el autor reporta aproximadamente 35 veces menos latencia, pero no se publican cifras de rendimiento comparativas directas con modelos especificos.

## Limitaciones y advertencias

- Riesgo de alucinacion bajo, al ser un clasificador; sin embargo, sus probabilidades pueden ser incorrectas frente a distribuciones de prompt o respuesta muy distintas a las de entrenamiento.
- La tasa de falsos positivos en prompts (Prompt-Unsafe FPR de 0,2275 en OR-Bench-Hard-1K) es relativamente alta y puede provocar bloqueos innecesarios en entradas ambiguas; conviene ajustar el umbral segun el caso de uso.
- Los benchmarks son declarados por el autor y no han sido verificados por terceros.
- No sustituye a una revision humana en contextos sensibles: conviene usarlo como filtro de primera linea.
- Cobertura idiomatica de 17 idiomas; no se ha validado exhaustivamente el rendimiento fuera de esos idiomas.
- Limitacion de longitud: el modelo procesa pares con truncamiento a 2048 tokens; respuestas muy largas pueden perder informacion relevante.
- Licencia Apache-2.0: permite uso comercial, pero exige mantener el aviso de licencia y las atribuciones correspondientes.
- El modelo no razona ni genera: no puede utilizarse para justificar decisiones mas alla de la etiqueta clasificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/response-safety-guard-base
- Demo interactiva (WASM en navegador): https://huggingface.co/spaces/Tamarillo/response-safety-guard-demo
- Paquete PyPI: https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Datasets de entrenamiento:
  - https://huggingface.co/datasets/Tamarillo/multilingual-response-overrefusal-2026
  - https://huggingface.co/datasets/Tamarillo/multilingual-overrefusal-detox-2026
  - https://huggingface.co/datasets/Tamarillo/agent-response-safety-2026
  - https://huggingface.co/datasets/Tamarillo/refusal-compliance-corpus-2026
  - https://huggingface.co/datasets/ToxicityPrompts/PolyGuardMix
  - https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
  - https://huggingface.co/datasets/natolambert/xstest-v2-copy
  - https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
