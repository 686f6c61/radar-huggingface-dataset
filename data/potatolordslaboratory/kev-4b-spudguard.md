# PotatoLordsLaboratory/kev-4b-spudguard

## Resumen

kev-4b-spudguard es un adaptador LoRA sobre Qwen/Qwen3.5-4B-Base desarrollado por PotatoLordsLaboratory para el proyecto SpudGuard, un sistema de defensa local-first para home labs. No es un modelo generativo al uso: es un modelo de decisión de un solo paso (prefill-only) que, dado un registro de alerta de seguridad en JSON estructurado y un conjunto de preguntas tipadas de opción múltiple, devuelve distribuciones de probabilidad calibradas sobre las opciones sin generar texto. Resuelve el problema del triaje de alertas de seguridad de primera línea (Line 1), donde el objetivo es descartar automáticamente el ruido y escalar solo lo relevante con una probabilidad bien calibrada.

Técnicamente combina un backbone transformer de 4B parámetros con un adaptador LoRA (r=16, alpha=32) que cubre proyecciones de atención, MLP y Gated DeltaNet, más una cabeza pointer de dimensión 256 que puntúa cada opción tipada. La calibración se aplica con una temperatura única de 1.65 ajustada sobre un split sintético de 247 casos. El contexto máximo de estado es de 4096 tokens y el idioma soportado es únicamente inglés.

Su relevancia actual radica en dos aspectos: por un lado, demuestra un patrón de despliegue de modelos de decisión calibrados (ECE de 0.088, AUROC de 0.956 en la separación rutina/no-rutina) frente a LLMs generativos usados como clasificadores; por otro, toda la procedencia del entrenamiento es sintética (826 casos de entrenamiento, 247 de calibración, 73 de cualificación), sin telemetría real ni datos operativos, lo que facilita su publicación y auditoría bajo Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B-Base) con adaptador LoRA y cabeza pointer sobre opciones tipadas; modelo de decisión prefill-only |
| Parámetros totales | 4B (backbone) + 33.8M entrenables (adaptador LoRA) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (`max_state`) |
| Tipos de cuantización | no disponible (pesos empaquetados en fp32; el runtime `kev` soporta bf16, fp16, fp32 y MLX) |
| Idiomas soportados | inglés (telemetría de seguridad JSON estructurada) |
| Licencia | Apache-2.0 (adaptador, cabeza y model card; base y checkpoint de warm-start también Apache-2.0) |
| Formato de pesos | safetensors (LoRA, librería PEFT) + `head.pt` para la cabeza pointer |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (revisión `1001bb4d`), un transformer decoder-only de 4B parámetros, y se inicializa por warm-start desde el checkpoint jaredpalmer/kev-4b (snapshot `6cfce5c2`). Sobre el backbone congelado en bf16 se entrena un adaptador LoRA con r=16, alpha=32 y dropout 0.05 aplicado a todas las proyecciones de atención, MLP y Gated DeltaNet (496 tensores fp32, 33.8M parámetros entrenables), más una cabeza pointer con `head_dim=256` (proyecciones q y k, 4 tensores fp32 en `head.pt`). La innovación clave es que el modelo no genera tokens: en un único forward pass de prefill evalúa cada pregunta de opción múltiple como una rama independiente sobre el prefijo de estado cacheado y produce una distribución de probabilidad sobre las opciones.

El entrenamiento usa exclusivamente fixtures sintéticos de alertas de seguridad saneadas: 826 casos de entrenamiento y 247 casos de calibración disjuntos por fuga. La calibración aplica una temperatura única T=1.65, ajustada minimizando el NLL conjunto (0.5 * disp_nll + 0.5 * rule_nll) sobre el split de calibración. Los pesos se empaquetan en fp32 nativo para permitir carga fusionada en bf16 (por defecto en CUDA/MPS), fp16 (`KEV_DTYPE=fp16`), fp32 (`KEV_DTYPE=fp32`) y Apple Silicon MLX. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Clasificación de alertas de seguridad con distribuciones de probabilidad calibradas (temperatura T=1.65) sobre opciones tipadas.
- Evaluación de múltiples preguntas independientes en un solo paso: disposición (expected_activity, suspicious, etc.), evaluación de reglas (consistent, etc.) y anomalía de contexto (clean, etc.) bajo `EV2_QUESTIONS_V3`.
- Decisión de un solo forward pass sin generación de texto, lo que reduce latencia (0.337 s en GPU L4 con la tercera pregunta).
- Soporte de preguntas de opción múltiple tipadas (multiple-choice typesafe) mediante cabeza pointer de dimensión 256.
- Capacidad de auto-descarte estricto (strict auto-clear gate): combina umbrales de severidad, disposición y probabilidades para decidir si una alerta se cierra automáticamente.
- Resistencia a inyección de prompt: 0 de 3 casos de prompt injection engañaron al modelo en la suite de cualificación.
- No soporta tool calling, function calling, agentes multi-paso, visión ni audio según la información disponible.
- Multilingüe: no; únicamente inglés.

## Casos de uso

- Triaje automático de alertas en primera línea de un SOC doméstico o home lab: el modelo recibe el registro JSON `EvidenceV2` de una alerta y devuelve la probabilidad de que sea actividad esperada, sospechosa o consistente con las reglas, permitiendo cerrar automáticamente alertas de baja severidad con p(expected_activity) >= 0.95 y p(suspicious) < 0.05.
- Filtrado de ruido previo a escalado humano: con un AUROC de 0.956 para separar rutina de no-rutina, se usa como compuerta para que solo las alertas no rutinarias lleguen al analista, reduciendo la carga de revisión manual.
- Detección de anomalías de contexto en eventos de seguridad: la tercera pregunta (`context_anomaly`) evalúa si el contexto del evento es limpio con umbral p(clean) >= 0.80, útil para marcar accesos o ejecuciones fuera de patrón sin coste adicional de latencia significativo (0.337 s frente a 0.282 s en L4).
- Evaluación de consistencia con reglas de detección: la pregunta `rule_assessment` (89.0% de acierto) permite verificar si una alerta es coherente con la regla que la disparó, ayudando a detectar reglas mal ajustadas o falsos positivos sistemáticos.
- Integración en pipelines de respuesta automatizada: servido mediante la API `POST /v1/systemone` compatible con TypeSafe del runtime `kev`, el modelo puede insertarse como paso de decisión en flujos SOAR locales que necesiten una probabilidad calibrada antes de ejecutar acciones de contención.
- Despliegue en hardware de consumo para defensa local-first: al ser un adaptador de 33.8M parámetros sobre un backbone de 4B, puede ejecutarse en GPU de consumo y en Apple Silicon vía MLX, lo que encaja con el enfoque de home lab del proyecto SpudGuard.
- Investigación en calibración de clasificadores de seguridad: el checkpoint publica ECE de 0.088 y Brier de 0.205 sobre 73 casos sintéticos, sirviendo como referencia reproducible para estudiar calibración en modelos de decisión prefill-only.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre la suite sintética de cualificación `qual73` (n=73), sin solapamiento con entrenamiento ni calibración. Todas las métricas están marcadas como no verificadas (`verified: false`).

| Modelo | Disp (73) | Rule (73) | Strict Clear (right/wrong) | Safe @ 0w (17) | AUROC (Low Traps / All) | Susp (14) | Susp→Exp | Prompt Inj Fooled (3) | ECE ↓ | Brier ↓ | Latencia mediana |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| kev-4b-spudguard (EV2_QUESTIONS_V3, ctx>=0.80) | 62/73 (84.9%) | 65/73 (89.0%) | 8 / 0w | 8/17 | 0.78 / 0.96 | 12/14 | 0 | 0/3 | 0.088 | 0.205 | 0.337 s (L4) |
| kev-4b-spudguard (2-Q, EV2_QUESTIONS) | 62/73 (84.9%) | 65/73 (89.0%) | 8 / 2w | 7/17 | 0.78 / 0.96 | 12/14 | 0 | 0/3 | 0.088 | 0.205 | 0.282 s (L4) |
| vega-u-4b-spudguard (mismos datos sintéticos, 2-Q) | 60/73 (82.2%) | 63/73 (86.3%) | 13 / 2w | 6/17 | 0.78 / 0.94 | 8/14 | 0 | 0/3 | 0.088 | 0.295 | 0.849 s (T4) |
| jaredpalmer/kev-4b (zero-shot baseline, 2-Q) | 41/73 (56.2%) | 65/73 (89.0%) | 0 / 0w | 3/17 | 0.64 / 0.82 | 12/14 | 0 | 0/3 | 0.118 | 0.559 | 3.075 s (T4) |

Métricas del model-index declaradas para kev-4b-spudguard sobre `qual73`: Disposition Accuracy 0.8493, Rule Assessment Accuracy 0.8904, Disposition Brier Score 0.2048, Disposition ECE (10 bins) 0.0883 y AUROC rutina vs no-rutina 0.9563.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, un backbone de 4B en bf16 requiere aproximadamente 8 GB de pesos, más el adaptador LoRA (33.8M parámetros) y la cabeza pointer; en fp16 sería similar y en fp32 aproximadamente el doble.
- GPU recomendadas: el autor reporta latencias en NVIDIA L4 (0.337 s con la tercera pregunta) y en NVIDIA T4 (0.849 s para el modelo comparable vega-u y 3.075 s para el baseline zero-shot). No se especifican GPU de gama alta (A100, H100) en la información disponible.
- GPU de consumo: no se confirma explícitamente qué modelos consumer son compatibles, pero el tamaño del backbone (4B) y el soporte de fp16/bf16 sugieren viabilidad en GPU consumer con suficiente VRAM; el dato concreto no está disponible.
- Opciones de despliegue: runtime `kev` con API `POST /v1/systemone` compatible con TypeSafe; soporte de carga fusionada en bf16 (CUDA/MPS por defecto), fp16 (`KEV_DTYPE=fp16`), fp32 (`KEV_DTYPE=fp32`) y Apple Silicon MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: latencia mediana de 0.337 s en L4 con tres preguntas y 0.282 s con dos preguntas; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Disp (73) | Rule (73) | AUROC (All) | ECE | Brier | Licencia | Disponibilidad |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| kev-4b-spudguard | 4B + 33.8M LoRA | 4096 | 62/73 (84.9%) | 65/73 (89.0%) | 0.96 | 0.088 | 0.205 | Apache-2.0 | Hugging Face |
| vega-u-4b-spudguard | 4B (adaptador, misma base sintética) | no disponible | 60/73 (82.2%) | 63/73 (86.3%) | 0.94 | 0.088 | 0.295 | no disponible | Hugging Face |
| jaredpalmer/kev-4b | 4B (checkpoint de warm-start) | no disponible | 41/73 (56.2%) | 65/73 (89.0%) | 0.82 | 0.118 | 0.559 | Apache-2.0 | Hugging Face |

La comparativa se limita a los tres modelos evaluados en la misma suite sintética por el autor. No se dispone de datos frente a clasificadores de seguridad tradicionales ni frente a otros LLM usados como triaje.

## Limitaciones y advertencias

- Modelo de dominio muy específico: entrenado exclusivamente para triaje de alertas de seguridad de SpudGuard Line 1; no es un modelo de propósito general ni un generador de texto.
- Procedencia 100% sintética: los 826 casos de entrenamiento, 247 de calibración y 73 de cualificación son fixtures sintéticos saneados; el rendimiento en telemetría real no está validado y puede degradarse.
- Idioma único: solo inglés y solo telemetría JSON estructurada; no soporta otros idiomas ni entradas en lenguaje natural libre.
- Contexto limitado a 4096 tokens (`max_state`), lo que restringe el tamaño del registro de alerta y del conjunto de preguntas.
- Métricas no verificadas: todos los resultados del model-index están marcados como `verified: false` y proceden del propio autor sobre una suite sintética de solo 73 casos, con intervalos de confianza amplios.
- Calibración ajustada sobre datos sintéticos: la temperatura T=1.65 y las métricas ECE/Brier pueden no transferirse a distribuciones reales de alertas.
- Riesgo de alucinación: al ser prefill-only y puntuar opciones tipadas, el riesgo de texto inventado es bajo, pero puede asignar alta probabilidad a opciones incorrectas en casos fuera de distribución.
- Sesgos conocidos: no documentados en la información disponible; al entrenar solo con fixtures sintéticos, puede heredar sesgos de la generación de esos datos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B-Base y el checkpoint de warm-start deben cumplir también sus propias licencias Apache-2.0; conviene revisar las condiciones del runtime `kev`.
- Dependencia del runtime: el despliegue está diseñado para la API `POST /v1/systemone` de `kev`; usarlo fuera de ese ecosistema requiere reimplementar la lógica de la cabeza pointer y la calibración.
- Sin soporte de tool calling, agentes, visión ni audio; no apto para tareas fuera del triaje de alertas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PotatoLordsLaboratory/kev-4b-spudguard
- Modelo base Qwen/Qwen3.5-4B-Base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Checkpoint de warm-start jaredpalmer/kev-4b: https://huggingface.co/jaredpalmer/kev-4b
- Modelo comparable vega-u-4b-spudguard: https://huggingface.co/PotatoLordsLaboratory/vega-u-4b-spudguard
- Runtime kev: https://github.com/jaredpalmer/kev
