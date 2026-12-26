# Thox-ai/thox-gem-e4b-agent-facts-lora

## Resumen

`thox-gem-e4b-agent-facts-lora` es un adaptador PEFT LoRA desarrollado por Thox-ai sobre el modelo base `google/gemma-4-E4B-it`. Se trata de un ajuste fino supervisado (SFT) orientado a inyectar "hechos de agente" (agent facts) en el modelo base, es decir, conocimiento específico sobre productos y datos corporativos de THOX.ai. El adaptador tiene rango r=16 con alpha=32 y ocupa aproximadamente 0,6 GB en el repositorio.

El modelo es relevante como ejemplo de adaptación ligera de un LLM mediante LoRA para casos de uso empresariales concretos, pero su estado declarado es "not-for-release" (no apto para publicación) porque no supera las puertas de factuality de la propia compañía. Las evaluaciones internas miden una puntuación media de 1,391 sobre 3,0 en el conjunto de producto y 0,769 sobre 3,0 en el conjunto de compañía, ambas por debajo del umbral y marcadas como FAIL.

La ficha resulta útil para desarrolladores e investigadores que evalúan adaptadores LoRA sobre modelos Gemma y quieren entender cómo se estructuran las puertas de evaluación de factuality y qué rendimiento real ofrecen este tipo de ajustes antes de llevarlos a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Gemma-4-E4B-it |
| Parametros totales | No disponible (adaptador LoRA r=16, alpha=32; repo ~0,6 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Gemma |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica mediante PEFT (LoRA) sobre el modelo base `google/gemma-4-E4B-it`, con rango r=16 y alpha=32. No se trata de un modelo entrenado desde cero, sino de un ajuste fino supervisado (SFT) sobre el modelo base para inyectar hechos de agente específicos de THOX.ai. Los pesos se distribuyen en formato safetensors con el formato estándar de adaptadores LoRA de PEFT, lo que permite cargarlo junto al modelo base sin duplicar los pesos completos.

No se proporcionan datos sobre el volumen del conjunto de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Tampoco se describen innovaciones técnicas adicionales como decodificación especulativa o atención lineal. La información disponible se limita a la configuración del adaptador (r=16, α=32) y a los resultados de las puertas de factuality.

## Capacidades

- Generación de texto en inglés sobre el modelo base Gemma-4-E4B-it.
- Ajuste específico para "agent facts" (hechos de agente) de THOX.ai, orientado a conversaciones con conocimiento corporativo.
- Pipeline declarado: `text-generation` y naturaleza conversacional.
- Capacidades del modelo base (razonamiento, código, matemáticas, tool calling, etc.) no están documentadas en la información disponible para este adaptador.
- No se declara soporte multilingüe: solo inglés.

## Casos de uso

- Evaluación interna de factuality en productos THOX.ai: el adaptador se ha usado para medir la fiabilidad de respuestas sobre hechos de producto mediante las puertas `thox_factuality_gate.json` y `thox_gate_company.json`, con 12 y 13 prompts respectivamente.
- Experimentación con LoRA sobre Gemma-4-E4B-it: sirve como referencia para investigadores que quieran replicar un flujo de SFT ligero (r=16, α=32) sobre el modelo base y comparar resultados.
- Investigación sobre puertas de evaluación de factuality: los archivos de gate incluyen respuestas por prompt y puntuaciones, lo que permite estudiar cómo se construyen umbrales de calidad antes de liberar un adaptador.
- Prototipado de asistentes conversacionales en inglés: al cargarse con PEFT sobre el modelo base, puede usarse en pruebas de conversación multi-turno, aunque su estado "not-for-release" desaconseja su uso en producción.
- Análisis de fallos de grounding: las puntuaciones bajas (1,391 y 0,769 sobre 3,0) convierten al adaptador en un caso de estudio sobre cómo falla la inyección de conocimiento mediante LoRA cuando el conjunto de entrenamiento no cubre suficiente información.
- Comparación de estrategias de adaptación: puede contrastarse frente a otros adaptadores LoRA sobre el mismo base model para medir el impacto del rango, el dataset y el método de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card incluye resultados de puertas internas de factuality:

| Gate file | Suite | Prompts | Mean score | Threshold | Prompts con respuesta fabricada | Veredicto |
|---|---|---:|---:|---:|---:|---|
| `thox_factuality_gate.json` | product | 12 | 1.391 | 3.0 | 0 | FAIL |
| `thox_gate_company.json` | company | 13 | 0.769 | 3.0 | 0 | FAIL |

No se dispone de comparación numérica con otros adaptadores o modelos similares.

## Requisitos de hardware

- No se proporcionan requisitos de VRAM específicos para el adaptador. Al cargar sobre el modelo base, el consumo depende principalmente del tamaño de Gemma-4-E4B-it, no del adaptador (que ocupa ~0,6 GB en disco).
- GPU recomendadas: no disponibles en la información proporcionada.
- Aptitud para GPU consumer: no disponible.
- Opciones de despliegue: carga mediante `transformers` + `peft` (según el snippet de la model card). Otras opciones (vLLM, llama.cpp, Ollama, TGI) no están documentadas para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Adaptador / modelo | Base | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Thox-ai/thox-gem-e4b-agent-facts-lora` | `google/gemma-4-E4B-it` | LoRA r=16, α=32 | No disponible | Gates internas FAIL (1,391 y 0,769 sobre 3,0) | Gemma | Público en HF, estado "not-for-release" |
| Otros adaptadores LoRA sobre Gemma-4-E4B-it | `google/gemma-4-E4B-it` | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |
| Modelo base `google/gemma-4-E4B-it` | — | No disponible | No disponible | No disponible | Gemma | Público en HF |

No se dispone de datos de comparación cuantitativa con adaptadores alternativos.

## Limitaciones y advertencias

- Estado "not-for-release": la propia model card indica "fails the THOX company-facts gate; do not publish/promote". No debe usarse en producción ni promocionarse.
- Rendimiento insuficiente: ambas puertas de factuality (product y company) superan el umbral de fallos, con puntuaciones medias muy por debajo del umbral 3,0.
- Idioma: solo inglés; no se declara soporte para castellano ni otros idiomas.
- Sesgos: no documentados, pero heredados del modelo base Gemma-4-E4B-it.
- Riesgo de alucinación: aunque no se registraron respuestas fabricadas en las puertas (0 prompts con respuesta fabricada), las puntuaciones medias bajas indican que el adaptador no logra integrar correctamente los hechos de agente.
- Licencia Gemma: sujeta a los términos de la licencia Gemma; conviene revisar restricciones de uso comercial del modelo base antes de cualquier uso derivado.
- Alcance limitado: el adaptador está ajustado a hechos concretos de THOX.ai; no se espera que mejore capacidades generales del modelo base.
- La nota de visibilidad indica que el repositorio es público a pesar de que la documentación lo describía como interno; las limitaciones de uso y la licencia siguen aplicando.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Thox-ai/thox-gem-e4b-agent-facts-lora
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Documentación THOX: https://docs.thox.ai
