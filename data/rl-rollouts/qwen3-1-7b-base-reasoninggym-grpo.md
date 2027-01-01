# rl-rollouts/Qwen3-1.7B-Base-ReasoningGym-GRPO

## Resumen

Qwen3-1.7B-Base-ReasoningGym-GRPO es un checkpoint final de politica (paso 1000) resultante de un entrenamiento de aprendizaje por refuerzo online con el algoritmo GRPO sobre el modelo base Qwen/Qwen3-1.7B-Base. Lo publica la organizacion rl-rollouts como parte del material experimental del articulo titulado "Reinforcement Learning Can Be Recovered From Its Own Rollouts", centrado en entornos de razonamiento algoritmico de Reasoning Gym.

El modelo conserva la arquitectura y el tamano del base (1.720.574.976 parametros, unos 1.7 mil millones) y anade un ajuste por refuerzo orientado a mejorar el razonamiento en tareas algoritmicas. El checkpoint se exporto directamente desde el directorio `global_step_1000/actor/huggingface` de un entrenamiento con verl, lo que lo hace directamente cargable con `transformers`.

Su relevancia es principalmente de investigacion: permite reproducir y analizar como evoluciona la politica tras 1000 pasos de GRPO, y se acompana de un dataset de rollouts de la misma ejecucion. No es un modelo afinado para instrucciones ni para produccion general, sino una liberacion de artefactos de un experimento de RL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Qwen3, segun el modelo base Qwen/Qwen3-1.7B-Base) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (pesos en safetensors; cuantizable a posteriori con herramientas estandar) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Qwen/Qwen3-1.7B-Base, un transformer causal autoregresivo de aproximadamente 1.7 mil millones de parametros. Sobre ese base se aplica un ajuste por refuerzo online con GRPO (Group Relative Policy Optimization), en el marco del articulo "Reinforcement Learning Can Be Recovered From Its Own Rollouts".

El checkpoint publicado es el paso 1000, el ultimo que reporta dicho articulo. Se obtiene como exportacion en formato Hugging Face desde el directorio `global_step_1000/actor/huggingface` de un entrenamiento realizado con verl. El entorno de entrenamiento es Reasoning Gym, en su variante de tareas algoritmicas. Los rollouts generados durante la ejecucion se publican por separado en el dataset `rl-rollouts/Qwen3-1.7B-Base-ReasoningGym-GRPO-rollouts`. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva basada en el modelo base Qwen3-1.7B-Base.
- Razonamiento en tareas algoritmicas del entorno Reasoning Gym, reforzado mediante GRPO.
- Mejora esperada en resolucion de problemas con razonamiento multi-paso dentro del dominio de Reasoning Gym.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (el base Qwen3 lo incluye en versiones chat/instruct, pero este checkpoint es un ajuste de base sin documentacion al respecto).
- Soporte de agentes y razonamiento multi-paso: orientado implicitamente a razonamiento encadenado; no se documenta integracion con frameworks de agentes.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales: modos de pensamiento o etiquetas think no documentados en este checkpoint.

## Casos de uso

- Investigacion en aprendizaje por refuerzo: analizar el efecto de 1000 pasos de GRPO sobre un modelo base de 1.7B en tareas algoritmicas de Reasoning Gym, comparando la politica final con el base original.
- Reproducibilidad de experimentos: cargar el checkpoint con `transformers` y reproducir las evaluaciones del articulo sobre los entornos de Reasoning Gym usando el dataset de rollouts publicado.
- Estudio de colapso o recuperacion de politicas: el titulo del trabajo sugiere analizar como se comporta la politica cuando se reutilizan sus propios rollouts; este checkpoint sirve como referencia final del paso 1000.
- Base para ajustes posteriores: al ser un checkpoint de actor en safetensors cargable con `AutoModelForCausalLM`, puede usarse como punto de partida para nuevos entrenamientos de RL o SFT en modelos pequenos.
- Generacion de datos sinteticos de razonamiento: muestrear trayectorias del modelo ajustado para construir datasets de razonamiento algoritmico, dado que este tipo de modelo ha aprendido a resolver tareas del dominio de Reasoning Gym.
- Despliegue experimental en GPU de consumo: con unos 3.5 GB de repo y 1.7B de parametros, puede servir para pruebas locales de inferencia en GPUs de gama media con cuantizacion, siempre en contexto de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3.5 GB en FP16/BF16 para 1.7B de parametros; aproximadamente 1 GB con cuantizacion de 4 bits.
- GPU recomendadas: A100, H100 o L40S para entrenamiento; RTX 4090, RTX 3090 o RTX 4080 para inferencia en precision completa.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna con 8 GB o mas en BF16, y GPUs con 4-6 GB usando cuantizacion.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` (documentado en la model card), vLLM, llama.cpp, Ollama y TGI mediante la conversion habitual de pesos safetensors.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ajuste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rl-rollouts/Qwen3-1.7B-Base-ReasoningGym-GRPO | 1.720.574.976 | no disponible | GRPO (Reasoning Gym, paso 1000) | apache-2.0 | Hugging Face |
| Qwen/Qwen3-1.7B-Base | no disponible en la informacion | no disponible | Base | apache-2.0 (no confirmado en la informacion) | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen3-1.7B-Base hereda los sesgos del base, pero no se detallan en la model card.
- Riesgo de alucinacion: presente como en cualquier modelo autoregresivo de 1.7B; el ajuste con GRPO no garantiza fidelidad factual fuera del dominio de Reasoning Gym.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion; no debe asumirse el soporte multilingue del base.
- Restricciones de licencia: licencia apache-2.0 heredada del modelo base; permite uso comercial con las obligaciones habituales de atribucion.
- Uso en produccion: este checkpoint es un artefacto de investigacion; no es un modelo instruct ni tiene alineamiento conversacional documentado. No dispone de descargas ni validacion comunitaria (0 descargas, 0 likes) en el momento de redactar la ficha.
- Autoria: la citacion del trabajo indica autor "TBD" y arXiv ID por anadir, por lo que la referencia bibliografica es provisional.
- Estados de entrenamiento: corresponde al paso 1000 sin informacion sobre la curva de aprendizaje ni sobre si el checkpoint es el mejor o simplemente el ultimo reportado.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/rl-rollouts/Qwen3-1.7B-Base-ReasoningGym-GRPO
- Dataset de rollouts: https://huggingface.co/datasets/rl-rollouts/Qwen3-1.7B-Base-ReasoningGym-GRPO-rollouts
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Articulo de referencia: "Reinforcement Learning Can Be Recovered From Its Own Rollouts" (arXiv ID pendiente de publicacion)
