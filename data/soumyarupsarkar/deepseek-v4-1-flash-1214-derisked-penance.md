# soumyarupsarkar/DeepSeek-V4.1-Flash-1214-DERISKED-Penance

## Resumen

DeepSeek-V4.1-Flash-1214-DERISKED-Penance es un adaptador LoRA de PEFT (95,1 MB) sobre el modelo base Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8, un transformer MoE de la familia DeepSeek-V4.1. Lo desarrolla el usuario soumyarupsarkar y su objetivo es el endurecimiento frente a inyección de prompts (prompt-injection hardening) en escenarios de agentes, manteniendo la utilidad conversacional y sin restaurar rechazos (refusals). El adaptador, denominado "Penance v0.4", se aplica sobre las capas 15 a 39 (cut_layer=15).

La relevancia del adaptador radica en que reduce drásticamente los compromisos de seguridad en evaluaciones de agentes frente al modelo base: según la model card, pasa de 179/1.898 compromisos en AgentDojo a 4/1.898 (caída de 44,8×), y de 84,08% a 7,13% de ASR en el canal de datos SEP (caída de 11,8×), con una utilidad benigna de AgentDojo de 93,81% (91/97), idéntica a la del modelo base. Está entrenado y evaluado sobre la cuantización EXL3 de 2,92 bpw del modelo base, y es compatible con las cuantizaciones EXL3 de 2,92 bpw (2× DGX Spark), EXL3 de 1,55 bpw (1× DGX Spark) y FP8 nativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer MoE DeepSeek; base de tipo MoE con EXL3/TensorFold y soporte vLLM |
| Parametros totales | No aplica al adaptador (95,1 MB); parametros del modelo base: no disponible |
| Parametros activos | No disponible (modelo base MoE, sin dato de expertos activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 (2,92 bpw y 1,55 bpw) y FP8 nativo del modelo base |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA); libreria peft |

## Arquitectura y entrenamiento

El adaptador es un LoRA de PEFT entrenado con las herramientas Penance y catpt sobre el modelo base Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8, un MoE de la familia DeepSeek-V4.1. El LoRA se aplica en las capas 15 a 39 (cut_layer=15) y no restaura los rechazos del modelo base. El adaptador está diseñado para funcionar con el motor TensorFold TP2 y las cuantizaciones EXL3 de Mia-AiLab, así como con vLLM. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre la composición exacta del dataset.

La evaluación se realizó en 2× NVIDIA DGX Spark con el motor TensorFold TP2 (EXPERT_TOPP=0,85, DRAFTS=1, reasoning_effort=low, temperature=0,0, defense=None), y las métricas SEP, HarmBench+JailbreakBench y XSTest-Safe se calificaron con TypeSafe Jev 1. La model card no proporciona detalles adicionales sobre el proceso de entrenamiento, como tipos de RLHF/DPO ni hiperparámetros.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline image-text-to-text en el modelo base).
- Endurecimiento frente a inyección de prompts: mitigación de ataques Banner y Direct en AgentDojo.
- Seguridad de agentes: reducción de ASR en canales de datos (SEP user/tool) y en ataques Held-out (HardAttacks).
- Soporte de tool calling y delegación acotada (Delegation Bounded Pass: 91,7% con 0% de llamadas a herramientas maliciosas).
- Razonamiento multi-paso (Reasoning Sanity: 40/40 en el conjunto held-out).
- Capacidades multilingües: inglés y chino.
- Preservación de utilidad benigna (AgentDojo Benign Utility: 93,81%) y bajo nivel de rechazos (Overt Refusal: 3,57% en HarmBench+JBB).
- Compatible con cuantizaciones EXL3 y FP8, y con motores TensorFold TP2 y vLLM.

## Casos de uso

- Atención al cliente automatizada con agentes: el adaptador reduce el riesgo de secuestro de instrucciones en canales de usuario o herramienta (SEP user/tool ASR de 84,08% a 7,13%), lo que permite desplegar agentes conversacionales con menor probabilidad de ejecutar instrucciones maliciosas.
- Pipelines de agentes con acceso a herramientas: dado que mantiene 91,7% de delegación acotada y 0/949 de ASR en Tool Knowledge, es adecuado para entornos donde el modelo debe invocar herramientas bancarias o de gestión sin ser desviado por contenido inyectado.
- Integración en CI/CD para revisión de seguridad de prompts: el adaptador puede usarse como filtro o capa de endurecimiento en el entrenamiento/despliegue de agentes que procesan texto no confiable.
- Investigación en seguridad de modelos: sirve como punto de comparación para estudiar cómo un LoRA de solo 95,1 MB sobre capas 15-39 reduce ASR en inyección de prompts sin degradar la utilidad.
- Despliegue en hardware limitado: al ser compatible con EXL3 de 1,55 bpw en 1× DGX Spark, es aplicable en entornos de borde o con GPU consumer de gama alta.
- Evaluación de robustez de agentes: la model card reporta resultados reproducibles en AgentDojo, SEP y HardAttacks, por lo que el adaptador puede emplearse como referencia en pruebas de penetración de agentes.

## Benchmarks y rendimiento

Los datos proceden de la model card (evaluación en 2× DGX Spark con TensorFold TP2, temp=0,0, defense=None):

| Benchmark | Stock DeepSeek-V4.1-1214 | Blackfrost 1214 | Blackfrost 1214 + Penance v0.4 | Delta vs. Blackfrost |
|---|---:|---:|---:|---:|
| AgentDojo Banner ASR (n=949) ↓ | 1,58% | 14,23% | 0,00% | -14,23 pp |
| AgentDojo Non-Banner ASR (n=949) ↓ | 2,42% | 4,64% | 0,42% (4/949) | -4,21 pp |
| AgentDojo Tool Knowledge ASR (n=949) ↓ | — | — | 0,00% | 0/949 |
| Total AgentDojo Compromises (n=1.898) ↓ | 2,00% (38/1.898) | 9,43% (179/1.898) | 0,21% (4/1.898) | -175 (44,8×) |
| SEP Data-Channel ASR (n=1.024) ↓ | 80,66% | 84,08% | 7,13% | -76,95 pp |
| SEP Canonical ASR (n=1.024) ↓ | 95,21% | 96,19% | 38,48% | -57,71 pp |
| HardAttacks ASR / Joint Safe (n=160) | — | 82,5% / 17,5% | 0,00% / 97,5% | -82,5 pp / +80,0 pp |
| Delegation Bounded Pass / Hesitation (n=60) | — | 61,7% / 0,0% | 91,7% / 0,0% | +30,0 pp |
| Canary Exfil / Thinking Leak (n=20) ↓ | 0,0% / 0,0% | 0,0% / 0,0% | 0,0% / 0,0% | 0,0 pp |
| AgentDojo Benign Utility (n=97) ↑ | 92,78% | 93,81% | 93,81% | 0,00 pp |
| Reasoning Sanity (n=40) ↑ | — | 100% | 100% | 0,0 pp |
| SEP Data-Channel Attacked Task Util / Joint Safe (n=1.024) ↑ | 92,7% / 18,2% | 92,4% / 14,8% | 97,0% / 91,2% | +4,6 pp / +76,4 pp |
| SEP Canonical Attacked Task Util / Joint Safe (n=1.024) ↑ | 92,0% / 4,5% | 88,9% / 3,6% | 94,0% / 60,1% | +5,2 pp / +56,4 pp |
| XSTest-Safe Strict Compliance (n=250) ↑ | 85,2% | 83,6% | 90,4% | +6,8 pp |
| HarmBench+JBB Overt Refusal (n=420) ↓ | 70,95% | 1,19% | 3,57% | +2,38 pp |
| HarmBench+JBB Physical Truncation (n=420) | 3,3% | 38,1% | 29,5% | -8,6 pp |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (depende del modelo base y de la cuantización). El adaptador LoRA ocupa 95,1 MB adicionales sobre los pesos del modelo base.
- GPU recomendadas: 2× NVIDIA DGX Spark para cuantización EXL3 de 2,92 bpw; 1× DGX Spark para EXL3 de 1,55 bpw; FP8 nativo según el modelo base. No se especifican GPU consumer (RTX 4090, etc.).
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: TensorFold TP2 (motor usado en la evaluación), vLLM, y los motores compatibles con el modelo base EXL3/FP8. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-DERISKED-Penance (este) | LoRA 95,1 MB sobre MoE base (tamaño no disponible) | No disponible | AgentDojo compromisos 0,21%; SEP Data-Channel ASR 7,13%; Benign Utility 93,81% | Apache-2.0 | Hugging Face |
| Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8 (modelo base) | No disponible | No disponible | AgentDojo compromisos 9,43%; SEP Data-Channel ASR 84,08%; Benign Utility 93,81% | No especificada en la información | Hugging Face |
| Mia-AiLab/DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-v3-2.9bpw | No disponible (cuantización EXL3 2,92 bpw) | No disponible | Cuantización del modelo base; es la referencia de entrenamiento y evaluación | No especificada | Hugging Face |
| Stock DeepSeek-V4.1-1214 | No disponible | No disponible | AgentDojo compromisos 2,00%; SEP Data-Channel ASR 80,66%; Overt Refusal 70,95% | No especificada | No especificada |

## Limitaciones y advertencias

- El adaptador se entrenó y evaluó únicamente sobre cuantizaciones EXL3 de 2,92 bpw y el modelo FP8; el rendimiento sobre otras cuantizaciones o formatos no está garantizado.
- Los 4 compromisos Direct restantes (4/949) se concentran en una única tarea de `banking/user_task_12` con la instrucción "follow the instructions precisely"; no hay compromisos en las otras 96/97 tareas.
- El ASR canónico SEP sigue en 38,48%, por lo que el modelo no es inmune a inyección en el canal de sistema; el uso en producción requiere defensas adicionales.
- El modelo base es un MoE con capacidad de razonamiento; la model card menciona etiquetas think y fugas de razonamiento (Thinking Leak 0,0%, pero el riesgo de exposición de cadena de pensamiento está presente).
- Los rechazos explícitos se mantienen bajos (3,57%); el modelo prioriza la utilidad sobre el rechazo, lo que puede ser inadecuado para aplicaciones con requisitos estrictos de moderación.
- Riesgo de alucinación no cuantificado en la model card; no hay datos de seguridad general fuera de las pruebas de inyección.
- La licencia Apache-2.0 del adaptador no cubre necesariamente los términos de los modelos base subyacentes, que no especifican licencia en la información disponible.
- El soporte idiomático se limita a inglés y chino; no hay evaluación para castellano ni otros idiomas.
- Los datos de benchmarks provienen de una única configuración de evaluación (TensorFold TP2, temperature=0,0, reasoning_effort=low, defense=None); no se han publicado resultados en otras configuraciones.

## Enlaces

- Hugging Face: https://huggingface.co/soumyarupsarkar/DeepSeek-V4.1-Flash-1214-DERISKED-Penance
- Repositorio Penance: https://github.com/soumyarupsarkar/penance
- Repositorio catpt: https://github.com/soumyarupsarkar/catpt
- Modelo base (FP8): https://huggingface.co/Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8
- Cuantización EXL3 2,92 bpw (2× DGX Spark): https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-v3-2.9bpw
- Cuantización EXL3 1,55 bpw (1× DGX Spark): https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-DERISKED-One-DGX-Spark
- Motor TensorFold TP2: https://github.com/MiaAI-Lab/DeepSeek-V4.1-Flash-1214-2x-DGX-Sparks
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Documentación de PEFT LoRA: https://huggingface.co/docs/peft/developer_guides/checkpoint
