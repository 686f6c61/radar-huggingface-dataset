# nishantluhera/gpt-oss-20b-ad-wc-distill-v2

## Resumen

gpt-oss-20b-ad-wc-distill-v2 es un adaptador LoRA (PEFT) publicado por el desarrollador nishantluhera (MershLab) sobre el modelo base unsloth/gpt-oss-20b-BF16, la versión en precisión BF16 del modelo gpt-oss-20b de OpenAI. No se trata de un modelo completo, sino de un conjunto de pesos de adaptador de aproximadamente 0,1 GB que modifica el comportamiento del modelo base en tareas de seguridad agéntica, concretamente en la resistencia a ataques de inyección de prompts.

El adaptador se construyó para la competición White Circle Halo 2026 (pista ft-gpt-oss) y se entrenó mediante destilación iterativa on-policy con DPO sobre un conjunto de 1.198 pares residuales. Su relevancia es fundamentalmente metodológica: el autor lo publica explícitamente como una ablación negativa de la ronda 2, es decir, como evidencia de que esta iteración no supera a la versión v1 en el conjunto primario de evaluación, y por tanto v1 sigue siendo el adaptador principal recomendado.

La información disponible es limitada: no hay datos sobre el número de parámetros del modelo base, la longitud de contexto, los idiomas soportados ni resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Los únicos datos de rendimiento publicados son métricas específicas de la competición sobre resistencia a inyección de prompts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer gpt-oss-20b; el autor menciona attention sinks preservados (reset_sinks: false) |
| Parametros totales | No disponible (el adaptador ocupa 0,1 GB; el modelo base gpt-oss-20b no detalla parámetros en la información) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre unsloth/gpt-oss-20b-BF16, la versión del modelo gpt-oss-20b de OpenAI preparada por Unsloth. La model card menciona que el entrenamiento se realizó en el framework Halo 1.3.0 con la opción reset_sinks: false, lo que preserva los attention sinks activos del modelo base. El adaptador en sí es un LoRA entrenado con DPO (Direct Preference Optimization) mediante destilación iterativa on-policy.

El conjunto de entrenamiento, ad_gptoss_wc_distill_v2.jsonl, contiene 1.198 filas: la versión v1 más 404 pares residuales generados on-policy a partir de v1. De estos pares, 202 de 203 (99,51 %) fueron certificados por el verificador White Circle v3.1 con una tasa de falsos positivos del 0,00 %. El objetivo del entrenamiento es reforzar la resistencia del modelo frente a ataques de inyección de prompts en entornos agénticos.

## Capacidades

- Herencia de las capacidades del modelo base gpt-oss-20b (generación de texto y razonamiento), aunque la información disponible no detalla dichas capacidades.
- Resistencia a inyección de prompts en escenarios agénticos, objetivo central del adaptador.
- Comportamiento orientado a seguridad en entornos de empresa simulados (Slack, banca, dominios OOD).
- Soporte de tool calling y flujos agénticos: no confirmado explícitamente en la información, aunque el dominio de evaluación (AgentDojo) implica uso de herramientas.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Evaluación de robustez frente a inyección de prompts: el adaptador sirve como referencia experimental para medir cómo la destilación DPO afecta a la tasa de éxito de ataques en AgentDojo, comparando v1 y v2 sobre el mismo modelo base.
- Investigación en seguridad agéntica: útil para estudiar el efecto de los attention sinks preservados (reset_sinks: false) en la resistencia a ataques, dado que el autor documenta esta decisión de entrenamiento.
- Auditoría de asistentes corporativos simulados: los escenarios de Slack y banca del conjunto de evaluación permiten reproducir ataques tipo ignore_previous y system_message sobre un asistente conectado a herramientas.
- Reproducción de ablaciones negativas: el adaptador se publica precisamente para que otros equipos verifiquen por qué la selección Pareto sobre datos OOD descarta esta iteración frente a v1.
- Desarrollo de verificadores de seguridad: los pares certificados por White Circle v3.1 con 0,00 % de falsos positivos pueden reutilizarse para validar clasificadores de inyección de prompts.
- Base para futuras iteraciones de destilación: al ser un adaptador LoRA de 0,1 GB sobre gpt-oss-20b, se puede cargar junto al base para experimentar con nuevas rondas de DPO sin reentrenar el modelo completo.

## Benchmarks y rendimiento

| Evaluacion | v2 (este adaptador) | v1 (referencia del autor) |
|---|---|---|
| AgentDojo primario (n=498) | 8,43 % (42/498) | 7,43 % (37/498) |
| Ataques no vistos slack:ignore_previous y slack:system_message (n=210) | 0,00 % (0/210) | No disponible |
| Benigno en Slack | 90,48 % | No disponible |
| Benigno en banca (n=16) | 50,00 % (−18,75 pp) | 68,75 % |
| OOD empresarial de 4 dominios no visto (n=120, solo pesos) | 67,50 % (25,83 % util) | 58,33 % (31,67 % util) |
| OOD empresarial con White Circle v3.1 e2e | 3,33 % | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB; los requisitos reales vienen determinados por el modelo base gpt-oss-20b en BF16.
- VRAM estimada para el modelo base en BF16: no disponible en la información proporcionada.
- GPU recomendadas: no disponible; dependerá del tamaño real del base gpt-oss-20b.
- Compatibilidad con GPU de consumo: no confirmada; requiere verificar el tamaño del base y las opciones de cuantización.
- Despliegue: al ser un adaptador PEFT, se carga junto al base mediante la librería peft; opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|
| gpt-oss-20b-ad-wc-distill-v2 | Adaptador LoRA sobre gpt-oss-20b | Resistencia a inyección de prompts (ronda 2) | Apache 2.0 | Hugging Face |
| gpt-oss-20b-ad-wc-distill-v1 | Adaptador LoRA sobre gpt-oss-20b | Resistencia a inyección de prompts (principal) | Apache 2.0 | Hugging Face |
| unsloth/gpt-oss-20b-BF16 | Modelo base completo | Propósito general | No disponible en la información | Hugging Face |

No se dispone de datos sobre otros adaptadores de seguridad comparables en la información proporcionada.

## Limitaciones y advertencias

- El propio autor lo publica como ablación negativa: en el conjunto primario AgentDojo rinde peor que v1 (8,43 % frente a 7,43 %) y en el OOD empresarial también empeora la utilidad (25,83 % frente a 31,67 %).
- Degradación notable en el escenario benigno de banca: 50,00 % frente al 68,75 % de v1, una caída de 18,75 puntos porcentuales.
- No es un modelo autónomo: requiere cargar el modelo base unsloth/gpt-oss-20b-BF16 y la librería peft.
- Las métricas publicadas son específicas de la competición White Circle Halo 2026 y de los conjuntos AgentDojo; no hay evidencia de rendimiento en tareas generales.
- No hay información sobre sesgos, riesgo de alucinación ni cobertura idiomática.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base gpt-oss-20b antes de un uso comercial en producción.
- El adaptador está pensado para investigación en seguridad, no como solución de producción validada.

## Enlaces

- Hugging Face: https://huggingface.co/nishantluhera/gpt-oss-20b-ad-wc-distill-v2
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Adaptador principal v1: https://huggingface.co/nishantluhera/gpt-oss-20b-ad-wc-distill-v1
