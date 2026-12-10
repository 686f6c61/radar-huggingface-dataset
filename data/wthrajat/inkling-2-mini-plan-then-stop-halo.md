# wthrajat/Inkling-2-Mini-plan-then-stop-Halo

## Resumen

Inkling-2-Mini-plan-then-stop-Halo es un ajuste fino por preferencias (DPO) del modelo multimodal Inkling-2-Mini, desarrollado por Thinking Machines y post-entrenado por wthrajat para la White Circle Halo Competition. El objetivo es corregir un fallo concreto de tool calling: el modelo base razona que debe invocar una herramienta, escribe una frase introductoria y termina el turno sin ejecutar la llamada, dejando al usuario sin nada que responder.

El ajuste se aplica mediante un LoRA de rango 32 sobre las proyecciones de atención del text tower, fusionado en los pesos finales. El resto de tensores, incluidos los bancos de expertos cuantizados, son idénticos byte a byte a la release original, por lo que el modelo se sirve exactamente igual que el base. Con 26.388.646.440 parámetros y un pipeline image-text-to-text, hereda la arquitectura MoE multimodal del modelo original.

La relevancia es práctica: corrige un fallo de agente que rompe flujos de conversación con herramientas de clarificación, reduciendo la tasa de "plan-then-stop" un 93% en chats retenidos sin degradar benchmarks generales (BFCL, IFEval, GSM8K, MMLU). Es un caso de estudio de post-entrenamiento quirúrgico con DPO sobre un fallo único y medible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE) en el text tower, según el modelo base Inkling-2-Mini |
| Parametros totales | 26.388.646.440 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el modelo base no la declara en la informacion proporcionada) |
| Tipos de cuantizacion | Pesos del base con bancos de expertos cuantizados en 8-bit (modelopt); el adaptador se entrena y fusiona en precision completa sobre atención |
| Idiomas soportados | no disponibles oficialmente; el set de evaluacion es mayoritariamente ingles (236 de 270 chats) con chino, espanol, hindi, aleman y japones |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Inkling-2-Mini, un transformer multimodal con pipeline image-text-to-text y arquitectura MoE en el text tower. El ajuste se realiza con DPO (Direct Preference Optimization) implementado en el framework Halo, con LoRA de rango 32 y alpha 32 aplicado únicamente a las proyecciones de atención del text tower (`q_proj`, `k_proj`, `v_proj`, `relative_position_bias`, `o_proj`), manteniendo congelados los expertos. El adaptador se fusiona posteriormente en los pesos de atención, de modo que el checkpoint servido es equivalente al base salvo en esas matrices.

Los datos de entrenamiento son 200 pares pre-tokenizados que difieren en un único token de decisión, publicados en el dataset `wthrajat/inkling-2-mini-plan-then-stop-dpo-pairs`. La configuración usa beta 0.5, learning rate 1e-4 con decaimiento lineal, 25 pasos de 8 pares (una época), AdamW con betas 0.9 y 0.95, semilla 0, sobre una H200 en Modal. El checkpoint se selecciona en un split de desarrollo separado antes de ejecutar la evaluacion: el menor ratio de plan-then-stop con sobre-llamada no más de 10 puntos por encima del base, que resultó ser el último paso (25).

## Capacidades

- Generacion de texto y razonamiento multi-turno con modo de pensamiento (thinking effort configurable, 0.9 en las evaluaciones).
- Tool calling y function calling con parsers dedicados en vLLM (`--tool-call-parser inkling`).
- Flujos de agente multi-paso con herramientas de clarificacion (`ask_user` y similares), ahora ejecutando la llamada en lugar de detenerse tras el preambulo.
- Procesamiento de imagen y texto (pipeline image-text-to-text heredado del base).
- Capacidades multilingues parciales: el ajuste se evaluo en ingles, chino, espanol, hindi, aleman y japones, aunque el set es mayoritariamente ingles.
- Razonamiento matematico (GSM8K) e instrucciones estrictas (IFEval) preservados tras el ajuste.

## Casos de uso

- Atencion al cliente con herramientas de clarificacion: el modelo invoca `ask_user` cuando necesita mas datos en lugar de terminar el turno con una pregunta sin llamada, lo que evita conversaciones bloqueadas en produccion.
- Agentes de soporte tecnico multi-turno: al garantizar que las llamadas a herramientas se ejecutan tras el razonamiento, se reducen los bucles muertos en orquestadores tipo ReAct.
- Pipelines de CI/CD con function calling: la mejora en BFCL (99.4% de llamadas validas en tareas agenticas frente a 98.5% del base) lo hace apto para automatizacion de tareas con herramientas externas.
- Asistentes con vision: el pipeline image-text-to-text permite procesar capturas o documentos junto a texto en flujos de atencion al cliente o extraccion de datos.
- Evaluacion de tecnicas de post-entrenamiento: sirve como referencia reproducible de DPO con LoRA sobre un fallo unico y medible, con dataset y codigo publicados.
- Despliegue en vLLM como sustituto drop-in del base: al ser byte-identico salvo atención, se puede servir con la misma configuracion (`vllm serve ... --reasoning-parser inkling --tool-call-parser inkling`) sin cambios de infraestructura.

## Benchmarks y rendimiento

Evaluacion sobre 270 chats retenidos, 8 respuestas por chat a temperatura 1.0 y thinking effort 0.9, 3 semillas por modelo, muestreado con vLLM y etiquetado con regla determinista (`label_v2`):

| Metrica | Base | Este modelo | Diferencia |
|---|---|---|---|
| Plan-then-stop en 150 chats de clarificacion | 11.9% | 0.8% | -11.2 puntos [-13.4, -9.0] |
| Igual, sin 12 chats parecidos a peticion de entrenamiento | 12.7% | 0.9% | -11.8 [-14.3, -9.5] |
| Chats con algun plan-then-stop | 92 de 150 | 22 de 150 | no disponible |
| Sobre-llamada en pregunta directa (60 chats) | 9.5% | 9.7% | +0.2 [-0.1, +0.6] |
| Plan-then-stop sin herramienta declarada (30 chats) | 0.0% | 0.0% | 0.0 |
| Llamadas validas en tareas agenticas (30 tareas) | 98.5% | 99.4% | +1.0 [0.0, +2.4] |
| Respuestas cortadas en el limite de 2.000 tokens | 0.9% | 0.7% | no disponible |
| Tokens por respuesta | 396 | 413 | +16 |
| Plan-then-stop en 109 chats nuevos escritos para esta comprobacion | 8.1% | 0.65% | 92% menos frecuente |

Benchmarks generales con decodificacion greedy, thinking effort 0.9 y limite de tokens propio de cada benchmark (4.096 para BFCL, 8.192 para IFEval y GSM8K):

| Benchmark | Items | Base | Entrenado | Diferencia |
|---|---|---|---|---|
| BFCL irrelevance y live irrelevance (menor es mejor) | 1.124 | 23.2% | 24.0% | +0.8 puntos [-0.5, +2.1] |
| BFCL, cinco categorias | 1.924 | 82.6% | 82.2% | -0.4 [-1.4, +0.6] |
| IFEval, prompt-level strict | 541 | 79.5% | 81.7% | +2.2 [-0.8, +5.2] |
| GSM8K, strict match | 1.319 | 91.4% | 92.1% | +0.8 [-0.0, +1.5] |
| MMLU, 1.000 preguntas sembradas | 1.000 | 82.2% | 82.8% | +0.6 [-0.9, +2.1] |

A 8.192 tokens, aproximadamente un 15% de las respuestas de IFEval (14% tras el entrenamiento) agotan el limite durante el razonamiento en ambos modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: con 26.388.646.440 parametros y bancos de expertos en 8-bit, el repo ocupa 20.2 GB; en precision completa se necesitan aproximadamente 53 GB solo para pesos, mas KV cache y overhead.
- GPU recomendadas: H200 (usada en el entrenamiento) y A100/H100 para servir el modelo sin cuantizar; el base requiere vLLM 0.35 o superior (nightly en el momento de la publicacion).
- Cabe en GPU consumer: no disponible con certeza; el tamano y la cuantizacion 8-bit de los expertos sugieren que no cabe en GPUs de 24 GB como la RTX 4090 sin cuantizacion adicional.
- Opciones de despliegue: vLLM con `--reasoning-parser inkling --tool-call-parser inkling`; Transformers con PEFT para el adaptador sin fusionar; llama.cpp, Ollama y TGI no estan documentados para este modelo.
- Latencia y throughput: no disponibles; el modelo base comparte la misma configuracion de servicio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Inkling-2-Mini (base) | 26.388.646.440 | no disponible | Apache 2.0 | Punto de partida; fallo plan-then-stop en 11.9% de chats de clarificacion |
| Inkling-2-Mini-plan-then-stop-Halo | 26.388.646.440 | no disponible | Apache 2.0 | Mismo modelo con DPO; fallo reducido a 0.8% |
| Inkling-2-Mini-plan-then-stop-Halo-LoRA | 26.388.646.440 (base + adaptador) | no disponible | Apache 2.0 | Adaptador sin fusionar; vLLM no aplica el LoRA correctamente |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Un modelo y un unico fallo corregido: la evaluacion se centra en plan-then-stop y no cubre otros modos de fallo de tool calling.
- El set de evaluacion es mayoritariamente ingles (236 de 270 chats); el rendimiento en otros idiomas esta menos validado.
- La etiqueta principal es una regla sobre el texto y el razonamiento de la respuesta; en el estudio obtuvo precision 0.86 y recall 0.92 frente a un set gold de 514 respuestas, y 1.00 y 1.00 en un holdout de 80. Las etiquetas gold fueron generadas por modelos evaluadores, no por personas.
- En 22 de los 150 chats de clarificacion al menos una de 24 respuestas sigue deteniendose antes de tiempo.
- Riesgo de sobre-llamada: el modelo invoca herramientas en el 9.7% de preguntas directas (frente a 9.5% del base), ligeramente peor.
- Licencia Apache 2.0 permite uso comercial, pero se heredan los sesgos y riesgos de alucinacion del modelo base.
- vLLM no aplica correctamente el adaptador LoRA sobre la atencion de Inkling-2-Mini (sin cambio en log-probabilidades); debe usarse el modelo fusionado.
- A 8.192 tokens, un 14% de las respuestas de IFEval agotan el limite durante el razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wthrajat/Inkling-2-Mini-plan-then-stop-Halo
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador LoRA sin fusionar: https://huggingface.co/wthrajat/Inkling-2-Mini-plan-then-stop-Halo-LoRA
- Dataset de pares DPO: https://huggingface.co/datasets/wthrajat/inkling-2-mini-plan-then-stop-dpo-pairs
- Framework Halo: https://github.com/whitecircle/halo
- Fork de Halo con la receta: https://github.com/wthrajat/halo
- Writeup: https://huggingface.co/spaces/wthrajat/inkling-2-mini-plan-then-stop
- Paper del estudio: https://www.wthrajat.com/papers/plan-then-stop.pdf
- Codigo del estudio: https://github.com/wthrajat/plan-then-stop
