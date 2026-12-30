# YuyangZhao/NonCorp-Qwen3.5-4B-CoTrain-Single-Step100

## Resumen

NonCorp-Qwen3.5-4B-CoTrain-Single-Step100 es un checkpoint de ajuste fino (paso 100 del optimizador) del modelo base Qwen3.5-4B, publicado por el autor YuyangZhao bajo licencia Apache 2.0. El modelo está especializado en negociación automatizada: actúa como comprador que negocia sujeto a un límite de presupuesto frente a un vendedor fijo (Qwen3.5-27B) mediante rollouts síncronos.

El entrenamiento combina aprendizaje por refuerzo con GRPO, que compara ocho negociaciones completas por escenario, y un objetivo supervisado que enseña al comprador a predecir el coste del vendedor, su respuesta y su contraoferta. La variante "Single" emplea un único peso de remordimiento ("regret weight") compartido para los objetivos de coste y respuesta. Se trata de un modelo de investigación para barga simulada, no de un asistente generalista.

Con 5.174.964.736 parámetros de pesos según los metadatos del Hub, arquitectura qwen3_5 y modalidad image-text-to-text, este checkpoint es relevante para investigadores que estudien agentes de negociación entrenados con RL y quieran reproducir o extender el experimento NonCorp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer, modalidad image-text-to-text; detalles internos no disponibles) |
| Parametros totales | 5.174.964.736 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo incluye safetensors de precisión completa) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 10.4 GB) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen3.5-4B (revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`) y aplica un ajuste fino con dos objetivos combinados. Por un lado, GRPO (Group Relative Policy Optimization) evalúa ocho negociaciones completas por escenario de forma síncrona contra un vendedor fijo, Qwen3.5-27B, para optimizar las jugadas del comprador bajo restricción presupuestaria. Por otro, un objetivo supervisado entrena al modelo para predecir el coste del vendedor, su respuesta y su contraoferta.

La variante "Single" utiliza un único peso de remordimiento compartido entre los objetivos de coste del vendedor y de respuesta. Este release corresponde al paso 100 del optimizador e incluye pesos, tokenizador, plantilla de chat y ficheros de configuración; el estado del optimizador y los logs de entrenamiento quedan excluidos.

## Capacidades

- Negociación de compra bajo límite de presupuesto frente a un vendedor fijo, mediante plantilla de prompt de NonCorp y formato de acción JSON.
- Predicción de variables del vendedor: coste, respuesta y contraoferta (objetivo supervisado de entrenamiento).
- Razonamiento multi-turno dentro de una negociación simulada, con rollouts síncronos.
- Entrada multimodal image-text-to-text según los tags del Hub (alcance real tras el ajuste no documentado).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo extra de razonamiento (etiquetas think): la model card recomienda desactivarlo en evaluación ("disable extra thinking").
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en negociación con RL: el modelo sirve como comprador entrenado para reproducir el experimento NonCorp y medir la curva de aprendizaje en el paso 100 del optimizador.
- Evaluación comparativa de agentes de regateo: permite comparar políticas GRPO frente a políticas supervisadas usando el formato JSON y los scripts de evaluación con `--forecast` activado.
- Simulación de escenarios de compra con restricción presupuestaria: útil para estudiar cómo un agente negocia cuando hay un techo de gasto fijo frente a un vendedor de 27B.
- Análisis de predicción del vendedor: su objetivo supervisado de predecir coste, respuesta y contraoferta permite investigar modelado de oponentes en juegos de información imperfecta.
- Generación de datos de negociación sintéticos: puede usarse como oponente generador para construir datasets de diálogos de regateo etiquetados con acciones JSON.
- Estudio de la técnica "single regret weight": sirve como punto de referencia frente a variantes de NonCorp con pesos separados para evaluar el impacto en la calidad de la negociación.
- Docencia en sistemas multiagente: ejemplo reproducible de entrenamiento con GRPO y objetivo auxiliar supervisado contra un oponente fijo de mayor tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: unos 10-11 GB (5,17B parámetros × 2 bytes + overhead de activaciones y KV cache). Con cuantización de 8 bits, aproximadamente 5-6 GB; en 4 bits, alrededor de 3 GB (estimaciones no verificadas, no proceden de la model card).
- GPU recomendadas: A100 40 GB, H100, L40S o cualquier GPU profesional con 16 GB o más para BF16.
- Cabe en GPU de consumo: sí, en tarjetas con 12-16 GB o más (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) en BF16 con margen; en 4 bits cabría en GPUs de 6-8 GB.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles del Hub; vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible (requeriría conversión a GGUF para llama.cpp).
- Latencia y throughput: no disponibles. Nota: la evaluación NonCorp requiere `--forecast` activado y desactivar el thinking extra, lo que implica rollouts completos de varios turnos en cada negociación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NonCorp-Qwen3.5-4B-CoTrain-Single-Step100 | 5,17B | no disponible | no disponible | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.5-4B (base) | no disponible en la información | no disponible | no disponible | no disponible | Hugging Face (referenciado) |
| Otros checkpoints NonCorp | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay benchmarks ni modelos comparables adicionales documentados en la información proporcionada; la comparación con el base Qwen3.5-4B y con otras variantes NonCorp queda limitada a los enlaces de la model card.

## Limitaciones y advertencias

- Modelo de investigación: diseñado exclusivamente para investigación en regateo simulado, no para producción ni atención al cliente real sin validación adicional.
- Requiere un protocolo específico: prompt NonCorp, formato de acción JSON y `--forecast` en evaluación; fuera de ese marco su comportamiento generalista no está garantizado.
- Checkpoint intermedio (paso 100): no es el modelo final del entrenamiento; su política puede estar suboptimizada respecto a checkpoints posteriores.
- Entrenado contra un vendedor fijo (Qwen3.5-27B): puede sobreajustarse a ese oponente y degradar su negociación frente a otros vendedores.
- Riesgo de alucinación en predicciones de coste y contraoferta del vendedor: son predicciones supervisadas, no hechos verificables.
- Idiomas y contexto: no documentados; no se recomienda asumir cobertura multilingüe.
- Sesgos: no documentados por el autor.
- Licencia Apache 2.0 permisiva para uso comercial, pero la ausencia de evaluaciones y su naturaleza experimental desaconsejan tal uso sin auditoría propia.
- Cero descargas y cero likes en el Hub: modelo sin validación externa por la comunidad.
- El repo (10,4 GB) solo contiene pesos de precisión completa; no hay versiones cuantizadas publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YuyangZhao/NonCorp-Qwen3.5-4B-CoTrain-Single-Step100
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Repositorio de evaluación NonCorp: no disponible en la información proporcionada
