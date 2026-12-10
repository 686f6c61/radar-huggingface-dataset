# SecondLookResearch/Qwen2.5-32B-graft0-a1-terra3k-r3000-da-e1

## Resumen

Este repositorio contiene un adaptador LoRA para el modelo base Qwen2.5-32B, desarrollado por Second Look Research dentro del proyecto "Teaching Qwen Why", una replicación sobre modelos de pesos abiertos del trabajo de Anthropic "Teaching Claude Why". El adaptador forma parte de una cadena de dos etapas y este es el ultimo eslabon: se sirve sobre el adaptador de instruction-mix y sobre el modelo base previamente parcheado.

El objetivo del proyecto es el alineamiento de modelos mediante datos de consejo dificil generados por GPT-5.6 Terra: 3.000 conversaciones sinteticas orientadas a ensenar al modelo a dar respuestas de calidad en situaciones complejas. El adaptador se entrena con LoRA de rango 64 y alpha 128 sobre todas las capas lineales, con una tasa de aprendizaje de 1e-4 y una epoca sobre ese conjunto de 3.000 conversaciones.

Es relevante para investigadores que trabajen en alineamiento, fine-tuning parametrizado eficiente y replicacion de metodologias de laboratorios cerrados sobre modelos abiertos. No es un modelo autonomo: requiere el modelo base Qwen2.5-32B, el parche de filas del terminador ChatML (`base_row_patch.safetensors`) y el adaptador previo de instruction-mix para funcionar segun lo descrito por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-32B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 32B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-32B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-32B, un transformer decoder-only denso de 32.000 millones de parametros. La configuracion LoRA usa rango 64, alpha 128 y se aplica a todas las capas lineales. El entrenamiento emplea tasa de aprendizaje 1e-4 con schedule coseno y batches efectivos de 8 secuencias empaquetadas, calculando la perdida unicamente sobre los turnos del asistente.

El pipeline completo consta de dos etapas encadenadas: primero un ajuste de instruction-tuning sobre una mezcla de 13.000 instrucciones durante 2 epocas (adaptador `Qwen2.5-32B-instruct-mix`), y despues este adaptador sobre 3.000 conversaciones de "consejo dificil" generadas por GPT-5.6 Terra durante 1 epoca. Antes de la etapa de instruction-mix se repara un "graft": las filas no entrenadas del terminador ChatML del modelo base, parche almacenado en `base_row_patch.safetensors`. Cada adaptador se fusiona en el modelo antes de la siguiente etapa. No se documentan tecnicas adicionales como RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, heredados del modelo base Qwen2.5-32B.
- Respuestas de "consejo dificil": el entrenamiento especifico busca mejorar la calidad y utilidad de las respuestas en situaciones complejas o delicadas.
- Alineamiento orientado a comportamiento: el objetivo del proyecto es estudiar y replicar tecnicas de alineamiento de laboratorios cerrados.
- Capacidades de codigo y matematicas: no documentadas especificamente para este adaptador, pero presentes en el modelo base.
- Tool calling / function calling: no documentado para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion en alineamiento: servir la cadena completa de adaptadores para reproducir los experimentos de las figuras 1, 2 y 13 del post del proyecto y comparar el comportamiento con y sin el adaptador de consejo dificil.
- Evaluacion de misalignment agentico: el script `serve_model.sh` del repositorio de codigo esta orientado a la evaluacion `agentic_misalignment`, por lo que el adaptador sirve para medir comportamiento en escenarios de agente.
- Fine-tuning eficiente como referencia: el adaptador documenta una receta concreta (rango 64, alpha 128, lr 1e-4, batches de 8 secuencias empaquetadas) que puede reutilizarse como punto de partida para ajustes LoRA sobre modelos de 32B.
- Estudio de datos sinteticos: analizar el efecto de 3.000 conversaciones generadas por GPT-5.6 Terra sobre el comportamiento del modelo, aislando la contribucion de esta etapa frente al instruction-mix.
- Reproducibilidad de replicaciones: comparar los resultados de esta replicacion abierta con los del trabajo original de Anthropic sobre modelos cerrados.
- Base para experimentos de encadenamiento de adaptadores: el pipeline de fusion secuencial de LoRA sirve como plantilla para estudiar como se acumulan o interfieren adaptadores entrenados en etapas sucesivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 2,2 GB, pero la inferencia requiere cargar el modelo base Qwen2.5-32B completo.
- VRAM estimada para inferencia en BF16: aproximadamente 64 GB solo para pesos, mas cache KV y overhead; en cuantizacion de 8 bits, en torno a 32-35 GB; en 4 bits, alrededor de 18-22 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 80 GB o H100 para BF16 sin cuantizar; A100 40 GB o L40S 48 GB con cuantizacion; RTX 4090 24 GB solo con cuantizacion agresiva de 4 bits y contexto reducido.
- Despliegue: el autor indica vLLM con el script `serve_model.sh`, que aplica el graft, fusiona los adaptadores en orden y arranca el servidor. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen2.5-32B) | 32B (base) + LoRA | no disponible | apache-2.0 | safetensors (PEFT) | Requiere cadena de adaptadores y graft |
| Qwen/Qwen2.5-32B (base) | 32B | no disponible | apache-2.0 | safetensors, GGUF | Modelo base sin ajuste de alineamiento especifico |
| Qwen/Qwen2.5-32B-Instruct | 32B | no disponible | apache-2.0 | safetensors, GGUF | Variante instruct oficial de Qwen, lista para uso directo |
| Adaptador `Qwen2.5-32B-instruct-mix` | 32B (base) + LoRA | no disponible | apache-2.0 | safetensors (PEFT) | Etapa previa de la misma cadena, sin el consejo dificil |

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo base Qwen2.5-32B, el parche `base_row_patch.safetensors` y el adaptador previo de instruction-mix, el adaptador no reproduce el comportamiento descrito.
- El autor advierte que debe servirse en el orden de la cadena; saltarse etapas o invertir el orden invalida los resultados.
- Los datos de entrenamiento de la etapa final son sinteticos, generados por GPT-5.6 Terra; pueden heredar sesgos y patrones estilisticos del generador.
- Riesgo de alucinacion: no evaluado ni documentado en la informacion disponible.
- Idiomas soportados: no disponibles; el comportamiento multilingue no esta verificado para este adaptador.
- Uso comercial: la licencia apache-2.0 lo permite, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento por separado.
- Proyecto de investigacion con 16 descargas y 0 likes: no hay evidencia de validacion en produccion ni de evaluaciones independientes.
- El nombre del repositorio y el titulo de la model card no coinciden exactamente, lo que puede generar confusion al referenciarlo.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/SecondLookResearch/Qwen2.5-32B-graft0-a1-terra3k-r3000-da-e1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B
- Adaptador previo (instruction-mix): https://huggingface.co/SecondLookResearch/Qwen2.5-32B-instruct-mix
- Dataset del proyecto: https://huggingface.co/datasets/SecondLookResearch/teaching-qwen-why-data
- Codigo de la replicacion: https://github.com/uchicago-xlab/TeachingClaudeWhyReplication
