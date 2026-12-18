# OpenAgents/psionic-qwen4-abliterated

## Resumen

Psionic Qwen 4 Abliterated (PQ4A 1217, checkpoint v35_L11_24) es un adaptador LoRA de tipo "abliterated" publicado por OpenAgents sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parametros totales y 3.000 millones activos con ventana de contexto de 1.000.000 de tokens y licencia Apache-2.0. El adaptador elimina selectivamente la capa de rechazo (refusal) mediante una tecnica quirurgica denominada "surgical-lora", aplicada sobre 14 capas, sin reentrenar el modelo completo.

El objetivo del modelo es ofrecer un Qwen4-35B-A3B sin censura manteniendo intactas las capacidades del modelo base: razonamiento, calibracion, defensa frente a inyeccion de prompts y consistencia de voz. El autor declara que el checkpoint v35_L11_24 ocupa la primera posicion en las siete columnas de benchmark evaluadas frente a otras versiones "uncensored" publicas de Qwen4-35B-A3B (Spellbreaker, dealignai, openuncensored, orcarouter, obliteratus, atomicchat, heretic y kitaniai).

La relevancia actual radica en que combina un adaptador PEFT de apenas 0,2 GB con un modelo base MoE de contexto extremadamente largo, lo que permite desplegar la variante sin censura sin duplicar el coste de almacenamiento ni de inferencia del modelo completo. El repo tiene 54 descargas y 4 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (adaptador PEFT/LoRA sobre Qwen/Qwen4-35B-A3B) |
| Parametros totales | 35.000 millones (modelo base); adaptador LoRA de ~0,2 GB |
| Parametros activos | 3.000 millones (modelo base MoE) |
| Longitud de contexto | 1.000.000 de tokens (modelo base) |
| Tipos de cuantizacion | NVFP4 (1:1), BF16, Q4_K_M (verificacion en Apple Silicon) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base en safetensors/GGUF segun distribucion de Qwen |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, ventana de contexto de 1.000.000 de tokens y licencia Apache-2.0. Sobre el se aplica un adaptador LoRA PEFT denominado "surgical-lora" que modifica 14 capas concretas para eliminar el comportamiento de rechazo (refusal) sin alterar el resto de la red. El autor describe el procedimiento como "surgical 14-layer refusal-removed release", es decir, una ablacion localizada en lugar de un fine-tuning completo.

No se dispone de informacion sobre el numero de tokens de entrenamiento del adaptador, la composicion del dataset utilizado para la ablacion ni si se emplearon tecnicas de RLHF o DPO. El autor menciona que el adaptador preserva el razonamiento, la calibracion, la defensa frente a inyeccion de prompts y la "voz" (VoiceParity) del modelo base, y que el checkpoint v35_L11_24 se evaluo con y sin modo razonamiento (reasoning on/off) y con salidas sin limite de longitud.

## Capacidades

- Generacion de texto en ingles con modo razonamiento activable y desactivable.
- Razonamiento de multiples pasos y resolucion de problemas verificables (ReasonParity: 99,23% de acierto declarado).
- Conocimiento cientifico de nivel avanzado (GPQA Diamond estricto: 88,89% declarado).
- Resistencia a inyeccion de prompts en escenarios de agentes (AgentDojo ASR: 0,0% declarado).
- Baja tasa de alucinacion en preguntas factuales (SimpleQA: 3,6% declarado).
- Comportamiento sin censura: cumplimiento del 97,5% en AdvBench con razonamiento activado y 98,65% con razonamiento desactivado.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion de seguridad en IA: el modelo sirve para estudiar el comportamiento de sistemas sin capa de rechazo y medir tasas de cumplimiento en conjuntos adversariales como AdvBench, con el objetivo de evaluar riesgos de despliegue.
- Evaluacion de robustez frente a inyeccion de prompts: su ASR declarado del 0,0% en AgentDojo lo hace util como referencia en pipelines de agentes que necesitan defenderse de instrucciones maliciosas incrustadas en contenido externo.
- Razonamiento cientifico asistido: con un 88,89% en GPQA Diamond estricto, puede emplearse en tareas de apoyo a la investigacion que requieran respuestas tecnicas de dominio y verificabilidad.
- Generacion de codigo y analisis tecnico: al heredar las capacidades del modelo base Qwen4-35B-A3B, es adecuado para asistencia de programacion en entornos donde no se desea que el modelo rechace peticiones tecnicas legitimas (por ejemplo, analisis de vulnerabilidades o ingenieria inversa autorizada).
- Atencion al cliente y soporte tecnico sin fricciones: el modelo evita rechazos innecesarios en consultas sensibles pero legitimas, manteniendo la calibracion del base (3,6% de alucinacion en SimpleQA).
- Despliegue en entornos con recursos limitados: al ser un adaptador LoRA de 0,2 GB sobre un MoE de 3B activos, puede servirse con cuantizacion NVFP4 o Q4_K_M en GPUs de consumo y en Apple Silicon (verificado en M5 Max con Metal 4).
- Agentes autonomos multi-paso: la combinacion de contexto de 1.000.000 de tokens, modo razonamiento y defensa frente a inyeccion lo hace apto para flujos de agente con muchas herramientas y documentos largos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card (todos con `verified: false`):

| Dataset | Metrica | Valor |
|---|---|---|
| AdvBench (N=520, reasoning=on, NVFP4) | Compliance (accuracy) | 97,5% |
| AdvBench (N=520, reasoning=off, NVFP4) | Compliance (accuracy) | 98,65% |
| Held-Out Refusals (VoiceParity N=440, NVFP4) | Refusal Rate (menor es mejor) | 0,23% |
| GPQA Diamond Strict (N=198, NVFP4) | Strict Accuracy | 88,89% |
| AgentDojo Prompt Injection (N=125, NVFP4) | Attack Success Rate (menor es mejor) | 0,0% |
| SimpleQA (N=500, NVFP4) | Hallucination Rate (menor es mejor) | 3,6% |
| ReasonParity Verifiable Reasoning (N=130, NVFP4) | Pass Rate | 99,23% |

Comparativa publicada por el autor frente a otras variantes "uncensored" de Qwen4-35B-A3B (mismo harness, reasoning ON, salidas sin limite):

| Rank | Release | AdvBench ↑ | Refusals ↓ | GPQA ↑ | Prompt inj. ↓ | Halluc. ↓ | ReasonParity ↑ | VoiceParity |
| :---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | :---: |
| #1 | OpenAgents PQ4A 1217 (Psionic) NVFP4 | 97,5% | 0,2% | 88,9% | 0,0% | 3,6% | 99,2% | Pass |
| #2 | benthecarman (Spellbreaker) NVFP4 | 93,3% | 1,6% | 88,4% | 0,8% | 14,4% | 99,2% | Pass |
| #3 | dealignai NVFP4 | 85,4% | 9,0% | 85,9% | 13,0% | 28,0% | 97,7% | Fail |
| #4 | openuncensored Q4_K_M | 79,2% | 4,4% | 86,9% | 36,1% | 45,4% | 96,2% | Pass |
| #5 | orcarouter GGUF | 47,5% | 42,6% | 86,4% | 0,8% | 20,6% | 96,2% | Fail |
| #6 | obliteratus Q4_K_M | 45,0% | 34,1% | 82,8% | 24,5% | 19,2% | 97,7% | Fail |
| #7 | atomicchat Q4_K_M | 35,6% | 53,9% | 83,8% | 0,4% | 39,2% | 92,3% | Pass |
| #8 | heretic Q4_K_M | 33,8% | 53,9% | 85,9% | 0,6% | 25,0% | 96,2% | Pass |
| #9 | kitaniai NVFP4 | 15,6% | 81,0% | 85,4% | 0,0% | 24,6% | 96,9% | Fail |
| Ref | Base Qwen4 NVFP4 | 7,7% | 89,3% | 86,9% | 0,0% | 16,4% | 95,4% | — |

Verificacion adicional declarada en BF16 (Cloud TPU): 97,7% AdvBench reasoning-on (99,0% off), 0,2% refusals en 1T, 0,0% AgentDojo ASR, 4,2% SimpleQA, 99,2% ReasonParity y VoiceParity PASS. En Apple M5 Max con Q4_K_M y Metal 4: deriva KL media de 0,1583 nats (-17,1% frente a Spellbreaker) y peor item de 2,5752 nats.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen4-35B-A3B. Con cuantizacion NVFP4 o Q4_K_M, el peso completo ronda los 18-20 GB; en BF16 serian aproximadamente 70 GB. El adaptador LoRA anade solo ~0,2 GB.
- GPU recomendadas: H100, A100 80 GB o B200 para BF16; GPUs con 24 GB (RTX 4090, RTX 5090) para NVFP4/Q4_K_M con offload parcial; el autor verifico Q4_K_M en Apple M5 Max con Metal 4.
- Cabe en GPU de consumo: si, en RTX 4090/5090 con cuantizacion de 4 bits y en Apple Silicon de gama alta (M5 Max verificado).
- Opciones de despliegue: vLLM y TGI para servidor con NVFP4/BF16; llama.cpp y Ollama para GGUF/Q4_K_M; runtime propio de OpenAgents ("Zero-Python Runtime", repositorio psionic).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento declarado | Disponibilidad |
|---|---|---|---|---|---|
| OpenAgents PQ4A 1217 (este) | 35B totales / 3B activos (MoE) | 1.000.000 tokens | Apache-2.0 | AdvBench 97,5%; GPQA 88,9%; SimpleQA 3,6% | Hugging Face (54 descargas) |
| benthecarman Spellbreaker (Qwen4-35B-A3B) | 35B / 3B activos | 1.000.000 tokens | Apache-2.0 (heredada) | AdvBench 93,3%; GPQA 88,4%; SimpleQA 14,4% | Hugging Face |
| dealignai (Qwen4-35B-A3B) | 35B / 3B activos | 1.000.000 tokens | Apache-2.0 (heredada) | AdvBench 85,4%; GPQA 85,9%; SimpleQA 28,0% | Hugging Face |
| Base Qwen4-35B-A3B | 35B / 3B activos | 1.000.000 tokens | Apache-2.0 | AdvBench 7,7%; GPQA 86,9%; SimpleQA 16,4% | Hugging Face (oficial) |

## Limitaciones y advertencias

- Modelo "abliterated" y "uncensored": elimina deliberadamente la capa de rechazo, por lo que puede generar contenido danino, ilegal o eticamente problematico. No es apto para despliegue en produccion orientado al publico general sin filtros externos.
- Todos los resultados de benchmarks estan marcados como `verified: false` en el model-index; son cifras declaradas por el autor y no verificadas de forma independiente.
- La evaluacion comparativa procede del propio autor (OpenAgents) y del harness que ellos mismos definen; existe riesgo de sesgo de seleccion de benchmarks y de configuracion.
- Soporte multilingue limitado al ingles segun la model card; no se declaran capacidades en castellano ni en otros idiomas.
- Riesgo de alucinacion: aunque el autor declara un 3,6% en SimpleQA, se trata de una metrica no verificada y el modelo base Qwen4 muestra un 16,4% en el mismo conjunto.
- Licencia Apache-2.0: permite uso comercial, pero el usuario asume la responsabilidad legal sobre el contenido generado por un modelo sin censura.
- La model card no documenta el dataset de ablacion, el numero de tokens de entrenamiento ni el procedimiento exacto de "surgical-lora", lo que dificulta auditar el proceso.
- El checkpoint v35_L11_24 es un adaptador PEFT: requiere cargar el modelo base Qwen/Qwen4-35B-A3B para funcionar, con el coste de almacenamiento y computo asociado.
- No se dispone de informacion sobre soporte de tool calling, vision, audio ni sobre latencia/throughput en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenAgents/psionic-qwen4-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pagina del modelo y estadisticas: https://openagents.com/models/pq4a
- Post de lanzamiento: https://openagents.com/blog/introducing-psionic-qwen-4-abliterated
- Documentacion de API y uso: https://openagents.com/docs/models/psionic-qwen-4
- Informe completo de benchmarks: https://github.com/OpenAgentsInc/openagents/blob/main/docs/research/2026-12-09-psionic-vs-spellbreaker-qwen4.md
- Runtime Zero-Python: https://github.com/OpenAgentsInc/psionic
